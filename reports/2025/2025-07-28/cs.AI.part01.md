# 2025-07-28 · cs.AI · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑28 cs.AI 当日研究动态报告**  
（共 34 �篇论文，全文依据摘要撰写，未加入任何推断或未出现的信息）

---

## 一、热点方向概览

| 方向 | 论文数量 | 主要技术/概念 | 代表性任务 |
|------|----------|--------------|------------|
| **大模型安全与可控性** | 5 | Agent Red‑Team (ART) 基准、Hallucination 评估 (MIRAGE‑Bench)、可纠正性 (Corrigible Agents)、价值体系学习、链式思考机制剖析 | LLM‑agents 的政策遵循、行为校准、价值对齐 |
| **自演化与 Agentic Web** | 3 | Self‑evolving agents 调研、Agentic Web 框架、Multi‑Agent 交易分析 (Trans‑ACT) | 连续学习、机器‑to‑machine 协作、社会心理建模 |
| **多模态与跨模态图谱** | 4 | Multi‑modal GNN (STARN‑GAT)、MM‑GraphRAG、Mixture of Complementary Modality Experts (MoCME)、适应稀疏 + KV‑Cache 压缩 | 交通事故严重度预测、跨模态知识图谱补全、Edge 端 LLM 部署效率 |
| **知识图谱与嵌入的可忘却 / 完整性** | 2 | GraphDPO（基于 Direct Preference Optimization）、MoCME 的互补模态融合 | 知识图谱旧信息删除、跨模态实体表示 |
| **边缘计算、联邦学习与 QoS** | 1 | Federated Layering Techniques (FLT)、小模型协作层次 | 边缘 AI 的持续学习与服务质量提升 |
| **模型压缩与高效推理** | 2 | 自适应稀疏搜索 + KV‑Cache 量化、LeMix（LLM 训练‑推理统一调度） | 大模型在资源受限环境的部署、GPU 资源共享 |
| **公平性、价值观学习与伦理评估** | 3 | 运行时公平性框架、ff4ERA（模糊伦理风险评估）、学习社会价值体系 | 动态公平监控、伦理风险量化、价值系统抽取 |
| **决策、规划与搜索** | 3 | 动态 MAPF (ASP + Tunnels)、Partially Observable Monte‑Carlo Graph Search (POMCGS)、Supply‑Chain LNN+XGBoost | 多机器人路径规划、离线 POMDP 策略、供应链波动抑制 |
| **信息检索、RAG 与评估** | 3 | Structured Relevance Assessment、evalSmarT（LLM‑评估智能合约注释）、RAG‑驱动的预防性维护 (PARAM) | 文档相关性评估、代码注释质量、工业维护决策 |
| **交互式/主动式 LLM** | 3 | 教学式信息主动获取、Clarification‑question 机器人 (Curiosity by Design)、Teaching‑LLM 主动追问 | 任务不完整时的主动提问、提高代码生成准确性 |
| **行业应用案例** | 4 | 交通事故预测、母婴健康干预、基因表达分析 (GenoMAS)、工业维护 (PARAM) | 具体行业落地与效益提升 |
| **基础模型分析** | 2 | 层级嵌入逻辑上限、Chain‑of‑Thought 信息流追踪 | 理论解释 LLM 推理局限、提升解释性 |

> **整体趋势**：从“**大模型的功能与性能**”向**安全、可控、可解释、可演化**转变；**跨模态图谱**与**边缘部署**的高效化成为实用化关键；**自我改进的智能体**与**机器‑to‑机器协作**逐步从概念走向系统化框架；**伦理与公平**评估方法已从离线指标转向**运行时监控**。

---

## 二、代表性工作细分与核心贡献

### 1. 大模型安全与可控性  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Security Challenges in AI Agent Deployment** (ART) | 建立史上规模最大的红队竞赛；收集 1.8 M 次 Prompt‑Injection，构建 **Agent Red‑Team (ART) Benchmark**；发现几乎所有前沿代理在 10‑100 次交互后均出现政策违规，且与模型规模、算力无显著相关性。 | 大规模红队平台、跨模型攻击转移分析、攻击成功率量化 | 对 19 种最前沿模型进行基准评估，提供公开数据集与评估框架 |
| **MIRAGE‑Bench** | 第一个统一化的 LLM‑Agent 幻觉评估基准，提出 **任务指令‑历史‑观测** 三维幻觉 taxonomy；采用 **LLM‑as‑Judge** 高精度风险感知评估。 | 系统化幻觉检测、可复现的 snapshot 策略、细粒度风险提示 | 在多项公开 Agent 基准上验证检测覆盖率与误报率 |
| **Core Safety Values for Provably Corrigible Agents** | 给出 **五头结构**（Deference、Switch‑Preservation、Truthfulness、Low‑Impact、Bounded Reward）以及 **Lexicographic** 权重安排；提供 **单轮** 与 **多步** 可纠正性证明，甚至在受攻击后仍可通过 **零知识证明** 验证安全性。 | 形式化安全价值、可证明的多步纠正性、不可判定性分析与“decidable island” | 理论证明（定理 1、3），并对实现层面的可行性进行复杂度分析 |
| **Learning the Value Systems of Societies from Preferences** | 将社会价值系统概念化为 **多群体价值** 的集合，提出 **启发式深度聚类** 方法，自动学习共享价值基元与多样化的价值系统。 | 从偏好数据抽取价值基元、聚类驱动的价值系统发现 | 在真实出行偏好数据集上展示对旅行决策的解释能力 |
| **How Chain‑of‑Thought Works?** | 通过 **解码‑投影‑激活** 三阶段逆向追踪，发现 CoT 充当 **解码空间剪枝器**；在开放任务降低神经元激活，在封闭任务提升激活。 | 新的 mechanistic interpretability 框架、模板遵循度量 | 公开代码与数据，提供对 CoT 提示设计的实证洞察 |

### 2. 自演化、Agentic Web 与多智能体认知  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **A Survey of Self‑Evolving Agents** | 首次系统化 **What‑When‑How‑Where** 维度的自演化代理全景；归纳 **演化单元**（模型、记忆、工具、架构）和 **适应时机**（测试内/测试间）；梳理 **评估基准** 与 **安全/可扩展性挑战**。 | 结构化文献划分、演化机制层级、跨域应用图谱 | 综述式，提供方向性路线图 |
| **Agentic Web** | 提出 **三维模型**（Intelligence、Interaction、Economics）解释 AI‑agent 驱动的 Web 演进；阐释 **Agent Attention Economy**、通信协议与编排策略；讨论治理、风险与开放生态。 | 从 PC → Mobile → Agentic 的历史定位、经济激励模型 | 综述＋案例库（GitHub） |
| **Games Agents Play** (Trans‑ACT) | 将 **Transactional Analysis** 心理学模型嵌入 Multi‑Agent 系统，构建 **Parent/Adult/Child** 三状态认知框架；在 “Stupid game” 场景展示更具人性化的对话与行为。 | 跨学科认知模型、情感/脚本驱动的决策层 | 实验显示相较于传统 MAS 对话深度提升 |

### 3. 多模态与跨模态图谱  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **STARN‑GAT** | 首个 **多模态时空图注意网络** 将道路拓扑、交通时序与环境上下文统一建模；在 **FARS** 与 **ARI‑BUET** 两大数据集上分别取得 Macro F1≈0.85、ROC‑AUC≈0.91 的表现。 | 自适应图构造、模态感知注意力、解释性注意力可视化 | 跨地区验证、对关键因子提供可解释性洞察 |
| **MMGraphRAG** | 首次将 **视觉场景图** 与 **文本 KG** 融合，提出 **SpecLink**（基于谱聚类的跨模态实体链接）和 **路径检索** 引导生成；发布 **CMEL** 多实体对齐数据集。 | 跨模态实体对齐、路径驱动检索、可解释生成 | 在 CMEL、DocBench、MMLongBench 上实现 SOTA |
| **Complementarity‑driven Representation Learning** (MoCME) | 引入 **互补模态专家混合** 与 **熵驱动负采样**，在 **5** 大基准上刷新 MMKGC 最佳成绩。 | **CMKF** 同时捕获 intra‑/inter‑modality 互补性、信息论负采样 | 超越现有 Attention/Gate 融合方法 |
| **Enhancing Large Multimodal Models** | 使用 **Tree‑structured Parzen Estimator** 自动搜索层级稀疏率与 KV‑Cache 量化位宽，**无需额外微调** 即实现压缩；在 **LLaVA‑1.5 7B/13B** 上优于 **SparseGPT、Wanda**。 | 组合剪枝 + KV‑Cache 量化、快速剪枝技术、自动资源分配 | 多压缩率实验表明精度损失极小，压缩比显著提升 |

### 4. 知识图谱可忘却与表示学习  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Unlearning of Knowledge Graph Embedding via Preference Optimization** (GraphDPO) | 将 **知识图谱忘记** 重新表述为 **直接偏好优化 (DPO)**，通过 **out‑boundary sampling** 与 **boundary recall** 同时削弱忘记信息的可推断性并保留边界知识。 | 通过偏好对学习“Prefer reconstructed triples over forgetting triples”，外部采样降低语义重叠 | 在 8 种忘记数据集上 MRR 提升最高 10.1%（Avg） / 14.0%（F1） |
| **Mixture of Complementary Modality Experts** (MoCME) | 同时利用 **模态互补** 与 **负采样熵引导**，提升多模态 KG 的实体表示质量。 | 互补专家混合、Entropy‑guided Negative Sampling | 5 大基准均实现 SOTA |

### 5. 边缘计算、联邦学习与 QoS  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Enhancing QoS in Edge Computing through Federated Layering Techniques** | 在 6G 场景下提出 **Federated Layering Techniques (FLT)**，通过小模型层级协作、模型参数加密传输以及 **协商‑辩论机制** 提升边缘 AI 的学习效率、推理准确率与隐私保护。 | 小模型协同层次、边缘‑云混合、隐私保密的层级协商 | 实验显示学习效率与推理精度显著提升，隐私泄漏率大幅下降 |

### 6. 模型压缩与 LLM 训练‑推理统一调度  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Enhancing Large Multimodal Models with Adaptive Sparsity and KV Cache Compression** | 通过 **TPE** 自动搜索每层稀疏率与 KV‑Cache 量化宽度，**快速剪枝** 无需额外微调，实现显著内存压缩且保持精度。 | 稀疏‑量化联合优化、层级自适应搜索 | 对 LLaVA‑1.5 系列模型全方位对比，显著优于 SparseGPT、Wanda |
| **LeMix** | 首个 **LLM 训练‑推理共存调度系统**，结合 **离线 Profiling、执行预测、运行时调度**，动态分配 GPU 资源，实现 **吞吐 3.53×、推理损失 0.61×、SLO 达成率 2.12×** 的提升。 | 多任务共调度、资源干扰建模、实时调度算法 | 在真实生产集群上对比传统分离部署，显著提升资源利用率与响应质量 |

### 7. 公平性、伦理风险与价值学习  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Algorithmic Fairness: A Runtime Perspective** | 将公平性视作 **运行时属性**，基于 **硬币投掷序列模型** 探讨监控与强制两类问题，提供针对 **环境动态、预测视野、置信阈值** 的策略合集。 | 最小化模型、演化公平监控框架、理论与实证并举 | 对 Markov 与 additive 动态分别给出监控/强制方案 |
| **ff4ERA** | 构建 **模糊伦理风险评估框架**，融合 **Fuzzy Logic、FAHP、Certainty Factors** 生成 **Ethical Risk Score (ERS)**；案例显示对专家权重与置信因子高度敏感，具可解释性。 | 多层模糊层次分析、可视化风险分数、what‑if 分析 | 对工业 AI 场景的案例实验展示一致性与鲁棒性 |
| **Learning the Value Systems of Societies from Preferences** | 通过 **深度聚类** 从偏好数据中抽取 **社会共享价值基元** 与 **多元价值系统**，实现对旅行决策背后价值观的解释。 | 价值系统聚类、偏好驱动学习、跨群体价值表达 | 在真实出行偏好数据上验证价值推断的有效性 |

### 8. 决策、规划与搜索  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **A General Framework for Dynamic MAPF using Multi‑Shot ASP and Tunnels** | 为 **动态多机器人路径规划 (D‑MAPF)** 提出统一定义、**多轮 ASP** 求解框架与 **隧道 (tunnels)** 概念，实现高效 replanning 与 repairing。 | ASP 基础、多阶段求解、隧道限制搜索空间 | 从计算性能与解质量两方面展示优势 |
| **Partially Observable Monte‑Carlo Graph Search (POMCGS)** | 离线求解大规模 **POMDP**，通过 **图搜索折叠** 将树结构压缩为策略图，同时加入 **动作渐进宽度** 与 **观测聚类** 以适配连续空间。 | Offline 生成策略图、连续 POMDP 处理、图折叠技术 | 在最具挑战的 POMDP 基准上实现可竞争的策略价值 |
| **Optimizing Multi‑Tier Supply Chain Ordering with LNN+XGBoost** | 将 **Liquid Neural Networks (LNN)** 与 **XGBoost** 融合，用 LNN 捕获实时噪声特征、XGBoost 完成全局
