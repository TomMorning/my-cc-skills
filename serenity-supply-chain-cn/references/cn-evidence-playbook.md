# A股 Chokepoint 证据查找 playbook（Tushare 驱动）

> 美股版用 10-K / BIS Entity List / USGS / DoD 合同；**A股 版数据层整套换源**：结构化数据走 Tushare（`scripts/tushare_cli.py`），定性/份额/管制走 巨潮·互动易·商务部·海关·CNIPA。
> 用途同美股版：把"标 unverified"从消极的【没查到】变成积极的【查证过这些源仍没有】。
> 配套公理翻转见 [cn-axiom-deltas.md](cn-axiom-deltas.md)。

---

## 0. Tushare 接口主表（已验证 token 可达）

| 用途 | 接口 | 关键字段 | 备注 |
|---|---|---|---|
| 主题→票池（刚性行业） | `index_classify` / `index_member_all` | `index_code`,`industry_name`,`ts_code` | 申万 SW2021；半导体 L2=`801081.SI` |
| 主题→票池（概念，含国产替代） | `ths_index` / `ths_member` · `kpl_concept` / `kpl_concept_cons` | `ts_code`,`name` | 概念噪声大→必过蹭概念过滤 |
| 估值门 | `daily_basic` | `pe_ttm`,`pb`,`ps_ttm`,`total_mv`,`circ_mv`,`turnover_rate_f` | 历史分位需拉多年 |
| 行情 | `daily` | `close`,`pct_chg`,`vol`,`amount` | 涨跌停判定看 `pct_chg`≈±10/20 |
| 报表 | `income`/`balancesheet`/`cashflow` | 见下各维度 | 单位：元 |
| 财务比率 | `fina_indicator` | `roe`,`grossprofit_margin`,`netprofit_margin`,`rd_exp_to_sales`,`or_yoy`,`debt_to_assets` | 一站式比率 |
| 主营构成（蹭概念过滤核心） | `fina_mainbz` | `bz_item`,`bz_sales`,`bz_profit`（`type=P` 按产品） | **判真实暴露的关键**；用前先 probe 一次确认可达 |
| earnings 催化 | `forecast`（业绩预告）/`express`（快报） | `type`,`p_change_min/max`,`summary`,`ann_date` | **事件驱动**(大变动/扭亏才强制)，非连续季度序列；缺失≠没业绩，需 +`express`+`income` 合看 |
| 筹码/股东 | `top10_floatholders`/`top10_holders`/`stk_holdernumber` | `holder_name`,`hold_ratio`,`holder_num` | 股东人数趋势=筹码松紧 |
| 质押（质量） | `pledge_stat` | `pledge_ratio` | >50% 警戒 |
| 解禁（可投性+质量） | `share_float` | `float_date`,`float_ratio`,`share_type` | 看未来 12 月 |
| 北向（聪明钱） | `moneyflow_hsgt`（市场）/`hk_hold`（个股） | `north_money`,`ratio` | 趋势>绝对值 |

> 调用范式：`python3 scripts/tushare_cli.py <api> ts_code=688981.SH --fields pe_ttm,pb --limit 5`
> 模块范式：`from tushare_cli import call; call("forecast", ts_code="...", period="20251231")`

---

## 5 类证据维度（对应 `why_bottleneck` 5 型；A股 换源）

### 1. 独家供应 / 集中度 — "全国/全球几家能做？份额多少？"
- **查**：该工艺节点供应商数、CR3/CR5、国产化率、是否国内唯一
- **A股 源**（强→弱）：
  - 一手：招股书「竞争格局」/ 年报「行业地位」(巨潮 cninfo) · 申万/同花顺成分股数量
  - 二手硬：券商行业深度（份额数字）· 行业协会（中国半导体行业协会 CSIA / SEMI 中国）
  - 二手软 / **自报**：互动易·上证 e 互动 上公司自述「国内唯一/独家供货」——**单条只算 `partial`**，且要警惕蹭概念puffery
- **Tushare 辅助**：`fina_mainbz` 看该公司这块业务营收占比（占比高→暴露纯）；`index_member_all` 数同细分上市公司家数
- **到 verified**：份额数字 ≥2 独立源，或招股书/年报一手披露具体份额

### 2. 产能扩不上来 — "别人能快速扩产填平短缺吗？"
- **查**：扩产周期、在建产能、capex、关键设备 lead-time
- **A股 源 / Tushare**：
  - `balancesheet.constru_in_process`（在建工程，环比放量=扩产）+ `cashflow` 购建固定资产现金（capex 代理）
  - 募投项目 / 定增公告（巨潮）给扩产时间线
  - 设备受制（如光刻机进口受限）→ web/券商查 lead-time
- **关键反问**：短缺是**结构性**（扩产>2 年、卡上游设备/认证）还是**周期性**（资本一进就填）？周期性 → conviction 降
- **到 verified**：有具体扩产时间线/在建工程数字（Tushare 可取）

### 3. 工艺壁垒 / 切换成本 — "客户能换供应商吗？换要多久？"
- **查**：认证/导入周期、客户集中度、研发强度
- **A股 源 / Tushare**：
  - `fina_indicator.rd_exp_to_sales`（研发费用率，高=技术驱动）
  - 年报「前五大客户/供应商集中度」(巨潮；Tushare 无干净接口) · 认证周期看年报/招股书（车规 18-24 月、晶圆厂材料导入 1-2 年）
  - 互动易自述 design-win/独家认证 = `partial`
- **到 verified**：明确认证周期或 design-win 锁定证据（年报/招股书一手）

### 4. 地缘 / 政策管制 — A股 这里**轴反转**（见 axiom-deltas #1）
- **A股 特殊**：中国常是**供给侧管制发起方**（稀土/镓/锗/石墨/锑出口管制；半导体则是被管制的**买方**=国产替代驱动力）
- **查**：商务部出口管制/两用物项清单 · 海关总署进出口（依赖度/量价）· 大基金（国家集成电路产业投资基金）入股 · 国产化率目标（十四五/十五五、工信部）
- **A股 源**（一手最硬、最易 verified）：
  - 中国商务部出口管制公告 · 海关总署月度进出口（半导体设备/材料进口额=国产替代空间）
  - 大基金/地方产业基金入股公告（巨潮）= 政策背书催化
  - 美方 BIS Entity List（反向：被列入=国产替代加速的催化，对 A股 标的常是利好）
- **到 verified**：政策文件/海关统计是公开一手证据 → 政策驱动主题这维通常能给 verified

### 5. 专利 / IP 锁定
- **查**：核心专利、诉讼、独占 licensing
- **A股 源**：CNIPA（国家知识产权局）专利检索 · `fina_indicator.rd_exp_to_sales` 佐证研发投入 · 年报专利披露
- **到 verified**：具体专利号/诉讼/独占证据；多数只到 `partial`

---

## 判定规则（机械执行，同美股版）
- **verified** = 至少一维有【一手文件】(招股书/年报/政策公告/海关/专利) **或**【≥2 独立二手源交叉】
- **partial** = 单一二手 snippet / 互动易自报 / 单次券商转述
- **unverified** = 只有叙事，查过上述源仍无 → 触发 SKILL 降级铁律（最高 speculative/hold）
- ⚠️ **A股 特例**：年报「行业地位」自述、互动易回复属**公司自利陈述**，**单独只算 `partial`**，必须有第三方（券商份额/海关/协会）交叉才升 verified。

---

## 蹭概念硬过滤（A股 一级风控，美股版没有）
A股 散户主导，大量公司只在概念板块/互动易「声称」暴露、营收里根本没有。**进篮子前强制过滤**：
1. 候选若来自 `ths_member`/`kpl_concept_cons`（概念）而非申万行业 → **必查** `fina_mainbz`：该 chokepoint 对应产品营收占比。
2. 占比 <10% 或主营与瓶颈无关 → 标 `concept_only`，**直接剔除**（这是"邻接代理"再降一档：连邻接都算不上，是纯蹭）。
3. 占比 10-30% → 邻接代理，封顶 hold。占比 >30% 且为主营 → 才算瓶颈本体候选。
4. 互动易上"我们有 X 概念"的模糊回复**不构成暴露证据**，营收数据才算。

---

## A股 新增财务质量尽调字段（美股版没有，A股 必加）
A股 财务质量分布更宽（造假/商誉暴雷史），proxy 尽调强制加查这 6 项（全部 Tushare 可取）：

| 字段 | 接口·公式 | 红旗阈值 |
|---|---|---|
| 商誉占净资产 | `balancesheet.goodwill / total_hldr_eqy` | >30% 警戒（减值雷） |
| 现金流-利润背离 | `cashflow.n_cashflow_act` vs `income.n_income`（近3年累计） | OCF 持续 < 净利润 → 盈利质量差 |
| 应收账款周转 | `fina_indicator.ar_turn` | <1 次(账期>12月)=**monopsony 账期税**(政府/军/国家队买方典型);实测航天宏图 0.32 次≈37 月、上海瀚讯 0.53、铖昌 0.82 |
| 大股东质押率 | `pledge_stat.pledge_ratio` | >50% 高风险（爆仓/控制权） |
| 未来12月解禁 | `share_float.float_date/float_ratio` | 大比例解禁临近 → 抛压 |
| 股东人数趋势 | `stk_holdernumber.holder_num` | 散户化（人数升）+ 股价滞涨 = 筹码差 |
| 北向持股变化 | `hk_hold.ratio` / `moneyflow_hsgt` | 持续净流出 = 聪明钱撤 |
| 审计意见 | 年报(巨潮；Tushare 无干净字段) | 非标意见 = 一票否决 |

任一硬红旗（非标审计 / 质押>50% / 商誉雷 / 现金流长期背离）→ proxy 尽调直接 SELL 或剔除，不论瓶颈多 verified。

---

## 三道门的 A股 校准（接 SKILL，详见 axiom-deltas）
- **门1 证据+买方**：`buyer_power` 在 A股 普遍偏 oligopsony/monopsony（国企/大基金/三大运营商/国家电网/军工集团）→ 国产替代的 monopsony 压价陷阱（axiom #2）。
- **门2 估值**：用 `daily_basic.pe_ttm/pb` 的**历史分位**（拉 3-5 年 daily_basic 算当前 percentile）+ **行业相对**（同 L3 成分当日 pe_ttm 中位数，用 `daily_basic trade_date=X` 一次取全市场再筛成分）。**不信抱团的卖方目标价**。分位 >80% 或显著高于行业中位 → 封顶 hold。
- **门3 可投性**：A股 新失败模式——纯玩家在未上市集团母体（资产注入预期≠当前暴露）/ 港股美股中概（需港股通或不可达）/ 涨跌停买不进 / 巨型国企里被稀释。记 `investability: investable|proxy_only|asset_in_parent|hk_us_only`。
