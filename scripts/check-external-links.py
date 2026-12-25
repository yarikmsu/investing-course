#!/usr/bin/env python3
"""Проверка внешних ссылок курса (раз в месяц и вручную, не на каждый PR).

Битой считается ссылка, если сервер ответил 404 или 410 либо домен не
найден. Остальные ответы (403, 429, 5xx, таймаут) — не ошибка: многие
сайты не пускают ботов. Они печатаются отдельно, их стоит открыть руками.
"""
import http.client
import re
import socket
import sys
import urllib.error
import urllib.request
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {"vendor", ".bundle", "node_modules", "_site", ".jekyll-cache"}
LINK = re.compile(r"\]\((https?://[^)\s]+)\)")
OWN = "https://yarikmsu.github.io/"
NO_SUCH_DOMAIN = {socket.EAI_NONAME, getattr(socket, "EAI_NODATA", socket.EAI_NONAME)}
AGENT = "Mozilla/5.0 (compatible; course-link-check)"


def collect():
    links = defaultdict(set)
    for lang in ("ru", "en"):
        for path in sorted((ROOT / lang).rglob("*.md")):
            rel = path.relative_to(ROOT)
            if SKIP_DIRS & set(rel.parts):
                continue
            for url in LINK.findall(path.read_text(encoding="utf-8")):
                url = url.split("#")[0]
                if not url.startswith(OWN):
                    links[url].add(rel.as_posix())
    return links


def check(url):
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    try:
        with urllib.request.urlopen(request, timeout=20) as reply:
            return "ok", reply.status
    except urllib.error.HTTPError as error:
        return ("dead" if error.code in (404, 410) else "unsure"), error.code
    except urllib.error.URLError as error:
        # Временный сбой DNS (EAI_AGAIN) — не повод считать домен исчезнувшим.
        gone = (isinstance(error.reason, socket.gaierror)
                and error.reason.errno in NO_SUCH_DOMAIN)
        return ("dead" if gone else "unsure"), error.reason
    except (OSError, http.client.HTTPException, ValueError) as error:
        return "unsure", error


def main():
    links = collect()
    with ThreadPoolExecutor(max_workers=16) as pool:
        results = dict(zip(links, pool.map(check, links)))
    for state, title in (("unsure", "⚠️  Проверьте вручную"), ("dead", "❌ Битая ссылка")):
        for url, (got, detail) in sorted(results.items()):
            if got == state:
                print(f"{title}: {url} ({detail}) — {', '.join(sorted(links[url]))}")
    dead = sum(1 for state, _ in results.values() if state == "dead")
    print(f"\nИтог: {len(links)} ссылок, битых: {dead}")
    return 1 if dead else 0


if __name__ == "__main__":
    sys.exit(main())
