# Adjustment: Pharma, Biotech, Medtech & Healthcare

Industry codes matched: `Healthcare/Drug Manufacturers—General`, `Healthcare/Drug Manufacturers—Specialty & Generic`, `Healthcare/Biotechnology`, `Healthcare/Medical Devices`, `Healthcare/Medical Instruments & Supplies`, `Healthcare/Healthcare Plans`, `Healthcare/Diagnostics & Research`, `Healthcare/Medical Care Facilities`, `Healthcare/Medical Distribution`

---

## Boundary recommendation

Pharma is at minimum 6 different industries:

| Sub-industry | Representative tickers | Profit profile |
|---|---|---|
| **Branded pharma (large cap)** | LLY, MRK, PFE, ABBV, JNJ, BMY, AZN, NVS, NVO | Patent-protected, 30%+ RoIC |
| **Branded specialty** | VRTX, REGN, BIIB, GILD, INCY | Orphan/specialty, high price |
| **Generics** | TEVA, VTRS | Commodity, RoIC near zero |
| **Biotech (clinical-stage)** | (many small caps) | Option-value, binary outcomes |
| **Medical devices (capital)** | ISRG, MDT, BSX, EW, SYK | Sticky, capital equipment cycle |
| **Medical devices (disposables)** | BDX, BAX | Recurring, scale-driven |
| **Healthcare plans / Managed care** | UNH, CVS, CI, HUM, ELV, CNC | Insurance business, MLR-driven |
| **PBMs** | UNH (OptumRx), CVS (Caremark), CI (Express Scripts) | Rebate aggregators |
| **Distribution** | MCK, CAH, COR | Low margin, scale-driven |
| **Diagnostics** | TMO, DHR, A, ILMN, IDXX, BIO | Razor/blade for tools |
| **CRO/CMO** | IQV, ICLR, CRL, MEDP, CTLT | Service to pharma R&D |
| **Hospitals** | HCA, THC, UHS | Regional density |

Branded pharma RoIC 30%+; generics single digits. Aggregating destroys signal.

## Value chain profit pools (pharma value system)

| Segment | % of pharma profit | Typical RoIC | Key |
|---|---|---|---|
| Branded drug makers | 40-50% | 25-40% | Patent-protected, IRA Medicare negotiation pressure rising |
| Health insurance / managed care | 10-15% | 12-20% | UNH dominant |
| PBMs (CVS Caremark, OptumRx, ESI) | 5-10% | 15-25% | Rebate aggregators, regulatory pressure |
| Diagnostics / tools | 8-12% | 20-30% | Razor/blade, oligopolies |
| Medical devices | 8-12% | 18-25% | Capital + disposables blend |
| Distribution | 3-5% | 15-20% | Scale-driven (Big 3 oligopoly) |
| Pharmacies (retail) | 5-8% | 10-15% | CVS/WBA squeezed by PBM dynamics |
| Generics | 3-5% | 0-8% | RoIC near zero |
| Hospitals | 5-8% | 8-15% | Geographic moats but labor cost squeeze |
| CRO/CMO | 4-6% | 15-25% | Outsourced R&D infrastructure |

**PBMs are the buyer-power instrument that extracts massive value from branded pharma.** Track PBM consolidation + regulatory action.

## Industry-specific sub-questions

1. **Patent cliff timeline** for top 10 drugs per company — next 5y
2. **FDA approval trends** (NME count, accelerated approval, BLA volume)
3. **PBM rebate pressure** — Inflation Reduction Act Medicare drug negotiation (Year 1: 10 drugs; expanding to 15/20/20/20)
4. **GLP-1 spillover** — what is GLP-1 cannibalizing (diabetes, obesity, eventually cardio, NASH, addiction)
5. **Biosimilar penetration** — Humira biosimilars launching, % share captured by biosim
6. **PBM regulatory action** — DOJ probe, Senate hearings status, state-level laws
7. **China + EU pricing** — IRA-equivalent moves abroad
8. **GenAI in drug discovery** — Recursion, Insitro, Isomorphic — timeline to commercial value
9. **CAR-T + cell + gene therapy** access pricing models (durability of cure pricing)
10. **Hospital labor cost** trend (nurses, anesthesiologists)

## Force-specific overrides

### newEntrantThreat
- Branded pharma: score 1 (FDA + clinical trial costs + patent IP)
- Generics: score 4-5 (FDA ANDA process well-defined, low margin attracts limited entry)
- Medical devices (Class III): score 2 (FDA PMA + clinical evidence + sales force scale)
- Healthcare plans: score 1 (state licenses, scale to negotiate provider rates)

### buyerPower
- **Branded pharma**: HIGH (score 4-5) — PBMs (CVS, Cigna, Optum combined ~80% of script volume) extract huge rebates. **Dominant force.**
- Medical devices: medium-high (score 3-4) — GPOs (group purchasing) negotiate; device switching cost is high in OR
- Healthcare plans: low (score 2) — employers + Medicare are buyers but plans have scale
- PBMs: low (score 2) — they ARE the buyer aggregator
- Hospitals: medium (score 3) — Medicare/Medicaid set rates; commercial insurance negotiable

### supplierPower
- Score 2-3 — API suppliers (often China/India) concentrated but commoditized
- Labor: med-chem + clinical talent expensive but not bottleneck
- Hospitals: nursing labor very high (post-COVID structural), score 4

### substituteThreat
- Within: biosimilars for biologics (post-patent cliff)
- **Unexpected: GLP-1s reshaping multiple therapy areas** (cardio outcomes, NASH potentially, addiction) — score impact varies by therapy area
- Generic substitution at patent expiry is the structural force

### rivalry
- Branded pharma: score 2 — no price war, competition on R&D pipeline
- Generics: score 5 — pure price war, RoIC near zero
- Medical devices (mature): score 3 — oligopoly with stable share
- Healthcare plans: score 3-4 — bid-driven

## Dominant forces (typical)

| Sub-industry | Dominant forces |
|---|---|
| Branded pharma | `["buyerPower", "newEntrantThreat"]` (PBM squeeze + patent moat) |
| Generics | `["rivalry", "buyerPower"]` (commodity + PBM tendering) |
| Specialty / orphan | `["newEntrantThreat"]` (orphan drug protection + smaller PBM leverage) |
| Medical devices | `["newEntrantThreat", "rivalry"]` (regulatory moat + scale) |
| Healthcare plans | `["regulation modifier", "supplierPower"]` (MLR + provider rates — regulation maps to `newEntrantThreat`) |
| Diagnostics tools | `["newEntrantThreat"]` (razor/blade + installed base) |
| Distribution | `["rivalry", "buyerPower"]` (scale war + customer power) |
| CRO | `["rivalry", "buyerPower"]` (RFP-based pharma demand) |

## Data sources

- FDA approvals tracker (Drugs@FDA)
- **Evaluate Pharma** — pipeline and revenue forecasts
- **IQVIA** — script volume + payer mix
- **CMS** — Medicare drug negotiation list + Part D data
- Company 10-K — patent expiration tables
- DRG / FierceBiotech / FiercePharma — clinical readouts
- AHIP — health plan data
- HHS OIG — PBM investigations

## Attractive niches

- **Orphan drug specialists** (BMRN, ALNY, RARE, VRTX — small patient pop, high price, less PBM pressure)
- **Surgical robotics** (ISRG — duopoly with razor/blade)
- **Diagnostics duopolies** (Roche, Abbott in core lab)
- **GLP-1 leaders** (LLY, NVO — but bubble risk)
- **Animal health** (ZTS — separated from PBM dynamics)
- **Dialysis** (DVA, FMS — captive Medicare patients, scale)
- **Hospital RCM / tech** (EHR vendors EPIC private, Cerner now part of Oracle)
- **Insurance brokers in benefits** (MMC subsidiary, etc.)
- **Avoid**: pure generics, undifferentiated CRO, retail pharmacy (CVS/WBA structural pressure)
