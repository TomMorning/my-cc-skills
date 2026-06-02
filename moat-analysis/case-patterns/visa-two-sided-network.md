# Case Pattern: Visa 双边网络 + 全球规模 + 监管壁垒

> Greenwald 在 Competition Demystified 中没有为 Visa/Mastercard 单独写章节（书 2005 年成书时 Visa 还是会员制非上市公司），但其框架的 **scale + customer captivity 双源叠加** 论述完美套用 Visa。这个 case 也是支付 / 网络型金融护城河的**典范**，适合作为银行/支付/资管类公司的参考锚点。

## 模式签名

- **moatType**: `demand_plus_scale`（v0.1.1 新增的显式组合值）
- **dominanceScope**: `["global", "segment"]`（全球持卡人 + 商户 segment）
- **historicalGrowthPattern**: `concentric_expansion`（核心刷卡支付向 B2B/跨境/数字钱包延伸）
- **strategicInteraction.competitiveStructure**: `duopoly`（与 Mastercard）

## 故事概览

Visa 是经典的**两边网络**护城河：
- **持卡人**：当全球商户都接受时，持卡人愿意申请 Visa
- **商户**：当全球持卡人都用时，商户必须接受 Visa
- **银行（发卡 + 收单）**：基于 Visa 的支付铁路收手续费

任何一方的增长会强化另一方——经典的 network effect。但 Visa 区别于纯 network effect 的关键：**它不是 winner-take-all**，而是稳定的**双寡头**（Visa ~50%, MA ~25%，按全球非现金支付额）。两家几十年共存，不打价格战。

为什么 Visa 是 `demand_plus_scale` 而不是单纯 network_effect：
1. **Demand captivity**: 商户已经在 POS / 收银台 / ERP / 电商网关里接入了 Visa rails，**切换 = 整改全部系统**
2. **Scale (global)**: 一条交易经过 Visa 网络的边际成本接近零，但维护这条网络（清算 + 反欺诈 + 合规）有巨大固定成本，Visa/MA 因为体量大才能摊销
3. **监管壁垒**: 美国 Durbin Amendment、欧盟 IFR 都试图压低 swipe fee，但只压价格，**没有创造新进入者的通道**。Stablecoin / 央行数字货币是真正的替代威胁，但 10+ 年起步

## 三步检验的应用

### Step 1 — 行业地图

Visa 实际竞争的是 **全球非现金支付段**：
- **Card-present (in-store)**: Visa ~50%, MA ~25%, AMEX 15%, Discover/JCB/Diners ~10%
- **Card-not-present (e-comm)**: 类似份额，PayPal / Apple Pay / Google Pay 是 "skin" 包在 Visa rails 上
- **Cross-border**: Visa/MA 主导（占跨境消费支付的 ~80%）
- **B2B / commercial**: 增长最快段，Visa Direct + 商业卡
- **Real-time payments (RTP, Pix, UPI)**: Visa 不主导——印度 UPI、巴西 Pix、欧洲 SEPA Instant 是 RTP 网络，**威胁 Visa 的零售支付**

边界外 / Visa 不主导：
- 加密 / stablecoin 支付（USDC、PYUSD）
- BNPL（Affirm/Klarna）
- 美国 ACH / 实时支付（FedNow 2023+）

### Step 2a — 份额稳定性

Visa 2010 占非现金支付 ~50%，2024 占 ~51%。Mastercard 25% → 25%。**完全稳定 15+ 年**。
**leaderTurnover = none** ✅ pass

### Step 2b — 超额回报（按 financial-companies.md 调整）

Visa **不是传统银行**——它是 network operator，不收存款不放贷。所以 ROTCE 实际可以接近 ROIC（无客户存款负债）。

- ROIC 5y 平均：~28-32%（基本等同 Op-ROE，因为 Visa 几乎无杠杆）
- WACC (≈ CoE for Visa): ~7-9%（beta 低，资产轻）
- Excess ~20pp 持续 10+ 年
**pass**

### Step 3 — 类型识别

**Demand Captivity (Strong)**:
- 持卡人切换成本：自动扣款（账单、订阅）+ rewards 余额绑定 → 切换 = 重设 30+ 个账户
- 商户切换成本：POS 改造 + 收单银行重新签约 + ERP 重新集成 = $50k-500k+ per merchant

**Scale (Global)**:
- 网络维护固定成本（清算 + 反欺诈 + R&D）一年 ~50 亿美元
- 固定成本占总成本 >50%
- Visa 处理量 ~$15T/年 vs MA ~$9T → Visa 单位成本最低
- isLocal: **false**（全球网络一次建好可复用）

**Supply (有但非主导)**:
- 反欺诈 ML / 数据积累 → know-how
- 但不是单源支撑

混合护城河，主导是 **demand_plus_scale**。这是 Greenwald 框架里**最强的护城河类型**。

## 局部主导

- **scope**: `["global", "segment"]`
  - global: 卡网络全球可用（~200 国家、~150 货币）
  - segment: 在"刷卡支付"段主导，但**不在 ACH / RTP / 加密**段
- **boundaryDescription**: "全球除中国（银联主导）+ 部分非洲国家（M-Pesa）的非现金刷卡支付段"
- **densityAdvantage**: "持卡人 ~4.5B 张 + 商户 ~150M 个的双边网络，新进入者必须同时签下两边"
- **growthPattern**: `concentric_expansion`（核心刷卡 → 跨境 → B2B → debit → real-time）

## 衰退期

威胁：
1. **Stablecoin 支付** (USDC, PYUSD, EURC)：交易费 ~0.1% vs Visa ~1.5%，但合规 / 用户体验差距大；2030+ 实际威胁
2. **CBDC** (Central Bank Digital Currency)：中国数字人民币已上线，欧元区在路上 → 完全绕开 Visa 网络
3. **国家级 RTP**：UPI（印度）、Pix（巴西）、SEPA Instant（欧）已经在替代刷卡用于 P2P 和 C2B
4. **监管限费**：美国 Durbin、欧洲 IFR、巴西新规持续压低 swipe fee
5. **AI agent 自主支付**：如果 LLM agent 替代用户做支付，可能选择别的 rails

但是：
- 美国 + 西欧 + 日本 = Visa 核心市场，监管严、习惯顽固，5-10 年仍稳
- B2B 段还处于早期，Visa 增长引擎
- 数据资产 + 反欺诈 know-how 难以复制

**fadeHorizon**: `fade_5_to_15y`（不是 `fade_over_15y`，因为 RTP/CBDC/stablecoin 威胁是真实的且已经在路上）

## 关键洞察 / 何时套用此模式

适合套用 visa-two-sided-network 模式的公司特征：
- **双边平台**（持卡人 + 商户 / 买家 + 卖家 / 司机 + 乘客）
- **网络效应明确**（每加一个用户对另一边的价值放大）
- **不是 winner-take-all**（双寡头或寡头稳定共存）
- **轻资产**（不需要持续重资本支出建本地基础设施）
- **国际可复用**（network 跨国可用）

类似案例（可参考）：
- **MA (Mastercard)**: 完全对称
- **AXP**: 类似但是 closed-loop network（自己发卡 + 自己收单），更像 demand_captivity 偏重
- **ICE / NDAQ / CME**: 交易所双边网络（买家+卖家）
- **MSCI / SPGI**: 指数 + 评级双边（发行人 + 投资人）
- **Booking.com / Airbnb**: 旅宿双边
- **GoDaddy / Cloudflare**: 部分网络效应 + 切换成本

## 反模式（别套用）

- **Uber / Lyft**: 双边网络但**司机和乘客切换成本低**，每个城市 winner-take-all 竞争，不是稳定双寡头
- **Robinhood / Schwab**: 不是真正的双边网络，只是经纪
- **Klarna / Affirm BNPL**: 商户切换成本低（每家随时可上下 BNPL provider）
- **任何以 "网络效应" 自称但份额还在波动的早期公司**

## 套用到 greenwald-valuation hints

```jsonc
"greenwaldHints": {
  "suggestedValuationMoatType": "customer_captivity",
  "confidence": "high",
  "overrideValuationPhase2": true,
  "notes": [
    "Phase 2 应当强调 'two-sided network + global scale' 叠加（网络效应不是单独成立的，是 demand+scale 的合成）",
    "Phase 4 EPV 应当用 take rate (~0.13% 净 swipe fee) × volume 而不是传统 NOPAT/WACC",
    "Phase 6 增长拆段：核心刷卡 5-7%, 跨境 12-15%, B2B 25%, RTP/A2A 是减速带",
    "Phase 7 keyRisks 必含: stablecoin / CBDC / 国家级 RTP / 监管限费",
    "valueCreationFactor 偏 in_moat_adjacent（B2B + 跨境是邻接扩张）"
  ]
}
```
