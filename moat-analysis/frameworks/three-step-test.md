# Three-Step Test (Ch.4)

> Greenwald & Kahn 在 Ch.4 给出了护城河识别的可操作流程。本框架供 SKILL.md Phase 1 + Phase 2 引用。

## Step 1 — 确认竞争领域 (Phase 1 输出)

> "企业实际上位于哪些市场？每个市场的竞争者分别是谁？" — Ch.4, p.62

**做什么**: 列出公司**实际**竞争的细分市场，不是宽泛的"行业"。每段标出 top 3 玩家。

### 反模式

| 错误做法 | 为什么错 | 正确做法 |
|---|---|---|
| 把 Apple 列在"消费电子" | 太宽。Apple 在智能手机段是高分领导者，在笔记本段是中分挑战者，在服务段是高速成长玩家 | 拆成 smartphone / laptop / tablet / wearables / services 5 个段 |
| 把 Coca-Cola 列在"饮料" | 太宽。Coke 在 carbonated soft drink (CSD) 是双寡头一方，在咖啡/水/果汁是次要玩家 | 拆成 CSD / bottled water / juice / energy drinks |
| 把 Wal-Mart 列在"零售" | 太宽。Wal-Mart 在 discount general merchandise 是全球领导者；在 grocery 是 #1（但份额仅 ~26%）；在 e-commerce 是 #2（远落后于 Amazon） | 拆成 discount GM / grocery / e-commerce |

### 边界警告 (`boundaryWarning`)

如果输入的 sector/industry 一看就太宽（e.g. `Software/Application`、`Industrials/Trucks`、`Materials/Chemicals`），在输出 JSON 里写 `boundaryWarning: { reason, suggestedSplit }`。但**不要中断分析**——continue with best-effort 切分。

### 输出 schema (摘)

```jsonc
"industryMap": {
  "segments": [
    {
      "name": "Smartphone OS",
      "leaders": ["AAPL", "Samsung (Android)", "Google (Android)"],
      "position": "leader",
      "shareEstimate": 0.55  // illustrative; cite real source in evidence
    },
    {
      "name": "Premium laptop",
      "leaders": ["AAPL", "DELL", "HPQ", "LNVGY"],
      "position": "challenger",
      "shareEstimate": 0.16
    }
  ],
  "boundaryWarning": null  // or { reason: "...", suggestedSplit: ["..."] }
}
```

---

## Step 2a — 市场份额稳定性 (Phase 2 输出)

> "在位企业是否保持稳定的市场份额？" — Ch.4, p.63

### 数据要求

- **窗口**: 5-10 年。短于 5 年看不出趋势；长于 10 年可能跨越结构性变化。
- **粒度**: top 3 玩家每年的份额。理想：年度时间序列。退而求其次：起点 vs 终点 vs 中点 3 个截面。
- **来源优先级**: 10-K 自报 → Gartner/IDC/Statista → 行业协会 → 一般新闻

### 评判规则

| `leaderTurnover` | 标准 | `pass` |
|---|---|---|
| `none` | top 1 名字 + top 3 名单都没变 | ✅ true |
| `minor` | top 1 没变，但 top 3 里有 1 个换人 | ✅ true (弱) |
| `major` | top 1 换过人，或 top 3 里 2+ 换人 | ❌ **false** |
| `unknown` | 数据找不到 | ❌ false + confidenceFlag=low |

### v0.1.1: Firm-level vs Brand-level 评估

Greenwald 在 firm level 评估护城河（书 Ch.4 明确）。但有时**公司层面稳定，品牌层面有动荡**（KO 的 Sprite 2024 超越 Pepsi-brand 是品牌级，不是公司级）。

规则：
- **默认用 firm-level**（KO + PEP + KDP 的公司份额）
- **如果有公司多品牌而品牌间存在替代**（如 Coke / Sprite / Diet Coke 同属 KO），**额外在 evidence 字段说明品牌级动荡**，但不改变 firmLevel pass
- **如果公司份额来自单一 brand**（如 LLY 主要靠 Mounjaro+Zepbound），firm-level = brand-level，不分别评

输出示例：
```jsonc
"step2aShareStability": {
  "windowYears": 10,
  "evidence": "Firm-level top-3 stable (KO 45%, PEP 25%, KDP 10% all unchanged 2014-2024). Brand-level: Sprite passed Pepsi-brand 2024 (intra-company substitution, not adverse to KO's firm-level moat).",
  "leaderTurnover": "none",
  "pass": true
}
```

### 区域 / MSA 级（金融、本地零售专用）

银行 / 本地零售 / 本地服务的份额**必须在 MSA / 服务区级评估**，不是全国。
- 银行：FDIC Summary of Deposits per MSA
- 区域零售：state / metro 级份额
- 不能用全国份额判断 Wal-Mart 在阿肯色州的护城河

详见 [`../adjustments/financial-companies.md`](../adjustments/financial-companies.md)。

### Greenwald 的关键洞察 (Ch.1, p.27)

> "市场份额随机波动 ±5pp 不是问题。**有方向性的趋势变化**才是问题。"

所以判断要看**趋势**，不只是数字本身：
- 一家公司份额 5 年从 30% → 35% → 30% → 32% → 30% → **稳定**，pass
- 一家公司份额 5 年从 35% → 32% → 28% → 24% → 20% → **趋势性流失**，fail（即使每年只跌 3pp）

### 反模式

❌ "公司份额 20%，市场分散" → 不能直接结论。要看是否在**自己的细分市场**有主导。Wal-Mart 美国零售总份额 < 10%，但在 discount GM 段超过 50%。

❌ "份额近 10 年下降" → 不能直接 fail。要看是否是**主动放弃低利润段**（如 Apple 退出低端笔记本）vs 被动失守。

---

## Step 2b — 超额回报持续性 (Phase 2 输出)

> "它们是否长时间拥有非常强的盈利能力？" — Ch.4, p.63

### 数据要求

- **窗口**: 行业调整
  - 软件 / SaaS / 互联网: **5-7 年**（周期短）
  - 消费品 / 工业品 / 半导体: **5-10 年**
  - 资源 / 航空 / 重资产: **8-10 年**（周期长，需跨越一个完整周期）
  - 金融 / 保险: 用 ROTCE 而不是 ROIC，窗口同上
- **指标**: ROIC（不是 ROE，因为 ROE 受杠杆影响）
- **基准**: WACC（同行业 + 同 beta 估算）

### 评判规则

```
excess = avgRoic - wacc
pass = excess > 0.03   // 300bps 缓冲，过滤噪声
```

300bps 这个阈值的依据：
- ROIC 算法本身有 ±100-200bps 误差（资本化口径、商誉处理、租赁口径）
- WACC 估计有 ±50-150bps 误差（beta 选取、ERP 假设）
- 合并误差 ~300bps，低于这个数值不能可靠判断"超额"

### 用 preanalysis 还是 web

| 情况 | sourceOfNumbers | 怎么做 |
|---|---|---|
| 调用方传了 `--preanalysis` JSON | `preanalysis` | 直接读 `phase4.avgRoic5y` + `phase5.wacc`，不重算 |
| 没有 preanalysis，但 KB 有 derived_metrics | `web` | 用 KB 算 ROIC，WACC 用行业 beta + 10y Treasury + 5% ERP 估算 |
| 都没有 | `manual` | `pass = false` + evidence: "no historical ROIC data" |

---

## Step 3 — 类型识别 (Phase 2 输出)

只有 `pass2a && pass2b` 才走 Step 3。否则 `sourceFamily = "none"`。

按 Greenwald 的三大来源（Ch.2-3）分类。**详细机制识别 → [`three-sources.md`](three-sources.md)**。

### 决策树

```
Step 3 起点: 公司有持续超额 ROIC，份额稳定。
│
├── Q1: 公司有可识别的成本优势吗？(专利 / 独家投入 / 流程 know-how / 区位)
│   ├── 是 → 候选: supply
│   └── 否 → 跳 Q2
│
├── Q2: 客户切换到对手有显著代价吗？(习惯 / 转换成本 / 搜寻成本)
│   ├── 是 → 候选: demand
│   └── 否 → 跳 Q3
│
├── Q3: 固定成本占总成本 >30% 且公司相对份额 >2x 第二名？
│   ├── 是 → 候选: scale
│   │   └── 子问 Q3a: 优势是否依赖密度 / 本地履约 (零售 / 物流 / 银行 / 餐饮)？
│   │       ├── 是 → scale_local（份额比较应该用 territory / MSA 级，不是全国）
│   │       └── 否 → scale_global（R&D / 网络 / 网络效应可全球复用）
│   └── 否 → ⚠️ Step 2 通过但 Step 3 找不到来源，可能是周期性 / 一次性，标 borderline
│       └── 例外: 如果**全国份额 < 2x 但 territory 份额 ≥ 2x**（KO/JPM/USB 等 local-scale 公司），改判 scale_local + 在 evidence 写明 territory 数据
│
└── 检查多源叠加: 上面 Q1-Q3 有 2 个或以上是"是" → sourceFamily ∈ {demand_plus_scale / regulatory_scale / mixed}
    └── v0.1.1: 优先用显式组合值
        - demand + scale 同时存在 → `demand_plus_scale`（Greenwald 最强护城河，KO/MSFT/V/COST）
        - scale + regulatory（银行/utility）→ `regulatory_scale`
        - 其他组合 → `mixed`，subMechanism 写清楚哪几源叠加
    └── 书中说: 最强的护城河永远是 **scale + customer captivity 叠加** (Ch.3, p.50)
```

### 输出 schema (摘)

```jsonc
"step3Classification": {
  "sourceFamily": "demand",  // supply | demand | scale | mixed | none
  "subMechanism": "habit + brand-driven switching cost",
  "evidence": "Repeat purchase rate ~85%, top-3 brands hold 80%+ share for 30+ years (per 2023 Nielsen US CSD data)."
}
```

---

## 检查清单（Phase 2 完成前）

- [ ] `industryMap.segments` 至少有 1 段，且公司在该段的 `position` 已标
- [ ] `step2aShareStability.windowYears >= 5` 且 evidence 引用了具体来源
- [ ] `step2bExcessReturns.windowYears` 跟行业匹配（不是默认 5）
- [ ] 如果 Step 2 任一 fail，Step 3 必须 `sourceFamily = "none"` 且跳过 Phase 3 三源拆解的"为什么 hasAdvantage=true"部分
- [ ] `confidenceFlags` 显式标了 shareStability、excessReturns 的置信度
- [ ] v0.1.1: 如果是金融业，已经走 [`../adjustments/financial-companies.md`](../adjustments/financial-companies.md)
- [ ] v0.1.1: `confidenceFlags.frameworkFit` 显式标了（一般公司=high，需 adjustment 且已加载=high，需 adjustment 但未加载=low）

---

## v0.1.1: Confidence Flags Rubric（量化评分标准）

为消除"high/medium/low 凭感觉"的问题，每个 confidence flag 用以下标准：

### `shareStability`
- **high**: ≥3 来源（10-K + 独立行业报告如 Statista/IDC/Gartner + 协会数据）一致 + 10+ 年时间序列
- **medium**: 1-2 来源 + 5-9 年数据
- **low**: 数据零散 / 单 source / < 5 年 / 数字间偏差 >20%

### `excessReturns`
- **high**: preanalysis 提供 ≥5 年 ROIC（或银行业 ROTCE）+ 跨周期数据
- **medium**: preanalysis 提供 3-5 年数据 / 或自行 WebSearch 补齐了 ≥5 年 / 或单源但权威（FactSet/Capital IQ）
- **low**: 短窗口 / 多重 GAAP 调整 / 数字与 peer 偏差 >50% 无法解释

### `moatClassification`（三源识别置信度）
- **high**: 三源各自有 ≥2 个量化 evidence（重购率、相对份额、固定成本占比等）+ 没有源间冲突
- **medium**: 多数源有 1 个量化 evidence + 一类基于定性判断
- **low**: 三源都是定性描述 / 主导源不明 / 跨段公司无法在 firm level 收敛

### `localDominance`
- **high**: scope 数组里每个 scope 都有数据支撑 + boundaryDescription 具体到地理/段
- **medium**: scope 数组单值 + boundary 较宽泛
- **low**: scope 选择基于推断 / boundary "全美市场" 这种粗描述

### `fadeRisk`
- **high**: 已识别 ≥2 个具体威胁 + 历史 analogues + 量化时间线
- **medium**: 1-2 个威胁 + 模糊时间线
- **low**: 仅 "未来不确定" 这种无内容判断

### `frameworkFit`（v0.1.1 新增）
- **high**: 行业是 SKILL.md/case-patterns 直接覆盖的（零售/消费品/科技平台/支付），或已走对应 adjustment
- **medium**: 行业**沾边**但需要分析师创造性映射（如保险公司归入 financial 但产品差异大）
- **low**: 行业**没有任何 case pattern / adjustment**（如纯周期股、矿业、海运、生物科技 single-asset 公司）→ 应当下调整体 verdict 一档
