# 2025-08-09 · cs.LG · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑09 计算机科学‑机器学习（cs.LG）每日研究动态报告**  
（共 38 篇论文，均来自 arXiv）

---

## Ⅰ 概览与核心热点

本日提交的 38 篇工作围绕 **大模型（LLM）适配与安全、联邦学习、强化学习、时序预测、图神经网络、以及跨学科的数字孪生与科学计算** 等八大主题展开。  

| 序号 | 主题 | 代表性论文（标题） |
|------|------|------------------|
| 1    | **移动端联邦大模型微调** | Fed MobiLLM: Efficient Federated LLM Fine-Tuning over Heterogeneous Mobile Devices via Server Assisted Side‑Tuning |
| 2    | **数字孪生与网络感知多智能体强化学习** | PANAMA: A Network‑Aware MARL Framework for Multi‑Agent Path Finding in Digital Twin Ecosystems |
| 3    | **大模型漂移理论化检测** | Zero‑Direction Probing: A Linear‑Algebraic Framework for Deep Analysis of Large‑Language‑Model Drift |
| 4    | **对齐过程中的偏好隐私** | PROPS: Progressively Private Self‑alignment of Large Language Models |
| 5    | **张量自编码器的非线性 Tucker 分解** | Mode‑Aware Non‑Linear Tucker Autoencoder for Tensor‑based Unsupervised Learning |
| 6    | **多模态情感识别的硬样本 curriculum** | Hardness‑Aware Dynamic Curriculum Learning for Robust Multimodal Emotion Recognition with Missing Modalities |
| 7    | **离线‑在线 RL 的 diffusion 增强** | Offline‑to‑Online Reinforcement Learning with Classifier‑Free Diffusion Generation |
| 8    | **小众编程语言（Q）的大模型适配** | Technical Report: Full‑Stack Fine‑Tuning for the Q Programming Language |
| 9    | **模型隐藏行为审计（Evil Twin）** | Who’s the Evil Twin? Differential Auditing for Undesired Behavior |
| 10   | **稀疏化提升多任务 RL 塑性** | Sparsity‑Driven Plasticity in Multi‑Task Reinforcement Learning |
| 11   | **Conformal Prediction 与可信 AI** | Conformal Prediction and Trustworthy AI |
| 12   | **检索增强零样本时序预测** | QuiZSF: A Retrieval‑Augmented Framework for Zero‑Shot Time Series Forecasting |
| 13   | **医疗诊断中的类不平衡与特征偏差** | Class Unbiasing for Generalization in Medical Diagnosis |
| 14   | **LLM 推理的元学习平衡** | AMFT: Aligning LLM Reasoners by Meta‑Learning the Optimal Imitation‑Exploration Balance |
| 15   | **LoRA 表达力提升（Block 多样化）** | BoRA: Towards More Expressive Low‑Rank Adaptation with Block Diversity |
| 16   | **多任务学习提升模型可解释性** | Can Multitask Learning Enhance Model Explainability? |
| 17   | **结构保持的数字孪生（Whitney Forms）** | Structure‑Preserving Digital Twins via Conditional Neural Whitney Forms |
| 18   | **Discovery Learning 加速电池设计评估** | Discovery Learning accelerates battery design evaluation |
| 19   | **跨城市人类出行统一建模** | UniMove: A Unified Model for Multi‑city Human Mobility Prediction |
| 20   | **Tsetlin 机器特征选择基准** | A Comparative Study of Feature Selection in Tsetlin Machines |
| 21   | **多专家人机协同的 conformal 集** | Conformal Set‑based Human‑AI Complementarity with Multiple Experts |
| 22   | **时间滞后交叉相关的序列预测框架** | TLCCSP: A Scalable Framework for Enhancing Time Series Forecasting with Time‑Lagged Cross‑Correlations |
| 23   | **离线学习驱动的自动驾驶** | From Imitation to Optimization: A Comparative Study of Offline Learning for Autonomous Driving |
| 24   | **神经网络驱动的阶段感知疾病进展模型** | A Stage‑Aware Mixture of Experts Framework for Neurodegenerative Disease Progression Modelling |
| 25   | **基于 OT 的自适应 Kalman 滤波** | Differentiable Adaptive Kalman Filtering via Optimal Transport |
| 26   | **LLM 知识蒸馏的成员身份与记忆风险** | Membership and Memorization in LLM Knowledge Distillation |
| 27   | **紧凑 LLM 的局部知识编辑** | Surgical Knowledge Rewrite in Compact LLMs: An ‘Unlearn‑then‑Learn’ Strategy with (IA³) |
| 28   | **Hybrid Transformer‑Autoencoder 检测概念漂移** | Improving Real‑Time Concept Drift Detection using a Hybrid Transformer‑Autoencoder Framework |
| 29   | **二阶 MeanFlow 生成模型的可行性与效率** | Towards High‑Order Mean Flow Generative Models: Feasibility, Expressivity, and Provably Efficient Criteria |
| 30   | **时序脑功能连通学习** | BrainATCL: Adaptive Temporal Brain Connectivity Learning for Functional Link Prediction and Age Estimation |
| 31   | **低信噪比下的多实例学习提升信息提取** | Increasing Information Extraction in Low‑Signal Regimes via Multiple Instance Learning |
| 32   | **LLM‑驱动的 GNN 可解释性** | From Nodes to Narratives: Explaining Graph Neural Networks with LLMs and Graph Context |
| 33   | **服务层级性能预测的时空 GNN** | Multi‑Level Service Performance Forecasting via Spatiotemporal Graph Neural Networks |
| 34   | **建筑安全大型多层数据集** | Building Safer Sites: A Large‑Scale Multi‑Level Dataset for Construction Safety Research |
| 35   | **MoE 量化专家提升量化模型** | MoQE: Improve Quantization Model performance via Mixture of Quantization Experts |
| 36   | **合作博弈加权集成多准则** | A Cooperative Game‑Based Multi‑Criteria Weighted Ensemble Approach for Multi‑Class Classification |
| 37   | **人口预测中的时序基础模型** | Comparative Analysis of Time Series Foundation Models for Demographic Forecasting |
| 38   | **学业辍学风险的表格 vs. 图模型** | Deep Learning for School Dropout Detection: A Comparison of Tabular and Graph‑Based Models |

> **总体趋势**：  
> 1. **LLM 适配与安全**（1、3、4、8、14、15、26、27）正从“规模化微调”向**隐私、效率、可解释性**多维度渗透。  
> 2. **联邦学习** 与 **边缘计算** 的结合（Fed MobiLLM）展示出在资源受限设备上进行大模型协同训练的可行路径。  
> 3. **强化学习** 正在 **离线‑在线桥接**（7）以及 **多任务稀疏化**（10）两条路线扩展其样本效率与适应性。  
> 4. **检索增强、跨域迁移**（12、19、22）以及 **时序交叉相关**（22）表明**数据检索**在时序预测中的重要性日益提升。  
> 5. **跨学科数字孪生、科学机器学习**（17、18、24、25、30）将 **物理约束 / 结构保留** 与 **深度学习** 融合，以实现 **实时校准** 与 **高可靠性**。  
> 6. **可解释性与审计**（9、16、20、21、32、36）持续受到关注，尤其在 **多模态 / 多专家** 场景下的 **人机协同** 与 **模型安全审计**。  

以下对每个热点方向进行细致梳理，分别列出代表性工作、技术亮点以及相互关系。

---

## Ⅱ 热点方向深度剖析

### 1. 大模型适配、对齐与隐私保护  

| 论文 | 核心贡献 | 方法关键点 | 实验/结果 |
|------|----------|------------|-----------|
| **Fed MobiLLM** (1) | 首个在 **异构移动端** 实现高效 LLM 微调的系统。 | 服务器辅助 **side‑tuning**：移动端只前向并上传中间激活，服务器单独训练共享 side‑network；在 **层级特征对齐** 中使用自适应对齐以消除模型结构差异。 | 相比传统联邦 FT，计算开销 ↓95.2%，通信成本 ↓93.2%，收敛速度提升 5.1×。 |
| **Zero‑Direction Probing** (3) | 完全 **理论化** 的模型漂移检测框架，不依赖标签或输出。 | 利用 transformer 激活的 **null space**（右/左）进行漂移监控；提出 **Variance‑Leak Theorem**、**Fisher Null‑Conservation** 等四个关键定理，构建 **Spectral Null‑Leakage (SNL)** 指标并给出非渐近阈值。 | 在合成与真实漂移实验中，SNL 能在 95% 置信水平下准确捕获漂移。 |
| **PROPS** (4) | 在 LLM 对齐阶段实现 **偏好级别隐私**（而非梯度级别），显著提升对齐效用。 | 多阶段 **Progressively Private Self‑alignment**：前阶段已私有化的模型作为 “标签者” 为后阶段生成合成偏好数据；理论上证明 **偏好隐私** 的 ε‑DP。 | 在 Pythia、GPT 上，对同等隐私预算，Win‑rate 提升至 DP‑SGD 的 3×、RR‑based 的 2.5×。 |
| **AMFT** (14) | 将 **模仿学习** 与 **强化学习** 结合为单阶段元学习，自动调节两者权重。 | **Implicit reward** 视角；使用 **meta‑gradient** 控制 SFT 与 RL 的平衡系数；加入 **policy entropy** 正则防止崩溃。 | 在数学推理、视觉‑语言导航等基准上刷新 SOTA；元控制器显著提升收敛稳定性与样本效率。 |
| **BoRA** (15) | 在 **LoRA** 基础上通过 **块级对角矩阵** 增强低秩适配的 **表达能力**，参数开销极小。 | 将 $BA$ 看作块矩阵乘积，针对每块加入独立对角矩阵 $\Sigma_{i,j}$，实现 **rank × b** 的提升，仅新增 $b^{2}r$ 参数。 | 在多项基准（包括 GLUE、SuperGLUE）上，参数提升率低于 0.5% 时仍显著超越传统 LoRA。 |
| **Membership and Memorization in LLM KD** (26) | 系统化评估 **知识蒸馏** 过程中 **成员身份** 与 **记忆** 隐私风险。 | 研究六类蒸馏技术，对比 **GPT‑2 / LLaMA‑2 / OPT** 作为 teacher；分析 **KD 目标函数、学生数据、任务** 对隐私泄露的影响；提供 **per‑block** 隐私风险剖析。 | 发现所有 KD 方法均有泄露，但风险随 KD 目标函数差异显著；部分 block（如注意力头）风险高达 30% 以上。 |
| **Surgical Knowledge Rewrite** (27) | 对 **Compact LLM**（Phi‑3‑mini）实现 **局部知识编辑**，同时抑制 **catastrophic forgetting**。 | 两阶段 **unlearn‑then‑learn**：先定位负责冲突事实的 **内部电路**（基于 IA³），随后在该局部进行 **IA³** 参数调节；使用 **F_control** 指标度量旧知识保留。 | 新事实准确率 98.5%，原有冲突事实忘记率 96%；局部编辑相比全局微调将 F_control 提升至 72%（全局仅 20%）。 |

**综述**：本日的 LLM 方向展现出 **系统层面（Fed MobiLLM）** 与 **理论层面（Zero‑Direction Probing）** 的双向突破；在 **对齐隐私** 与 **元学习平衡** 上出现新的 **多阶段/元梯度** 方案；另一方面，**低秩适配（BoRA）** 与 **知识蒸馏隐私审计** 进一步细化了大模型在资源受限和安全敏感场景中的可行路径。

---

### 2. 联邦学习、网络感知与数字孪生  

| 论文 | 核心贡献 | 方法重点 | 关键实验 |
|------|----------|----------|----------|
| **Fed MobiLLM** (1) | 如上所述，针对移动端异构进行 **side‑tuning**。 | 同步聚合 → **异步** side‑network 训练，降低设备端负担。 | 实测在 4 类手机（CPU/GPU）上实现 5× 加速。 |
| **PANAMA** (2) | 引入 **网络感知 MARL** 在数字孪生（DT）环境中进行 **多智能体路径规划**。 | **CTDE** + **异步 actor‑learner**；采用 **Priority Asymmetry** 让高优先级智能体获更快通信资源。 | 与 MAPF 基准（e.g., CBS, ECBS）相比，收敛速度提升 30%+，成功率在大规模 DT 场景中提升 15%。 |
| **Structure‑Preserving Digital Twins** (17) | 将 **有限元外形式（FEEC）** 与 **条件神经网络** 结合，实现 **结构保留** 的实时数字孪生。 | 条件注意力学习 **Reduced FE Basis** + **非线性守恒律**；可在 **0.1 s** 完成 10⁸ 倍加速的推断。 | 在 **电池热失控**、**冲击流体** 等高维仿真上保持 ≤ 1% 误差。 |
| **Differentiable Adaptive Kalman Filtering via OT** (25) | 首次将 **Optimal Transport** 引入 **自适应 Kalman** 的在线噪声漂移校正。 | 通过 **一步预测测量似然** 与 **OT 距离** 构建可微分成本，实现 **无标签** 在线更新。 | 在 **NCLT** 实际轨迹上相较于经典自适应 KF 降低 RMSE 12%。 |
| **Discovery Learning** (18) | 将 **主动学习 + 物理导向 + 零样本** 融为 **Discovery Learning**，在电池寿命预测中实现 **98% 时间、95% 能耗** 的节约。 | 从历史电池设计中抽取 **知识图谱**，主动挑选最具信息量的实验；利用 **物理约束网络** 进行零标签预测。 | 在 123 份大型电池上测试：MAE 为 7.2%，远优于传统数据驱动模型（MAE≈15%）。 |
| **TLCCSP** (22) | 引入 **时间滞后交叉相关** (SSDTW) + **对比学习 Encoder**，提升多序列预测。 | SSDTW 捕获 lag‑correlation；对比学习近似距离，削减计算 99%。 | 在天气、股票、房地产数据中，MSE 分别降低 16%/10%/21%。 |

**综述**：本日的**联邦/网络感知**研究聚焦于 **异构计算资源的协同**（Fed MobiLLM）与 **网络资源调度**（PANAMA）之间的交叉；**数字孪生**方向通过 **结构保留** 与 **自适应滤
