# Output Schema — `moat-{SYMBOL}-{DATE}.json`

> 这是 `/moat-analysis` skill 写到 `/tmp/` 并 POST 到 `/api/kb/moat-snapshots` 的完整 JSON 结构。字段类型权威来源：[`src/server/kb/moatSnapshots.ts`](/Users/tang/Projects/value-eye/src/server/kb/moatSnapshots.ts) 的 `MoatSnapshotRow` interface。

## 完整 Schema（含示例值，EXAMPLE 是占位符）

```jsonc
{
  // ========= 顶层标识 =========
  "symbol": "EXAMPLE",                  // string, required
  "market": "US",                       // "US" | "A" | "HK" | "Crypto", required
  "snapshotDate": "2026-05-17",         // ISO YYYY-MM-DD, required
  "source": "claude-skill",             // "claude-skill" | "manual", required
  "schemaVersion": "v1",                // 当前永远是 "v1"
  
  // ========= Hoisted 标量（顶层，可被 SQL 过滤） =========
  // v0.1.1: 'strong_mixed' 区分多源叠加的最强护城河，与 single-source 'strong' 不同等
  "moatVerdict": "strong_mixed",        // "strong_mixed" | "strong" | "borderline" | "none" | null
  // v0.1.1: 加了 'demand_plus_scale' (KO/MSFT/V/COST 最强组合) + 'regulatory_scale' (JPM/NEE 监管+规模)
  "moatType": "demand_plus_scale",      // "supply_cost" | "demand_captivity" | "scale_local" | "scale_global" | "demand_plus_scale" | "regulatory_scale" | "mixed" | "none" | null
  // v0.1.1: ARRAY — 多 scope 叠加（KO=["global","regional"]，AAPL=["global","segment"]，JPM=["regional"]）
  "dominanceScope": ["global", "segment"],  // string[] of {"global","regional","segment","none"} | null
  "fadeHorizon": "fade_5_to_15y",       // "fade_under_5y" | "fade_5_to_15y" | "fade_over_15y" | "indefinite" | null
  "shareStabilityPass": true,
  "excessReturnsPass": true,
  
  // ========= Narrative =========
  "narrative": "200 字以内的总结，写护城河类型、scope、持续逻辑、最大威胁。不要列数字。",
  
  // ========= 丰富分析（jsonb data） =========
  "data": {
    
    // -------- Phase 1: 行业地图 --------
    "industryMap": {
      "segments": [
        {
          "name": "Premium smartphone OS",
          "leaders": ["EXAMPLE", "Competitor-A (Android)", "Competitor-B"],
          "position": "leader",         // "leader" | "challenger" | "niche" | "follower"
          "shareEstimate": 0.55         // 可选，decimal
        },
        {
          "name": "Wearables",
          "leaders": ["EXAMPLE", "Competitor-C", "Competitor-D"],
          "position": "leader",
          "shareEstimate": 0.40
        }
      ],
      "boundaryWarning": null           // 或 { "reason": "...", "suggestedSplit": ["..."] }
    },
    
    // -------- Phase 2: 三步检验 --------
    "threeStepTest": {
      "step1CompetitiveDomain": {
        "segmentsServed": ["Premium smartphone OS", "Premium laptop", "Wearables"],
        "primaryCompetitors": ["Competitor-A", "Competitor-B", "Competitor-C"]
      },
      "step2aShareStability": {
        "windowYears": 10,
        "evidence": "Top-2 share has moved <5pp over 2014-2024 (per Counterpoint Research).",
        "leaderTurnover": "none",        // "none" | "minor" | "major" | "unknown"
        "pass": true
      },
      "step2bExcessReturns": {
        "avgRoic": 0.32,                 // decimal; null if unknown
        "wacc": 0.085,
        "windowYears": 7,
        "sourceOfNumbers": "preanalysis",  // "preanalysis" | "web" | "manual"
        "pass": true
      },
      "step3Classification": {
        "sourceFamily": "mixed",          // "supply" | "demand" | "scale" | "mixed" | "none"
        "subMechanism": "ecosystem lock-in (switching costs) + global app marketplace scale",
        "evidence": "iMessage social network, app/data migration cost; developer ecosystem creates two-sided network effect."
      }
    },
    
    // -------- Phase 4: 局部主导 --------
    "localDominance": {
      // v0.1.1: ARRAY — 多 scope 叠加（必须与顶层 dominanceScope 一致）
      "scope": ["global", "segment"],
      "boundaryDescription": "Global premium tier (>$700 smartphone, >$1000 laptop) + iOS ecosystem segment",
      "densityAdvantage": "App developer concentration + iMessage social moat in US teen segment",
      "historicalGrowthPattern": "segment_pivot"  // "concentric_expansion" | "segment_pivot" | "broad_assault" | "stable" | "unknown"
    },
    
    // -------- Phase 3: 三源拆解 --------
    "threeMoatSources": {
      "supplyAdvantage": {
        "hasAdvantage": true,
        "sources": ["proprietary_tech", "process_knowhow"],
        "evidence": "Custom silicon (A/M series) 2y design lead; vertical hw/sw integration."
      },
      "demandAdvantage": {
        "hasAdvantage": true,
        "mechanisms": ["habit", "switching_cost", "network_effect"],
        "evidence": "Multi-device ecosystem raises switching cost; messaging service creates social lock-in."
      },
      "scaleAdvantage": {
        "hasAdvantage": true,
        "fixedCostShare": 0.18,           // ~R&D as % of revenue
        "relativeMarketShareTop": 1.6,    // vs #2 in the premium tier
        "isLocal": false,
        "evidence": "Global install base ~1.3B; concentrates developer attention; cross-product scale shared."
      }
    },
    
    // -------- Phase 5: 战略博弈 (v0.2 才填，v0.1 默认省略此字段) --------
    // "strategicInteraction": {
    //   "competitiveStructure": "duopoly",
    //   "interactionMode": "cooperation",
    //   "recentMoves": [...],
    //   "predictedNextMoves": "...",
    //   "cooperationFactors": {...}
    // },
    
    // -------- Phase 6: 衰退风险 --------
    "fadeRisk": {
      "horizon": "fade_5_to_15y",         // 必须等于 fadeHorizon
      "threats": [
        "EU DMA forces sideloading + 3rd-party app stores (regulatory)",
        "AI/LLM interface reshapes mobile UX (technology shift)",
        "Antitrust on default search payments (regulatory)"
      ],
      "historicalAnalogues": ["Nokia (mobile dominance lost to OS shift)", "BlackBerry"]
    },
    
    // -------- Phase 7.2: Greenwald 估值提示 --------
    "greenwaldHints": {
      "suggestedValuationMoatType": "customer_captivity",  // 7-value enum from greenwald-valuation
      "confidence": "high",                                // "high" | "medium" | "low"
      "overrideValuationPhase2": true,
      "notes": [
        "Phase 2 应用 ecosystem lock-in + segment dominance 叙事",
        "Phase 6 分段评估增长：core mature 2-4%, services 8-10%",
        "valueCreationFactor 偏 in_moat_adjacent"
      ]
    },
    
    // -------- Phase 7.3: 案例匹配 --------
    "casePatternMatches": [
      {
        "pattern": "apple-segment-dominance",
        "similarity": "high",              // "high" | "medium" | "low"
        "notes": "Direct match: segment dominance + ecosystem lock-in + segment_pivot growth pattern."
      }
    ],
    
    // -------- 元数据 --------
    "sourcesUsed": [
      "10-K (latest fiscal year)",
      "Counterpoint Research US smartphone share 2014-2024",
      "Statista premium tier definition"
    ],
    "confidenceFlags": {
      "shareStability": "high",
      "excessReturns": "high",
      "moatClassification": "high",
      "localDominance": "high",
      "fadeRisk": "medium",                // 监管 + AI 未来不确定性
      "frameworkFit": "high"               // v0.1.1: 行业属于 case-patterns 直接覆盖 / 已走 adjustment
    }
  }
}
```

## 字段必填性

### 必填 (顶层)
- `symbol`, `market`, `snapshotDate`, `source`, `schemaVersion`

### 必填 (data jsonb)
- `industryMap`, `threeStepTest`, `localDominance`, `threeMoatSources`, `fadeRisk`, `greenwaldHints`, `sourcesUsed`, `confidenceFlags`

### 可选 (data jsonb)
- `strategicInteraction` — v0.2 才填
- `casePatternMatches` — 找不到匹配可省略
- `industryMap.boundaryWarning` — 默认 `null`

### Hoisted 标量
- 全部 nullable，但**强烈建议**填全。`null` 仅在数据完全不可得时使用。

## 一致性检查（写完 JSON 后跑）

### v0.1 基础检查
- [ ] `moatVerdict === "none"` ⇔ `moatType === "none"` ⇔ `dominanceScope` 包含 `"none"` 或为 null
- [ ] `moatType === "scale_local"` ⇒ `threeMoatSources.scaleAdvantage.isLocal === true`
- [ ] `moatType === "scale_global"` ⇒ `threeMoatSources.scaleAdvantage.isLocal === false`
- [ ] `moatType === "mixed"` ⇒ 至少 2 个 `threeMoatSources.*.hasAdvantage === true`
- [ ] `threeStepTest.step3Classification.sourceFamily` 跟 `moatType` 类型一致
- [ ] `localDominance.historicalGrowthPattern === "broad_assault"` ⇒ `fadeHorizon` ∈ `{fade_under_5y, fade_5_to_15y}`
- [ ] `shareStabilityPass === false` 或 `excessReturnsPass === false` ⇒ `moatVerdict !∈ {"strong_mixed", "strong"}`
- [ ] `greenwaldHints.overrideValuationPhase2 === true` ⇒ 所有 confidenceFlags 都 `>= "medium"`
- [ ] `fadeRisk.horizon === fadeHorizon`（必须 byte-equal）

### v0.1.1 新增检查
- [ ] `dominanceScope` 是 **array**，长度 ≥1（不再是单值 string）
- [ ] `localDominance.scope` array 与顶层 `dominanceScope` 一致（同样元素，同样顺序无要求）
- [ ] `moatVerdict === "strong_mixed"` ⇒ ≥2 个 `threeMoatSources.*.hasAdvantage === true` **AND** `moatType ∈ {demand_plus_scale, regulatory_scale, mixed}`
- [ ] `moatType === "demand_plus_scale"` ⇒ `threeMoatSources.demandAdvantage.hasAdvantage === true` **AND** `threeMoatSources.scaleAdvantage.hasAdvantage === true`
- [ ] `moatType === "regulatory_scale"` ⇒ `threeMoatSources.scaleAdvantage.hasAdvantage === true` **AND** 有监管壁垒 evidence
- [ ] `fadeHorizon === "indefinite"` ⇒ `confidenceFlags.frameworkFit === "high"` **AND** `moatType ∈ {demand_plus_scale, regulatory_scale}` **AND** scope 含 `"global"`
- [ ] `confidenceFlags.frameworkFit` 必填（不可省略）
- [ ] 金融业 (sector ∈ Financial Services / Banks / Insurance) ⇒ `step2bExcessReturns.evidence` 必须提到 ROTCE 或 Op-ROE（已切换指标），不能只用 ROIC

## Upload 命令模板

```bash
SYMBOL="EXAMPLE"
DATE="$(date +%Y-%m-%d)"
OUT_PATH="/tmp/moat-${SYMBOL}-${DATE}.json"

# 1. Write 完整 JSON 到 OUT_PATH
# 2. 取 token
ENV_FILE="$(find /Users/tang/Projects/value-eye/.claude/worktrees -maxdepth 3 -name .env.local 2>/dev/null | head -1)"
[ -z "$ENV_FILE" ] && ENV_FILE="/Users/tang/Projects/value-eye/.env.local"
TOKEN=$(grep ^GREENWALD_UPLOAD_TOKEN "$ENV_FILE" | cut -d= -f2)

# 3. Upload
curl -sS -X POST \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  --data @${OUT_PATH} \
  http://localhost:3000/api/kb/moat-snapshots

# 期望响应:
# {"ok":true,"rowsUpserted":1,"snapshotDate":"2026-05-17","symbol":"EXAMPLE"}
```

## 错误响应

| HTTP | error | 处理 |
|---|---|---|
| 503 | `GREENWALD_UPLOAD_TOKEN not configured` | 检查 `.env.local` 是否有 `GREENWALD_UPLOAD_TOKEN=...` |
| 401 | `invalid upload token` | Token 不匹配，重新读 .env.local |
| 400 | `missing or invalid required string: <field>` | 必填字段缺失或不是 string |
| 400 | `invalid market` | market 必须是 US/A/HK/Crypto |
| 400 | `snapshotDate must be ISO YYYY-MM-DD` | 日期格式错 |
| 400 | `source must be 'claude-skill' or 'manual'` | source 字段错 |
| 500 | `moat_snapshots upsert failed: ...` | Supabase 异常，看 server log |
