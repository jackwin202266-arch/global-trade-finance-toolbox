# 美欧关税与贸易救济查询指南

> 目标：用**官方免费工具**自己核出"这票货进美国/欧盟到底要交哪些税"，不靠群聊截图和二手解读。
> 本文不写任何具体税率——税率随政策频繁调整，请以下列官网实时结果为准。最近核验：2026-11-28。

## 一、美国：四步核出实际税负

### 第 1 步：确定 10 位 HTS 编码
1. 先用中国税则或 [WCO](https://www.wcoomd.org/) 把商品归到 6 位 HS。
2. 到 [USITC HTS](https://hts.usitc.gov/) 搜关键词或 6 位编码，定位到 10 位统计编码。
3. 拿不准时，在 [CBP CROSS](https://rulings.cbp.gov/) 搜同类商品的历史裁定（Ruling），看海关实际怎么归。

### 第 2 步：读懂 HTS 的税率栏
| 栏位 | 含义 |
|---|---|
| General（第 1 栏普通） | 最惠国（MFN）税率，大多数 WTO 成员适用 |
| Special（第 1 栏特殊） | 自贸协定/优惠安排税率，括号里的字母代码对应具体协定 |
| Column 2（第 2 栏） | 适用于少数未获正常贸易关系的国家 |

### 第 3 步：一定要叠加第 99 章
- HTS **第 99 章**（编码以 9903 开头）收录 301、232 等临时加征/豁免措施。商品页面 "Footnotes" 里出现 9903 编码时，代表有额外措施需要叠加。
- 实际应缴 ≈ 基础税率 + 所有适用的第 99 章加征（另有 MPF、HMF 等费用，以报关行核算为准）。

### 第 4 步：用一手文件确认生效日与排除
| 来源 | 看什么 |
|---|---|
| [USTR 301 调查专页](https://ustr.gov/issue-areas/enforcement/section-301-investigations) | 301 加征清单、排除（exclusion）及延期公告 |
| [Federal Register](https://www.federalregister.gov/) | 所有关税调整的**正式法律文本**与生效日期 |
| [CBP CSMS](https://www.cbp.gov/trade/automated/cargo-systems-messaging-service) | CBP 执行层面的操作指引（申报编码、在途货物处理） |
| [CBP 官网](https://www.cbp.gov/) | 小额豁免（de minimis）、原产地、转运执法等最新通知 |

> ⚠️ 2025 年以来美国关税政策变化频繁，新闻标题≠生效文本。**以 Federal Register 原文 + CBP CSMS 为准**。

## 二、美国贸易救济（反倾销 / 反补贴）

| 工具 | 用法 |
|---|---|
| [CBP AD/CVD](https://www.cbp.gov/trade/priority-issues/adcvd) | AD/CVD 执行与案件信息入口 |
| [ITA AD/CVD](https://www.trade.gov/us-antidumping-and-countervailing-duties) | 美国商务部（ITA）立案、初裁、终裁、行政复审 |
| [USITC 贸易救济](https://www.usitc.gov/trade_remedy) | 产业损害调查进度 |
| [商务部贸易救济信息网](https://cacs.mofcom.gov.cn/) | 中文版案件汇总与预警，适合先做快速排查 |

**自查要点**：AD/CVD 按"产品范围描述（Scope）+ 原产国 + 生产/出口商"确定，同一 HTS 编码下不同产品可能适用不同结论；第三国组装/转口同样可能被认定规避（circumvention）。

## 三、出口管制与制裁（一票否决项）

| 工具 | 用途 |
|---|---|
| [美国综合筛查名单 CSL](https://www.trade.gov/consolidated-screening-list) | 一次检索商务部、国务院、财政部多份名单 |
| [BIS 实体清单](https://www.bis.gov/entity-list) · [BIS](https://www.bis.gov/) | 出口管制、两用物项 |
| [OFAC Sanctions List Search](https://sanctionssearch.ofac.treas.gov/) | SDN 等制裁名单 |
| [DHS UFLPA 实体清单](https://www.dhs.gov/uflpa-entity-list) | 强迫劳动相关进口限制 |
| [EU Sanctions Map](https://www.sanctionsmap.eu/) | 欧盟制裁按国家可视化 |
| [UK OFSI](https://www.gov.uk/government/organisations/office-of-financial-sanctions-implementation) | 英国金融制裁 |
| [UN 安理会综合名单](https://www.un.org/securitycouncil/content/un-sc-consolidated-list) | 联合国制裁 |

**筛查对象**：买方、收货人、最终用户、通知方、开证行/付款行、货代——任一方命中都应暂停。

## 四、欧盟：TARIC 三步法

1. **定编码**：在 [TARIC](https://ec.europa.eu/taxation_customs/dds2/taric/taric_consultation.jsp) 输入 8/10 位编码；不确定时查 [EBTI 归类裁定库](https://ec.europa.eu/taxation_customs/dds2/ebti/ebti_consultation.jsp)。
2. **必填原产国**：不填原产国只能看到第三国普通税率，看不到反倾销税、配额、进口许可等附加措施。
3. **交叉确认**：用 [Access2Markets](https://trade.ec.europa.eu/access-to-markets/en/home) 的 "My Trade Assistant" 查原产地规则和产品合规要求（CE、REACH 等）；贸易救济案件看 [EU Trade Defence](https://policy.trade.ec.europa.eu/enforcement-and-protection/trade-defence_en)。

> 英国脱欧后关税独立，请用 [UK Trade Tariff](https://www.trade-tariff.service.gov.uk/)。

## 五、全球视角

- [ITC Market Access Map](https://www.macmap.org/)：对比各国对同一 HS 的适用关税与非关税措施。
- [WTO I-TIP Goods](https://i-tip.wto.org/goods/)：各国通报的反倾销、SPS/TBT 措施。
- [Global Trade Alert](https://www.globaltradealert.org/)：全球贸易干预措施追踪。
- [ASEAN Tariff Finder](https://tariff-finder.asean.org/) / [RCEP 秘书处](https://rcepsec.org/)：东盟与 RCEP 优惠税率与原产地。
- 中国自贸协定原产地优惠：[中国自由贸易区服务网](http://fta.mofcom.gov.cn/)（境外网络可能打不开）。

## 六、关税避坑清单

1. 美国税率**别只看第 1 栏**，第 99 章加征必须叠加。
2. **以生效文本为准**：Federal Register 原文 + CBP CSMS，而非社媒截图。
3. **原产地≠出货地**：简单加工、转口通常不改变原产地；第三国组装按"实质性改变"规则评估。
4. **欧盟查询必填原产国**，否则漏看反倾销与配额。
5. **出口管制与制裁一票否决**：签约前筛查全链条主体。
6. 拿不准的归类，先查 CROSS / EBTI 裁定；金额大时申请官方预裁定或咨询持牌报关行/律师。

---

📡 每日自动更新全球财经与外贸快报：Telegram 频道 [@huanqiuchuhaizhitongche](https://t.me/huanqiuchuhaizhitongche) ｜ 免费查询机器人 [@Huanqiuchuhai_bot](https://t.me/Huanqiuchuhai_bot) ｜ [返回工具箱首页](../README.md)

> 免责声明：仅为公开信息导航与通用实务提示，不构成法律、税务或投资建议；税率、政策、汇率以官方实时信息为准。
