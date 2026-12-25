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
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOW = ROOT / "scripts" / "facts-allow.txt"
SKIP_DIRS = {"vendor", ".bundle", "node_modules", "_site", ".jekyll-cache"}
MONEY = re.compile(r"\$\s?(\d[\d.,]*)([kк]\b)?|(\d[\d.,]*)\s?%")


def pages(lang):
    base = ROOT / lang
    return {p.relative_to(base).as_posix(): p.read_text(encoding="utf-8")
            for p in sorted(base.rglob("*.md"))
            if not SKIP_DIRS & set(p.relative_to(base).parts)}


def norm(num):
    num = num.rstrip(".,")
    if re.fullmatch(r"\d{1,3}(,\d{3})+(\.\d+)?", num):
        return num.replace(",", "")
    return num.replace(",", ".")


def figures(text):
    text = re.sub(r"\]\([^)]*\)|https?://\S+", " ", text)
    return Counter(("$" + norm(a) + ("000" if k and "." not in a else k)) if a else (norm(b) + "%")
                   for a, k, b in MONEY.findall(text))


def known_fees():
    fees = {}
    text = (ROOT / "VERIFIED-FACTS.md").read_text(encoding="utf-8")
    section = text.split("## Expense ratios checked", 1)[1].split("\n## ", 1)[0]
    for tickers, fee in re.findall(r"^\| ([A-Z, ]+) \| (0\.\d+)% \|", section, re.M):
        for t in tickers.split(","):
            fees[t.strip()] = fee
    return fees


def check_fees(errors):
    fees = known_fees()
    if not fees:
        errors.append("VERIFIED-FACTS.md: таблица комиссий не прочитана")
    # тикер, затем до 12 знаков разметки без букв и цифр, затем 0.xx%
    rx = re.compile(r"\b(%s)\b[^\w\n%%]{1,12}(0[.,]\d{2})%%" % "|".join(fees))
    seen = 0
    for lang in ("ru", "en"):
        for rel, text in pages(lang).items():
            for n, line in enumerate(text.splitlines(), 1):
                for ticker, fee in rx.findall(line):
                    seen += 1
                    if fee.replace(",", ".") != fees[ticker]:
                        errors.append(f"{lang}/{rel}:{n}: {ticker} {fee}%, в VERIFIED-FACTS.md {fees[ticker]}%")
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
