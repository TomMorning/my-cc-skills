# Financial Companies Adjustment

> 银行 / 保险 / 资管 / 支付公司的护城河分析与一般公司有结构性差异。本文档供 SKILL.md Phase 0 在检测到 `preanalysis.notes` 含 `Type C (financial)` 或 `capital-return-machine` 或 `Industry/sector not populated + bank-keyword` 时引用。
>
> Source: 综合 Greenwald, *Value Investing: From Graham to Buffett and Beyond* Ch.7 (banks/insurance), 以及 *Competition Demystified* Ch.5 关于 local-scale + customer captivity 的论述。书本身未为银行/支付单写章节，本文档是 v0.1.1 的 ECC 扩展。

## 触发条件

进入此 adjustments 流程的判定：
- `preanalysis.notes` 含 `Type C (financial)` ← **第一信号**
- 或 GICS sector ∈ {Financial Services, Banks, Insurance, Diversified Financials, Capital Markets}
- 或 industry_code 含 `Bank` / `Insurance` / `Asset Management` / `Capital Markets` / `Consumer Finance`
- 或公司主营业务是收储户存款 + 放贷 / 承保保险 / 收交易手续费

匹配则在 SKILL.md Phase 2 用本文档替换默认 Step 2b 测试。

---

## 1. 用 ROTCE 替代 ROIC（Step 2b 改造）

### 为什么 ROIC 不适用于银行

银行的"invested capital" 主要由**客户存款**（负债）组成，不是股东资本。ROIC 把存款放在分母里会得到无意义的低数字——存款不是真正"投入"的资本，是产品。

类比：把 Wal-Mart 的应付账款（=供应商提供的免费融资）计入分母会让其 ROIC 显得很低，但那不反映真实经济性。

### 正确指标

| 公司类型 | 指标 | 公式 |
|---|---|---|
| 商业银行 / 储蓄机构 / 卡组织 | **ROTCE** (Return on Tangible Common Equity) | (Net income − preferred dividends) / Avg tangible common equity |
| 财险 / 寿险 | **Operating ROE** (排除浮存金投资收益的承保 ROE) | Underwriting income / Avg shareholders' equity |
| 资管 / 经纪 / 投行 | **Adjusted ROIC** (排除客户资产) | NOPAT / (Equity + 长期债 − 客户托管资产) |
| 信用卡 / 消费贷 | **ROTCE** + 单独看 NCO/平均贷款 | 同银行 |

### Tangible Common Equity 计算

```
Tangible Common Equity = Total Common Equity − Goodwill − Other Intangibles
```

为什么 Tangible 不含 Goodwill：银行的并购溢价（如 JPM 收 Bear Stearns、First Republic）的商誉是已沉没的成本，不能用未来回报"抵偿"它产生的护城河价值。

### 评判规则（替换 SKILL.md Step 2b）

```
excess = avgRotce - costOfEquity
pass = excess > 0.03   // 300bps 缓冲，同一般公司
```

`costOfEquity` 估算：
- 美国大银行 (JPM/BAC/WFC/C): ~9-11% (use 10y Treasury + ~6% ERP)
- 区域银行: ~10-12%
- 财险公司 (BRK/CB/PGR/TRV): ~8-10%
- 寿险 (MET/PRU): ~9-11%
- 卡组织 (V/MA): ~7-9%（资产轻 + 稳定，beta 低）

### Window 长度

- 商业银行：**10 年**（必须跨越一个信贷周期）。08-09 危机 → 25 年应用：用 2014-2024 数据。
- 财险：**10 年**（必须跨越一个 underwriting cycle 含巨灾年）
- 卡组织 / 支付：**5-7 年**（无信贷周期，但 fintech 替代风险已开始）
- 资管：**5-7 年**

---

## 2. Greenwald 三源在金融业的解读

### Supply (Cost / 资金成本) — 对银行最重要

银行的 "supply advantage" 就是**资金成本**。这是 Greenwald 框架里支付银行护城河最核心的部分。

| 资金成本来源 | 怎么识别 | 评分 |
|---|---|---|
| **核心存款占比高** (>60% checking + savings, 非 CD) | 看 NIB demand deposit + 低利率储蓄占比 | 高分护城河 |
| **存款 beta 低** | 利率上行时存款利率不跟涨：JPM/BAC 存款 beta ~25-35% vs 区域银行 ~50-60% | 高分护城河 |
| **存款久期长** | 客户多年不动用：Chase 主账户中位数 >7 年 | 高分护城河 |
| **批发融资依赖** | 银行如果靠 FHLB / CD / 货币市场为主，没有资金成本护城河 | 红旗 |

### Demand (Customer Captivity) — 对银行非常重要

银行的客户黏性来自**关系**和**多产品交叉**：

| 客户黏性机制 | 怎么量化 |
|---|---|
| **主账户绑定** | Direct deposit, billpay, autopay — 切换成本极高（需重设所有自动扣款） |
| **房贷绑定** | 30 年期房贷 → 银行可以 cross-sell 整个家庭金融 |
| **企业 treasury 绑定** | TM/Cash Management 集成 ERP 系统，切换 = 9-18 个月项目 |
| **信用卡奖励生态** | Chase Sapphire/Amex Platinum 形成 holders 心智锁定 |
| **私行/财富管理** | 高净值客户多年关系，AUM 黏度极高 |

银行的客户黏性**比快消品更强**——一旦绑定主账户/房贷/工资单，10+ 年不动的概率 >80%。

### Scale (规模) — 对大银行重要，对小区域银行**反向**

银行的规模优势主要在三个维度：

1. **技术 / 合规固定成本摊销**: 一年 100 亿美元技术 + 合规支出（JPM 2024 ~$170亿），需要超大资产盘子才能摊得开
2. **资本配置网络**: 大型 IB / S&T 业务必须有全球客户网络才有意义（GS/MS 不放规模就死）
3. **多元化**: 大银行可以一年消化几十亿损失不动摇资本（BoFA 房贷案、JPM 伦敦鲸）

但是！**小银行 / 区域银行的规模优势是反过来的**：
- 在自己 deposit footprint 内的**本地市场份额** > 全国规模
- 例如：USB 在双子城 deposit 份额 25%+，全国份额仅 ~2-3%。USB 的护城河在双子城，不在全国

→ **区域银行用 scale_local，大银行用 demand_plus_scale 或 regulatory_scale**

---

## 3. 监管壁垒（Regulatory Moat）—— 银行专属

Greenwald 在书 Ch.2 把"政府保护"列为相对少见的特殊情况，但**对大银行它是核心护城河之一**。新银行不能简单设立，新法规反而加固在位者。

### 监管护城河识别清单

- [ ] **G-SIB (Global Systemically Important Bank)**: Basel surcharge 让在位 G-SIB 有 1-3.5% 额外资本要求，但同时享受 implicit too-big-to-fail 资金成本优势 (~25bps)
- [ ] **D-SIB**: 国内系统重要银行（区域中型银行也算）
- [ ] **银行牌照壁垒**: 美国 De novo bank 申请几乎不批准。最近一波 community bank charter 在 2010s 中期之后 < 5 家/年
- [ ] **支付清算资格**: Fedwire/CHIPS/SWIFT 接入资格只授予银行
- [ ] **保险公司专业牌照**: 各州保险委员会一州一证
- [ ] **资管的注册投资顾问 (RIA)** / 信托资质

监管壁垒 + 大规模 → `moat_type: regulatory_scale`（v0.1.1 新增）

### 关键洞察

监管同时是壁垒 + 成本。在评估 `fadeRisk` 时要考虑：
- **监管松动**: 比如 SVB 破产后银行业整体监管收紧 = 加固在位者
- **监管收紧**: Basel III final rule、巴塞尔 IV 都收紧大银行资本要求 = 平等收紧，所有人都受影响
- **新进入者豁免**: fintech 是否能拿轻牌照绕开传统银行监管？(如 Cash App、Chime 通过 BaaS) → **真正威胁**

---

## 4. 局部主导（Local Dominance）在银行业

银行的"local" 有几种定义：

| Scope | 含义 | 怎么判断 |
|---|---|---|
| `regional` | 在特定 MSA / 州的 deposit 份额 (FDIC Summary of Deposits) | USB 双子城 ~25%, KEY 克利夫兰 ~20% |
| `segment` | 在特定客户段（私行 / 投行 / 卡） | GS 在 M&A IB \| MS 在 wealth management |
| `global` | 真正全球级的银行护城河 — 极罕见 | 仅 HSBC（亚欧贸易融资）和部分支付网络 (Visa) 算得上 |

**美国大银行的 dominanceScope 通常是 `["regional"]`**——它们的 deposit 份额是分散的，全国是规模优势（regulatory），但护城河在各个 MSA / 段内。

### Historical Growth Pattern

- `concentric_expansion`: 经典的本地银行从中心 MSA 同心圆扩张（早期 Wells Fargo / Wachovia）
- `segment_pivot`: 从存款银行扩到 IB / 资管 / 卡 (JPM 2000s)
- `broad_assault`: 远离核心，做不擅长的事——**银行业最常见的失败模式**
  - Citigroup 1980s-2000s 综合金融 → 灾难
  - 沃伦・巴菲特说："银行的麻烦永远是远离核心"

JPM 在 Dimon 时期一直很谨慎做 segment_pivot（Bear/WaMu/First Republic 都是失败者抄底，**加固而非偏离核心**），所以 fadeHorizon 应当偏长。

---

## 5. 输出 Schema 在银行业的特殊处理

### moatType 选择

| 公司类型 | 推荐 moatType | 备注 |
|---|---|---|
| 大型综合银行 (JPM/BAC/WFC/C) | `regulatory_scale` | 规模 + 监管护城河叠加 |
| 区域银行 (USB/PNC/TFC) | `demand_captivity` (+ scale_local 偶尔) | 主账户黏性 + 区域 deposit 主导 |
| 卡组织 (V/MA) | `demand_plus_scale` | 双边网络（持卡人 + 商户）+ 全球规模 |
| 投行 (GS/MS) | `demand_captivity` | M&A 关系黏性 |
| 资管 (BLK/BX/KKR) | `demand_captivity` | 黏性 AUM + 切换成本 |
| 财险 (TRV/CB/PGR) | `supply_cost` (or `demand_captivity` 直销端) | 数据/承保 know-how 是 supply；GEICO/PGR 是 demand-side 直销 |
| 寿险 (MET/PRU) | `regulatory_scale` (一般) | 监管 + 资产管理规模；护城河相对弱 |
| 区域支付 / fintech | `none` 或 `borderline` | 大多数 fintech 没有 Greenwald 意义的护城河 |

### dominanceScope 选择

```jsonc
JPM:  ["regional"]              // 美国 deposit 各 MSA + IB 全球段（但段不是 global scope）
BAC:  ["regional"]              // 类似 JPM
V:    ["global", "segment"]     // 卡网络全球 + 持卡人/商户双边段
USB:  ["regional"]              // 双子城为核心的 MSA 集合
BLK:  ["global", "segment"]     // ETF 全球 + 机构资管段
GS:   ["segment"]               // M&A IB / institutional trading
```

### fadeHorizon 选择（金融业基线）

- 大银行 + 监管护城河叠加：通常 `fade_over_15y`（监管壁垒持久）
- 卡组织 V/MA：`fade_5_to_15y`（fintech / stablecoin 长期颠覆已经在路上）
- 区域银行：`fade_5_to_15y`（fintech + 大银行下沉双重压力）
- 投行（依赖关系）：`fade_5_to_15y`
- 资管：`fade_5_to_15y`（passive 化 + fee 压缩持续）
- 寿险：`fade_under_5y` 到 `fade_5_to_15y`（产品商品化）

---

## 6. 一致性检查（替代/补充 SKILL.md 默认 checks）

- [ ] 如果是银行/财险，**Step 2b 必须用 ROTCE/Op-ROE 而不是 ROIC**。如果 `step2bExcessReturns.sourceOfNumbers === "preanalysis"`，要在 evidence 里说明已切换到 ROTCE
- [ ] 银行 `dominanceScope` 不应该有 `global`（极少数例外：HSBC、Visa）
- [ ] 区域银行的 `step2aShareStability` 应当**在 MSA 级**评估，不是全国
- [ ] `historicalGrowthPattern === "broad_assault"` 且为银行 → 强制 `fadeHorizon <= fade_5_to_15y`（Citigroup 历史教训）
- [ ] 银行业 `confidenceFlags.frameworkFit` 应当显式标 `"high"` 当用了本 adjustments；否则 `"medium"` 或 `"low"`
