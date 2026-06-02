# Three Sources of Moat (Ch.2-3)

> Greenwald 的核心主张：**只有三种**真正的可持续护城河。其他常见说法（差异化、品牌、协同效应）要么是这三种的衍生，要么根本不是护城河。

## 1. 供给侧 — 成本优势 (Supply Cost Advantage, Ch.2)

> "这一侧的竞争优势是严格的成本优势——在位企业能以低于竞争对手的成本生产相同或相似产品。" — Ch.2, p.32

### 4 个子机制

| 子机制 | 怎么识别 | Canonical 案例 |
|---|---|---|
| **专利 / 知识产权** | 独家技术，对手要绕过需要时间或被诉 | 制药公司的化合物专利（典型 15-20 年衰减） |
| **独家投入** | 关键原材料的独占或长协议（卖方少、买方少） | 早期 De Beers 钻石、特殊矿权 |
| **流程 know-how** | 学习曲线 + 累积经验，新进入者要花年才追上 | 半导体晶圆厂、特种化学、航空发动机 |
| **位置 / 网络密度** | 物理位置或基础设施密度形成的成本壁垒 | 仓储物流（亚马逊履约网络）、本地 ISP |

### 反模式

❌ **"我们成本低因为规模大"** → 这是规模经济（source #3），不是 supply advantage。Supply 是不依赖份额的结构性优势。

❌ **"我们有 know-how"** → 必须能量化（学习曲线斜率？老厂 vs 新厂单位成本差？）。空口的 know-how 不算证据。

❌ **"我们 R&D 多"** → R&D 不是护城河，**R&D 形成的专利 / 技术领先**才是。看产出（专利数量 + citation + 维护率）不看投入。

### Evidence 要求

- **量化的成本差**: 新进入者 vs 在位企业，单位成本差至少 15-20%（小于这个会被规模效应或运营改进抹平）
- **持续时间**: 至少 5 年。短期成本优势可能是产能利用率或周期性。
- **来源具体性**: "专利 No. XX 到期 2031" vs "我们有专利"——前者可验证、可计入 fadeRisk。

### 输出 schema (摘)

```jsonc
"supplyAdvantage": {
  "hasAdvantage": true,
  "sources": ["proprietary_tech", "process_knowhow"],
  "evidence": "TSMC's 3nm yield ~70% vs Samsung's ~50% (per industry analysts); 2-3y process lead time."
}
```

---

## 2. 需求侧 — 客户锁定 (Customer Captivity / Demand Advantage, Ch.2)

> "一些企业能够获得竞争对手无法获得的客户。这些需求优势的本质是客户锁定，其源于消费者习惯、转换成本或搜寻成本。" — Ch.2, p.36

### 3 个子机制

| 子机制 | 怎么识别 | Canonical 案例 |
|---|---|---|
| **习惯 (Habit)** | 频繁低价决策，消费者不会每次都比价；品牌默认是首选 | 可口可乐、咖啡品牌、香烟、剃须刀 |
| **转换成本 (Switching Cost)** | 切换的金钱 / 时间 / 风险成本远高于产品差价 | 企业软件（Oracle / SAP）、银行账户、医疗设备 |
| **搜寻成本 (Search Cost)** | 评估替代品很贵或很难（医生、律师、投行、税务师） | 高端医疗服务、专业咨询、定制 B2B |

Greenwald 在书中加了第 4 类作为衍生：

| 网络效应 (Network Effect) | 用户数 → 价值放大；切换=失去网络 | Facebook / WeChat / Visa（双边） |

但他强调：**网络效应在我们的分类中归入 demand captivity + scale 叠加**，不是独立的第四类。

### 反模式

❌ **"我们品牌好"** → 品牌本身不是护城河。**品牌作为习惯的载体**才是。要问：消费者重购率多高？品牌溢价多少？是否能持续？

❌ **"客户喜欢我们的产品"** → 喜欢 ≠ 锁定。下次买时会比价吗？竞品 20% 便宜会切换吗？要数据。

❌ **"我们用户多"** → 用户多 ≠ 用户黏。看活跃度、留存、ARPU 趋势、NPS。

### Evidence 要求

- **量化的黏性**: 重购率 / 续约率 / 切换率（如 SaaS 的 NRR > 110%）
- **切换成本量化**: 切换的金钱 / 时间成本 vs 产品年价（如 SAP 切换费 = 5-10 年的许可费）
- **搜索成本量化**: 客户评估替代品的时间 / 成本

### 输出 schema (摘)

```jsonc
"demandAdvantage": {
  "hasAdvantage": true,
  "mechanisms": ["habit", "switching_cost"],
  "evidence": "Daily-use category with 85% repeat rate (Nielsen 2024 panel); brand-preference-driven, not price."
}
```

---

## 3. 规模经济 (Scale Economies, Ch.3)

> "如果固定成本在总成本中占比较高，那么有更高销售量的企业可以将固定成本分摊到更多产品上，进而获得相对的成本优势。" — Ch.3, p.46

### 识别条件（两个都要满足）

1. **固定成本占比高** — 行业的总成本中固定成本（R&D / 营销 / 基础设施 / 履约网络）占 30% 以上
2. **公司相对份额领先** — 公司份额 ≥ 2x 第二名（书中称 "**relative market share**"，不是绝对份额）

### 两种 scope

| Scope | 特征 | Canonical 案例 |
|---|---|---|
| **scale_local** | 局部市场内有规模优势，但**不能简单地全国/全球扩展** | Wal-Mart 在阿肯色起家，每个地区都要重新建立密度；本地航空枢纽；本地银行 |
| **scale_global** | 全球级规模带来单位成本下降（资本密集 + R&D 密集 + 网络可全球复用） | Intel CPU（早期）、Boeing/Airbus、ASML 光刻机、特斯拉 supercharger |

**关键洞察**: 真正的"全球规模"行业很少。大多数看起来全球的行业（零售、餐饮、服务）实际是 local scale 的复制——每个新地区都要重新建立密度。

### 反模式

❌ **"我们最大所以最便宜"** → 必须证明**固定成本占比高**且**份额差距大**。如果固定成本占 10%，份额第一只比第二多 20%，单位成本差异微乎其微，不是规模护城河。

❌ **"我们全球 #1"** → 全球 #1 + 全球只比 #2 多 10% 份额 ≠ 规模护城河。规模护城河要求**显著领先**（≥2x）。

❌ **"我们规模效应叠加 OEM 客户"** → 这是 B2B 转换成本（demand captivity），不是规模。混淆这两类是常见错误。

### Evidence 要求

- `fixedCostShare`: 行业固定成本 / 总成本比例（来源：行业 baseline metrics 或 10-K cost breakdown）
- `relativeMarketShareTop`: 公司份额 / 第二名份额
- `isLocal`: 是否需要逐地区建立密度

### 输出 schema (摘)

```jsonc
"scaleAdvantage": {
  "hasAdvantage": true,
  "fixedCostShare": 0.45,
  "relativeMarketShareTop": 3.2,
  "isLocal": false,
  "evidence": "R&D + capex = 45% of revenue; market share 2.5x of #2 (Samsung); fab lead time 2-3 years."
}
```

---

## 多源叠加 (Mixed Moat)

> "最强的护城河永远是规模经济 + 客户锁定的叠加。" — Ch.3, p.50

Canonical 例子：
- **Microsoft Windows + Office**: scale (大装机基础摊销 R&D) + demand captivity (用户习惯 + 切换成本)
- **Coca-Cola**: demand captivity (习惯) + scale_local (区域瓶装网络密度)
- **Visa / Mastercard**: scale_global (网络效应即规模) + demand captivity (商户和持卡人双边锁定)

### 何时归为 `mixed`

如果三大来源里有 **2 个或以上** `hasAdvantage = true`，则 `sourceFamily = "mixed"`，且在 `step3Classification.subMechanism` 里详细说明哪两源叠加。

### Greenwald 的洞察 (Ch.3)

> "纯粹的规模护城河（无客户锁定）会被新进入者用细分市场切入慢慢蚕食。纯粹的客户锁定（无规模）容易被同等规模的对手挑战。**两者叠加才是真正的不可替代**。"

---

## 检查清单（Phase 3 完成前）

- [ ] 三类 (`supplyAdvantage`, `demandAdvantage`, `scaleAdvantage`) **每一类**都要有 `hasAdvantage` + `evidence`，即使是 false（说明"为什么不是这一类"）
- [ ] 至少 1 类的 evidence 包含量化数据，不能全是定性描述
- [ ] 如果 `sourceFamily = "mixed"`，subMechanism 必须显式写明哪两源叠加
- [ ] 不要把"差异化"、"品牌"、"协同"、"管理优秀"、"R&D 投入"列为护城河 — 这些都不是 Greenwald 承认的来源
