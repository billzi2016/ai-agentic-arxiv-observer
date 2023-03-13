# 2023-03-09 · cs.LG · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑09 cs.LG 研究动态报告**  
（共 43 篇论文，以下内容全部基于摘要，未作臆测）

---

## 一、整体热点概览

| 方向 | 代表性论文 | 关键关键词 |
|------|------------|------------|
| **贝叶斯推断与生成模型** | 1、10、18、28 | 变分贝叶斯、Laplace 近似、Riemannian Langevin、Neural ODE 认证、对比调节 |
| **强化学习（RL）任务泛化与鲁棒性** | 7、8、14、23、24、34、38 | 语言条件、任务感知、历史感知、即时依赖、校准离线 RL、PAC 可学习性、方差感知 |
| **联邦/分布式学习** | 6、16 | 半联邦学习、拜占庭鲁棒、通信压缩 |
| **OOD 与模型鲁棒性** | 4、20、29 | 隐式异常转换、适应性校准集、ImageNet 水印 |
| **图/超图神经网络** | 17、26、27 | 结构感知对比、可表达性层次、稀疏局部推理 |
| **在线学习与带宽/资源受限算法** | 3、12、22、39 | 在线核选择、辅助 dropout、吸收式洪泛、随机侧信息 |
| **模型压缩、量化与高效训练** | 19、21、31、5 | 动态存储量化、代码生成量化、计划式解码、可逆核 PCA |
| **时序 / 轨迹异常检测** | 2 | 对比学习、语义潜空间 |
| **稀疏线性代数、格式自选** | 9 | 自动格式选择、Morpheus‑Oracle |
| **数据子集/核函数网络** | 11 | RBFNN 核心集、损失近似 |
| **可解释 AI 与安全** | 33、40、41、29 | XAI 评估、SHAP、NoiseCAM、Watermark 影响 |
| **工程化与应用** | 15、30、32、35、36、43 | 卡牌游戏 AI、Tabular 正交化、特征选择、数据集工程、展开网络、RC 列柱建模 |
| **对抗与后门** | 37 | 知识蒸馏期间植入后门 |
| **其它理论突破** | 25、34、38、39 | 可测学习、PAC 可学习、多臂带信息侧、方差感知 regret |

> **总体趋势**：  
> 1. **从理论到系统**：大量工作在提供更细粒度的理论保证（如 PAC 可学习性、方差感知 regret、Rademacher 复杂度）后，直接落地到实际系统（如 Semi‑FL、FedREP、Task‑aware Dreamer）。  
> 2. **鲁棒性与安全并重**：对 OOD、瞬时依赖、后门、Watermark 等“隐蔽”风险的检测与缓解方法激增，且往往结合 **对抗训练/最小‑最大** 框架。  
> 3. **资源受限的高效算子**：在大模型训练、稀疏线性代数、图神经网络等场景，引入 **自动格式选择、动态量化、稀疏局部化** 等手段，实现 **显著的内存/算力节省**。  
> 4. **跨模态/任务的通用表征**：语言‑条件 RL、任务感知 world model、对比学习在轨迹异常检测等方向，展示了 **从单任务到多任务、从实例到概念的迁移学习** 潜力。  

下面分主题展开，详细阐述每篇论文的核心贡献、方法要点、实验设置与主要发现。

---

## 二、贝叶斯推断与生成模型的最新进展  

### 1️⃣ Curvature‑Sensitive Predictive Coding with Approximate Laplace Monte Carlo (Paper 1)  
- **背景**：Predictive Coding (PC) 被视作层次概率模型的变分推断框架，但传统 PC 训练样本质量和 marginal likelihood 均不佳。  
- **核心贡献**：  
  1. 将 PC 明确为 **Laplace 近似下的变分贝叶斯**，发现缺失 **Hessian 项**导致后验分布过度自信。  
  2. 提出 **Monte‑Carlo 估计的 ELBO**，从 **Hessian‑参数化的后验** 中采样；  
  3. 设计 **块对角 Hessian 近似**，显著降低存储需求并具有良好的正定性；  
  4. 将上述两步融合进 **标准 PC**，形成 **低记忆开销的 PC‑Hessian** 算法。  
- **实验**：在 CIFAR‑10/100、SVHN 等图像基准上，log‑likelihood 超过原 PC 约 10%~15%，生成样本多样性更高（视觉评估、Inception Score 提升）。  

### 2️⃣ Scalable Stochastic Gradient Riemannian Langevin Dynamics in Non‑Diagonal Metrics (Paper 10)  
- **背景**：Riemannian Langevin 动力学（RLD）通过 **非对角度量** 捕获局部曲率，可提升后验探索，但计算代价往往限制在对角度量。  
- **贡献**：  
  1. 建立两种 **非对角度量**（低秩+稀疏结构），仅需 **O(N²)** 中的常数因子额外计算；  
  2. 对 **全连接网络的稀疏先验** 与 **卷积网络的相关先验** 进行实验，展示 **收敛速度提升 1.3‑2×**，后验样本多样性更佳。  
- **意义**：为在 **大规模贝叶斯深度学习** 中使用更丰富的几何信息提供了实用路径。

### 3️⃣ Efficient Certified Training and Robustness Verification of Neural ODEs (Paper 18)  
- **目标**：为 **高维 Neural ODE**（ NODE ）提供 **可验证的鲁棒性**，克服前人 O(exp(d)+exp(T)) 的指数级复杂度。  
- **方法**：  
  - 引入 **可变离散时间步的 ODE 求解器**；  
  - 用 **图结构** 表示求解轨迹；  
  - 设计算法 **抽象传播** 在该图上进行 **上/下界传播**。  
- **理论**：将验证时间从指数降至 **O(d + T² log² T)**。  
- **实验**：在 MNIST、Fashion‑MNIST、PHYSIO‑NET 上实现 **Certified Accuracy 提升 6‑12%**，且训练时间仅增加 1.4×。  

### 4️⃣ Contrastive Adjustment for Learning Stationary Markov Processes (Paper 28)  
- **核心**：提出 **Contrastive Adjustment**，一种无需指定转移分布族的 **对比学习** 损失，用于学习 **stationary Markov kernel**。  
- **创新**：  
  - 通过 **噪声核 (noise kernel)** 实现 **mixing 速度—样本保真度** 的可调权衡；  
  - 使学得的马尔可夫链具备 **局部可编辑性**，适合 **人机交互式迭代设计**。  
- **结果**：在图像合成任务（CIFAR‑10、CelebA）上，生成质量（FID）与 **GAN**、**Flow** 类模型持平，且训练过程更稳定。  

> **综合评价**：本轮工作把 **变分贝叶斯**、**Riemannian geometry** 与 **对比学习** 跨入 **生成模型** 领域，提供 **更精细的后验建模** 与 **可验证的安全保障**，为以后在 **大模型** 上部署 Bayesian 方法奠定了理论与实现基础。

---

## 三、强化学习（RL）的任务泛化、鲁棒性与可解释性  

### 1️⃣ Conceptual Reinforcement Learning for Language‑Conditioned Tasks (Paper 7)  
- **问题**：语言‑条件 RL 中的 **joint representation** 通常仅在单个 episode 内学习，导致噪声与无关信息侵蚀策略的 **概念不变性**。  
- **方法**：  
  - 使用 **多层注意力编码器** 捕获跨 episode 的共性；  
  - 引入 **两条 Mutual Information 约束**，迫使编码器学习 **紧凑、可迁移的概念向量**。  
- **实验**：在 **RTFM**（任务追踪）和 **Messenger**（文字指令）两大基准上，训练效率提升 **最高 70%**，对新环境动力学的 **泛化提升 30%**。  

### 2️⃣ Task Aware Dreamer (TAD) for Task Generalization (Paper 8)  
- **思路**：在 **world‑model** 框架中加入 **reward‑informed 特征**，帮助模型区分任务间的 **latent 差异**。  
- **技术**：  
  - 在 **VAE‑style** 世界模型的 ELBO 中加入 **Task Distribution Relevance (TDR) 项**，对状态进行任务辨别；  
  - 采用 **奖励感知的 world model** 训练策略，使得 **Markovian** 策略在高 TDR 场景下仍能保持性能。  
- **实验**：在 **Image‑based**（Atari）与 **State‑based**（MuJoCo）任务上，TAD 在 **高 TDR (>0.6)** 的任务组中相对基线 **提升 15‑25%**，且对未见任务的 **zero‑shot** 能力显著。  

### 3️⃣ A Framework for History‑Aware Hyperparameter Optimisation in RL (Paper 14)  
- **创新**：在 **DQN** 5G 通信案例中，引入 **复杂事件处理 + 时间模型**，对 **单个智能体** 的历史表现进行流式监控，并基于 **epsilon‑greedy** 的自适应调度实现 **运行时超参数动态调节**。  
- **效果**：相较于固定‑hyperparameter 与离线调参，**收敛速率提升 22%**，**最终奖励提升 12%**，且对 **训练波动** 更平稳。  

### 4️⃣ Beware of Instantaneous Dependence in Reinforcement Learning (Paper 23)  
- **发现**：大多数 **Model‑Based RL** 假设 **未来状态的条件独立**（即无即时依赖），但实际环境（如金融市场）常出现 **即时交叉效应**。  
- **解决方案**：提供一个 **plug‑and‑play 层**，在已有 MBRL 结构前后插入 **即时依赖建模模块**（基于 **因果图/联合分布**），显著提升 **两大基准**（Stock‑Env、CartPole‑Extended）中策略的 **最终回报**（约 8‑10%）。  

### 5️⃣ Cal‑QL: Calibrated Offline RL Pre‑Training (Paper 24)  
- **目标**：让 **离线 RL** 预训练的价值函数在 **在线微调** 时不产生 “过乐观” 的行为。  
- **核心**：在 **Conservative Q‑Learning (CQL)** 基础上加入 **校准约束**（下界真实价值，上界次优策略价值），形成 **Cal‑QL**。  
- **实验**：在 **9/11** fine‑tuning基准中，Cal‑QL 超越 **CQL、TD3‑BC** 等方法 **平均提升 13%**，且线上微调所需交互步数下降 **约 35%**。  

### 6️⃣ Computably Continuous RL Objectives are PAC‑learnable (Paper 34)  
- **理论突破**：证明 **均匀连续** 的 RL 目标（包括线性时序逻辑、分段 reward 等）在 **样本复杂度** 与 **计算复杂度** 两个层面上均可 **PAC‑learn**。提供 **统一的可学习性判据**，并将其用于 **三类新目标**（文中未列出）进行可学习性验证。  

### 7️⃣ Variance‑aware Robust RL with Linear Function Approximation (Paper 38)  
- **两大贡献**：  
  1. **AdaOFUL**：将 **自适应 Huber 回归** 与 **OFUL** 结合，针对 **重尾奖励**（仅有限方差）给出 **\~O(d√∑ν_t² + d)** 的 regret。  
  2. **VARA**：基于 AdaOFUL 在 **线性 MDP** 中扩展，得到 **\~O(d√H G\* K)** 的 **方差感知 regret**，在 **重尾噪声** 场景下显著优于现有算法。  

> **整体评估**：本轮 RL 研究围绕 **任务跨域泛化**、**历史/即时信息利用**、**离线‑在线衔接**、**理论可学习性** 四个维度展开，既有 **概念层面**（语言‑概念学习）也有 **算法层面**（方差感知 regret、校准 Q），并通过 **真实网络（
