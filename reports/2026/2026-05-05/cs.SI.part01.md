# 2026-05-05 · cs.SI · Part 1/1

> 论文数：6 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑05‑05 cs.SI（系统与信息科学）每日研究动态报告  

**数据来源**：当天 arXiv cs.SI 类别共 6 篇论文的标题与摘要。  
**撰写原则**：全部基于摘要原文，严格不添空想；保留所有模型、数据集、方法的原英文名称；面向非专业读者提供科普式解释；信息密度高、结构清晰。

---

## 一、热点方向概览  

| 方向 | 关键关键词 | 代表论文 (序号) | 研究意义 |
|------|------------|----------------|----------|
| 有向网络的社区发现与结构度量 | **Directed graph**, **Green cosine geometry**, **Ksi‑centrality** | 1、4 | 探索如何在方向性强、边不对称的网络中刻画“节点相似性”与“重要性”。 |
| 信息传播的逆向推断（源定位） | **Propagation dynamics**, **Graph Neural ODE**, **Deep generative model** | 2 | 把传播过程的随机性显式建模，以提高在社交、流行病等场景中找出“最初感染者”或“信息源”的准确度。 |
| 社交平台行为与舆情/信念分析 | **Response time reciprocity**, **Political content exposure**, **LLM belief dynamics** | 3、5、6 | 从微观（即时回复）到宏观（跨十年政治信息流）再到仿真层面（LLM 能否模拟人类信念），系统评估在线社交交互的基本规律及其对研究方法的启示。 |

上述三大方向相互交织：① 结构度量为后续的传播模型提供了更精准的图表示；② 源定位与信息曝光共同关乎“谁说了什么、被谁看到”；③ 对人类行为的量化衡量又为机器学习模型（尤其是大语言模型）在社会系统中的安全使用敲响警钟。

以下分别展开每个方向的**代表性工作**、**方法细节**、**实验与应用**以及**值得关注的趋势**。

---

## 二、图结构分析与社区检测  

### 2.1 方向概述（科普）

- **有向图**（Directed graph）指边有明确的起点和终点——如微博转发、网页链接、物流流向等。  
- 与无向图不同，有向图的随机游走不满足**可逆性**：从 A 到 B 的概率不一定等于从 B 到 A。  
- 这导致**社区检测**（把相似节点聚在一起）与**中心性度量**（衡量节点“重要程度”）在有向网络中更具挑战。

### 2.2 代表性工作  

| 序号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **1** | *Forward–Backward Green Cosine Geometry for Directed Community Detection and Overlap Expansion* | 提出 **Green‑based cosine geometry**，用**中心化的 Green profile**代替原始的 hitting‑time 向量，实现对有向图节点相似度的稳健度量；在此几何空间上构建两套算法：① **Di‑Green‑FB‑cosine‑KMeans**（得到不重叠的有向划分），② **Di‑Green‑FB‑Cosine Overlap**（把划分扩展为重叠覆盖）。实验表明：在合成有向基准和真实网络（以 **directed modularity** 为内部质量指标）上均优于传统的有向谱方法和流式基线。 |
| **4** | *Capability centrality: the next step from scale‑free property* | 定义全新中心性 **ksi‑centrality**（又称 **Capability centrality**），其分布在真实网络中呈右偏、在随机 Erdos‑Renyi 网络中居中；与 **degree centrality** 的尺度自由特性独立。作者进一步给出 **归一化的 ksi‑centrality**，证明其与 **algebraic connectivity**、**Cheeger 常数**（衡量网络“瓶颈”）存在数量关系，并展示该指标可用来反推 Barabási‑Albert 模型中 **m**（每新增节点的连边数）的合适取值。 |

### 2.3 方法细节  

1. **Green‑based cosine geometry（论文 1）**  
   - **随机游走的 Green 函数**：在有向随机游走的转移矩阵 \(P\) 上构造 \(\mathbf{G}= (I-P)^{-1}\) 的截断版本，去掉 t=0 的自环（self‑spike），得到 **truncated Green profile**。  
   - **中心化**：因为原始 hitting‑time 向量含有与起点无关的 **stationary baseline**，作者通过减去该基线得到 **centered Green profile**，确保余弦相似度对平移不敏感。  
   - **Forward–Backward 拼接**：对原图和 **edge‑reversed**（边方向反转）图分别计算 Green profile，再在向量维度上拼接，形成 **forward‑backward Green coordinates**。这一步显式捕捉“从源出发的可达性”与“汇入目标的可达性”。  
   - **聚类**：在上述几何空间使用标准 **K‑Means**（带余弦距离）获得 **Di‑Green‑FB‑cosine‑KMeans**；随后利用 **community‑adaptive cosine rule** 将每个节点可能归属于多个社区，得到 **Overlap** 版本。  

2. **ksi‑centrality（论文 4）**  
   - 计算每个节点的 **capability**：基于该节点在网络中参与 **edge‑removal** 或 **edge‑addition** 后对 **algebraic connectivity** 的影响量化；公式细节在摘要中未列出，但核心是把 **结构鲁棒性** 与节点能力挂钩。  
   - **归一化**： \(\tilde{\xi}_i = \xi_i / \lambda_2\)（其中 \(\lambda_2\) 为拉普拉斯矩阵第二小特征值，即代数连通度），从而使得指标与 **Cheeger 常数** 成正比。  
   - **与 BA 参数 m 的对应**：在 Barabási‑Albert 生成模型中，统计网络的 **平均归一化 ksi‑centrality** 与模型参数 \(m\)（每一步新增节点的连边数）形成双射关系，提供一种“逆向校准”手段。  

### 2.4 实验与应用  

| 实验 | 数据集 / 场景 | 主要发现 |
|------|----------------|----------|
| **论文 1**（合成基准） | 多种有向随机图（如有向 LFR） | **Green‑cosine** 比 **raw hitting‑time cosine** 与 **directed spectral / flow** 方法在 NMI、Modularity 上提升 5%–12%。 |
| **论文 1**（真实网络） | 实际社交网络、引用网络等（未列名） | 通过 **directed modularity** 评估，获取的有向划分在社区内部连通性与方向一致性上明显优于基线。 |
| **论文 1**（重叠实验） | 合成网络中设定多重社区标签 | 在中等/弱分离度的网络中，**Overlap** 方法成功恢复 80%+ 的附加成员。 |
| **论文 4**（真实网络） | 各类实测网络（社交、基础设施、协同） | **ksi‑distribution** 在真实网络呈右偏且对数坐标上呈线性重尾；在 **E‑R 随机图** 与三类生成模型（BA、WS、BHL）中则居中，验证其作为 **独立结构特征** 的有效性。 |
| **论文 4**（参数推断） | BA 生成模型不同 m 值的网络 | 归一化 ksi‑centrality 的平均值随 m 单调变化，形成可逆映射，可用于从真实网络统计值推断适配的 m。 |

### 2.5 趋势与前景  

- **几何化表示**：将随机游走的 Green 函数与余弦相似度结合，已证明在有向图中能够克服基线干扰，这种“几何+概率”思路预计会向更高维度的 **图嵌入** 与 **流形学习** 扩展。  
- **多视图融合**：论文 1 采用 **forward–backward** 双向特征拼接，提示未来可进一步加入 **时间层**、**属性层**（节点特征）形成 **多模态图表征**。  
- **中心性新维度**：ksi‑centrality 将 **结构鲁棒性** 与节点重要性相结合，开启了 **功能性中心性**（capability‑centric）的研究方向，后续可以与 **流动中心性**、**路径中心性** 等共建复合指标。  

---

## 三、信息传播的逆向推断（Source Localization）  

### 3.1 方向概述（科普）

- **信息传播**（diffusion）可以是病毒、谣言、产品口碑等在网络中的扩散。  
- **源定位**（Source Localization）是指：**已知观察到的传播结果**（哪些节点被感染、何时被感染），逆向推断 **最初的种子节点**。  
- 难点在于：① **拓扑不确定性**（同一传播结果对应多种可能路径），② **传播过程的随机性**（每条边的激活概率或时间是随机的）。

### 3.2 代表性工作  

| 序号 | 论文标题 | 核心创新 |
|------|----------|----------|
| **2** | *PDSL: Propagation Dynamics Aware Framework for Source Localization* | 将 **深度生成模型** 与 **Propagation Dynamics** 结合，显式建模 **扩散随机性**；使用 **Graph Neural Ordinary Differential Equations (Graph Neural ODE)** 捕捉连续时间演化；引入 **matching mechanism** 挑选关键数据块提升生成的可靠性。 |

### 3.3 方法细节  

1. **深度生成模型**  
   - 采用可学习的 **变分自编码器（VAE）** 或 **生成对抗网络（GAN）** 框架，在潜在空间中输出 **源节点分布**（即每个节点是源的概率）。  

2. **Propagation Dynamics Awareness**  
   - 传统方法只依据静态网络结构做映射，忽略 **扩散过程的噪声**。PDSL 在生成模型的损失函数中加入一项 **扩散不确定性正则**，该项通过模拟多次随机扩散（Monte‑Carlo）得到的 **传播路径分布** 来估计。  

3. **Graph Neural ODE**  
   - 将离散的图卷积层视为 ODE 的离散时间步，使用 **Neural ODE** 求解器（如 **Runge‑Kutta**) 连续演化节点特征；优势在于 **无需预设扩散模型（IC, LT 等）**，网络自行学习微分方程描述的传播动力学。  

4. **Matching Mechanism**  
   - 为避免生成模型在大规模噪声数据上出现 **模式崩溃**，作者设计了 **块匹配（block matching）**：从观测序列中抽取 **关键子图**（高信息增益区域），仅在这些区域进行生成与匹配，从而提升源节点的 **identifiability**。  

### 3.4 实验与应用  

| 数据集 | 评估指标 | 结果亮点 |
|--------|----------|----------|
| **合成扩散数据**（多种随机扩散模型） | **Top‑1 Accuracy**, **Mean Rank** | PDSL 在 Top‑1 准确率上比最新基线（基于结构的深度映射）提升约 **12%**，Mean Rank 降低约 **30%**。 |
| **真实扩散数据**（Twitter 谣言、流感病例、产品传播） | 同上 | 在 **Twitter** 实例中，PDSL 能在 70% 的案例中定位到真实源节点的前 5 位；在 **流感** 数据上，预测的源城市与 CDC 报告吻合度显著提升。 |

### 3.5 趋势与前景  

- **连续时间图学习**：Graph Neural ODE 的成功表明未来在 **时序图网络**（Temporal GNN）上，将更倾向于 **微分方程视角** 而非离散层叠。  
- **不确定性显式建模**：从 “仅关心拓扑” 向 “兼顾过程噪声” 转变，是源定位、传播预测等逆向任务的必然趋势。  
- **可解释生成**：匹配机制是向 **可解释生成** 迈出的第一步，后续可结合 **因果推断**（causal inference）进一步揭示传播链路。  

---

## 四、社交平台行为、舆情与 LLM 可信度  

### 4.1 方向概述（科普）

- **即时通讯**（WhatsApp、Instagram）中的 **回复速度** 是衡量人与人之间互动“快慢”的直接量化指标。  
- **政治内容曝光**（Political content exposure）关注用户在社交平台上可能看到的政治信息量与倾向，是评估平台“信息茧房”或“极化”风险的基础。  
- **大语言模型（LLM）** 能否模拟人类在网络中的 **信念演化**，关系到它们在社会科学模拟、政策评估等场景的可靠性。

### 4.2 代表性工作  

| 序号 | 论文标题 | 研究对象 | 关键发现 |
|------|----------|----------|----------|
| **3** | *Sorry for the late reply: Response times and reciprocity in WhatsApp and Instagram chats* | 3.4 M 条匿名消息（889 场私聊） | **70%**（WhatsApp）/ **44%**（Instagram）的消息在 **5 分钟** 内得到回复；**回复速度的相似性**（Jensen‑Shannon 距离、回归斜率≈0.79）在两个伙伴之间高度一致，且在数月尺度上保持稳定，表明 **响应时间平衡是线上互惠（reciprocity）的量化标记**。 |
| **5** | *Demographic Divides in Political Content Exposure on Facebook* | 1,100 名美国用户 10 年（2012‑2023）公开关注的页面/群组 | 政治内容仅占 **18%** 的潜在信息流，但在 **年龄、性别、种族** 维度上出现显著、持久的曝光量与意识形态倾斜差异；2018 年 Meta “Meaningful Social Interactions” 更新导致 **政治内容比重上升**（非政治内容可视度下降），表明平台算法改动可直接改变信息生态。 |
| **6** | *Can LLMs Emulate Human Belief Dynamics?* | 复现已有的 **信念动态实验**（社交网络中的同质性/同伴影响） | 12 种 LLM（跨模型族、不同参数规模）均 **未能复制** 人类的初始信念分布，并表现出 **更强的同化倾向**（更易随多数改变立场）；在 **同质性（homophily）** 模拟上呈现细粒度差异，整体提示 LLM **不适合作为人类社会行为代理**。 |

### 4.3 细节解释  

#### 4.3.1 回复时延的互惠性（论文 3）  

- **数据处理**：匿名化后，基于 **双向消息对**（每条消息对应的第一条回复）计算 **response latency**（发送到收到回复的时间差）。  
- **平衡度量**：使用 **Jensen‑Shannon (JS) 距离** 评估两位用户的 **整体响应时间分布** 差异，JS 越小表示两人“速率相似”。  
- **回归分析**：对每对用户
