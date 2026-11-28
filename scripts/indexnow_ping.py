#!/usr/bin/env python3
"""向 IndexNow（api.indexnow.org）提交本站新 URL，加速 Bing / Yandex 发现。

默认 dry-run：只打印将要提交的 payload，不发网络请求。
只有在 GitHub Pages 已经能公开访问、并且 pages.json 里 live=true 时，
才可以加 --live 真正提交。上线前不要加 --live。

用法（在 toolbox-repo 根目录）：
  python3 scripts/indexnow_ping.py              # 预览，不发送
  python3 scripts/indexnow_ping.py --live       # 站点已上线后提交
  python3 scripts/indexnow_ping.py --url URL    # 只提交指定 URL（可重复）
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from urllib.parse import urlparse
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
CFG_PATH = ROOT / "pages.json"
SITEMAP = ROOT / "sitemap.xml"
ENDPOINT = "https://api.indexnow.org/indexnow"


def load_cfg() -> dict:
    return json.loads(CFG_PATH.read_text("utf-8"))


def sitemap_urls() -> list[str]:
    if not SITEMAP.exists():
        raise FileNotFoundError("找不到 sitemap.xml，请先运行 python3 scripts/build_qa_pages.py")
    tree = ET.parse(SITEMAP)
    ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
    urls = [n.text.strip() for n in tree.findall(".//sm:loc", ns) if n.text]
    if not urls:
        urls = [n.text.strip() for n in tree.findall(".//{http://www.sitemaps.org/schemas/sitemap/0.9}loc") if n.text]
    if not urls:
        # 无命名空间的容错
        urls = [n.text.strip() for n in tree.findall(".//loc") if n.text]
    return urls


def payload_for(cfg: dict, urls: list[str]) -> dict:
    base = (cfg.get("base_url") or "").rstrip("/")
    host = urlparse(base).netloc
    if not host:
        raise ValueError("pages.json 的 base_url 无效")
    key = cfg["indexnow_key"]
    key_loc = f"{base}/{key}.txt"
    return {
        "host": host,
        "key": key,
        "keyLocation": key_loc,
        "urlList": urls,
    }


def post(payload: dict) -> tuple[int, str]:
    import urllib.request
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=data,
        headers={"Content-Type": "application/json; charset=utf-8"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            body = resp.read().decode("utf-8", "replace")
            return resp.status, body
    except Exception as e:
        # urllib 把 4xx 也抛 HTTPError
        if hasattr(e, "code"):
            body = e.read().decode("utf-8", "replace") if hasattr(e, "read") else str(e)
            return int(e.code), body
        raise


def main():
    ap = argparse.ArgumentParser(description="IndexNow 提交（默认 dry-run）")
    ap.add_argument("--live", action="store_true", help="真正向 api.indexnow.org 提交；需 pages.json live=true")
    ap.add_argument("--url", action="append", default=[], help="只提交这些 URL，可重复。默认提交 sitemap 全部地址")
    ap.add_argument("--force", action="store_true", help="即使 live=false 也允许 --live（不推荐）")
    args = ap.parse_args()
    cfg = load_cfg()
    urls = args.url or sitemap_urls()
    if not urls:
        print("没有可提交的 URL", file=sys.stderr)
        return 2
    payload = payload_for(cfg, urls)
    print("endpoint", ENDPOINT)
    print("dry_run", not args.live)
    print("live_flag", bool(cfg.get("live")))
    print("payload", json.dumps(payload, ensure_ascii=False, indent=2))
    if not args.live:
        print("未发送。站点上线并把 pages.json 的 live 改为 true 后，再运行：python3 scripts/indexnow_ping.py --live")
        return 0
    if not cfg.get("live") and not args.force:
        print("拒绝发送：pages.json 的 live 仍为 false。GitHub Pages 可访问后再改 live=true。", file=sys.stderr)
        return 2
    status, body = post(payload)
    print("http", status)
    if body:
        print(body[:500])
    return 0 if status in (200, 202) else 1


if __name__ == "__main__":
    sys.exit(main())
