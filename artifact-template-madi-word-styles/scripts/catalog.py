"""Regenerate the public style catalog without copying any text from document stories."""
import argparse
from collections import Counter
from pathlib import Path
from zipfile import ZipFile
from styles import W, VAL, STYLES, NUM, STORY, TAGS, read, styles, val, name

KINDS = {"paragraph":"Абзац","character":"Знак","table":"Таблица","numbering":"Список"}
def render(source):
    counts = Counter()
    with ZipFile(source) as z:
        for part in filter(STORY.fullmatch,z.namelist()):
            counts.update(el.get(VAL) for el in read(z,part).iter(*(W+k for k in TAGS)))
        definitions = styles(read(z,STYLES))
        nums = read(z,NUM)
    lines = ["# Все стили исходного образца", "",
             "Указаны прямые назначения в основном тексте, таблицах, колонтитулах и сносках исходного файла. Ноль означает, что стиль присутствует в библиотеке и может использоваться через наследование, тему, списки или интерфейс Word. Сведения о форматировании под таблицами приведены на уровне собственных свойств каждого стиля.", ""]
    for kind, label in KINDS.items():
        subset = [(sid,s) for sid,s in definitions.items() if s.get(W+"type")==kind]
        lines += [f"## {label} · {len(subset)}", "",
                  "| ID | Имя в Word | Базовый | Следующий | Связанный | Назначений |",
                  "| --- | --- | --- | --- | --- | ---: |"]
        for sid,s in subset:
            props = [val(s,k) or "—" for k in ("name","basedOn","next","link")]
            lines.append("| " + " | ".join([sid,*props,str(counts[sid])]) + " |")
        lines.append("")
    lines += ["## Собственные свойства", "", "Значения перечислены в единицах OOXML. Интерпретация единиц, наследования и переключателей описана в [руководстве](usage.md). Для полного XML см. соответствующий элемент в библиотеке DOCX.", ""]
    def compact(node):
        at = ", ".join(f"{k.rsplit('}',1)[-1]}={v}" for k,v in node.attrib.items())
        children = ", ".join(compact(c) for c in node)
        return name(node) + ("(" + ", ".join(p for p in (at,children) if p) + ")" if (at or children) else "")
    for sid,s in definitions.items():
        details = [compact(c) for c in s if name(c) in {"pPr","rPr","tblPr","trPr","tcPr","tblStylePr"}]
        lines.append(f"- **{val(s,'name')}** (\x60{sid}\x60) " + (" · ".join(f"\x60{x}\x60" for x in details) if details else "Собственные свойства форматирования не заданы."))
    lines += ["", "## Нумерация", "", f"В исходном пакете {len(nums.findall(W+'abstractNum'))} схем и {len(nums.findall(W+'num'))} экземпляров списков. Форматы уровней и переопределения доступны через команду \x60inspect\x60.", ""]
    return "\n".join(lines)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    args = parser.parse_args()
    args.output.write_text(render(args.source),encoding="utf-8")
