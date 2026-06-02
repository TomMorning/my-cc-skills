# Adjustment: Semiconductors

Industry codes matched: `Technology/Semiconductors`, `Technology/Semiconductor Equipment & Materials`, `Information Technology/Semiconductors & Semiconductor Equipment`

---

## Boundary recommendation

Default `Technology/Semiconductors` is **too broad**. Run separately:

| Sub-industry | Representative tickers | Key drivers |
|---|---|---|
| **Logic / Compute** | NVDA, AMD, AVGO, MRVL, INTC | AI cycle, design-led |
| **Memory** | MU, SK Hynix, Samsung | Pure commodity cycle (DRAM/NAND/HBM) |
| **Analog / Mixed-signal** | TXN, ADI, NXP, MCHP, ON | Industrial cycle, long product life |
| **Foundry** | TSM, GFS, UMC, SMIC | Capex cycle, geopolitical |
| **Semi equipment** | ASML, AMAT, LRCX, KLAC, TEL | Leading-edge capex |
| **EDA tools** | SNPS, CDNS | Duopoly, near-monopoly |
| **Specialty (RF, power)** | QRVO, SWKS, WOLF, ON power | End-market specific |

5 forces differ wildly. Memory has rivalry **5**, EDA has **1**.

## Value chain profit pools (mid-cycle)

| Stage | % of industry profit | Typical RoIC | Notes |
|---|---|---|---|
| Design (fabless) | 35-50% | 25-40% | Highest margin; AI leaders concentrate value |
| EDA tools | 8-12% | 30-40% | Duopoly toll |
| Foundry | 20-30% | 15-25% | TSMC dominant on leading edge |
| Equipment | 10-15% | 25-35% | ASML EUV monopoly |
| Materials (wafers, photoresist) | 5-8% | 10-20% | Concentrated suppliers (Shin-Etsu, JSR) |
| OSAT / packaging | 5-8% | 5-12% | Commoditized; advanced packaging shifting up |

## Industry-specific sub-questions to add

1. **Leading-edge node status**: who is at 2nm / 3nm / 5nm? Yield trajectory?
2. **HBM supply/demand** for AI: current TAM, Samsung/Hynix/Micron share, qualification status at NVDA
3. **EUV tool installed base** + ASML order book (next 12-24m)
4. **US export controls scope**: which products + which destinations + recent BIS updates
5. **CHIPS Act / EU Chips Act / Korea / Japan** subsidy disbursement status
6. **Inventory channel position**: distributor weeks-of-supply (leading cycle signal)
7. **Advanced packaging (CoWoS)** capacity: bottleneck for AI compute

## Force-specific overrides

### supplierPower
- **Fabless (NVDA, AMD)**: supplier power VERY HIGH (score 5) — TSMC is sole leading-edge foundry
- **Foundries**: their suppliers (ASML, AMAT, LRCX, KLAC) also have high power (score 4-5)
- **Labor**: process engineers globally scarce, +30% salaries past 3y — flag in `laborDimension.leverage = high`

### newEntrantThreat
- **Leading-edge logic / foundry**: score 1 — capex > $20B, IP barriers, export controls
- **Mature node (>28nm)**: score 3-4 — Chinese entrants (SMIC, Hua Hong) succeeding here
- **EDA**: score 1 — Synopsys + Cadence near-monopoly; switching cost extreme; AI design copilot is the only credible disruptor (mention in modifiers)

### substituteThreat
- `origin = within` (no near-term substitute for silicon)
- BUT track quantum + photonic + neuromorphic as decade+ horizons (mention in narrative)
- Custom ASICs replacing GPUs for specific workloads → `origin = adjacent`, score 2-3 trending

### buyerPower
- AI cycle: buyerPower DECREASING (hyperscalers supply-constrained, can't dictate price)
- `verticalIntegrationThreat = high` — Google TPU, AWS Trainium/Graviton, Apple silicon, MSFT Maia — buyers ARE integrating backward
- Outside AI: buyerPower normal (medium)

### rivalry
- Logic: score 3 — innovation-led competition, not price war
- Memory: score 5 — pure commodity, periodic price wars
- Analog: score 2 — sticky design-in, long product life

## Cycle signals to track

- WSTS forecast (revenue + bit growth)
- SIA monthly billings
- TSMC monthly revenue (leading indicator, released 2nd week)
- ASML order book (12-18m lead time)
- Memory: DRAM/NAND spot vs contract price spread
- Distributor inventory weeks (channel signal)

## Dominant forces (typical by sub-industry)

| Sub-industry | Dominant forces |
|---|---|
| Fabless logic | `["supplierPower"]` (TSMC + ASML capture value) |
| AI accelerators | `["supplierPower", "rivalry"]` |
| Memory | `["rivalry"]` (commodity, oligopoly behavior matters) |
| EDA | `["newEntrantThreat"]` (duopoly moat is everything) |
| Equipment | `["supplierPower"]` (ASML monopoly; AMAT/LRCX oligopoly) |

## Data sources

- WSTS — TAM/CAGR
- SemiAnalysis, Tom's Hardware — process node intel
- ASML, TSMC, Nvidia earnings transcripts — leading-edge demand
- SIA — monthly billings
- US BIS — export control updates
- TrendForce — memory pricing

## Attractive niches to verify

- EDA duopoly (SNPS, CDNS)
- EUV monopoly (ASML)
- High-end test (KLA)
- Analog incumbents with sticky industrial customers (TXN, ADI)
- Advanced packaging (TSMC CoWoS, Amkor)
- IP licensing (ARM, Synopsys IP)
