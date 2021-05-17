# 2021-05-13 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑05‑13 cs.LG 当日研究动态报告  
（共 37 篇论文）

---

## 一、热点方向概览  

| 主题 | 关键词 | 代表性论文 |
|------|--------|------------|
| **优化理论与非均匀几何** | 多遍 SGD、Polyak‑Lojasiewicz、非均匀光滑 (NS)、非均匀 Łojasiewicz (NŁ)、梯度流隐式偏置 | 【1】、【8】、【20】、【35】 |
| **强化学习（RL）与离线/安全决策** | 探索 (UCB‑bonus)、离线评估 (OPE)、任务‑无关、奖励‑免费、AC‑RL、记忆衰减 | 【3】、【5】、【36】、【34】 |
| **图神经网络与结构搜索** | 注意力传播、残差、平坦最小、通道剪枝、邻域感知 NAS | 【6】、【21】、【27】 |
| **模型鲁棒性、可解释性与公平性** | 多模态融合、模型不确定性、FBI‑loss、解释型欺诈检测、对抗防御、可信凭证 | 【2】、【19】、【15】、【32】、【22】 |
| **机器学习安全与数据删除** | 机器擦除 (unlearning)、深度残差记忆、量化稀疏 | 【11】、【12】 |
| **面向真实世界的应用** | 卫星影像房价、儿童行为分类、低资源语音、文本到语音、fMRI —— 跨中心学习、联邦学习 | 【7】、【4】、【14】、【18】、【33】、【25】 |
| **新型数据集与基准** | SyntheticFur、OpenFL、DM‑UCB、SM‑UCB、SM‑GPA | 【24】、【25】、【9】 |

> **趋势阐释**：从理论到系统实现，当前研究正围绕 **“如何在有限资源、噪声与不确定性下提升模型的效率、可靠性与可解释性”** 进行多维度突破。尤其是（1）对 **训练过程的几何结构** 进行细致分析，以指导更快的收敛；（2）在 **强化学习** 中引入 **统一的置信上界** 与 **任务‑无关** 评估框架；（3）在 **图/结构学习** 中加入 **平坦度、概率剪枝** 等新颖约束，提升模型可迁移性与推理速度；（4）针对 **安全、隐私与公平** 的需求，提出 **模型删除、对抗防御、统一损失（FBI‑loss）** 等方法。

---

## 二、代表性工作详细解读  

### 1. 基础理论与优化算法  

| 论文 | 核心贡献 | 方法特点 | 实验/理论证据 |
|------|----------|----------|---------------|
| **【1】Why Does Multi‑Epoch Training Help?** | 在 **非凸最小二乘**、满足 **Polyak‑Lojasiewicz (PL)** 条件的风险最小化问题上，证明 **多遍 SGD** 比单遍更快收敛。 | 通过对 **excess risk** 的上界推导，比较 **one‑pass** 与 **multi‑pass** 的收敛速率。 | 给出 **更快的收敛率**（具体形式在原文），在 PL 条件下理论支撑多遍训练的优势。 |
| **【8】Leveraging Non‑uniformity in First‑order Non‑convex Optimization** | 提出 **非均匀光滑 (NS)** 与 **非均匀 Łojasiewicz (NŁ)** 概念，构造 **几何感知的梯度归一化** 方法，实现 **指数收敛**（PG）和 **线性收敛**（GLM）。 | 归一化梯度上升/下降，使得在 **梯度稀疏或平坦** 区域仍能保持加速。 | 在 **policy gradient** 与 **广义线性模型** 两大任务上，实验显示 **收敛速度提升至 O(e⁻ᵗ)**，并且能更快脱离平坦区。 |
| **【20】Convergence and Implicit Bias of Gradient Flow on Overparametrized Linear Networks** | 通过 **梯度流** 分析 **单隐层线性网络**，揭示 **初始化、参数不平衡** 与 **最小范数解** 的关系。 | 证明 **指数收敛** 速率受 **初始化 margin** 与 **不平衡度** 控制，给出 **非渐近上界**。 | 结果说明 **宽层 + 随机初始化** 能保证迭代轨迹接近 **不变集合**，从而实现 **最小范数** 隐式正则化。 |
| **【35】The Dynamics of Gradient Descent for Overparametrized Neural Networks** | 使用 **Lyapunov** 方法，证实 **GD** 在单隐层网络上收敛到 **接近最小范数解** 的点。 | 关键假设：**线性近似误差为零** 时，GD 能实现 **零训练误差** 与良好泛化。 | 与 **Arora et al. (2019)** 的理论相吻合，提供另一种 **收敛分析视角**。 |
| **【30】Improved Algorithms for Agnostic Pool‑based Active Classification** | 在 **agnostic active learning** 场景下，提出 **实验设计导向的查询分布**，避免统一在 **disagreement region** 采样。 | 只需 **ERM** oracle，无超参数，计算代价低。 | 理论上 **不劣于最优 disagreement‑coefficient**，在图像分类实验中显著优于现有 **CAL** 系列。 |
| **【28】Interval Deep Learning for Uncertainty Quantification in Safety Applications** | 将 **区间分析** 融入神经网络训练，得到 **Deep Interval Neural Network (DINN)**，可同时量化 **输入不确定性** 与 **参数不确定性**。 | 使用 **梯度‑基** 优化器，在 **前向传播** 中嵌入 **区间算子**，保留高精度权重用于反向梯度。 | 在 **空气污染传感器噪声** 数据上，DINN 能输出 **有界预测**，证明对 **安全关键** 场景的适用性。 |
| **【9】Value‑at‑Risk Optimization with Gaussian Processes** | 首个 **VaR‑UCB**（Upper Confidence Bound）算法，针对 **黑盒目标函数的 VaR** 最大化提供 **无悔** 保证。 | 先推导 **VaR 的置信上界**，再证明在 **环境随机变量** 的特定取值下，该上界落在 **目标函数置信区间** 内。 | 在 **合成基准、投资组合优化、机器人任务** 三类实验中，取得 **state‑of‑the‑art** 性能。 |
| **【11】DeepObliviate: A Powerful Charm for Erasing Data Residual Memory in Deep Neural Networks** | 提出 **机器擦除** 框架，利用 **中间模型快照** 与 **残余记忆量化** 决定 **再训练停止时机**，实现 **高效数据删除**。 | 只在 **硬盘** 上存储若干 **中间模型**，对待删数据计算 **残余记忆**，对受影响模型进行 **定向再训练**。 | 在 **MNIST、SVHN、CIFAR‑10、Purchase、ImageNet** 上，分别达到 **66.7×–13.7×** 的加速，且在 **准确率** 上仅有轻微下降。 |
| **【12】Quantized Proximal Averaging Network for Analysis Sparse Coding** | 将 **分析稀疏编码** 的 **多惩罚近端平均** 迭代展开为 **可训练网络**，并在 **权重量化** 条件下保持高重建质量。 | 在前向传播中加入 **量化器**，梯度仍基于 **高精度权重**；优化采用 **ADAM** 的改进版。 | 在 **图像压缩** 与 **磁共振成像** 两个任务上，重建误差优于所有同类 **展开网络**，即使在 **极端低位宽** 下亦表现稳健。 |
| **【13】Likelihoods and Parameter Priors for Bayesian Networks** | 提出 **likelihood equivalence** 假设，构建 **从少量评估到大量网络结构的似然与先验** 的统一方法。 | 通过该假设可直接 **计算无缺失数据的边际似然**，并形成 **多元分布参数先验** 的通用框架。 | 理论上提供 **快速构造** 大规模 **贝叶斯网络** 所需的 **似然/先验**，为结构学习提供新工具。 |
| **【23】Provably Convergent Algorithms for Solving Inverse Problems Using Generative Models** | 对 **生成式先验**（如 GAN、VAE）求解逆问题提出 **线性收敛** 的 **非凸算法**，并给出 **模型不匹配** 情形的扩展。 | 关键在于 **特定生成网络结构** 与 **投影‑梯度** 结合，实现 **全局收敛**。 | 实验覆盖 **线性/非线性逆问题**，表现优于传统 **反向传播** 方法。 |

#### 小结  
- **非均匀几何** 与 **PL 条件** 成为解释 **多遍 SGD** 与 **归一化梯度** 加速的核心工具。  
- **梯度流/梯度下降** 的隐式偏置研究正从 **线性网络** 向 **更深层、过参数化** 方向拓展。  
- **主动学习** 与 **安全/不确定性量化** 正在利用 **实验设计** 与 **区间/置信上界** 进行理论保证。  

---

### 2. 强化学习、离线决策与记忆管理  

| 论文 | 任务/场景 | 方法亮点 | 关键实验 |
|------|-----------|----------|----------|
| **【3】Principled Exploration via Optimistic Bootstrapping and Backward Induction (OB2I)** | 深度强化学习中的探索 (MNIST maze、Atari) | 通过 **非参数自助法** 构造 **UCB‑bonus**；采用 **episodic backward update** 传播未来不确定性。 | 在 **MNIST maze** 与 **Atari** 套件上，样本效率显著优于 **RND、Bootstrapped DQN** 等基线。 |
| **【5】Optimal Uniform OPE and Model‑based Offline RL …** | **离线策略评估 (OPE)**、**任务‑无关**、**奖励‑免费** 设置 | 引入 **singleton absorbing MDP** 作为分析工具，得到 **全局 uniform OPE** 暴露的 **Ω(H²S/ d_m ε²)** 下界，并给出 **局部 uniform** 上界 **~O(H² / d_m ε²)**。 | 理论覆盖 **K 个任务**（任务‑无关）与 **奖励‑免费** 两大新情形，展示 **统一复杂度**。 |
| **【36】Online Algorithms and Policies Using Adaptive and Machine Learning Approaches** | 参数不确定系统的 **实时控制** → **RL + 自适应控制** 双环结构 | 外环 **RL** 负责 nominal 轨迹的 **最优性**，内环 **自适应控制** 负责 **收敛到 RL 给出的轨迹**；分别使用 **Lyapunov** 与 **收缩理论** 保障稳定性。 | 在 **四旋翼降落** 场景中，验证 **鲁棒性** 与 **参数学习**（持久激励）并实现 **实时控制**。 |
| **【34】Not All Memories are Created Equal: Learning to Forget by Expiring** | 长序列 Transformer 记忆管理 | **Expire‑Span** 学习每个状态的 **失效时间**，只保留关键记忆；在 **强化学习** 长时序任务上表现优秀；可扩展到 **上万时间步**。 | 在 **强化学习长记忆挑战** 与 **字符级语言模型**、**移动物体追踪** 上创下 **SOTA**。 |
| **【34】（续）** 与 **【3】** 互补：**OB2I** 关注 **探索不确定性**，**Expire‑Span** 关注 **记忆压缩**，共同提升 **深度 RL** 在大规模、长序列任务上的可行性。 |

#### 小结  
- **置信上界 (UCB) 与自助法** 正在与 **深度网络** 融合，以提供 **理论可解释的探索**。  
- **离线 RL** 正从 **点式 OPE** 向 **uniform/任务‑无关** 统一框架演进，**singleton absorbing MDP** 成为关键分析工具。  
- **记忆衰减机制** 为 **Transformer** 系统提供 **计算/内存可伸缩性**，在 RL 长时序任务中展现显著优势。  

---

### 3. 图学习、网络剪枝与结构搜索  

| 论文 | 核心模型/方法 | 创新点 | 实验结果 |
|------|----------------|--------|----------|
| **【6】GIPA: General Information Propagation Algorithm for Graph Learning** | 新型 **图注意力网络**，三大模块：**MLP‑多头注意力**、**节点+边特征传播**、**残差聚合** | 采用 **多层感知机** 替代传统 **点乘**，并将 **边特征** 纳入传播；残差连结提升深层学习能力。 | 在 **Open Graph Benchmark – proteins (ogbn‑proteins)** 上，**ROC‑AUC = 0.8700±0.0010**，领先现有排行榜。 |
| **【21】Neighborhood‑Aware Neural Architecture Search** | 将 **架构平坦度**（邻域性能波动）加入 NAS 目标；提供 **可微分邻域表示** 与 **NA‑RS / NA‑DARTS** 两种实现。 | 假设 **平坦最小** 更易泛化；通过 **聚合邻域表现** 直接在搜索阶段评估 **鲁棒性**。 | 在 **CIFAR‑10/100、ImageNet** 上，**NA‑DARTS
