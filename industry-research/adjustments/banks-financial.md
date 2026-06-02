# Adjustment: Banks & Financial Services

Industry codes matched: `Financial Services/Banks—Diversified`, `Financial Services/Banks—Regional`, `Financial Services/Capital Markets`, `Financial Services/Asset Management`, `Financial Services/Insurance—Life`, `Financial Services/Insurance—Property & Casualty`, `Financial Services/Insurance Brokers`

---

## Boundary recommendation

Always split. Forces are completely different:

| Sub-industry | Representative tickers | Profit model |
|---|---|---|
| **Money-center banks** | JPM, BAC, C, WFC | Trading + IB + retail, complex |
| **Regional banks** | PNC, USB, TFC, MTB, FITB | Pure NIM-driven |
| **Capital markets / investment banks** | GS, MS, JEF, EVR, HLI | Fee-driven, market cycle |
| **Asset management** | BLK, SCHW, BX, BAM, APO, KKR | AUM × fee, scale-driven |
| **P&C insurance** | CB, TRV, PGR, ALL, AIG, MKL | Underwriting cycle |
| **Life insurance** | MET, PRU, LNC | Spread-driven, rate-sensitive |
| **Insurance brokers** | MMC, AON, AJG, WTW, BRO | Fee-based, recurring |
| **Specialty finance / cards** | COF, DFS, AXP, SYF | Credit cycle |

US vs EU vs China — different regulatory regimes, run separately.

## Value chain profit pools (US banking, mid-cycle)

| Segment | Typical RoIC | Notes |
|---|---|---|
| Wealth management | 25-40% | High RoIC, low capital intensity (MS WM, SCHW) |
| Investment banking | 10-30% | Cyclical, fee-driven |
| Trading | 8-15% | Capital intensive |
| Credit cards | 20-35% | High RoIC but credit-cycle exposed (COF, DFS) |
| Commercial lending | 10-15% | Capital intensive, plain vanilla |
| Retail deposits | 8-12% at normal rates, 15-20% at high rates | Rate-environment dependent |
| Asset management (passive) | 30-40% | BLK iShares dominance |
| Asset management (alt / private) | 25-45% | BX, KKR, APO — high carry returns |

## Industry-specific sub-questions

1. **CET1 ratio** + Basel III/IV transition status
2. **NIM trajectory** next 12m given Fed path
3. **Loan loss provision trend** — leading credit cycle indicator
4. **Charge-off rates** by segment (credit card, auto, CRE office, C&I)
5. **Deposit beta** + non-interest-bearing % of deposits
6. **CCAR / DFAST stress test** results
7. **CRE office exposure** (current cycle's stress)
8. Recent M&A activity + regulatory disposition
9. **Fintech wedge** — NU, AFRM, SOFI, Chime, COIN entering banking adjacent
10. **Insurance hard market** indicator — combined ratio + rate increases by line
11. **Private credit / direct lending** growth (eating bank C&I share)

## Force-specific overrides

### rivalry
- Money-center: 3 (oligopoly, but compete on rates/services)
- Regional: 4 (fragmented, deposit competition)
- Insurance P&C: cycle-dependent — score 3 in hard market, 4-5 in soft
- Asset management passive: 4 (fee compression intense)
- Alt asset managers: 2 (oligopoly with long lock-ups)

### newEntrantThreat
- Score 1-2 broadly: regulatory licensing + capital requirements
- BUT fintech wedge (NU, AFRM, SOFI, Chime) is real — flag in `forceModifiers.techShift`
- Stablecoin / CBDC potential disruption — flag as longer-tail
- Private credit IS the new entrant into C&I lending

### supplierPower
- Score 2-3 — deposit cost is main "supplier" cost (depositors)
- Labor: high for top talent (IB, trading, tech) but not commodity labor
- Capital markets: Fed rate path drives funding cost

### buyerPower
- Retail: low (score 2) — high switching cost, sticky deposits
- Commercial: medium (score 3) — RFP-based pricing
- Wealth management: low-medium — sticky AUM but fee compression
- Insurance buyers: low (high switching cost in P&C personal lines; brokers control commercial)

### substituteThreat
- `origin = adjacent`: fintech for payments, neobanks for retail accounts
- Score 3 trending up
- For asset managers: ETFs substituting active funds (`origin = within`, but structural)

## Dominant forces (typical)

| Sub-industry | Dominant forces |
|---|---|
| Money-center banks | `["regulation modifier", "rivalry"]` (regulation maps to `newEntrantThreat` low) |
| Regional banks | `["rivalry", "buyerPower"]` |
| Capital markets | `["rivalry"]` (cyclical fee war) |
| Asset management (passive) | `["rivalry"]` (fee compression dominates) |
| Asset management (alt) | `["newEntrantThreat"]` (low = good) |
| P&C insurance | `["rivalry"]` (cycle drives) |
| Insurance brokers | `["newEntrantThreat", "rivalry"]` (both low = good for top brokers) |

## Cycle position signals

- Yield curve shape (inverted = late cycle warning)
- ISM PMI < 50 = recession signal
- Loan loss provisions ÷ loans = cycle position
- Credit spreads (HY vs treasury)
- Senior Loan Officer Survey (Fed quarterly — lending standards)
- Insurance: combined ratio + rate increases by line (P&C hard market typically 3-4y)

## Data sources

- **Federal Reserve H.8** (commercial bank assets/liabilities)
- **FDIC** Quarterly Banking Profile
- **Fed CCAR / DFAST** stress test results
- Company 10-Q earnings transcripts — NIM guidance
- **S&P Global Market Intelligence** — bank rankings
- **ICI** — fund flow data
- **NAIC** — insurance regulatory filings
- **Best's Review / S&P** — insurance ratings

## Attractive niches

- **Wealth management** (low capital, sticky)
- **Custody** (BK, STT, NTRS) — duopoly+, scale-driven
- **Specialty insurance** (MKL, RLI, WRB) — disciplined underwriters
- **Insurance brokers** (MMC, AON, AJG) — fee-based, recurring, M&A-roll-up
- **Exchanges** (ICE, CME, NDAQ, CBOE) — duopolies / monopolies with regulatory moats
- **Alt asset managers** (BX, KKR, APO, BAM) — long-lock capital, performance fees
- **Niche regional banks** with deposit franchise moats (community bank consolidators)
- **Avoid**: undifferentiated regional banks, life insurers in low-rate environments, mall-anchored consumer finance
