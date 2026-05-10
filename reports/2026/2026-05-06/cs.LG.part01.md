# 2026-05-06 · cs.LG · Part 1/1

> 论文数：147 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑06 cs.LG（机器学习）每日研究动态报告**  
（共 147 篇论文，全部基于摘要内容撰写，未做任何推断或捏造）

---

## 1. 总体概览

本日的 cs.LG 论文呈现出 **七大热点方向**：

| 序号 | 热点方向 | 代表性主题 | 关键技术/模型 |
|------|----------|------------|----------------|
| 1 | **表格（Tabular）基础模型 & 标签偏移** | TabPFN、DistPFN、ITBoost、ITBoost、DistPFN‑T | 测试时后验校正、信息‑理论信任度、最小描述长度 |
| 2 | **大模型训练与对齐（LLM）** | MACRO、Anchored Learning、O SAQ、Diff‑NPO、CRAFT、EP‑GRPO、UE‑DPO、Threshold‑Guided、Power‑Self‑Distillation | Riemannian 约束优化、锚点 KL‑trust‑region、低位量化、对齐奖励函数、批量归一化约束 |
| 3 | **Transformer 与几何/复杂度控制** | 复杂度控制关键窗、初始化尺度、权重衰减、Residual‑Geometry 连续性 | 训练窗口洞察、残差流动、几何连续性、残差尺度 |
| 4 | **图神经网络与图基石模型** | GraphPI、HeterSEED、ALL‑IN、Graph‑SND、CopyCop、SPHERE、AIR‑MoE、AX‑MoE | 蛋白质推断、语义‑结构解耦、特征空间对齐、稀疏聚合、归属验证 |
| 5 | **因果 / 逆向建模与反事实** | NM‑TM‑SCM、CausalInverter、Counterfactual‑Dyna、Counter‑Dyna、Diff‑NPO、CausalInverter、Causal‑Adversarial、NO‑S → **非单调三角结构因果模型** | 机制可逆性、上下文无关逆传输、去噪正则化、游戏化反事实 |
| 6 | **高效推理、量化、解释性** | OSAQ、FAA​ST、Quadrature‑TreeSHAP、i‑t‑exp、Quantile‑Free UQ、OSAQ、OSQ | 自适应加权、快速权重、数值稳健的 Shapley、无量化阈值 |
| 7 | **科学机器学习（物理与控制）** | PINNs、Diff‑Chemistry、Dream‑MPC、FLUID、ELVIS、GANO、MuFiNNs、Bilinear Mamba‑Koopman, 以及 Video‑to‑PDE | 受限微分方程、时不变/时变 Koopman、连续时间控制、长视野 MPC、图像‑PDE 推断、层次多保真学习 |

> **交叉趋势**：  
> - **对齐 + 量化**：OSAQ 与 MACRO 同时关注模型安全性与硬件效率。  
> - **因果 + 反事实 + RLHF**：DEPO、Diff‑NPO、CausalInverter 将因果推断与人类偏好优化结合。  
> - **几何 + 稀疏专家**：SPHERE、AIR‑MoE、SPM 通过可微几何约束提升 MoE 的可塑性。  
> - **联邦 + 隐私 + 大模型**：FL‑Sailer、FedQual、KFCA 把隐私约束嵌入到大模型训练/推理链路。

下面对每个方向的 **代表性工作** 及 **所有论文核心贡献** 进行细致梳理。

---

## 2. 代表性工作与核心贡献

### 2.1 表格基础模型与标签偏移（1‑4、34、65）

| 编号 | 论文标题 | 关键贡献 & 方法 |
|------|----------|-----------------|
| **[1]** | *Mitigating Label Shift in Tabular In-Context Learning via Test‑Time Posterior Adjustment* | 提出 **DistPFN**：在不改动模型结构、亦不进行再训练的前提下，对 TabPFN 预测的后验概率进行 **训练先验下调 + 预测后验上调**。DistPFN‑T 进一步加入 **温度标度** 依据先验‑后验差异自适应调节。实验证明在 250+ OpenML 数据集上显著抑制标签偏移导致的多数类过拟合。 |
| **[34]** | *ITBoost: Information‑Theoretic Trust for Robust Boosting* | 将 **最小描述长度（MDL）** 用于残差轨迹的复杂度度量，识别不可信的噪声标签并在 Boosting 过程中 **下权**。在噪声标签流行的表格基准上取得更稳健的泛化，同时在洁净数据上不牺牲表现。 |
| **[65]** | *Breaking the Quality‑Privacy Tradeoff in Tabular Data Generation via In‑Context Learning* | 首次将 **DiffICL** 视为 **in‑context learning** 的生成任务：利用在大规模数据上预训练的 Tabular 结构先验，在少量上下文中直接推断分布，避免了对每个数据集重新训练导致的隐私泄露。实验表明在 14 套真实表格上既提升生成质量，又显著降低记忆化风险。 |
| **[4]** | *\(p\)-adic Manifold Learning and Benchmark Tasks from Impartial Games* | 提出 **\(p\)-adic 流形学习** 概念并给出基于 **\(p\)-adic 度量** 的学习算法。构造了源自 **impartial games**（如 Nim）的基准任务，为离散数论几何在机器学习中的实验提供了第一批数据。 |
| **[33]** | *Feature importance analysis for patient management decisions* | 对 4 486 例心脏术后患者的 335 项实验室检查与 407 项药物决策进行 **特征重要度** 统计，展示在少数关键特征下即可高度预测医生的决策，强调表格特征稀疏性对模型解释的价值。 |
| **[31]** | *Threshold‑Guided Optimization for Visual Generative Models* | 将 **KL‑正则对齐目标** 重新表述为 **阈值比较**，在仅有标量评分的情境下实现高效的视觉生成模型对齐，提供一种无需成对偏好样本的对齐途径。 |

**趋势解读**：表格模型正从 **“一次性大模型” → “可调后验/信息‑理论调节”** 路径演进，关注点从 **精度** 转向 **标签噪声鲁棒性、隐私保护、可解释性**。

---

### 2.2 大模型训练、对齐与稳健（9‑13、30‑33、38‑43、54‑62、78‑80、97‑100、109‑112、115‑119、123‑124、128‑130、136‑138）

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **[9]** | *Demystifying Manifold Constraints in LLM Pre‑training* | 设计 **MACRO**：单循环 **Riemannian 优化器**，在保持 **正交约束** 的同时解析收敛性。实验表明显式流形约束能够独立实现 **激活尺度控制 + 旋转平衡**，替代传统 RMSNorm 与权重衰减。 |
| **[12]** | *Stabilizing LLM Supervised Fine‑Tuning via Explicit Distributional Control* | **Anchored Learning**：在离线 SFT 中引入动态 **锚点分布**，将全局 KL‑漂移分解为 **局部信任域** 更新，提供线性 KL 上界保证兼顾 **收益‑稳定性** 权衡。 |
| **[13]** | *CRAFT: Counterfactual‑to‑Interactive Reinforcement Fine‑Tuning for Driving Policies* | 将 **反事实优势** 作为密集代理，与 **在线交互残差** 结合，实现闭环强化学习的高效微调。加入 **EMA 教师自蒸馏** 与 **不对称 KL** 正则，显著提升 Bench2Drive 上的闭环性能。 |
| **[14]** | *Automated Formal Proofs of Combinatorial Identities via Wilf‑Zeilberger Guidance and LLMs* | 通过 **WZ‑LLM** 将传统 **WZ 证明计划** 编译成 Lean‑4 可执行草图，然后让 LLM 完成子目标求解，实现 34% 的成功率提升。 |
| **[15]** | *Geometry‑Aware Neural Optimizer for Shape Optimization and Inversion* | **GANO**：端到端可微分框架，将 **自编码器** 形状嵌入、**去噪** 稳定化、**几何感知代理** 统一在一次潜空间循环中实现高效形状优化（最高 +55.9% 升阻比提升）。 |
| **[18]** | *Quadrature‑TreeSHAP: Depth‑Independent TreeSHAP and Shapley Interactions* | 将 **Path‑Dependent SHAP** 重写为 **高斯‑勒让德四点求积** 并利用 **Banzhaf 多项式**，实现 **深度无关**（8 次积分即可）且 **数值稳定** 的 Shapley 与任意阶交互解释，CPU / GPU 加速 1‑10×。 |
| **[19]** | *Gradient Scaling Effects in Adaptive Spectral PINNs for Stiff Nonlinear ODEs* | 发现 **IC 门**（指数 vs 线性）在 **自适应频谱 PINN** 中引入 **时变梯度尺度**，导致不同刚度区间下的收敛差异。实验提供了梯度尺度设计的经验法则。 |
| **[20]** | *FL‑Sailer: Efficient and Privacy‑Preserving Federated Learning for Scalable Single‑Cell Epigenetic Data Analysis* | 通过 **自适应 leverage‑score 抽样** 将基因特征维度削减 80%，并用 **不变 VAE** 去除技术噪声，实现跨机构 **联邦** 单细胞 ATAC‑seq 分析，收敛误差可控且比中心化训练更好。 |
| **[25]** | *Counter‑Dyna: Data‑Efficient RL‑Based HVAC Control using Counterfactual Building Models* | 在 **Dyna** 中使用 **反事实建筑模型（CSM）** 只预测受控状态子空间，显著降低所需交互数据至 **5 周**（原 6‑12 个月），并在 BOPTEST 上实现 5.3‑17% 能耗削减。 |
| **[30]** | *FAAST: Forward‑Only Associative Learning via Closed‑Form Fast Weights* | **一次前向传播即完成适配**：利用闭式快速权重把标签信息压入模型，无需记忆或上下文，适配时间下降 >90%，内存占用下降至 5%。 |
| **[31]** | *Threshold‑Guided Optimization for Visual Generative Models* | 将 KL‑对齐的 **“oracle baseline”** 替换为 **数据驱动全局阈值**，可直接对标量评分进行二分类对齐，提升几乎所有 Diffusion 与 Masked 生成模型的偏好匹配度。 |
| **[32]** | *Evidence‑based anomaly detection in clinical domains* | 使用 **贝叶斯网络** 等概率模型对患者管理决策进行异常检测，能够对术后心脏患者的异常决策进行 **事后评估**。 |
| **[33]** | *Feature importance analysis for patient management decisions* | 对 4 486 例术后患者的实验室/药物决策进行 **特征重要性** 统计，显示少数特征即可解释大部分决策行为。 |
| **[42]** | *Using Common Random Numbers for Simulation‑based Planning with Rollouts* | 将 **公共随机数** 引入回滚仿真，理论上可 **降低相对效用方差**，实验证明在 **养老金分配** 与 **Ludo** 游戏中显著提升决策质量。 |
| **[43]** | *OSAQ: Outlier Self‑Absorption Quantization* | 通过 **Hessian 零空间** 线性组合构造 **加性权重抑制**，在 2‑bit 量化时比 GPTQ 低 40% perplexity，且无需层间变换。 |
| **[45]** | *Knowledge‑Free Correlated Agreement for Incentivizing Federated Learning* | 在 **FL** 中提出 **KFCA**：在分类报告无真值、无公共测试集的前提下实现 **严格真诚** 的奖励机制，适用于 LLM adapter‑tuning 与 PCB 检测等实际任务。 |
| **[48]** | *Bilinear Mamba‑Koopman Neural MPC for Varying Dynamics* | 将 **Koopman** 与 **Mamba** 结构相结合，引入 **控制‑依赖耦合** 的双线性动力学，提升在 **时变** 与 **计划滞后** 场景下的 MPC 稳定性。 |
| **[50]** | *Unsat Core Prediction through Polarity‑Aware Representation Learning over Clause‑Literal Hypergraphs* | 通过 **极性分解** 与 **超图** 建模 SAT 公式，显式捕获 **正负文字互补** 关系，显著提升 **unsat‑core** 预测准确率。 |
| **[56]** | *Quantile‑Free Uncertainty Quantification in Graph Neural Networks* | 基于 **双头** 架构的 **QpiGNN**，直接优化覆盖率与区间宽度，无需量化阈值或后处理，提供 **渐近覆盖** 与 **宽度最优** 保证。
