"""Audit or apply Russian nonbreaking spaces in transitional WordprocessingML DOCX."""
import argparse
import json
import re
import shutil
import sys
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from lxml import etree as ET

from typography import plan

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
STORY = re.compile(r"word/(?:document|header\d+|footer\d+|footnotes|endnotes)\.xml$")
CODE = re.compile(r"(?:\bcode\b|код|verbatim|preformatted|листинг|^HTMLCode$)", re.I)
TOC = re.compile(r"^(?:toc|оглавление|содержание)\s*\d+$", re.I)
OPAQUE = {W+n for n in ("drawing","pict","object","hyperlink","fldSimple","del","ins","moveTo","moveFrom","sdt","customXml","subDoc","altChunk","txbxContent")}
BARRIERS = {W+n for n in ("br","cr","tab","ptab","sym","noBreakHyphen","softHyphen","instrText","delText","footnoteReference","endnoteReference","commentReference","lastRenderedPageBreak")}
TRANSPARENT = {W+n for n in ("document","body","hdr","ftr","footnotes","footnote","endnotes","endnote","tbl","tr","tc","r","p","smartTag","dir","bdo")}
NON_CONTENT = {W+n for n in ("pPr","rPr","tblPr","trPr","tcPr","tblGrid","bookmarkStart","bookmarkEnd","proofErr","commentRangeStart","commentRangeEnd","sectPr")}

def hidden_styles(source, extra):
    styles = ET.fromstring(source.read("word/styles.xml"))
    ignored = set(extra)
    bases = {}
    for style in styles.iter(W+"style"):
        sid = style.get(W+"styleId")
        name = style.find(W+"name")
        label = name.get(W+"val", "") if name is not None else ""
        if CODE.search(label) or TOC.match(label) or TOC.match(sid) or label in extra:
            ignored.add(sid)
        parent = style.find(W+"basedOn")
        if parent is not None:
            bases[sid] = parent.get(W+"val")
    while True:
        inherited = {sid for sid, parent in bases.items() if parent in ignored}
        if inherited <= ignored:
            return ignored
        ignored |= inherited

def apply_span(nodes, edits):
    bounds = []
    end = 0
    for node in nodes:
        start = end
        end += len(node.text or "")
        bounds.append((node, start, end))
    # Work backwards to keep offsets stable, including edits crossing a bold boundary.
    for edit in reversed(edits):
        if edit.start == edit.end:
            for node, start, end in bounds:
                if start <= edit.start < end:
                    pos = edit.start-start
                    node.text = node.text[:pos] + edit.new + node.text[pos:]
                    break
            continue
        for node, start, end in bounds:
            if edit.start < end and start < edit.end:
                left = max(edit.start-start, 0)
                right = min(edit.end, end)-start
                replacement = edit.new if start <= edit.start < end else ""
                node.text = node.text[:left] + replacement + node.text[right:]
    for node in nodes:
        v = node.text or ""
        if v.startswith(" ") or v.endswith(" "):
            node.set(XML_SPACE, "preserve")

def story(raw, ignored, editorial, normalize, detail):
    root = ET.fromstring(raw)
    if not root.tag.startswith(W):
        raise ValueError("Поддерживается переходный формат WordprocessingML (.docx).")
    nodes = []
    depth = paragraph = 0
    counts, warnings = Counter(), Counter()
    events = []
    def flush():
        if nodes:
            text = "".join(n.text or "" for n in nodes)
            edits, flags = plan(text, editorial, normalize)
            counts.update(e.rule for e in edits)
            warnings.update(kind for kind, _ in flags)
            if detail:
                for kind, i in [*flags, *((e.rule, e.start) for e in edits)]:
                    events.append({"paragraph": paragraph, "rule": kind, "context": text[max(0,i-18):i+25]})
            if edits:
                apply_span(nodes, edits)
            nodes.clear()
    def walk(el, blocked=False):
        nonlocal depth, paragraph
        tag = el.tag
        if tag in NON_CONTENT:
            return
        if tag == W+"fldChar":
            flush()
            kind = el.get(W+"fldCharType")
            if kind == "begin":
                depth += 1
            elif kind == "end":
                depth = max(0, depth-1)
            return
        if tag in OPAQUE or tag in BARRIERS or (tag not in TRANSPARENT and tag != W+"t"):
            flush()
            return
        if tag == W+"t":
            if not blocked and not depth:
                nodes.append(el)
            return
        is_paragraph = tag == W+"p"
        if tag in {W+"footnote", W+"endnote"}:
            depth = 0
        if is_paragraph:
            flush()
            paragraph += 1
        if is_paragraph or tag == W+"r":
            property_path = "pPr/pStyle" if is_paragraph else "rPr/rStyle"
            style = el.find("/".join(W+k for k in property_path.split("/")))
            if style is not None and style.get(W+"val") in ignored:
                flush()
                blocked = True
        for child in el:
            walk(child, blocked)
        if is_paragraph or blocked:
            flush()
    walk(root)
    flush()
    data = ET.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True) if counts else raw
    return data, counts, warnings, events

def process(input_path, output_path=None, profile="gost", normalize=False, extra=(), detail=False):
    changed = {}
    report = {"profile": profile, "normalize": normalize, "changes": Counter(), "review": Counter(), "parts": {}}
    with ZipFile(input_path) as source:
        if len(set(source.namelist())) != len(source.namelist()):
            raise ValueError("Дублирующиеся части ZIP.")
        if output_path and any(s.lower().startswith("_xmlsignatures/") for s in source.namelist()):
            raise ValueError("Документ подписан. Для редактирования нужна отдельная неподписанная копия.")
        if "word/document.xml" not in source.namelist():
            raise ValueError("Основная часть Word не найдена.")
        ignored = hidden_styles(source, extra) if "word/styles.xml" in source.namelist() else set(extra)
        for name in filter(STORY.fullmatch, source.namelist()):
            raw = source.read(name)
            data, counts, warnings, events = story(raw, ignored, profile=="editorial", normalize, detail)
            if counts:
                changed[name] = data
            report["changes"].update(counts)
            report["review"].update(warnings)
            if counts or warnings:
                row = {"changes": dict(counts), "review": dict(warnings)}
                if detail:
                    row["events"] = events
                report["parts"][name] = row
        if output_path:
            # Exclusive create also protects hard links and the input path on retries.
            with Path(output_path).open("xb") as file:
                try:
                    if changed:
                        with ZipFile(file, "w") as dest:
                            dest.comment = source.comment
                            for info in source.infolist():
                                dest.writestr(info, changed[info.filename] if info.filename in changed else source.read(info))
                    else:
                        with open(input_path, "rb") as original:
                            shutil.copyfileobj(original, file)
                except BaseException:
                    file.close()
                    Path(output_path).unlink(missing_ok=True)
                    raise
    return report

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out", type=Path, help="Новый DOCX. Без аргумента — только отчёт.")
    parser.add_argument("--profile", choices=["gost","editorial"], default="gost")
    parser.add_argument("--normalize", action="store_true", help="Добавлять пропущенные пробелы, исправлять отбивку углов и лишние пробелы.")
    parser.add_argument("--skip-style", action="append", default=[], help="ID или имя стиля для исключения; можно повторять.")
    parser.add_argument("--details", action="store_true", help="Включить фрагменты текста и номера абзацев в отчёт.")
    args = parser.parse_args()
    try:
        report = process(args.input, args.out, args.profile, args.normalize, args.skip_style, args.details)
    except (ValueError, OSError) as exc:
        parser.exit(2, f"{exc}\n")
    print(json.dumps(report, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
