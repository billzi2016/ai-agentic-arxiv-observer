# 2024-04-18 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑04‑18 cs.LG 研究动态报告**  
（共 46 篇论文，全文基于摘要撰写，未作任何臆断）

---

## 一、当日热点方向概览

| 方向 | 关键技术/模型 | 代表性论文（编号） |
|------|--------------|-------------------|
| **生成模型与扩散** | GAN、Stable Diffusion、Latent Diffusion、离散 Diffusion、物理‑约束 VAE、结构化剪枝 | 1、11、12、28、24 |
| **联邦学习 & 隐私保護** | 显式全局引导任务、基于中间输出的防御、k‑匿名蒸馏、Zero‑Knowledge 证明 | 7、8、16、18、35 |
| **强化学习与安全控制** | 分阶段 Actor、隐私‑保留 UCB、轨迹忘记、分布式车队控制 | 3、18、38、44 |
| **自监督 / 图与多模态表征** | 超图自监督、loop/ clique 粗化、动态模态选择、可信多视图学习 | 2、4、23、13、22 |
| **高维贝叶斯优化** | 坐标期望改进、批量 BO 框架 (SOBER)、多准则 BO 与表示学习 | 9、21、37 |
| **因果发现 & 不确定性量化** | LiNGAM‑SPP、因果图约束 NN、 aleatoric/epistemic 正式评分规则 | 10、22、20 |
| **物理驱动神经网/科学机器学习** | VPINN 加速、PINN 采样策略、噪声注入 GD、均值场 SGDA | 15、25、26、27 |
| **大语言模型对齐与可解释性** | RLHF 与分布匹配、DPO 逆 Q‑学习、KV‑weights、HalluciBot、形式交互模型 | 17、32、33、45、34 |
| **模型评估、鲁棒性与持续学习** | 特征依赖度测量、熵‑粗糙集评估、主动学习、记忆回放、梯度提升树的二阶估计 | 30、41、42、43、19 |
| **面向真实行业的应用** | 机翼光滑设计、催化剂发现、自动驾驶车队、数据中心能耗、结构工程部署、EHR 合成 | 1、37、38、40、46、28 |

> **总体趋势**：① 生成模型正从“大模型”向 **任务‑定制、轻量化、可解释** 迁移；② 联邦学习不再只关注通信效率，而是 **引入显式全局任务、零知识证明** 以提升收敛与隐私；③ **高维贝叶斯优化** 通过降维采样或批量策略实现 **“一维化决策”**，大幅降低计算成本；④ **因果图约束** 与 **不确定性正则化** 成为提升模型可靠性的主流手段；⑤ **大语言模型对齐** 正在从 **RLHF → 分布匹配 → 逆 Q‑学习** 的理论链路逐步统一。

下面对每篇论文的核心贡献、方法特点、实验/应用场景进行逐一展开，力求让非专业读者也能把握技术要点。

---

## 二、代表性工作细分（按方向组织）

### 1. 生成模型与扩散

| 编号 | 论文标题 | 核心贡献 & 方法亮点 | 任务场景 & 实验 |
|------|----------|---------------------|----------------|
| 1 | **Tailoring GANs for Smooth Airfoil Design** | - 设计 **自定义平滑损失**，显式惩罚生成曲线的曲率跳变；<br>- 与传统 GAN + 后处理平滑滤波相比，**多样性显著提升**。 | 航空气动外形设计；在公开气动数据库上评估曲线光滑度与几何多样性。 |
| 11 | **EdgeFusion: On‑Device Text‑to‑Image Generation** | - 采用 **BK‑SDM**（轻量 Stable Diffusion）作为骨干；<br>- 为 **Latent Consistency Model (LCM)** 设计 **高质量图文配对蒸馏** 与 **专属量化**；<br>- 在 **2 步采样**内完成 **<1 s** 推理，满足边缘设备算力限制。 | 真实移动端/嵌入式 GPU 上的文本‑图像生成实验，较基线 LCM 与普通 SD 在速度/质量上均有 ≥30% 提升。 |
| 12 | **LD‑Pruner: Efficient Pruning of Latent Diffusion Models** | - 利用 **latent 空间评估** 对结构化剪枝的影响，无需任务‑specific 验证；<br>- **任务无关**（文本‑图像、无条件图像、无条件音频）均保持或提升性能；<br>- 在 **Stable Diffusion** 上实现 **34.9% 推理加速**、**FID 提升 5.2%**（MS‑COCO）。 | 多任务基准（T2I、UIG、UAG）实验，展示剪枝后模型在速度、参数量与生成质量的平衡。 |
| 24 | **Physics‑integrated Generative Modeling with Attentive Planar Normalizing Flow VAE** | - 在 VAE 中加入 **平面 Normalizing Flow** 学习物理‑驱动的潜在分布；<br>- **Scaled‑dot‑product attention** 用于噪声潜向量的去噪，提高 **鲁棒性**；<br>- 在 **Human locomotion 数据集** 上提升重构质量并抵御噪声扰动。 | 运动学序列重建与噪声鲁棒性评估。 |
| 28 | **Guided Discrete Diffusion for Electronic Health Record Generation** | - 首次将 **离散 Diffusion (D3PM)** 用于 **EHR**（医疗代码）生成；<br>- 支持 **无条件** 与 **条件**（如诊断标签）生成；<br>- 在 **属性泄露 / 成员攻击** 评估上优于 GAN / VAE 基线，且显著提升下游预测任务（疾病进展）的表现。 | 真实医院 EHR 数据集实验，展示高保真合成与隐私安全的双赢。 |

> **趋势解读**：生成模型正从“只要效果好”转向 **可解释、轻量、隐私安全**。自定义损失（1）和**离散 diffusion**（28）让模型更贴合专业约束；**结构化剪枝**（12）和 **边缘化蒸馏**（11）提供了部署路径。

---

### 2. 联邦学习与隐私保护

| 编号 | 论文标题 | 核心贡献 | 关键技术/实验 |
|------|----------|----------|---------------|
| 7 | **FedEGG: Federated Learning with Explicit Global Guidance** | - 明确提出 **显式全局引导任务**，基于公开数据集 + 大语言模型 (LLM) 构造易收敛的辅助任务；<br>- 给出 **收敛上界** 并推导 **最优引导强度**；<br>- 与 SOTA FL 方法（FedAvg、FedProx 等）在 **IID / 非 IID** 场景下均取得 **显著提升**。 | CIFAR‑10/100、EMNIST 等数据集；在非 IID 设置下提升 4–7%。 |
| 8 | **FedMID: Data‑Free Intermediate‑Output Defense** | - 将防御重点从 **梯度向量投影** 转向 **模型功能映射**（中间层输出），“功能映射”能更好捕捉模型行为；<br>- **无需任何真实数据**，仅利用模型内部统计进行异常检测。 | 多种 **Poisoning** 攻击（模型替换、标签翻转）对比，防御成功率 >85%。 |
| 16 | **One‑Shot Sequential FL with Enhanced Local Model Diversity** | - 引入 **本地模型池** 与 **两种距离度量**，在一次性顺序聚合中提升 **模型多样性**；<br>- 在 **CIFAR‑10** 上实现 **6%+** 准确率提升，且保持 **极低通信**。 | 对比传统 PFL、SFL 基线，验证在 **标签偏斜** 与 **域偏移** 两大非 IID 场景下的鲁棒性。 |
| 18 | **Privacy‑Preserving UCB Decision Process Verification via zk‑SNARKs** | - 将 **Upper Confidence Bound (UCB)** 与 **零知识 SNARK** 结合，构造 **zkUCB**：在不泄露奖励信息或模型参数的前提下提供 **可验证决策**；<br>- 通过 **量化位数** 控制信息熵，实现 **奖励提升**。 | 多臂赌博实验显示 **证明大小 / 验证时间** 与迭代步数线性增长。 |
| 35 | **KDk: Defense Against Label Inference in Vertical FL** | - 将 **知识蒸馏** 与 **k‑匿名** 结合，输出 **扰动的软标签**，降低 **标签推断攻击** 成功率 **>60%**；<br>- 仍保持 **整体模型准确率** 基本不变。 | VFL 场景下对比原始梯度泄露攻击，防御后攻击准确率下降 60%+。 |

> **趋势解读**：传统 FL 只在 **优化层面**（学习率、聚合规则）做文章，今天的工作开始 **在任务层面**（全局引导任务、功能映射）以及 **密码学层面**（zk‑SNARK）直接提供 **隐私 + 可验证** 双重保障。

---

### 3. 强化学习与安全控制

| 编号 | 论文标题 | 核心贡献 | 任务/实验 |
|------|----------|----------|-----------|
| 3 | **Actor‑Critic RL with Phased Actor (PAAC)** | - 在 Actor 更新中 **同时考虑 Q 值与 TD 误差**，形成 **分阶段 actor**；<br>- 证明 **收敛性、最优性、系统稳定性**，并给出 **方差降低** 的理论分析；<br>- 在 **DeepMind Control Suite** 多任务上显著降低 **总成本、学习方差**，提升 **鲁棒性** 与 **学习速度**。 | DMC 7 项基准（CartPole、Walker 等），与 DDPG、dHDP 等对比。 |
| 18 | **zkUCB**（已列于联邦学习） | 同上 | 同上 |
| 38 | **Learning a Stable, Safe, Distributed Feedback Controller for a Heterogeneous Platoon** | - 用 **神经网络稳定性证书**（Lyapunov/ISS）约束学习过程，保证 **分布式控制器** 的 **全局稳定**；<br>- 在 **F1Tenth** 实车四车队实验以及 **100车模拟** 中，表现超越 **线性反馈** 与 **分布式 MPC**。 | 实车与大规模仿真对比实验。 |
| 44 | **TrajDeleter: Enabling Trajectory Forgetting in Offline RL** | - 首个 **轨迹删除** 方法，使离线 RL **快速忘记** 指定经验；<br>- 通过 **损失加权** 让模型在相关状态上性能下降、其它状态保持；<br>- 只需原训练时间 **1.5%** 即可完成 94.8% 轨迹的删除。 | 6 种离线 RL 算法 + 3 项任务（MuJoCo、Robotics）实验。 |

> **趋势解读**：RL 正在从 **“只要表现好”** 迈向 **“可解释、可验证、可忘记”**。PAAC 通过 **梯度方差控制** 提升确定性；TrajDeleter 解决 **合规性**（删除敏感轨迹）需求；zkUCB 为 **决策透明** 提供零知识证明。

---

### 4. 图、超图与多模态自监督

| 编号 | 论文标题 | 方法核心 | 重要实验 |
|------|----------|----------|----------|
| 2 | **Hypergraph Self‑supervised Learning with Sampling‑efficient Signals (SE‑HSSL)** | - 引入 **两种无采样 CCA‑信号**（节点层、组层）+ **层级成员对比**，避免负样本随机抽取导致的偏差；<br>- 只需少量负样本即可实现高效学习。 | 7 个真实超图（社交、协同过滤等），相较 SOTA 对比提升 **效能 + 效率**。 |
| 4 | **Loop and Clique Coarsening for Graph Classification (LCC4GC)** | - 在 **Graph Transformer** 框架中加入 **三视图**（原始、粗化、转换），通过 **层次化启发式** 把 **环/团** 合并为 **超节点**；<br>- 同时利用 **线图** 获得 **边‑中心** 表征，抵消结构压缩带来的信息损失。 | 8 个真实图分类数据（MUTAG、PROTEINS 等），超越 31 种基线。 |
| 13 | **Trusted Multi‑view Learning under Noisy Supervision (TMNR / TMNR²)** | - 利用 **Evidential DNN** 生成 **视图‑特定信念 + 不确定性**；<br>- 通过 **噪声相关矩阵** 对齐噪声
