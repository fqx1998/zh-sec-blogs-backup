---
title: 如何 FIRE
author: enoch
blog_name: ENOCH-lyn Blog
blog_url: https://enoch.host/
source_url: https://enoch.host/archives/how-to-fire
published_at: '2026-11-10'
archived_at: '2026-12-29'
category: 99-uncategorized
tags: []
summary: 前言 老实上班，很枯燥吧？ FIRE，全名 Financial Independence, Retire Early，即“财务独立，提前退休” 那么，如何才能 FIRE 呢？ 本文仅介绍一种名为 FIRE 的生活方式，并不鼓励躺平退休，也不构成任何投资建议
  本文包含复杂人名，书名，数学推导等，可选择
license: 版权归原作者所有
content_hash: sha256:9dc4d6eebc33d16ff5ae3e070104df41065810fc8d23b740856b690539d2d605
---

> **原文标题**：如何 FIRE
> **作者 / 博客**：enoch（[ENOCH-lyn Blog](https://enoch.host/)）
> **原文链接**：<https://enoch.host/archives/how-to-fire>
> **发布日期**：2026-11-10 ｜ **归档日期**：2026-12-29
> **版权声明**：本文归档仅用于网络安全技术学习与防原链接失效备份，版权归原作者所有。如原作者不希望被收录，请提交 Issue，我们将第一时间移除。

---

发表于
*2026-11-10*

更新于
*2026-11-
10*

作者
*ENOCH*

*77~99 分钟*
阅读

## 前言

老实上班，很枯燥吧？

FIRE，全名 Financial Independence, Retire Early，即“财务独立，提前退休”

那么，如何才能 FIRE 呢？

> 本文仅介绍一种名为 FIRE 的生活方式，并不鼓励躺平退休，也不构成任何投资建议
>
> 本文包含复杂人名，书名，数学推导等，可选择性忽略
>
> 本文由 AI 主导撰写，并经过人工润色与校对

## 一、FIRE运动

### 1.1 FIRE 的提出

现代 FIRE 运动的思想源头可以追溯至1992年由 Vicki Robin 与华尔街前分析师 Joe Dominguez 合著的经典著作《Your Money or Your Life》（要钱还是要生活）。Joe Dominguez 在31岁时仅凭约7万美元（折合当代购买力约49.1万美元）的储蓄与长期国债利息便实现了终身退休。他们在书中提出了一个核心命题——金钱本质上是用你不可再生的“生命能量”（Life Energy，即有限的寿命与工时）置换而来的凭证

进入21世纪10年代，天体物理学家 Jacob Lund Fisker 于 2010 年出版《Early Retirement Extreme》，随后工程师 Pete Adeney 于2011年创办传奇博客 Mr. Money Mustache，将极简主义生活哲学与低成本指数基金投资（Index Investing）相结合，使 FIRE 从少数人的反消费主义实验演变为席卷全球的量化财务规划运动

### 1.2 五大FIRE流派

说起 FIRE ，或许只能想到老实攒钱这一条路。但是实际上根据目标年支出水平、复利等待期与半退休工作意愿，可以细分为五大流派。假设遵循经典的 4%安全提取法则（即目标资产池为年支出的 25倍，但考虑40年以上超长退休周期时则按 3.5%提取率 / 28.57倍年支出 测算），各流派的量化参数对比如下：

| FIRE流派 | 核心定义与生活方式特征 | 典型年支出基准（美元/人民币折算） | 目标资产池公式（按4% / 3.5%提领率） | 适用人群与核心优劣势 |
| --- | --- | --- | --- | --- |
| Lean FIRE（极简） | 极简主义生活，严格削减非必要消费，仅覆盖基础衣食住行与医疗保障 | $25,000–$40,000（或¥10万–¥18万/年） | $62.5万–$100万（3.5%法则下需$71.4万–$114.3万） | 资金门槛最低、达成最快 但抗突发大额医疗或通胀冲击的容错率较低 |
| Regular / Chubby FIRE（标准） | 维持中产阶级体面生活标准，包含年度旅行、兴趣爱好与家庭常规开支 | $40,000–$80,000（¥20万–¥40万/年） | $100万–$200万（3.5%法则下需$114.3万–$228.6万） | 兼顾生活质量与储蓄可行性 是白领与工程师群体的主流目标 |
| Fat FIRE（富足） | 预算充裕、不妥协消费品质，居住核心城市或享受高端医疗、教育与环球旅行 | $100,000+（¥50万–¥100万+/年） | $250万+（3.5%法则下需$285.7万+） | 容错率极高、具备充足安全边际 但依赖高收入或股权变现，积累周期长 |
| Coast FIRE（滑行） | 前期攒够一笔，此后不再追加，仅靠投资复利在法定退休年龄滚大至目标退休金 期间工作收入只需覆盖当期日常开销（月光即可） | 目标65岁时年支出 $30,000–$100,000 | ​\text{Coast本金} = \frac{\text{目标FIRE资产}}{(1 + r_{\text{real}})^{T - t}} ​r_{\text{real}}：扣除通货膨胀后的实际年化投资收益率 T：退休年龄 t：当前年龄 | 极大缓解中年职业焦虑，30岁左右即可达成 但仍需工作至传统退休年龄以支付日常开销 |
| Barista FIRE（咖啡师） | 辞去高压全职工作，依靠提取资金覆盖大部分开支 同时从事低压力兼职、自由职业或副业补足差额与社保医保 | 年总支出 $50,000其中兼职净收入 $20,000，净资金缺口 $30,000 | ​\text{Barista本金} = \frac{\text{年总支出} - \text{兼职年净收入}}{w} w：安全提取率 | 提前脱离高压职场并保留社交连接 大幅降低前期提领率与序列回报风险 |

当然，这份表格仅供参考，实际上在**某些情况**下年总支出可以更少。而且表格基准是美国国情，而不是中国国情。~~后续会根据中国特色国情进行分析规划~~

## 二、储蓄率

Pete Adeney（Mr. Money Mustache）于2012年发表的经典文章《The Shockingly Simple Math Behind Early Retirement》中提到：决定你还需要工作多少年才能退休的唯一核心变量，不是你的绝对年薪，而是你的税后储蓄率

**数学推导**

为什么说退休时间的核心变量是储蓄率呢？让我们从头进行数学推导，设：

- 税后实际年收入为 ​Y（假设经通胀调整后保持恒定购买力）
- 储蓄率为 ​s \in (0, 1)，则每年新增投资储蓄额为 ​S = s \cdot Y
- 每年实际生活支出为 ​E = (1 - s) \cdot Y
- 投资组合扣除通胀后的实际年化收益率为 ​r
- 退休后的安全提取率为 ​w（例如 ​w = 4\% = 0.04）

根据安全提取率定义，实现财务自由所需的目标资产池 ​P_{\text{target}} 必须满足每年提取额覆盖实际支出 ​E：

​P_{\text{target}} = \frac{E}{w} = \frac{(1 - s) \cdot Y}{w}

假设从零净资产（​P_0 = 0）起步，每年年末投入 ​S = s \cdot Y 并按实际年化收益率 ​r 复利增长，经过 ​N 年后的资产终值 ​P_N 为等比数列求和（年金终值公式）：

​P_N = s \cdot Y \cdot \frac{(1 + r)^N - 1}{r}

令积累资产达到目标退休资产 ​P_N = P_{\text{target}}，即：

​s \cdot Y \cdot \frac{(1 + r)^N - 1}{r} = \frac{(1 - s) \cdot Y}{w}

注意，等式两边的年收入 ​Y 被完全约去了。无论是年薪15万还是年薪150万，只要储蓄率 ​s 保持一致且退休后维持当前消费水平，方程简化为：

​(1 + r)^N - 1 = \frac{1 - s}{s} \cdot \frac{r}{w}

两边取自然对数，即可解出从零资产到财务自由所需的精确年限方程：

​N(s, r, w) = \frac{\ln\left(1 + \frac{1 - s}{s} \cdot \frac{r}{w}\right)}{\ln(1 + r)}

**储蓄率的加速效果**

提高储蓄率 ​s 会产生指数级的加速效果。观察公式中的分子项 ​\frac{1 - s}{s}：当储蓄率从 ​20\% 提高到 ​50\% 时，不仅每年的投资本金 ​s 提升了 2.5倍，同时年支出基准 ​(1 - s) 压缩了 **​37.5\%**，从而大幅降低了退休所需要的年限

以下为基于上述非线性对数方程 ​N(s, r, w) 精确计算的不同储蓄率与收益率假设下的退休年限速查表（基础假设对照 Mr. Money Mustache 经典5%实际回报模型）：

| 税后储蓄率  (​s) | 支出占收入比  (​1-s) | 储蓄与支出比  (​\frac{s}{1-s}) | 经典基准 ​r=5\%, w=4\% | 长周期 ​r=5\%, w=3.5\% | 高权益 ​r=7\%, w=4\% | 解读 |
| --- | --- | --- | --- | --- | --- | --- |
| **10%** | 90% | 0.11x | 51.4 年 | 53.9 年 | 41.7 年 | 22岁工作需干到73岁，传统月光/低储蓄陷阱 |
| **20%** | 80% | 0.25x | 36.7 年 | 39.0 年 | 30.7 年 | 传统理财顾问推荐标准，对应约60岁正常退休 |
| **30%** | 70% | 0.43x | 28.0 年 | 30.1 年 | 24.0 年 | 迈入财务稳健区，可比同龄人提前约10年退休 |
| **40%** | 60% | 0.67x | 21.6 年 | 23.5 年 | 19.0 年 | 约20年职业生涯即可实现完全财务独立 |
| **50%** | 50% | 1.00x | 16.6 年 | 18.2 年 | 15.0 年 | FIRE黄金分水岭：每工作1年即可直接购买1年自由 |
| **60%** | 40% | 1.50x | 12.4 年 | 13.7 年 | 11.4 年 | 35岁前实现财务自由 |
| **70%** | 30% | 2.33x | 8.8 年 | 9.8 年 | 8.3 年 | 不到9年退休 |
| **80%** | 20% | 4.00x | 5.6 年 | 6.3 年 | 5.4 年 | 不到六年退休 |

对比表中最后三行——当储蓄率达到 70%–80% 时，实际投资收益率是 ​5\% 还是 ​7\%，对退休年限的影响仅相差 0.2 至 0.5 年。也就是说，在财富积累的早期与高储蓄率阶段，控制支出、提升储蓄率对财务自由速度的贡献，远远大于追求几个百分点的投资收益

---

## 三、百分之 4 法则

当资产池终于跨过“25倍年支出”门槛时，真正的金融考验才刚刚开始。在刚刚的计算中，安全提取率基准总是取 4% ，这便是经典的 4% 法则

### 3.1 什么是 4% 法则

4% 法则指的是：

1. 首年确定提取基准：在退休第1年，从投资组合中提取初始总资产的 4%（例如100万美元提取4万美元）
2. 次年起仅按通胀调整绝对金额：从第2年起，无论股市暴涨还是暴跌，提取金额都是在上一年提取金额的基础上乘以当年通货膨胀率：

   ​W_t = W_1 \cdot \prod_{k=1}^{t-1} (1 + i_k)

   例如在3%年均通胀下，100万美元组合第1年提取 $40,000，第2年提取 $41,200，第11年提取 $53,757，第30年提取 $94,263

那么，这个 4% 实际上是怎么来的呢？从历史数据来看（注意基准为美国）：

- 在覆盖 1871 年至 1993 年共 123 个 30 年滚动退休周期的完整回测中（60%美股/40%中期美债），平均安全初始提取率其实高达 6.7%，超过一半的历史年份甚至支持 6%以上 的初始提取率
- 但是 1906 年（ 1907 年银行业恐慌前夕）、1929 年（大萧条前夕）以及 1965 – 1969 年（1970 年代恶性滞胀前夕）退休的，则是极少数最惨批次，扣除基金费率后最低安全提取率甚至不到 4%
- 因此，在最新的基准中，资产配置类别从最初的2类（美国大盘股+中期国债）扩展至 7类资产（美国大盘股、中盘股、小盘股、微盘股、国际股票、中期政府债券与国库券，按55%股票/40%债券/5%现金配置），使30年历史最坏情况下的安全提取率提升至 4.7%

### 3.2 照搬 4% 不可行

尽管4%法则在30年传统退休周期中表现优异，但实际上直接照搬4%法则将面临五大严峻挑战：

1. 超长退休周期损耗：原始研究仅针对 30年 退休期（假设65岁退休活到95岁）。由于 FIRE 经常提前十几年甚至几十年退休，那么当退休期拉长至 40年–60年 时，基于市场数据的回测显示，60/40组合的历史最低安全提取率从20年期的 4.9%、30年期的 4.0%，下降至40年期的 3.7% 与50年期的 3.5%。不过好消息是，超过40年后安全提取率呈现渐近收敛趋势，只要能熬过前10–15年的序列风险（下一小节详细介绍），3.5%左右的提取率基本可以实现永续
2. 幸存者偏差：美国股市在20世纪享有了罕见的国运红利。经济学家在2010年对1900年以来 17 个发达国家的历史回测表明，即便事后诸葛亮般选择最优股债配比，也仅有4个国家的30年历史最低安全提取率超过4%，而在德国、日本、法国、意大利、西班牙和比利时，历史最差周期的安全提领率均低于3%；若要求将破产率控制在5%以内，全球发达市场样本下的安全提领率仅为 2.31%
3. 高估值陷阱（CAPE > 20 的条件失败率飙升）：历史上所有4%法则失败的案例，100%发生在退休起点时席勒周期性调整市盈率（Shiller CAPE）高于20倍（即股票盈利收益率低于5%）的时期。在60年退休周期模拟中，4%提取率的无条件历史失败率看似只有 11.62%，但如果限定在 CAPE > 20 时退休，失败率瞬间飙升至 37.0%；若同时处于 CAPE > 20 且标普500处于历史最高点，失败率更是高达 43.2%
4. 基金管理费与税负侵蚀：原始研究假设零基金管理费与零税负。然而另一项研究指出，对于60/40组合，如果每年支付 1% 的基金费率或管理费，1966年最差退休批次的安全提领率将从 4.03% 直接跌至 3.56%

### 3.3 序列回报风险

序列回报风险（Sequence of Returns Risk, SORR）认为，“退休前10年的收益顺序”能决定一个人的生死

**数学证明**

假设没有现金流进出（不存钱也不取钱），初始本金为 ​P_0，经过 ​T 年后的资产终值为：

​P_T = P_0 \cdot \prod_{t=1}^{T} (1 + r_t)

由于实数乘法满足交换律，不管先跌后涨还是先涨后跌，只要这 ​T 年每年的收益率集合 ​\{r_1, r_2, \dots, r_T\} 完全相同，最终资产 ​P_T 必然分毫不差。

然而，一旦进入退休提取期，每年年末需要提取固定购买力的生活费 ​W，递推方程变为非齐次线性差分方程：

​P_t = P_{t-1}(1 + r_t) - W

将其展开至第 ​T 年，得到提领期资产终值的解析表达式：

​P_T = P_0 \prod_{t=1}^{T}(1 + r_t) - W \sum_{k=1}^{T} \left( \prod_{j=k+1}^{T} (1 + r_j) \right)

注意等式右侧的第二项 ​\sum_{k=1}^{T} \left( \prod_{j=k+1}^{T} (1 + r_j) \right)：早期提取的每一笔生活费 ​W（即 ​k=1, 2, 3 时），其后续乘积项包含了几乎整个周期的复利因子。 如果退休最初几年遭遇熊市（​r_1, r_2 < 0），为了维持固定的生活费 ​W，被迫在底部廉价抛售大量股票份额；等到后期牛市来临时（​r_8, r_9, r_{10} > 0），手中剩余的基金份额已经严重缩水，将无法享受后续牛市的复利反弹

**沙盘演练**

为了直观展示这一数学定律的威力，我们构建两个拥有完全相同的10年算术平均收益率与几何年化收益率（CAGR = +1.75%，10年累计总涨幅均为 +18.89%）、但先后顺序完全镜像反转的10年市场路径，初始本金 ​P_0 = 100\text{万元}，每年末固定提取 ​W = 4\text{万元}（4%初始提取率）：

- **路径 A（先牛后熊）**：前5年依次为 ​+25\%, +20\%, +15\%, +12\%, +8\%；后5年依次为 ​-2\%, -5\%, -10\%, -15\%, -20\%
- **路径 B（先熊后牛）**：前5年依次为 ​-20\%, -15\%, -10\%, -5\%, -2\%；后5年依次为 ​+8\%, +12\%, +15\%, +20\%, +25\%

| 退休年份 | 路径A当年收益率 | 路径A年末剩余资产（先牛后熊） | 路径B当年收益率 | 路径B年末剩余资产（先熊后牛） | 两条路径的资产差距（A - B） |
| --- | --- | --- | --- | --- | --- |
| **初始（第0年）** | — | **¥1,000,000** | — | **¥1,000,000** | ¥0 |
| **第1年** | +25.0% | ¥1,210,000 | -20.0% | ¥760,000 | +¥450,000 |
| **第2年** | +20.0% | ¥1,412,000 | -15.0% | ¥606,000 | +¥806,000 |
| **第3年** | +15.0% | ¥1,583,800 | -10.0% | ¥505,400 | +¥1,078,400 |
| **第4年** | +12.0% | ¥1,733,856 | -5.0% | ¥440,130 | +¥1,293,726 |
| **第5年** | +8.0% | **¥1,832,564** | -2.0% | **¥391,327** | +¥1,441,237 |
| **第6年** | -2.0% | ¥1,755,913 | +8.0% | ¥382,634 | +¥1,373,279 |
| **第7年** | -5.0% | ¥1,628,118 | +12.0% | ¥388,550 | +¥1,239,568 |
| **第8年** | -10.0% | ¥1,425,306 | +15.0% | ¥406,832 | +¥1,018,474 |
| **第9年** | -15.0% | ¥1,171,510 | +20.0% | ¥448,198 | +¥723,312 |
| **第10年** | -20.0% | **¥897,208** | +25.0% | **¥520,248** | **+¥376,960** |

我们可以看到，即使10年下来的市场复合增长率一模一样（不取钱的话都会变成 ¥1,188,900），但因为路径 B 在退休前5年先遭遇了熊市，第6年资产一度腰斩至 ¥38.26万，10年后的剩余本金（¥52.02万）比路径 A（¥89.72万）足足少了 ¥37.70万元（差距高达42%）。在真实的1968年10月滞胀退休案例中，尽管该批次退休者在随后30年间获得了高达 10.9% 的名义年化回报，但由于前10年高通胀（年均5.3%）与股市低迷叠加，导致其安全提取率被压在了 4.7%

## 四、现代投资组合理论

既然序列回报风险（SORR）是退休规划的头号杀手，我们该如何通过科学的资产配置，将投资组合的最大回撤和波动率控制在安全阈值内？

### 4.1 马科维茨均值-方差模型与夏普比率

1952年，诺贝尔经济学奖得主 Harry Markowitz 发表《Portfolio Selection》，创立了现代投资组合理论（Modern Portfolio Theory, MPT），证明了“资产配置是投资中唯一的免费午餐”

对于由两个权重分别为 ​w_1, w_2（​w_1 + w_2 = 1）的资产组成的投资组合，其组合期望收益率 ​\mu_p 是线性的加权平均：

​\mu_p = w_1 \mu_1 + w_2 \mu_2

但组合的方差（Variance，​\sigma_p^2）与波动率（Volatility，​\sigma_p）却是高度非线性的，取决于两项资产之间的相关系数 ​\rho_{12} \in [-1, 1]：

​\sigma_p = \sqrt{w_1^2 \sigma_1^2 + w_2^2 \sigma_2^2 + 2 w_1 w_2 \sigma_1 \sigma_2 \rho_{12}}

核心数学推论：只要两类资产的相关系数 ​\rho_{12} < 1（特别是当引入与股票呈低相关性或负相关性的长期国债、黄金时，​\rho_{12} \le 0），组合整体波动率 ​\sigma_p 就会严格小于单一资产波动率的加权平均值

而由另一位诺奖得主 William Sharpe 提出的夏普比率（Sharpe Ratio）：​\text{Sharpe Ratio} = \frac{E(R_p) - R_f}{\sigma_p}，则衡量了每承受一单位波动风险所获取的超额收益

- ​E(R_p)：投资组合预期年化收益率
- ​R_f：无风险利率
- ​\sigma_p：投资组合年化标准差/波动率，衡量投资组合每年收益率偏离平均值的剧烈程度

在 FIRE 提取期，高夏普比率与低最大回撤比单纯追求高年化收益率重要得多，因为更浅的回撤意味着熊市提取时更少的份额损耗

### 4.2 四大资产配置模型对比

在 FIRE 社区与财富管理机构中，有四大历经百年市场牛熊检验的经典资产配置方案。它们分别代表了从“极简指数增长”到“宏观经济风险平价”的不同演进方向：

**博格头三基金组合**

由先锋领航（Vanguard）创始人 John Bogle 的追随者、“博格头之王” Taylor Larimore 在《The Bogleheads' Guide to the Three-Fund Portfolio》中系统提出，仅用三只极低费率的全市场宽基指数基金即可拥抱全球资本主义增长：

- 配置结构（以经典80/20或按年龄配债为例）：64% 本土全市场股票指数（如 VTI） + 16% 国际全市场股票指数（如 VXUS，占股票仓位的20%） + 20%–40% 全市场债券指数（如 BND）
- 自1970年以来，美国80/20三基金组合实现了 6.9% 的实际年化回报率，支持30年期 4.3% 的安全提取率与 3.6% 的永续提取率；但其缺点是在2008年金融危机等极端熊市中，最大回撤高达 -42%，最长水下恢复期接近13年。最适合处于财富积累期或风险承受力较强的投资者

**哈里·布朗永久组合**

由投资顾问 Harry Browne 在1999年著作《Fail-Safe Investing》中提出

他将宏观经济环境划分为四种象限：繁荣、通胀、通缩与衰退，并采用极其优雅的四等分配置：

- 配置结构：25% 股票（应对繁荣） + 25% 超长期国债（应对通缩与利率暴跌） + 25% 黄金（应对恶性通胀与货币贬值） + 25% 短期国债/现金（应对衰退与流动性枯竭）
- 在过去20年、30年及154年长周期中，永久组合分别录得 6.9%、6.8% 和 5.8% 的名义年化回报率；最惊人的是其防守能力——过去50年最大回撤仅为 -16%（发生在2022年股债双杀期），而在2008年全球金融危机中仅下跌 12%–13%（同期传统60/40组合暴跌31%），且自1871年以来任意滚动5年周期均实现正收益

**瑞·达利欧全天候策略**

桥水基金（Bridgewater Associates）创始人 Ray Dalio 于1996年为家族信托创立的风险平价组合，同样基于经济增长（高于/低于预期）与通胀（高于/低于预期）四大宏观矩阵，但考虑到经济繁荣期出现的频率高于恶性通胀期，并利用债券久期平衡股票的高波动率，给出了个人投资者可通过 ETF 复刻的经典配比：

- 配置结构：30% 股票 + 40% 长期国债（20年期以上） + 15% 中期国债（7–10年期） + 7.5% 黄金 + 7.5% 大宗商品（合计15%抗通胀实物资产）
- 历史实证表现：过去20年、30年及154年名义年化回报率分别为 6.7%、7.7% 和 6.3%，自1871年以来滚动3年正收益概率达 96.1%，滚动5年正收益概率达 98.6%；2008年金融危机最大回撤仅 -12%，过去50年最大回撤为 -21%（2022年激进加息周期）

**金蝴蝶组合**

由著名量化回测网站 Portfolio Charts 创始人 Tyler 于2015年提出，被誉为“带有繁荣增长倾斜的现代版永久组合”。为了克服传统永久组合股票仓位过低（仅25%）导致的长期增长受限问题，Tyler 引入了诺奖得主 Fama-French 三因子模型中的小盘价值股（Small-Cap Value）因子溢价，将组合拆分为五个相等的 20% 模块：

- 配置结构：20% 全市场股票指数 + 20% 小盘价值股（合计40%股票） + 20% 长期国债 + 20% 短期国债（合计40%债券） + 20% 黄金
- 历史实证表现：自1970年以来实现了高达 7.0% 的实际年化回报率（扣除通胀后）；在1987年底至2026年8月的近39年实证回测中，名义年化复合增长率（CAGR）高达 8.4%，年化波动率仅为 7.9%，最大回撤控制在 -19.9%，在夏普比率、索提诺比率（Sortino Ratio）和永续安全提领率上均全面超越传统60/40与经典永久组合

**四大经典组合与传统60/40组合核心指标对比表**

| 投资组合名称 | 精确资产配置权重 | 30年名义年化回报（或长期实际CAGR） | 2008–2009金融危机最大回撤 | 2022加息周期最大回撤 | 核心优势与最适配的FIRE阶段 |
| --- | --- | --- | --- | --- | --- |
| 传统 60/40 股债组合 | 60% 大盘股 + 40% 中期国债 | 30年名义 8.5% | -31.0% | -21.0% | 结构简单，牛市弹性好；但遭遇1970年代或2022年“股债双杀”时回撤较大 |
| 博格头三基金组合（80/20） | 64% 本土全市场股 + 16% 国际股 + 20% 全市场债 | 1970+实际CAGR 6.9%（30年SWR 4.3%） | 历史极值 -42.0% | 约 -20%+ | 极低费率、享受全球股权溢价；最适合FIRE财富积累期 |
| 哈里·布朗永久组合 | 25% 股票 + 25% 长债 + 25% 黄金 + 25% 现金/短债 | 30年名义 6.8%（154年名义 5.8%） | -12% 至 -13% | -16.0% | 防守极强、回撤极浅，完美抵御滞胀与衰退；适合极度厌恶波动的提领期 |
| 达利欧全天候组合 | 30% 股票 + 40% 长债 + 15% 中债 + 7.5% 黄金 + 7.5% 商品 | 30年名义 7.7%（154年名义 6.3%） | -12.0% | -21.0% | 宏观四象限风险平价，夏普比率优异；但长债仓位重（55%），对利率飙升敏感 |
| Tyler 金蝴蝶组合 | 20% 全市场股 + 20% 小盘价值股 + 20% 长债 + 20% 短债 + 20% 黄金 | 1987–2026名义 8.4%（1970+实际 7.0%） | 历史最大回撤 -19.9% | 低于20% | 兼具小盘价值因子高成长与永久组合的低波动；最适合FIRE提取期 |

---

## 五、永不破产的动态提取

财务规划专家 Michael Kitces 与 Jim Crider 指出，4%法则最大的问题在于它是一套“盲目的自动驾驶程序”：为了防范历史上仅占不到5%概率的极端滞胀年份（如1966年），它在其余95%的正常年份里迫使退休者过度节俭，导致2/3以上的退休者在30年甚至50年后不仅没花完钱，反而留下了数倍于初始本金的巨额遗产

为了在“100%不破产”与“年轻力壮时充分享受财富”之间取得数学最优解，现代退休金融工程发展出了三大进阶武器：

### 5.1 基于席勒市盈率（Shiller CAPE）的动态提取方程

Karsten Jeske（Early Retirement Now）提出了一套符合贝尔曼最优性原理（Bellman's Principle of Optimality）的估值挂钩动态提取公式：在每一年（或每个月），根据当时的市场估值（Shiller CAPE，即过去10年通胀调整后平均盈利计算的市盈率）动态计算当期提取率：

​WR_t = a + b \cdot \frac{1}{\text{CAPE}_t} = a + b \cdot \text{CAEY}_t

其中：

- ​\text{CAEY}_t = \frac{1}{\text{CAPE}_t} 为周期性调整盈利收益率（Cyclically Adjusted Earnings Yield）
- ​a 为截距项（推荐取 ​1.50\% \sim 1.75\%），​b 为斜率系数（推荐取 ​0.50），并设置提取率上限 ​WR_{\max} = 10\%

让我们看一个真实的数学演练（取 ​a = 1.75\%, b = 0.50，适用60%–80%股票仓位）：

1. 高估值牛市期（如 ​\text{CAPE} = 32.55）：此时 ​\text{CAEY} = 3.07\%，公式给出的资本保值初始提取率为 ​WR = 1.75\% + 0.5 \times 3.07\% = 3.29\%（若允许40年内部分消耗本金，对应提取率约为 ​4.45\%），自动帮你规避在高位过度提取的风险
2. 估值合理期（如 ​\text{CAPE} = 21.0）：此时提取率自动上升至 ​WR = 1.75\% + 0.5 / 21.0 = 4.13\%
3. 遭遇熊市暴跌时的“减震器效应”：假设你的300万美元组合（75%股/25%债）突然遭遇股市暴跌20%、债市下跌10%，总资产瞬间缩水 17.5% 至 247.5万美元。如果是固定比例提取，你的生活费也要被迫削减17.5%；但在 CAPE 动态公式下，由于股价暴跌20%，市场 CAPE 估值也同步从 ​21.0 降至 ​17.6，使得你的允许提取率反向提高，最终计算出的月度可支配生活费仅从 $11,427 微降至 $10,299——资产跌了17.5%，但你的实际生活费只需下调 9.9%。而且由于提取额始终是当前剩余资产的动态百分比，从数学上保证了账户余额永远不可能归零

### 5.2 盖顿-克林格护栏法则（Guyton-Klinger Guardrails）

如果觉得计算 CAPE 略显繁琐，财务规划师 Jonathan Guyton 与教授 William Klinger 在2006年发表的论文《Decision Rules and Maximum Initial Withdrawal Rates》中，提出了一套直观的提取率护栏策略（Guardrails Approach），允许在40年退休周期（至少配置65%股票）中将初始提领率直接提升至 5.2%–5.6%：

- 通胀冻结规则（Withdrawal Rule）：如果上一年投资组合总回报为负且当前提取率高于初始提取率，则当年暂停按通胀上调提取金额（单年通胀上调上限设为6%）
- 资本保全下护栏（Capital Preservation Rule）：当市场下跌导致当前实际提取率（当年提取额 / 当前剩余资产）比初始提领率高出 20% 时（例如初始提领率为 5.0%，当资产缩水使当前提取率触及 6.0% 警戒线时），立即将当年提取金额下调 10%；当牛市上涨使当前实际提取率比初始提取率低 20% 时（例如初始5.0%提领率因资产增值降至 4.0%），立即将当年提领金额上调 10%

### 5.3 现金缓冲垫（Cash Cushion）与股债滑行路径（Rising Equity Glidepath）

为了彻底封印退休前5–10年的序列回报风险（SORR），Early Retirement Now 与主流养老金研究还验证了两大实战技巧：

1. 2–3年现金/短债缓冲池（Bucket Strategy） + 通胀保值债券阶梯（TIPS Ladder）：在股市处于历史高位时，保留相当于2–3年刚性生活费的短期国债或货币基金，熊市年份直接消耗现金池而不必割肉卖股；此外，在高实际利率环境下（例如2026年10月美国5年期至30年期通胀保值国债 TIPS 实际收益率高达 2.36%–3.10%），构建一个30年期 TIPS 债券阶梯即可提供高达 4.87% 的零违约风险、抗通胀确定性现金流
2. 逆向股债滑行路径（Rising Equity Glidepath）：传统观念认为“年纪越大股票比例越低”，但针对超长周期 FIRE 的数学模拟证明，在退休起点采用相对保守的股债比（如60%股/40%债）以平稳度过前10年最危险的序列回报风险窗口，随后在10–15年内逐步将债券置换回股票（滑行至80%–100%股票），特别是在股市明显低于历史高点时执行主动置换，能够显著提高60年周期的最低安全提取率

---

## 六、实操方案

综合上述的数学推导和金融推演，我们可以得出一个普通人实现 FIRE 的大致路径：

1. 第一步：记账并按照公式计算和推演
   - 统计过去12个月的真实税后开支，剥离偶然性大额支出，分别计算出你的刚性生存支出 ​E_{\text{core}}与理想体面支出 ​E_{\text{target}}
   - 若计划在45岁前退休（退休期 ​\ge 40 年），则不能使用简单的25倍（4%）法则，而应当改用 28.5倍（3.5%提领率）至 30倍（3.33%提领率） 作为完全退休的目标本金乘数进行计算
2. 第二步：优先拉升储蓄率
   - 根据非线性对数方程 ​N = \frac{\ln(1 + \frac{1-s}{s} \cdot \frac{r}{w})}{\ln(1+r)}，将储蓄率从 20% 提升至 50%，能直接将退休所需年限从 36.7年 压缩至 16.6年，缩短整整20年
   - 善用地理位置套利（在一线城市或海外高薪地区赚取高收入、未来在二三线宜居城市或低生活成本地区退休）与砍掉低效消费
3. 第三步：先达成 Coast FIRE或 Barista FIRE
   - 不必等到攒够100%的目标退休金才开始享受人生。当你30岁拥有约 15万–25万美元（或100万–150万人民币） 的全球指数资产池时，按5%实际复利计算，这笔钱在60–65岁时将自动滚大至覆盖传统养老所需的规模。此时已实质性达成 Coast FIRE，完全可以从容选择自己真正热爱的工作
4. 第四步：按所处生命周期切换资产配置引擎
   - 财富积累期（距离退休 > 5年）：采用高权益仓位的资产配置组合，例如博格头三基金组合（80%–90% 全球宽基股票指数 + 10%–20% 债券），严控综合基金费率在 0.15% 以下，最大化长期复利增长
   - 退休过渡与提领期（退休前后5–10年）：逐步切换至具备宏观风险平价属性的金蝴蝶组合（40% 大小盘股票 + 40% 长短国债 + 20% 黄金）或达利欧全天候组合，将组合历史最大回撤从 -40% 级别压降至 -15% 至 -20% 以内，从根源上免疫序列回报风险
5. 第五步：执行“CAPE动态估值 + 护栏规则 + 未来养老金折现”提取方案
   - 进入提取期后，每年初使用 ​WR_t = 1.75\% + 0.5 / \text{CAPE}_t 评估当年合理提取率，并结合未来可领取的社保养老金现值进行修正
   - 将日常开支划分为 70% 核心刚需预算 与 30% 弹性旅行/享乐预算——牛市触发繁荣护栏时大方升级旅行体验，熊市触发保全护栏时仅适度收缩弹性支出，从而在确保资产永不枯竭的同时，不辜负生命中最宝贵的健康时光

## 七、国内行情

解锁

## 最后

本文引用内容参考链接如下

- Bengen, W. P. (1994). Determining withdrawal rates using historical data. *Journal of Financial Planning*, 7(4), 171–180. [全文 PDF 链接](https://kyestates.com/wp-content/uploads/2015/02/Bengen1.pdf)
- Cooley, P. L., Hubbard, C. M., & Walz, D. T. (1998). Retirement savings: Choosing a withdrawal rate that is sustainable (The Trinity Study). *AAII Journal*, 20(2), 16–21. [Trinity Study 文献综述](https://en.wikipedia.org/wiki/Trinity_study) / [RBC Wealth Management 实证报告 PDF](https://docs.rbcwealthmanagement.com/us/68276-sustainable-withdrawal-rates-in-retirement.pdf)
- Guyton, J. T., & Klinger, W. J. (2006). Decision rules and maximum initial withdrawal rates. *Journal of Financial Planning*, 19(3), 48–58. [全文 PDF 链接](https://cornerstonewealthadvisors.com/wp-content/uploads/2014/09/08-06_WebsiteArticle.pdf)
- Markowitz, H. (1952). Portfolio selection. *The Journal of Finance*, 7(1), 77–91. [现代投资组合理论学术导读](https://riskhub.org/blogs/harry-markowitz-and-the-birth-of-modern-portfolio-theory) / [均值-方差与有效前沿解析](https://globaladvisors.biz/2025/08/21/term-modern-portfolio-theory-mean-variance-analysis-and-the-efficient-frontier/)
- Pfau, W. D. (2011). Safe savings rates: A new approach to retirement planning over the lifecycle. *Journal of Financial Planning*, 24(5), 44–54 (MPRA Paper No. 29599). [全文 PDF 链接](https://mpra.ub.uni-muenchen.de/29599/2/MPRA_paper_29599.pdf)
- Pfau, W. D. (2011). Can we predict the sustainable withdrawal rate for new retirees? *Journal of Financial Planning*, 24(8), 40–47 (MPRA Paper No. 30877). [全文 PDF 链接](https://mpra.ub.uni-muenchen.de/30877/1/MPRA_paper_30877.pdf)
- Sharpe, W. F. (1966). Mutual fund performance. *The Journal of Business*, 39(1), 119–138. [夏普比率与有效前沿数学推导](https://sesen.ai/blog/modern-portfolio-theory-markowitz-efficient-frontier)
- Adeney, P. [Mr. Money Mustache]. (2012). The shockingly simple math behind early retirement. *Mr. Money Mustache Blog*. [ChooseFI 数学推导解析](https://choosefi.com/article/simple-math-to-retirement) / [模型假设检验](https://medium.com/money-the-simple-way/does-mr-money-mustaches-shocking-simple-math-hold-up-8bdc85871b81)
- Bengen, W. P. (2025). *A Richer Retirement: Supercharging the 4% Rule to Spend More and Enjoy More*. Hoboken, NJ: John Wiley & Sons. [AAII 专访纪要](https://www.aaii.com/journal/article/insights-on-using-the-withdrawal-rule-from-its-creator) / [2026年 4.7% 基准详析](https://www.intentionallivingfp.com/insights/4-percent-rule-safe-withdrawal-rate)
- Browne, H. (1999). *Fail-Safe Investing: Lifelong Financial Security in 30 Minutes*. New York, NY: St. Martin's Press. [Morningstar 永久组合与全天候实证测评](https://www.morningstar.com.au/personal-finance/creating-a-bulletproof-investment-portfolio)
- Larimore, T. (2018). *The Bogleheads' Guide to the Three-Fund Portfolio: How a Simple Portfolio of Three Total Market Index Funds Outperforms Most Investors with Less Risk*. Hoboken, NJ: John Wiley & Sons. [White Coat Investor 专著评述](https://www.whitecoatinvestor.com/bogleheads-three-fund-portfolio/) / [Portfolio Charts 三基金组合历史回测](https://portfoliocharts.com/portfolios/three-fund-portfolio/)
- Robin, V., & Dominguez, J. (1992 / 2018 Revised Ed.). *Your Money or Your Life: 9 Steps to Transforming Your Relationship with Money and Achieving Financial Independence*. New York, NY: Penguin Books. [出版社专著页面](https://www.penguinrandomhouse.com/books/303637/your-money-or-your-life-by-vicki-robin-and-joe-dominguez-foreword-by-mr-money-mustache/) / [FIRE 思想演进史](https://earlyretirementdude.com/blog/fire/history-of-the-fire-movement)
- 8figures Research. (2026). *The Golden Butterfly Portfolio: Allocation, Backtest and Risk (1987–2026)*. [研究报告链接](https://8figures.com/blog/portfolio-allocations/golden-butterfly-portfolio)
- Crider, J. (2026). *The 4% Rule in 2026: Safe Withdrawal Rates and Bengen's 4.7% Update (1871–2026 Robert Shiller Data & TIPS Ladder Analysis)*. Intentional Living FP. [研究报告链接](https://www.intentionallivingfp.com/insights/4-percent-rule-safe-withdrawal-rate)
- FinancialAha & MyFinancialFreedomTracker. (2026). *Lean FIRE vs. Fat FIRE vs. Coast FIRE vs. Barista FIRE: Quantitative Thresholds & Compounding Models*. [五大流派量化拆解](https://www.financialaha.com/articles/lean-fire-vs-fat-fire-vs-coast-fire/) / [Coast FIRE 复利折现测算](https://myfinancialfreedomtracker.com/en/blog/coast-fire-vs-lean-fire) / [Barista FIRE 对比分析](https://getpiefolio.com/blog/coast-fire-vs-barista-fire)
- Gruber, J. (2024). *Creating a bulletproof investment portfolio: 154-Year Backtest of Ray Dalio's All Weather, Harry Browne's Permanent Portfolio, and 60/40*. Morningstar Australia. [研究报告链接](https://www.morningstar.com.au/personal-finance/creating-a-bulletproof-investment-portfolio)
- Jeske, K. [Early Retirement Now]. (2022–2026). *The Ultimate Guide to Safe Withdrawal Rates (Part 1–66) & Dynamic Withdrawal Rates based on the Shiller CAPE (Part 54)*. Early Retirement Now. [SWR 系列总目录](https://earlyretirementnow.com/safe-withdrawal-rate-series/) / [Part 54 CAPE 动态提取率实证](https://earlyretirementnow.com/2022/10/12/dynamic-withdrawal-rates-based-on-the-shiller-cape-swr-series-part-54/)
- plotome. (2026). 《攒多少钱才能不上班？我和Opus 5.5 做了一部46 分钟的关于财务自由和FIRE 的动画》 [视频]. 哔哩哔哩 (Bilibili). [视频链接](https://www.bilibili.com/video/BV1eTHZ6gENk/)
- Pyrford Financial Planning & Thrive Retire. (2026). *Guyton-Klinger Withdrawal Guardrails vs. Risk-Based Guardrails for Retirement Income*. [Guyton-Klinger 护栏解析](https://www.pyrfordfp.com/post/using-the-guyton-klinger-withdrawal-guardrails-for-retirement-income) / [风险护栏与提取率护栏对比](https://www.thriveretire.com/blog/income-planning-retirement-how-risk-based-guardrails-outshine-withdrawal-rate-guardrails)
- Tyler. (2015–2026). *Catching a Golden Butterfly & Golden Butterfly Portfolio Analytics*. Portfolio Charts. [原始论文链接](https://portfoliocharts.com/2015/09/22/catching-a-golden-butterfly/) / [组合回测页面](https://portfoliocharts.com/portfolios/golden-butterfly-portfolio/)
- 全国人民代表大会常务委员会 / 国务院. (2024–2025). 《全国人民代表大会常务委员会关于实施渐进式延迟法定退休年龄的决定》及《国务院关于渐进式延迟法定退休年龄的办法》. [财联社政策全文](https://www.cls.cn/detail/1798592) / [济南市人力资源和社会保障局政策解读](https://jnhrss.jinan.gov.cn/col126021/art/2025/art_126021_4812879.html)
- 国家医疗保障局、财政部等七部门 / 人社通. (2024–2026). 《关于做好灵活就业人员参加基本医疗保险有关工作的通知》及职工医保退休累计缴费年限规定. [湖北省人民政府官网转发通知](https://www.hubei.gov.cn/zhuanti/2019/2019rsfw/202609/t20260921_6019592.shtml) / [职工医保与城乡居民医保缴费年限对比](https://m12333.cn/qa/pmdiu.html)
- 中国人民银行调查统计司 / 清华大学五道口金融学院. (2020–2026). 《中国城镇居民家庭资产负债情况调查报告》与家庭财富配置迁徙研究. [人民网《中国经济周刊》报道](https://paper.people.com.cn/zgjjzk/html/2020-05/15/content_1987791.htm) / [清华大学五道口金融学院研究报告 PDF](https://www.pbcsf.tsinghua.edu.cn/__local/E/74/DC/62B8B2ADA23E457378C22C60A75_DAC29C1C_58DCA.pdf) / [新浪财经 2026 家庭资产配置重构分析](https://k.sina.com.cn/article_5953190046_162d6789e06703waxy.html?from=finance)
- 中证指数有限公司 / MacroMicro 财经M平方 / 21世纪经济报道. (2026). 中国10年期国债收益率曲线、中证红利指数（000922）股息率溢价及宽基 ETF（沪深300 / 中证A500）运作费率统计. [MacroMicro 中国10年期国债收益率数据](https://sc.macromicro.me/charts/17489/china-10-year-government-bond-yield-and-ppi) / [21财经中证红利股息率溢价报道](https://m.21jingji.com/article/20261109/herald/54a8798b612c601acf849667df14c4d7.html) / [宽基ETF 0.15%管理费+0.05%托管费结构解析](https://www.163.com/dy/article/LAFOBPMS0519BKFH.html)

[文章](/categories/article)

许可协议:
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

分享

### 相关文章

[11月 10, 2026

#### 如何 FIRE

前言 老实上班，很枯燥吧？ FIRE，全名 Financial Independence, Retire Early，即“财务独立，提前退休” 那么，如何才能 FIRE 呢？ 本文仅介绍一种名为 FIRE 的生活方式，并不鼓励躺平退休，也不构成任何投资建议 本文包含复杂人名，书名，数学推导等，可选择](/archives/how-to-fire)

[10月 31, 2026

#### 如何让DSH “自进化”

前言 用过 DeepSeek Harness 的都知道，刚安装好的 dsh 并不好用 AI 会有选择性的写文档，有些记录下来但是有些重要的反而没有及时记录下来。这就导致了，记忆一旦压缩，AI 就会变“蠢” AI 会写一堆临时文件，放在工作区的根目录下，导致很难维护，自己也不一定清楚哪些是真的临时文件](/archives/better-ai)

[4月 17, 2026

#### 记第二届腾讯云智能渗透挑战赛

前言 最近打了第二届腾讯云智能渗透挑战赛 我们写的agent第一天非常猛，最强的时候冲到了第四，第一天结束后是第五 可惜设计时没怎么考虑多点渗透和域渗透，因此后面几天较为乏力，最终只拿到了第19名的名次 开源链接如下，仅保留了核心部分，删除了比赛定制功能（比赛API等） ENOCH-lyn/tenc](/archives/tencent-pentration)

[下一篇

Redmi AX6000 刷 OpenWrt](/archives/redmi-ax6000)
[上一篇

如何让DSH “自进化”](/archives/better-ai)
