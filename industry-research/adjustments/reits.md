# Adjustment: REITs

Industry codes matched: `Real Estate/REIT—Residential`, `Real Estate/REIT—Retail`, `Real Estate/REIT—Industrial`, `Real Estate/REIT—Office`, `Real Estate/REIT—Healthcare Facilities`, `Real Estate/REIT—Specialty`, `Real Estate/REIT—Mortgage`, `Real Estate/REIT—Diversified`, `Real Estate/REIT—Hotel & Motel`

---

## Boundary recommendation

**NEVER aggregate.** Each REIT sub-type is its own industry:

| Sub-type | Representative tickers | Demand driver |
|---|---|---|
| **Industrial / Logistics** | PLD, REXR, EGP, FR | Ecommerce tailwind |
| **Data center** | EQIX, DLR | AI demand surge + power scarcity |
| **Cell tower** | AMT, CCI, SBAC | 5G + data demand |
| **Retail (necessity)** | KIM, REG, FRT, ROIC, BRX | Grocery-anchored, defensive |
| **Retail (mall)** | SPG, MAC | Secular decline |
| **Office** | BXP, VNO, ARE (life science) | Post-COVID structural shift |
| **Apartments** | AVB, EQR, ESS, MAA, CPT, UDR | Supply/demand by metro |
| **Healthcare (senior housing)** | VTR, WELL, OHI | Demographic + labor cost |
| **Healthcare (medical office)** | HR, DOC | Different demand profile |
| **Self-storage** | PSA, EXR, CUBE, NSA | Counter-cyclical |
| **Hotel** | HST, PK, APLE | RevPAR cycle, FCF risky |
| **Specialty (cell tower, casinos, billboards, etc.)** | GLPI, VICI, LAMR, OUT | Varies |
| **Mortgage REITs** | NLY, AGNC, BXMT, RC | Financial leverage, spread — completely different |
| **Manufactured homes** | ELS, SUI | High switching cost + supply-constrained |
| **Single-family rental** | INVH, AMH | Suburban demand, scale ops |

5 forces and even financial structure vary radically. Mortgage REITs are not real "REITs" in the operating-real-estate sense.

## Value chain profit pools

REITs ARE the asset owner — value chain is collapsed. Better question: **where in the property type's economic stack does the moat sit?**

- **Data center REITs**: land (DLR has urban core) + power capacity (now scarce) + customer relationships
- **Industrial**: location (last-mile vs bulk distribution) + tenant credit quality
- **Cell tower**: tower density + tenant ratio per tower
- **Cold storage** (Lineage now public): refrigeration + automated picking + customer integration
- **Healthcare**: operator quality + RIDEA structure

## Industry-specific sub-questions

1. **Cap rate** (entry yield) by property type — compared to 10y Treasury
2. **NOI growth** (same-store) trajectory next 12m
3. **Supply pipeline** as % of existing stock (multifamily oversupply in Sunbelt 2024-25)
4. **Tenant credit quality** + WALT (weighted avg lease term)
5. **Debt / EBITDA leverage** + debt maturity wall
6. **Acquisition spread** (acquisition cap rate vs cost of debt)
7. **Development pipeline yield-on-cost**
8. **AFFO per share growth** + payout ratio
9. **Data center**: power MW capacity + leasing pipeline + power constraint by market
10. **Cell tower**: tenant ratio per tower (incremental tenant = 80%+ incremental margin)
11. **Mortgage REITs**: book value trajectory + prepayment speed + leverage

## Force-specific overrides

### rivalry
- Mostly score 2-3 — REITs don't compete on price (rents are market-clearing)
- BUT in oversupplied markets (Austin apartments 2024-25) → score 4-5 short term
- Data center: score 1 currently (supply-constrained)

### newEntrantThreat
- Cell tower: 1 — zoning permits + grandfathered locations
- Data center: 1 — power + zoning + permitting (5-7y for new megasite)
- Industrial in tier 1 markets: 2 — land constraint
- Apartments / office: 4 — new construction always possible if cap rate spread positive
- Self-storage: 5 — easy to entitle suburban land
- Single-family rental: 5 — anyone can buy houses

### supplierPower
- Construction labor + materials: high (score 4) post-2022
- Land in tier 1 markets: high (score 4-5)
- **Capital (interest rates)** is the BIG supplier — score depends on Fed policy
- Power for data centers: critical bottleneck (score 5 in PJM/Loudoun)

### buyerPower (tenant power)
- Industrial: low (score 2) — tenants need space, switching cost = moving cost
- **Office: HIGH (score 4-5)** — tenant has options, sublease overhang, WFH option
- Apartments: low-medium (score 3) — individual tenants weak but supply matters
- Data center: low (score 2) — switching costs are HUGE (compute migration, power contracts)
- Hotel: medium (score 3) — guests have 0 lock-in but brand affiliation helps
- Healthcare (operator): low if RIDEA, medium if triple-net

### substituteThreat
- **Office: HIGH (score 4-5)** — WFH is the substitute, structural
- Retail (mall): HIGH — ecommerce
- Industrial: low — ecommerce IS the demand
- Cell tower: low — small cells partial substitute but rooftop still needed
- Data center: low — on-premises substitution is going wrong direction (cloud takes share)
- Self-storage: low — no real substitute for stuff people don't want at home

## Dominant forces (typical)

| Sub-type | Dominant forces | Note |
|---|---|---|
| Office | `["substituteThreat", "buyerPower"]` | WFH + tenant choice = structurally bad |
| Data center | `["supplierPower"]` | Power supply is the binding constraint |
| Industrial | `["newEntrantThreat", "supplierPower"]` | Land + cost |
| Apartments | `["rivalry"]` | Supply/demand by metro dominates |
| Cell tower | `["newEntrantThreat"]` | Zoning + grandfathered = strong moat |
| Self-storage | `["newEntrantThreat"]` | Easy entry but scale operators win operationally |
| Mortgage REITs | `["supplierPower"]` | Cost of capital and prepayment risk |
| Healthcare (RIDEA) | `["supplierPower"]` | Nursing labor cost = critical |
| Retail (necessity) | `["newEntrantThreat"]` (low) + `["substituteThreat"]` | Grocery-anchored has moat against ecommerce |

## Cycle / valuation signals

- Cap rate vs 10y Treasury spread (>200bps = REITs cheap relative)
- Same-store NOI growth vs CPI
- New supply as % of stock (forward-looking from construction permits)
- Construction starts by property type (Census Bureau)
- Apollo / Blackstone / KKR fundraising for real estate (sentiment + competitive capital)
- REIT dividend yield spread to BAA corporate bonds

## Data sources

- **NAREIT** — sector data + sub-type returns
- **Green Street Advisors** — cap rate + NAV estimates (paywall)
- **CoStar / RealPage / Yardi** — fundamentals by metro
- **ULI** — supply pipeline
- 10-Ks for property-by-property reporting
- **JLL / CBRE / Cushman** — quarterly market reports by sector
- **Census Bureau** — construction permits
- **REIT.com** — sector statistics

## Attractive niches

- **Cell towers** (oligopoly, high incremental margin per tenant)
- **Data centers in power-constrained markets** (EQIX / DLR have moat in Northern Virginia + Frankfurt + Singapore)
- **Manufactured housing** (ELS, SUI) — high switching cost + supply-constrained zoning
- **Net lease with investment-grade tenants** (ADC, NNN, EPR — bond-like)
- **Self-storage scale leaders** (PSA — REIT industry's highest historical ROE)
- **Cold storage** (Lineage, Americold) — capex moat + customer integration
- **Casino REITs** (VICI, GLPI) — bond-like with operator credit + master leases
- **Life science office** (ARE — niche office with capex moat, but watch oversupply 2024-26)
- **Avoid**: secondary malls, mid-tier office, hotel C-corp converts, mortgage REITs without permanent capital advantage
