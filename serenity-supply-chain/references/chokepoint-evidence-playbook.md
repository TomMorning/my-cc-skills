# Chokepoint 不可替代性 — 证据查找 playbook

> 用途：把"标 unverified"从消极的【没查到】变成积极的【查证过这 5 类源仍没有】。
> v0.2 实跑教训：chokepoint 的不可替代性在公开搜索下大面积只能 unverified——这是蒸馏天花板。
> 本 playbook 不消除天花板，但**最大化 verified 命中率**，并把"查到什么程度"标准化。
> 5 类证据维度 **一一对应** SKILL.md 里 `why_bottleneck` 的 5 种类型。

---

## 5 类证据维度（按 why_bottleneck 类型组织）

### 1. 独家供应 / 集中度 — "全球几家能做？份额多少？"
- **查**：该节点供应商数量、CR3/CR5 份额、是否单一来源
- **来源**（强→弱）：
  - 一手：10-K *Item 1 Business*（公司自述份额/竞争格局）、反垄断/并购审查文件、行业协会统计
  - 二手硬：行业研究机构份额报告（半导体 TrendForce/Yole/Gartner/IDC；矿产 USGS/Roskill；通用 S&P/行业蓝皮书）
  - 二手软：新闻转述的"唯一/最大供应商"——**单条只算 partial**
- **能到 verified**：份额数字有≥2 独立源 或 1 个一手文件

### 2. 产能扩不上来 — "别人能快速扩产填平短缺吗？"
- **查**：lead-time、在建产能、capex 公告、关键设备订单（扩产受设备瓶颈制约时）
- **来源**：公司 earnings call/capex 指引、扩产新闻、设备厂订单 backlog、行业 lead-time 报道
- **关键反问**：短缺是**结构性**（扩产周期>2 年、受上游设备卡）还是**周期性**（资本一进就能填）？→ 周期性的瓶颈护城河弱，conviction 要降
- **能到 verified**：有具体扩产时间线/lead-time 数字来源

### 3. 工艺壁垒 / 切换成本 — "客户能换供应商吗？换要多久？"
- **查**：认证/qualification 周期、设计导入(design-win)锁定、客户供应商集中度披露
- **来源**：10-K *Item 1*（qualification cycle 描述）、客户 10-K 的 supplier concentration、行业标准/认证文件
- **能到 verified**：有明确认证周期（如"汽车级认证 18-24 月"）或 design-win 锁定证据

### 4. 地缘 / 政策管制 — "被出口管制 / 单一国家供给卡住吗？"（政策驱动主题的核心）
- **查**：出口管制清单、关键矿产/物项清单、进口依赖度、单一来源合同
- **来源**（**这类一手源最硬、最易 verified**）：
  - 美国 BIS Entity List / 商务部出口管制规则(EAR)、US Critical Minerals List、国防部 DPAS/单一来源合同公告
  - 中国商务部出口许可公告
  - USGS Mineral Commodity Summaries 的**进口依赖度%**（如"美国 X 矿 100% 依赖进口"）
- **能到 verified**：政策文件/政府统计是公开一手证据，**这类瓶颈通常能给到 verified**——这正是政策驱动主题（稀土/国防）比纯技术主题更易拿证据的原因

### 5. 专利 / IP 锁定 — "被专利组合卡住吗？"
- **查**：核心专利持有、专利诉讼、licensing 条款
- **来源**：专利库检索、诉讼新闻、公司 IP 披露
- **能到 verified**：有具体专利号/诉讼/独占 licensing 证据；多数情况只到 partial

---

## 判定规则（机械执行）
- **verified** = 至少一个维度有【一手文件】(10-K / 政策公告 / USGS / 专利库) **或** 【≥2 个独立二手源交叉确认】
- **partial** = 只有单一二手 snippet / 单次转述，方向对但量级未确认
- **unverified** = 只有叙事/逻辑推断，5 类源都查过仍无来源 → **触发 SKILL.md 降级铁律**（最高只进 speculative / hold）

> 诚实纪律：标 unverified 不是失败，是诚实。一个"查证过 5 类源、确属 unverified"的瓶颈，比一个"听起来很硬但没证据"的 verified 断言可信得多。

---

## 跨领域示例（证明方法可迁移，不只适用半导体）
| 主题 | 典型 chokepoint | 哪类证据最硬 | 通常可达 |
|---|---|---|---|
| 半导体/CPO | EUV 光刻、InP 衬底 | #1 份额(ASML~独家) + #2 lead-time | verified(份额) / partial(独占性) |
| 稀土/关键矿产 | 分离提纯产能、磁材 | #4 USGS 进口依赖% + 出口管制 | **verified**(政策一手源) |
| 国防/航天 | 固体火箭发动机、特种合金 | #4 单一来源合同 + #1 国会报告 | verified(DoD 公告) |
| 能源/LNG | 液化产能、出口码头 | #2 在建产能时间线 + #4 出口许可(DOE) | verified(项目/许可公开) |

→ 启示：**政策/地缘驱动的瓶颈（#4）比纯技术壁垒（#3/#5）更容易拿到 verified 证据**。技术主题诚实接受较高 unverified 比例，靠降级铁律控仓。

---

## 附：变现模式（monetization）怎么查
v0.5 起 chokepoint 要判变现模式，v0.6 扩到 6 枚举 `toll_fixed_fee | merchant_spread | proprietary_rent | cost_plus | fixed_price_self_bear | hybrid`——**"是不是瓶颈"和"瓶颈 owner 能不能赚到钱"是两件事**（实测 LNG：Cheniere 收固定 tolling 费、对价差免疫 → toll；Venture Global 自担价差套利 → merchant，过剩期利润蒸发且深陷长协仲裁。两者卡同一 verified 液化瓶颈，风险结构相反）。

查这几处定性：
- **10-K / earnings call 的收入结构**：是"固定费/take-or-pay/长协 tolling"（→ toll）还是"赚买卖价差/现货敞口"（→ merchant）？
- **合同久期与对手方**：长协锁定比例高、对价差不敏感 → toll；现货占比高、靠价差 → merchant。
- **仲裁/诉讼信号**：merchant 模式常因"谁吃到价差"与长协对手方打仲裁（如 VG vs BP/Repsol）——出现这类诉讼是 merchant 的强标志。
- **判定影响（接 SKILL.md 估值铁律）**：`merchant_spread` + 价差处多年低位 / 主题进过剩期 → **最高只进 speculative**，即便瓶颈 verified。`toll_fixed_fee` 才是抗周期的 anchor 候选。

---

## 附：买方权力（buyer_power）怎么查（v0.7）
判 `fragmented | oligopsony | monopsony`——**"是不是瓶颈"和"瓶颈租金归谁"是两件事**。同一个 verified 垄断，买方分散则卖方收租，买方是政府则租金被收走。

查这几处：
- **终端买方是谁、几家**：顺供应链往下游问到底——谁最终掏钱？千家分散(fragmented) / 少数大星座或大厂(oligopsony) / 单一政府(monopsony)。
- **合同形态**：cost-plus / FFP / 强制 second-source / 政府可砍项目 = monopsony 强信号(政府用非价格手段抽租)。
- **⚠️ oligopsony 别机械降级（v0.7 关键修订）**：集中买方 ≠ 能压价。再问一句 **"这个瓶颈卖完了没有 / 买方能不能换供应商？"**——供给是更紧瓶颈 + 买方需求绝望(AI capex/抢产能) → 卖方反而抬价(实测味之素 ABF 涨 30%、GEV 新单溢价、ETN 25% record margin)；只有供给宽松/可多源时 oligopsony 才压价。
- **判定影响（接 SKILL.md buyer_power 交集）**：monopsony → verified 也封顶 hold/midstream；oligopsony 看供给松紧决定降不降；fragmented 不修正。

## 附：可投性（investability）怎么查（v0.7，第三道门）
判 `investable | proxy_only | not_investable_us`——**瓶颈再真再能变现，买不到干净暴露就拿不到 alpha**。

查这几处：
- **最纯玩家在哪上市**：本土股(日/台/韩/澳) / 未上市/私有/PE 持有 / 被并入大集团稀释 / 有没有美股 ADR？
- **ADR 流动性别只看"存在"**：查日均成交——非保荐 OTC ADR 常枯竭(实测 Resonac SHWDY ~19 股/日 = 实质不可买)；"名义可投" ≠ "实操买得动"。
- **代理纯度**：美股能买到的是不是该瓶颈**本体**？还是只占其营收一小块的稀释代理、或只是相关设备/耗材(非材料本体)？
- **判定影响（接 SKILL.md 可投性铁律）**：not_investable_us → 列 watchlist 标海外 ticker、篮子不给 buy；proxy_only/邻接代理 → 封顶 hold 并注明纯度不足；只有 investable 纯标的才不修正。诚实写出"理论最佳标的 vs 可投代理"的差距。
