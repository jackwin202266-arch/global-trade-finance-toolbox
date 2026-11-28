# SCFI / CCFI / BDI / FBX 运价与港口查询指南

> 目标：看懂主流运价指数各自代表什么、去哪里看一手发布、怎么用于报价和订舱判断。
> 本文不写具体运价数字——请以发布方官网实时数据为准。最近核验：2026-11-28。

## 一、四大指数一张表

| 指数 | 发布方 | 衡量什么 | 一手入口 |
|---|---|---|---|
| **SCFI** 上海出口集装箱运价指数 | 上海航运交易所 | 上海港出口**即期（现货）**市场运价，分航线给出美元/TEU 或美元/FEU；每周五发布 | [sse.net.cn](https://www.sse.net.cn/) · [SCFI 英文页](https://en.sse.net.cn/indices/scfinew.jsp) |
| **CCFI** 中国出口集装箱运价指数 | 上海航运交易所 | 中国主要港口出口运价，**包含合约价与即期价**，波动比 SCFI 平滑 | [sse.net.cn](https://www.sse.net.cn/) |
| **BDI** 波罗的海干散货指数 | Baltic Exchange | 铁矿石、煤炭、粮食等**干散货**租船价格综合，不代表集装箱 | [balticexchange.com](https://www.balticexchange.com/) |
| **FBX** Freightos Baltic Index | Freightos × Baltic Exchange | 全球主要航线 40 尺箱现货价，含分航线子指数（如中国/东亚—美西、中国/东亚—北欧） | [FBX 页面](https://terminal.freightos.com/freightos-baltic-index-global-container-pricing-index/) |
| **WCI** World Container Index | Drewry | 8 条东西向主干航线 40 尺箱综合运价；每周四发布 | [Drewry WCI](https://www.drewry.co.uk/supply-chain-advisors/supply-chain-expertise/world-container-index-assessed-by-drewry) |
| **TAC Index** | TAC Index | 主要机场出发的空运价格 | [tacindex.com](https://www.tacindex.com/) |

> 💡 机器人 [@Huanqiuchuhai_bot](https://t.me/Huanqiuchuhai_bot) 发送 `/freight` 可直接查看 SCFI、CCFI、BDI 最新值和 CCFI 主要航线变动。

## 二、怎么用这些指数

1. **集装箱看 SCFI / FBX / WCI，散货看 BDI**——BDI 涨跌不能直接推导柜价。
2. **SCFI 看即期，CCFI 看整体**：SCFI 反映"这周现在订舱多少钱"，CCFI 混入长约价，更适合看趋势。
3. **指数≠你的实际报价**：实际运价还取决于起运港、船公司、舱位、附加费（旺季附加费、燃油附加费、港杂、THC 等）。指数用来判断方向和与货代议价。
4. **交叉验证**：三家指数（SCFI / FBX / WCI）方向一致时，趋势更可信；分歧较大时，问 2–3 家货代实际报价。
5. **报价写清有效期**：运价波动大时，对外报价注明运费有效期和调整条款，或采用 FOB 把运费风险留给买方。

## 三、船期与追柜

| 船公司 | 船期入口 | 状态 |
|---|---|---|
| Maersk 马士基 | [maersk.com/schedules](https://www.maersk.com/schedules/) | ✅ |
| MSC 地中海 | [msc.com 船期](https://www.msc.com/en/search-a-schedule) | 🛡 浏览器可开 |
| CMA CGM 达飞 | [cma-cgm.com 船期](https://www.cma-cgm.com/ebusiness/schedules) | 🛡 浏览器可开 |
| COSCO 中远海运 | [elines.coscoshipping.com](https://elines.coscoshipping.com/) | ✅ |
| Hapag-Lloyd 赫伯罗特 | [交互船期](https://www.hapag-lloyd.com/en/online-business/schedule/interactive-schedule.html) | ✅ |
| ONE 海洋网联 | [ecomm.one-line.com](https://ecomm.one-line.com/) | ✅ |

- **通用追柜**：[track-trace.com](https://www.track-trace.com/container) 输入箱号（4 位字母 + 7 位数字），前 4 位字母（箱主代码）会自动识别船公司。
- **船在哪 / 港口堵不堵**：[MarineTraffic](https://www.marinetraffic.com/)、[VesselFinder](https://www.vesselfinder.com/) 按船名或 IMO 号查 AIS 位置，看锚地等泊船数量判断拥堵。
- **航程估算**：[SeaRates 港口距离](https://www.searates.com/reference/portdistance/)。
- **港口与航运统计**：[UNCTADstat](https://unctadstat.unctad.org/)（港口吞吐、班轮运输连通性指数等）。

## 四、常用体积/重量换算（行业通用公式）

| 项目 | 公式 |
|---|---|
| 体积 CBM | 长(m) × 宽(m) × 高(m) × 箱数 |
| 空运体积重（国际航空货运常用） | 长(cm) × 宽(cm) × 高(cm) ÷ 6000 = kg |
| 快递体积重（各快递公司除数不同，常见 5000） | 长(cm) × 宽(cm) × 高(cm) ÷ 除数，以承运商规定为准 |
| 计费重 | 实重与体积重取较大值 |

> 集装箱可装载量受包装、堆码、限重影响，以船公司/货代给出的箱型规格为准，本表不给固定装载量。

---

📡 每日自动更新全球财经与外贸快报：Telegram 频道 [@huanqiuchuhaizhitongche](https://t.me/huanqiuchuhaizhitongche) ｜ 免费查询机器人 [@Huanqiuchuhai_bot](https://t.me/Huanqiuchuhai_bot) ｜ [返回工具箱首页](../README.md)

> 免责声明：仅为公开信息导航与通用实务提示，不构成法律、税务或投资建议；税率、政策、汇率以官方实时信息为准。
