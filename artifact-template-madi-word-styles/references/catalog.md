# Все стили исходного образца

Указаны прямые назначения в основном тексте, таблицах, колонтитулах и сносках исходного файла. Ноль означает, что стиль присутствует в библиотеке и может использоваться через наследование, тему, списки или интерфейс Word. Сведения о форматировании под таблицами приведены на уровне собственных свойств каждого стиля.

## Абзац · 41

| ID | Имя в Word | Базовый | Следующий | Связанный | Назначений |
| --- | --- | --- | --- | --- | ---: |
| Normal | Normal | — | — | — | 0 |
| Heading1 | heading 1 | Normal | Normal | Heading1Char | 0 |
| Heading2 | heading 2 | Normal | Normal | Heading2Char | 0 |
| Heading3 | heading 3 | Normal | Normal | Heading3Char | 0 |
| Heading4 | heading 4 | Normal | Normal | Heading4Char | 0 |
| Heading5 | heading 5 | Normal | Normal | Heading5Char | 0 |
| Heading6 | heading 6 | Normal | Normal | Heading6Char | 0 |
| Heading7 | heading 7 | Normal | Normal | Heading7Char | 0 |
| Heading8 | heading 8 | Normal | Normal | Heading8Char | 0 |
| Heading9 | heading 9 | Normal | Normal | Heading9Char | 0 |
| ds-markdown-paragraph | ds-markdown-paragraph | Normal | — | — | 0 |
| ListParagraph | List Paragraph | Normal | — | ListParagraphChar | 0 |
| NoSpacing | No Spacing | — | — | — | 1 |
| Header | header | Normal | — | HeaderChar | 0 |
| 722017 | ГОСТ 72.2017 | Normal | — | 7220170 | 616 |
| 1 | ГОСТ Заголовок 1 | Heading1 | — | 10 | 0 |
| a5 | ГОСТ Заголовок | — | — | a6 | 0 |
| 3 | ГОСТ Заголовок 3 | Heading3 | a5 | 30 | 0 |
| 4 | ГОСТ Заголовок 4 | Heading4 | — | 40 | 0 |
| a8 | ГОСТ основной | Normal | — | a9 | 0 |
| TOCHeading | TOC Heading | Heading1 | Normal | — | 1 |
| Footer | footer | Normal | — | FooterChar | 16 |
| NormalWeb | Normal (Web) | Normal | — | — | 0 |
| TOC1 | toc 1 | Normal | Normal | — | 4 |
| TOC2 | toc 2 | Normal | Normal | — | 7 |
| TOC3 | toc 3 | Normal | Normal | — | 8 |
| TOC4 | toc 4 | Normal | Normal | — | 0 |
| aa | Стиль ГОСТ | Normal | — | ab | 0 |
| ac | Подпись рисунков | aa | — | ad | 0 |
| a3 | Раздел | — | — | ae | 7 |
| a2 | Структурный заголовок | — | — | af | 0 |
| af0 | Подпись рисунка | — | — | af1 | 0 |
| af2 | Подпись таблицы | — | — | af3 | 2 |
| af4 | Программный код | — | — | af5 | 0 |
| 12 | Раздел 1.2 | a3 | — | 120 | 8 |
| 131 | Раздел 1.3.1 | 12 | — | 1310 | 8 |
| a4 | Рисунок | NoSpacing | — | — | 0 |
| a1 | Рисунок номер | NoSpacing | NoSpacing | af6 | 3 |
| a | Таблица номер | NoSpacing | NoSpacing | af7 | 10 |
| CommentText | annotation text | Normal | — | CommentTextChar | 0 |
| CommentSubject | annotation subject | CommentText | CommentText | CommentSubjectChar | 0 |

## Знак · 46

| ID | Имя в Word | Базовый | Следующий | Связанный | Назначений |
| --- | --- | --- | --- | --- | ---: |
| DefaultParagraphFont | Default Paragraph Font | — | — | — | 0 |
| delimsizing | delimsizing | DefaultParagraphFont | — | — | 0 |
| mbin | mbin | DefaultParagraphFont | — | — | 0 |
| mord | mord | DefaultParagraphFont | — | — | 0 |
| mpunct | mpunct | DefaultParagraphFont | — | — | 0 |
| mrel | mrel | DefaultParagraphFont | — | — | 0 |
| vlist-s | vlist-s | DefaultParagraphFont | — | — | 0 |
| ListParagraphChar | List Paragraph Char | DefaultParagraphFont | — | ListParagraph | 0 |
| HeaderChar | Header Char | DefaultParagraphFont | — | Header | 0 |
| Hyperlink | Hyperlink | DefaultParagraphFont | — | — | 22 |
| 7220170 | ГОСТ 72.2017 Знак | DefaultParagraphFont | — | 722017 | 0 |
| Heading1Char | Heading 1 Char | DefaultParagraphFont | — | Heading1 | 0 |
| 10 | ГОСТ Заголовок 1 Знак | Heading1Char | — | 1 | 0 |
| Heading2Char | Heading 2 Char | DefaultParagraphFont | — | Heading2 | 0 |
| a6 | ГОСТ Заголовок Знак | Heading2Char | — | a5 | 0 |
| Heading3Char | Heading 3 Char | DefaultParagraphFont | — | Heading3 | 0 |
| 30 | ГОСТ Заголовок 3 Знак | Heading3Char | — | 3 | 0 |
| Heading4Char | Heading 4 Char | DefaultParagraphFont | — | Heading4 | 0 |
| 40 | ГОСТ Заголовок 4 Знак | Heading4Char | — | 4 | 0 |
| a7 | ГОСТ Знак | DefaultParagraphFont | — | — | 0 |
| a9 | ГОСТ основной Знак | DefaultParagraphFont | — | a8 | 0 |
| Heading5Char | Heading 5 Char | DefaultParagraphFont | — | Heading5 | 0 |
| Heading6Char | Heading 6 Char | DefaultParagraphFont | — | Heading6 | 0 |
| Heading7Char | Heading 7 Char | DefaultParagraphFont | — | Heading7 | 0 |
| Heading8Char | Heading 8 Char | DefaultParagraphFont | — | Heading8 | 0 |
| Heading9Char | Heading 9 Char | DefaultParagraphFont | — | Heading9 | 0 |
| PlaceholderText | Placeholder Text | DefaultParagraphFont | — | — | 0 |
| HTMLCode | HTML Code | DefaultParagraphFont | — | — | 0 |
| FooterChar | Footer Char | DefaultParagraphFont | — | Footer | 0 |
| ab | Стиль ГОСТ Знак | DefaultParagraphFont | — | aa | 0 |
| ad | Подпись рисунков Знак | ab | — | ac | 0 |
| Strong | Strong | DefaultParagraphFont | — | — | 0 |
| ae | Раздел Знак | DefaultParagraphFont | — | a3 | 0 |
| af | Структурный заголовок Знак | DefaultParagraphFont | — | a2 | 0 |
| af1 | Подпись рисунка Знак | DefaultParagraphFont | — | af0 | 0 |
| af3 | Подпись таблицы Знак | DefaultParagraphFont | — | af2 | 0 |
| UnresolvedMention | Unresolved Mention | DefaultParagraphFont | — | — | 0 |
| af5 | Программный код Знак | DefaultParagraphFont | — | af4 | 0 |
| FollowedHyperlink | FollowedHyperlink | DefaultParagraphFont | — | — | 0 |
| 120 | Раздел 1.2 Знак | ae | — | 12 | 0 |
| 1310 | Раздел 1.3.1 Знак | 120 | — | 131 | 0 |
| af6 | Рисунок номер Знак | DefaultParagraphFont | — | a1 | 0 |
| af7 | Таблица номер Знак | DefaultParagraphFont | — | a | 0 |
| CommentReference | annotation reference | DefaultParagraphFont | — | — | 0 |
| CommentTextChar | Comment Text Char | DefaultParagraphFont | — | CommentText | 0 |
| CommentSubjectChar | Comment Subject Char | CommentTextChar | — | CommentSubject | 0 |

## Таблица · 5

| ID | Имя в Word | Базовый | Следующий | Связанный | Назначений |
| --- | --- | --- | --- | --- | ---: |
| TableNormal | Normal Table | — | — | — | 0 |
| TableGrid | Table Grid | TableNormal | — | — | 1 |
| TableGridLight | Grid Table Light | TableNormal | — | — | 0 |
| 13 | Сетка таблицы1 | TableNormal | TableGrid | — | 10 |
| 2 | Сетка таблицы2 | TableNormal | TableGrid | — | 0 |

## Список · 3

| ID | Имя в Word | Базовый | Следующий | Связанный | Назначений |
| --- | --- | --- | --- | --- | ---: |
| NoList | No List | — | — | — | 0 |
| a0 | ГОСТ | — | — | — | 0 |
| 11 | ГОСТ1 | — | — | — | 0 |

## Собственные свойства

Значения перечислены в единицах OOXML. Интерпретация единиц, наследования и переключателей описана в [руководстве](usage.md). Для полного XML см. соответствующий элемент в библиотеке DOCX.

- **Normal** (`Normal`) `rPr(kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **heading 1** (`Heading1`) `pPr(keepNext, keepLines, spacing(before=240, after=0), outlineLvl(val=0))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), color(val=0F4761, themeColor=accent1, themeShade=BF), sz(val=32), szCs(val=32))`
- **heading 2** (`Heading2`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=720), outlineLvl(val=1))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), b, bCs, color(val=156082, themeColor=accent1), sz(val=26), szCs(val=26))`
- **heading 3** (`Heading3`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=1440), outlineLvl(val=2))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), b, bCs, color(val=156082, themeColor=accent1))`
- **heading 4** (`Heading4`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=2160), outlineLvl(val=3))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), b, bCs, i, iCs, color(val=156082, themeColor=accent1))`
- **heading 5** (`Heading5`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=2880), outlineLvl(val=4))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), color(val=0A2F40, themeColor=accent1, themeShade=7F))`
- **heading 6** (`Heading6`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=3600), outlineLvl(val=5))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), i, iCs, color(val=0A2F40, themeColor=accent1, themeShade=7F))`
- **heading 7** (`Heading7`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=4320), outlineLvl(val=6))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), i, iCs, color(val=404040, themeColor=text1, themeTint=BF))`
- **heading 8** (`Heading8`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=5040), outlineLvl(val=7))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), color(val=404040, themeColor=text1, themeTint=BF), sz(val=20), szCs(val=20))`
- **heading 9** (`Heading9`) `pPr(keepNext, keepLines, spacing(before=200, after=0, line=276, lineRule=auto), ind(left=5760), outlineLvl(val=8))` · `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), i, iCs, color(val=404040, themeColor=text1, themeTint=BF), sz(val=20), szCs(val=20))`
- **Default Paragraph Font** (`DefaultParagraphFont`) Собственные свойства форматирования не заданы.
- **Normal Table** (`TableNormal`) `tblPr(tblInd(w=0, type=dxa), tblCellMar(top(w=0, type=dxa), left(w=108, type=dxa), bottom(w=0, type=dxa), right(w=108, type=dxa)))`
- **No List** (`NoList`) Собственные свойства форматирования не заданы.
- **delimsizing** (`delimsizing`) Собственные свойства форматирования не заданы.
- **ds-markdown-paragraph** (`ds-markdown-paragraph`) `pPr(spacing(before=100, beforeAutospacing=1, after=100, afterAutospacing=1, line=240, lineRule=auto))` · `rPr(rFonts(ascii=Times New Roman, eastAsia=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), sz(val=24), szCs(val=24), lang(eastAsia=ru-RU))`
- **mbin** (`mbin`) Собственные свойства форматирования не заданы.
- **mord** (`mord`) Собственные свойства форматирования не заданы.
- **mpunct** (`mpunct`) Собственные свойства форматирования не заданы.
- **mrel** (`mrel`) Собственные свойства форматирования не заданы.
- **vlist-s** (`vlist-s`) Собственные свойства форматирования не заданы.
- **List Paragraph** (`ListParagraph`) `pPr(ind(left=720), contextualSpacing)`
- **List Paragraph Char** (`ListParagraphChar`) `rPr(kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **No Spacing** (`NoSpacing`) `pPr(spacing(after=0, line=360, lineRule=auto), ind(left=567, right=5670, firstLine=1134))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), kern(val=0), sz(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **header** (`Header`) `pPr(tabs(tab(val=center, pos=4677), tab(val=right, pos=9355)), spacing(after=0, line=240, lineRule=auto))`
- **Header Char** (`HeaderChar`) `rPr(kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **Hyperlink** (`Hyperlink`) `rPr(color(val=467886, themeColor=hyperlink), u(val=single))`
- **ГОСТ** (`a0`) `pPr(numPr(numId(val=1)))`
- **ГОСТ 72.2017** (`722017`) `pPr(spacing(after=0, line=360, lineRule=auto), ind(firstLine=709), contextualSpacing, jc(val=both))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), sz(val=28), szCs(val=28))`
- **ГОСТ 72.2017 Знак** (`7220170`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 1 Char** (`Heading1Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), color(val=0F4761, themeColor=accent1, themeShade=BF), kern(val=0), sz(val=32), szCs(val=32), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ Заголовок 1** (`1`) `pPr(numPr(numId(val=2)), tabs(tab(val=left, pos=426)), spacing(before=480, line=360, lineRule=auto))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), bCs, color(val=000000, themeColor=text1), sz(val=28), szCs(val=28))`
- **ГОСТ Заголовок 1 Знак** (`10`) `rPr(rFonts(ascii=Times New Roman, eastAsiaTheme=majorEastAsia, hAnsi=Times New Roman, cstheme=majorBidi), bCs, color(val=000000, themeColor=text1), kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 2 Char** (`Heading2Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), b, bCs, color(val=156082, themeColor=accent1), kern(val=0), sz(val=26), szCs(val=26), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ Заголовок** (`a5`) `pPr(pageBreakBefore, numPr(ilvl(val=1)), spacing(after=0, line=360, lineRule=auto), contextualSpacing, jc(val=center), outlineLvl(val=0))` · `rPr(rFonts(ascii=Times New Roman, eastAsiaTheme=majorEastAsia, hAnsi=Times New Roman, cstheme=majorBidi), bCs, caps, color(val=000000, themeColor=text1), kern(val=0), sz(val=28), szCs(val=26), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ Заголовок Знак** (`a6`) `rPr(rFonts(ascii=Times New Roman, eastAsiaTheme=majorEastAsia, hAnsi=Times New Roman, cstheme=majorBidi), b(val=0), bCs, caps, color(val=000000, themeColor=text1), kern(val=0), sz(val=28), szCs(val=26), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 3 Char** (`Heading3Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), b, bCs, color(val=156082, themeColor=accent1), kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ Заголовок 3** (`3`) `pPr(numPr(numId(val=3)), spacing(before=0, line=360, lineRule=auto), contextualSpacing)` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), b(val=0), color(val=000000, themeColor=text1), sz(val=28))`
- **ГОСТ Заголовок 3 Знак** (`30`) `rPr(rFonts(ascii=Times New Roman, eastAsiaTheme=majorEastAsia, hAnsi=Times New Roman, cstheme=majorBidi), b(val=0), bCs, color(val=000000, themeColor=text1), kern(val=0), sz(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 4 Char** (`Heading4Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), b, bCs, i, iCs, color(val=156082, themeColor=accent1), kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ Заголовок 4** (`4`) `pPr(numPr(ilvl(val=3), numId(val=4)), spacing(before=0, line=360, lineRule=auto))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), b(val=0), i(val=0), color(val=000000, themeColor=text1), sz(val=28))`
- **ГОСТ Заголовок 4 Знак** (`40`) `rPr(rFonts(ascii=Times New Roman, eastAsiaTheme=majorEastAsia, hAnsi=Times New Roman, cstheme=majorBidi), b(val=0), bCs, i(val=0), iCs, color(val=000000, themeColor=text1), kern(val=0), sz(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ Знак** (`a7`) `rPr(kern(val=0), ligatures(val=none))`
- **ГОСТ основной** (`a8`) `pPr(spacing(after=0, line=360, lineRule=auto), ind(firstLine=709), jc(val=both))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), sz(val=28), szCs(val=28))`
- **ГОСТ основной Знак** (`a9`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **ГОСТ1** (`11`) Собственные свойства форматирования не заданы.
- **Heading 5 Char** (`Heading5Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), color(val=0A2F40, themeColor=accent1, themeShade=7F), kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 6 Char** (`Heading6Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), i, iCs, color(val=0A2F40, themeColor=accent1, themeShade=7F), kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 7 Char** (`Heading7Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), i, iCs, color(val=404040, themeColor=text1, themeTint=BF), kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 8 Char** (`Heading8Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), color(val=404040, themeColor=text1, themeTint=BF), kern(val=0), sz(val=20), szCs(val=20), lang(bidi=ar-SA), ligatures(val=none))`
- **Heading 9 Char** (`Heading9Char`) `rPr(rFonts(asciiTheme=majorHAnsi, eastAsiaTheme=majorEastAsia, hAnsiTheme=majorHAnsi, cstheme=majorBidi), i, iCs, color(val=404040, themeColor=text1, themeTint=BF), kern(val=0), sz(val=20), szCs(val=20), lang(bidi=ar-SA), ligatures(val=none))`
- **TOC Heading** (`TOCHeading`) `pPr(outlineLvl(val=9))` · `rPr(lang(eastAsia=ru-RU))`
- **Placeholder Text** (`PlaceholderText`) `rPr(color(val=808080))`
- **HTML Code** (`HTMLCode`) `rPr(rFonts(ascii=Courier New, eastAsia=Times New Roman, hAnsi=Courier New, cs=Courier New), sz(val=20), szCs(val=20))`
- **footer** (`Footer`) `pPr(tabs(tab(val=center, pos=4677), tab(val=right, pos=9355)), spacing(after=0, line=240, lineRule=auto))`
- **Footer Char** (`FooterChar`) `rPr(kern(val=0), lang(bidi=ar-SA), ligatures(val=none))`
- **Normal (Web)** (`NormalWeb`) `pPr(spacing(before=100, beforeAutospacing=1, after=100, afterAutospacing=1, line=240, lineRule=auto))` · `rPr(rFonts(ascii=Times New Roman, eastAsia=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), sz(val=24), szCs(val=24), lang(eastAsia=ru-RU))`
- **toc 1** (`TOC1`) `pPr(tabs(tab(val=left, pos=426), tab(val=right, leader=dot, pos=9628)), spacing(after=100))` · `rPr(rFonts(ascii=Times New Roman, eastAsiaTheme=minorEastAsia, hAnsi=Times New Roman, cs=Times New Roman), b, bCs, iCs, noProof, sz(val=28), szCs(val=28), lang(eastAsia=ru-RU))`
- **toc 2** (`TOC2`) `pPr(spacing(after=100), ind(left=220))` · `rPr(rFonts(eastAsiaTheme=minorEastAsia, cs=Times New Roman), lang(eastAsia=ru-RU))`
- **toc 3** (`TOC3`) `pPr(spacing(after=100), ind(left=440))` · `rPr(rFonts(eastAsiaTheme=minorEastAsia, cs=Times New Roman), lang(eastAsia=ru-RU))`
- **toc 4** (`TOC4`) `pPr(spacing(after=100), ind(left=660))`
- **Стиль ГОСТ** (`aa`) `pPr(spacing(after=0, line=360, lineRule=auto), ind(firstLine=709), jc(val=both))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), kern(val=2), sz(val=28), ligatures(val=standardContextual))`
- **Стиль ГОСТ Знак** (`ab`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), sz(val=28), lang(bidi=ar-SA))`
- **Подпись рисунков** (`ac`) `pPr(jc(val=center))` · `rPr(sz(val=24))`
- **Подпись рисунков Знак** (`ad`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), sz(val=24), lang(bidi=ar-SA))`
- **Table Grid** (`TableGrid`) `pPr(spacing(after=0, line=240, lineRule=auto))` · `rPr(kern(val=0), lang(bidi=ar-SA), ligatures(val=none))` · `tblPr(tblBorders(top(val=single, sz=4, space=0, color=auto), left(val=single, sz=4, space=0, color=auto), bottom(val=single, sz=4, space=0, color=auto), right(val=single, sz=4, space=0, color=auto), insideH(val=single, sz=4, space=0, color=auto), insideV(val=single, sz=4, space=0, color=auto)))`
- **Strong** (`Strong`) `rPr(b, bCs)`
- **Раздел** (`a3`) `pPr(numPr(numId(val=17)), spacing(after=0, line=360, lineRule=auto), contextualSpacing, outlineLvl(val=0))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), b, kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Раздел Знак** (`ae`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), b, kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Структурный заголовок** (`a2`) `pPr(pageBreakBefore, numPr(numId(val=6)), spacing(after=240, line=360, lineRule=auto), ind(left=357, hanging=357), contextualSpacing, jc(val=center))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), b, kern(val=0), sz(val=28), szCs(val=28), lang(val=en-US, bidi=ar-SA), ligatures(val=none))`
- **Структурный заголовок Знак** (`af`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), b, kern(val=0), sz(val=28), szCs(val=28), lang(val=en-US, bidi=ar-SA), ligatures(val=none))`
- **Подпись рисунка** (`af0`) `pPr(widowControl(val=0), spacing(after=120, line=240, lineRule=auto), contextualSpacing, jc(val=center))` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), kern(val=0), sz(val=24), lang(bidi=ar-SA), ligatures(val=none))`
- **Подпись рисунка Знак** (`af1`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), kern(val=0), sz(val=24), lang(bidi=ar-SA), ligatures(val=none))`
- **Подпись таблицы** (`af2`) `pPr(keepNext, widowControl(val=0), spacing(after=0, line=240, lineRule=auto), contextualSpacing)` · `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), kern(val=0), sz(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Подпись таблицы Знак** (`af3`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), kern(val=0), sz(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Unresolved Mention** (`UnresolvedMention`) `rPr(color(val=605E5C), shd(val=clear, color=auto, fill=E1DFDD))`
- **Программный код** (`af4`) `pPr(spacing(after=0, line=360, lineRule=auto), contextualSpacing)` · `rPr(rFonts(ascii=Courier New, hAnsi=Courier New, cs=Times New Roman), kern(val=0), sz(val=24), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Программный код Знак** (`af5`) `rPr(rFonts(ascii=Courier New, hAnsi=Courier New, cs=Times New Roman), kern(val=0), sz(val=24), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **FollowedHyperlink** (`FollowedHyperlink`) `rPr(color(val=96607D, themeColor=followedHyperlink), u(val=single))`
- **Раздел 1.2** (`12`) `pPr(numPr(ilvl(val=1)), outlineLvl(val=1))`
- **Раздел 1.2 Знак** (`120`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), b, kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Раздел 1.3.1** (`131`) `pPr(numPr(ilvl(val=2)), outlineLvl(val=2))`
- **Раздел 1.3.1 Знак** (`1310`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman, cs=Times New Roman), b, kern(val=0), sz(val=28), szCs(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **Grid Table Light** (`TableGridLight`) `pPr(spacing(after=0, line=240, lineRule=auto))` · `tblPr(tblBorders(top(val=single, sz=4, space=0, color=BFBFBF, themeColor=background1, themeShade=BF), left(val=single, sz=4, space=0, color=BFBFBF, themeColor=background1, themeShade=BF), bottom(val=single, sz=4, space=0, color=BFBFBF, themeColor=background1, themeShade=BF), right(val=single, sz=4, space=0, color=BFBFBF, themeColor=background1, themeShade=BF), insideH(val=single, sz=4, space=0, color=BFBFBF, themeColor=background1, themeShade=BF), insideV(val=single, sz=4, space=0, color=BFBFBF, themeColor=background1, themeShade=BF)))`
- **Рисунок** (`a4`) `pPr(numPr(numId(val=26)), spacing(after=240, line=240, lineRule=auto), ind(right=0), jc(val=center))` · `rPr(sz(val=24))`
- **Рисунок номер** (`a1`) `pPr(numPr(numId(val=27)), spacing(after=160, line=240, lineRule=auto), ind(right=0), jc(val=center))` · `rPr(sz(val=24))`
- **Рисунок номер Знак** (`af6`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), kern(val=0), sz(val=24), lang(bidi=ar-SA), ligatures(val=none))`
- **Сетка таблицы1** (`13`) `pPr(spacing(after=0, line=240, lineRule=auto))` · `rPr(rFonts(eastAsia=MS Mincho), kern(val=0), lang(val=en-US, bidi=ar-SA), ligatures(val=none))` · `tblPr(tblBorders(top(val=single, sz=4, space=0, color=auto), left(val=single, sz=4, space=0, color=auto), bottom(val=single, sz=4, space=0, color=auto), right(val=single, sz=4, space=0, color=auto), insideH(val=single, sz=4, space=0, color=auto), insideV(val=single, sz=4, space=0, color=auto)))`
- **Сетка таблицы2** (`2`) `pPr(spacing(after=0, line=240, lineRule=auto))` · `rPr(rFonts(eastAsia=MS Mincho), kern(val=0), lang(val=en-US, bidi=ar-SA), ligatures(val=none))` · `tblPr(tblBorders(top(val=single, sz=4, space=0, color=auto), left(val=single, sz=4, space=0, color=auto), bottom(val=single, sz=4, space=0, color=auto), right(val=single, sz=4, space=0, color=auto), insideH(val=single, sz=4, space=0, color=auto), insideV(val=single, sz=4, space=0, color=auto)))`
- **Таблица номер** (`a`) `pPr(numPr(numId(val=28)), spacing(line=240, lineRule=auto), ind(left=0, right=0, firstLine=0))`
- **Таблица номер Знак** (`af7`) `rPr(rFonts(ascii=Times New Roman, hAnsi=Times New Roman), kern(val=0), sz(val=28), lang(bidi=ar-SA), ligatures(val=none))`
- **annotation reference** (`CommentReference`) `rPr(sz(val=16), szCs(val=16))`
- **annotation text** (`CommentText`) `pPr(spacing(line=240, lineRule=auto))` · `rPr(sz(val=20), szCs(val=20))`
- **Comment Text Char** (`CommentTextChar`) `rPr(kern(val=0), sz(val=20), szCs(val=20), lang(bidi=ar-SA), ligatures(val=none))`
- **annotation subject** (`CommentSubject`) `rPr(b, bCs)`
- **Comment Subject Char** (`CommentSubjectChar`) `rPr(b, bCs, kern(val=0), sz(val=20), szCs(val=20), lang(bidi=ar-SA), ligatures(val=none))`

## Нумерация

В исходном пакете 27 схем и 29 экземпляров списков. Форматы уровней и переопределения доступны через команду `inspect`.
