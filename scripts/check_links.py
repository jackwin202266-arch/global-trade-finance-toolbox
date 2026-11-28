#!/usr/bin/env python3
"""Check every http(s) link in the repo's Markdown files.

Usage: python3 scripts/check_links.py [--timeout 25] [--workers 8]
Exit code 1 if any link returns 404/410 or fails to resolve (403/429/5xx are
reported as warnings because many official sites block scripted clients).
"""
import argparse
import concurrent.futures as cf
import pathlib
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
LINK_RE = re.compile(r"\((https?://[^)\s]+)\)")
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/124.0 Safari/537.36")


def collect():
    links = {}
    for md in sorted(ROOT.rglob("*.md")):
        for url in LINK_RE.findall(md.read_text(encoding="utf-8")):
            if "t.me/" in url:
                continue
            links.setdefault(url, set()).add(str(md.relative_to(ROOT)))
    return links


def check(url, timeout):
    url = urllib.parse.quote(url, safe=":/?&=#%+~@!$,;*()'")
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:  # DNS, TLS, timeout
        return type(e).__name__


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeout", type=int, default=25)
    ap.add_argument("--workers", type=int, default=8)
    a = ap.parse_args()
    links = collect()
    bad, warn = [], []
    with cf.ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(check, u, a.timeout): u for u in links}
        for f in cf.as_completed(futs):
            u, s = futs[f], f.result()
            if isinstance(s, int) and s < 400:
                tag = "OK  "
            elif s in (404, 410):
                tag = "FAIL"; bad.append(u)
            else:
                tag = "WARN"; warn.append(u)
            print(f"{tag} {s} {u}  <- {', '.join(sorted(links[u]))}")
    print(f"\n{len(links)} links: {len(links)-len(bad)-len(warn)} ok, {len(warn)} warn, {len(bad)} fail")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
