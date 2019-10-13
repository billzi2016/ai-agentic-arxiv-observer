# 2019-10-09 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑10‑09  cs.LG 研究动态报告（第 1 页 / 共 37 篇）**  

---  

## 一、热点主题概览  

| 方向 | 主要趋势 | 代表性工作 |
|------|----------|-----------|
| **强化学习（RL）** | ① **训练稳定性** 与 **回滚机制** 成为焦点；② **多目标 / 结构等价** 的 RL 框架用于化学逆设计、网络拥塞控制等实际任务；③ **近似重要抽样** 与 **兼容特征** 的新型策略提升策略更新的偏差‑方差权衡；④ **离线/异步** 学习与 **元学习** 交叉出现。 | Ctrl‑Z [2]、Sampled Policy Gradient [1]、Multiple‑objective RL for Inverse Design [3]、Policy Optimization Through Approximate Importance Sampling [12]、Compatible Features for Monotonic Policy Improvement [16]、MVFST‑RL [21]、MetaGenRL [24] |
| **生成模型与安全** | ① **Deepfake** 与 **对抗样本** 在金融、审计等非视觉领域的潜在威胁被首次系统化；② **Wasserstein GAN** 的度量误差分析推动更精确的生成评估；③ **生成式解释 / 逆向攻击** 成为解释性和隐私安全的双刃剑。 | Adversarial Learning of Deepfakes in Accounting [10]、How Well Do WGANs Estimate the Wasserstein Metric? [14]、Explaining image classifiers by removing input features using generative models [31]、Membership Model Inversion Attacks for Deep Networks [32] |
| **高效优化与算法** | ① **凸组合** 的贪心学习能够在不做大量超参数调优的情况下匹配或超越 Boosting、Random Forest；② **混合 ℓ₁,∞** 近端算子实现了 **数倍** 加速；③ **分布式原始‑对偶** 与 **无梯度、顺序鲁棒** 优化提出了新的通信‑延迟容忍方案；④ **低精度仿真** 框架为硬件‑感知训练提供了实用工具。 | Greedy Convex Ensemble [4]、The fastest ℓ₁,∞ prox in the west [5]、Straggler‑Agnostic and Communication‑Efficient Distributed Primal‑Dual Algorithm [29]、Derivative‑Free & Order‑Robust Optimisation [20]、Black‑box Optimizer with Implicit Natural Gradient [36]、QPyTorch [37] |
| **可解释性、责任归属与元学习** | ① **模型可解释**（如基于 MDL、Shapley、特征加权）在安全敏感领域得到强化；② **数据/算法责任** 的 **Shapley** 框架首次提供数学定义；③ **元强化学习** 通过学习目标函数实现跨任务迁移，显示出超出人类手工算法的潜力。 | An MDL‑Based Classifier for Transactional Datasets [6]、Who’s responsible? Jointly quantifying the contribution of the learning algorithm and training data [28]、MetaGenRL [24] |
| **特定行业应用** | ① **电力负荷/发电预测** 使用 **Ensemble Gaussian Process Regression** 达到周尺度的高精度；② **化学逆设计** 通过 **多目标 RL + Curriculum Learning** 解决 10 + 目标的难题；③ **网络拥塞控制** 引入 **异步 RL** 与 **延迟动作** 兼容的框架。 | Electric Load and Power Forecasting Using Ensemble Gaussian Process Regression [7]、Multiple‑objective Reinforcement Learning for Inverse Design [3]、MVFST‑RL [21] |

---  

## 二、详细论文梳理  

### 1. 强化学习（RL）  

| 编号 | 核心贡献 | 方法要点 | 实验/任务 |
|------|----------|----------|-----------|
| **[1] Investigation on the generalization of the Sampled Policy Gradient algorithm** | 对 **Sampled Policy Gradient (SPG)** 的 **泛化能力** 进行系统对比，评估其在 **离线** 与 **在线** 环境下的表现。 | SPG 通过 **在动作空间采样** 并利用 **critic** 估值，摆脱局部梯度限制；与 **CACLA**、**DPG** 同场对照。 | 两个连续控制环境，分别使用 **不同网络结构** 与 **on‑policy** / **experience replay** 两种数据流。 |
| **[2] Ctrl‑Z: Recovering from Instability in Reinforcement Learning** | 提出 **历史回滚**（保持训练过程的历史快照） + **统计显著性检验** 的 **模型不可逆恢复** 方法，显著提升 RL 在 **机器人连续控制** 上的 **鲁棒性** 与 **数据效率**。 | 在每一步训练后对 **性能下降** 进行 **假设检验**；若显著下降则 **回滚** 到最近的安全快照。 | 在 **6** 项 OpenAI‑Gym 连续控制基准上，Ctrl‑Z 超过 **DDPG** 5/6 环境；对 **TD3** 不产生性能退化。 |
| **[3] Multiple‑objective Reinforcement Learning for Inverse Design and Identification** | 将 **多目标 RL** 与 **Curriculum Learning** 融合，构建可同时满足 **21** 条化学属性的 **分子生成** 框架。 | ① 预训练生成网络 → ② 用 **RL** 调整策略，奖励为 **加权多目标**；③ **Curriculum Learning** 逐步加入目标提升鲁棒性。 | 在公开化学数据集上，**识别未知分子** 成功率 **83 %–100 %**（基线 0 %），显示对 **大规模目标集合** 的处理能力。 |
| **[12] Policy Optimization Through Approximate Importance Sampling** | 引入 **重要抽样 (IS)** 的 **近似目标**，实现 **偏差‑方差调节** 的 **策略优化**；在 **PPO** 框架中实现并提供理论偏差‑方差分析。 | 将 **IS** 的高方差问题通过 **近似函数** 平滑；该近似在 **KL‑约束** 与 **TRPO‑style** 更新之间提供连续插值。 | 在 **MuJoCo** 连续控制基准上，算法 **超越** 当前 **on‑policy** SOTA（如 PPO、TRPO）。 |
| **[16] Compatible features for Monotonic Policy Improvement** | 证明 **参数化 critic** 在 **兼容特征** 条件下 **不引入偏差**，并指出现有 **近端策略优化**（如 **PPO**）未利用该条件而导致隐式偏差。 | 推导 **兼容特征** 条件类似于 **Policy Gradient 定理**，适用于 **深度神经网络** 参数化的策略。 | 通过理论证明与小规模实验验证，对 **策略改进单调性** 给出新解释。 |
| **[21] MVFST‑RL: An Asynchronous RL Framework for Congestion Control with Delayed Actions** | 为 **QUIC** 传输层设计 **异步 RL** 框架，处理 **发送方延迟动作**，并结合 **离线校正**（off‑policy correction）提升带宽利用率。 | 使用 **非阻塞** 的动作选择 + **经验回放** + **延迟奖励校正**；实现 **MVFST‑RL** 开源。 | 在 **Pantheon** 仿真平台上，对比多种拥塞控制基准，显示 **更高吞吐** 与 **更低延迟**。 |
| **[23] Model‑Based Reinforcement Learning Exploiting State‑Action Equivalence** | 引入 **状态‑动作等价结构**（transition 概率相似）来 **压缩置信集**，从而在 **UCRL2** 基础上提出 **C‑UCRL**，在已知等价类时 **降低 regret** 为 **√(SA/C)**。 | 两种情形：① **已知** 等价结构 → 构造 **等价感知置信集**；② **未知** → **ApproxEquivalence** 算法近似发现等价类。 | 在 **随机 MDP** 与 **真实 ergodic MDP** 上，C‑UCRL 与 ApproxEquivalence 的组合显著优于原始 **UCRL2**。 |
| **[24] Improving Generalization in Meta Reinforcement Learning using Learned Objectives** | 提出 **MetaGenRL**：在 **元学习** 阶段 **蒸馏** 多个智能体的经验，学习 **低复杂度的神经目标函数**，用于指导新任务的学习。 | 使用 **off‑policy 二阶梯度** 进行元训练，提高 **样本效率**；目标函数对新环境具有 **跨域泛化** 能力。 | 在多种 **Gym** 环境中，MetaGenRL 能在 **全新** 环境上超越手工设计的 RL 算法。 |
| **[34] Integrating Behavior Cloning and Reinforcement Learning for Improved Performance in Dense and Sparse Reward Environments** | 提出 **Cycle‑of‑Learning (CoL)** 框架，将 **行为克隆** 与 **1‑step Q‑learning** 在 **off‑policy** 演员‑评论家结构中 **循环** 结合；系统分析 **混合损失权重** 对学习的影响。 | ① 通过 **行为克隆** 进行 **离线预训练**；② 在同一网络中加入 **Q‑learning** 损失；③ 通过 **实验** 确定最优比例。 | 在 **稠密** 与 **稀疏奖励** 两类任务上，CoL 超越所有已知 **行为克隆+RL** 综合方法，且收敛更快。 |

> **趋势解读**：  
> - **稳定性**仍是 RL 实践的痛点，Ctrl‑Z 的“回滚+显著性检验”提供了通用的 **安全阈值** 框架。  
> - **多目标** 与 **结构等价** 的研究让 RL 从 **单一回报** 向 **复杂约束**、**高维状态压缩** 迁移，尤其在 **化学逆设计** 与 **网络拥塞** 等行业问题上已展现可行性。  
> - **策略优化的偏差‑方差权衡**（近似 IS、兼容特征）为 **近端策略梯度** 系列提供了更精细的理论支撑。  

---

### 2. 生成模型、对抗与隐私安全  

| 编号 | 核心贡献 | 方法要点 | 实验/任务 |
|------|----------|----------|-----------|
| **[10] Adversarial Learning of Deepfakes in Accounting** | 首次将 **深度伪造（Deepfake）** 攻击目标定位到 **财务会计**（journal entries），展示 **对抗自动审计技术 (CAATs)** 的潜在风险。 | ① 构造 **会计匿名模型**（adversarial autoencoder）学习 **潜在生成因子**；② 在 **“隐藏”** 的潜在空间中生成 **对抗性账目** 以逃避 CAAT 检测。 | 在真实 ERP 数据集上验证，生成的对抗账目能够 **误导** 多种基于机器学习的审计检测模型。 |
| **[14] How Well Do WGANs Estimate the Wasserstein Metric?** | 系统评估 **WGAN** 在 **估计 Wasserstein 距离** 时的 **误差来源**：辨别 **判别器近似**、**约束松弛** 与 **期望估计** 对整体误差的贡献。 | 引入 **c‑transform** 表示法，避免显式约束；实验对比 **c‑transform** 与传统 **梯度惩罚**。 | 在合成数据上测量 **Wasserstein** 真值误差，发现 **c‑transform** 在纯度估计上更准，但在生成质量上不一定最佳。 |
| **[31] Explaining image classifiers by removing input features using generative models** | 将 **生成式修复（inpainting）** 融入 **特征删除** 解释框架，提升 **对抗性可靠性** 与 **解释真实性**。 | 使用 **GAN / VAE** 生成器代替传统 **模糊/噪声** 删除；对 **Grad‑CAM、Integrated Gradients、LIME** 三类解释器进行改造。 | 在 **ImageNet** 与 **Places365** 上，改进版解释在 **对象定位、删除、显著性** 三项指标上统一提升，并对 **超参数** 更稳健。 |
| **[32] Membership Model Inversion Attacks for Deep Networks** | 提出 **模型逆向攻击** 的 **成员推断** 版本：在已知模型用途的前提下，使用 **GAN** 生成 **低维流形** 上的 **真实感** 类别样本。 | ① 利用 **GAN** 学习目标任务的 **隐空间**；② 在该流形上进行 **梯度上升** 以逼近目标类的 **高置信度** 表征。 | 对 **OCR** 与 **人脸识别** 两类模型进行攻击，成功恢复 **可辨识** 的字符/人脸图像，展示逆向攻击的 **实际危害**。 |
| **[33] Adversarial Training: embedding adversarial perturbations into the parameter space of a neural network to build a robust system** | 在 **参数空间** 中加入 **可学习的扰动偏置 (perturbation biases)**，实现 **低成本** 的对抗训练；可与传统 **输入空间** 对抗训练组合提升 **鲁棒-精度** 权衡。 | 1‑step **FGSM** 方向更新 **biases**，每批次仅使用 **干净样本**；训练过程即生成并“记忆”对抗扰动。 | 在 **CIFAR‑10、SVHN** 等数据集上，对比经典 **PGD‑AT**，在 **计算/内存** 开销上下降数倍且 **干净准确率** 与 **对抗鲁棒性** 均有提升。 |
| **[22] Text‑to‑Image Synthesis Based on Machine Generated Captions** | 通过 **先对无标注图像生成字幕**（Image Captioning），再用 **conditional GAN** 进行 **文本‑图像** 生成，缓解 **标注数据稀缺** 的瓶颈。 | ① 对 **LSUN‑Bedroom** 数据经 **图像描述模型** 生成伪字幕；② 将 **(图像, 机器字幕)** 对作为 **cGAN** 的条件
