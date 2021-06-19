# 2021-06-15 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑15 cs.LG 每日研究动态报告**  
（共 67 篇论文，按主题归类并对每篇核心贡献、方法要点、实验场景作详细阐述）

---

## 一、热点方向概览

| 方向 | 关键论文（编号） | 研究趋势 |
|------|----------------|----------|
| **强化学习（RL）理论与算法** | 1、7、8、24、28、29、39、49、57、58、64、67 | ① **结构化 MDP 条件**（EPW）摆脱线性假设；② **探索机制**通过随机扰动或乐观奖励采样实现计算可行的上限；③ **多任务/迁移表示**（LAFA）显著降低样本复杂度；④ **安全/鲁棒 RL**（最小化后悔、绿色安全、重尾策略搜索）在实际系统中得到验证；⑤ **视觉‑RL 跨模态**（特征点、残差学习）提升了端到端控制的效率。 |
| **联邦学习与隐私** | 2、5、21、44、63 | 从 **大 cohort 采样**带来的训练不稳定、**差分隐私**梯度裁剪对收敛与校准的双重影响，到 **鲁棒联邦聚合**（CRFL）提供可认证的后门防护，再到 **硬件侧信道**（Power‑Side‑Channel）辅助模型提取，显示出隐私保护与安全评估的并进。 |
| **模型公平性、偏差与鲁棒性** | 4、10、19、44、55 | ① **规则‑基可解释模型**加入个体化判别提升预测性能；② **剪枝‑蒸馏**通过 CEV、SDE 量化并用知识蒸馏消除剪枝带来的偏差；③ **电子健康记录**易受后门攻击；④ **后门鲁棒联邦学习**提供可证的安全边界；⑤ **模型欺骗复杂度**的理论揭示了盲目信任专有模型的风险。 |
| **图/结构化模型及对比学习** | 20、36、40、43、41、45、47 | **GNN 过平滑**的噪声正则化（Noisy Nodes）显著提升化学属性预测；**模块化 GCL 框架**量化采样‑编码‑判别‑损失四大模块的贡献；**超图相似度**引入张量视角；**Graphormer + ExpC**夺取 KDD‑2021 赛季冠军；**PairConnect**展示 MLP 通过显式配对嵌入可替代注意力且计算更友好；**压缩‑量化**与**细粒度微结构裁剪**为大规模图模型的部署奠定基础。 |
| **可解释性、可校准与安全** | 13、14、25、31、52、64 | **深度反馈控制（DFC）**提供生物学可解释的局部学习规则；**生成模型 OOD 检测**提出基于似然比的无外部异常指标；**最新网络校准**发现非卷积架构反而更可靠；**近似‑反例（Near‑Miss）解释**用于 ILP；**特征‑加法解释器**评估框架揭示解释误归因风险；**带不确定性环境的 RL**理论说明了外源/内源不确定性对最优策略的影响。 |
| **大模型训练加速与理论** | 12、22、32、45、62、65 | **NTK 速算**通过 Sketch + Random Features 将 CNTK 压缩至 150× 加速；**压缩‑推理框架**扩展至原网络的泛化分析；**课程学习理论**给出何时可通过高斯先验获得显著收益；**量化**全流程（PTQ 与 QAT）与 **硬件‑级仿真库 PyParch** 为边缘部署提供可信度；**宽网络无反向传播**基于输入‑权重对齐实现同等性能；**深度学习压缩**的最前沿实现。 |
| **跨领域应用** | 3、6、15、17、23、26、48、66、67 | **跨部位 3D 剂量预测**实现“一次训练、快速微调”；**等变能量模型**结合 SVGD 学习对称概率密度；**概率边距**提升对抗训练的样本加权；**机器学习‑过滤**在数据同化中超越 EnKF；**CPS 异常检测**通过神经系统辨识+贝叶斯滤波；**业务流程表示学习**利用 Gramian Angular Fields；**交通事故空间‑时间预测**显著降低响应时间；**流量预报后处理**展示机器学习在水文气象中的增益；**小型机器人足球 RL 仿真平台**推动机器人学习的标准化。 |

---

## 二、代表性工作逐主题详述

### 1. 强化学习（RL）  

#### 1.1 结构化 MDP 与样本效率  
- **[1] Sample Efficient RL in Continuous State Spaces**  
  - 引入 **Effective Planning Window (EPW)** 条件：只要求在状态空间的局部窗口内有足够的确定性规划能力，**不依赖线性**假设。  
  - 提出 **EPW‑compatible RL 算法**，策略类可包含多层非线性神经网络。  
  - 理论证明 EPW 可在 **Atari** 等经典游戏上满足，并展示若 MDP 仅有轻微非线性则样本效率不可达。  

#### 1.2 在线子模最大化（Submodular）  
- **[7] Improved Regret Bounds for Online Submodular Maximization**  
  - 定义 **Strongly DR‑submodular** 函数；在三种 adversarial / random‑order / i.i.d. 场景下分别给出 **对数 regret**、**高概率对数 regret** 与 **\(\tilde O(\sqrt{T})\)** 随机 regret，显著优于此前的 \(\sqrt{T}\) 上界。  

#### 1.3 随机化探索与乐观奖励  
- **[8] Randomized Exploration for RL with General Value Function Approximation**  
  - 受 **RLSVI** 与 **optimism** 启发，使用 **i.i.d. scalar noise** 扰动训练数据，实现 **模型无关的乐观估计**。  
  - 对函数类 \(\mathcal{F}\) 给出 **\(\widetilde O(\text{poly}(d_E H)\sqrt{T})\)** regret，其中 \(d_E\) 为 **eluder dimension**。  
  - 在线性情形下退化为 **LSVI‑PHE**，取得 **\(\widetilde O(\sqrt{d^3 H^3 T})\)** regret。  

#### 1.4 特征点端到端学习  
- **[24] Learning of feature points without additional supervision improves RL from images**  
  - 设计 **可微特征点抽取器**，直接将点坐标喂给 **Soft Actor‑Critic**；无需预训练、解码器或额外 loss。  
  - 在 **DeepMind Control Suite** 上达到与最先进视觉 RL 方法同等水平。  

#### 1.5 残差 RL 与演示学习  
- **[28] Residual Reinforcement Learning from Demonstrations**  
  - 将 **残差 RL** 框架扩展至 **视觉输入 + 稀疏奖励**，并用 **示范数据** 替代手工控制器。  
  - 实验在 6‑DoF UR5 机械臂和 28‑DoF 手指模型上表明，残差 RL 能比行为克隆或纯 RL 更好地 **概括未见环境**。  

#### 1.6 多任务表示学习在线性 MDP 中的样本提升  
- **[29] On the Power of Multitask Representation Learning in Linear MDP**  
  - 引入 **Least‑Activated‑Feature‑Abundance (LAFA) \(\kappa\)** 作为表示的“稀疏度指标”。  
  - 在 **\(T\) 个源任务** 上学习表示 \(\phi\)，新任务所需样本量从 **\(O(\mathcal{C}(\Phi)^2\kappa d)\)** 降至 **\(O(\kappa d)\)**，理论上解释了 **多任务学习的样本效率提升**。  

#### 1.7 多目标策略优化（MORL）  
- **[39] On Multi‑objective Policy Optimization…**  
  - 将 **离线 RL** 与 **微调** 统一为 **多目标**（reward vs. constraints）框架。  
  - 提出 **DiME (Distillation of a Mixture of Experts)**，用 **非线性标量化** 取代传统线性加权，显著超越最新离线 RL 基准。  

#### 1.8 环境不确定性下的 RL 基础理论  
- **[64] Fundamental Limits of RL in Environments with Endogenous & Exogenous Uncertainty**  
  - 设定奖励与转移概率随时间在 **动态预算** 范围内变化。  
  - 开发 **VB‑UCRL**（变差感知 Bernstein UCB）并给出 **\(\sqrt{S}\) 或 \(S^{1/6} T^{1/12}\)** 的 regret 改进。  

#### 1.9 重尾策略搜索的收敛与稳定性  
- **[58] On the Sample Complexity and Metastability of Heavy‑tailed Policy Search**  
  - 使用 **Levy‑process**（重尾分布）产生的策略，通过 **α‑tail index** 控制探索跳跃度。  
  - 证明收敛速率随 **α**、Holder 连续性、积分条件而变化；重尾策略更倾向收敛到 **宽峰**，在 **奖励冲突** 场景下表现更稳。  

#### 1.10 绿色安全的鲁棒 RL  
- **[57] Robust RL Under Minimax Regret for Green Security**  
  - 采用 **最小化后悔** 视角建模巡逻‑偷猎对抗游戏。  
  - 通过 **两层 RL oracle** 与 **受限策略空间** 求解 **MIRROR**，在真实偷猎数据上实现更高的防御收益。  

#### 1.11 RL 在特殊小型平台的实验基准  
- **[67] rSoccer: A Framework for Studying RL in Small and Very Small Size Robot Soccer**  
  - 开源 **IEEE VSSS/SSSL** 仿真环境、Gym 接口与多任务基准。  
  - 复现 **PPO、SAC** 等算法，指出在 **通信延迟、观测噪声** 等现实约束下的性能瓶颈，为机器人 RL 的 **sim‑to‑real** 研究提供统一平台。  

### 2. 联邦学习 & 隐私安全  

| 编号 | 关键贡献 |
|------|----------|
| **[2] On Large
