# 2026-01-19 · cs.LG · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑19  cs.LG 当日研究动态报告**  
（共 62 篇论文，全文基于摘要，未进行任何捏造或推断）

---

## 1. 本日热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文 (编号) |
|------|--------------|-------------------|
| **多尺度/拓扑感知的图神经网络** | 多尺度 Mixture‑of‑Experts、拓扑门控、球面图、多分辨率图 | 1、3、11、12、13、17、22、46 |
| **大语言模型（LLM）工具使用与指令调优** | 元学习‑Tool‑Agent、半监督指令调优、LoRA‑MoE、联邦 ZOO、计划‑执行分层、递归蒸馏 | 4、15、23、28、30、34、35、40、41、43、44 |
| **强化学习 / 带宽感知决策** | 去中心化多智能体 RL、时间‑阈值‑剪枝 Multi‑Armed Bandit、分布中心策略、自然梯度再学习 | 3、5、10、25、57 |
| **可解释性、可靠性与安全性** | SHAP 解释多样性、susceptibility 聚类、稀疏电路抽取、神经符号鲁棒性、Monte‑Carlo Dropout 多层、认证稳健性种子方差、Token‑Pruning、训练不稳定性、代码双向一致性、跨语言 sycophancy | 2、6、19、38、42、45、36、37、49、58 |
| **Physics‑Informed / PDE 求解** | PI‑RBF 网络、注意力‑冲突梯度 PINN、MLMC‑Dropout 在 PINN 中的方差削减 | 7、27、42 |
| **时间序列基础模型压缩与适配** | 趋势‑调整预测、DistilTS 蒸馏框架、AdaNODEs 测试时自适应、LLM‑Guided Diffusion、Wavelet‑Transformer 交易 | 8、14、20、57、51 |
| **边缘计算、轻量化与资源约束** | TinyML 灌溉、FastAV 音视频 token‑pruning、数据集剪枝、低功耗 DBS Bandit、参数‑高效安全模型、3D 裂缝张量上采样 CNN 代理 | 33、36、59、5、61、62 |
| **公平性、表达能力与理论框架** | Boolean‑Function GNN 表达、Pareto‑公平优化、Optimal‑Transport Spectral Embedding、SSM 与 HMM 对比 | 12、53、46、47 |
| **其他创新应用** | 环形分子构象 Flow、量子模型选择、Blade SDF 生成、药物/催化环结构、深度学习训练动力学 | 18、55、52、37、45、58 等 |

---

## 2. 代表性工作及核心贡献（按方向细分）

### 2.1 多尺度/拓扑感知的图神经网络  
| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **1** | *Topology‑Aware Multiscale Mixture of Experts for Efficient Molecular Property Prediction* | 提出 **MI‑MoE**：三类距离截断专家（短‑中‑长）+ 基于持久同调的拓扑门控，使 3D 分子 GNN 能在不同几何尺度上动态分配计算预算，兼容多种 3D 分子骨干网络，显著提升回归与分类基准。 |
| **3** | *Decentralized Learning Strategies for Estimation Error Minimization with Graph Neural Networks* | 用 **图多智能体强化学习** 设计去中心化采样策略，理论证明策略可迁移至结构相似的网络；实验表明在更大规模网络上性能提升随节点数线性增长，递归模块提升对非平稳性的鲁棒性。 |
| **11** | *A Graph Prompt Fine‑Tuning Method for WSN Spatio‑Temporal Correlation Anomaly Detection* | 将 **Mamba‑+‑Variational GCN** 与图 Prompt‑Fine‑Tuning 相结合，实现无标签的自监督预训练 + 三子任务（无负对比、预测、重构），在真实 WSN 数据上 F1≈92%，显著降低标注成本。 |
| **12** | *A Boolean Function‑Theoretic Framework for Expressivity in GNNs with Applications to Fair Graph Mining* | 引入 **Subpopulation Boolean Isomorphism (SBI)** 作为更强的判别不变式，揭示 Fourier 度、AC⁰/NC¹ 复杂度、影响度是公平 GNN 表达的关键瓶颈；基于电路遍历的公平算法成功处理 parity 等高阶子群。 |
| **13** | *Eddy‑Resolving Global Ocean Forecasting with Multi‑Scale Graph Neural Networks* | 采用双球面网格（粗/细）与 **Encoder‑Processor‑Decoder** 架构的多尺度 GNN，实现 10 天全球海流预测，显著提升短期 RMS 误差并在动能谱上保留从亚米到千公里尺度的能量。 |
| **17** | *Knowledge‑Integrated Representation Learning for Crypto Anomaly Detection under Extreme Label Scarcity* | 提出 **RDLI**：把专家逻辑规则嵌入可微分的逻辑信号，并配合 **Retrieval‑Grounded Context**，在 0.01% 标注率下 F1 提升 28.9%，并提供路径级解释提升审计可信度。 |
| **22** | *Deep Temporal Graph Clustering: A Comprehensive Benchmark and Datasets* | 构建 **BenchTGC** 框架与数据集，提供统一评测协议并改进现有聚类算法适配时间图，验证 Temporal Graph Clustering 在时空平衡（Time‑Space Balance）上的必要性。 |
| **46** | *Beyond Mapping : Domain‑Invariant Representations via Spectral Embedding of Optimal Transport Plans* | 将平滑 OT 计划视为二分图邻接矩阵，利用谱嵌入获得跨域不变特征，在音乐、声学以及电缆缺陷检测等任务上实现显著性能提升。 |

### 2.2 大语言模型工具使用与指令调优  
| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **4** | *MetaToolAgent: Towards Generalizable Tool Usage in LLMs through Meta‑Learning* | 构建 7 域、155 种工具的 **Meta‑ToolAgent (MTA)**，使用元学习提升跨工具泛化；在未见工具上显著超过基线，证明工具协同可通过元学习实现规模化。 |
| **15** | *Semi‑supervised Instruction Tuning for Large Language Models on Text‑Attributed Graphs* | **SIT‑Graph**：先用少量标注节点进行指令微调，再用自信度筛选的伪标签扩充，迭代提升；在低标签比例下提升 >20%。 |
| **23** | *CooperLLM: Cloud‑Edge‑End Cooperative Federated Fine‑tuning for LLMs via ZOO‑based Gradient Correction* | 将移动端 **ZOO** 更新与云端梯度校正相结合，配合管线调度与自适应压缩，内存降低 86.4%，收敛加速 8.8×，精度提升 10%。 |
| **28** | *PaperGuide: Making Small Language‑Model Paper‑Reading Agents More Efficient* | 提出 **PaperCompass**（计划‑执行分层）与 **Draft‑and‑Follow Policy Optimization (DFPO)**，在 Paper‑QA 基准上以小模型匹配大模型的性能，显著降低探索代价。 |
| **30** | *PASs‑MoE: Mitigating Misaligned Co‑drift among Router and Experts via Pathway Activation Subspaces for Continual Learning* | 通过 **Pathway Activation Subspaces (PASs)** 对 LoRA‑MoE 的路由器进行对齐与秩稳定化，防止路由‑专家共同漂移，实现忘记度显著下降且不增加参数。 |
| **34** | *METIS: Mentoring Engine for Thoughtful Inquiry & Solutions* | METIS 通过阶段感知的工具链（文献搜索、方法检查、记忆管理）实现 AI 导师功能；在 90 条单轮提示上 LLM 评审更偏好 METIS，且多轮交互质量略高于 GPT‑5。 |
| **35** | *Recursive Meta‑Distillation: An Axiomatic Framework for Iterative Knowledge Refinement* | 建立 **递归元蒸馏** 的算子理论框架，证明在 KL 收敛的条件下多代蒸馏不会累积误差，而是收敛到唯一的固定点，为以后设计稳健的多代蒸馏提供理论支撑。 |
| **40** | *A Comprehensive Evaluation of LLM Reasoning: From Single‑Model to Multi‑Agent Paradigms* | 系统比较 **直接生成、Chain‑of‑Thought、Multi‑Agent** 三类推理范式，提出 **MIMeBench** 评估语义抽象与对比判别；发现结构更复杂的 MAS 并非总能提升性能，成本‑收益需细致衡量。 |
| **41** | *Do Instruction‑Tuned Models Always Perform Better Than Base Models? Evidence from Math and Domain‑Shifted Benchmarks* | 在 GSM8K、MedCalc、结构扰动集合上发现指令微调在 zero‑shot CoT 场景下往往劣于原始模型，且在领域转移上表现脆弱，提示 “指令调优 = 更好推理” 并不成立。 |
| **43** | *Balancing Classification and Calibration Performance in Decision‑Making LLMs via Calibration Aware Reinforcement Learning* | 诊断 RL‑based 强化学习（RLVR）导致的过度自信，提出 **校准感知 RL** 直接调节决策 token 概率，保持原有准确率的同时将 ECE 降低最多 9 分。 |
| **44** | *CooperBench: Why Coding Agents Cannot be Your Teammates Yet* | 引入 **CooperBench**（600+ 协作编码任务），量化 “协调诅咒”——多模型共同工作时成功率下降 30%；分析通信噪声、承诺偏差、错误预期三大瓶颈，为协作 AI 设计指明方向。 |

### 2.3 强化学习 / 带宽感知决策  
| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **3** | *Decentralized Learning Strategies for Estimation Error Minimization with Graph Neural Networks* | 如上，图多智能体 RL 通过递归网络实现去中心化采样，策略可迁移。 |
| **5** | *Bandit Algorithms for Deep Brain Stimulation* | 研发 **T3P‑MAB**（Time‑ and Threshold‑Triggered Pruned Multi‑Armed Bandit），在模拟基底节‑丘脑模型上两分钟内收敛，省电且适配植入硬件。 |
| **10** | *Distribution‑Centric Policy Optimization Dominates Exploration‑Exploitation Trade‑off* | 首次从 **分布层面** 重新审视探索，提出 **DCPO**：把熵正
