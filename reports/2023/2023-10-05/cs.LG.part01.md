# 2023-10-05 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑05 cs.LG 研究动态报告  
**共 82 篇论文**（第 1 部分），涵盖 **安全可靠、生成模型、图/知识图谱、药物/分子设计、跨模态大模型、强化学习、对抗鲁棒性、公平与隐私、联邦/分布式学习、优化与理论、时间序列预测** 等十余个热点方向。以下报告按照 **热点方向 → 代表性工作 → 核心新颖方法 → 值得关注的趋势** 四层结构展开，力求在尊重原文的前提下对每篇论文的核心贡献、方法特性、实验场景与应用前景作详细、可理解的阐释。

---

## 1️⃣ 热点方向概览

| 方向 | 关联论文（编号） | 研究焦点 |
|------|-------------------|----------|
| **安全·可信认证** | 1, 5, 9, 14, 38, 48, 55, 51, 41 | 机器学习系统的安全证明、Safe Exploration、能源公平、恶意软件鲁棒检测、风险评估、Sharpness‑aware 与 Trust‑Region 混合优化、可解释性与公平、对 LLM 的 Jailbreak 防御、自动微分的平滑化 |
| **生成模型 & GFlowNet** | 2, 4, 16, 28, 30 | 能量基先验、结构化药物设计、能量分解、奖励‑免费预训练、分布式 GFlowNet 与理论收敛 |
| **生物医学知识图谱 & 多模态** | 3, 13, 19, 70 | 大规模异构 KG、5′ UTR语言模型、跨模态桥接、利用晶体学信息的蛋白结构预测 |
| **药物/分子生成** | 4, 8, 12, 78 | 基于结构的 GFlowNet、Latent Prompt Transformer、片段级预训练、元模型融合提升结合亲和力预测 |
| **图神经网络 & 图学习** | 7, 11, 12, 25, 60, 61, 64, 66 | 关系卷积、可转移图自编码、片段级对比学习、适应性抽样、信息‑最优聚合、边‑云协同学习、结构化自监督、非交换卷积的稳定性 |
| **大语言模型（LLM）通用化** | 10, 42, 51, 54, 56, 57, 81 | Tabular LLM 预测、TimeGPT‑1 时间序列基础模型、SmoothLLM 防 Jailbreak、Multi‑Objective DPO、Stacked LLM Policy、依赖耦合的随机插值、SAFECLIP 防数据投毒 |
| **强化学习（RL）探索 & 安全** | 5, 23, 33, 55, 67, 82 | 通用安全探索（GSE/MASE）、Option‑框架的探索整合、层级采样对 Zero‑Shot 泛化的影响、可变约束的安全 RL、Small‑batch RL 效果、行为度量的核视角 |
| **对抗鲁棒性 & 隐私** | 14, 51, 53, 63, 46, 62, 31 | 二进制层面的恶意软件对抗、字符扰动防御、On‑Manifold 迁移攻击、标签‑Only 会员推断、Adversarial ML for Social Good、PU 学习的聚类分离、解释方法的“blame”评估 |
| **联邦学习 & 分布式优化** | 30, 45, 61, 70?（不）| 中心化 vs 去中心化 FL 的泛化/稳定性、非凸 Minimax FL、边缘‑云平均权重协同、元学习的高维 BO |
| **优化理论 & 新型目标函数** | 15, 32, 48, 68, 69, 73, 80 | 长上下文注意力的分布式实现、ReLU 层几何结构、Sharpness‑aware+Trust‑Region、根号 Logistic 损失、时间感知正则化的增量学习、低秩/稀疏递归连接、二元网络的混合整数表示 |
| **时间序列 & 多任务学习** | 22, 42, 43, 74, 75, 38 | 电价概率预测、时间序列基础模型 (TimeGPT‑1)、COVID‑19 预测综述、跨域时间序列预训练、2D‑卷积的多任务时间序列模型、回归风险评估的保守区间 |
| **基准/数据集** | 3, 57, 64 | 大规模生物医学 KG、依赖耦合的随机插值、上下文结构自监督本体匹配 |

> **总体趋势**：安全、可解释与公平依然是机器学习在实际工业、医疗等高风险场景的首要瓶颈；生成模型（尤其 GFlowNet）正从“奖励驱动”向“奖励‑免费预训练”转型；大模型的 **跨模态** 与 **领域适配**（BioBridge、TimeGPT、UniPredict）快速扩展；图学习正从**静态抽样**走向 **自适应、可转移、信息最优** 的新范式；RL 的 **安全探索** 与 **层次采样** 再次成为热点；对抗防御正从 **特征层面**（恶意软件）拓展到 **语言层面**（LLM Jailbreak）与 **隐私层面**（会员推断）。

---

## 2️⃣ 代表性工作与核心贡献

### 2.1 安全、可信与公平

| 编号 | 题目 | 关键贡献 |
|------|------|----------|
| **1** | *Formal and Practical Elements for the Certification of Machine Learning Systems* | - 提出 **模型不可知、工具无关** 的认证框架，基于 **可扩展统计验证器**；<br>- 将 ML 模型的 **训练过程与理论保证** 明确化，构建从 **数据 → 训练 → 统计证据** 的完整安全论证链；<br>- 在 **视觉着陆** 场景演示可行性。 |
| **5** | *Safe Exploration in Reinforcement Learning: A Generalized Formulation and Algorithms* | - 把各种安全探索问题抽象为 **Generalized Safe Exploration (GSE)**；<br>- 提出 **MASE** 元算法：安全约束 + 不确定性量化（GLM 或 GP），实现 **高概率安全** 与 **近似最优**；<br>- 在 **Grid‑World** 与 **Safety‑Gym** 中零安全违例且优于 SOTA。 |
| **9** | *Assessing Electricity Service Unfairness with Transfer Counterfactual Learning* | - 基于 **转移学习** 的 **反事实不公平** 评估框架，解决子群数据稀缺问题；<br>- 在大规模 **停电时长** 数据上发现低收入/老年群体停电更久，且灾后差异更显著。 |
| **14** | *Burning the Adversarial Bridges: Robust Windows Malware Detection Against Binary‑level Mutations* | - 通过 **padding removal、software stripping、section‑info reset** 三步消除攻击面；<br>- 引入 **图‑基节‑依赖信息抽取**，在 **88.3% AUC**（单模型）与 **88.2%（组合攻击）** 上显著提升鲁棒性。 |
| **38** | *Distribution‑free risk assessment of regression‑based machine learning algorithms* | - 基于 **Conformal Prediction** 给出 **保守的失效概率** 上界；<br>- 在 **协变量漂移**、不同 **模型规模** 与 **数据量** 场景下实验验证误差上界的有效性。 |
| **48** | *TRAM: Bridging Trust Regions and Sharpness Aware Minimization* | - 将 **Sharpness‑Aware (SAM)** 与 **Trust‑Region (TR)** 同时约束 **参数空间曲率** 与 **函数空间平滑度**；<br>- 在 **跨数据集视觉迁移** 与 **跨语言模型 OOD** 上实现 **显著的 OOD 泛化提升**（最高 12% 增益）。 |
| **51** | *SmoothLLM: Defending Large Language Models Against Jailbreaking Attacks* | - 发现 **字符级微扰** 对 Jailbreak 极度脆弱；<br>- 通过 **随机化多次扰动 + 投票聚合** 构造 **SmoothLLM**；<br>- 在 GPT‑4、Claude、Llama 系列上实现 **最先进的防御**（对 GCG、PAIR、RandomSearch、AmpleGCG 均有 >95% 检出率）。 |
| **41** | *Smoothing Methods for Automatic Differentiation Across Conditional Branches* | - 将 **Smooth Interpretation (SI)** 与 **自动微分** 结合，实现 **条件分支程序的平滑梯度**；<br>- 提出 **Monte‑Carlo 估计器** 替代 SI 的近似假设；<br>- 在四类离散控制/仿真任务中提升 **收敛速度** 与 **最优性**。 |
| **55** | *Constraint‑Conditioned Policy Optimization for Versatile Safe Reinforcement Learning* | - 设计 **CCPO** 框架：**Versatile Value Estimation (VVE)** 与 **Conditioned Variational Inference (CVI)**，实现 **零样本约束阈值适应**；<br>- 在 **Safety‑Gym** 与 **真实机器人任务** 中在安全性与回报上均超越基线。 |
| **63** | *Chameleon: Increasing Label‑Only Membership Leakage with Adaptive Poisoning* | - 提出 **自适应数据投毒 + 高效查询** 方法，在 **仅返回标签** 场景下实现 **远超 10% 的 TP‑rate**（低 FPR）；<br>- 说明标签‑Only MI 仍具显著隐私风险。 |

**共性**：多数工作都围绕 **“安全可验证 + 可解释”** 两大需求展开，**理论保证**（概率安全、保守风险、收敛证明） 与 **实证验证**（真实工业/安全基准） 双管齐下；在方法层面 **不确定性量化、分布式平滑、对抗投毒防御** 成为通用技术手段。

---

### 2.2 生成模型与 GFlowNet

| 编号 | 题目 | 核心创新 |
|------|------|----------|
| **2** | *Learning Energy‑Based Prior Model with Diffusion‑Amortized MCMC* | - 将 **Diffusion‑based amortization** 用于 **长跑 MCMC**，解决传统短跑 MCMC 造成的 **样本退化**；<br>- 提供 **收敛性理论** 与 **实际图像生成** 的显著提升。 |
| **4** | *TacoGFN: Target‑conditioned GFlowNet for Structure‑based Drug Design* | - 将 **奖励分布** 条件化于 **蛋白口袋结构**（而非训练数据分布），实现 **跨蛋白的通用生成**；<br>- 在 **CrossDocked2020** 上取得 **56% 成功率**、**‑8.44 kcal/mol** 中值 Vina 得分；微调后更上 **88.8% 成功率** 与 **‑10.93 kcal/mol**。 |
| **16** | *Learning Energy Decompositions for Partial Inference of GFlowNets* | - 提出 **LED‑GFN**：能量分解为 **状态转移潜函数**，在无中间能量或高波动情况下仍能提供 **局部奖励**；<br>- 在 **无结构图、最大独立集、分子图、RNA 序列** 四类任务上表现领先。 |
| **28** | *Pre‑Training and Fine‑Tuning Generative Flow Networks* | - 引入 **Outcome‑Conditioned GFlowNet (OC‑GFN)**，实现
