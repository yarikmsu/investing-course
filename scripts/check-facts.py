#!/usr/bin/env python3
"""CI-гейт фактов: комиссии фондов и совпадение цифр в RU и EN.

Проверки (падают с exit 1):
  1. Комиссии. Если рядом с тикером указан expense ratio, он должен
     совпадать с таблицей «Expense ratios checked» в VERIFIED-FACTS.md.
  2. Цифры RU ↔ EN. Суммы в долларах и проценты на странице ru/X.md
     и en/X.md должны совпадать. Законные отличия (контент для россиян)
     перечислены в scripts/facts-allow.txt.
"""
import re
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOW = ROOT / "scripts" / "facts-allow.txt"
SKIP_DIRS = {"vendor", ".bundle", "node_modules", "_site", ".jekyll-cache"}
NUM = r"\d[\d.,]*"
SCALE = {"k": 10**3, "к": 10**3, "тыс": 10**3, "m": 10**6, "млн": 10**6, "million": 10**6,
         "b": 10**9, "bn": 10**9, "млрд": 10**9, "billion": 10**9,
         "t": 10**12, "трлн": 10**12, "trillion": 10**12}
# Диапазоны и списки берём целиком: «$2-10B», «0/15/20%», «4-4.5%».
MONEY = re.compile(
    rf"\$\s?({NUM}(?:[-–/]\$?{NUM})*)"
    r"(?:([KkКкMBT])(?!\w)|\s?(тыс|млн|млрд|трлн|bn|million|billion|trillion)(?!\w))?"
    rf"|({NUM}(?:[-–/]{NUM})*)\s?%")
# Меньше находок — значит, шаблон перестал видеть таблицы комиссий.
MIN_FEES = 60

def pages(lang):
    base = ROOT / lang
    return {p.relative_to(base).as_posix(): p.read_text(encoding="utf-8")
            for p in sorted(base.rglob("*.md"))
            if not SKIP_DIRS & set(p.relative_to(base).parts)}


def norm(num):
    num = num.rstrip(".,")
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", num):
        return Decimal(num.replace(",", ""))
    try:
        return Decimal(num.replace(",", "."))
    except InvalidOperation:  # «1.2.3» и подобное — не сумма
        return None


def figures(text):
    text = re.sub(r"\]\([^)]*\)|https?://\S+", " ", text)
    found = Counter()
    for money, letter, word, percent in MONEY.findall(text):
        scale = SCALE.get((letter or word).lower(), 1)
        for num in re.findall(NUM, money or percent):
            value = norm(num)
            if value is not None:
                value = format((value * scale).normalize(), "f")
                found["$" + value if money else value + "%"] += 1
    return found


def known_fees():
    fees = {}
    text = (ROOT / "VERIFIED-FACTS.md").read_text(encoding="utf-8")
    section = text.split("## Expense ratios checked", 1)[1].split("\n## ", 1)[0]
    for tickers, fee in re.findall(r"^\| ([A-Z, ]+) \| (0\.\d+)% \|", section, re.M):
        for t in tickers.split(","):
            fees[t.strip()] = fee
    return fees


def fee_mentions(text, tickers):
    """(строка, тикер, комиссия) — из таблиц, схем и фраз рядом с тикером."""
    one = r"\b(%s)\b" % "|".join(tickers)
    fee = r"(0[.,]\d{2})\s?%"
    near = [
        re.compile(one + r"[^\w\n%|]{1,30}" + fee),                             # VOO: 0.03%, VTI     0.03%
        re.compile(one + r"[^|\n%]{0,40}?expense ratio[^\d|\n]{0,10}" + fee, re.I),  # VOO has an expense ratio of
    ]
    back = re.compile(fee + r"\s?(?:\(|for |у |[ ←]{3,})" + one)                 # 0.18% for QQQ, 0.03% ← VTI
    label = re.compile(r"expense ratio|\bER\b|комисси|\bfees?\b", re.I)
    section, header = None, []
    for n, line in enumerate(text.splitlines(), 1):
        if re.match(r"#{1,2} ", line):
            m = re.findall(one, line)
            section = m[0] if len(m) == 1 else None
        found = {m for rx in near for m in rx.findall(line)}
        found |= {(t, f) for f, t in back.findall(line)}
        if line.lstrip().startswith("|"):
            cells = [c.strip(" *") for c in line.strip().strip("|").split("|")]
            header = header or cells
            for name, cell in zip(header, cells):
                m = re.fullmatch(fee, cell)
                if not m:
                    continue
                if cells[0] in tickers and label.search(name):      # | VTI | Vanguard | 0.03% |
                    found.add((cells[0], m[1]))
                elif label.search(cells[0]) and name in tickers:    # | Expense Ratio | 0.03% | 0.18% |
                    found.add((name, m[1]))
                elif label.search(cells[0]) and section and len(cells) == 2:
                    found.add((section, m[1]))                      # карточка фонда: раздел «## VOO»
        else:
            header = []
        for ticker, value in sorted(found):
            yield n, ticker, value.replace(",", ".")


def check_fees(errors):
    fees = known_fees()
    if not fees:
        errors.append("VERIFIED-FACTS.md: таблица комиссий не прочитана")
        return 0
    seen = 0
    for lang in ("ru", "en"):
        for rel, text in pages(lang).items():
            if rel == "CHANGELOG.md":  # история: там остаются прошлые комиссии
                continue
            for n, ticker, fee in fee_mentions(text, fees):
                seen += 1
                if fee != fees[ticker]:
                    errors.append(f"{lang}/{rel}:{n}: {ticker} {fee}%, в VERIFIED-FACTS.md {fees[ticker]}%")
    if seen < MIN_FEES:
        errors.append(f"найдено комиссий: {seen}, ожидалось не меньше {MIN_FEES} — проверьте шаблоны fee_mentions")
    return seen


def check_figures(errors):
    allow = {}
    for line in ALLOW.read_text(encoding="utf-8").splitlines():
        line = line.split("#", 1)[0].strip()
        if line:
            lang, rel, fig, count = line.split()
            allow[lang, rel, fig] = int(count)
    ru, en = pages("ru"), pages("en")
    for rel in sorted(set(ru) & set(en)):
        a, b = figures(ru[rel]), figures(en[rel])
        for lang, diff in (("ru", a - b), ("en", b - a)):
            for fig, count in sorted(diff.items()):
                if allow.get((lang, rel, fig)) != count:
                    errors.append(f"{rel}: {fig} встречается в {lang}/ на {count} больше, чем в другой версии")


def main():
    errors = []
    seen = check_fees(errors)
    check_figures(errors)
    for e in errors:
        print(f"❌ FAIL: {e}")
    print(f"\nИтог: {len(errors)} ошибок, проверено комиссий: {seen}")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
