# Case Pattern: Wal-Mart 局部规模 + 客户黏性叠加

> Source: Competition Demystified, Ch.5 — "在地利之处壮大：沃尔玛、库尔斯与局部规模经济效益"

## 模式签名

- **moatType**: `mixed` (scale_local + demand_captivity)
- **dominanceScope**: `regional`
- **historicalGrowthPattern**: `concentric_expansion`
- **sourceFamily**: `mixed`

## 故事概览

Wal-Mart 1962 年从阿肯色州 Bentonville 起家。它没有去攻 Sears、Kmart 的核心区域（东北部和西海岸大城市），而是在**人口 5000-25000 的中西部小镇**开店。

这些小镇有几个关键特征：
1. 每个镇只能支持 **1 家** discount GM 店（市场规模决定）
2. Wal-Mart 第一个进去后，第二家根本进不来（规模不经济）
3. Wal-Mart 通过**仓库 + 卡车队**网络把多个小镇编成一个 cluster
4. 每个 cluster 的仓库覆盖 ~100mi 半径

结果：在 cluster 内部，Wal-Mart 的**单位履约成本**比试图进入的对手低 30-40%。这是 **scale_local**——规模优势只在 80-100mi 半径内成立。

## 三步检验的应用

### Step 1 — 行业地图

Wal-Mart 在的不是"零售"，而是**"中西部小镇 discount general merchandise"**。在这个边界里，对手是其他小镇杂货店、Sears 邮购、Kmart（如果敢进）。

边界外：
- 大城市 discount GM: Kmart 主导
- 高端百货: Macy's / Nordstrom
- 杂货: A&P / Safeway

### Step 2a — 份额稳定性

在 cluster 内部：Wal-Mart 一旦建立第一家店 + 仓库网络，**对手从不能进入**。份额从 70-80% 起步，几乎不变。
份额稳定 = **none turnover** = ✅ pass

### Step 2b — 超额回报

Wal-Mart 1980s ROIC 持续 18-22%，对手（Sears、Kmart）ROIC 8-12%。Excess > 10pp 持续 20 年。
**pass**

### Step 3 — 类型识别

**Scale (local)**:
- 固定成本占比: 仓库 + 卡车 + 信息系统占总成本 ~25-30%（书中数据）
- 相对份额: 在 cluster 内 4-5x of 第二名
- isLocal: true（离开 cluster 优势消失）

**Demand Captivity (Habit)**:
- 消费者每周都来 → 习惯
- "Everyday Low Prices" 品牌承诺 → 不用比价（消除搜寻成本）
- 这是**习惯 + 搜寻成本节省**两类叠加

混合护城河：scale_local 让单位成本低 → 价格低 → 消费者习惯 → 高重购 → 巩固 scale。**正反馈**。

## 局部主导

- **scope**: regional（每个 cluster 是独立的局部市场）
- **boundary**: "100mi 半径，cluster 内 5-15 个小镇"
- **densityAdvantage**: "仓库 1 个支持 cluster 内所有门店；卡车自有"
- **growthPattern**: concentric_expansion（从阿肯色 → 周边 → 全国）

## 衰退期

Wal-Mart 的护城河在 1990s 末开始衰退，原因：
1. 进入大城市（远离核心 small-town 模式）→ 在城市跟 Target 一样难
2. 进入海外（欧洲、日本）→ 没有 cluster 密度可复用 → 撤退
3. 电商兴起 → Amazon 在线规模 vs Wal-Mart 离线规模 → Amazon 占优
4. 自营品牌挤压 → 部分供应商绕过 Wal-Mart

**fadeHorizon**: `fade_5_to_15y`（核心 cluster 仍然牢固，但增长引擎已变）

## 关键洞察 / 何时套用此模式

适合套用 walmart-local-scale 模式的公司特征：
- 业务有**物理履约 / 配送 / 服务网络**（不是纯数字业务）
- 单位经济效益依赖**密度**而不是绝对规模
- 从**核心区域**起家，**同心圆扩张**
- 进入新区域时**先建仓库 / 中心 / 基础设施**再开点

类似案例（可参考）：
- **Costco**: PNW 起家 → 同心圆扩张到全美
- **CHEWY / Pet Smart**: 美国宠物分销密度
- **In-N-Out**: 加州起家，拒绝跨州（直到 2020s 才小心扩张）
- **Berkshire 旗下 BNSF**: 西部铁路网密度
- **Visa / 美国快递公司**: 双边网络密度

## 反模式（别套用）

- **DIDI / Uber**: 看起来像 local scale，但司机和乘客都可以**短时间内**切换平台，没有持久密度优势。每个城市还是被对手蚕食。
- **DOOR Dash / Grubhub**: 同上。三巨头互相蚕食市场份额 = 没有真正的护城河
- **WeWork / 共享办公**: 物理布点像 Wal-Mart，但**没有客户习惯**（企业租约 1-2 年，没有重复购买黏性）

## 套用到 greenwald-valuation hints

```jsonc
"greenwaldHints": {
  "suggestedValuationMoatType": "scale",
  "confidence": "high",
  "overrideValuationPhase2": true,
  "notes": [
    "Phase 2 应当用 scale + customer captivity 混合叙事，不是纯 cost_advantage",
    "EPV 应基于 cluster 内 ROIC > 20%，对于跨核心区扩张段（电商、海外）打折",
    "Growth value 谨慎：concentric_expansion 已耗尽则增长 g 应接近行业 baseline"
  ]
}
```
