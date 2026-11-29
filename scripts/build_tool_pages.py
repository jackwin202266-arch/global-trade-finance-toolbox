#!/usr/bin/env python3
"""生成工具箱网页版：统一模板 OG 图、汇率/运费/BTC 工具页，并把各页专属邀请链接写入 CTA。

在 toolbox-repo 根目录运行：
  python3 scripts/build_tool_pages.py

不推送、不打印密钥。邀请链接从本仓库 pages.json 的 tool_links 读取，
缺失时再从 tg-ops 的 growth_links 读取（只读）。
"""
from __future__ import annotations

import html
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
TGOPS = ROOT.parent
CFG_PATH = ROOT / "pages.json"
FONT_REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
FONT_BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
SC_INDEX = 2
TZ5 = timezone(timedelta(hours=5))

# 统一视觉：深墨绿底 + 亮绿强调，工具名是唯一变化项
BG_TOP = (7, 28, 18)
BG_BOT = (10, 48, 28)
ACCENT = (46, 204, 113)
GOLD = (212, 175, 55)
WHITE = (245, 248, 246)
MUTED = (170, 200, 180)

PAGES = [
    {
        "key": "ch_tool_home",
        "slug": "home",
        "path": "index.html",
        "og_title": "出海与全球财经免费工具箱",
        "og_desc": "免费查汇率、海运运价和 BTC 行情，还有出海问答。不收费，不加联盟链接。",
        "headline": "出海与全球财经免费工具箱",
        "kicker": "环球出海直通车",
    },
    {
        "key": "ch_tool_fx",
        "slug": "fx",
        "path": "tools/fx.html",
        "og_title": "汇率查询｜出海与全球财经免费工具箱",
        "og_desc": "人民币中间价、离岸人民币，以及巴基斯坦、马来西亚、印度等出海目标市场兑美元汇率。",
        "headline": "汇率查询",
        "kicker": "人民币 · 离岸人民币 · 出海目标市场",
    },
    {
        "key": "ch_tool_freight",
        "slug": "freight",
        "path": "tools/freight.html",
        "og_title": "运费查询｜出海与全球财经免费工具箱",
        "og_desc": "SCFI、CCFI、BDI 海运运价指数及主要航线，来源上海航运交易所与波罗的海交易所。",
        "headline": "运费查询",
        "kicker": "SCFI · CCFI · BDI",
    },
    {
        "key": "ch_tool_btc",
        "slug": "btc",
        "path": "tools/btc.html",
        "og_title": "BTC 行情｜出海与全球财经免费工具箱",
        "og_desc": "BTC、ETH 最新价与 24 小时涨跌，来源 CoinGecko。不构成投资建议。",
        "headline": "BTC 行情",
        "kicker": "BTC · ETH · 24 小时涨跌",
    },
    {
        "key": "ch_tool_wise",
        "slug": "wise",
        "path": "qa/wise-account.html",
        "og_title": "外贸人怎么开 Wise 账户（个人/企业条件）",
        "og_desc": "整理 Wise 帮助中心的公开说明：个人与企业开户条件。不代办，以官方页面为准。",
        "headline": "Wise 账户问答",
        "kicker": "出海基建问答",
    },
    {
        "key": "ch_tool_esim",
        "slug": "esim",
        "path": "qa/esim-vs-number.html",
        "og_title": "旅行 eSIM 和海外手机号有什么区别",
        "og_desc": "旅行上网卡和长期使用的海外手机号有何不同，只引用官方与公开资料。",
        "headline": "eSIM 与手机号",
        "kicker": "出海基建问答",
    },
]

CTA_TEXT = "每天出海要闻和汇率/运费更新：加入 Telegram 频道"
CHANNEL_NAME = "环球出海直通车｜外贸与跨境收付款"


def font(path, size):
    return ImageFont.truetype(path, size, index=SC_INDEX)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def make_og(headline: str, kicker: str, dest: Path):
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), BG_BOT)
    px = img.load()
    for y in range(H):
        c = lerp(BG_TOP, BG_BOT, y / (H - 1))
        for x in range(W):
            px[x, y] = c
    d = ImageDraw.Draw(img)
    # 左侧强调条
    d.rectangle((0, 0, 16, H), fill=ACCENT)
    # 顶部细金线
    d.rectangle((16, 72, W, 76), fill=GOLD)
    f_small = font(FONT_REG, 32)
    f_hero = font(FONT_BOLD, 92)
    f_kick = font(FONT_REG, 36)
    f_foot = font(FONT_REG, 28)
    d.text((72, 96), "环球出海直通车", font=f_small, fill=GOLD)
    # 自动缩小过长标题
    size = 92
    while size >= 56:
        f_hero = font(FONT_BOLD, size)
        bbox = d.textbbox((0, 0), headline, font=f_hero)
        if bbox[2] - bbox[0] <= W - 140:
            break
        size -= 4
    d.text((72, 210), headline, font=f_hero, fill=WHITE)
    d.text((72, 340), kicker, font=f_kick, fill=ACCENT)
    d.rectangle((72, 500, 280, 506), fill=ACCENT)
    d.text((72, 526), "出海与全球财经免费工具箱  ·  免费  ·  无广告", font=f_foot, fill=MUTED)
    dest.parent.mkdir(parents=True, exist_ok=True)
    img.save(dest, "PNG", optimize=True)
    return dest


def load_cfg():
    return json.loads(CFG_PATH.read_text("utf-8"))


def load_links(cfg: dict) -> dict:
    links = dict(cfg.get("tool_links") or {})
    missing = [p["key"] for p in PAGES if not links.get(p["key"])]
    if not missing:
        return links
    sys.path.insert(0, str(TGOPS))
    from tgops import db, growth, chlinks  # noqa: WPS433
    con = db.connect()
    for key in chlinks.TOOL_KEYS:
        url = growth.link_of(con, key)
        if url:
            links[key] = url
    return links


def snapshot() -> dict:
    sys.path.insert(0, str(TGOPS))
    from tgops import db, bottools, prices  # noqa: WPS433
    con = db.connect()
    now = datetime.now(TZ5).strftime("%Y-%m-%d %H:%M")
    rmb, cnh = bottools._rmb_block(con)
    fx_rows = []
    for code in bottools.FX_MARKETS:
        q = bottools._fx_market(con, code)
        if not q:
            continue
        fx_rows.append({
            "code": code,
            "name": bottools._fx_name(code),
            "value": q["value"],
            "value_txt": bottools._num(q["value"]),
            "d1": q["d1"],
            "d1_txt": bottools._arrow(q["d1"]) or "—",
            "date": q["date"],
        })
    # rmb lines already HTML; also structured
    def last(symbol, nd=4):
        pts = bottools._points(con, symbol)
        if not pts:
            return None
        d1 = bottools._pct(pts[-1][1], pts[-2][1]) if len(pts) > 1 else None
        return {"value": pts[-1][1], "date": pts[-1][0], "d1": d1,
                "d1_txt": bottools._arrow(d1) or "—", "txt": bottools._num(pts[-1][1], nd)}

    cny = last("USDCNYC", 4)
    cnh_s = last("USDCNH", 4)
    scfi = last("SCFI", 2)
    ccfi = last("CCFI", 2)
    bdi = last("BDI", 0)
    routes = []
    # CCFI routes if present in market
    route_map = [
        ("CCFI_EU", "欧洲"), ("CCFI_WCI", "美西"), ("CCFI_USEC", "美东"),
        ("CCFI_SEA", "东南亚"), ("CCFI_MED", "地中海"), ("CCFI_SA", "南美"),
        ("CCFI_ME", "波红"),
    ]
    # discover actual symbols
    syms = {r[0]: r[1] for r in con.execute("SELECT DISTINCT symbol, symbol FROM market") }
    # use freight_text parser fallback — read symbols used by bottools.freight_text
    freight_txt = bottools.freight_text(con)
    crypto = None
    try:
        crypto = prices.crypto()
    except Exception:
        crypto = None
    btc = bottools.btc_text(con)
    return {
        "at": now,
        "cny": cny,
        "cnh": cnh_s,
        "fx_rows": fx_rows,
        "scfi": scfi,
        "ccfi": ccfi,
        "bdi": bdi,
        "freight_text": freight_txt,
        "btc_text": btc,
        "crypto": crypto,
    }


def fmt_val(item, nd=None):
    if not item:
        return "暂缺"
    if nd is not None:
        return f"{item['value']:,.{nd}f}"
    return item.get("txt") or str(item["value"])


def arrow_class(d1):
    if d1 is None:
        return "flat"
    if abs(d1) < 0.005:
        return "flat"
    return "up" if d1 > 0 else "down"


COMMON_CSS = """
:root { --fg:#1a1a1a; --muted:#555; --bg:#fbfaf7; --card:#fff; --line:#e6e2d8; --link:#0b5cab; --accent:#b8860b; --up:#0a7a32; --down:#b42318; }
* { box-sizing:border-box; }
html { font-size:18px; }
body { margin:0; background:var(--bg); color:var(--fg); font-family:"Noto Sans SC","Source Han Sans SC","PingFang SC","Hiragino Sans GB","Microsoft YaHei",sans-serif; line-height:1.75; }
header, main, footer { width:min(46rem, calc(100% - 2rem)); margin:0 auto; }
header { padding:1.6rem 0 0.6rem; border-bottom:1px solid var(--line); }
header a { color:var(--fg); text-decoration:none; }
header .brand { font-weight:650; letter-spacing:0.02em; }
header .sub { color:var(--muted); font-size:0.92rem; margin:0.2rem 0 0; }
main { padding:1.4rem 0 3rem; }
article, .list, .panel { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:1.4rem 1.5rem 1.8rem; }
h1 { font-size:1.55rem; line-height:1.35; margin:0 0 0.8rem; }
h2 { font-size:1.18rem; margin:1.6rem 0 0.6rem; }
p, li { margin:0.55rem 0; }
a { color:var(--link); }
.meta { color:var(--muted); font-size:0.88rem; margin:0 0 1rem; }
.cta { margin:1.6rem 0 0; padding:1rem 1.1rem; background:#f4f1ea; border-radius:10px; }
.cta p { margin:0.3rem 0; }
.cta .btns { display:flex; flex-wrap:wrap; gap:0.6rem; margin-top:0.7rem; }
.cta a.btn { display:inline-block; text-decoration:none; background:#1a1a1a; color:#fff; border-radius:8px; padding:0.4rem 0.8rem; font-size:0.95rem; }
.note, footer { color:var(--muted); font-size:0.85rem; }
footer { padding:0 0 2rem; }
.grid { display:grid; grid-template-columns:repeat(auto-fit,minmax(9.5rem,1fr)); gap:0.8rem; margin:1rem 0 1.2rem; }
.kpi { background:#f4f1ea; border-radius:10px; padding:0.85rem 1rem; }
.kpi .label { color:var(--muted); font-size:0.82rem; }
.kpi .val { font-size:1.35rem; font-weight:700; line-height:1.3; }
.kpi .chg.up { color:var(--up); }
.kpi .chg.down { color:var(--down); }
table.rates { width:100%; border-collapse:collapse; font-size:0.95rem; }
table.rates th, table.rates td { text-align:left; padding:0.55rem 0.3rem; border-top:1px solid var(--line); }
table.rates th { color:var(--muted); font-weight:600; }
td.chg.up { color:var(--up); }
td.chg.down { color:var(--down); }
.tools { display:grid; grid-template-columns:repeat(auto-fit,minmax(14rem,1fr)); gap:0.8rem; margin:1rem 0; }
.tools a { display:block; background:var(--card); border:1px solid var(--line); border-radius:12px; padding:1rem 1.1rem; text-decoration:none; color:var(--fg); }
.tools a:hover { border-color:var(--accent); }
.tools .t { font-weight:650; }
.tools .d { color:var(--muted); font-size:0.88rem; margin-top:0.25rem; }
.refresh { margin:0.4rem 0 1rem; }
button#refresh { background:#0b5cab; color:#fff; border:0; border-radius:8px; padding:0.35rem 0.8rem; font-size:0.9rem; cursor:pointer; }
"""


def og_tags(cfg, page) -> str:
    base = (cfg.get("base_url") or "").rstrip("/")
    page_url = base + "/" if page["path"] == "index.html" else base + "/" + page["path"]
    og_url = base + f"/og/{page['slug']}.png"
    title = html.escape(page["og_title"])
    desc = html.escape(page["og_desc"])
    return f"""  <link rel="canonical" href="{html.escape(page_url, quote=True)}">
  <meta name="description" content="{desc}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="环球出海直通车">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:image" content="{html.escape(og_url, quote=True)}">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:url" content="{html.escape(page_url, quote=True)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{desc}">
  <meta name="twitter:image" content="{html.escape(og_url, quote=True)}">
"""


def head(cfg, page) -> str:
    return f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(page["og_title"])}</title>
{og_tags(cfg, page)}  <style>{COMMON_CSS}</style>
</head>
"""


def chrome(cfg, sub="工具") -> str:
    base = (cfg.get("base_url") or "").rstrip("/")
    return f"""  <header>
    <div class="brand"><a href="{base}/">{html.escape(CHANNEL_NAME)}</a></div>
    <p class="sub"><a href="{base}/">首页</a> · <a href="{base}/tools/fx.html">汇率</a> · <a href="{base}/tools/freight.html">运费</a> · <a href="{base}/tools/btc.html">BTC</a> · <a href="{base}/qa/">出海基建问答</a></p>
  </header>
"""


def cta_block(cfg, invite: str) -> str:
    kit = html.escape(cfg.get("kit_url") or "https://t.me/Huanqiuchuhai_bot?start=kit", quote=True)
    inv = html.escape(invite, quote=True)
    return f"""    <section class="cta">
      <p>{html.escape(CTA_TEXT)}</p>
      <div class="btns">
        <a class="btn" href="{inv}">加入 Telegram 频道</a>
        <a class="btn" href="{kit}" style="background:#0b5cab;">订阅领资料包</a>
      </div>
    </section>
"""


def footer() -> str:
    return """  <footer>
    本页仅为公开资料整理，不构成法律、税务或投资建议。政策与行情以各官方来源实时信息为准。
  </footer>
</body>
</html>
"""


def kpi_html(label, item, nd=None):
    if not item:
        return f'<div class="kpi"><div class="label">{html.escape(label)}</div><div class="val">暂缺</div></div>'
    chg = item.get("d1_txt") or "—"
    cls = arrow_class(item.get("d1"))
    date = str(item.get("date") or "")[5:10]
    return (
        f'<div class="kpi"><div class="label">{html.escape(label)}</div>'
        f'<div class="val">{html.escape(fmt_val(item, nd))}</div>'
        f'<div class="chg {cls}">{html.escape(chg)}'
        + (f" · {html.escape(date)}" if date else "")
        + "</div></div>"
    )


def build_fx(cfg, page, links, snap):
    rows = []
    for r in snap["fx_rows"]:
        cls = arrow_class(r["d1"])
        rows.append(
            f'<tr><td>{html.escape(r["name"])}</td><td>{html.escape(r["code"])}</td>'
            f'<td>{html.escape(r["value_txt"])}</td>'
            f'<td class="chg {cls}">{html.escape(r["d1_txt"])}</td></tr>'
        )
    body = f"""<body>
{chrome(cfg)}
  <main>
    <article>
      <h1>汇率查询</h1>
      <p class="meta">快照时间：{html.escape(snap["at"])}（UTC+5）。人民币中间价来自中国外汇交易中心，离岸人民币与目标市场汇率来自公开行情缓存。数字上升表示该货币对美元贬值。</p>
      <div class="grid">
        {kpi_html("人民币中间价 USD/CNY", snap.get("cny"), 4)}
        {kpi_html("离岸人民币 USD/CNH", snap.get("cnh"), 4)}
      </div>
      <h2>1 美元兑出海目标市场货币</h2>
      <table class="rates">
        <thead><tr><th>货币</th><th>代码</th><th>汇率</th><th>日变动</th></tr></thead>
        <tbody>
          {''.join(rows)}
        </tbody>
      </table>
      <p class="note">数据会定期更新；实时查询也可在 Telegram 机器人发送 /fx。来源：中国外汇交易中心、东方财富、ExchangeRate-API。</p>
    </article>
{cta_block(cfg, links[page["key"]])}
  </main>
{footer()}"""
    return head(cfg, page) + body


def _parse_freight(snap):
    """Prefer structured market rows; fall back to scraping freight_text."""
    return snap.get("scfi"), snap.get("ccfi"), snap.get("bdi"), snap.get("freight_text") or ""


def build_freight(cfg, page, links, snap):
    scfi, ccfi, bdi, raw = _parse_freight(snap)
    # extract route line from official text
    routes_html = ""
    for line in raw.splitlines():
        if "欧洲" in line and "美西" in line:
            routes_html = f"<p>{html.escape(line)}</p>"
            break
    body = f"""<body>
{chrome(cfg)}
  <main>
    <article>
      <h1>运费查询</h1>
      <p class="meta">快照时间：{html.escape(snap["at"])}（UTC+5）。SCFI/CCFI 每周五发布，BDI 每个交易日更新。</p>
      <div class="grid">
        {kpi_html("SCFI 上海出口集装箱", scfi, 2)}
        {kpi_html("CCFI 中国出口集装箱", ccfi, 2)}
        {kpi_html("BDI 波罗的海干散货", bdi, 0)}
      </div>
      <h2>CCFI 分航线</h2>
      {routes_html or "<p class='note'>分航线数据暂缺。</p>"}
      <p>官方入口：<a href="https://www.sse.net.cn/">上海航运交易所</a>（SCFI/CCFI）· 波罗的海交易所（BDI）。</p>
      <p class="note">本页数字来自公开行情缓存，实时查询也可在 Telegram 机器人发送 /freight。不构成运输或投资建议。</p>
    </article>
{cta_block(cfg, links[page["key"]])}
  </main>
{footer()}"""
    return head(cfg, page) + body


def _crypto_kpis(snap):
    c = snap.get("crypto") or {}
    # prices.crypto() shape may vary; also parse btc_text as fallback
    btc = c.get("BTC") or c.get("btc")
    eth = c.get("ETH") or c.get("eth")

    def as_item(d, fallback_line=None):
        if d is None:
            return None
        if isinstance(d, (tuple, list)) and len(d) >= 1:
            price, chg = d[0], (d[1] if len(d) > 1 else None)
            txt = f"${price:,.0f}" if price >= 100 else f"${price:,.2f}"
            d1_txt = "—"
            if isinstance(chg, (int, float)):
                d1_txt = "持平" if abs(chg) < 0.005 else f"{'🔺' if chg>0 else '🔻'}{chg:+.2f}%"
            return {"value": price, "txt": txt, "d1": chg, "d1_txt": d1_txt}
        if isinstance(d, dict) and (d.get("price") or d.get("usd") or d.get("close")):
            price = d.get("price") or d.get("usd") or d.get("close")
            chg = d.get("change_24h") or d.get("usd_24h_change") or d.get("d1")
            return {"value": price, "txt": f"${price:,.0f}" if price >= 100 else f"${price:,.2f}",
                    "d1": chg, "d1_txt": (f"{'🔺' if chg>0 else '🔻'}{chg:+.2f}%" if isinstance(chg, (int, float)) else (d.get("d1_txt") or "—"))}
        return None

    btc_i = as_item(btc, "")
    eth_i = as_item(eth, "")
    if btc_i and eth_i:
        return btc_i, eth_i
    # parse "• BTC <b>$59,266</b>（24h 🔻-1.22%）"
    import re
    text = snap.get("btc_text") or ""
    def parse(code):
        m = re.search(rf"{code}[^$]*\\$([0-9,]+(?:\\.[0-9]+)?)[^🔻🔺]*([🔻🔺][^）\\)]+)", text)
        if not m:
            m2 = re.search(rf"{code}[^$]*\\$([0-9,]+)", text)
            if not m2:
                return None
            val = float(m2.group(1).replace(",", ""))
            return {"value": val, "txt": f"${val:,.0f}", "d1": None, "d1_txt": "—"}
        val = float(m.group(1).replace(",", ""))
        return {"value": val, "txt": f"${val:,.0f}", "d1": None, "d1_txt": m.group(2)}
    return btc_i or parse("BTC"), eth_i or parse("ETH")


def build_btc(cfg, page, links, snap):
    btc_i, eth_i = _crypto_kpis(snap)
    body = f"""<body>
{chrome(cfg)}
  <main>
    <article>
      <h1>BTC 行情</h1>
      <p class="meta">快照时间：{html.escape(snap["at"])}（UTC+5）。来源 CoinGecko，接口失败时回退公开行情缓存。不构成投资建议。</p>
      <div class="grid">
        {kpi_html("BTC", btc_i)}
        {kpi_html("ETH", eth_i)}
      </div>
      <p class="refresh"><button id="refresh" type="button">刷新实时行情</button> <span id="status" class="note"></span></p>
      <p class="note">实时查询也可在 Telegram 机器人发送 /btc。</p>
    </article>
{cta_block(cfg, links[page["key"]])}
  </main>
  <script>
  (function(){{
    const btn = document.getElementById("refresh");
    const st = document.getElementById("status");
    if (!btn) return;
    btn.addEventListener("click", async function(){{
      st.textContent = "正在获取…";
      try {{
        const r = await fetch("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd&include_24hr_change=true");
        if (!r.ok) throw new Error("http");
        const d = await r.json();
        const fmt = (id, label) => {{
          const p = d[id];
          const chg = p.usd_24hr_change;
          const sign = Math.abs(chg) < 0.005 ? "持平" : ((chg>0?"🔺":"🔻") + (chg>0?"+":"") + chg.toFixed(2) + "%");
          return label + " $" + Math.round(p.usd).toLocaleString("en-US") + "（24h " + sign + "）";
        }};
        st.textContent = fmt("bitcoin","BTC") + "  ·  " + fmt("ethereum","ETH") + "  ·  已刷新";
      }} catch (e) {{
        st.textContent = "实时接口暂时不可用，请稍后再试，或在 Telegram 发送 /btc。";
      }}
    }});
  }})();
  </script>
{footer()}"""
    return head(cfg, page) + body


def patch_existing_html(path: Path, cfg, page, invite: str):
    """Insert OG tags and replace the CTA invite on an existing QA/home page, preserving body copy."""
    text = path.read_text("utf-8")
    # Replace head meta: after <title>...</title> insert/replace description and og
    import re
    # title
    text = re.sub(r"<title>.*?</title>", f"<title>{html.escape(page['og_title'])}</title>", text, count=1, flags=re.S)
    # drop old description / og / twitter / canonical if we are rewriting them
    text = re.sub(r"\n  <link rel=\"canonical\" href=\"[^\"]*\">", "", text)
    text = re.sub(r"\n  <meta name=\"description\" content=\"[^\"]*\">", "", text)
    text = re.sub(r"\n  <meta property=\"og:[^\"]*\" content=\"[^\"]*\">", "", text)
    text = re.sub(r"\n  <meta name=\"twitter:[^\"]*\" content=\"[^\"]*\">", "", text)
    text = text.replace("<title>", og_tags(cfg, page) + "  <title>", 1)
    # Actually I put og before title by mistake if I replace after title was already done.
    # Do a cleaner injection: after </title>
    # Wait, I already inserted og_tags before <title> via replace title only first, then prepend before title.
    # Let me do this more carefully in a second pass if messy.
    return text, invite  # handled below more carefully


def inject_og_and_cta(path: Path, cfg, page, invite: str, is_index=False):
    import re
    text = path.read_text("utf-8")
    text = re.sub(r"<title>.*?</title>", f"<title>{html.escape(page['og_title'])}</title>", text, count=1, flags=re.S)
    # remove previous social meta we may insert
    text = re.sub(r"\n  <link rel=\"canonical\" href=\"[^\"]*\">", "", text)
    text = re.sub(r"\n  <meta name=\"description\" content=\"[^\"]*\">", "", text)
    text = re.sub(r"\n  <meta property=\"og:[^\"]+\" content=\"[^\"]*\">", "", text)
    text = re.sub(r"\n  <meta name=\"twitter:[^\"]+\" content=\"[^\"]*\">", "", text)
    text = re.sub(
        r"(</title>)",
        r"\1\n" + og_tags(cfg, page).rstrip(),
        text,
        count=1,
    )
    # CTA: replace existing section
    new_cta = cta_block(cfg, invite)
    if re.search(r"<section class=\"cta\">.*?</section>", text, flags=re.S):
        text = re.sub(r"    <section class=\"cta\">.*?</section>", new_cta.rstrip(), text, count=1, flags=re.S)
    else:
        text = text.replace("</main>", new_cta + "  </main>", 1)
    path.write_text(text, "utf-8")


def build_index_tools_block(cfg):
    base = (cfg.get("base_url") or "").rstrip("/")
    return f"""      <div class="tools">
        <a href="{base}/tools/fx.html"><div class="t">💱 汇率查询</div><div class="d">人民币中间价、离岸人民币，出海目标市场兑美元</div></a>
        <a href="{base}/tools/freight.html"><div class="t">🚢 运费查询</div><div class="d">SCFI、CCFI、BDI 及主要航线运价指数</div></a>
        <a href="{base}/tools/btc.html"><div class="t">₿ BTC 行情</div><div class="d">BTC、ETH 最新价与 24 小时涨跌</div></a>
      </div>
"""


def patch_index(path: Path, cfg, page, invite: str):
    inject_og_and_cta(path, cfg, page, invite, is_index=True)
    text = path.read_text("utf-8")
    # add shared tools css if missing
    if ".tools a" not in text:
        text = text.replace("</style>", COMMON_CSS.split("footer { color:var(--muted); font-size:0.85rem; }")[0] + "</style>", 1)
        # that's messy. Instead inject a small extra style.
    if ".tools {" not in text:
        extra = """
.tools { display:grid; grid-template-columns:repeat(auto-fit,minmax(14rem,1fr)); gap:0.8rem; margin:1rem 0; }
.tools a { display:block; background:var(--card); border:1px solid var(--line); border-radius:12px; padding:1rem 1.1rem; text-decoration:none; color:var(--fg); }
.tools a:hover { border-color:var(--accent); }
.tools .t { font-weight:650; }
.tools .d { color:var(--muted); font-size:0.88rem; margin-top:0.25rem; }
"""
        text = text.replace("</style>", extra + "</style>", 1)
    block = build_index_tools_block(cfg)
    if "tools/fx.html" not in text:
        # insert after the intro paragraph / h1 block
        needle = "<h1>出海与全球财经免费工具箱</h1>"
        if needle in text:
            # after first intro <p>
            idx = text.find(needle)
            # find the first </p> after h1
            end = text.find("</p>", idx)
            if end != -1:
                text = text[: end + 4] + "\n" + block + text[end + 4 :]
    path.write_text(text, "utf-8")


def write_sitemap(cfg):
    base = (cfg.get("base_url") or "").rstrip("/")
    today = datetime.now(TZ5).strftime("%Y-%m-%d")
    urls = [
        f"{base}/",
        f"{base}/tools/fx.html",
        f"{base}/tools/freight.html",
        f"{base}/tools/btc.html",
        f"{base}/qa/",
        f"{base}/qa/wise-account.html",
        f"{base}/qa/esim-vs-number.html",
    ]
    parts = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        parts += ["  <url>", f"    <loc>{u}</loc>", f"    <lastmod>{today}</lastmod>", "  </url>"]
    parts.append("</urlset>\n")
    (ROOT / "sitemap.xml").write_text("\n".join(parts), "utf-8")


def main():
    cfg = load_cfg()
    links = load_links(cfg)
    missing = [p["key"] for p in PAGES if not links.get(p["key"])]
    if missing:
        sys.exit("缺少邀请链接: " + ", ".join(missing))
    cfg["tool_links"] = {k: links[k] for k in [p["key"] for p in PAGES]}
    CFG_PATH.write_text(json.dumps(cfg, ensure_ascii=False, indent=2) + "\n", "utf-8")

    for p in PAGES:
        dest = ROOT / "og" / f"{p['slug']}.png"
        make_og(p["headline"], p["kicker"], dest)
        print("og", dest.relative_to(ROOT))

    snap = snapshot()
    (ROOT / "tools").mkdir(exist_ok=True)
    by_key = {p["key"]: p for p in PAGES}
    (ROOT / "tools/fx.html").write_text(build_fx(cfg, by_key["ch_tool_fx"], links, snap), "utf-8")
    (ROOT / "tools/freight.html").write_text(build_freight(cfg, by_key["ch_tool_freight"], links, snap), "utf-8")
    (ROOT / "tools/btc.html").write_text(build_btc(cfg, by_key["ch_tool_btc"], links, snap), "utf-8")
    print("wrote tools/fx.html tools/freight.html tools/btc.html")

    patch_index(ROOT / "index.html", cfg, by_key["ch_tool_home"], links["ch_tool_home"])
    inject_og_and_cta(ROOT / "qa/wise-account.html", cfg, by_key["ch_tool_wise"], links["ch_tool_wise"])
    inject_og_and_cta(ROOT / "qa/esim-vs-number.html", cfg, by_key["ch_tool_esim"], links["ch_tool_esim"])
    print("patched index + qa pages")
    write_sitemap(cfg)
    print("sitemap updated")


if __name__ == "__main__":
    main()
