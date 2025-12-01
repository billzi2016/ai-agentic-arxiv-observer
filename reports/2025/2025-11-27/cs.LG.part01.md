# 2025-11-27 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑27 cs.LG 每日研究动态报告  

**总览**  
本日共收录 **81 篇** 机器学习（cs.LG）方向的最新工作，涵盖 **代理智能安全、联邦学习、生成模型、图/超图学习、时间序列预测、强化学习、边缘部署、模型可信性与解释性** 等多个热点。以下报告按主题进行聚类，先概括共性并指出研究趋势，再逐篇阐述核心贡献、方法要点、实验场景与关键结果。所有专有名词、模型名称、数据集、代码链接均保持原文英文，不作译写。  

---

## Ⅰ 代理智能安全与可信性（Agentic AI、LLM Trustworthiness）

### 1. 研究热点与趋势  
- **安全‑风险统一视角**：从单模型安全 → 多模型、工具、数据交互的 **Agentic 系统** 视角，对风险进行统一分类（[Paper 1]）。  
- **风险发现的自动化**：AI‑驱动的 **sandboxed red‑team** 与 **辅助模型** 为风险发现提供可复现、规模化的实验平台。  
- **信任度量细化**：低秩压缩、混合精度、量化等技术对 **隐私、对抗鲁棒性、伦理、公平性** 的影响被系统化评估（[Paper 11]、[Paper 45]）。  
- **在边缘的 Agentic 评估**：TinyLLM（[Paper 21]）展示了在 **Edge 设备** 上实现 **function/tool/API calling** 的可行性，进一步推动了 **隐私‑低延迟** 的自主代理。  

### 2. 关键论文  

| # | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|---|------|----------|----------|-----------|----------|
| **1** | **A Safety and Security Framework for Real‑World Agentic Systems** | 提出 **动态、可操作的安全‑安全框架**；定义 **agentic risk taxonomy**（包括工具误用、级联行动链、控制放大等）；实现 **AI‑driven red‑team** 在 NVIDIA AI‑Q 研究助理工作流中的端到端评估。 | 1）风险识别通过 **辅助 AI 模型+人类监督** 实时发现；2）风险管理采用 **沙盒化、可追溯的交互日志**；3）公开 **10k+ 攻防执行数据集**。 | 企业级 **agentic 工作流**（NVIDIA AI‑Q Research Assistant），涉及多模型、工具链、数据流。 | 在案例研究中检出若干在传统 LLM 安全评估中未发现的 “agentic‑specific” 风险，并实现 **上下文‑风险缓解**。 |
| **11** | **Decomposed Trust: Privacy, Adversarial Robustness, Ethics, and Fairness in Low‑Rank LLMs** | 首次系统评估 **低秩因式分解** 对 LLM **四大信任属性** 的影响，辅以 **梯度归因** 分析层级贡献。 | 1）对 **不同规模、架构** 的 LLM 进行 **多种低秩压缩算法**（SVD、Tensor‑Train 等）对比；2）使用 **gradient‑based attribution** 定位对抗鲁棒性提升的层。 | 多任务 **zero‑shot / few‑shot** 评估，涵盖 **privacy (PII leakage)**、**对抗攻击**、**伦理问答**、**公平性**。 | 发现 **压缩后隐私保护仍好**，但 **PII 保护弱化**；对抗鲁棒性普遍提升；伦理表现下降但 **few‑shot 可部分恢复**；公平性显著下降。 |
| **21** | **TinyLLM: Evaluation and Optimization of Small Language Models for Agentic Tasks on Edge Devices** | 体系化评估 **1‑3B 参数 SLM** 在 **function / tool / API 调用** 场景的表现；提出 **混合优化**（SFT、PEFT、RL、DPO）以及 **Hybrid DPO** 训练管线。 | 1）使用 **Berkeley Function Calling Leaderboard (BFCL)** 多维度基准；2）实现 **AgentBank → DPO** 数据构建；3）在 **Live / Non‑Live** 多轮交互中测试。 | 任务覆盖 **simple, multiple, parallel** 等 5 类功能调用；评价 **准确率、multi‑turn表现**。 | 中等规模模型（1‑3B）在 **整体准确率 65.74%、多轮 55.62%** 上显著优于超小模型，验证 **混合优化** 的有效性。 |
| **45** | **Enhancing Trustworthiness with Mixed Precision: Benchmarks, Opportunities, and Challenges** | 揭示 **Quantization** 对 **对抗鲁棒性、公平性、机器伦理、OOD 鲁棒性** 的非线性影响；提出 **precision‑ensemble voting** 以提升可信度。 | 1）系统化量化 **W4A4、W8A8** 等多种精度组合；2）构建 **mixed‑precision 投票** 框架；3）在 **金融/医疗** 高风险任务上评估。 | 通过 **perplexity、分类精度** 之外的 **trustworthiness metrics** 进行全面评估。 | 混合精度投票在 **5.8%** 以内提升 **4 项 trustworthiness** 度量，表明 **多精度协同** 可兼顾性能与安全。 |

**研究趋势**  
- **安全风险统一化**：从模型层面扩展到系统交互层；**risk taxonomy** 成为后续评估的标准。  
- **模型压缩与信任度**：低秩/混合精度在提升推理效率的同时，需细致审视 **PII、伦理、公平** 影响。  
- **边缘 Agentic**：TinyLLM 与 **AutoTailor**（[Paper 36]）等工具为 **隐私‑低延迟** 的代理系统奠定基础。  

---

## Ⅱ 联邦学习与分布式协同（Federated Learning）

### 1. 研究热点与趋势  
- **非 IID 场景的收敛分析**：对 **sharpness‑aware (SAM)** 与 **动量** 的交互进行理论化建模（[Paper 9]）。  
- **模型异构与表示纠缠**：提出 **FedRE**（[Paper 26]）在仅传输 **纠缠表征 + 纠缠标签** 的方式，兼顾 **隐私、通信效率**。  
- **聚类式 FL**：**FLUX**（[Paper 31]）通过 **客户端描述子 + 无监督聚类** 动态适配任意分布偏移，支持 **测试时适配**。  
- **聚合技术综述**：**Federated Learning Survey**（[Paper 53]）提供 **三层 taxonomy**（个性化、优化、鲁棒性）并给出 **实验基准**，为后续方法对比提供参考。  

### 2. 关键论文  

| # | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|---|------|----------|----------|-----------|----------|
| **9** | **A Fast and Flat Federated Learning Method via Weighted Momentum and Sharpness‑Aware Minimization** | 解析 **Local‑Global Curvature Misalignment** 与 **Momentum‑Echo Oscillation** 两大 failure mode；提出 **FedWMSAM** 同时解决。 | 1）**Momentum‑guided全局扰动** 对齐 SAM；2）**余弦相似度自适应** 结合动量与 SAM 的两阶段训练；3）给出 **非 IID 收敛上界**（含扰动方差项）。 | 多数据集（CIFAR‑10/100、TinyImageNet）+ 多模型（ResNet‑18/34）。 | 在 **通信轮数、收敛速度** 与 **泛化** 上均领先传统 FedAvg、FedProx、FedAvg‑SAM 等基线。 |
| **26** | **FedRE: A Representation Entanglement Framework for Model‑Heterogeneous Federated Learning** | 首次在 **model‑heterogeneous FL** 中引入 **entangled representation** 与 **entangled‑label** 进行 **统一全局分类器** 训练。 | 1）客户端用 **随机归一化权重** 将本地特征汇聚为单一向量；2）同权重聚合标签向量；3）随机权重每轮重新抽样提升 **决策边界平滑**。 | 多种模型异构实验（CNN、Transformer、MLP）+ 三大真实数据集（EMNIST、Cifar‑100、Shakespeare）。 | 在 **准确率、隐私泄露风险、通信开销** 三方面均优于 **FedAvg、FedAvg‑KD、FedAvg‑Ensemble**。 |
| **31** | **FLUX: Efficient Descriptor‑Driven Clustered Federated Learning under Arbitrary Distribution Shifts** | 解决 **任意类型分布偏移**（训练/测试）下的 **CFL**，无需先验聚类数或偏移类型，支持 **test‑time adaptation**。 | 1）**客户端描述子提取**（轻量统计特征），2）**无监督聚类** 形成 **Cluster‑Specific 模型**；3）在推理阶段对 **未见/未标记** 客户端进行 **最近簇匹配**。 | 四个标准 FL 基准 + 两个真实业务数据集（银行交易、移动端日志）。 | **平均提升 23%** 准确率，**通信/计算开销** 与 FedAvg 相当。 |
| **53** | **Federated Learning Survey: A Multi‑Level Taxonomy of Aggregation Techniques, Experimental Insights, and Future Frontiers** | 综合 **文献计量 + 系统综述**，给出 **聚合技术、同步模式、联合目标** 的 **三层分类**；提供 **IID / 非 IID** 基准实验。 | 1）**Bibliometric 网络** 确定影响力最高 50 篇；2）系统化 **个人化、优化、鲁棒性** 三大方向；3）实验对比 **FedAvg、FedProx、FedNova、Scaffold、FedDyn**。 | 多模型、跨数据集（CIFAR‑10、Shakespeare、CelebA） | 为 **研究者** 指明 **热点（个性化、异构、鲁棒性）** 与 **未解决挑战（大规模异构、隐私-性能权衡）**。 |

**研究趋势**  
- **理论‑实践闭环**：从 **收敛上界**（[9]）到 **实际系统实现**（[26],[31]）逐步形成闭环。  
- **模型/表示异构化**：从统一模型向 **表示纠缠** 迁移，降低 **通信成本** 与 **隐私泄露**。  
- **自适应聚类**：**FLUX** 的 **描述子‑驱动聚类** 预示未来 FL 将更多依赖 **online 任务感知** 而非固定全局模型。  

---

## Ⅲ 生成模型创新与量化（Generative Models, Quantization, Flow Fine‑tuning）

### 1. 研究热点与趋势  
- **高效采样调度**：通过 **实例级别时间表**（[Paper 23]）提升 **Stable Diffusion / Flux** 在少步采样下的文本‑图像对齐。  
- **对抗流模型**：将 **GAN‑式对抗目标** 与 **Flow 的可逆性** 融合，实现 **一次前向生成** 且保留 **高保真度**（[Paper 44]）。  
- **量化与异常点平滑**：提出 **SingleQuant**（[
