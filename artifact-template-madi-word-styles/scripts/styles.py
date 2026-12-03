"""Use the packaged Word style library; keep target lists and document content intact."""
import argparse
import hashlib
import json
import re
from collections import Counter
from copy import deepcopy
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from lxml import etree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships/"
PKG = "{http://schemas.openxmlformats.org/package/2006/relationships}"
CT = "{http://schemas.openxmlformats.org/package/2006/content-types}"
VAL = W + "val"
REF = Path(__file__).resolve().parents[1] / "assets/reference.docx"
STYLES, NUM, MAIN = "word/styles.xml", "word/numbering.xml", "word/document.xml"
STORY = re.compile(r"word/(?:document|header\d+|footer\d+|footnotes|endnotes)\.xml$")
TAGS = {"pStyle": "paragraph", "rStyle": "character", "tblStyle": "table"}
STYLE_LINKS = {"basedOn", "next", "link", "styleLink", "numStyleLink", *TAGS}

def xml(root):
    return ET.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)

def read(z, part):
    return ET.fromstring(z.read(part))

def val(el, tag):
    node = el.find(W+tag)
    return node.get(VAL) if node is not None else None

def styles(root):
    return {s.get(W+"styleId"):s for s in root.findall(W+"style")}

def name(el):
    return ET.QName(el).localname

def tree(el):
    return {"tag":name(el), "attributes":{ET.QName(k).localname:v for k,v in el.attrib.items()},
            **({"children":[tree(c) for c in el]} if len(el) else {})}

def inspect(path):
    counts = Counter()
    with ZipFile(path) as z:
        for part in filter(STORY.fullmatch, z.namelist()):
            for node in read(z, part).iter(*(W+k for k in TAGS)):
                counts[node.get(VAL)] += 1
        root = read(z, STYLES)
        result = []
        for sid, s in styles(root).items():
            result.append({"id":sid, "name":val(s,"name"), "type":s.get(W+"type"),
                           "directUses":counts[sid], "definition":tree(s)})
        return {"styles":result, "defaults":[tree(s) for s in root if s.tag != W+"style"],
                "numbering":tree(read(z,NUM)) if NUM in z.namelist() else None}

def write_copy(source, output, changed):
    if any(n.lower().startswith("_xmlsignatures/") for n in source.namelist()):
        raise ValueError("Исходный пакет подписан; используйте неподписанную рабочую копию.")
    if len(set(source.namelist())) != len(source.namelist()):
        raise ValueError("Дублирующиеся части ZIP.")
    with Path(output).open("xb") as file:
        try:
            with ZipFile(file, "w", ZIP_DEFLATED) as dest:
                dest.comment = source.comment
                for item in source.infolist():
                    dest.writestr(item, changed.get(item.filename) if item.filename in changed else source.read(item))
                for part in changed.keys() - set(source.namelist()):
                    dest.writestr(part, changed[part])
        except BaseException:
            file.close()
            Path(output).unlink(missing_ok=True)
            raise

def toc_control():
    box = ET.Element(W+"sdt")
    obj = ET.SubElement(ET.SubElement(box,W+"sdtPr"),W+"docPartObj")
    ET.SubElement(obj,W+"docPartGallery",{VAL:"Table of Contents"})
    ET.SubElement(obj,W+"docPartUnique")
    content = ET.SubElement(box,W+"sdtContent")
    title = ET.SubElement(content,W+"p")
    prop = ET.SubElement(title,W+"pPr")
    ET.SubElement(prop,W+"pStyle",{VAL:"TOCHeading"})
    ET.SubElement(prop,W+"outlineLvl",{VAL:"9"})
    ET.SubElement(ET.SubElement(title,W+"r"),W+"t").text = "Оглавление"
    entry = ET.SubElement(content,W+"p")
    def field_mark(mark):
        return ET.SubElement(ET.SubElement(entry,W+"r"),W+"fldChar",{W+"fldCharType":mark})
    field_mark("begin").set(W+"dirty","true")
    instr = ET.SubElement(ET.SubElement(entry,W+"r"),W+"instrText")
    instr.set("{http://www.w3.org/XML/1998/namespace}space","preserve")
    instr.text = ' TOC \\o "1-3" \\h \\z \\u '
    field_mark("separate")
    ET.SubElement(ET.SubElement(entry,W+"r"),W+"t").text = "Обновите оглавление после добавления заголовков."
    field_mark("end")
    return box

def new(output, with_toc=False):
    with ZipFile(REF) as z:
        doc = read(z, MAIN)
        body = doc.find(W+"body")
        for el in list(body):
            if el.tag != W+"sectPr":
                body.remove(el)
        p = ET.Element(W+"p")
        ET.SubElement(ET.SubElement(p, W+"pPr"), W+"pStyle", {VAL:"722017"})
        body.insert(0,p)
        if with_toc:
            body.insert(0,toc_control())
        write_copy(z,output,{MAIN:xml(doc)})

def reserve_numeric(dst, src, tag, attr, start):
    occupied = [int(x.get(W+attr)) for x in dst.findall(W+tag)]
    first = max([start-1,*occupied])+1
    return {x.get(W+attr):str(i) for i,x in enumerate(src.findall(W+tag), first)}

def remap(node, ids, lists):
    for el in node.iter():
        key = name(el)
        if el.tag.startswith(W) and key in STYLE_LINKS and el.get(VAL) in ids:
            el.set(VAL,ids[el.get(VAL)])
        if el.tag == W+"numId" and el.get(VAL) not in (None,"0"):
            el.set(VAL,lists[el.get(VAL)])

def add_number_part(z, changed):
    relpart = "word/_rels/document.xml.rels"
    rels = read(z,relpart)
    occupied = {el.get("Id") for el in rels}
    i = 1
    while "rId"+str(i) in occupied:
        i += 1
    ET.SubElement(rels, PKG+"Relationship", Id="rId"+str(i), Type=REL+"numbering", Target="numbering.xml")
    types = read(z,"[Content_Types].xml")
    ET.SubElement(types, CT+"Override", PartName="/"+NUM, ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml")
    changed.update({relpart:xml(rels), "[Content_Types].xml":xml(types)})

def import_library(z, ref, target, original, changed):
    if z.read(STYLES)==ref.read(STYLES) and NUM in z.namelist() and z.read(NUM)==ref.read(NUM):
        return {key:key for key in original}
    existing = styles(target)
    prefix = "MadiRef" + hashlib.sha256(ref.read(STYLES) + ref.read(NUM)).hexdigest()[:10] + "_"
    ids = {sid:prefix+sid for sid in original}
    # Word assigns new OOXML IDs on save. UI names, style types and the link graph survive.
    by_name = {}
    for sid, s in existing.items():
        by_name.setdefault(val(s,"name").casefold(), []).append(sid)
    matches = {k:by_name.get(("МАДИ · "+val(s,"name")).casefold(), []) for k,s in original.items()}
    if any(matches.values()):
        if not all(len(m)==1 for m in matches.values()):
            raise ValueError("Неполная библиотека МАДИ или совпадение имён в документе.")
        known = {k:m[0] for k,m in matches.items()}
        for k, s in original.items():
            saved = existing[known[k]]
            if saved.get(W+"type") != s.get(W+"type") or any(
                val(s,link) and val(saved,link) != known.get(val(s,link)) for link in ("basedOn","link","next")
            ):
                raise ValueError("Тип или связи импортированных стилей МАДИ изменились.")
        return known
    if set(ids.values()) & set(existing):
        raise ValueError("Один из технических ID библиотеки уже занят.")
    nums = read(z,NUM) if NUM in z.namelist() else ET.Element(W+"numbering", nsmap={"w":W[1:-1]})
    src_num = read(ref,NUM)
    abs_ids = reserve_numeric(nums,src_num,"abstractNum","abstractNumId",0)
    lists = reserve_numeric(nums,src_num,"num","numId",1)
    first_num = next((i for i,n in enumerate(nums) if n.tag in (W+"num", W+"numIdMacAtCleanup")),len(nums))
    for el in src_num.findall(W+"abstractNum"):
        clone = deepcopy(el)
        old_id = el.get(W+"abstractNumId")
        clone.set(W+"abstractNumId", abs_ids[old_id])
        nsid = clone.find(W+"nsid")
        if nsid is not None:
            nsid.set(VAL, hashlib.sha256((prefix+old_id).encode()).hexdigest()[:8].upper())
        remap(clone,ids,lists)
        nums.insert(first_num,clone)
        first_num += 1
    for el in src_num.findall(W+"num"):
        clone = deepcopy(el)
        clone.set(W+"numId", lists[el.get(W+"numId")])
        clone.find(W+"abstractNumId").set(VAL,abs_ids[val(el,"abstractNumId")])
        for attr in list(clone.attrib):
            if ET.QName(attr).localname == "durableId":
                del clone.attrib[attr]
        remap(clone,ids,lists)
        tail = nums.find(W+"numIdMacAtCleanup")
        nums.insert(nums.index(tail) if tail is not None else len(nums),clone)
    changed[NUM] = xml(nums)
    if NUM not in z.namelist():
        add_number_part(z,changed)
    alt_part = "word/stylesWithEffects.xml"
    sheets = {STYLES:target}
    if alt_part in z.namelist():
        sheets[alt_part] = read(z,alt_part)
    for part, sheet in sheets.items():
        for sid, s in original.items():
            clone = deepcopy(s)
            clone.set(W+"styleId",ids[sid])
            clone.attrib.pop(W+"default",None)
            clone.set(W+"customStyle","1")
            clone.find(W+"name").set(VAL,"МАДИ · "+val(s,"name"))
            aliases = clone.find(W+"aliases")
            if aliases is not None:
                clone.remove(aliases)
            remap(clone,ids,lists)
            sheet.append(clone)
        changed[part] = xml(sheet)
    return ids

def apply(input_file, output, pairs):
    changed, usages = {}, Counter()
    with ZipFile(REF) as ref, ZipFile(input_file) as z:
        target = read(z,STYLES)
        original = styles(read(ref,STYLES))
        target_styles = styles(target)
        ids = import_library(z,ref,target,original,changed)
        for old, new_id in pairs.items():
            if old not in target_styles or new_id not in original:
                raise ValueError(f"Неизвестный ID стиля в паре {old}={new_id}")
            if target_styles[old].get(W+"type") != original[new_id].get(W+"type"):
                raise ValueError(f"Несовместимые типы стилей {old} и {new_id}")
        if pairs:
            for part in filter(STORY.fullmatch,z.namelist()):
                doc = read(z,part)
                dirty = False
                for el in doc.iter(*(W+k for k in TAGS)):
                    old = el.get(VAL)
                    if old in pairs and old != ids[pairs[old]] and not any(a.tag in {W+"pPrChange", W+"rPrChange", W+"tblPrChange", W+"del", W+"moveFrom"} for a in el.iterancestors()):
                        el.set(VAL,ids[pairs[old]])
                        usages[old] += 1
                        dirty = True
                if dirty:
                    changed[part] = xml(doc)
        write_copy(z,output,changed)
    return {"definitions": len(ids),"assignments":dict(usages),"styleIds":ids}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action",required=True)
    p = sub.add_parser("inspect")
    p.add_argument("input",type=Path,nargs="?",default=REF)
    p = sub.add_parser("new")
    p.add_argument("output",type=Path)
    p.add_argument("--toc",action="store_true",help="Вставить обновляемое поле оглавления Word.")
    p = sub.add_parser("apply")
    p.add_argument("input",type=Path)
    p.add_argument("output",type=Path)
    p.add_argument("--map",action="append",default=[],metavar="SOURCE_ID=REFERENCE_ID")
    args = parser.parse_args()
    try:
        if args.action == "new":
            new(args.output, args.toc)
            return
        if args.action == "inspect":
            result = inspect(args.input)
        else:
            pairs = dict(item.split("=",1) for item in args.map)
            result = apply(args.input,args.output,pairs)
        print(json.dumps(result,ensure_ascii=False,indent=2))
    except (ValueError, KeyError, OSError) as exc:
        parser.exit(2, f"{exc}\n")

if __name__ == "__main__":
    main()
