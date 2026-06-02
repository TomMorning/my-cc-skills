# Adjustment: Utilities

Industry codes matched: `Utilities/Utilities—Regulated Electric`, `Utilities/Utilities—Regulated Gas`, `Utilities/Utilities—Regulated Water`, `Utilities/Utilities—Renewable`, `Utilities/Utilities—Diversified`, `Utilities/Utilities—Independent Power Producers`

---

## Boundary recommendation

| Sub-industry | Representative tickers | Profit model |
|---|---|---|
| **Regulated electric** | NEE, SO, DUK, AEP, EXC, D, ED, XEL | Rate base × allowed ROE |
| **Regulated gas** | ATO, NI, OKE | Rate base, but shrinkage risk long-term |
| **Water** | AWK, WTRG, AWR, CWT | Smaller, fragmented, M&A consolidation |
| **Independent power producers (merchant)** | VST, CEG, NRG, TLN | Commodity power price, completely different cycle |
| **Renewable IPPs / developers** | NEE Energy Resources, BEP, AY, RUN (residential) | Project-financed, IRA-driven |
| **Diversified (regulated + merchant)** | SRE, DTE, FE | Blend |

**Regulated and merchant should NEVER be aggregated.**

## Value chain profit pools (regulated electric)

| Stage | % of profit | RoIC | Notes |
|---|---|---|---|
| Transmission & Distribution | 50-60% | = allowed ROE (~9-10%) | Geographic monopoly, regulated returns |
| Generation (regulated) | 30-40% | = allowed ROE | Pass-through fuel adjustment |
| Generation (merchant within diversified) | 10-15% | Highly variable | Power-price exposed |
| Retail / customer ops | 5-10% | Lower | Increasingly outsourced |

For merchant IPPs: completely different — generation is 80%+ of profit; no T&D moat; RoIC swings with power prices.

## Industry-specific sub-questions

1. **Allowed ROE by jurisdiction** (varies 8.5-10.5%); recent rate case outcomes
2. **Rate base growth trajectory** (typical 5-8% annual = "Wall Street equation": EPS growth ≈ rate base growth × allowed ROE / current ROE)
3. **Capex plan next 5 years** (transmission build-out for renewables interconnect is THE story for many)
4. **Approved fuel mix transition** (coal retirement schedule, gas + renewables build)
5. **Data center demand growth** (AI compute is reversing decade of flat load growth — biggest story 2024-26)
6. **Wildfire liability exposure** (PG&E precedent; CA + OR + TX hot zones)
7. **Inflation Reduction Act tax credit transferability** impact on renewables IRR
8. **PUC composition + political climate** — elected vs appointed commissioners
9. **Storm hardening / grid resilience capex** post-Hurricane Ida, Winter Storm Uri
10. **Securitization** of stranded coal costs — legislative status by state

## Force-specific overrides

### rivalry
- Regulated: score 1-2 (geographic monopoly)
- Merchant: score 4-5 (commodity power price war)
- Renewable developers: score 4 (IRA-driven boom attracting entrants)

### newEntrantThreat
- Regulated: score 1 — eminent domain, regulatory monopoly grant
- Merchant: score 3 — capex high but renewables developers entering
- Distributed generation (rooftop solar + battery) IS a slow new entrant

### supplierPower
- Coal/gas fuel: passed through under fuel adjustment clauses → supplier power hits ratepayer not utility
- Labor: unionized in many jurisdictions (IBEW); medium leverage
- Equipment (turbines, transformers): currently supply-constrained 2024-26 (score 4) — wait time for large power transformers 2-3y

### buyerPower
- Score 1 — captive ratepayers, no choice in most jurisdictions
- Large industrial buyers: medium power in some states (tariff negotiation)
- **Data center buyers**: rising rapidly (load growth + custom contracts + behind-the-meter requests)
- Commission IS the de facto buyer power (caps ROE)

### substituteThreat
- For electric: score 2 — distributed generation (rooftop solar + storage) is slow substitute, capex still high
- For gas utilities: score 4-5 — **electrification of heating is real substitute, accelerating in blue states** (NY, MA, CA banning new gas hookups)

## Dominant forces (typical)

| Sub-industry | Dominant forces | Note |
|---|---|---|
| Regulated electric | `["newEntrantThreat", "buyerPower"]` | Both very LOW = structurally very attractive; regulation is the binding constraint (modifier on both) |
| Regulated gas | `["substituteThreat", "buyerPower"]` | Electrification substitute is growing concern |
| Water | `["newEntrantThreat"]` | Geographic monopoly + M&A consolidation runway |
| Merchant IPP | `["rivalry", "substituteThreat"]` | Power price + renewables cost decline |

## Cycle / regulatory signals

- **FERC orders** (transmission)
- **State PUC rate case decisions** (annual cadence per utility)
- **Allowed ROE trends** (rising slowly post-2022 to compensate for inflation; currently ~9.5-9.7% median)
- **Wildfire mitigation plan approvals** (CA)
- **NEM 3.0 / net metering reform** (rooftop solar attractiveness)
- **Capacity auction** prices (PJM, NYISO, ISO-NE) — leading indicator for merchant

## Data sources

- **EEI** (Edison Electric Institute) — sector stats
- **S&P Global RRA** — regulatory tracking (paid)
- **FERC filings** — transmission projects
- **State PUC dockets** (NARUC, RRA)
- Company 10-K — rate base by jurisdiction
- **EIA AEO** (Annual Energy Outlook) — long-term forecast
- **NERC** — reliability and capacity reports

## Attractive niches

- **Pure-play transmission utilities** (AEP, ETR transmission units, ITC pre-buyout)
- **High-growth Sunbelt utilities** (NEE Florida, AEP Texas, SRE California Cox)
- **Water utilities** (AWK, WTRG — even more stable, M&A consolidation runway)
- **Data-center-exposed utilities** (VST, CEG, TLN, NEE — load growth tailwind)
- **IRA-leveraged renewable developers** (NEE Energy Resources)
- **Nuclear refurb / restart plays** (CEG, VST, TLN — premium for clean firm power for AI)
- **Avoid**: weak commission states (NV, MO historically), wildfire risk (PCG, EIX historically), pure-gas utilities in electrification-mandated states
