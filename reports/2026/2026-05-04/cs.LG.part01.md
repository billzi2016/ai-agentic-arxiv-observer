# 2026-05-04 · cs.LG · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑04 cs.LG 当日研究动态报告**  
（共 90 篇论文，全文基于摘要，仅作客观归纳）

---

## Ⅰ 热点概览

| 热点方向 | 代表性论文 (编号) | 关键问题 / 目标 | 主流方法 | 实验/数据规模 |
|---|---|---|---|---|
| **1️⃣ 预训练几何与遗忘抑制** | 1, 18, 31 | 训练基模型几何对后续微调、量化、忘记的影响 | Sharpness‑Aware Minimization (SAM)、大学习率、短学习率退火；Sharpness‑Aware Forgetting (DURABLEUN‑SAF)；统计‑无损量化 (SLQ) | 参数 20 M‑150 M (1)；LLaMA‑3‑8B‑Instruct (18)；所有主流 LLM 4‑bit/INT4 (31) |
| **2️⃣ 深度网络几何/谱分析** | 2, 5, 46 | 用几何/谱工具刻画残差网络的 Jacobian 链、保证近似幂律谱 | Quotient‑geometric 估计、Cartan 坐标、GSA 证书；Isotropic Fourier Neural Operator (改进 FNO) | 各尺度 20‑150 层卷积/Transformer (2,5)；2‑D/3‑D PDE 基准 (46) |
| **3️⃣ 对抗安全与防御** | 3, 4, 16, 30, 36, 49, 55, 57, 70, 80, 82, 87‑88 | 检测/消除对抗样本、去除中毒、提升鲁棒性、纠正 RL‑VR 衰减、强化安全 | 噪声放大理论 + 自定义光谱损失 (3)；FAUN 对抗优化 + 短窗口更新 (4)；Manifold‑Constrained Adversarial Training (MCAT) (16)；二元奖励导致的“收缩”分析 (30)；Gradient‑Gated DPO (49)；Evidence‑Depletion 解决 slot‑collapse (55)；安全‑Decoupled Guidance Diffusion (57)；Hybrid Prompt Arithmetic (70)；Self‑Mined Hardness (82)；Adversarial Action Removal (87) 与结构阈值 (88) | 多数据集：ImageNet、MNIST、MetaMath、4‑bit 量化模型、RL 环境 (Atari、扑克、化疗等) |
| **4️⃣ 联邦学习、个性化 & 迁移** | 4, 11, 14, 23, 24, 37, 54 | 去除恶意更新、保留个人信息、在受限经验下提升学习、跨任务迁移 | FAUN、pFLAlign、EC‑HFRL、Graph Federated Unlearning、Meta‑RL、睡眠数据对非睡眠生物信号的预训练、FDRL‑PPO (联邦 RL) | 3‑5 个公开数据集 (CIFAR, FEMNIST, OpenML 等)；UAV 仿真、睡眠 PSG (100 例) |
| **5️⃣ 稀疏/混合专家模型路由** | 8, 12, 43, 62, 72‑73 | 从软到硬路由的极限、压缩稀疏注意力、动量‑Gaussian‑Kernel 注意力、动态‑Speculative decoding、子空间门控、级联 token 选择 | 边界层微积分 → O(τ^α) 收敛 (8)；Gaussian Kernel Attention (GKA) (12)；StreamIndex (43)；SpecKV 自适应 speculation length (62)；Gated Subspace Inference (72)；Cascade Token Selection (73) | 1‑4 B 参数 Transformer，序列长 2^20 (43)；多语言/视觉基准 (12,62) |
| **6️⃣ 对比学习理论** | 6 | 统一统计一致性、检索 AUC、对负样本数的标定 | 对比损失的校准不等式、上/下界分析 | 大规模 Vision‑Language 预训练 (CLIP‑style) |
| **7️⃣ 评价/度量框架** | 7, 75, 78, 81 | 稳定的人工评估、实例级代价、拓扑感知注意力、局部敏感度 | STABLEVAL (贝叶斯 Latent Item/Annotator 模型)；NEC (归一化超额代价)；拓扑‑Attention (persistent homology + Euler)；S‑RAS (局部可分辨信息) | 多语言模型评估、文本/图片/时间序列基准 |
| **8️⃣ 解释性 & 可解释特征归因** | 15, 17, 34, 65, 69, 77, 78, 85‑86 | 生成可信解释、控制激活曲率、无偏估计、神经元层级规则提取、噪声‑鲁棒性、拓扑解释 | MA‑GIG (潜在空间路径)；KAN 曲率正则 (17)；分布对齐游戏 unbiased estimator (34)；MechaRule (神经元‑级别规则)；AGM (归因‑引导遮蔽)；Pairwise 矩阵稀疏自编码器 (77)；PLACE (Persistent‑Homology 直接分类)；CDLinear (傅里叶子空间子空间)；Sign‑Muon (1‑bit矩阵感知优化) |
| **9️⃣ 量化 / 低位模型** | 18, 31, 62 | 低位量化对忘记、推理、推测的影响 | DURABLEUN‑SAF (Sharpness‑Aware Forgetting)；Statistically‑Lossless Quantization (SLQ)；SpecKV (自适应 speculation) | BF16 → INT4 量化恢复攻击 (18)；3.3‑4 bit LLM 任务‑无损 (31) |
| **🔟 领域应用与基准** | 9, 22, 24, 28, 29, 33, 38, 41, 45, 48, 50, 51, 52, 53, 58, 64, 68, 71, 74, 79, 84, 90 | AC‑OPF 代理、物理‑感知 PDE、财富管理、Z‑Domain 离散系统、社交媒体病毒预测、碳捕获优化、残差‑Gap‑Transformer 预测 AD、等 | LUMINA‑Bench (ACOPF)；VMLFN (Variational Matrix‑Learning Fourier)；Meta‑RL (财富管理)；ZNO (Z‑Domain Neural Operator)；ViralityNet (趋势交叉注意)；GP‑Perm (Permutation‑Invariant BO)；TCN‑RUL (预处理流水)；PINN‑Greenhouse (耦合 PINN)；HARMES (多模态 HAR)；Select‑Prediction‑From‑Agreement (选择性分类)；Conditional Design for Vis‑NIR (化学光谱)；CARD (Radix‑Decomposition free‑energy)；SMX (光谱模型解释)；MSMixer (多尺度 MLP)；PLACE (拓扑‑持久同调分类)；TCD‑Arena (因果发现鲁棒性)；ADaCoRe (EEG 连续学习压缩)；Pose‑Tracking (方向 Kalman)；RMG 线性函数近似 (多代理鲁棒 Markov Game)；MPCS (多塑性持续学习)；Sobolev 近似界 (Neural Operator)；残差‑Gap‑Transformer (AD 进展) | 多种真实或合成基准，覆盖能源、化学、医学、金融、机器人等 |
| **11️⃣ 训练监控 & 资源效率** | 59, 63, 85‑86 | 检测层级训练不足、低位模型监控、参数压缩、通信效率 | 层‑wise peeling (59)；混合精度信息瓶颈 (63)；FFT‑对角化层 (85)；Sign‑Muon 1‑bit分布式优化 (86) | Transformer 2‑4 B 参数 (59)；双模态情感检测 (63)；ResNet‑50 / GPT‑2 / GPT‑J (85‑86) |
| **12️⃣ 强化学习新范式** | 13, 14, 24, 32, 36, 42, 54, 57, 60, 66, 71, 87‑89 | 知识复用、经验受限、元强化学习、闭环 CO₂ 控制、偏好投毒、部分可观测化疗、移动众包、对安全的 RL、SHAP‑驱动配置、生成控制策略、动作消失与崩溃 | PRISMA 系统综述 (13)；EC‑HFRL (层级联邦)；Meta‑RL (财富管理)；历史‑Conditioned RL (CO₂)；BAL‑A / BMP‑A (偏好投毒)；Rec‑TD3 (化疗)；FDRL‑PPO (移动众包)；SDGD (安全‑Decoupled Guidance)；SHAP‑RL 通用分析 (60)；OGPO (全参 finetune GCP)；Adversarial Action Removal (87) / Structural Threshold Collapse (88)；RNN Action Encoding (89) | 多任务强化学习基准 (Atari、扑克、化疗、CO₂、机器人等) |

> **整体趋势**  
> - **几何/谱视角成为解释深度网络的统一语言**（2、5、46、84），并直接指导 **更稳健的预训练与量化**（1、18、31）。  
> - **对抗安全与忘记/去学习** 交叉出现：从噪声放大（3）到联邦去学习（4、23）再到量化恢复攻击（18）形成完整闭环。  
> - **联邦/个性化学习不断细化**：从仅去除恶意更新（FAUN）到 **梯度对齐**（pFLAlign）以及 **经验受限层级联邦**（EC‑HFRL），表明 **“参与度不等于性能提升”** 已成共识。  
> - **稀疏专家路由与轻量注意力**（8、12、43、62、72‑73）在 **大模型压缩、推理加速** 中获得大量实证，提供 **软→硬、0‑1、采样‑推测** 的系统性理论与实现。  
> - **评估方法从多数投票走向“争议感知”**（STABLEVAL、NEC、S‑RAS），强调 **不确定性、标注分歧与鲁棒性** 必须显式建模。  
> - **解释性技术同样进入“结构化”阶段**：从 **潜在空间路径**（MA‑GIG）到 **神经元‑层级规则**（MechaRule）再到 **拓扑‑持久同调**（PLACE），各种“**结构约束**”正被用于约束解释的可解释性与可信度。  
> - **低位量化与忘记的交叉**（DurableUn、SLQ）显示 **量化不再是单纯压缩手段**，而是 **安全/隐私评估的关键维度**。  
> - **跨领域基准快速增长**：LUMINA‑Bench、VMLFN、CARD、SMX、TCD‑Arena 等提供 **统一评估协议**，为下一轮跨任务迁移研究奠定基础。

---

## Ⅱ 主题细分与代表性工作

### 1️⃣ Sharpness‑Aware Pretraining 系列
| 编号 | 贡献 | 方法细节 | 实验 |
|---|---|---|---|
| **1** | **Sharpness‑Aware Pretraining (SAM、 大 LR、 短 LR‑anneal)** 可在 20 M‑150 M 参数模型上降低 **≤80 %** 的灾难性遗忘，且在 **MetaMath** 微调后可减少 **31 %** 忘记，在 **4‑bit** 量化后降低 **40 %**。 | 对预训练目标加入 **SAM** 或 **大学习率**、**缩短退火**，从几何上逼近 **平坦极小点**。 | 5 个下游数据集（包括语言、视觉） + OLMo‑2‑1B checkpoint 实验 |
| **18** | **DurableUn‑SAF**：在 **INT4** 量化后恢复被“忘记”的数据，提出 **Sharpness‑Aware Forgetting** 目标并使用 **Straight‑Through Estimator** 通过 INT4 四舍五入进行梯度回传。 | 通过 **FA‑RA‑Q‑INT4** 三难困境曝光量化恢复攻击 (QRA)；在 **LLaMA‑3‑8B‑Instruct** 上对 7
