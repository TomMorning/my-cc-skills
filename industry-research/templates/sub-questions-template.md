# Sub-questions Template — Porter 6-step Methodology

For each industry research run, generate sub-questions in this order. Each section maps to a JSON field in the output (see [`output-schema.md`](output-schema.md)).

---

## Step 0 — Industry Boundary Check

**Goal:** Validate that the user-supplied `industry_code` is a single coherent industry where 5 forces are roughly uniform across sub-segments.

**Sub-questions (2-3 searches):**
1. What are the 3-5 largest sub-segments inside `<industry>`? List by revenue share.
2. Do these sub-segments share the same buyer base, supplier base, distribution channels, and entry barriers?
3. Does US data represent the global industry, or do EU/China have materially different structures?

**Output:** `boundaryWarning` (null if coherent; otherwise `{ reason, suggestedSplit }`).

**Porter rule of thumb (Ch.2):** "If multiple forces differ, or one force differs significantly, you are looking at different industries."

**Common over-broad codes:**
| Code | Split into |
|---|---|
| `Software/Application` | SaaS infra / consumer apps / vertical SaaS |
| `Industrials/Trucks` | Heavy duty / light duty / OEM vs aftermarket |
| `Materials/Chemicals` | Commodity / specialty |
| `Healthcare/Medical Devices` | Capital equipment / disposables / implants |
| `Financial Services/Banks` | Money-center / regional / capital markets |
| Any multi-region | US / EU / China when regulation or buyer differs |

---

## Step 1 — Value Chain & Profitability Baseline (Ch.3)

**Goal:** Map where in the value chain industry profit accumulates + establish baseline RoIC + appropriate evaluation window.

**Sub-questions (5-8 searches):**
1. What are the 3-5 distinct stages in this industry's value chain? (e.g. semis: design → EDA → foundry → packaging → equipment)
2. What % of total industry economic profit accumulates at each stage?
3. What is the RoIC proxy for representative companies at each stage?
4. What is the industry-wide median RoIC over the past 5 years?
5. What is the appropriate RoIC evaluation window? (resources/utilities 8-10y, services/SaaS 3-5y, software 5-7y, biotech 10y+)
6. What is the industry median net margin, capex/rev, beta?

**Output fields:** `profitPools[]`, `keyMetricsBaseline`, `roicEvaluationWindow`

**Key insight (Ch.3 PC industry example):** "Microsoft and Intel captured nearly all the value the PC industry created." — i.e. the visible "industry" (PC OEMs) may be the wrong economic unit. Always map the full value system.

---

## Step 2 — TAM + Growth Quality

**Sub-questions (4-6 searches):**
1. 3 independent TAM estimates (Gartner / IDC / Statista / industry association) with time scope
2. 5-year forward CAGR (consensus + range)
3. Cycle position: trough / early / mid / late / peak + supporting evidence
4. **Growth quality classification** (Ch.2 explicit warning: "high growth is not a force"):
   - `high-growth-high-profit` — rare moat (early SaaS, AI infra 2023-25, mRNA platform early days)
   - `high-growth-low-profit` — money pit (airlines post-deregulation, solar panels, most pure-play EV makers)
   - `low-growth-high-profit` — compounder (tobacco, regulated utilities, premium beer, premium spirits, EDA tools)
   - `low-growth-low-profit` — run-off (legacy print, traditional broadcast)

**Output fields:** `tamScenarios`, `cagr5y`, `cyclePosition`, `growthQuality`

---

## Step 3-7 — The Five Forces (each force = 5 sub-questions)

For **each** of the 5 forces, ask:
- **A. Snapshot score (1-5)** + evidence — score higher = force stronger = bad for industry
- **B. Past 3-5 year trajectory** (increasing / stable / decreasing) + driver
- **C. Next 12-24 month projected trajectory** + driver
- **D. Confidence level** (low / medium / high)
- **E. Force-specific sub-structure** (see below)

### Force 1 — Rivalry (Ch.2)

**Snapshot evidence:** HHI value + competition dimension observed (price war? service?)

**Force-specific sub-questions (`rivalryDrivers`):**
- Industry growth rate (slow growth → fight for share → rivalry ↑)
- Fixed cost intensity (high → pressure to fill capacity → price war risk)
- Exit barriers (specific assets / labor agreements / regulatory → stuck in overcapacity)
- Product homogeneity (commodity / moderate / differentiated)
- Competition dimension: `price` / `service` / `innovation` / `branding` / `mixed`

**HHI → rivalry score (base mapping; ADJUST UP if commodity + slow growth + high fixed cost + high exit barriers):**
| HHI range | Base score |
|---|---|
| > 4000 | 1 (very concentrated, near monopoly) |
| 2500–4000 | 2 |
| 1500–2500 | 3 |
| 1000–1500 | 4 |
| < 1000 | 5 (very fragmented) |

**Counter-examples from book:**
- **Pharma branded**: HHI moderate but rivalry **2** because competition is R&D + marketing, not price
- **Airlines**: HHI moderate but rivalry **5** because slow growth + high fixed cost + price-only competition
- **PC OEMs 2010s**: HHI moderate but rivalry **5** because supplier captured value, leaving OEMs to commodity-fight

### Force 2 — New Entrant Threat (Ch.2)

**Snapshot evidence:** Recent successful entries past 5 years + capex/rev intensity

**Force-specific sub-questions (`barriersBreakdown` — enumerate ALL 7 types):**
1. `scale_economies` — fixed cost amortization scale
2. `switching_costs` — buyer lock-in
3. `network_effects` — value increases with user count
4. `capital_requirements` — entry ticket size
5. `incumbent_advantages` — proprietary tech / brand / location / distribution
6. `government_policy` — licenses / patents / subsidies
7. `expected_retaliation` — incumbent behavior history

Score 1 = capex/rev > 20% AND 5+ barriers present at high severity; score 5 = commodity, no IP, easy entry.

### Force 3 — Supplier Power (Ch.2)

**Snapshot evidence:** Supplier concentration + single-point dependencies

**Force-specific sub-questions:**
- `singlePointDependencies` — list (e.g. semis → ASML; EVs → CATL; magnets → China rare earth)
- `laborDimension` — **labor IS a supplier**. Unionized? Skilled-labor shortage? (Airlines / healthcare / auto manufacturing / process-engineering semis often score high here.)
- Backward integration threat: can supplier sell direct?
- Supplier's revenue share from this industry: low share → high supplier power (they don't need you)

Score 5 = 5+ critical single-point AND strong labor leverage; score 1 = fragmented supply chain (general retail).

### Force 4 — Substitute Threat (Ch.2)

**Snapshot evidence:** Named substitute(s) + timeline

**Force-specific sub-questions:**
- `pricePerformanceRatio` — substitute price/performance vs incumbent. Book examples: Redbox $1 vs $20 disc; high-speed rail vs flight; energy drinks vs coffee
- `switchingCost` — low switching → substitution easier
- `origin` classification:
  - `within` — alternative inside same industry
  - `adjacent` — neighboring industry (SaaS → AI agents; CDs → MP3 → streaming)
  - `unexpected` — **Porter's #1 risk source** (mobile phones replacing wristwatches; Coinstar/Redbox killing Blockbuster)

**Special rule:** if `origin = unexpected` AND substitute has commercialized → score ≥ 4 even if current market share is small.

### Force 5 — Buyer Power (Ch.2)

**Sub-questions are DUAL — separate price sensitivity from bargaining power:**

**Price sensitivity drivers (Ch.2):**
- Product undifferentiated? (yes → ↑ price sensitivity)
- Price large relative to buyer's income/spend? (yes → ↑)
- Performance of product irrelevant to buyer's outcome? (yes → ↑)

**Bargaining power drivers:**
- `concentration` — top 10 share of revenue. (PBMs → pharma; Walmart → CPG; Costco → CPG; Pentagon → defense; Home Depot/Lowe's → tools)
- `switchingCost` — low → ↑ buyer power
- `pricingPower` — buyer can dictate terms?
- `verticalIntegrationThreat` — buyer threatens to make in-house? (Book: beer/soda bottlers controlling bottle prices; today: Google TPU / AWS Trainium / Apple silicon)

Score 5 = top-10 buyers > 50% revenue + low switching cost + buyer threatens integration; score 1 = highly fragmented + high switching + no integration threat.

---

## Step 8 — External Modifiers (NOT 6th forces)

> Porter Ch.2: "Government regulation, industry growth, technological innovation, and complements are **not** separate forces. They affect profitability through the existing 5 forces."

For each modifier, identify which force(s) it affects + direction:

**Sub-questions:**
1. **Regulation** — current regime + likely changes 12-24m. Which force does it strengthen/weaken? (e.g. tighter FDA approval → ↑ entry barrier; Medicare drug negotiation → ↑ buyer power on pharma side; SOX → ↑ scale economies for accounting firms)
2. **Tech shift** — disruptive tech in pipeline? Maps to which force? (Usually `substituteThreat`, sometimes `rivalry` via cost reset)
3. **Growth rate** — fast growth typically ↑ entrant threat AND ↓ rivalry (more pie). Slow growth = opposite.
4. **Complements** — products consumed jointly (gas + cars; apps + smartphones; CUDA + GPUs). Who owns the key complements, do they pump or steal value?

**Output:** `forceModifiers` object — each entry `{ affects: ["force"], direction: "↑/↓", evidence: "1 sentence" }`. Supply all 4 keys; if a modifier has no material effect, set evidence to "no material effect" rather than omitting.

---

## Step 9 — Dominant Forces (Ch.2 Step 4)

> Porter: "Step back, evaluate overall structure. These forces are NOT equally important. Identify which forces control industry profitability."

**Sub-question:** Which 1-2 forces most determine why this industry has its current profit level? Justify each in 1 sentence.

**Examples from book + extrapolation:**
| Industry | Dominant forces | Why |
|---|---|---|
| PC OEMs | `["supplierPower"]` | MSFT + INTC captured the value |
| Airlines | `["buyerPower", "rivalry"]` | Fragmented buyers + price-only competition |
| Branded pharma | `["newEntrantThreat", "buyerPower"]` | Patents block entry; PBMs squeeze |
| Heavy trucks | `["rivalry", "buyerPower"]` | Commodity + concentrated fleet buyers |
| EDA tools | `["newEntrantThreat"]` | Duopoly moat is the whole story |
| Beer (US premium) | `["rivalry"]` | Oligopoly behavior determines profit |
| Regulated electric | `["newEntrantThreat", "buyerPower"]` | Both very LOW = structurally good |

**Output:** `dominantForces` — 1-2 force keys. Drives `attractivenessPct` weighting (1.0 vs 0.5).

---

## Step 10 — Attractive Niches (Ch.2 Paccar)

> Porter on Paccar: "In an ugly industry, Paccar found the position where forces are weakest — owner-operator buyers who treat trucks as their second home." → 31.6% RoIC vs 10.5% industry avg, 1993–2007.

**Sub-questions:**
1. Within this industry, are there sub-segments / customer types / geographies / value-chain positions where 5 forces are systematically weaker?
2. Who are the incumbents in those niches? What premium do they earn vs industry avg?
3. Are these niches large enough to be investable, or already saturated?

**Output:** `attractiveNiches[]` — `{ name, incumbents, whyWeakerForces, premiumOverIndustry }`.

**This is the highest-leverage field for value/quality investing** — it's where moat winners hide inside structurally bad industries. Examples to look for:
- Tools/instruments duopolies inside commodity industries (Synopsys/Cadence in semis)
- Premium / specialty / customized in commodity industries (Paccar in trucks; Markel in insurance)
- Long-haul / hard-asset positions (cell towers in telecom; midstream in oil & gas)
- Network-effect leaders in fragmented industries (Costar in CRE data)

---

## Sub-question budget summary

| Step | Web searches |
|------|---|
| 0 — Boundary check | 2-3 |
| 1 — Value chain + baseline | 5-8 |
| 2 — TAM + growth quality | 4-6 |
| 3-7 — Five forces (5 × ~5 sub-Qs) | 20-25 |
| 8 — Modifiers | 3-4 |
| 9 — Dominant forces | 1-2 (mostly derived from 3-7) |
| 10 — Niches | 3-5 |
| Industry-specific (adjustments) | 2-7 |
| **Total** | **40-60** |
