"""Offsets refer to the unmodified text. A replacement changes whitespace only."""
import re
from dataclasses import dataclass

NB = "\u00a0"
H = r"[ \u00a0\u202f]"
MONTH = r"(?:января|февраля|марта|апреля|мая|июня|июля|августа|сентября|октября|ноября|декабря)"
PREFIX_RU = "да г к М Г Т П Э З И Р К д с м мк н п ф а з и р к".split()
PREFIX_INT = "da h k M G T P E Z Y R Q d c m µ μ n p f a z y r q".split()
BASE_RU = "м г с А К моль кд Гц Н Па Дж Вт Кл В Ф Ом См Вб Тл Гн лм лк Бк Гр Зв кат л".split()
BASE_INT = "m g s A K mol cd Hz N Pa J W C V F Ω S Wb T H lm lx Bq Gy Sv kat L l".split()
SYMBOLS = set("мин ч сут т га эВ бар рад ср об/мин Б дБ дБА dB dBA min h d t ha eV bar rad sr % ‰ °C °С °/с °/s".split())
SYMBOLS.update("ppm Нп Np фон phon".split())
for prefixes, info_units in (
    (["", *"к М Г Т П Э З И Ки Ми Ги Ти Пи Эи Зи Йи".split()], ["бит", "байт", "Б"]),
    (["", *"k M G T P E Z Y Ki Mi Gi Ti Pi Ei Zi Yi".split()], ["bit", "byte", "B"]),
):
    SYMBOLS.update(p + unit for p in prefixes for unit in info_units)
for prefixes, bases in ((PREFIX_RU, BASE_RU), (PREFIX_INT, BASE_INT)):
    SYMBOLS.update(bases)
    SYMBOLS.update(p + b for p in prefixes for b in bases)
# Explicit common unit combinations can also match via their first symbol.
UNIT = "(?:" + "|".join(re.escape(s) for s in sorted(SYMBOLS, key=lambda x: (-len(x), x))) + ")"
EXPD = r"(?:[²³⁰¹⁴⁵⁶⁷⁸⁹⁻⁺]+|[23](?!\d))?"
# Allow only whitespace, punctuation, an exponent or a unit operator after the symbol.
END = r"(?=$|[\s,.;:!?)\]»/·×*−^-])"
VALUE = r"(?<![\w./])(?:[+−–-]?\d+(?:[.,]\d+)?|\((?:[+−-]?\d+(?:[.,/]\d+)?)(?:" + H + r"*±" + H + r"*[+−-]?\d+(?:[.,]\d+)?)?\))"
MEASURE = re.compile(VALUE + "(?P<gap>" + H + r"*)(?P<unit>" + UNIT + ")" + EXPD + END)
ANGLE = re.compile(VALUE + "(?P<gap>" + H + r"+)(?P<angle>[°′″])(?![СCFА-Яа-яA-Za-z/])")
SPLIT_TEMP = re.compile(VALUE + H + "*°" + H + r"+[CСF]\b")
INITIAL = r"[А-ЯЁ]\."
SURNAME = r"[А-ЯЁ][а-яё]{1,}(?:-[А-ЯЁ][а-яё]+)?"
EDITORIAL = {
    "initials": re.compile(r"(?<!\w)(?:" + INITIAL + "(?:" + H + "*" + INITIAL + ")?" + H + "+" + SURNAME + "|" + SURNAME + ",?" + H + "+" + INITIAL + "(?:" + H + "*" + INITIAL + ")?|" + INITIAL + H + "+" + INITIAL + r")(?!\w)"),
    "label": re.compile(r"(?<!\w)(?:№|§|пп?\.|подп\.|ст\.|рис\.|табл\.|стр\.|[Сс]\.|ч\.|разд\.|рисунок|рисунка|рисунке|таблица|таблице|таблицы|приложение|глава|раздел)" + H + r"+(?=\d)", re.I),
    "standard": re.compile(r"(?<!\w)ГОСТ(?:" + H + r"+(?:Р|ISO|ИСО|МЭК))*" + H + r"+(?=\d)"),
    "date": re.compile(r"(?<!\d)(?:0?[1-9]|[12]\d|3[01])" + H + "+" + MONTH + "(?:" + H + r"+\d{4})?\b", re.I),
    "year": re.compile(r"(?<!\d)\d{4}" + H + r"+гг?\."),
    "money": re.compile(r"(?<=\d)" + H + r"+(?:₽|€|\$|руб\.|коп\.|тыс\.|млн|млрд|рублей|рубля|рубль|RUB|USD|EUR|CNY|GBP|JPY|CHF)(?!\w)"),
    "digit-groups": re.compile(r"(?<![\w./-])\d{1,3}(?:" + H + r"+\d{3})+(?![\w./-])"),
    "short-word": re.compile(r"(?<![\w.-])(?:в|к|с|у|о|и|а|во|со|из|на|по|от|до|за|об|не)" + H + r"+(?=[А-ЯЁа-яёA-Za-z0-9«(])", re.I),
    "abbreviation": re.compile(r"(?<!\w)(?:т\." + H + r"+[екндп]\.|и" + H + r"+т\." + H + r"+[дп]\.)", re.I),
}
PROTECTED = re.compile(r"(?:[a-z][a-z0-9+.-]*://|www\.)\S+|\b[\w.+-]+@[\w.-]+\.\w+|(?<!\w)[A-Za-z]:[\\/]\S+|\x60[^\x60]*\x60", re.I)

@dataclass(frozen=True)
class Edit:
    start: int
    end: int
    new: str
    rule: str

def plan(text, editorial=False, normalize=False):
    edits = {}
    warnings = []
    offset = 0

    def segment(chunk, base):
        ambiguous = set()
        def replace(start, end, new, rule):
            edits.setdefault((base + start, base + end), Edit(base + start, base + end, new, rule))

        for match in MEASURE.finditer(chunk):
            unit = match["unit"]
            gap = match["gap"]
            after = chunk[match.end():]
            # In prose «с» can be a preposition, and «г.» can denote a year.
            initial = len(unit)==1 and unit.isupper() and re.match(r"\." + H + r"*(?:[А-ЯЁ]\.|[А-ЯЁ][а-яё])", after)
            if initial or (unit == "с" and re.match(H + r"+[А-Яа-яЁё]", after)) or (unit == "г" and after.startswith(".")):
                ambiguous.add(match.start("unit"))
                warnings.append(("ambiguous-unit", base + match.start()))
                continue
            if gap in (NB, "\u202f"):
                continue
            if gap == " " or normalize:
                replace(*match.span("gap"), NB, "value-unit")
            else:
                warnings.append(("unit-spacing", base + match.start()))
        for match in SPLIT_TEMP.finditer(chunk):
            warnings.append(("temperature-symbol", base + match.start()))
        for match in ANGLE.finditer(chunk):
            if match["angle"] == "°" and re.match(H + r"+[CСF]\b", chunk[match.end():]):
                continue
            elif normalize:
                replace(*match.span("gap"), "", "plane-angle")
            else:
                warnings.append(("plane-angle", base + match.start()))
        if editorial:
            for rule, pattern in EDITORIAL.items():
                for match in pattern.finditer(chunk):
                    if rule == "short-word" and match.start() in ambiguous:
                        continue
                    # Keep alignment padding; editorial mode only replaces isolated spaces.
                    for space in re.finditer(r"(?<![ \u00a0\u202f]) (?![ \u00a0\u202f])", match.group()):
                        i = match.start() + space.start()
                        replace(i, i + 1, NB, rule)

    for protected in PROTECTED.finditer(text):
        segment(text[offset:protected.start()], offset)
        offset = protected.end()
    segment(text[offset:], offset)
    return sorted(edits.values(), key=lambda e: (e.start, e.end)), warnings
