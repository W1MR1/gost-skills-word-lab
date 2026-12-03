"""Run from repository root with: python -m unittest discover -s tests -v"""
import tempfile
import sys
import unittest
from pathlib import Path
from zipfile import ZipFile
from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from lxml import etree as ET

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / sub / "scripts") for sub in ("artifact-template-madi-word-styles","gost-nbsp")]
import styles
import nbsp
from typography import plan, NB

def converted(text, editorial=False, normalize=False):
    edits, flags = plan(text,editorial,normalize)
    for e in reversed(edits):
        text = text[:e.start] + e.new + text[e.end:]
    return text, [kind for kind,i in flags]

class TextRules(unittest.TestCase):
    def test_examples(self):
        for text, expected in {
            "−8 °C":"−8~°C", "37 °С":"37~°С", "4 кг":"4~кг", "70 %":"70~%",
            "12,5 кВт":"12,5~кВт", "3,2 м³/ч":"3,2~м³/ч", "0,25 мм":"0,25~мм",
            "(1/60) с":"(1/60)~с", "(100,0 ± 0,1) кг":"(100,0 ± 0,1)~кг",
            "−5 дБ":"−5~дБ", "20 ppm":"20~ppm", "100 kW":"100~kW", "8 kbit/s":"8~kbit/s",
            "16 KiB":"16~KiB", "1 МиБ":"1~МиБ", "4 Мбайт":"4~Мбайт", "3 бит":"3~бит",
            "30° 15′ 20″":"30° 15′ 20″", "от 5 до 10 м":"от 5 до 10~м",
            "4\u202fкг":"4\u202fкг", "https://a.example/80%":"https://a.example/80%",
            "2024 г.":"2024 г.", "3 с начала":"3 с начала", "150 А. С. Пушкин":"150 А. С. Пушкин",
        }.items():
            with self.subTest(text=text):
                self.assertEqual(converted(text)[0],expected.replace("~",NB))
    def test_normalization_and_review(self):
        for text,expected in {"20°C":"20~°C","12  кг":"12~кг","30 °":"30°","30 ′":"30′","8%":"8~%"}.items():
            with self.subTest(text=text):
                self.assertTrue(converted(text)[1])
                self.assertEqual(converted(text,normalize=True)[0],expected.replace("~",NB))
        self.assertIn("temperature-symbol",converted("90° С",normalize=True)[1])
    def test_editorial(self):
        for text,expected in {
            "А. С. Иванов":"А.~С.~Иванов", "Иванов А. С.":"Иванов~А.~С.", "А. Иванов":"А.~Иванов",
            "см. табл. 4":"см. табл.~4", "ГОСТ Р 2.105":"ГОСТ~Р~2.105", "№ 8":"№~8",
            "5 мая 2026 г.":"5~мая~2026~г.", "120 000 USD":"120~000~USD",
            "по 3 с на цикл":"по~3 с на~цикл","и т. д.":"и~т.~д.",
        }.items():
            with self.subTest(text=text):
                result = converted(text,editorial=True)[0]
                self.assertEqual(result, expected.replace("~",NB))
                self.assertEqual(result,converted(result,editorial=True)[0])

class WordPackages(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.tempdir = Path(self.temp.name)
    def test_template(self):
        blank = self.tempdir/"blank.docx"
        styles.new(blank,with_toc=True)
        with ZipFile(styles.REF) as src, ZipFile(blank) as out:
            for n in (styles.STYLES,styles.NUM,"word/theme/theme1.xml","word/fontTable.xml"):
                self.assertEqual(src.read(n), out.read(n))
            root = styles.read(out, styles.MAIN)
            self.assertTrue(any(" TOC " in x for x in root.itertext()))
            defs = styles.styles(styles.read(out,styles.STYLES))
            self.assertEqual(len(defs),95)
            self.assertEqual(styles.val(defs["131"],"basedOn"),"12")
        with self.assertRaises(FileExistsError):
            styles.new(blank)
    def test_import(self):
        src,one,two = [self.tempdir/f"{k}.docx" for k in ("input","mapped","second")]
        d = Document()
        d.add_paragraph("Существующий список",style="List Number")
        d.add_heading("Новый раздел",1)
        d.save(src)
        with ZipFile(src) as z:
            number = styles.read(z,styles.NUM)
            old_ids = [x.get(styles.W+"numId") for x in number.findall(styles.W+"num")]
        report = styles.apply(src,one,{"Heading1":"a3"})
        self.assertEqual(report["assignments"],{"Heading1":1})
        self.assertEqual(styles.apply(one,two,{"Heading1":"a3"})["assignments"],{})
        with ZipFile(one) as a, ZipFile(two) as b:
            self.assertTrue(all(a.read(n)==b.read(n) for n in a.namelist()))
            numbers = styles.read(a,styles.NUM)
            new_ids = [x.get(styles.W+"numId") for x in numbers.findall(styles.W+"num")]
            self.assertEqual(new_ids[:len(old_ids)],old_ids)
            self.assertEqual(len(set(new_ids)),len(new_ids))
            self.assertIn("ListNumber",styles.read(a,styles.MAIN).xpath("//w:pStyle/@w:val",namespaces={"w":styles.W[1:-1]}))
        with self.assertRaises(ValueError):
            styles.apply(one,self.tempdir/"bad.docx",{"Heading1":"13"})
    def test_word_boundaries(self):
        src,out,repeat = [self.tempdir/f"{k}.docx" for k in ("raw","typed","idem")]
        d = Document()
        p = d.add_paragraph()
        p.add_run("20").bold = True
        p.add_run(" ")
        p.add_run("°C").italic = True
        p = d.add_paragraph()
        p.add_run("4")
        p.add_run("кг").bold = True
        p = d.add_paragraph()
        p.add_run("10").add_tab()
        p.add_run("м")
        style = d.styles.add_style("Код SQL",WD_STYLE_TYPE.PARAGRAPH)
        style = d.styles.add_style("Запрос",WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = d.styles["Код SQL"]
        d.add_paragraph("90 %",style=style)
        for tag in ("fldSimple","hyperlink","ins","sdt"):
            owner = OxmlElement("w:"+tag)
            p = d.add_paragraph()
            p._p.append(owner)
            r = OxmlElement("w:r")
            t = OxmlElement("w:t")
            t.text = "77 %"
            r.append(t)
            owner.append(r)
        p = d.add_paragraph()
        for kind in ("begin","separate"):
            field = OxmlElement("w:fldChar")
            field.set(qn("w:fldCharType"),kind)
            p.add_run()._r.append(field)
        d.add_paragraph("12 %")
        p=d.add_paragraph()
        field=OxmlElement("w:fldChar")
        field.set(qn("w:fldCharType"),"end")
        p.add_run()._r.append(field)
        p.add_run("15 кг")
        d.sections[0].header.paragraphs[0].text = "25 %"
        d.add_table(1,1).cell(0,0).text = "10 мм"
        d.save(src)
        audit = nbsp.process(src,normalize=True)
        written = nbsp.process(src,out,normalize=True)
        self.assertEqual(audit,written)
        self.assertEqual(written["changes"]["value-unit"],5)
        self.assertEqual(nbsp.process(out,repeat,normalize=True)["changes"],{})
        self.assertEqual(out.read_bytes(),repeat.read_bytes())
        d = Document(out)
        self.assertEqual([r.text for r in d.paragraphs[0].runs],["20",NB,"°C"])
        self.assertTrue(d.paragraphs[0].runs[0].bold)
        self.assertEqual(d.paragraphs[1].text,"4"+NB+"кг")
        self.assertEqual(d.paragraphs[2].text,"10\tм")
        self.assertEqual(d.paragraphs[3].text,"90 %")
        with ZipFile(src) as raw, ZipFile(out) as typed:
            changed = {n for n in raw.namelist() if raw.read(n)!=typed.read(n)}
            self.assertEqual(changed,{"word/document.xml","word/header1.xml"})
            self.assertEqual(styles.read(typed,styles.MAIN).xpath("count(//w:t[text()='77 %'])",namespaces={"w":styles.W[1:-1]}),4)
    def test_note_stories(self):
        for note in ("footnote","endnote"):
            raw = f'<w:{note}s xmlns:w="{styles.W[1:-1]}"><w:{note} w:id="1"><w:p><w:r><w:t>42 м</w:t></w:r></w:p></w:{note}></w:{note}s>'.encode()
            output,counts,_,_ = nbsp.story(raw,set(),False,False,False)
            self.assertEqual(counts["value-unit"],1)
            self.assertIn("42"+NB+"м","".join(ET.fromstring(output).itertext()))

if __name__ == "__main__":
    unittest.main()
