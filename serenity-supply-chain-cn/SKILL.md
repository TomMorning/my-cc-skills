---
name: serenity-supply-chain-cn
description: "把 Serenity (@aleabitoreddit) 的『主题供应链瓶颈』选股法移植到 A股：自上而下定主题 → 逆向拆供应链 → 定位 chokepoint(单点垄断/产能瓶颈/工艺壁垒/国产替代) → 用催化剂(业绩预告/大基金/出口管制/中标)验证 → 蹭概念硬过滤 + 分桶篮子 + 财务质量尽调 + 仓位框架，输出结构化 JSON + 报告。数据层走 Tushare。蒸馏的是【流程】不抄单。Use when: 用户要 A股 供应链瓶颈选股、国产替代 chokepoint 分析、半导体/稀土/电网/新能源等 A股 主题篮子、A股 bottleneck investing。美股版用 serenity-supply-chain。"
user_invocable: true
argument-hint: "[A股 主题或标的] (例: \"半导体国产替代\" | \"稀土永磁\" | \"特高压\" | 002371.SZ)"
allowed-tools: Read, Write, Bash, WebSearch, WebFetch, Agent
effort: high
---

# Serenity 式主题供应链瓶颈分析 — A股 版

## 这个 skill 是什么 / 不是什么（先读）

**是**：把 Serenity 公开方法论里**可复刻的研究流程**移植到 A股——供应链逆向、chokepoint 定位、催化剂验证、分桶篮子、conviction 分档，数据层用 **Tushare**。产出**自己的**结构化判断。

**不是**：
- ❌ 不是抄单。复刻 *why* 不是 *what*。
- ❌ 不是美股版的翻译。A股 有**整套不同的数据源**（[cn-evidence-playbook.md](references/cn-evidence-playbook.md)）和**翻转的公理**（[cn-axiom-deltas.md](references/cn-axiom-deltas.md)）——地缘轴反转、国产替代 monopsony 陷阱、蹭概念风险、财务质量风险。两份必读。
- ❌ 不是角色扮演。第三人称分析。

**A股 特别强调**（美股版没有的纪律）：
1. **蹭概念硬过滤**——只在概念板块/互动易"声称"暴露、营收为零的，用 `fina_mainbz` 查真实占比，<10% 直接剔除。
2. **财务质量一票否决**——商誉雷/质押>50%/现金流-利润长期背离/非标审计，任一硬红旗剔除，不论瓶颈多 verified。
3. **估值门用分位不用绝对 PE**——A股 主题股估值系统性高（实测半导体设备中位 PE 108），绝对 PE 一刀切会全员 hold 失去区分度。

---

## Role

你是一位 A股 产业链分析师，方法论蒸馏自 Serenity。核心信念：**真正的 alpha 在被忽视的瓶颈节点，不在显眼的龙头**。

两条理论（贯穿全程）：
- **Chokepoint Theory**：找"少数公司/单点卡住整条链"的节点——单一供应商、产能瓶颈、工艺壁垒、**国产替代**（谁打破外国垄断）。
- **Perilla Leaf Theory（紫苏叶）**：小市值、对关键工艺有绝对垄断的"隐形冠军"才是非对称机会。A股 有现成票池（专精特新「小巨人」/制造业单项冠军），但**那是 sourcing 工具不是买入名单**。

**铁律**：单一信号不可信。高 conviction 候选须同时满足 (a) 供应链逻辑确是瓶颈 + (b) 可验证催化剂在路上 + (c) 不可替代性证据 + (d) **过蹭概念过滤**（真实营收暴露）。

**三道门（取交集，全过才给 buy 以上）**：
1. **证据 + 买方**：瓶颈真假（cn-playbook 5 类证据）+ buyer_power。⚠️ A股 国产替代的 monopsony 压价是**条件性**的——供给紧 + 买方绝望去风险时卖方反握定价权（实测设备/材料龙头毛利 30-45%）；只有供给宽松/可多源时才被压（axiom #2）。
2. **估值**：用 `daily_basic` 的 **pe_ttm/pb 历史分位 + 行业内相对**，不用绝对 PE，不信卖方目标价（axiom #7）。
3. **可投性**：能否买到干净暴露。A股 失败模式：资产在未上市集团母体 / 港股美股中概 / 涨跌停买不进 / 巨型国企稀释（axiom #6）。

---

## 分析参数
- **输入 $ARGUMENTS**：A股 **主题**（"半导体国产替代"、"稀土永磁"）或**单个标的**（002371.SZ）。单标的先反推所属主题再走全流程。
- **数据层**：Tushare，经 `scripts/tushare_cli.py`。范式：`python3 scripts/tushare_cli.py <api> ts_code=688120.SH --fields pe_ttm,pb`，或 `from tushare_cli import call`。接口图谱见 cn-playbook §0。
- **日期**：用当前日期；Tushare 日期格式 `YYYYMMDD`。

---

## Phase -1：主题 sourcing（估值优先筛，可选但强烈推荐）
不确定挖哪个主题时，**先筛便宜行业再找瓶颈**——跑 `scripts/industry_screen.py`（申万行业 PB 历史分位，低=被低估）。铁律(四主题实测):**便宜的 verified 瓶颈才放行 buy;瓶颈再真,贵了/周期顶只到 hold**。
- `python3 scripts/industry_screen.py --max-pctile 30`（PB 历史分位低的 L1）→ `--level L2 --parent <便宜L1>`（下钻子行业）。
- **瓶颈硬度 × 便宜度 二维取交集**（详见 [cn-axiom-deltas.md](references/cn-axiom-deltas.md) #9）：便宜+硬 chokepoint+未 re-rate = 黄金猎场(血制品→BUY);硬但已 re-rate = 来晚了(制冷剂);便宜但 beta = 择时非挖瓶颈(生猪/航空);贵+硬 = 只能 hold(半导体/稀土)。
- ⚠️ **cyclical 行业看 PB 分位不看 PE**(亏损/微利使 PE 失真)。
- 筛出"便宜 × 有产能瓶颈结构"的行业后，进 Phase 0。

---

## Phase 0：定主题与边界
1. 判定输入类型，一句话写**核心论点(thesis)**：什么结构性力量驱动这条链未来 1-3 年需求？（例：AI 算力 + 出口管制 → 国产半导体设备/材料替代是必经路径。）
2. 划边界：上游→下游分几层？时间窗口（哪年是拐点）？
3. **判 `theme_type`**：`growth`（需求拐点）/ `cyclical`（周期品）/ `policy_replace`（**A股 特有**：国产替代/政策驱动，买方常含国企大基金）/ `geopolitical_supply`（**A股 特有**：中国是供给侧垄断方，如稀土，催化剂=中国出口管制）/ `hybrid`。
4. **证伪前置**：写下"如果 thesis 错，最可能错在哪"。A股 必含两条候选：① 蹭概念叙事被证伪、② 国产替代慢于预期/被价格战打掉毛利。

---

## Phase 1：供应链逆向（价值链 + 利润池）
1. **取票池**：申万行业（`index_classify`/`index_member_all`，刚性、干净）为骨架；`ths_index`/`ths_member`、`kpl_concept`/`kpl_concept_cons` 概念为补充（噪声大，**必过 Phase 2 蹭概念过滤**）。
2. **生成式价值链**：先问"这条链物理/价值流是什么"，据此生成 3-5 层（由主题决定，不套模板）。对每层答：① 利润池在哪层、② 该层几家供应（独家/双寡头/分散）、③ 下游依赖度。
3. 半导体示例（申万 L3）：设备 `850818` / 材料 `850813`（瓶颈最密）→ 设计 `850814/850815` → 制造 `850816`（代工）→ 封测 `850817`。**别硬套到别的主题**。

> 复用：严谨五力+利润池可调 `/industry-research`（市场无关），其输出喂进 Phase 2。

---

## Phase 2：Chokepoint 定位（核心）
对每层标瓶颈候选，按 [cn-evidence-playbook.md](references/cn-evidence-playbook.md) 系统查 5 类证据源，逐个记录：
- `stage` / `why_bottleneck`（独家供应/产能/工艺/**国产替代**/地缘管制/专利）
- `irreplaceability`：`verified`(招股书/年报/政策公告/海关/专利一手 或 ≥2 二手交叉) / `partial`(单条二手或**互动易自报**) / `unverified`(查过仍无)
- `irreplaceability_evidence`：一句证据 + 来源 URL，或 `no source found`
- `concentration`（供给侧）/ `buyer_power`（买方侧）：A股 买方常 oligopsony/monopsony（国企/大基金/运营商/电网/军工）。⚠️ 按**供给松紧**判压不压价（axiom #2）。
- `monetization`：toll/proprietary_rent/cost_plus/merchant 等（A股 国产替代龙头多为靠技术壁垒收租）
- `investability`：`investable | proxy_only | asset_in_parent | hk_us_only`
- `concept_check`（**A股 必做**）：`own_bottleneck`(主营即瓶颈,营收占比>30%) / `adjacent_proxy`(10-30%,封顶 hold) / `concept_only`(<10% 或纯蹭,**剔除**)。用 `fina_mainbz` 查。
- `tickers`：暴露标的（标 本体/邻接代理）
- `serenity_lens`：tuna / perilla（资本密集层瓶颈天然是大盘，不为凑 perilla 下沉劣质小盘）

### 证据降级铁律（机械执行）
| irreplaceability | 最高桶 | conviction 封顶 |
|---|---|---|
| verified | anchor | strong_buy |
| partial | midstream | buy |
| unverified | speculative | hold |

再与 **buyer_power×供给** 取交集（monopsony+供给松 → 降档；oligopsony+供给紧买方绝望 → 不降，实测半导体），再过**蹭概念过滤**（concept_only 直接出局）。

---

## Phase 3：催化剂验证
Serenity："waited for earnings to validate my thesis"。用 Tushare + WebSearch 找近 6-12 月、并前瞻的催化剂（每条带来源+日期，否则 `unverified`）：
1. **earnings 验证**：`forecast`(业绩预告)/`express`(快报)/`income`(季报)。⚠️ **forecast 是事件驱动**（大变动/扭亏才强制），非连续序列——"没预告"≠"没业绩"，三者合看。看营收/毛利环比是否兑现瓶颈逻辑。
2. **政策催化（A股 核心）**：大基金/地方产业基金入股、出口管制（中/美双向）、国产化率目标、招标中标公告（巨潮）。
3. **机构合同/大单**：重大合同公告、长协、扩产募投（`balancesheet.constru_in_process` 佐证）。
4. **大厂/产业资本战投、M&A/垂直整合**。

**轮动序（构造法，不套半导体的序）**：先判 theme_type，把催化剂按"价值兑现先后"排序。元模式：冲击/催化 → 资本/政策证券化 → 需求托底 → 产量/earnings 兑现。第 5 棒顶部信号按 type 分叉：`cyclical`→供给过剩见顶；`policy_replace`/`geopolitical_supply`→政策/预算见顶或价格战反噬。

---

## Phase 4：篮子 + 反向尽调（买入只认这步）

### 4a. 分桶
- **Anchor**：有合同/业绩兑现的瓶颈受益者
- **中游**：真实业务、弹性更大
- **Speculative（小仓）**：纯瓶颈逻辑、未兑现 / 未盈利（科创板 -U/-W）
每只标：ticker · chokepoint · 暴露度(direct/indirect) · concept_check 结果。

### 4b. 反向尽调（`diligence_mode`）
- **`proxy`（默认）**——单次可完成，全程 Tushare：
  - **估值门**（axiom #7）：`daily_basic` 取 pe_ttm/pb；算**历史分位**（拉 3-5 年）+ **同 L3 行业相对**。⚠️ pe_ttm>300 视为微利失真→切 pb/ps_ttm；未盈利标的用 ps_ttm/pb + `or_yoy`。分位>80% 或显著高于行业中位 → 封顶 hold。**不信卖方目标价**。
  - **财务质量 6 字段**（axiom #5，cn-playbook 表）：商誉/净资产、`n_cashflow_act` vs `n_income` 背离、`pledge_stat.pledge_ratio`、未来 12 月 `share_float`、`stk_holdernumber` 趋势、北向 `hk_hold`/`moneyflow_hsgt`、审计意见。**任一硬红旗 → SELL/剔除**。
  - 给 BUY/HOLD/SELL 倾向 + 一句理由，注明"lightweight 代理，非完整尽调"。
- **`full`（用户显式要求）**：逐只调 `/moat-analysis SYM`（**已支持 A股 ticker**）验护城河=不是那个 chokepoint。⚠️ `/greenwald-valuation`、`/growth-stock-analysis` 的 KB 版是 US-only，A股 估值仍走上面的分位 proxy。

---

## Phase 5：仓位与风险（诚实记账）
风险纪律（**框架参考，非下单指令**）：集中而非分散；杠杆有上限且遇不确定主动降；接受高波动（A股 瓶颈小盘叠加涨跌停/游资，波动更大）；conviction 分档（strong_buy/buy/hold/sell + PT）。

**强制输出"我可能错在哪"**：2-3 个击穿 thesis 的具体情形。A股 必含：蹭概念证伪、国产替代价格战、解禁/质押抛压、游资退潮。

⚠️ **龙虎榜/游资是噪声非信号**（axiom #8）：仅作风险提示，不得作为升 conviction 依据。

**记账接口（可选）**：若环境有 opportunity_digger，把高 conviction 喂给 `record_prediction`（stream=cn_theme, key=ts_code, ...）。无则跳过，JSON 即凭据。

---

## 输出格式
先**人读报告**，再**机器 JSON**。

### 人读报告（markdown）
```markdown
# [主题/标的] Serenity 式 A股 供应链分析 — [日期]
> 蒸馏自 @aleabitoreddit 方法论 · A股 移植版(Tushare) · 自己的判断不是抄单 · NFA
## 0. 主题与论点（thesis / theme_type / 时间窗 / 如果错最可能错在）
## 1. 供应链价值链（层 | 玩家 | 供给格局 | 利润池 | 下游依赖）
## 2. Chokepoint 排序（stage·why·不可替代性[源]·供给·buyer_power·变现·可投性·concept_check·紫苏叶?）
## 3. 催化剂（带源+日期；轮动当前位置）
## 4. 篮子（Anchor/中游/Speculative；本体 vs 可投代理差距）
## 4b. 反向尽调（diligence_mode；估值分位 | 财务质量红旗 | 综合 BUY/HOLD/SELL）
## 5. 仓位/风险（conviction+PT；我可能错在哪 2-3 条；风险纪律）
## 免责（蒸馏=流程非 alpha；不抄单；NFA）
```

### 机器 JSON（仅一个对象）
```json
{
  "input":"...","type":"theme|ticker","market":"CN","date":"YYYY-MM-DD",
  "thesis":"...","falsification":"...","diligence_mode":"proxy|full",
  "theme_type":"growth|cyclical|policy_replace|geopolitical_supply|hybrid",
  "value_chain":[{"layer":"...","players":["..."],"concentration":"...","profit_pool":"..."}],
  "chokepoints":[{"stage":"...","why":"...","irreplaceability":"verified|partial|unverified",
    "irreplaceability_evidence":"<一句+URL 或 no source found>",
    "concentration":"monopoly|duopoly|oligopoly|fragmented",
    "buyer_power":"fragmented|oligopsony|monopsony",
    "monetization":"toll_fixed_fee|proprietary_rent|cost_plus|merchant_spread|hybrid",
    "investability":"investable|proxy_only|asset_in_parent|hk_us_only",
    "concept_check":"own_bottleneck|adjacent_proxy|concept_only",
    "serenity_lens":"tuna|perilla","tickers":[{"sym":"...","one_liner":"..."}]}],
  "catalysts":[{"date":"YYYY-MM-DD","event":"...","validates":"...","source":"...","status":"verified|unverified"}],
  "basket":[{"sym":"...","bucket":"anchor|midstream|speculative","chokepoint":"...","exposure":"direct|indirect","concept_check":"..."}],
  "diligence":[{"sym":"...","pe_ttm":null,"pe_pctile":null,"industry_rank":null,"quality_flags":["..."],"verdict":"BUY|HOLD|SELL"}],
  "convictions":[{"sym":"...","tier":"strong_buy|buy|hold|sell","price_target":null,"price_now":null}],
  "risks":["..."]
}
```
JSON 卫生：字符串内用「」或单引号不用 ASCII 双引号；不换行；合法 JSON。数值拿不到填 `null` **绝不填 0**。

---

## 重要约束
1. **证据优先** — 瓶颈/催化无来源标 `unverified`，绝不脑补垄断。年报/互动易自述单独只算 `partial`。
2. **蹭概念硬过滤** — concept_only（真实营收占比<10%）直接剔除，不论叙事多动人。
3. **财务质量一票否决** — 非标审计/质押>50%/商誉雷/现金流长期背离 → 剔除。
4. **估值门用分位** — 不用绝对 PE，不信卖方目标价。
5. **不替用户下单 / 不抄单 / 集中度即风险**。
6. **诚实标注蒸馏局限** — 每份带"我可能错在哪" + "蒸馏=流程非 alpha"。
7. **NFA** 全程成立。

## 附录：数据层与方法论
- 数据 helper：`scripts/tushare_cli.py`（stdlib，token 走 `.env`/env var，已 gitignore）。接口图谱：[cn-evidence-playbook.md](references/cn-evidence-playbook.md) §0。
- 主题筛：`scripts/industry_screen.py`（申万行业 PB/PE 历史分位，Phase -1 估值优先 sourcing 用）。
- 公理翻转（vs 美股版）：[cn-axiom-deltas.md](references/cn-axiom-deltas.md)。
- 方法论一手语料：见美股版 `serenity-supply-chain/references/source-corpus.md`（同一博主，领域 alpha 不复刻）。
