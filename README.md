# 🌏 出海与全球财经免费工具箱（Global Trade & Finance Free Toolbox）

## 👉 [订阅 Telegram 频道「环球出海直通车」](https://t.me/huanqiuchuhaizhitongche)（免费，每天约 15 条）

**为什么订阅**：这个工具箱只放「官网入口」，不放会变的数字；而频道每天把**会变的数字**替你盯好——

- 📊 **4 张固定数据卡**：美股收盘 / 人民币中间价与离岸 / 全球汇率（含 PKR、MYR、INR、AED）/ BTC·ETH，每张写明数据来源和日期
- 🧾 **关税与外贸政策**：美国 301/122 条款、800 美元免税暂停等，只引官方原文（CBP、联邦公报、USTR），不转二手传言
- 🚢 **海运运价**：SCFI / CCFI / BDI / Drewry WCI 周度变化
- 🆓 **订阅即得**：机器人 [@Huanqiuchuhai_bot](https://t.me/Huanqiuchuhai_bot?start=kit) 发 `/start kit` 领「出海基建自查清单」
- 不喊单、不卖课、不带返佣链接，**没有数据日期的内容不发**

> 👉 [**t.me/huanqiuchuhaizhitongche**](https://t.me/huanqiuchuhaizhitongche)　·　手机上没装 Telegram？先看 [网页预览](https://t.me/s/huanqiuchuhaizhitongche)（无需登录）


[![Telegram 频道](https://img.shields.io/badge/Telegram-%E7%8E%AF%E7%90%83%E5%87%BA%E6%B5%B7%E7%9B%B4%E9%80%9A%E8%BD%A6-26A5E4?logo=telegram&logoColor=white)](https://t.me/huanqiuchuhaizhitongche)
[![网页版](https://img.shields.io/badge/GitHub_Pages-%E7%BD%91%E9%A1%B5%E7%89%88%E5%B7%A5%E5%85%B7%E7%AE%B1-2E8B57)](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/)

> 📡 **每日自动更新全球财经与外贸快报：Telegram 频道 [@huanqiuchuhaizhitongche](https://t.me/huanqiuchuhaizhitongche)**
> 📂 **一键添加「出海外贸财经」频道合集（9 个财经/外贸频道）：** [https://t.me/addlist/kY7hPN22XHY5OGFh](https://t.me/addlist/kY7hPN22XHY5OGFh)
> 🌐 **网页版工具：** [汇率查询](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/tools/fx.html) · [运费查询](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/tools/freight.html) · [BTC 行情](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/tools/btc.html)（[工具箱首页](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/)）
> 🤖 **免费查询机器人 [@Huanqiuchuhai_bot](https://t.me/Huanqiuchuhai_bot)**：`/fx` 汇率（含 PKR/MYR/INR/AED/VND/IDR/THB）· `/freight` SCFI/CCFI/BDI 运价 · `/btc` 加密行情
> 📄 **一页速查表（Telegraph 秒开）**：[2026 外贸出海高频速查表：30 个免费官网 + 欧美关税与新兴市场结汇避坑](https://telegra.ph/2026-外贸出海高频速查表海关运价查税-30-个免费官网--欧美关税与新兴市场结汇避坑指南-11-27)

一份**只收官方 / 行业公认一手免费入口**的外贸出海导航。不卖课、不收费、不放任何"代查税率/包清关"广告。

- ✅ 所有链接都是官方或数据发布方原站，最近一次全量核验：**2026-11-28**（`scripts/check_links.py` 可一键复查）
- 🛡 标记的站点有反爬/地区限制，脚本访问会返回 403 或超时，但浏览器正常打开即可
- ⚠️ 本仓库**不写任何具体税率、运价、汇率数字**——这些每天都在变，请一律以官网实时结果为准

---

## 📑 目录

- [按场景快速检索](#-按场景快速检索)
- [按国家/地区快速检索](#-按国家地区快速检索)
- [1. 海关数据与 HS 编码](#1-海关数据与-hs-编码)
- [2. 海运/空运运价、船期与船舶追踪](#2-海运空运运价船期与船舶追踪)
- [3. 全球央行利率与新兴市场汇率/结汇](#3-全球央行利率与新兴市场汇率结汇)
- [4. 美欧关税、贸易救济与制裁合规](#4-美欧关税贸易救济与制裁合规)
- [5. 美股 / 港股 / A 股 / 加密公开数据源](#5-美股--港股--a-股--加密公开数据源)
- [6. 合同 / 发票 / 箱单模板与计算工具](#6-合同--发票--箱单模板与计算工具)
- 专题指南：[美欧关税与贸易救济查询](docs/tariffs.md) · [人民币及新兴市场结汇避坑](docs/fx-settlement.md) · [SCFI/CCFI/BDI/FBX 运价与港口查询](docs/shipping.md)
- [GitHub Pages 网页版](#-github-pages-网页版)

---

## 🔎 按场景快速检索

| 我想… | 先看这里 |
|---|---|
| 给新产品找 HS 编码 | 中国海关税则 → WCO → 目标国税则（美 HTS / 欧 TARIC / 英 UK Tariff）→ 美 CBP CROSS / 欧 EBTI 查同类裁定 |
| 算美国到岸关税 | [USITC HTS](https://hts.usitc.gov/)（务必看第 99 章）+ [Federal Register](https://www.federalregister.gov/) + [CBP CSMS](https://www.cbp.gov/trade/automated/cargo-systems-messaging-service) → 详见 [docs/tariffs.md](docs/tariffs.md) |
| 查产品有没有被反倾销 | 中国 [贸易救济信息网](https://cacs.mofcom.gov.cn/) + 美 [CBP AD/CVD](https://www.cbp.gov/trade/priority-issues/adcvd) + 欧 [Trade Defence](https://policy.trade.ec.europa.eu/enforcement-and-protection/trade-defence_en) |
| 选市场、看进口规模 | [UN Comtrade](https://comtradeplus.un.org/) · [ITC Trade Map](https://www.trademap.org/) · [World Bank WITS](https://wits.worldbank.org/) |
| 报海运价 / 看走势 | [SSE SCFI/CCFI](https://www.sse.net.cn/) · [FBX](https://terminal.freightos.com/freightos-baltic-index-global-container-pricing-index/) · [Drewry WCI](https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry) → [docs/shipping.md](docs/shipping.md) |
| 查船期 / 追柜 | 船公司官网船期（Maersk / COSCO / Hapag-Lloyd / ONE…）+ [track-trace](https://www.track-trace.com/container) + [MarineTraffic](https://www.marinetraffic.com/) |
| 新兴市场客户付款风险 | 对方央行外汇通告 + [IMF AREAER](https://www.imf.org/en/Publications/Annual-Report-on-Exchange-Arrangements-and-Exchange-Restrictions) → [docs/fx-settlement.md](docs/fx-settlement.md) |
| 新客户背调 / 制裁筛查 | [OFAC](https://sanctionssearch.ofac.treas.gov/) · [美国综合筛查名单](https://www.trade.gov/consolidated-screening-list) · [EU Sanctions Map](https://www.sanctionsmap.eu/) · [UN 安理会名单](https://www.un.org/securitycouncil/content/un-sc-consolidated-list) |
| 看美股财报 / 公告 | [SEC EDGAR](https://www.sec.gov/edgar/search/) 🛡 · [Nasdaq 财报日历](https://www.nasdaq.com/market-activity/earnings) · [HKEXnews](https://www.hkexnews.hk/) |

## 🗺 按国家/地区快速检索

| 国家/地区 | 海关 / 税则 | 央行 / 外汇 | 其他 |
|---|---|---|---|
| 🇨🇳 中国 | [海关总署](http://www.customs.gov.cn/) · [单一窗口](https://www.singlewindow.cn/) · [海关统计](http://stats.customs.gov.cn/) | [人民银行](https://www.pbc.gov.cn/) · [外汇局](https://www.safe.gov.cn/) · [中国货币网](https://www.chinamoney.com.cn/) | [税务总局（出口退税）](https://www.chinatax.gov.cn/) · [关税司](https://gss.mof.gov.cn/) · [贸促会](https://www.ccpit.org/) · [自贸区服务网](http://fta.mofcom.gov.cn/) 🛡 |
| 🇺🇸 美国 | [USITC HTS](https://hts.usitc.gov/) · [CBP](https://www.cbp.gov/) · [Schedule B](https://www.census.gov/foreign-trade/schedules/b/index.html) | [美联储](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) · [H.10 汇率](https://www.federalreserve.gov/releases/h10/current/) | [USTR 301](https://ustr.gov/issue-areas/enforcement/section-301-investigations) · [BIS](https://www.bis.gov/) · [OFAC](https://sanctionssearch.ofac.treas.gov/) |
| 🇪🇺 欧盟 | [TARIC](https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp) · [EBTI](https://ec.europa.eu/taxation_customs/dds2/ebti/ebti_consultation.jsp) · [Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/home) | [ECB 参考汇率](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) | [EU Sanctions Map](https://www.sanctionsmap.eu/) |
| 🇬🇧 英国 | [UK Trade Tariff](https://www.trade-tariff.service.gov.uk/) | [Bank of England](https://www.bankofengland.co.uk/) | [OFSI 制裁](https://www.gov.uk/government/organisations/office-of-financial-sanctions-implementation) |
| 🇵🇰 巴基斯坦 | [FBR 联邦税收局](https://www.fbr.gov.pk/) | [SBP](https://www.sbp.org.pk/) · [SBP 每日汇率](https://www.sbp.org.pk/ecodata/rates/m2m/index.htm) | — |
| 🇲🇾 马来西亚 | [皇家关税局 JKDM](https://www.customs.gov.my/) | [BNM](https://www.bnm.gov.my/) · [汇率](https://www.bnm.gov.my/exchange-rates) · [外汇政策 FEP](https://www.bnm.gov.my/foreign-exchange-policy) | — |
| 🇮🇳 印度 | [ICEGATE](https://www.icegate.gov.in/) | [RBI](https://www.rbi.org.in/) · [参考汇率](https://www.rbi.org.in/scripts/ReferenceRateArchive.aspx) · [主指令 Master Directions](https://www.rbi.org.in/Scripts/BS_ViewMasterDirections.aspx) | — |
| 🇦🇪 阿联酋 | [迪拜海关](https://www.dubaicustoms.gov.ae/) | [阿联酋央行 CBUAE](https://www.centralbank.ae/) | — |
| 🇸🇦 沙特 | — | [沙特央行 SAMA](https://www.sama.gov.sa/) | — |
| 🇸🇬 新加坡 | — | [MAS](https://www.mas.gov.sg/) | — |
| 🇭🇰 香港 | — | [HKMA](https://www.hkma.gov.hk/) | [HKEXnews](https://www.hkexnews.hk/) · [证监会 SFC](https://www.sfc.hk/) |
| 🇮🇩 印尼 | [INSW 国家单一窗口](https://insw.go.id/) | [Bank Indonesia](https://www.bi.go.id/) | — |
| 🇹🇭 泰国 | [泰国海关](https://www.customs.go.th/) | [Bank of Thailand](https://www.bot.or.th/) | — |
| 🇵🇭 菲律宾 | — | [BSP](https://www.bsp.gov.ph/) 🛡 | — |
| 🇯🇵 日本 | — | [日本银行 BoJ](https://www.boj.or.jp/) | — |
| 🇧🇷 巴西 | — | [巴西央行 BCB](https://www.bcb.gov.br/) | — |
| 🇲🇽 墨西哥 | — | [墨西哥央行 Banxico](https://www.banxico.org.mx/) | — |
| 🌏 东盟 / RCEP | [ASEAN Tariff Finder](https://tariff-finder.asean.org/) | — | [RCEP 秘书处](https://rcepsec.org/) |

> 越南（海关、国家银行 SBV）与印度 CBIC 官网对海外脚本访问不稳定，本次未能自动核验，暂未收录，欢迎 PR 补充。

---

## 1. 海关数据与 HS 编码

| 工具 | 用途 | 状态 |
|---|---|---|
| [中国海关总署](http://www.customs.gov.cn/) | 海关公告、进出口税则、商品归类决定、AEO | ✅ |
| [海关统计数据在线查询](http://stats.customs.gov.cn/) | 按 HS / 国别 / 月份查中国进出口统计 | ✅ |
| [中国国际贸易单一窗口](https://www.singlewindow.cn/) | 报关、舱单、原产地证、出口退税一站式 | ✅ |
| [UN Comtrade](https://comtradeplus.un.org/) | 全球 200+ 国家/地区 HS 级进出口数据 | ✅ |
| [ITC Trade Map](https://www.trademap.org/) | 进口需求、增长率、竞争供应国可视化 | ✅ |
| [ITC Market Access Map](https://www.macmap.org/) | 各国适用关税、优惠关税、非关税措施 | 🛡 |
| [World Bank WITS](https://wits.worldbank.org/) | 世界银行贸易与关税数据汇总 | ✅ |
| [WCO 世界海关组织](https://www.wcoomd.org/) | HS 规则源头、版本修订 | ✅ |
| [WTO 统计门户](https://www.wto.org/english/res_e/statis_e/statis_e.htm) · [WTO 关税数据 TTD](https://ttd.wto.org/) | 各国 MFN 关税、贸易统计 | ✅ |
| [WTO I-TIP Goods](https://i-tip.wto.org/goods/) | 各国通报的反倾销、SPS/TBT 等非关税措施 | ✅ |
| [USITC HTS](https://hts.usitc.gov/) | 美国 10 位 HTS 与税率（含第 99 章加征） | ✅ |
| [USITC DataWeb](https://dataweb.usitc.gov/) | 美国官方进出口统计 | ✅ |
| [美国 Schedule B 出口编码](https://www.census.gov/foreign-trade/schedules/b/index.html) | 美国出口申报编码 | ✅ |
| [trade.gov HS 编码说明](https://www.trade.gov/harmonized-system-hs-codes) | HS / HTS / Schedule B 关系入门 | ✅ |
| [CBP CROSS 裁定库](https://rulings.cbp.gov/) | 美国海关历年归类、原产地裁定 | ✅ |
| [EU TARIC](https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp) | 欧盟关税、反倾销、配额、许可 | ✅ |
| [EU EBTI 预裁定库](https://ec.europa.eu/taxation_customs/dds2/ebti/ebti_consultation.jsp) | 欧盟具有约束力的归类裁定 | ✅ |
| [UK Trade Tariff](https://www.trade-tariff.service.gov.uk/) | 英国进出口商品编码与关税 | ✅ |
| [加拿大 CBSA 海关税则](https://www.cbsa-asfc.gc.ca/trade-commerce/tariff-tarif/menu-eng.html) | 加拿大关税表 | ✅ |
| [ASEAN Tariff Finder](https://tariff-finder.asean.org/) | 东盟各国 MFN 及区域优惠关税 | ✅ |

## 2. 海运/空运运价、船期与船舶追踪

| 工具 | 用途 | 状态 |
|---|---|---|
| [上海航运交易所](https://www.sse.net.cn/) · [SCFI 英文页](https://en.sse.net.cn/indices/scfinew.jsp) | SCFI（每周五）/ CCFI 官方发布 | ✅ |
| [Freightos Baltic Index (FBX)](https://terminal.freightos.com/freightos-baltic-index-global-container-pricing-index/) | 全球 40 尺箱现货运价指数 | ✅ |
| [Drewry WCI](https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry) | 8 条主干航线综合指数（每周四） | ✅ |
| [Baltic Exchange](https://www.balticexchange.com/) | BDI 等干散货指数官方发布方 | ✅ |
| [TAC Index](https://www.tacindex.com/) | 空运运价指数 | ✅ |
| [UNCTADstat](https://unctadstat.unctad.org/) | 港口吞吐、班轮连通性等海运统计 | ✅ |
| [Maersk 船期](https://www.maersk.com/schedules/) | 马士基点到点船期 | ✅ |
| [MSC 船期](https://www.msc.com/en/search-a-schedule) | 地中海航运船期 | 🛡 |
| [CMA CGM 船期](https://www.cma-cgm.com/ebusiness/schedules) | 达飞船期 | 🛡 |
| [COSCO 中远海运 eLines](https://elines.coscoshipping.com/) | 中远船期、订舱、追踪 | ✅ |
| [Hapag-Lloyd 船期](https://www.hapag-lloyd.com/en/online-business/schedule/interactive-schedule.html) | 赫伯罗特交互船期 | ✅ |
| [ONE 海洋网联](https://ecomm.one-line.com/) | ONE 船期与追踪 | ✅ |
| [track-trace 集装箱追踪](https://www.track-trace.com/container) | 输入箱号自动跳转对应船公司 | ✅ |
| [MarineTraffic](https://www.marinetraffic.com/) · [VesselFinder](https://www.vesselfinder.com/) | 船舶 AIS 实时位置、港口拥堵 | ✅ |

## 3. 全球央行利率与新兴市场汇率/结汇

| 工具 | 用途 | 状态 |
|---|---|---|
| [BIS 全球央行政策利率](https://data.bis.org/topics/CBPOL) | 一页对比 40+ 央行政策利率 | ✅ |
| [美联储 FOMC 日历](https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm) · [H.10 汇率](https://www.federalreserve.gov/releases/h10/current/) | 议息日期、美元汇率 | ✅ |
| [FRED 圣路易斯联储数据库](https://fred.stlouisfed.org/) | 利率、汇率、宏观时间序列 | 🛡 |
| [ECB 欧元参考汇率](https://www.ecb.europa.eu/stats/policy_and_exchange_rates/euro_reference_exchange_rates/html/index.en.html) | 欧元官方参考汇率 | ✅ |
| [IMF 汇率数据](https://www.imf.org/external/np/fin/data/param_rms_mth.aspx) | 各币种对 SDR / 美元汇率 | 🛡 |
| [IMF AREAER](https://www.imf.org/en/Publications/Annual-Report-on-Exchange-Arrangements-and-Exchange-Restrictions) | 各国汇率安排与外汇管制年报 | 🛡 |
| [中国人民银行](https://www.pbc.gov.cn/) · [中国货币网](https://www.chinamoney.com.cn/) · [国家外汇管理局](https://www.safe.gov.cn/) | 中间价、LPR、跨境人民币、外汇政策 | ✅ |
| 新兴市场央行 | 见上方[国家/地区表](#-按国家地区快速检索)（SBP / BNM / RBI / CBUAE / SAMA / BI / BOT / BSP / BCB / Banxico） | ✅ |
| [中国出口信用保险公司](https://www.sinosure.com.cn/) | 国别风险、买家资信、出口信保 | ✅ |

专题：[docs/fx-settlement.md](docs/fx-settlement.md)

## 4. 美欧关税、贸易救济与制裁合规

| 工具 | 用途 | 状态 |
|---|---|---|
| [USTR 301 调查](https://ustr.gov/issue-areas/enforcement/section-301-investigations) | 301 清单、排除延期 | ✅ |
| [Federal Register](https://www.federalregister.gov/) | 关税/出口管制正式文本与生效日 | ✅ |
| [CBP CSMS 通知](https://www.cbp.gov/trade/automated/cargo-systems-messaging-service) | CBP 对新关税执行的操作指引 | ✅ |
| [CBP AD/CVD](https://www.cbp.gov/trade/priority-issues/adcvd) · [ITA AD/CVD](https://www.trade.gov/us-antidumping-and-countervailing-duties) · [USITC 贸易救济](https://www.usitc.gov/trade_remedy) | 美国反倾销/反补贴 | ✅ / 🛡 / 🛡 |
| [BIS 出口管制](https://www.bis.gov/) · [实体清单](https://www.bis.gov/entity-list) | 出口管制与实体清单 | ✅ |
| [DHS UFLPA 实体清单](https://www.dhs.gov/uflpa-entity-list) | 美国《维吾尔强迫劳动预防法》实体清单 | ✅ |
| [OFAC 制裁检索](https://sanctionssearch.ofac.treas.gov/) · [美国综合筛查名单](https://www.trade.gov/consolidated-screening-list) | 美国制裁/限制名单 | ✅ |
| [EU Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/home) · [EU Trade Defence](https://policy.trade.ec.europa.eu/enforcement-and-protection/trade-defence_en) | 欧盟关税、原产地、反倾销 | ✅ |
| [EU Sanctions Map](https://www.sanctionsmap.eu/) · [UK OFSI](https://www.gov.uk/government/organisations/office-of-financial-sanctions-implementation) · [UN 安理会综合名单](https://www.un.org/securitycouncil/content/un-sc-consolidated-list) | 欧/英/联合国制裁 | ✅ |
| [Global Trade Alert](https://www.globaltradealert.org/) | 全球各国贸易干预措施追踪 | ✅ |
| [商务部贸易救济信息网](https://cacs.mofcom.gov.cn/) | 国外对华"两反一保"案件与预警 | ✅ |

专题：[docs/tariffs.md](docs/tariffs.md)

## 5. 美股 / 港股 / A 股 / 加密公开数据源

| 工具 | 用途 | 状态 |
|---|---|---|
| [SEC EDGAR](https://www.sec.gov/edgar/search/) | 美股 10-K/10-Q/8-K 原文 | 🛡 |
| [Nasdaq 财报日历](https://www.nasdaq.com/market-activity/earnings) | 美股财报日期 | ✅ |
| [Investor.gov](https://www.investor.gov/) | SEC 官方投资者教育与防骗 | ✅ |
| [CME FedWatch](https://www.cmegroup.com/markets/interest-rates/cme-fedwatch-tool.html) | 市场隐含的美联储利率概率 | 🛡 |
| [美国财政部收益率曲线](https://home.treasury.gov/resource-center/data-chart-center/interest-rates/TextView?type=daily_treasury_yield_curve) | 美债每日收益率 | ✅ |
| [BLS CPI](https://www.bls.gov/cpi/) · [BEA](https://www.bea.gov/) | 美国通胀、GDP、PCE 原始发布 | 🛡 / ✅ |
| [HKEXnews 披露易](https://www.hkexnews.hk/) · [港交所](https://www.hkex.com.hk/) · [香港证监会](https://www.sfc.hk/) | 港股公告与监管 | ✅ |
| [巨潮资讯](https://www.cninfo.com.cn/) · [上交所](https://www.sse.com.cn/) · [深交所](https://www.szse.cn/) | A 股法定披露 | ✅ |
| [国家统计局](https://www.stats.gov.cn/) | 中国宏观数据发布 | ✅ |
| [CoinGecko](https://www.coingecko.com/) · [CoinMarketCap](https://coinmarketcap.com/) | 加密资产行情 | ✅ |
| [DefiLlama](https://defillama.com/) | DeFi TVL、稳定币规模 | ✅ |
| [mempool.space](https://mempool.space/) | BTC 链上手续费与区块 | ✅ |
| [Farside BTC ETF 流量](https://farside.co.uk/btc/) | 美国现货 BTC ETF 每日净流入 | ✅ |

## 6. 合同 / 发票 / 箱单模板与计算工具

| 工具 | 用途 | 状态 |
|---|---|---|
| [ICC Incoterms® 2020](https://iccwbo.org/business-solutions/incoterms-rules/) | 贸易术语官方说明（FOB/CIF/DAP/DDP…） | ✅ |
| [UNCITRAL CISG](https://uncitral.un.org/en/texts/salegoods/conventions/sale_of_goods/cisg) | 《联合国国际货物销售合同公约》全文 | ✅ |
| [UNECE UN/CEFACT](https://unece.org/trade/uncefact) | 国际单证标准（UN Layout Key 等） | 🛡 |
| [trade.gov 形式发票说明](https://www.trade.gov/pro-forma-invoice) · [商业发票说明](https://www.trade.gov/commercial-invoice) | PI / CI 必备要素 | ✅ |
| [19 CFR 141.86](https://www.ecfr.gov/current/title-19/chapter-I/part-141/subpart-F/section-141.86) | 美国海关对商业发票内容的法定要求 | ✅ |
| [trade.gov Export Solutions](https://www.trade.gov/export-solutions) | 美国官方出口实务指南 | ✅ |
| [Microsoft 免费发票模板](https://create.microsoft.com/en-us/templates/invoices) | Word/Excel 发票模板 | ✅ |
| [SeaRates 港口距离](https://www.searates.com/reference/portdistance/) | 港到港航程距离估算 | ✅ |
| [本仓库模板与公式](templates/) | PI / CI / 箱单 Markdown 模板 + CBM/体积重公式 | — |

---

## 🤝 参与维护

欢迎提交 PR 补充**官方、免费、可公开访问**的入口；规则见 [CONTRIBUTING.md](CONTRIBUTING.md)。链接失效请开 Issue。

```bash
python3 scripts/check_links.py          # 复查全部链接
```


---

## 🌐 GitHub Pages 网页版

站点已上线：https://jackwin202266-arch.github.io/global-trade-finance-toolbox/

- 免费工具页：[汇率查询](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/tools/fx.html)、[运费查询](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/tools/freight.html)、[BTC 行情](https://jackwin202266-arch.github.io/global-trade-finance-toolbox/tools/btc.html)
- `qa/` 是已在 Telegraph 发布的出海基建问答页的静态镜像。问答页的 `canonical` 仍指向百分号编码后的 Telegraph 原文；分享卡片（`og:image` / `twitter:card`）用本站统一模板图。
- 每个工具页和问答页底部有独立的 Telegram 频道邀请链接，用于区分哪一页带来订阅。站点配置在 [`pages.json`](pages.json)。生成命令：`python3 scripts/build_tool_pages.py`（OG 图 + 工具页）、`python3 scripts/build_qa_pages.py`（问答镜像）。

生成或更新页面（在本仓库根目录）：

```bash
python3 scripts/build_qa_pages.py          # 只收录 qa_topics.md 里状态为 used 的题目
python3 scripts/indexnow_ping.py           # 默认 dry-run，只预览，不向 IndexNow 发请求
```

### 更新与收录（Pages 已打开）

1. 仓库已公开：https://github.com/jackwin202266-arch/global-trade-finance-toolbox ；GitHub Pages 已从 `main` 根目录部署。
2. 改动后提交并推送到 `main`，等几分钟，确认 `base_url`（默认 `https://jackwin202266-arch.github.io/global-trade-finance-toolbox/`）和 `/qa/` 下的文章能打开，`/{indexnow_key}.txt` 也能访问并回显同一个 key。
4. 把 `pages.json` 的 `"live"` 改为 `true`，提交并推送。
5. 在 [Google Search Console](https://search.google.com/search-console) 和 [Bing Webmaster Tools](https://www.bing.com/webmasters) 添加该网站，提交 sitemap：`{base_url}/sitemap.xml`。
6. 网站已经能公开访问后，再运行 `python3 scripts/indexnow_ping.py --live`，把问答页 URL 推给 Bing / Yandex。上线前不要加 `--live`。
7. 之后每在 Telegraph 新发布一篇问答（`docs/qa_topics.md` 状态变为 `used`），在本目录重新运行 `python3 scripts/build_qa_pages.py`，提交并推送，然后再跑一次 IndexNow。

## ⚖️ 免责声明

本仓库仅为公开网站导航与通用实务提示，不构成法律、税务、投资建议。具体税率、政策、汇率以各官方网站实时信息为准。各商标归其所有者。

---

📡 每天外贸 / 关税 / 汇率 / 美股快讯：Telegram 频道 **[@huanqiuchuhaizhitongche](https://t.me/huanqiuchuhaizhitongche)** ｜ 免费查询机器人 **[@Huanqiuchuhai_bot](https://t.me/Huanqiuchuhai_bot)**
