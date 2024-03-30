# 2024-03-26 · cs.IR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑26 cs.IR 每日研究动态报告**  
（共 17 篇论文，按研究主题聚类、核心贡献、方法亮点及可能的行业影响进行全面梳理）

---

## 一、热点主题概览

| 主题 | 包含论文 | 研究趋势 |
|------|----------|----------|
| **1. 人机偏见与搜索行为** | [1] | 探索用户认知偏见与算法偏见在争议话题搜索中的交互作用，强调“偏见感知”模型与人本化纠偏的需求。 |
| **2. 检索排序与多样化** | [5]、[8]、[14] | 采用强化学习、正‑负样本学习与大模型蒸馏，提升检索结果的多样性与可解释性；同时关注文档集合扩展（PU 学习）和跨语言/跨模型的再排序。 |
| **3. 大语言模型（LLM）在 IR / 推荐中的渗透** | [11]、[14]、[10]（间接） | 将 LLM 的常识、链式思考能力注入协同过滤或再排序流程，出现“LLM‑增强协同过滤”和“LLM‑蒸馏”两种主流路线。 |
| **4. 推荐系统方法的多维创新** | [2]、[3]、[4]、[6]、[7]、[9]、[12]、[13]、[15]、[16] | 从 **多模态‑ID‑无关**、**跨域偏好建模**、**图神经网络去相关/平滑**、**多场景转化率预测**、**混合目标多任务学习**、**噪声解耦**、**复数向量注意力**、**异构交互冷启动**、**法律案例图学习**、**多语言新闻推荐**等十余个细分方向展开。 |
| **5. 社会责任与未来想象** | [17] | 从宏观视角呼吁 IR 研究主动设定社会价值目标，提出跨学科协同的“radical futures”。 |

> **核心趋势**：① **人本化**——从用户偏见、可解释性出发设计模型；② **跨模态/跨语言**——利用文本、图像、法律结构等多源信息；③ **LLM 赋能**——把大模型的世界知识转化为推荐/检索的实际增益；④ **效率与噪声控制**——在大规模序列或多行为场景下通过去相关、去噪、Masking 等手段实现高效推理。

---

## 二、代表性工作详解（按主题分组）

### 1️⃣ 人机偏见与搜索行为  
**[1] Cognitively Biased Users Interacting with Algorithmically Biased Results in Whole‑Session Search on Debated Topics**  
- **研究问题**：在争议性社会议题的搜索中，用户的**确认偏见**（只点符合自己立场的结果）如何与搜索引擎的算法偏见共同影响搜索过程与态度变化。  
- **实验设计**：构建 3 次查询的完整搜索会话，分别在 **不同偏置程度**（正向、负向、无偏）下呈现 SERP；招募 1,321 名众包参与者。  
- **关键发现**  
  1. 态度转变主要发生在**首次查询**。  
  2. 确认偏见与 SERP 呈现方式共同决定**点击数量、点击深度**以及**后续查询对已点结果的熟悉度**。  
  3. 偏置位置（页面上方/下方）对**开放性较低**的用户态度影响更大。  
- **意义**：突破传统“理性用户”模拟，提供**偏见感知用户模型**与**人本化偏差缓解策略**的实证依据，为构建“社会责任型 IR 系统”提供设计指引。

### 2️⃣ 检索排序与多样化  
| 论文 | 任务 | 创新点 | 数据/实验 |
|------|------|--------|-----------|
| **[5] MA4DIV** | **搜索结果多样化（SRD）** | 使用 **多代理强化学习（Multi‑Agent RL）**，把每篇文档视为一个智能体；通过**合作奖励**直接优化 α‑NDCG 等多样性指标；训练效率显著提升。 | TREC 公共数据集 + 大规模工业数据集，效果优于传统贪婪式或近似优化基线。 |
| **[8] Document Set Expansion with Positive‑Unlabelled Learning Using Intractable Density Estimation** | **文档集合扩展（DSE）** | 首次将 **不可估计密度模型**（如能量基模型）嵌入 **PU 学习**，摆脱对正例比例（class prior）的依赖；采用 **transductive** 设置。 | PubMed 与 Covid 数据集实验显示在无先验下仍能有效识别相关文档。 |
| **[14] TWOLAR: a TWO-step LLM‑Augmented distillation method for passage Reranking** | **段落重排序** | 两阶段管线：① 采集 20K 查询 + 四种检索方法得到多样候选集；② 用 **LLM 零-shot 重排序** 生成标签，随后对目标模型进行 **知识蒸馏**。提出新评分策略并通过大规模跨检索来源提升数据多样性。 | 在 TREC‑DL、BEIR 零-shot 基准上匹配或超越拥有 **千倍参数** 的 SOTA 模型。 |

### 3️⃣ 大语言模型的跨域渗透  
- **[11] Large Language Models Enhanced Collaborative Filtering**  
  - **思路**：借鉴 **in‑context learning** 与 **chain‑of‑thought**，将 LLM 的世界知识与推理能力“蒸馏”进传统协同过滤框架（LLM‑CF）。  
  - **技术**：指令调优（instruction‑tuning）保持 LLM 在推荐任务上的 **general‑purpose** 能力不退化；在 **用户‑物品交互** 上加入 LLM 生成的 **语义特征**。  
  - **实验**：在 3 大真实推荐数据集上均显著提升 **基线模型**（如 Matrix Factorization、Neural CF），且在 **推荐准确率** 与 **多样性** 上均有优势。  

- **[10] Retentive Decision Transformer with Adaptive Masking for Reinforcement Learning based Recommendation Systems**  
  - **核心**：把 **RL 推荐** 视作 **序列推断** 任务，使用 **自适应 Masking** 将不同子集的轨迹随机屏蔽，从而训练模型在 **可变长度** 的历史行为上保持推断能力。  
  - **技术**：提出 **多尺度分段保持（multi‑scale segmented retention）**，显著降低 Transformer 的 **时间/显存成本**。  
  - **评估**：在离线数据集与在线仿真环境中均展示出 **计算效率提升 + 推荐质量不降** 的优势。

### 4️⃣ 推荐系统方法的多维创新  

| 编号 | 方向 | 论文标题 | 方法概览 | 关键技术点 | 实验规模/数据 |
|------|------|----------|----------|------------|---------------|
| **2** | **ID‑agnostic 多模态序列推荐** | An Empirical Study of Training ID‑Agnostic Multi‑modal Sequential Recommenders | **MMSR** 框架将 **视觉编码器、文本编码器、模态融合、序列建模** 四大模块标准化，提供 **从零构建** 的完整流程。 | 探讨 **多模态预训练** 对推荐的提效；覆盖 **冷启动** 与 **跨域迁移** 场景。 | 四个真实业务数据集（电商、视频等），表现可匹配/超越现有 SR 方法。 |
| **3** | **跨域推荐（MDRAU）** | Multi‑Domain Recommendation to Attract Users via Domain Preference Modeling | 引入 **DRIP** 框架，使用 **masked domain modeling** 同时学习 **域‑层与项‑层偏好**，统一建模 **seen→unseen** 域映射。 | 解决 “用户在不同服务域的交叉偏好” 与 “大量 unseen 域的组合爆炸”。 | 多平台真实数据实验，显著提升 **未见域的点击率/转化率**。 |
| **4** | **图协同过滤的过相关问题** | AFDGCF: Adaptive Feature De‑correlation Graph Collaborative Filtering | 首次系统性 **量化 Over‑Correlation**（特征维度线性相关）与传统 **Over‑Smoothing** 的联系；提出 **动态特征去相关惩罚**。 | 在四大图协同过滤模型上加入 **Correlation Penalty**，同时抑制两类退化。 | 四公开数据集（Pinterest、WeChat 等），提升 **HR、NDCG**。 |
| **6** | **多类型·多场景 CVR 预测** | Masked Multi‑Domain Network: Multi‑Type and Multi‑Scenario Conversion Rate Prediction with a Single Model | **MMN** 通过 **领域特定参数 + 动态加权损失** 实现 **参数共享（乘积→加和）**；采用 **auto‑masking** 直接接收混合数据。 | 兼顾 **精度、可扩展性、部署便利**；已在 **UC Toutiao** 实时投放。 | 离线 A/B 与在线实验均显示 **提升 4%‑6% CTR**。 |
| **7** | **混合目标多任务学习** | Touch the Core: Exploring Task Dependence Among Hybrid Targets for Recommendation | **HTLNet** 引入 **标签嵌入（label embedding）** 以在离散转化动作与连续核心目标（watch time、revenue）之间传递信息；设计 **梯度调节机制** 防止回归任务压制分类任务。 | 在金融推荐平台的 **线上 A/B** 中实现 **显著提升**。 |
| **9** | **多行为噪声解耦** | END4Rec: Efficient Noise‑Decoupling for Multi‑Behavior Sequential Recommendation | **EBM** 捕获长行为序列；**硬/软去噪模块** 区分不同行为噪声；引入 **对比损失 + 引导训练** 强化有效信号。 | 高效处理 **点击‑加购‑购买** 等长序列，显著降低 **时间复杂度**。 |
| **12** | **复数向量注意力** | EulerFormer: Sequential User Behavior Modeling with Complex Vector Attention | 将 token 转为 **极坐标复数**（Euler 公式），统一建模 **语义差异 + 位置差异**；加入 **可调旋转角度函数** 与 **相位对比学习**。 | 在四大公开序列推荐数据集上验证 **更高精度、计算效率**。 |
| **13** | **异构交互冷启动** | All‑in‑One: Heterogeneous Interaction Modeling for Cold‑Start Rating Prediction | **HIRE** 通过 **Heterogeneous Interaction Module (HIM)** 从观测数据中自动学习重要交互（不依赖预构建异构图），统一处理 **用户‑物品‑社交‑属性** 等多源信息。 | 在三种冷启动设置下显著超越基线；可视化交互权重验证模型解释性。 |
| **15** | **法律案例检索（图学习）** | CaseLink: Inductive Graph Learning for Legal Case Retrieval | 构建 **Global Case Graph** 融合 **语义关系、法律指控关系**；利用 **Case Reference** 通过 **对比学习 + 度正则化** 在 **归纳（inductive）** 场景下提升检索精度。 | 两大法律案例基准均达到 **SOTA**。 |
| **16** | **跨语言新闻推荐** | MIND Your Language: A Multilingual Dataset for Cross‑lingual News Recommendation | 发布 **xMIND**（14 种语言，机器翻译自 MIND），提供 **单语/双语** 消费行为；系统评测 **Zero‑Shot 与 Few‑Shot** 跨语言迁移表现。 | 结果表明 **现有 NNR** 在 ZS‑XLT 下性能下降明显，少量目标语言数据提升有限。 |

---

## 三、创新方法的技术细节（精选）

1. **自适应特征去相关（AFDGCF）**  
   - 通过 **相关性惩罚项**（Correlation Penalty）在每层特征矩阵上施加 **L2‑norm** 的去相关约束。  
   - 证明了 **过相关** 与 **过平滑** 的等价性：两者都是信息在邻居聚合过程中的 **线性压缩**。  
   - 采用 **动态权重** 随训练迭代自适应调节惩罚强度，兼顾表达力与去相关。

2. **复数向量注意力（EulerFormer）**  
   - 用 **Euler 公式** `e^{iθ}=cosθ + i sinθ` 将 token 向量映射为复数（模长=语义嵌入，角度=位置），实现 **一体化** 的位置编码。  
   - **差分旋转**：根据上下文自适应调整旋转角度，使得 **语义信息** 与 **位置信息** 能够 **相互强化** 而非冲突。  
   - 通过 **相位对比学习** 强
