#!/usr/bin/env python3
"""从已发布的 Telegraph 问答页生成 GitHub Pages 镜像（只读本地文件，不推送、不登录 GitHub）。

用法（在 toolbox-repo 根目录）：
  python3 scripts/build_qa_pages.py

只收录 docs/qa_topics.md 里状态为 used 且已有 Telegraph 链接的题目。
每页 canonical 指向百分号编码后的 Telegraph 原文 URL。
"""
from __future__ import annotations

import html
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import quote, urlsplit, urlunsplit

ROOT = Path(__file__).resolve().parents[1]
TGOPS = ROOT.parent
sys.path.insert(0, str(TGOPS / "scripts"))
import qa_pages as qp  # noqa: E402

CFG_PATH = ROOT / "pages.json"
CHANNEL_NAME = "环球出海直通车"
BOT_NAME = "Huanqiuchuhai_bot"

# 内联样式：干净阅读页，不依赖外部字体或 JS
CSS = """
:root { --fg:#1a1a1a; --muted:#555; --bg:#fbfaf7; --card:#fff; --line:#e6e2d8; --link:#0b5cab; --accent:#b8860b; }
* { box-sizing:border-box; }
html { font-size:18px; }
body { margin:0; background:var(--bg); color:var(--fg); font-family:"Noto Sans SC","Source Han Sans SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif; line-height:1.75; }
header, main, footer { width:min(44rem, calc(100% - 2rem)); margin:0 auto; }
header { padding:1.6rem 0 0.6rem; border-bottom:1px solid var(--line); }
header a { color:var(--fg); text-decoration:none; }
header .brand { font-weight:650; letter-spacing:0.02em; }
header .sub { color:var(--muted); font-size:0.92rem; margin:0.2rem 0 0; }
main { padding:1.4rem 0 3rem; }
article, .list { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:1.4rem 1.5rem 1.8rem; }
h1 { font-size:1.55rem; line-height:1.35; margin:0 0 0.8rem; }
h2 { font-size:1.18rem; margin:1.6rem 0 0.6rem; }
h3 { font-size:1.05rem; margin:1.2rem 0 0.4rem; }
p, li { margin:0.55rem 0; }
blockquote { margin:0 0 1.1rem; padding:0.2rem 0 0.2rem 0.9rem; border-left:3px solid var(--accent); color:#333; }
a { color:var(--link); }
.meta { color:var(--muted); font-size:0.88rem; margin:0 0 1rem; }
.cta { margin:1.6rem 0 0; padding:1rem 1.1rem; background:#f4f1ea; border-radius:10px; }
.cta p { margin:0.3rem 0; }
.cta .btns { display:flex; flex-wrap:wrap; gap:0.6rem; margin-top:0.7rem; }
.cta a.btn { display:inline-block; text-decoration:none; background:#1a1a1a; color:#fff; border-radius:8px; padding:0.4rem 0.8rem; font-size:0.95rem; }
.cta a.btn.alt { background:#0b5cab; }
.note { color:var(--muted); font-size:0.88rem; margin-top:1.2rem; }
footer { color:var(--muted); font-size:0.85rem; padding:0 0 2rem; }
ul.pages { list-style:none; padding:0; margin:0; }
ul.pages li { border-top:1px solid var(--line); padding:0.85rem 0; }
ul.pages li:first-child { border-top:0; }
ul.pages .cat { color:var(--muted); font-size:0.85rem; }
"""

INLINE_RE = re.compile(
    r"(\*\*[^*]+\*\*|`[^`]+`|\[[^\]]+\]\([^)]+\)|https?://[^\s）)\]]+)"
)


def load_cfg() -> dict:
    return json.loads(CFG_PATH.read_text("utf-8"))


def base_url(cfg: dict) -> str:
    return (cfg.get("base_url") or "").rstrip("/")


def encode_telegraph(url: str) -> str:
    """把 Telegraph URL 的路径做百分号编码，保留 / - _ . ~。"""
    if not url:
        return url
    p = urlsplit(url.strip())
    path = quote(p.path, safe="/-_.~")
    return urlunsplit((p.scheme or "https", p.netloc or "telegra.ph", path, p.query, p.fragment))


def inline_md(text: str) -> str:
    parts = []
    last = 0
    for m in INLINE_RE.finditer(text):
        parts.append(html.escape(text[last:m.start()]))
        token = m.group(0)
        if token.startswith("**") and token.endswith("**"):
            parts.append(f"<strong>{inline_md(token[2:-2])}</strong>")
        elif token.startswith("`") and token.endswith("`"):
            parts.append(f"<code>{html.escape(token[1:-1])}</code>")
        elif token.startswith("[") and "](" in token:
            label, url = token[1:].split("](", 1)
            url = url[:-1]
            parts.append(f'<a href="{html.escape(url, quote=True)}">{inline_md(label)}</a>')
        else:
            parts.append(f'<a href="{html.escape(token, quote=True)}">{html.escape(token)}</a>')
        last = m.end()
    parts.append(html.escape(text[last:]))
    return "".join(parts)


def md_to_html(md: str) -> str:
    lines = md.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    i = 0
    in_list = False

    def close_list():
        nonlocal in_list
        if in_list:
            out.append("</ul>")
            in_list = False

    while i < len(lines):
        line = lines[i]
        if not line.strip():
            close_list()
            i += 1
            continue
        if line.startswith("# "):
            close_list()
            # 标题已在 <h1> 里输出，正文里跳过首个一级标题
            if not any("<h1" in x for x in out):
                i += 1
                continue
            out.append(f"<h1>{inline_md(line[2:].strip())}</h1>")
            i += 1
            continue
        if line.startswith("## "):
            close_list()
            out.append(f"<h2>{inline_md(line[3:].strip())}</h2>")
            i += 1
            continue
        if line.startswith("### "):
            close_list()
            out.append(f"<h3>{inline_md(line[4:].strip())}</h3>")
            i += 1
            continue
        if line.startswith("> "):
            close_list()
            buf = [line[2:]]
            i += 1
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(lines[i][2:])
                i += 1
            out.append("<blockquote><p>" + "<br>\n".join(inline_md(x) for x in buf) + "</p></blockquote>")
            continue
        if re.match(r"^- ", line):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline_md(line[2:].strip())}</li>")
            i += 1
            continue
        close_list()
        buf = [line]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{1,3} |>- |\- )", lines[i]) and not lines[i].startswith("> "):
            buf.append(lines[i])
            i += 1
        out.append("<p>" + "<br>\n".join(inline_md(x) for x in buf) + "</p>")
    close_list()
    return "\n".join(out)


def page_shell(title: str, canonical: str, body: str, cfg: dict, crumb: str = "", *, page_url: str = "", invite: str = "", og_slug: str = "", og_desc: str = "") -> str:
    base = base_url(cfg)
    home = base + "/"
    qa_home = base + "/qa/"
    chan = invite or cfg["channel_url"]
    kit = cfg["kit_url"]
    share = page_url or home
    desc = og_desc or f"{title} —— 环球出海直通车整理的免费问答，只引用官方页面。"
    og_img = f"{base}/og/{og_slug}.png" if og_slug else f"{base}/og/home.png"
    crumb_html = crumb or f'<a href="{html.escape(home)}">首页</a> · <a href="{html.escape(base)}/tools/fx.html">汇率</a> · <a href="{html.escape(base)}/tools/freight.html">运费</a> · <a href="{html.escape(base)}/tools/btc.html">BTC</a> · <a href="{html.escape(qa_home)}">出海基建问答</a>'
    og = f"""  <meta property="og:type" content="website">
  <meta property="og:site_name" content="环球出海直通车">
  <meta property="og:title" content="{html.escape(title)}">
  <meta property="og:description" content="{html.escape(desc)}">
  <meta property="og:image" content="{html.escape(og_img, quote=True)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{html.escape(share, quote=True)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{html.escape(title)}">
  <meta name="twitter:description" content="{html.escape(desc)}">
  <meta name="twitter:image" content="{html.escape(og_img, quote=True)}">
"""
    cta_text = "每天出海要闻和汇率/运费更新：加入 Telegram 频道"
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)}</title>
  <link rel="canonical" href="{html.escape(canonical, quote=True)}">
  <meta name="description" content="{html.escape(desc)}">
{og}  <style>{CSS}</style>
</head>
<body>
  <header>
    <div class="brand"><a href="{html.escape(home)}">{CHANNEL_NAME}｜外贸与跨境收付款</a></div>
    <p class="sub">{crumb_html}</p>
  </header>
  <main>
    {body}
    <section class="cta">
      <p>{cta_text}</p>
      <div class="btns">
        <a class="btn" href="{html.escape(chan, quote=True)}">加入 Telegram 频道</a>
        <a class="btn alt" href="{html.escape(kit, quote=True)}">订阅领资料包</a>
      </div>
    </section>
  </main>
  <footer>
    本页仅为公开资料整理，不构成法律、税务或投资建议。政策以各官方网站实时信息为准。
  </footer>
</body>
</html>
"""


def published_topics(cfg: dict):
    topics_path = (ROOT / cfg.get("topics_file", "../docs/qa_topics.md")).resolve()
    pages_dir = (ROOT / cfg.get("pages_dir", "../docs/qa_pages")).resolve()
    out = []
    for t in qp.load_topics(topics_path):
        if (t.status or "").strip() != "used":
            continue
        if not (t.url or "").strip():
            continue
        src = pages_dir / f"{t.slug}.md"
        if not src.exists():
            raise FileNotFoundError(f"已发布题目缺少正文：{src}")
        out.append((t, src))
    return out


def cta_ok(html_text: str, cfg: dict, invite: str = "") -> bool:
    chan_ok = (invite and invite in html_text) or cfg["channel_url"] in html_text
    return chan_ok and cfg["kit_url"] in html_text


def build(cfg: dict | None = None) -> dict:
    cfg = cfg or load_cfg()
    base = base_url(cfg)
    if not base:
        raise ValueError("pages.json 缺少 base_url")
    today = date.today().isoformat()
    items = published_topics(cfg)
    if not items:
        raise ValueError("没有状态为 used 且已有 Telegraph 链接的问答页")

    qa_dir = ROOT / "qa"
    qa_dir.mkdir(parents=True, exist_ok=True)
    built = []

    for topic, src in items:
        raw = src.read_text("utf-8")
        check_date = topic.published or today
        raw = raw.replace("{check_date}", check_date)
        issues = qp.compliance_issues(raw)
        # 正文里提及「黑卡」等若是劝退语境，qa_pages.compliance_issues 会标记；镜像页沿用同一规则
        if issues:
            # 与发布脚本一致：不合规则拒绝生成
            raise ValueError(f"{topic.slug} 不合规：{'；'.join(issues)}")
        title = topic.title or src.read_text("utf-8").splitlines()[0].lstrip("# ").strip()
        canonical = encode_telegraph(topic.url)
        article = md_to_html(raw)
        meta = (
            f'<p class="meta">分类：{html.escape(topic.category)} · 发布日期：{html.escape(topic.published or check_date)}'
            f' · <a href="{html.escape(canonical, quote=True)}">Telegraph 原文</a></p>'
        )
        note = (
            f'<p class="note">本页是 Telegraph 原文的镜像，方便搜索引擎收录。权威版本以'
            f'<a href="{html.escape(canonical, quote=True)}">原文</a>为准。核对日期 {html.escape(check_date)}。</p>'
        )
        body = f"<article><h1>{html.escape(title)}</h1>\n{meta}\n{article}\n{note}</article>"
        tool_links = cfg.get("tool_links") or {}
        slug_key = {"wise-account": "ch_tool_wise", "esim-vs-number": "ch_tool_esim"}.get(topic.slug)
        invite = tool_links.get(slug_key or "") or ""
        og_slug = {"wise-account": "wise", "esim-vs-number": "esim"}.get(topic.slug, "")
        page_url = f"{base_url(cfg)}/qa/{topic.slug}.html"
        page = page_shell(title, canonical, body, cfg, page_url=page_url, invite=invite, og_slug=og_slug)
        if not cta_ok(page, cfg, invite=invite):
            raise ValueError(f"{topic.slug} 缺少频道或资料包 CTA")
        if f'<link rel="canonical" href="{html.escape(canonical, quote=True)}">' not in page and canonical not in page:
            raise ValueError(f"{topic.slug} 缺少 canonical")
        dest = qa_dir / f"{topic.slug}.html"
        dest.write_text(page, "utf-8")
        loc = f"{base}/qa/{topic.slug}.html"
        built.append({"slug": topic.slug, "title": title, "category": topic.category,
                      "published": topic.published or check_date, "loc": loc,
                      "canonical": canonical, "telegraph": topic.url, "path": str(dest.relative_to(ROOT))})

    # qa/index.html
    lis = []
    for it in built:
        lis.append(
            f'<li><div class="cat">{html.escape(it["category"])} · {html.escape(it["published"])}</div>'
            f'<a href="{html.escape(it["loc"])}">{html.escape(it["title"])}</a></li>'
        )
    qa_body = (
        "<article class=\"list\"><h1>出海基建问答</h1>"
        "<p class=\"meta\">只整理官方或行业公认的公开说明，不代办、不卖号、不加联盟链接。每篇只回答一个问题。</p>"
        f"<ul class=\"pages\">{''.join(lis)}</ul></article>"
    )
    qa_index = page_shell("出海基建问答", f"{base}/qa/", qa_body, cfg, crumb=f'<a href="{html.escape(base + "/")}">首页</a>')
    (qa_dir / "index.html").write_text(qa_index, "utf-8")

    # 根 index.html：问答入口 + 工具箱说明
    root_body = f"""
    <article class="list">
      <h1>出海与全球财经免费工具箱</h1>
      <p>一份只收官方或行业公认免费入口的外贸出海导航，以及已发布的出海基建问答镜像页。不卖课、不收费、不加联盟链接。</p>
      <p><a href="{html.escape(base + '/qa/')}">查看出海基建问答（{len(built)} 篇）</a></p>
      <ul class="pages">{''.join(lis)}</ul>
      <p class="note">完整官网目录、合同模板与专题指南见本仓库的 README 与 docs/。本站是仓库的 GitHub Pages 镜像，方便搜索引擎收录。</p>
    </article>
    """
    (ROOT / "index.html").write_text(page_shell("出海与全球财经免费工具箱", base + "/", root_body, cfg, crumb="首页"), "utf-8")

    # sitemap / robots / IndexNow key / .nojekyll
    urls = [
        (base + "/", today, "daily", "1.0"),
        (base + "/qa/", today, "daily", "0.8"),
    ]
    for it in built:
        urls.append((it["loc"], it["published"] or today, "weekly", "0.7"))
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for loc, lastmod, freq, prio in urls:
        sm.append("  <url>")
        sm.append(f"    <loc>{html.escape(loc)}</loc>")
        sm.append(f"    <lastmod>{html.escape(lastmod)}</lastmod>")
        sm.append(f"    <changefreq>{freq}</changefreq>")
        sm.append(f"    <priority>{prio}</priority>")
        sm.append("  </url>")
    sm.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(sm), "utf-8")

    robots = (
        "User-agent: *\n"
        "Allow: /\n"
        f"Sitemap: {base}/sitemap.xml\n"
    )
    (ROOT / "robots.txt").write_text(robots, "utf-8")

    key = cfg["indexnow_key"]
    if not re.fullmatch(r"[A-Za-z0-9\-]{8,128}", key):
        raise ValueError("pages.json 的 indexnow_key 格式不正确")
    (ROOT / f"{key}.txt").write_text(key + "\n", "utf-8")
    (ROOT / ".nojekyll").write_text("", "utf-8")

    return {"pages": built, "base_url": base, "count": len(built), "live": bool(cfg.get("live"))}


def main():
    info = build()
    print("built", info["count"], "qa pages; live=", info["live"], "base=", info["base_url"])
    for p in info["pages"]:
        print("-", p["slug"], p["loc"], "canonical=", p["canonical"])


if __name__ == "__main__":
    main()
