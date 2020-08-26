# 2020-08-19 · cs.SI · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑08‑19 cs.SI（Social and Information Networks）每日研究动态报告**  

---

## 一、热点方向概览  

1. **疫情时代的网络传播与信息治理**  
   - 传统流行病模型（SIR）与图结构相结合，探索“隔离”本身的免疫效应。  
   - 疫情期间社交平台（Twitter）信息流的规模、参与主体与舆论走向。  
   - 针对高度争议的医学话题（氯喹/羟氯喹）构建公开的 **stance** 标注数据集，支撑后续舆情分析与自动立场检测。  

2. **多层（Multiplex）/异构网络的关联建模**  
   - 在同一组节点上同时存在多种关系（亲友、同事、签名等）时，如何从高阶结构中提炼预测规则。  
   - 通过网络层次化的协同模式识别，揭露选举期间的“协同行为”。  

3. **图神经网络（GNN）在异常检测与位置感知中的进阶**  
   - 传统 GNN 只关注局部邻居，难以捕捉节点的全局位置或对“伪装”欺骗的鲁棒性；  
   - 新提出的 **CARE‑GNN**、**GraphReach**、以及基于图的 **Opinion Spam** 检测框架，分别从邻居选择、全局可达性以及信誉评估三个维度提升检测效果。  

4. **社交媒体中的宗教表达**  
   - 通过大规模抓取的阿拉伯语推文，量化信徒在网络空间的经文分享行为及其背后的宗教仪式功能。  

---

## 二、代表性工作与详细解读  

### 2.1 疫情与信息治理（3 篇）

| 论文 | 研究目标 | 方法亮点 | 实验/数据 | 主要贡献 |
|------|----------|----------|-----------|----------|
| **[1] Quarantines as a Targeted Immunization Strategy** | 探讨在 **SIR** 疫情模型的图网络上，**隔离**（quarantine）能否充当针对性免疫手段。 | - 证明在 **幂律（power‑law）** 人际网络中，随机免疫几乎失效；<br>- 通过理论分析展示在恰当时机实施隔离，使高阶节点（度数大的节点）更易进入 **Removed** 状态，从而实现“目标免疫”。<br>- 提出 **开闭策略（opening‑closing strategy）**：在感染人数最少的前提下，逐步“关闭”高风险节点，再“打开”网络，使整体免疫度达到 **herd immunity** 而无需疫苗。 | - 合成随机网络、真实社交网络（如 **Facebook**、**Twitter** 关注图）上的 **SIR** 仿真。<br>- 对比随机免疫、度数免疫、本文策略的感染曲线与最终免疫比例。 | 首个在 **无疫苗前提** 下，利用动态隔离实现全网免疫的可操作模型；提供了在 **COVID‑19** 期间公共卫生政策设计的理论依据。 |
| **[3] Experts and authorities receive disproportionate attention on Twitter during the COVID‑19 crisis** | 定量刻画 **COVID‑19** 高峰期（2020‑03/04）Twitter 内容与互动的演变。 | - 收集 2020‑01~05 月的全平台推文，按主题（医疗、科学、政府、宗教、体育等）分类。<br>- 统计 **tweet 体量、转发（retweet）与点赞（like）** 两类交互指标的时间序列趋势。 | - 约 **2.5 亿** 条公开推文（包含约 5 百万疫情相关推文）。<br>- 通过关键词匹配与 Twitter API 标签划分主题。 | 发现 **健康、科学、政府** 账号的互动激增，说明危机期间公众倾向于信赖专业与官方信息源；为后续 **“信息疫情（infodemic）”治理** 提供经验数据。 |
| **[9] A Stance Data Set on Polarized Conversations on Twitter about the Efficacy of Hydroxychloroquine as a Treatment for COVID‑19** | 构建首个 **COVID‑19** 语境下的 **立场（stance）标注数据集**，聚焦 **氯喹/羟氯喹** 争议。 | - 手动标注 14 000 条推文为 **支持、反对、未表态** 三类。<br>- 公开数据集 **COVID‑CQ**（GitHub），并提供标注指南。 | - 采集期间（2020‑02~04）涉及 **#hydroxychloroquine**、**#chloroquine** 的公共推文。 | 为 **stance detection**、舆情演化、政策冲击效应分析提供了高质量基准；填补了疫情期间 **医学争议** 社交媒体研究的资源空白。 |

**共同点**：三篇均围绕 **COVID‑19** 在网络层面的传播与响应，分别从 **宏观免疫模型**、**信息扩散行为** 与 **微观立场标注** 三个层次展开，形成了从 **“疾病本体” → “信息流” → “公众立场”** 的完整链条。  

**差异与亮点**：  
- **[1]** 侧重 **网络结构** 与 **流行病学** 的交叉，提供明确的 **策略性隔离** 方案；  
- **[3]** 关注 **平台交互动力学**，凸显 **专家/官方** 在危机舆情中的中心地位；  
- **[9]** 贡献 **标注资源**，为机器学习模型（如 BERT‑based stance classifiers）提供训练基准。

---

### 2.2 多层/异构网络的关联建模（2 篇）

| 论文 | 研究目标 | 方法亮点 | 实验/数据 | 主要贡献 |
|------|----------|----------|-----------|----------|
| **[2] Multiplex Graph Association Rules for Link Prediction** | 在 **multiplex**（多层）网络中预测 **“哪类新连边会出现”**。 | - 通过 **multiplex graph mining** 挖掘 **频繁模式**，进而生成 **graph association rules**。<br>- 将规则应用于未观察到的边，计数出现次数来得出 **link likelihood**。<br>- 支持 **新节点到达（new node arrivals）**、**四节点以上高阶结构** 与 **内存高效** 三大新特性。 | - 合成多层网络以及真实 **signed multiplex** 社交网络（例如 **Epinions**、**Slashdot**）。<br>- 与 **基线模型**（如传统邻居相似度、DeepWalk）比较，在 **AUC、Precision@K** 上接近 **理想 ensemble**。 | 首个将 **关联规则** 融入 **multiplex link prediction** 的框架，为多关系网络的演化预测提供可解释且高效的工具。 |
| **[4] Coordinated Behavior on Social Media in 2019 UK General Election** | 检测并量化 **社交媒体** 中的 **协同行为**（coordination），超越传统的二元（coordinated / uncoordinated）划分。 | - 提出 **网络‑based 框架**：将用户行为序列映射为 **行为图**，利用 **社区检测** 与 **协同度量** 估计不同社区的 **coordination intensity**。<br>- 能辨识 **多种协同模式**（如同步转发、内容重复、时间同步等），并对每种模式给出 **量化指标**。 | - 采集 **2019 年英国大选** 期间的 Twitter 数据（约 1.2 亿条推文）。<br>- 框架成功定位多支政治阵营内部的协同网络，包括**假账户**与**有组织的宣传**。 | 为 **信息操纵** 研究提供细粒度、可聚类的 **协同行为度量**；对监测选举干预、假新闻扩散有直接应用价值。 |

**共性**：两篇均突破 **单层网络** 限制，关注 **多维关系** 中的 **结构/行为模式**。**[2]** 侧重 **静态结构**（关联规则）用于 **链路出现概率** 预测；**[4]** 则关注 **动态行为**（时间同步）以刻画 **协同操作**。两者都强调 **可解释性**（规则/协同度）和 **跨层信息融合**，为复杂社会网络分析提供了新工具箱。

---

### 2.3 图神经网络在异常检测与位置感知的进阶（3 篇）

| 论文 | 任务 | 创新模块 | 关键技术 | 实验/数据 | 结果亮点 |
|------|------|----------|----------|-----------|----------|
| **[6] A Robust Opinion Spam Detection Method Against Malicious Attackers in Social Media** | 检测 **评论/评价** 中的 **spam opinion**，兼顾 **攻击者的对抗策略**。 | - **三层信任模型**：分别估计 **review honesty**、**reviewer trust**、**product reliability**。<br>- 引入 **潜在欺骗场景**（spam attack）进行 **鲁棒性评估**。 | - 基于 **图结构**（review–reviewer–product 三部图）构建 **迭代传播** 公式，类似 **信任传播（trust propagation）**。 | - 使用 **Amazon**、**Yelp** 等公开评论数据集，模拟 **spam attack**（攻击者制造大量伪评论）。 | 在 **F1、AUC** 上显著优于传统 **SpEagle、HUB** 等图模型，展现对 **恶意攻击** 的抵抗能力。 |
| **[7] Enhancing Graph Neural Network‑based Fraud Detectors against Camouflaged Fraudsters** | 通过 **GNN** 检测 **金融/平台欺诈**，突破欺诈者的 **伪装（camouflage）** 手段。 | - **标签感知相似度（label‑aware similarity）**：挑选对当前节点信息有区分度的邻居。<br>- **强化学习（RL）** 代理：学习 **最优邻居数量**（dynamic neighbor selection）。<br>- 三模块融合，实现对 **特征伪装** 与 **关系伪装** 的双重防御。 | - 在 **CARE‑GNN** 中，使用 **policy network**（RL）输出邻居采样阈值；采用 **多关系图**（用户‑交易‑设备等）。 | - 两个真实金融欺诈数据集：**Alibaba** 交易网络、**PayPal** 账户网络。 | 与 **GCN、GAT、RGCN** 等最先进 GNN 比，**Recall** 提升约 **10%**，且对 **遮蔽攻击** 更稳健。 |
| **[8] GraphReach: Position‑Aware Graph Neural Network using Reachability Estimations** | 改善 GNN 对 **全局位置信息** 的感知，提升在 **需要位置区分** 的任务上的表现。 | - **Anchor‑based 可达性估计**：选取一组 **anchor nodes**，对每个节点计算到各 anchor 的可达概率（reachability）。<br>- **贪心 (1‑1/e) 近似** 选取使 **可达性分布** 最大化的 anchors（证明 NP‑hard）。 | - 将 **reachability 向量** 与传统邻居聚合相结合，形成 **位置感知的节点表征**。 | - **Cora**, **PubMed**, **OGBN‑Arxiv** 等节点分类基准；以及 **adversarial attack** 场景。 | 相比 **GCN、GraphSAGE、JK‑Net**，在 **节点分类准确率** 上提升 **最高 40%**，且对 **对抗扰动** 更具鲁棒性。 |

**共通技术脉络**：

1. **图结构是核心**：三篇均把 **用户/产品/交易** 等实体建模为图的节点，利用 **边的属性**（评级、交易关系）进行信息传递。  
2. **针对性防御**：  
   - **[6]** 通过三层信任分解防止 **攻击者集中投放**；  
   - **[7]** 用 **RL** 动态挑选 “可信” 邻居，抵消 **特征/关系伪装**；  
   - **[8]** 引入 **全局可达性**，让模型不被局部扰动（如邻居修改）轻易欺骗。  
3. **实验严谨**：均在 **公开真实业务数据**（Amazon、Alibaba、PayPal、学术图）上进行对比，并提供 **开源实现**（链接已在论文中给出），提升了 **可复现性**。  

---

### 2.4 社交媒体中的宗教表达（单篇）

| 论文 | 研究目标 | 数据规模 | 主要发现 | 社会意义 |
|------|----------|----------|----------|----------|
| **[5] Holy Tweets: Exploring the Sharing of Quran on Twitter** | 通过 **混合方法**（定量+访谈）解析 **阿拉伯语 Twitter** 上的 **古兰经经文分享** 行为。 | - 2.6 百万条包含 **Quran verses** 的推文。<br>- 线上问卷收集 **200+** 阿拉伯穆斯林用户的动机与使用感受。 | - 分享经文主要围绕 **来世、真主慈悲、伊斯兰法（sharia）** 等主题；<br>- 用户将分享视为 **“善行（doing good deeds）”**、**“慈善（charity）”**、**“纪念（memorial）」** 等宗教仪
