---
name: moat-analysis
description: "Per-company moat analysis using Greenwald & Kahn's Competition Demystified framework. Runs the 3-step test (industry map + 5-10y share stability + sustained ROIC>WACC), classifies the moat by Greenwald's 3 sources (supply / demand-captivity / scale), maps local-dominance scope, and assesses fade horizon. Outputs structured JSON to the moat_snapshots KB, consumed by /greenwald-valuation Phase 2. Use when: you want a rigorous moat verdict for a US/HK/A-share ticker, OR you want to refresh a stale moat snapshot before running a Greenwald valuation."
user_invocable: true
argument: "company symbol + market (e.g. AAPL US, 600519 A). Optional: --preanalysis <path> to reuse ROIC/WACC from greenwald preanalysis; --industry <Sector/Industry> if industry KB exists."
tools: Read, Write, Bash, WebSearch
---

# Moat Analysis — Greenwald Competition Demystified

## 目的

按 Greenwald & Kahn《竞争优势：透视企业护城河》(Competition Demystified, 2005) 的方法论，对**单只股票**做护城河识别 + 类型分类 + 局部主导测试 + 衰退期评估，输出结构化 JSON 写进 `moat_snapshots` KB。被 `/greenwald-valuation` Phase 2 消费替代当前的"7 选 1 一句话理由"判断。

与 `/industry-research` (Porter 五力) 的关系：
- Porter = 行业层面，问"这个行业能否赚钱"
- Greenwald = 公司层面，问"这家公司在这个行业里**特别**能不能赚钱"
- Greenwald 反对 Porter 五力等权：他认为**只有进入壁垒**真正决定可持续利润，其他四力都是次要的
- 本 skill 可以**借用** `industry-research` 的产物（如果 KB 有），但不依赖它

## 输入

- `symbol`: 股票代码（例：`AAPL`、`600519`）
- `market`: `US` / `A` / `HK` / `Crypto`（默认 US）
- `--preanalysis <path>`（可选）: greenwald preanalysis JSON 路径，用于复用 ROIC/WACC，避免重算
- `--industry <Sector/Industry>`（可选）: 强制走特定 industry 边界（否则用 tickers 表的 sector/industry）
- `--brief`（可选）: 减少 WebSearch 到 5-8 次，confidenceFlags 大量降级

## 工作流程

### Phase 0 — 输入校验 + 数据准备 + 路由

1. 校验 `symbol` 在 KB tickers 表存在
2. 如有 `--preanalysis`：Read JSON，提取 `phase4.avgRoic5y`、`phase5.wacc`、`phase5.roicMinusWacc`、`phase5.excessReturnPass`
3. 如无 preanalysis：标记 `step2bExcessReturns.sourceOfNumbers = "web"`，Phase 2 时用 WebSearch 拉历史 ROIC
4. 如有 `--industry` 或 ticker 有 sector/industry：Read 对应 `industry_snapshots`（若 KB 已有），用于 Phase 1 行业地图

#### Phase 0 路由表（v0.1.1，**必跑**）

检查 `preanalysis.notes`、`preanalysis.phase0.classification`、ticker sector/industry，按下表加载对应 adjustment 文档。**路由结果决定后续 Phase 2-4 走默认流程还是改写流程**。

| 触发信号 | 加载 adjustment | 改写哪几个 phase |
|---|---|---|
| `Type C (financial)` 或 GICS sector ∈ {Financial Services / Banks / Insurance / Diversified Financials / Capital Markets} | [`adjustments/financial-companies.md`](adjustments/financial-companies.md) | Step 2b 用 ROTCE 替代 ROIC；moatType 偏向 `regulatory_scale`/`demand_plus_scale`；区域银行用 scale_local + MSA 级份额；fadeHorizon 按金融业基线 |
| `capital-return-machine` 或 `ARV ≤ 0` | （v0.2 待加 `adjustments/capital-return-machine.md`，目前借用 greenwald-valuation 的同名 doc） | Step 2b 用 earnings yield 而非 ROIC-WACC；moat 评估时关注资本配置质量 |
| `structural-break-hint` | （v0.2 待加） | Step 2a 用中位数判断份额，不用 mean；fadeHorizon 默认下调一档 |
| `Industry/sector not populated` | 自行 WebSearch sector → 重跑路由检查 | 同上 |
| 上述都不命中 | 无需 adjustments | 走 SKILL.md 默认流程 |

**严禁跳过路由检查**。AAPL/KO 等"正常"公司无需 adjustment 也要在 `confidenceFlags.frameworkFit` 字段显式标 `"high"` 并在 narrative 里写明"路由检查通过，无需 adjustment"。

### Phase 1 — 行业地图（Step 1 of 3-step test）

> "确认企业所处的竞争领域。企业实际上位于哪些市场？每个市场的竞争者分别是谁？" — Ch.4

参考 [`frameworks/three-step-test.md`](frameworks/three-step-test.md) 详细方法。

**输出 `industryMap`**:
- `segments[]`: 公司所处的细分市场（不是整个行业，是公司**实际**竞争的子集）。每段列出 leaders + 公司自己的位置
- `boundaryWarning`: 如果发现 sector/industry 边界太粗（典型：`Software/Application`、`Industrials/Trucks`），警告但不中断

**WebSearch 预算**: 2-4 次。优先用 10-K 自报的细分 + Statista/IDC 的份额数据。

### Phase 2 — 3 步检验（Step 2-3 of 3-step test）

> "在位企业是否保持稳定的市场份额？它们是否长时间拥有非常强的盈利能力？" — Ch.4

参考 [`frameworks/three-step-test.md`](frameworks/three-step-test.md)。

**输出 `threeStepTest`**:

#### Step 2a — 市场份额稳定性 (`shareStabilityPass`)

- WebSearch 找 **5-10 年** top 3 玩家的份额时间序列
- `leaderTurnover`:
  - `none`: top 1 不变 + top 3 名单不变 → 强信号
  - `minor`: top 1 不变但 top 3 有进出 → 弱通过
  - `major`: top 1 换过人 → **直接 fail**
- `pass = leaderTurnover !== "major"`
- Greenwald 强调："市场份额随机波动 ±5pp 不是问题，**有方向性的趋势变化**才是问题"

#### Step 2b — 超额回报 (`excessReturnsPass`)

- 优先用 preanalysis 的 `avgRoic5y - wacc`；没有就 WebSearch 公司近 5-10 年 ROIC + 估算 WACC（行业 beta + 10y Treasury + 5% ERP）
- `windowYears`: 行业调整 — 软件 5-7y、消费品 5-10y、资源/航空 8-10y
- `pass = (avgRoic - wacc) > 0.03` (300bps 缓冲；噪声以下不算护城河)

#### Step 3 — 类型识别 (`step3Classification`)

只有 `pass2a && pass2b` 才进 Step 3。否则 `sourceFamily = "none"`，工作流跳到 Phase 6 收尾。

按书的 3 大来源（Ch.2-3）分类：
- `supply` — 供给侧成本优势（专利、独家投入、流程 know-how）
- `demand` — 需求侧客户锁定（习惯 / 转换成本 / 搜寻成本）
- `scale` — 规模经济（固定成本占比高 + 相对份额领先）
- `mixed` — 上面 2 个或以上同时存在（书中说**最强的护城河是 scale + customer captivity 叠加**，Ch.3）

详细机制识别 → [`frameworks/three-sources.md`](frameworks/three-sources.md)。

### Phase 3 — 三源拆解 (`threeMoatSources`)

对每一类（supply / demand / scale）独立判断 `hasAdvantage` + 具体机制 + evidence。即使 Step 3 已经归为某一类，**也要把另外两类显式标 `false` 并给理由**——这是书的核心要求："理解护城河的来源比给它贴个标签更重要"。

参考 [`frameworks/three-sources.md`](frameworks/three-sources.md)，含每类 1-2 个 canonical 案例。

### Phase 4 — 局部主导 (`localDominance`)

> "竞争优势从本质上来说是局部的和特定的，而不是普遍的和分散的。" — Ch.1

参考 [`frameworks/local-dominance.md`](frameworks/local-dominance.md)。

判断公司的护城河 scope。**v0.1.1: `scope` 是 array** — 因为真实的护城河往往跨多个 scope：

- `global` — 全球级（罕见。Coca-Cola 的全球品牌、Visa 的卡网络、Microsoft Windows）
- `regional` — 地理局部（Wal-Mart 阿肯色起家、本地银行、本地零售）
- `segment` — 产品/市场段（Apple smartphone OS、Intel 数据中心 CPU）
- `none` — 没有局部主导（应当与 `moatVerdict = none` 一致）

**典型组合**:
- `["global"]` — 纯全球护城河（极少见）：MSFT Windows
- `["regional"]` — 纯本地：USB community bank
- `["segment"]` — 段内主导：GS investment banking
- `["global", "regional"]` — KO（全球品牌 + 区域瓶装 local-scale）
- `["global", "segment"]` — AAPL（全球生态 + premium tier 段）, V（全球网络 + 持卡人/商户段）
- `["regional", "segment"]` — 区域银行 + 私行段：USB wealth management

如果 scope 包含 `global`，evidence 必须给至少 2 个国家的份额/主导数据。

并识别 `historicalGrowthPattern`:
- `concentric_expansion` — Wal-Mart 模式（从核心同心圆向外扩）→ 高分
- `segment_pivot` — Apple 模式（电脑→iPod→iPhone→服务）→ 中分
- `broad_assault` — Sears、IBM 复印机 模式（远离核心横扫）→ **红旗**

### Phase 5 — 战略博弈 (v0.2，默认 skip)

v0.1 暂不做。Output 中 `strategicInteraction` 字段省略（`undefined`，TypeScript optional 字段）。

v0.2 将覆盖书 Ch.8-15：囚徒困境、进入/先占博弈、合作框架。

### Phase 6 — 衰退期评估 (`fadeRisk`)

v0.1.1: 量化的 4 档判断（消除"两个分析师不会收敛"问题）。每档有 **2 个必要条件**：1) 来源 / scope 强度 + 2) 已识别威胁的时间紧迫性。

| Horizon | 来源 / scope 条件 | 威胁紧迫性 | 典型案例 |
|---|---|---|---|
| `fade_under_5y` | sourceFamily = single (supply/demand/scale) **AND** scope 数组只含 1 元 | 已存在 ≥1 个**已发生 / <3年内会发生**的颠覆事件 | LLY 旧 GLP-1 专利将到期；Kodak 数码替代胶卷 |
| `fade_5_to_15y` | sourceFamily ∈ {single, mixed} **AND** scope = `[regional]` 或 `[segment]` | 已识别 ≥2 个具体威胁，时间线 3-15 年 | V/MA（CBDC/stablecoin 长期）；JPM（fintech）；区域银行 |
| `fade_over_15y` | sourceFamily ∈ {mixed, demand_plus_scale, regulatory_scale} **AND** scope 数组 ≥2 元（多 scope 叠加）| 威胁存在但时间线 >15 年 OR 监管反向加固在位者 | KO（健康风潮但消费习惯极慢）；MSFT Windows；JPM 监管堡垒 |
| `indefinite` | sourceFamily = demand_plus_scale **AND** scope 含 `global` **AND** 50+ 年历史 | 没有可识别的颠覆路径 | Coca-Cola 品牌（150+ 年）、Visa 网络（但是 fintech 已让它降到 fade_5_to_15y） |

**强制约束**:
- `historicalGrowthPattern = "broad_assault"` → `fadeHorizon` 最多 `fade_5_to_15y`（公司管理在偏离核心，护城河必然侵蚀）
- 银行业（按 financial-companies.md）：默认 baseline 是 `fade_over_15y`（监管堡垒），但**broad_assault** 强制降到 `fade_5_to_15y`（Citigroup 教训）
- `confidenceFlags.frameworkFit = "low"` → fadeHorizon 不能选 `indefinite`（不了解的行业不要给最强结论）

`threats[]`: 2-4 条具体威胁，**每条要带时间锚点**（"2026 EU DMA 已生效"，"GLP-1 旧专利 2031 到期"，"美国 CBDC 立法 2027 预期"）；
`historicalAnalogues[]`: 2-3 个失败先例，**每条要带年代**（如 `["Kodak (1998-2012 胶卷→数码替代)", "Polaroid (1990-2001)"]`）。

### Phase 7 — 综合输出 + 上传

#### 7.1 综合判断 (`moatVerdict`)

v0.1.1 加了 `strong_mixed` 一档（Greenwald 明确说 multi-source 叠加是**结构性最强**的护城河，不能跟 single-source 同等对待）。

```
strong_mixed: pass2a && pass2b && (≥2 三源 hasAdvantage=true) && fadeHorizon >= fade_5_to_15y
              (注：moatType 必须是 demand_plus_scale / regulatory_scale / mixed，不可单 source)
strong:       pass2a && pass2b && (恰好 1 个三源 hasAdvantage=true) && fadeHorizon >= fade_5_to_15y
borderline:   pass2a && pass2b && (3 来源都 false OR fadeHorizon = fade_under_5y)
              OR (pass 任一 = false 但 ROIC - WACC ∈ [0, 3pp] 或份额 minor turnover)
none:         pass2a = false (major turnover) OR (ROIC - WACC < 0)
```

银行/金融按 adjustments/financial-companies.md：用 ROTCE - CoE 替代 ROIC - WACC。

#### 7.2 Greenwald 估值 hints (`greenwaldHints`)

把本 skill 的 8 值 `moatType` 映射到 greenwald-valuation 的 7 值 enum（v0.1.1 扩了 `demand_plus_scale` + `regulatory_scale`，映射更明确）：

| 本 skill `moatType` | greenwald-valuation `suggestedValuationMoatType` | 备注 |
|---|---|---|
| `supply_cost` | `cost_advantage` | 单源成本优势 |
| `demand_captivity` | `customer_captivity` | 习惯/转换成本/搜寻成本 |
| `scale_local` | `scale` | Wal-Mart 类 |
| `scale_global` | `scale` | Intel/Boeing 类（罕见） |
| **`demand_plus_scale`** | `customer_captivity` (主) + greenwald-valuation 应当注意是叠加 | KO/MSFT/V/COST — Greenwald 最强护城河 |
| **`regulatory_scale`** | `regulatory` | JPM/NEE/SO/utility |
| `mixed` (含 network 占主导) | `network_effects` | Facebook/WeChat 类 |
| `mixed` (含 brand 占主导) | `brand` | 单 brand 主导的混合 |
| `mixed` (其他组合) | `customer_captivity` 或最强的 single source | fallback |
| `none` | `none` | |

`overrideValuationPhase2`: `true` 当 (`moatVerdict ∈ {strong_mixed, strong}`) 且**所有** `confidenceFlags` 都 ≥ `medium`；否则 `false`（greenwald skill 可参考但应当独立判断）。

#### 7.3 案例模式匹配 (`casePatternMatches`)

从 [`case-patterns/`](case-patterns/) 里选 1-3 个最相似的 canonical case 标 similarity。当前 v0.1.1 提供：
- [`walmart-local-scale.md`](case-patterns/walmart-local-scale.md): 局部规模 + 客户黏性叠加（零售/物流/服务密度）
- [`coke-pepsi-stable-coop.md`](case-patterns/coke-pepsi-stable-coop.md): 双寡头稳定合作 + 全球品牌（消费品/快消品双寡头）
- [`apple-segment-dominance.md`](case-patterns/apple-segment-dominance.md): 段内主导 + 生态绑定（硬件+服务+ premium tier）
- [`visa-two-sided-network.md`](case-patterns/visa-two-sided-network.md): 双边网络 + 全球规模 + 监管壁垒（payments/exchanges/marketplaces，金融业首选锚点）

#### 7.4 Narrative (200 词)

1-2 段总结：护城河类型、scope、为什么 ROIC 持续 > WACC、未来 5-10 年最大威胁。**不要列数字**——数字在结构化字段里。

#### 7.5 Write + Upload

```bash
DATE="$(date +%Y-%m-%d)"
OUT_PATH="/tmp/moat-${SYMBOL}-${DATE}.json"
# 完整 JSON 见 templates/output-schema.md

ENV_FILE="$(find /Users/tang/Projects/value-eye/.claude/worktrees -maxdepth 3 -name .env.local 2>/dev/null | head -1)"
[ -z "$ENV_FILE" ] && ENV_FILE="/Users/tang/Projects/value-eye/.env.local"
TOKEN=$(grep ^GREENWALD_UPLOAD_TOKEN "$ENV_FILE" | cut -d= -f2)

curl -sS -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  --data @${OUT_PATH} \
  http://localhost:3000/api/kb/moat-snapshots
```

期望响应：`{"ok":true,"rowsUpserted":1,"snapshotDate":"...","symbol":"..."}`

---

## Token 预算

- WebSearch: 8-15 次（Phase 1 行业地图 3-4 + Phase 2 份额时间序列 3-5 + Phase 3 三源 evidence 2-3 + Phase 6 威胁 1-2）
- 用 `--preanalysis` 可省下 Phase 2b 的 2-3 次搜索
- LLM token: ~20K input + 6K output ≈ $0.15
- **单 ticker 合计 ~$0.50-0.80**

如果跑超过 20 次 WebSearch 未收敛 → STOP，把已收集部分填进 JSON，confidenceFlags 大量降级 `low`。

---

## 错误处理

- ROIC 数据缺失（且无 preanalysis）→ `step2bExcessReturns.pass = false`、`sourceOfNumbers = "manual"`、evidence 写明无数据
- 份额数据找不到 → `leaderTurnover = "unknown"`、`pass = false`、confidenceFlags.shareStability = "low"
- WebSearch fail → 部分字段 `null`，照样 Write + Upload，下次刷新再补
- Industry KB miss → 不阻断，自行做 Phase 1 行业地图
- Upload fail → JSON 留在 `/tmp/`，输出错误让用户手动重试

---

## 输出 schema 引用

- TypeScript: [`src/server/kb/moatSnapshots.ts`](/Users/tang/Projects/value-eye/src/server/kb/moatSnapshots.ts)
- DB: [`supabase/migrations/0019_kb_moat_snapshots.sql`](/Users/tang/Projects/value-eye/supabase/migrations/0019_kb_moat_snapshots.sql)
- 完整 JSON 实例 + 字段释义：[`templates/output-schema.md`](templates/output-schema.md)

---

## v0.1 限制 / v0.2 计划

**v0.1 (现在)**:
- Phase 1-4 + Phase 6-7 完整
- Phase 5（战略博弈）跳过
- 3 个 canonical case patterns

**v0.2 (计划)**:
- Phase 5：囚徒困境 / 进入-先占博弈 / 合作框架（书 Ch.8-15）
- 加 5-8 个 case patterns：Kodak/Polaroid 失败案例、Kiwi Airlines、Nintendo 第三方策略、Sotheby's-Christie's 反卡特尔
- 加 industry-specific adjustments（半导体、银行、监管行业）
- 自动把博弈论分析嵌入 fadeRisk
