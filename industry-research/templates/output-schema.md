# Industry Research — Output JSON Schema (v2 Porter-aligned)

Complete schema for the JSON written to `/tmp/industry-{SLUG}-{DATE}.json` and POSTed to `/api/kb/industry-snapshots`.

**All v2 new fields live inside `data` jsonb — no SQL migration required.**

---

## Full schema (with synthetic Semis example values)

```jsonc
{
  // ====== Top-level (industry_snapshots row columns) ======

  "schemaVersion": "v2",
  "industryCode":  "Technology/Semiconductors",
  "market":        "US",                    // US | A | HK | Crypto
  "snapshotDate":  "2026-05-17",            // YYYY-MM-DD
  "source":        "claude-deep",
  "sourceUrl":     null,                    // multi-source → use data.sourcesUsed

  "tamUsd":  850000000000,                  // base scenario in USD (= tamScenarios.base)
  "cagr5y":  0.085,                         // decimal
  "hhi":     1850,                          // 0-10000

  "topCompetitors": [
    { "symbol": "NVDA", "name": "NVIDIA", "marketShare": 0.18 },
    { "symbol": "AVGO", "name": "Broadcom", "marketShare": 0.09 },
    { "symbol": "TSM",  "name": "TSMC",     "marketShare": 0.15 }
    // up to 8
  ],

  // NEW v2 top-level
  "boundaryWarning": null,
  // or, if industry_code is too broad:
  // {
  //   "reason": "Software/Application aggregates SaaS infra, consumer apps, vertical SaaS — 5 forces differ materially across sub-segments",
  //   "suggestedSplit": ["Software/SaaS-Infrastructure", "Software/Consumer-Apps", "Software/Vertical-SaaS"]
  // }

  "tamScenarios": {
    "conservative": 700000000000,
    "base":         850000000000,
    "optimistic":   920000000000,
    "basis":        "2024 Gartner mid-range; Statista narrower scope; IDC higher includes adjacent equipment"
  },

  "narrative": "<500-800 word Chinese executive summary covering: industry boundary, value chain profit pool distribution, dominant forces, 5 forces snapshot + trajectory, attractive niches, key risks>",

  // ====== data (jsonb) ======
  "data": {

    // --- Existing v1 fields (kept for backward compat) ---

    "threats":  ["<具体威胁 1>", "<2>", "..."],     // 3-6
    "moats":    ["<sector-wide 护城河 1>", "..."],    // 3-5
    "subSegments": [
      { "name": "Logic / Compute",  "share": 0.40, "note": "AI accelerators, CPUs, GPUs" },
      { "name": "Memory (DRAM/NAND/HBM)", "share": 0.25, "note": "Samsung/Hynix/Micron oligopoly" }
    ],
    "keyTrends":   ["AI compute demand surge", "Leading-edge node concentration to TSMC", "..."],
    "sourcesUsed": ["wsts.org", "gartner.com", "asml.com", "tsmc.com", "..."],

    "regulatoryLandscape": "US export controls on advanced nodes to China expanding; CHIPS Act $52B disbursing; EU Chips Act 43B EUR",
    "supplyChainRisks":    ["ASML EUV monopoly", "TSMC leading-edge concentration", "Taiwan strait geopolitical"],
    "cyclePosition":       "early",
    "cycleEvidence":       "Inventory bottomed Q3 2024; AI demand pull > traditional cycle; memory bit growth recovering",
    "capexCycle": {
      "currentCapexOverRev": 0.21,
      "historicalMedian":    0.16,
      "interpretation":      "over-spend (AI buildout)"
    },
    "competitivePressureScore": "moderate",
    "keyMetricsBaseline": {
      "roicMedian":      0.18,
      "betaMedian":      1.30,
      "capexOverRev":    0.21,
      "netMarginMedian": 0.22
    },
    "confidenceFlags": {
      "tamConfidence":         "high",
      "competitorsConfidence": "high",
      "cycleConfidence":       "medium"
    },

    // --- NEW v2 fields (Porter-aligned) ---

    "growthQuality": "high-growth-high-profit",
    // ^ one of:
    //   high-growth-high-profit  (rare moat — early SaaS, AI infra 2023-25)
    //   high-growth-low-profit   (airlines post-dereg, solar, EV)
    //   low-growth-high-profit   (tobacco, regulated utilities, beer)
    //   low-growth-low-profit    (legacy print, traditional broadcast)

    "roicEvaluationWindow": {
      "years": 5,
      "basis": "Semi cycle ~ 4-5y; AI super-cycle may extend to 7-8y"
    },

    "profitPools": [
      { "stage": "design (fabless: NVDA, AMD, AVGO)",   "shareOfIndustryProfit": 0.45, "roicProxy": 0.30, "notes": "highest margin; AI cycle concentrating value here" },
      { "stage": "foundry (TSMC, GFS, UMC, SMIC)",      "shareOfIndustryProfit": 0.25, "roicProxy": 0.20, "notes": "TSMC monopoly on leading edge ≤3nm" },
      { "stage": "EDA tools (SNPS, CDNS)",              "shareOfIndustryProfit": 0.10, "roicProxy": 0.35, "notes": "duopoly toll; switching cost extreme" },
      { "stage": "equipment (ASML, AMAT, LRCX, KLAC)",  "shareOfIndustryProfit": 0.12, "roicProxy": 0.28, "notes": "ASML EUV monopoly; AMAT/LRCX/KLAC oligopoly" },
      { "stage": "OSAT / packaging",                    "shareOfIndustryProfit": 0.08, "roicProxy": 0.10, "notes": "commoditized; advanced packaging (CoWoS) shifting value upward" }
    ],

    "dominantForces": ["supplierPower", "newEntrantThreat"],

    "forceModifiers": {
      "regulation": {
        "affects":   ["newEntrantThreat", "buyerPower"],
        "direction": "↑ entry barrier; ↓ China buyer power (export controls)",
        "evidence":  "US BIS Oct 2022 + Oct 2023 + 2024 updates block leading-edge to China"
      },
      "techShift": {
        "affects":   ["rivalry"],
        "direction": "↑ rivalry (AI compute architecture race: GPU vs TPU vs ASIC)",
        "evidence":  "Nvidia CUDA moat vs AMD MI300 vs Google TPU vs Trainium"
      },
      "growthRate": {
        "affects":   ["newEntrantThreat"],
        "direction": "↑ entry interest BUT blocked by capital + IP",
        "evidence":  "GenAI demand surge attracted China entrants (Huawei Ascend) but blocked by export controls"
      },
      "complements": {
        "affects":   ["buyerPower"],
        "direction": "↓ buyer power (CUDA software ecosystem lock-in)",
        "evidence":  "Customers locked into CUDA → can't easily switch to AMD ROCm or vendor TPU"
      }
    },

    "forceTrajectory": {
      "rivalry":          { "past3y": "decreasing", "next24m": "stable",     "driver": "Nvidia capturing share; smaller players exiting AI race" },
      "newEntrantThreat": { "past3y": "stable",     "next24m": "decreasing", "driver": "Capital + IP barriers rising; export controls" },
      "supplierPower":    { "past3y": "increasing", "next24m": "increasing", "driver": "TSMC + ASML further consolidating leading-edge supply" },
      "substituteThreat": { "past3y": "stable",     "next24m": "stable",     "driver": "No credible substitute for silicon compute on 5y horizon" },
      "buyerPower":       { "past3y": "decreasing", "next24m": "decreasing", "driver": "AI compute supply shortage → suppliers dictate pricing" }
    },

    "attractiveNiches": [
      {
        "name": "EDA tools (Synopsys, Cadence)",
        "incumbents": ["SNPS", "CDNS"],
        "whyWeakerForces": "Duopoly (rivalry weak); switching cost extreme (buyer power weak); zero substitute; capital-light",
        "premiumOverIndustry": "+15pp RoIC vs industry median; consistent 30%+ RoIC for 15y"
      },
      {
        "name": "EUV lithography (ASML monopoly)",
        "incumbents": ["ASML"],
        "whyWeakerForces": "Monopoly supplier to leading-edge foundries; 20y R&D head start; no substitute on commercial horizon",
        "premiumOverIndustry": "+12pp RoIC, 50% gross margin"
      },
      {
        "name": "Analog with sticky industrial customers (TXN, ADI)",
        "incumbents": ["TXN", "ADI"],
        "whyWeakerForces": "Product cycle 10-20y; design-in lock; fragmented buyers",
        "premiumOverIndustry": "+8pp RoIC; less cyclical than logic"
      }
    ],

    "porterForces": {

      "rivalry": {
        "score": 3,
        "confidence": "high",
        "evidence": "HHI ~1850 (moderate); competition mostly on tech leadership not price; Nvidia capturing share",
        "drivers": {
          "industryGrowth":       0.085,
          "fixedCostIntensity":   "high",        // huge fab capex
          "exitBarriers":         "high",        // specialized assets
          "productHomogeneity":   "differentiated",
          "competitionDimension": "innovation"
        }
      },

      "newEntrantThreat": {
        "score": 1,
        "confidence": "high",
        "evidence": "Capital intensity >$20B for leading-edge fab; export controls; IP moats",
        "barriersBreakdown": [
          { "type": "scale_economies",      "present": true,  "severity": "high",   "evidence": "Leading-edge fab needs >$20B; cost amortized over high volume" },
          { "type": "switching_costs",      "present": true,  "severity": "medium", "evidence": "Customer chip designs are foundry-process-specific" },
          { "type": "network_effects",      "present": true,  "severity": "medium", "evidence": "CUDA ecosystem moat for Nvidia AI stack" },
          { "type": "capital_requirements", "present": true,  "severity": "high",   "evidence": "$20B+ fab + $5B+ EDA + multi-year tape-out cycles" },
          { "type": "incumbent_advantages", "present": true,  "severity": "high",   "evidence": "IP portfolios, process know-how, customer relationships, 20y+ R&D" },
          { "type": "government_policy",    "present": true,  "severity": "high",   "evidence": "US export controls; CHIPS Act subsidies favor incumbents" },
          { "type": "expected_retaliation", "present": true,  "severity": "medium", "evidence": "Incumbents have history of aggressive IP litigation" }
        ]
      },

      "supplierPower": {
        "score": 5,
        "confidence": "high",
        "evidence": "ASML EUV monopoly; TSMC dominant on leading-edge; concentrated specialty chemical suppliers",
        "laborDimension": {
          "unionized": false,
          "leverage":  "high",
          "evidence":  "Process engineers in extreme short supply globally; salaries +30% past 3y; TSMC US plant delays partly due to talent"
        },
        "singlePointDependencies": [
          "ASML (EUV lithography)",
          "TSMC (leading-edge foundry)",
          "Shin-Etsu / SUMCO (300mm wafers)",
          "TEL / AMAT / LRCX (deposition + etch)",
          "JSR / TOK (photoresist)"
        ]
      },

      "substituteThreat": {
        "score": 1,
        "confidence": "high",
        "evidence": "No credible substitute for silicon compute on 5y horizon; quantum + photonic + neuromorphic are decade+ horizons for general use",
        "pricePerformanceRatio": "N/A — no commercialized substitute",
        "switchingCost":         "high",
        "origin":                "within"
      },

      "buyerPower": {
        "score": 2,
        "confidence": "high",
        "evidence": "Hyperscalers (MSFT, GOOG, AWS, META) are top buyers but supply-constrained; can't dictate price",
        "concentration": {
          "top10ShareOfRevenue": 0.45,
          "evidence": "Hyperscalers + leading mobile OEMs (AAPL, Samsung)"
        },
        "switchingCost":             "high",
        "priceSensitivity":          "low",
        "pricingPower":              "low",
        "verticalIntegrationThreat": "medium"
        // ^ Google TPU, AWS Graviton/Trainium, Apple silicon, MSFT Maia — buyers ARE integrating backward; rising threat
      },

      "attractivenessPct": 61,
      // ^ formula illustration:
      //   dominantForces = [supplierPower(5), newEntrantThreat(1)]   → weights 1.0
      //   others         = [rivalry(3), substituteThreat(1), buyerPower(2)] → weights 0.5
      //   weightedAvg = (5×1 + 1×1 + 3×0.5 + 1×0.5 + 2×0.5) / (1 + 1 + 0.5 + 0.5 + 0.5)
      //              = (5 + 1 + 1.5 + 0.5 + 1.0) / 3.5
      //              = 9.0 / 3.5 ≈ 2.57
      //   attractivenessPct = round((5 - 2.57) / 4 × 100) = round(60.75) = 61

      "attractivenessBasis": "weighted: dominantForces×1.0 (supplierPower, newEntrantThreat), others×0.5",

      "derivedFrom": "skill"
    }
  }
}
```

---

## Field-by-field semantics

### `boundaryWarning` (top-level)

`null` if `industry_code` is a coherent unit. Otherwise:
```json
{ "reason": "<why this code is too broad>",
  "suggestedSplit": ["<sub-industry 1>", "<sub-industry 2>", "..."] }
```

Callers (`/greenwald-valuation`, `/growth-stock-analysis`) treat presence of this field as a yellow flag.

### `growthQuality` (data)

Single string. Critical because raw CAGR is misleading.

| Value | Pattern | Examples |
|---|---|---|
| `high-growth-high-profit` | Rare, moat-driven | SaaS infra 2015-22, AI infra 2023-25 |
| `high-growth-low-profit` | Money pit | Airlines post-dereg, solar panels, most pure-play EV |
| `low-growth-high-profit` | Compounder | Tobacco, regulated utilities, premium beer, EDA tools |
| `low-growth-low-profit` | Run-off | Legacy print, traditional broadcast |

### `roicEvaluationWindow` (data)

```json
{ "years": 5, "basis": "<rationale tied to investment cycle>" }
```

Heuristics:
- Resources/utilities/airlines: 8-10y
- Services/software: 3-5y
- Pharma/biotech: 7-10y (clinical timelines)
- Banks: 5-7y (full credit cycle)
- Cyclicals (chemicals, semis, autos): match one full cycle

### `profitPools` (data)

Array of value chain stages. `shareOfIndustryProfit` should sum to ~1.0 across stages (rounding OK). `roicProxy` is the representative RoIC for that stage (not company-specific).

### `dominantForces` (data)

1-2 force keys (rarely 0 or 3) from: `rivalry`, `newEntrantThreat`, `supplierPower`, `substituteThreat`, `buyerPower`. The 1-2 forces that most explain why this industry has its current profit level.

If 5 forces are roughly equal → empty array (rare; signals "structurally balanced industry").

### `forceTrajectory` (data) per-force values

- `past3y` / `next24m`: one of `increasing | stable | decreasing | unknown`
- `driver`: one sentence naming the specific driver

Use `unknown` rather than guess if data is missing.

### `attractivenessPct` formula

```python
weights = {
    force: 1.0 if force in dominantForces else 0.5
    for force in ['rivalry', 'newEntrantThreat', 'supplierPower', 'substituteThreat', 'buyerPower']
}
weighted_avg = sum(scores[f] * weights[f] for f in scores) / sum(weights.values())
attractiveness_pct = round((5 - weighted_avg) / 4 * 100)
```

`dominantForces` empty → equal weights (v1 fallback).

### `barriersBreakdown` types (enum)

| Type | Description |
|---|---|
| `scale_economies` | Cost amortization over volume |
| `switching_costs` | Buyer lock-in |
| `network_effects` | Value rises with user count |
| `capital_requirements` | Entry ticket size |
| `incumbent_advantages` | Proprietary tech / brand / location / distribution |
| `government_policy` | Licenses / patents / subsidies |
| `expected_retaliation` | Incumbents' history of aggressive defense |

`severity`: `high | medium | low | none`. **List ALL 7**, mark absent ones as `present: false, severity: "none"`.

### `substituteThreat.origin`

| Value | Description | Risk |
|---|---|---|
| `within` | Alternative inside same industry | Lower |
| `adjacent` | Neighboring industry | Medium |
| `unexpected` | From outside | **HIGHEST** — auto-bump score to ≥4 if commercialized |

### `forceModifiers`

Per Porter Ch.2, these are NOT independent forces — they shape the 5 via:

| Modifier | Typically affects |
|---|---|
| `regulation` | Mainly `newEntrantThreat`; sometimes `buyerPower` or `supplierPower` |
| `techShift` | `substituteThreat`, or `rivalry` via cost reset |
| `growthRate` | `newEntrantThreat` (high growth attracts) AND `rivalry` (fast growth = bigger pie = less rivalry) |
| `complements` | `buyerPower` (ecosystem lock-in lowers buyer power) |

Always supply all 4 keys even if effect is minimal — set evidence to "no material effect" rather than omitting.

### `attractiveNiches` (highest-leverage field for value investing)

Find Paccar-style positions: where within the industry are forces systematically weaker?

Look for:
- Tools/instruments duopolies inside commodity industries
- Premium / specialty / customized in commodity industries
- Long-haul / hard-asset positions in cyclical industries
- Network-effect leaders in fragmented industries

If you cannot identify any niche after focused search → leave empty array (this itself is a signal: "this industry has no hiding places").

---

## Backward compatibility

- `schemaVersion: "v1"` rows from before this skill version remain valid in DB
- v2 readers should fall back to equal-weight `attractivenessPct` if `dominantForces` is missing
- New fields in `data` jsonb are additive — old code reading the row will ignore unknown keys
