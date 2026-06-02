---
name: industry-research
description: "Deep industry research producing structured JSON for the industry_snapshots KB. Uses Porter's 6-step methodology: industry boundary check, value chain profit pools, 5 forces with trajectory + dominant-force weighting, attractive niches identification, external modifiers mapped to the 5 forces (not as a 6th force). 40-60 web searches per industry. Single industry per invocation. Use when: building/refreshing the industry KB, or refreshing a single industry after a structural event."
user_invocable: true
argument: "industry code in 'Sector/Industry' format (e.g. 'Technology/Semiconductors'), optional --market US|A|HK (default US)"
tools: Read, Write, Bash, WebSearch, WebFetch
---

# Industry Research — Deep (Porter-aligned v2)

## 目的

按 Porter《竞争战略论》(Magretta 2024)的 6 步方法论对一个 industry 做深度研究,输出结构化 JSON 写进 `industry_snapshots` KB,被 `/greenwald-valuation` 和 `/growth-stock-analysis` 在 Phase 1 消费。

v2 相比 v1 强调三件事:
1. **动态性** — 五力的"过去 3-5 年 / 未来 12-24 个月"轨迹(书反复强调 "行业结构是动态的,不是静态的")
2. **结构粒度** — 7 类进入壁垒、5 种 rivalry 驱动因素、价值链利润池分布
3. **非等权** — `attractivenessPct` 用 dominantForces 加权计算,不再等权平均 5 力(Porter Ch.2 Step 4: 五力非同等重要)

## 输入

- `industry_code`: `"Sector/Industry"` 字符串(必须存在于 `src/server/kb/config/industry-mapping.json` 已用过的 industry 集合)
- `--market`: `US` / `A` / `HK` / `Crypto`(默认 `US`)

---

## 工作流程

### Step 0 — Industry Boundary Check (Porter Ch.2 Step 1)

> "如果多种力量存在差异,或者其中一种力量的差异很大,那么你很可能面临的是不同的行业。"

在跑研究前,**先做 2-3 次 web search 验证传入的 industry_code 是否是有意义的行业边界**:
- **产品范围**:industry 内的 sub-segments 是否面对**不同的 buyer / supplier / channel / 进入壁垒**?
- **地理范围**:US 数据是否能代表(还是要切分 US / EU / China)?

典型问题边界(应该拆开跑):
- `Software/Application` 太宽(SaaS infra vs 消费 App vs 行业 SaaS,五力完全不同)
- `Industrials/Trucks` (重卡 vs 轻卡;乘用 vs 商用;OEM vs 后市场)
- `Materials/Chemicals`(commodity vs specialty,五力天差地别)
- 任何 multinational 行业,US/EU/China 监管 + 买方常常不同

检测到边界过宽 → 在最终 JSON 输出 `boundaryWarning` 字段并继续(不中断,但 caller 看到警告会知道下次跑更具体的 sub-industry)。

### Step 1 — Plan: 按 Porter 6 步生成 sub-questions

参考 [`templates/sub-questions-template.md`](templates/sub-questions-template.md)。

基础 sub-question 覆盖维度(snapshot + trajectory):
1. **价值链利润池**(Ch.3):3-5 个 value chain stage + 每段利润占比 + 每段 RoIC
2. **行业基线**:RoIC 中位 / net margin 中位 / capex/rev 中位 / **roicEvaluationWindow**(炼铝 8y,服务 3-5y,软件 5-7y)
3. **TAM**:3 个独立来源 + 时间口径(保守/基准/乐观)
4. **5y CAGR + growthQuality**(high-growth-high-profit / high-growth-low-profit / low-growth-high-profit / low-growth-low-profit)
5. **竞争结构**:top 5-7 玩家 + HHI + market share trend
6. **Cycle**:当前位置 + 历史峰谷
7. **Porter 五力 — 每力 5 件事必查**(snapshot 评分 + past3y 趋势 + next24m 趋势 + 驱动因素 + 子结构):
   - **Rivalry**: HHI + `rivalryDrivers`(增速 / 固定成本强度 / 退出壁垒 / 同质化 / 竞争维度 price|service|innovation|branding|mixed)
   - **NewEntrant**: 枚举 **7 种壁垒**(scale_economies / switching_costs / network_effects / capital_requirements / incumbent_advantages / government_policy / expected_retaliation)
   - **Supplier**: 集中度 + 单点失败列表 + **`laborDimension`**(工会 + 技能稀缺度)
   - **Substitute**: **`pricePerformanceRatio` + `switchingCost` + `origin`**(within | adjacent | unexpected)
   - **Buyer**: 集中度 + 转换成本 + 价格敏感性 + 定价权 + **`verticalIntegrationThreat`**(客户是否威胁后向整合)
8. **External modifiers**(NOT 6th force):监管 / 技术替代 / 行业增速 / 附带产品 — 每个 modifier **必须显式映射**到它影响的五力之一
9. **Dominant forces**:5 力中**哪 1-2 个**最决定行业平均利润?(Porter Ch.2 Step 4)
10. **Attractive niches**:行业内有没有 Paccar 式的"五力最弱"位置?谁占着?(Ch.2 Paccar 案例)

**Industry-specific 补充**(按 industry_code 关键字自动匹配,Read 对应文件):
- Semiconductors → [`adjustments/semiconductors.md`](adjustments/semiconductors.md)
- Oil & Gas → [`adjustments/oil-gas.md`](adjustments/oil-gas.md)
- Banks / Financial → [`adjustments/banks-financial.md`](adjustments/banks-financial.md)
- Pharma / Medtech / Healthcare → [`adjustments/pharma-medtech.md`](adjustments/pharma-medtech.md)
- Utilities → [`adjustments/utilities.md`](adjustments/utilities.md)
- REITs → [`adjustments/reits.md`](adjustments/reits.md)

### Step 2 — Multi-step Web Search

每个 sub-question 跑 2-3 次 search。Source 优先级:
- Tier 1: Gartner / IDC / Statista / Bloomberg / Reuters / WSJ / FT / Mordor / Grand View
- Tier 2: 公司 10-K / 8-K / earnings transcript
- Tier 3: SEC EDGAR / 行业协会(SIA, API, AHIP, EEI, NAREIT 等)
- Tier 4: 一般新闻 / 公司 PR

优先 2024-2026 数据;近期监管/事件用最新新闻;每条 source URL 记进 `sourcesUsed`。

**搜索预算: 40-60 次**(v1 是 30-50,v2 多 10 用于 trajectory + profit pools + niches)。超 60 未收敛 → STOP,把已收集部分填进 JSON,`confidenceFlags` 降级。

### Step 3 — Cross-source Triangulation

对每个数值字段:列多源值 → 选最权威值 → 偏差 >30% 写进 `confidenceFlags` 或 `tamScenarios.basis`。

### Step 4 — Synthesize JSON

完整 schema + 实例见 [`templates/output-schema.md`](templates/output-schema.md)。**所有新字段都在 `data` jsonb 内,不需要 schema migration。**

核心新字段速览:

```jsonc
{
  // 已有顶层字段保持(schemaVersion, industryCode, tamUsd, cagr5y, hhi, topCompetitors, ...)
  "boundaryWarning": null,  // 或 { reason, suggestedSplit: ["..."] }
  
  "data": {
    // 已有字段保持(threats, moats, subSegments, regulatoryLandscape, ...)
    
    "growthQuality":          "high-growth-high-profit | high-growth-low-profit | low-growth-high-profit | low-growth-low-profit",
    "roicEvaluationWindow":   { "years": 5, "basis": "<服务/软件 3-5y;资源/航空 8-10y>" },
    "profitPools":            [{ "stage": "...", "shareOfIndustryProfit": <decimal>, "roicProxy": <decimal>, "notes": "..." }],
    "dominantForces":         ["<1-2 force keys>"],
    
    "forceModifiers": {
      "regulation":  { "affects": ["<force>"], "direction": "↑/↓", "evidence": "..." },
      "techShift":   { "affects": ["<force>"], "direction": "...", "evidence": "..." },
      "growthRate":  { "affects": ["<force>"], "direction": "...", "evidence": "..." },
      "complements": { "affects": ["<force>"], "direction": "...", "evidence": "..." }
    },
    
    "forceTrajectory": {
      "rivalry":          { "past3y": "increasing|stable|decreasing|unknown", "next24m": "...", "driver": "<1 句>" },
      "newEntrantThreat": { ... }, "supplierPower": { ... }, "substituteThreat": { ... }, "buyerPower": { ... }
    },
    
    "attractiveNiches": [{ "name": "...", "incumbents": ["..."], "whyWeakerForces": "...", "premiumOverIndustry": "+Xpp RoIC" }],
    
    "porterForces": {
      "rivalry":          { "score": <1-5>, "confidence": "...", "evidence": "...", "drivers": { ... } },
      "newEntrantThreat": { "score": <1-5>, "confidence": "...", "evidence": "...", "barriersBreakdown": [7 entries] },
      "supplierPower":    { "score": <1-5>, "confidence": "...", "evidence": "...", "laborDimension": { ... }, "singlePointDependencies": [...] },
      "substituteThreat": { "score": <1-5>, "confidence": "...", "evidence": "...", "pricePerformanceRatio": "...", "switchingCost": "...", "origin": "..." },
      "buyerPower":       { "score": <1-5>, "confidence": "...", "evidence": "...", "concentration": { ... }, "switchingCost": "...", "priceSensitivity": "...", "pricingPower": "...", "verticalIntegrationThreat": "..." },
      "attractivenessPct":  <0-100>,
      "attractivenessBasis": "weighted: dominantForces×1.0, others×0.5",
      "derivedFrom":         "skill"
    }
  }
}
```

### Step 5 — Compute `attractivenessPct` (NEW 公式)

```
weights[force] = 1.0 if force in dominantForces else 0.5
weightedAvg    = Σ(score_i × weight_i) / Σ(weight_i)
attractivenessPct = round((5 - weightedAvg) / 4 × 100)
```

依据(Ch.2 Step 4):五力非同等重要。PC 行业 supplier(MSFT+INTC)是 dominant force,等权平均会稀释行业有多差的真实结构。

`dominantForces` 为空(罕见,意味着无主导力) → 回退到等权平均(v1 行为)。

### Step 6 — Write JSON

```bash
SLUG="$(echo "<industry_code>" | sed 's|/|__|g; s| |_|g; s|—|_|g')"
DATE="$(date +%Y-%m-%d)"
OUT_PATH="/tmp/industry-${SLUG}-${DATE}.json"
```

Slugify 例:
- `Technology/Semiconductors` → `Technology__Semiconductors`
- `Utilities/Utilities—Regulated Electric` → `Utilities__Utilities_Regulated_Electric`

### Step 7 — Upload

```bash
# .env.local 优先在 worktree 找,找不到回退到 main project root
ENV_FILE="$(find /Users/tang/Projects/value-eye/.claude/worktrees -maxdepth 3 -name .env.local 2>/dev/null | head -1)"
[ -z "$ENV_FILE" ] && ENV_FILE="/Users/tang/Projects/value-eye/.env.local"
TOKEN=$(grep ^GREENWALD_UPLOAD_TOKEN "$ENV_FILE" | cut -d= -f2)

curl -sS -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  --data @${OUT_PATH} \
  http://localhost:3000/api/kb/industry-snapshots
```

期望响应:`{"ok":true,"id":"<uuid>","snapshotDate":"..."}`。

---

## Token 预算

- Web Search: 40-60 次 × $0.025 ≈ $1.25
- LLM token: ~40K input + 12K output ≈ $0.30(更详细 schema + adjustment 文件)
- **单 industry 合计 ~$1.60-1.90**(v1 ~$1.25-1.55,涨 ~$0.30)

超 60 次未收敛 → STOP,部分字段降级 `confidenceFlags`。

---

## 错误处理

- TAM 找不到 3 source → 单 source + `confidenceFlags.tamConfidence = "low"`
- 某 force 缺 trajectory 数据 → `forceTrajectory[force] = { past3y: "unknown", next24m: "unknown", driver: "data unavailable" }`,不阻断
- 某 force 缺子结构数据(如 barriersBreakdown 不全) → 已知部分照填,缺失部分 `severity: "unknown"` + `evidence: "no source"`
- WebSearch fail → 已跑部分仍 Write + Upload,confidenceFlags 大量降级
- API upload fail → JSON 留在 /tmp/,输出错误让用户手动重试
- `boundaryWarning` 非空 → 继续完成,不中断(caller 会看到 warning 决定是否重跑)

---

## 输出 schema 引用

- TypeScript: `src/server/kb/marketData.ts` `IndustrySnapshotRow` + `IndustryExtras`
- DB: `supabase/migrations/0016_kb_industry_snapshots.sql` + `0017_industry_snapshots_extras.sql`
- v2 新字段全部进 `data` jsonb,**无需 schema migration**
- 完整 JSON 实例:[`templates/output-schema.md`](templates/output-schema.md)
- Sub-question methodology:[`templates/sub-questions-template.md`](templates/sub-questions-template.md)
