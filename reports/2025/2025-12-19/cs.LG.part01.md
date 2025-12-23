# 2025-12-19 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑19 cs.LG 每日研究动态报告  

**报告撰写原则**  
- 完全基于每篇论文的标题与摘要，严禁捏造、推断或添加未出现的信息。  
- 保留所有专有名词、模型名称、数据集名称、方法名称（英文原词）不做翻译。  
- 结构化、层次分明，力求覆盖 65 篇论文的核心贡献、方法特点、任务场景与实验对象。  
- 对同一研究方向的多篇工作先给出共性概括，再逐篇指出差异与亮点。  
- 兼顾专业读者与非专业读者的可读性，适当加入科普式解释。  

---

## 1️⃣ 热点主题概览

| 方向 | 涉及论文 (编号) | 关键技术/模型 | 主要任务/应用 |
|------|----------------|---------------|---------------|
| **分布式学习 & 多臂赌博 / 强化学习** | 1、6、18、37、30 | SMILE、GBSM、独立 Proximal Policy Optimisation、FedSARSA、扰动鲁棒收敛分析 | 稳定频谱共享、跨 MDP 状态相似度、长时段电力市场设计、联邦强化学习、分布式算法在噪声/扰动下的收敛 |
| **PDE 求解、算子学习与非局部动力学** | 2、8、21、31、45、46、56、29、35 | BumpNet、MINPO、BiLSTM‑VAE / BiLSTM‑Transformer、Alternating Easy‑Hard PINN、RRFF‑FEM、少样本卷积神经算子、B2B⁻¹、DiPaNet、Polyharmonic Cascade | 物理方程数值求解、非局部积分方程、螺栓合金蠕变、PINN 稳定性、噪声鲁棒算子学习、少样本 PDE、逆问题、连续网络理论 |
| **图神经网络、长程信息传播 & 时空预测** | 13、20、38、40、41、49、53、54、55、58、59、62、63、64 | Adaptive Graph Pruning、Lite‑STGNN、Spatially‑informed Transformer、ECHO、Easy Adaptation、HINT、Privacy‑unlearning benchmark、Probabilistic Digital Twin、VDMN、Grad、DominanceBench、DCCF、TIDES、Latent Sculpting | 交通流预测、长序列时间序列、空间感知自注意力、长程图传播基准、资源受限大模型适配、流量缺失填补、选择性忘记隐私、用户数字孪生、材料数字孪生、欺诈检测、文本‑图像生成失衡、跨模态假新闻、无线流量预测、零样本异常检测 |
| **大模型微调、鲁棒性、解释性 & 安全** | 11、14、15、33、39、43、44、47、48、50、51、65 | 内在可解释性判据、LLM‑SGA、AdvJudge‑Zero、TRAPO、LaLoRA、ID‑Text Complementarity、WFR‑SDE、CodeGEMM、LoRA/QLoRA、MoE‑TransMov、FedOAED、HSS 压缩 | XAI 统一判据、对抗鲁棒内容检测、LLM‑judge 攻击与防御、信任区间策略微调、低秩适应忘记抑制、简单 ID‑文本融合、几何采样流、量化 GEMM、轻量化微调、混合专家迁移动作预测、联邦去噪自编码器、层次稀疏‑低秩压缩 |
| **医学/生物安全、诊断与风险预测** | 4、5、9、12、16、17、52、61、68（已合并至 9） | 多模型 EV 充电负荷预测、SHARP‑QoS、MATCH‑AD、R‑EMID、M2RU、meval、ECG‑FM、CVAE 合成临床记录 | 电动汽车充电需求、QoS 预测、阿尔茨海默诊断、角色扮演模型泛化、边缘持续学习、细粒度模型性能分析、心律失常检测、心血管风险预测增强 |
| **其他创新方法** | 22、24、25、27、28、30、32、34、36、42、45、57、60、66（已合并至 31） | SafeBench‑Seq、Weighted KG, Knowledge Gradient、GreedySnake、SRPL、Stitching、算法扰动收敛、SCOPE、Scatter‑Radiation NN、YOTO、CDL、DeepShare、TraCeR、FOTON、 ... | 低风险蛋白危害分类、约束感知贝叶斯优化、SSD‑offloaded LLM 训练调度、预测安全表征、模型拼接、算法在扰动下的收敛、序列干预优化、散射辐射场估计、一次性基因子集选择、可校准的模糊标签学习、跨层 ReLU 共享、时序生存分析、前向仅训练、 … |

> **总体趋势**  
1. **“从单模型到统一框架”**：多篇工作（如 BumpNet、MINPO、B2B⁻¹、DiPaNet、HSS）在同一基础上提供多任务（求解、算子学习、逆问题）统一化方案。  
2. **“几何/结构先验的显著回归”**：Diffusion‑Maps KRR、Spatially‑informed Transformer、WFR‑SDE、RRFF‑FEM 等把几何或物理先验直接嵌入学习器，提升长期预测与噪声鲁棒性。  
3. **“分布式/联邦学习的可解释化与鲁棒性”**：SMILE、FedSARSA、FedOAED、Adaptive Graph Pruning 等均在通信受限、异构数据环境下实现了理论收敛或显著减流量。  
4. **“大模型微调的资源与安全双重考量”**：从 LaLoRA 的忘记抑制，到 CodeGEMM 的低位量化 GEMM，再到 HSS 的稀疏+低秩压缩，显示了在边缘、服务器甚至 API‑only 场景下的微调新路径。  
5. **“跨模态与长程信息的系统化评估”**：ECHO、Grad、DominanceBench、TIDES 等新基准明确了长期依赖、跨模态冲突与空间长程交互的瓶颈，为后续模型设计提供了量化依据。  

下面对每一个热点方向进行详细展开，按共性概括后逐篇罗列核心贡献与实验要点。

---

## 2️⃣ 细分方向与代表性工作

### 2.1 分布式学习、带约束的多臂赌博 & 跨 MDP 状态相似度

| 编号 | 题目 | 关键贡献 | 方法/算法 | 实验与验证 |
|------|------|----------|-----------|------------|
| **1** | Distributed Learning in Markovian Restless Bandits over Interference Graphs for Stable Spectrum Sharing | 首次在 **休眠随机（restless）马尔可夫** 信道模型下，实现 **全局 Gale‑Shapley 稳定匹配** 的分布式学习 | 提出 **SMILE**（Stable Multi‑matching with Interference‑aware LEarning），统一 **restless bandit** 学习与 **图约束** 协调；证明 **对数 regret** 与 **全局最优** 收敛 | 在多种干扰图、不同信道数量的仿真中验证收敛、可扩展性与鲁棒性 |
| **6** | A Theoretical Analysis of State Similarity Between Markov Decision Processes | 建立 **GBSM（Generalized Bisimulation Metric）**，完整证明 **对称性、跨 MDP 三角不等式、同空间距离界**，并基于此给出 **策略迁移、状态聚合、采样估计** 的更紧上界 | 形式化 **GBSM**，推导样本复杂度闭式表达式 | 数值实验验证在多 MDP 场景下的度量质量与理论界的匹配 |
| **18** | Assessing Long‑Term Electricity Market Design… using Multi‑Agent Reinforcement Learning | 用 **独立 Proximal Policy Optimization** 模拟发电公司在 **长期电力市场** 中的投资决策，评估不同拍卖、补贴等政策对 **脱碳与价格波动** 的影响 | 多智能体 RL、超参数搜索保证 **竞争行为** 的市场均衡 | 在简化的意大利电力系统上，对比多种竞争度、政策情景，展示市场设计对脱碳路径的关键作用 |
| **37** | Convergence Guarantees for Federated SARSA with Local Training and Heterogeneous Agents | 为 **FedSARSA**（联邦 SARSA）提供 **线性速度提升** 的收敛证明，首次给出 **样本复杂度** 与 **通信复杂度** 的上界，量化 **本地转移/奖励异构性** 的影响 | 基于 **多步误差展开** 的新分析框架 | 在离散 RL 环境中对比 FedSARSA 与基线，验证理论收敛速率 |
| **30** | A Systems‑Theoretic View on the Convergence of Algorithms under Disturbances | 将 **扰动/噪声** 视为外部系统，利用 **逆 Lyapunov 定理** 推导 **算法在扰动下的收敛速率**，可直接套用到 **分布式学习、差分隐私、通信约束** 等场景 | 统一的系统‑理论框架 + 关键不等式 | 示例性分析包括 **SMILE** 的通信受限、机器学习的泛化扰动等，展现理论的通用性 |
| **24** | Bayesian Optimisation: Which Constraints Matter? | 为 **带解耦约束的黑箱优化** 引入 **Knowledge Gradient** 的约束‑感知变体，仅评估可能 **绑定的约束**，显著降低评估成本 | 新的 **KG‑type acquisition** 设计 | 在合成与真实约束优化基准上超过现有方法 |

**共性**：这些工作全部聚焦 **“在受限/分布式环境中保持理论最优或近似最优”**，通过 **图结构、度量理论或多智能体协同** 实现 **鲁棒、可伸缩** 的学习。  

**创新点对比**  
- **SMILE** 把 **restless bandit** 与 **图匹配** 直接耦合，首次提供 **全局 Gale‑Shapley 稳定性** 的理论保证。  
- **GBSM** 将 **bisimulation** 从单 MDP 扩展到 **任意 MDP 对**，并给出 **更紧的迁移/聚合界**。  
- **FedSARSA** 在 **联邦强化学习** 场景下提供 **局部更新** 的收敛分析，是首个针对 **SARSA** 的完整理论。  
- **Bayesian Optimisation** 通过 **约束选择** 实现 **样本效率** 的突破，针对实际中约束多数为非绑定的情况。  

---

### 2.2 PDE 求解、算子学习与非局部/逆问题

| 编号 | 题目 | 关键贡献 | 方法/模型 | 实验/数据 |
|------|------|----------|-----------|-----------|
| **2** | BumpNet: A Sparse MLP Framework for Learning PDE Solutions | 提出 **BumpNet**，一种 **基于稀疏 MLP 的基函数展开** 框架，实现 **mesh‑less** PDE 解算并可与 **PINN、EDNN、DeepONet** 组合 | 参数化 **sigmoid** 基函数 + **稀疏剪枝**；理论证明 **通用逼近**（函数/算子） | 多种 PDE（线性、非线性）实验显示 **高效、精确** |
| **8** | MINPO: Memory‑Informed Neural Pseudo‑Operator | 首次提供 **统一神经伪算子** 能够直接学习 **非局部积分算子**（包括分数阶 PDE）并逆向重构解场 | **KAN** 或 **MLP** 编码器 + **非局部一致性损失** | 与 **A‑PINN、fPINN、A‑PIKAN、fPIKAN** 对比，在 **核类型/维度** 多样的 IDE 上显著提升 |
| **21** | Deep Learning‑Based Surrogate Creep Modelling in Inconel 625 | 用 **BiLSTM‑VAE**（不确定性）和 **BiLSTM‑Transformer**（长程注意）构建 **蠕变应变** 的快速代理模型 | 训练于 **ANSYS** 生成的 10 000 h 高温蠕变数据 | 预测误差显著低于 FEM，秒级推断速度提升 1 000‑倍 |
| **31** | More Consistent Accuracy PINN via Alternating Easy‑Hard Training | 探索 **easy‑hard 交替训练** 以兼顾 **硬优先级** 与 **易优先级** 的 PINN 采样策略，提升 **稳健性** 与 **误差一致性** | 在 **梯度** 与 **残差** 两类样本上交替优化 | 多种高维/非线性 PDE 上相对 L2 错误达到 **10⁻⁵‑10⁻⁶** 级别 |
| **45** | Regularized Random Fourier Features and Finite Element Reconstruction for Operator Learning in Sobolev Space | 引入 **RRFF‑FEM**，利用 **学生 t 分布** 随机特征 + **频率加权 Tikhonov 正则化**，在 **Sobolev 空间** 中学习算子，提供 **噪声鲁棒性** 与 **数值稳定性** | 理论上 **特征矩阵奇异值上界**，训练样本规模 **m log m** 即可保证良好条件 | 对 **Navier‑Stokes、Darcy、Helmholtz** 等基准 PDE 实验表明 **训练时间** 大幅下降，精度仍可比核心核/神经算子 |
| **46** | Convolutional‑neural‑operator‑based Transfer Learning for Solving PDEs | 将 **卷积神经算子 (CNO)** 用于 **few‑shot** PDE 求解，通过 **预训练 + 参数调节**（Fine‑tune / Low‑Rank / Neuron Linear Transformation）实现 **快速迁移** | 实验覆盖 **Kuramoto‑Sivashinsky**, **Brusselator**, **Navier‑Stokes** | **Neuron Linear Transformation** 在少样本情形下表现最佳 |
| **56** | Learning Generalizable Neural Operators for Inverse Problems | 提出 **B2B⁻¹**（Basis‑to‑Basis Inverse Operator）框架，先学习 **输入/输出空间的基函数**，再在系数空间上训练 **逆映射**；兼容 **确定性、可逆、概率** 三种模式 | 通过 **系数空间** 对 **噪声** 实现隐式去噪 | 在 **6** 个逆 PDE 基准（含新数据集）上显著提升 **重构** 与 **不确定性捕获** |
| **29** | A Unified Representation of Neural Networks Architectures | 将 **无限宽/深** 网络视为 **Distributed Parameter Neural Network (DiPaNet)**，统一 **CNN、ResNet、Neural ODE** 等结构的 **同质化/离散化** 视角 | 推导 **近似误差** 与 **离散误差** 关系 | 为 **神经场** 与 **积分微分方程** 的统一建模提供理论基础 |
| **35** | Polyharmonic Cascade | 通过 **多层多项式 (polyharmonic) spline** 级联实现 **全局光滑** 的深度学习模型；训练采用 **一次性线性
