# 2023-09-18 · cs.AI · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑18 cs.AI 研究动态报告  

**报告结构**  
1. 科研协同与资源分配  
2. 多模态/语言驱动的内容生成  
3. 可解释‑因果推理  
4. 时空预测与智能系统  
5. 大模型压缩与鲁棒部署  
6. 游戏智能与程序化内容生成（PCG）  
7. 其他跨学科实践  

> **注**：以下所有描述均直接取自论文摘要，未加入任何推断或捏造。专有名词、模型、数据集、方法名均保留原英文拼写。

---

## 1. 科研协同与资源分配  

| 论文 | 核心贡献 | 关键方法/技术 | 实验/评价 |
|------|----------|----------------|-----------|
| **[1] Promoting Research Collaboration with Open Data Driven Team Recommendation** | 构建面向“Teaming‑For‑Funding”场景的团队推荐系统，实现 **技能覆盖最大化** 与 **工作负载均衡** 两大目标。 | ① 从公开的资助公告中抽取需求技能（demand），从科研人员档案抽取供给技能（supply）并统一到税onomies；② 基于这些特征设计 **goodness metric**（兼顾短期与长期目标）；③ 开发高效匹配算法。 | ① 通过 **goodness score** 定量评估，推荐的团队数量下降、质量上升；② 在美国与印度两套真实数据上验证通用性；③ 大规模用户调研显示使用者认为系统 **“非常有用、相关”**；④ 已在美国某大型大学部署用于日常资助申请。 |
| **[4] A Schedule of Duties in the Cloud Space Using a Modified Salp Swarm Algorithm** | 将 **Salp Swarm Algorithm (SSA)** 改进用于云计算任务调度（NP‑hard），实现 **makespan** 平均下降约 **21%**（相对基础 SSA）。 | 对原始 SSA 加入 **局部搜索、动态权重** 等改进；与 **GA, PSO, continuous‑ACO** 进行对比实验。 | 在标准云调度基准上大量仿真实验显示，改进 SSA 在 **运行时间、资源利用率** 上均优于对手。 |
| **[10] Distributed course allocation with asymmetric friendships** | 将学生选课问题建模为 **asymmetric distributed constraint optimization problem (DCOP)**，并提出专用分布式求解算法，能够兼顾 **友情关系** 与 **课程容量**。 | 结合 **分布式协商** 与 **启发式搜索**；实验使用 177 名学生的真实偏好与好友网络。 | 结果显示算法在 **学生整体效用** 上显著提升，且保持公平性与容量约束。 |

### 共性与趋势  
- **数据来源多为公开/结构化**（资助公告、云资源描述、选课偏好），强调 **从开放数据中抽取语义特征** 并统一到 **领域本体/taxonomy**。  
- **多目标优化**（技能覆盖 vs. 负载平衡、做工时间 vs. 资源利用、效用 vs. 公平）成为核心设计原则，常通过 **自定义指标 (goodness, utility)** 来量化。  
- **分布式/群体智能算法**（SSA、DCOP）依旧是解决 NP‑hard 调度的主流，且 **改进方向** 多聚焦在 **局部搜索强化、权重自适应**，以提升实际运行时效。  

---

## 2. 多模态/语言驱动的内容生成  

| 论文 | 任务 | 创新点 | 数据/实验 |
|------|------|--------|-----------|
| **[2] Does Video Summarization Require Videos?** | 仅使用 **文本描述**（zero‑shot 生成的 captions）进行 **video summarization**。 | 完全摒弃图像特征，训练 **语言 Transformer**；通过 **文本向量过滤** 达到信息压缩。 | 在常用视频摘要基准上实现 **与 multimodal 方法相当的准确率**，并通过 **模态消融** 证明文本单模态的高效性和可解释性。 |
| **[18] How to Generate Popular Post Headlines on Social Media?** | 自动生成 **小红书** 平台上 1 百万+ 头条的 **热门标题**。 | 提出 **MEBART**：在 **BART** 之上加入 **Multiple preference‑Extractors** 捕捉 “趋势” 与 “个人风格”。 | 与多种先进 baselines 对比，取得 **state‑of‑the‑art** 性能；案例分析显示模型成功捕捉流行词汇与明星个人写作风格。 |
| **[20] Automatic Personalized Impression Generation for PET Reports Using Large Language Models** | 为全身 PET 报告生成 **个性化医学印象**（Impression）。 | 在 **PEGASUS**、**BART** 等 LLM 上进行 **精调**；使用 ** physician‑id token** 学习不同医生的报告风格。 | 通过 **30 组评价指标** 挑选最符合医师偏好的模型；在专家评审中 **89%** 的生成印象被认为临床可接受，整体效用得分 **4.08/5**。 |
| **[12] Bias of AI‑Generated Content: An Examination of News Produced by Large Language Models** | 检测 LLM 生成新闻的 **性别 / 种族偏见**。 | 采用 **NYTimes、Reuters** 原始新闻为基准，对 **ChatGPT, LLaMA 等 7 种模型** 进行提示生成；再比较 **bias metrics**（性别、种族）。 | 发现所有模型均表现出对 **女性** 与 **黑人** 的显著歧视；唯一 **能够拒绝biased prompt** 的是 **ChatGPT**，且其偏见程度最低。 |

### 共同特征与趋势  
1. **语言‑only 方案的崛起**：视频摘要（[2]）和标题生成（[18]）展示了仅靠文本即可达成与多模态方法相媲美的效果，说明 **大规模语言模型的语义抽取能力** 已足以支撑许多视觉‑语言任务。  
2. **个性化/可解释生成**：在医学报告（[20]）与新闻生成（[12]）中，加入 **用户/医生身份信息** 或 **bias 控制**，让模型输出更符合特定使用者需求或伦理要求。  
3. **评估体系日趋细化**：多篇工作采用 **大规模用户调研、指标对齐、专家评审**（如 [1]、[20]、[12]）来验证模型真实业务价值，而不再单纯依赖传统自动指标。  

---

## 3. 可解释‑因果推理  

| 论文 | 研究焦点 | 主要创新 | 评估 |
|------|----------|----------|------|
| **[3] Causal Discovery and Prediction: Methods and Algorithms**（博士论文） | 主动学习框架下的 **因果模型发现** 与 **循环因果网络**（cyclic DBNs） | ① 通过 **先验干预评估** 只执行 **低成本干预**；② 提出 **最小成本干预序列** 的主动学习算法，可在候选模型数量上界内停止；③ 对 **循环因果结构** 定义 **两类隐藏混杂变量** 并提供完整的 **identification algorithm**。 | 理论证明与仿真实验显示，干预次数显著低于传统暴力实验，且能处理 **动态/循环** 因果场景。 |
| **[15] The role of causality in explainable artificial intelligence** | 系统综述 **因果** 与 **XAI** 的交叉关系。 | 梳理三大视角：① **缺因果的XAI局限**；② **XAI 促进因果实验发现**；③ **因果支撑XAI**（利用因果概念、反事实、因果模型自解释）。并提供 **开源软件** 链接。 | 通过文献计量与案例分析，指出 **因果推理** 是提升解释可信度的关键路径。 |
| **[9] Neural Network-Based Rule Models With Truth Tables** | 将 **深度网络** 与 **全局、精确可解释的规则模型** 结合。 | 基于 **Truth Table nets (TTnets)**，提取 **必要充分规则集合 (𝓡)**，再用 **ROBDD** 可视化；通过 **规则压缩** 生成 **𝓡_opt**，兼顾 **性能 vs. 复杂度**。 | 在 7 个金融/医疗/司法表格数据集（包括 20K+特征的 DNA 数据）上，比现有解释模型 **性能不逊**，且能处理 **大规模特征**。 |
| **[16] Evaluation of Human‑Understandability of Global Model Explanations using Decision Tree** | 评估 **面向普通患者** 的 **全局模型解释** 可读性。 | 采用 **Decision Tree** 生成 **全局 vs. 局部解释**；在 **冠心病高危患者** 场景中进行用户实验。 | 多数非专业受试者更倾向 **全局解释**，并通过任务表现证明其帮助构建更准确的 **mental model**。 |

### 综合观察  
- **从因果发现到因果解释**：从主动学习的高效干预（[3]）到因果在 XAI 中的概念渗透（[15]），形成完整的 **因果‑可解释闭环**。  
- **规则化深度模型**：TT‑rules（[9]）展示了 **神经网络可直接映射为可读规则** 的可行性，为 **安全敏感领域**（金融、医疗）提供了可信度提升的技术路径。  
- **人机交互层面的可解释性**：[16] 强调 **解释的呈现方式**（全局/局部）对非专业用户的理解差异，提示未来 XAI 需要 **面向不同使用者** 进行差异化设计。  

---

## 4. 时空预测与智能系统  

| 论文 | 任务 | 方法亮点 | 数据/结果 |
|------|------|----------|-----------|
| **[6] PromptST: Prompt‑Enhanced Spatio‑Temporal Multi‑Attribute Prediction** | 同时预测 **交通、活动、社交事件** 等多属性时空序列。 | ① 基于 **Spatio‑Temporal Transformer**；② **参数共享** 训练捕捉通用时空模式；③ **Spatio‑Temporal Prompt Tuning** 为不同属性提供轻量化适配。 | 在真实城市数据集上实现 **SOTA**，且对 **未见属性** 仍保持良好迁移能力。 |
| **[13] Learning Spatial and Temporal Hierarchies: Hierarchical Active Inference for navigation in Multi‑Room Maze Environments** | 像素级视觉导航的 **层次认知地图** 学习。 | 三层模型：**认知地图（概念层） → Allocentric world model（位置层） → Egocentric world model（运动层）**，结合 **主动推理 (Active Inference)** 与 **好奇心驱动探索**。 | 在多房间迷宫环境中实现 **高效探索 + 目标导向搜索**，验证层次结构对导航效率的提升。 |
| **[17] A Heterogeneous Graph‑Based Multi‑Task Learning for Fault Event Diagnosis in Smart Grid** | 同时 **检测、定位、分类** 电网故障并估计 **阻抗/电流**。 | 使用 **Heterogeneous GNN (MTL‑GNN)**，在 **图结构** 中进行 **消息传递** 学习拓扑特征；提出 **基于 GNN 的可解释性方法** 选取关键节点。 | 在 **IEEE‑123** 测试馈线上全部任务均取得 **显著提升**，解释模块帮助实现 **稀疏测量** 策略。 |

### 共同点与发展趋势  
- **统一时空模型 + 任务适配**：PromptST 通过 **prompt‑tuning** 在同一 transformer 上快速适配不同属性，体现了 **参数高效复用** 的趋势。  
- **层次/多尺度认知**：[13] 的 **三层主动推理** 与 [6] 的 **共享层+属性‑specific prompt** 均展示了 **从通用到专用的层级结构**，有望在更复杂的城市或机器人系统中推广。  
- **图神经网络 + 可解释性**：在智能电网（[17]）中，引入 **图结构** 与 **解释节点**，表明 **GNN 与可解释性相结合** 正在成为关键方向，尤其在**关键基础设施**领域。  

---

## 5. 大模型压缩与鲁棒部署  

| 论文 | 目标 | 方法 | 关键实验 |
|------|------|------|----------|
| **[7] Pruning Large Language Models via Accuracy Predictor** | 自动化 **LLM 剪枝**，保持或提升下游任务表现。 | ① 构建 **architecture‑accuracy** 数据库；② 训练 **非神经预测器**（accuracy predictor）；③ 预测并搜索最优剪枝结构。 | 在 **Wikitext‑2**、**PTB** 上 **PPL** 分别降低 **9.48% / 5.76%**；在 **MMLU** 上整体准确率提升 **6.28%**。 |
| **[21] Adaptive Liquidity Provision in Uniswap V3 with Deep Reinforcement Learning** | 为 **Uniswap V3** 的 LP 调整价格区间，提高资本效率并控制风险。 | **Deep RL** 策略同时学习 **price‑range 调整** 与 **期货对冲**（降低 LVR 损失）；使用 **PnL** 基准进行模拟。 | 在 **ETH/USDC**、**ETH/USDT** 池模拟中，收益超过所有对照基线，表明 RL 能在 **DeFi** 环境实现 **自适应资产管理**。 |
| **[22] Towards Effective Semantic OOD Detection in Unseen Domains: A Domain Generalization Perspective** | 同时处理 **协变量偏移** 与 **语义偏移** 的 **OOD 检测**。 | ① **Domain Generalization Regularization**（语义不变性）；② **OOD Detection Regularization**（能量界定）。 | 在三大 DG 基准上 **OOD 检测** 超越传统 DG 方法，且 **In‑Domain 分类** 精度保持相当。 |

### 趋势洞察  
1. **预测式结构搜索**：通过 **accuracy predictor**（[7]）实现 **无需手工特征设计的剪枝**，显示 **元学习/预测模型在模型压缩** 的潜力。  
2. **强化学习在金融/区块链**：DRL 不再局限于游戏或机器人，在 **DeFi 流动性提供**（[21]）中成功实现 **风险‑收益平衡的动态决策**。  
3. **跨域 OOD 与 DG 融合**：[22] 将 **domain generalization** 与 **OOD detection** 合二为一，面对现实中 **协变量 + 语义双重漂移** 的挑战，提供更通用的检测框架。  

---

## 6. 游戏智能与程序化内容生成（PCG）  

| 论文 | 场景 | 创新点 | 成果 |
|------
