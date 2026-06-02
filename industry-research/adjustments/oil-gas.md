# Adjustment: Oil & Gas

Industry codes matched: `Energy/Oil & Gas Integrated`, `Energy/Oil & Gas E&P`, `Energy/Oil & Gas Equipment & Services`, `Energy/Oil & Gas Refining & Marketing`, `Energy/Oil & Gas Midstream`

---

## Boundary recommendation

**NEVER** run as one industry. Five distinct value chain stages with different forces:

| Sub-industry | Representative tickers | Cycle profile |
|---|---|---|
| **Upstream E&P** | COP, OXY, FANG, EOG, DVN | Commodity price taker, capex cycle |
| **Oilfield services (OFS)** | SLB, HAL, BKR, NOV, CHX | Derivative of E&P capex, lags ~6m |
| **Midstream** | ENB, ET, KMI, EPD, OKE, TRP | Pipeline tolls, regulated returns, **decorrelated from oil price** |
| **Refining** | VLO, MPC, PSX, DK, PARR | Crack spreads, completely different cycle |
| **Integrated majors** | XOM, CVX, BP, SHEL, TTE, EQNR | Blend of all above |
| **LNG export** | LNG, NFE, VG | Long-term offtake contracts, multi-decade returns |

5 forces differ wildly. Midstream rivalry score 2 (regulated geographic monopolies); upstream rivalry 4-5.

## Value chain profit pools (mid-cycle, $75 WTI)

| Stage | % of industry profit | Typical RoIC | Notes |
|---|---|---|---|
| Midstream | 25-30% | 8-12% | Stable, regulated, take-or-pay |
| Integrated majors | 30-40% | 10-15% | Blend exposure |
| Upstream E&P (independents) | 20-25% | 8-15% | Cycle-dependent, Permian core wins |
| Refining | 10-15% | 12-20% | Crack-spread dependent |
| OFS | 5-10% | 5-10% | Last to recover; structurally damaged |
| LNG | 5-10% (rising) | 15-25% | Multi-year offtake, supply-side moat |

## Industry-specific sub-questions

1. **WTI futures curve** (12m, 24m, 36m forward) — backwardation vs contango signal
2. **Reserves Replacement Ratio (RRR)** for E&P companies — life of inventory
3. **Rig count (Baker Hughes weekly)** — leading indicator for OFS revenue
4. **OPEC+ quota status** + spare capacity
5. **Permian Tier 1 inventory life** — how many years at current pace (drives long-term price floor)
6. **Jurisdiction discount** — Venezuela, Russia, Iran political discount; Guyana premium
7. **Energy transition policy** — IRA tax credits, EU CBAM, fuel economy mandates
8. **Refining capacity utilization** + planned shutdowns (Eastern Europe, US Gulf, EU)
9. **LNG offtake contract pipeline** — multi-decade locks
10. **Climate litigation exposure** — Chevron-style lawsuits, state AG actions

## Force-specific overrides

### rivalry
- E&P: score 4-5 (commodity, no pricing power)
- Midstream: score 2 (regulated, geographic monopolies on pipes)
- Refining: 3 (regional with capacity constraints)
- OFS: 4 (capex-derivative, oligopoly but cyclical)

### supplierPower
- E&P: low (score 2) — services + equipment readily available
- Refining: medium (score 3) — crude feedstock concentration risk by region (e.g. heavy/sour mix)
- Labor: drilling crews highly skilled, supply rebuilds during downturns

### substituteThreat
- E&P / Refining: `origin = unexpected` for transport fuels (EV adoption rate) — score 3 trending higher
- Midstream: `origin = within` (renewable natural gas substitute slow)
- LNG: `origin = adjacent` (renewables compete in power gen but LNG fills heating + industrial)

### buyerPower
- E&P: low to medium — selling into spot/futures market, no individual buyer power
- Refining: low — fragmented end users (gas stations, airlines, plastics)
- Midstream: medium — long-term take-or-pay contracts lock revenue
- LNG: low — buyer locked into 15-20y contracts

### newEntrantThreat
- E&P: barriers = land + capital + permitting; score 3 (rising due to ESG)
- Refining: VERY HIGH (score 1) — no greenfield US refinery in 50 years
- Midstream: VERY HIGH (score 1) — eminent domain + permitting
- LNG: high (score 2) — multi-billion capex + permitting (FERC + DOE)

## Dominant forces (typical)

| Sub-industry | Dominant forces |
|---|---|
| Upstream E&P | `["rivalry", "substituteThreat"]` |
| Midstream | `["newEntrantThreat", "buyerPower"]` (both very LOW = good) |
| Refining | `["substituteThreat", "newEntrantThreat"]` |
| OFS | `["rivalry", "buyerPower"]` |
| LNG | `["newEntrantThreat"]` (low = good) |

## Cycle signals

- 5-scenario weighted oil price: $40 / $60 / $75 / $90 / $110 WTI
- 50-year WTI median: ~$60 real
- E&P break-even: Permian core ~$40, Permian tier 2 ~$55, Bakken ~$50
- Backwardation = bullish (spot > forward); contango = bearish

## Data sources

- EIA STEO (Short-Term Energy Outlook) — supply/demand
- OPEC monthly oil market report
- Baker Hughes rig count (weekly)
- API weekly inventory
- IEA — long-term outlook
- Company 10-K filings — RRR + reserves life
- Rystad Energy — supply cost curves (paywall)

## Attractive niches

- **Midstream long-haul** (low rivalry, regulated returns, take-or-pay)
- **Permian core acreage** (lowest break-even, scale advantages)
- **Refining complex coking units** (margin advantage on heavy/sour crude)
- **LNG export terminals** (multi-year offtake, supply-side moat)
- **Specialty OFS — completions tech** (FRAC, FET — pricing power in fragmented segment)
- **Royalty trusts / mineral rights** (BSM, TPL, SBR, PRMRF — no opex, pure royalty)
