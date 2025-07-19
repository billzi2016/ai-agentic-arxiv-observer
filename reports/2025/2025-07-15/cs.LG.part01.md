# 2025-07-15 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑15 **cs.LG** 研究动态报告  
（共 69 篇论文，全文基于摘要撰写，未作任何捏造或推断）

---  

## Ⅰ. 本日热点方向概览  

| 热点方向 | 主要研究议题 | 代表性论文（标题） |
|----------|--------------|-------------------|
| **1. 物理感知 / 科学计算与 PINN 系列** | 将物理先验嵌入神经网络、加速数值模拟、提供可靠不确定性估计 | GALDS、Physics‑Informed Neural Networks For Semiconductor Film Deposition: A Review、Einstein Fields、Residual Guided Training for Physics‑Informed Transformer、Langevin Flows for Modeling Neural Latent Dynamics |
| **2. 大语言模型（LLM）高效微调、压缩与对齐** | 小模型适配、低秩适配 (LoRA) 自动调节、量化误差补偿、激活 steering、模型对齐的公平性 | AdaMuon、FOEM、AirLLM、Stochastic Policy Synchronization (APS) & ClusterEnv、Fairness Reward Model、Mixture of Experts in Large Language Models |
| **3. 强化学习（RL）可扩展性与新算法** | 分布式环境执行、路径梯度、对抗偏好学习、策略同步、无梯度 RL | ClusterEnv、Relative Entropy Pathwise Policy Optimization (REPPO)、Adaptive Policy Synchronization (APS)、Turning Sand to Gold、Reinforcement Learning from Adversarial Preferences, Local Pairwise Distance Matching |
| **4. 对抗鲁棒性与模型安全** | 对抗性“失学习”、隐形对抗攻击、GNSS 欺骗检测、模型退化的法律情景 | How to Protect Models against Adversarial Unlearning?、Crafting Imperceptible On‑Manifold Adversarial Attacks for Tabular Data、Real‑Time Bayesian Detection of Drift‑Evasive GNSS Spoofing、Misalignment from Treating Means as Ends |
| **5. 数据中心化与隐私 / 联邦学习** | 低秩/量化梯度、差分隐私、零知识证明、数据分布度量、数据增强 | Quantized Rank Reduction、ZKP‑FedEval、D3FL、Quantized Rank Reduction、A Distance Metric for Mixed Integer Programming Instances |
| **6. 图神经网络（GNN）与结构化学习** | 动态图生成、实时边构造、药物‑靶点预测、子图生成、特征初始化 | GATE、FLEX、GiG、Graph‑in‑Graph,  Subgraph Generation for Generalizing on OOD Links、Graph Neural Networks Powered by Encoder Embedding |
| **7. 任务‑特化的深度学习应用** | 神经元输运、光谱序列解码、星耀预测、医学影像、时序预测、手术住院时长等 | GALDS、Diffusion Decoding for Peptide De Novo Sequencing、StellarF、SurgeryLSTM、Leveraging Advanced Machine Learning to Predict Turbulence Dynamics、LogTinyLLM |
| **8. 优化理论、收敛性与采样效率** | 大步长 GD、SGD 最后迭代、稀疏动力学识别、激活函数对任务的影响 | Gradient Descent on Logistic Regression: Do Large Step‑Sizes Work with Data on the Sphere?、Fast Last‑Iterate Convergence of SGD in the Smooth Interpolation Regime、Sparse Identification of Nonlinear Dynamics with Conformal Prediction |
| **9. 生成式模型在设计与材料** | 分子构象生成、轮胎结构、条件生成 | Torsional‑GFN、Deep Generative Methods and Tire Architecture Design、Generative Click‑through Rate Prediction、Synthetic Tabular Data Generation Survey |
| **10. 解释性、因果发现与因果推理** | 因果发现、神经符号推理、因果边界、跨任务公平 | Gradient Regularization‑based Neural Granger Causality、Neurosymbolic Reasoning Shortcuts under the Independence Assumption、Turning Sand to Gold、Guiding LLM Decision‑Making with Fairness Reward Models |

> **整体趋势**：  
> 1. **跨学科融合** 日益显著，物理先验、天体物理、医学、生物信息等都在机器学习模型中直接嵌入；  
> 2. **模型压缩与适配** 成为主流——从量化误差的细粒度补偿 (FOEM) 到自适应 LoRA (AirLLM) 再到小模型的结构化微调 (Domain‑Adaptive SLM)；  
> 3. **强化学习的可扩展化** 趋向分布式、无梯度以及利用因果信息提升样本效率；  
> 4. **安全与合规** 议题被系统化：从对抗“失学习”到基于零知识证明的联邦评估，再到对奖励函数误设的对齐分析。  

---  

## Ⅱ. 代表性工作细分（按方向聚类）

### A. 物理感知与科学机器学习  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **1** (GALDS) | 提出 **Graph‑Autoencoder‑based Latent Dynamics Surrogate**，在神经树几何上实现材料输运的 10 倍加速，误差 < 8%。 | 将 **图自编码器** 编码几何、速度、浓度到潜空间，再用 **Neural ODE** 预测动力学；避免 RNN 累积误差。 | 在 8 条未见几何和 4 条异常输运案例上评估。 |
| **8** (PINNs Review) | 系统回顾 **Physics‑Informed Neural Networks** 在半导体薄膜沉积中的应用，梳理趋势、局限与研究空白。 | 讨论 **微分方程约束、偏微分方程嵌入、误差可解释性** 等技术；提出将 **PINN** 与工业数字孪生深度融合的路线图。 | 通过对化学气相沉积 (CVD) 与物理气相沉积 (PVD) 过程的文献调研。 |
| **46** (Einstein Fields) | 用 **神经张量场**（Neural Tensor Fields）压缩四维数值相对论模拟至数千倍存储，误差在 5‑7 位小数；自动微分直接得到度量张量的导数。 | 将 **隐式神经网络** 参数化 **度量张量**，实现 **mesh‑agnostic**、高精度求导；开源 JAX 库。 | 在数个广义相对论基准上验证存储与求导优势。 |
| **69** (Residual‑Guided PINN) | **残差‑导向 GAN** 与 **Transformer Decoder‑only** 结合，自动聚焦高残差区域，加入因果惩罚实现时间因果性。 | 采用 **GAN** 动态采样残差热点，**自回归 Transformer** 捕获时序；显著降低 MSE（最高 3‑order）在 Allen‑Cahn、Klein‑Gordon、Navier‑Stokes。 | 对标传统 PINN、DeepONet 等基准。 |
| **43** (LangevinFlow) | 在 **变分自编码器** 潜空间中引入 **欠阻尼 Langevin 动力学**，建模神经群体的内在振荡与噪声驱动。 | 物理先验：惯性、阻尼、学习的势函数（局部耦合振荡器网络）；使用 **Transformer Decoder**。 | 在合成 Lorenz 吸引子与 NLB 数据集上，提升 **bits / spike** 与行为解码准确率。 |

> **值得关注的趋势**：从“把物理方程写进损失”逐步转向 **把物理动力学直接嵌入模型结构**（如 LangevinFlow、Einstein Fields），以及 **自适应残差聚焦**（Residual‑Guided PINN）形成新的“物理‑感知‑自适应”范式。

### B. 大语言模型的压缩、适配与对齐  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **2** (Domain‑Adaptive SLM) | 采用 **Encoder‑Decoder 小语言模型** 进行层级化税码（HSN、UNSPSC、NCM）序列预测；在层级依赖建模上优于平面分类器。 | **领域自适应** + **层级序列生成**；对比 **Decoder‑only / Encoder‑only** 架构。 | 在公开 HSN 数据集上实现显著提升。 |
| **15** (FOEM) | 首次在 **Post‑Training Quantization** 中显式加入 **一阶梯度项**，解决二阶 Taylor 假设失效问题。 | **First‑Order Error Matters**：通过梯度近似消除 Hessian 计算；兼容 **SpinQuant** 等高级技术。 | 在 Llama‑3‑8B、3‑bit 量化实验中降低 perplexity 17.3% 并提升 MMLU 2.3%。 |
| **13** (AdaMuon) | 引入 **元素级自适应 + 正交更新** 的 **AdaMuon** 优化器，在大模型上比 Adam 快 40% 以上。 | 两阶段：**第二动量估计** + **符号‑正交化**；RMS‑对齐保证学习率复用。 | 大规模实验（未细化模型）显示稳健加速。 |
| **42** (AirLLM) | **层次化扩散策略 + PPO** 为 LoRA **自适应秩配置** 生成决策；在噪声信道下传输成本显著下降。 | **PPO** 提供粗粒度秩向量，**DDIM** 细化到高分辨率；**Classifier‑Free Guidance** 保持奖励一致。 | 在不同 SNR 环境下的 LoRA 微调实验。 |
| **63** (Activation Steering) | 对 **Llama‑2** 系列研究 **Contrastive Activation Addition (CAA)** 效果随模型规模递减；负向 steering 效果更明显。 | 在 **残差流** 早‑中层添加对比方向，评估拒绝行为。 | 通过回答匹配任务量化。 |
| **31** (Fairness Reward Model) | 训练通用 **Fairness Reward Model**，对 LLM 推理链路进行公平性评分，提升高风险任务的公平性且不损失准确度。 | **弱监督+LLM 标注**，跨任务、跨模型迁移无需再训练。 | 在再犯率预测、社交媒体审核等任务上实现公平性提升。 |
| **22** (MoE Review) | 综述 **Mixture‑of‑Experts** 在 LLM 中的 **门控、层级稀疏、元学习** 等关键技术，指出专家多样性、校准与推理聚合的重要性。 | 系统化比较 **稀疏 MoE**、**层级 MoE** 等方案；提出未来 **多模态 MoE** 与 **真实部署** 挑战。 | 归纳现有文献，未提供新实验。 |

> **趋势**：从 **“更小的模型”**（Domain‑Adaptive SLM、AdaMuon）到 **“更聪明的压缩”**（FOEM、AirLLM）再到 **“更安全的对齐”**（Fairness Reward Model、Misalignment 讨论），形成“一体化的模型生命周期管理”链路。

### C. 强化学习的可扩展化与新范式  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **10** (ClusterEnv) | 引入 **DETACH** 模式的 **ClusterEnv**，将 `reset()` 与 `step()` 迁移至远程工作节点，实现 **Gymnasium** 接口兼容的分布式仿真。 | **Adaptive Policy Synchronization (APS)**：当本地策略与中心策略差距过大时才同步，显著降低通信。 | 在离散控制基准上验证同步效率。 |
| **16** (REPPO) | 将 **路径梯度** 与 **相对熵约束** 结合，推出 **Relative Entropy Pathwise Policy Optimization**，仅使用 **on‑policy** 轨迹训练 Q‑value。 | 通过 **Q‑model 纯 on‑policy** 加速收敛；提供 **3 大 GPU‑并行基准** 上的样本/时间/内存优势。 | 经验对比 PPO、TRPO，显示更高样本效率。 |
| **29** (Turning Sand to Gold) | 将 **Neyman‑Rubin 潜在结果框架** 引入 DRL，提出 **因果界 (Causal Bound)** 用于 **on‑policy** 损失约束；利用经验回放中保存的值网络输出。 | 利用 **事实损失界** 替代传统 **反事实** 估计；显著提升 **Atari** 与 **MuJoCo** 的奖励比例（最高 383%）。 | 对 DQN、SAC 等算法进行大规模实验。 |
| **33** (Local Pairwise Distance Matching) | 通过 **多维标度 (MDS)‑式配对距离** 的 **层局部损失**，实现 **无反向传播** 的 RL 训练。 | 每层在前向传播期间完成梯度‑自由更新；可选 **奖励引导**。 | 在标准 RL 基准中表现与 BP‑based 相当，且更稳定。 |
| **56** (Reinforcement Learning from Adversarial Preferences) | 在 **表格 MDP** 中引入 **偏好（Preference‑based MDP）**，使用 **Borda 分数** 作为奖励；给出 **Ω(T^{2/3})** 级别的 **regret** 上界。 | 两种算法：全局线性优化（占用大） 与 **policy‑optimization**（更高效） | 理论误差界，同时提供已知/未知转移的两种实现。 |
| **34** (SPaRK) | 用 **离线 PPO** 在 **LLM** 上训练 **Step‑wise Policy**，鼓励 **稀有工具使用**（8 种工具+CoT），提升多任务推理多样性。 | **稀缺‑优先** 探索策略 + **GPT‑4o** 判断器；对 **Llama‑3.1‑8B** 进行离线微调。 | 在 **MMLU‑Pro** 上实现与基线相当的成绩，且工具选择熵显著提升。 |

> **趋势**：强化学习正向 **“去中心化执行 + 局部自适应更新”** 迁移，**路径梯度** 与 **因果约束** 成为提升样本效率的新工具；同时 **LLM‑强化学习** 通过 **工具多样性** 进行行为探索成为热点。

### D. 对抗安全与模型可靠性  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **4** (Adversarial Unlearning) | 系统化分析 **恶意退学习** 对模型性能的破坏；提出 **保护方法** 抑制性能退化。 | 研究 **骨干模型、选取策略** 对攻击威力的影响；提供防御框架。 | 多模型实验验证防御有效性。 |
| **12** (On‑Manifold Tabular Attacks) | 使用 **混合输入 VAE** 构建 **潜在空间扰动**，保持统计分布；引入 **In‑Distribution Success Rate (IDSR)** 评价。 | 对 6 公开表格数据集、3 种模型展示 **低离群率、
