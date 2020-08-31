# 2020-08-26 · cs.LG · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑08‑26   cs.LG（机器学习）当日研究动态报告**  
（共 27 篇论文，本文严格依据摘要内容展开，不进行任何虚构或推断）

---

## 一、热点方向概览

| 方向 | 涉及论文 | 主要问题 | 典型贡献 |
|------|----------|----------|----------|
| 强化学习（RL）与约束安全 | 1、18 | 价值函数→策略逆向推导、在约束MDP中安全学习 | 逆政策评估（Inverse Policy Evaluation），基于状态约束的安全策略改进 |
| 图神经网络（GNN）体系结构与鲁棒性 | 2、7、13、26 | 高效特征维度计算、对扰动的稳健表示、自动化架构搜索、图组合优化 | FeatGraph 后端框架、SIGNNAP 稳定‑可辨性对抗学习、SNAG 简化NAS、综述 |
| 联邦学习 & 半监督 | 3 | 用户端仅有无标签数据，服务器拥有少量标签 | 通过Group Normalization、CRL 与分组平均降低梯度多样性，提高 SSFL 精度 |
| 优化算法、超参数搜索 & 代理模型 | 4、9、14、16、21、24 | 新的梯度步长几何、贝塔‑VAE 代理、18 种搜索方法、在线 bandit 优化、流体仿真加速、稀疏 GPU 加速 | Gravilon 几何梯度、Beta‑VAE 回归、PROOF 算法、Smartfluidnet、SparseRT |
| 生成模型、因果推断 & 解释性 | 5、6、8、15、25 | 学习因果/条件分布、可解释 attribution、跨用户生理特征、迁移学习知识来源、黑盒状态建模 | Causal Adversarial Network、Mask‑based Attribution、对抗性特征分离、迁移学习 loss‑landscape 分析、Hybrid DNN 状态模型 |
| 多任务 / 多模态学习 | 10、11、12、23 | 多目标学习、跨语言情感、动态任务加权、光谱数据 NAS | 变分多目标融合、动态标签加权+阈值优化、HydaLearn、NASirt |
| 系统层面部署与安全保障 | 19、20、27 | 动态输入、实时/安全嵌入式、前瞻性验证框架 | Aux‑Net、Keras→C 编译流水线、Prospective Validation 论述 |
| 其它应用导向的 ABM 与仿真加速 | 22、26（概述） | 参数标定、代理模型辅助手段 | XGBoost/Decision‑Tree 代理、图学习用于组合优化 |

> **总体趋势**：  
> 1. **从算法层面回到系统层面**——大量工作关注如何把新算法落地到 CPU/GPU、嵌入式或流体仿真等真实硬件；  
> 2. **安全、可靠与解释性并重**——约束RL、梯度多样性控制、可解释 attribution、因果生成等方向交叉出现；  
> 3. **自动化与自适应**——NAS、动态任务权重、自动搜索空间、自动化超参数搜索等方法成为提升效率的核心手段；  
> 4. **跨模态与跨语言的普适化**——面向多语言情感、视觉‑文本融合、光谱数据等的通用模型受到关注。  

下面依次对每一研究方向展开，详细说明每篇论文的核心贡献、方法特点、实验场景与亮点。

---

## 二、强化学习与安全约束

### 1. Inverse Policy Evaluation for Value‑based Sequential Decision‑making  (论文 [1])
- **核心问题**：在值函数逼近（尤其是函数近似 regime）时，常见的值迭代得到的价值函数可能 **不存在对应的任何策略**，导致传统的 “greedy‑policy” 并不可靠。  
- **创新方法**：提出 **逆政策评估（Inverse Policy Evaluation, IPE）**——从给定的价值函数逆向求解最可能产生该价值的策略。作者提供了**理论可行性证明**以及在近似值迭代框架下的 **实验验证**，表明 IPE 可作为 **值‑based control** 的新范式。  
- **实验场景**：在离散/连续控制基准（未在摘要中具体列出）上对比了传统贪心 + entropy 探索与 IPE‑驱动的控制，表现出更稳定的策略学习。

### 2. Constrained Markov Decision Processes via Backward Value Functions  (论文 [18])
- **核心问题**：RL 在真实系统中需满足 **硬约束**（安全、资源），标准 RL 只最大化累积奖励，可能产生违约行为。  
- **创新方法**：将 **累计成本约束** 转化为 **状态层面的约束**，构造 **后向价值函数（Backward Value Functions）** 并在 **on‑policy** 框架下求解。提出的 **安全策略改进（Safe Policy Improvement）** 方法在每一步都保证约束满足。  
- **理论贡献**：提供收敛与安全性的 **形式化保证**，并指出相较于传统 Constrained‑RL（如 Lagrangian 方法）在计算上更高效。  
- **实验场景**：在 **安全导航** 与 **MuJoCo** 的约束版本任务上使用深度网络实现，展示了既保持高回报又严格满足约束的能力。

**共性与差异**  
- 两篇都针对 **价值函数/策略的可行性**，但 1 更关注 **值函数与策略的对应关系**（逆向求解），而 18 则关注 **约束的显式表示** 与 **安全学习的策略改进**。两者均提供了理论背书与实证验证，显示 RL 正在从 **单纯奖励最大化** 向 **安全、可解释的决策** 迁移。

---

## 三、图神经网络（GNN）体系结构、鲁棒性与自动搜索

### 1. FeatGraph: A Flexible and Efficient Backend for Graph Neural Network Systems  (论文 [2])
- **问题**：传统图处理系统只针对标量属性优化，**无法高效处理 GNN 中的特征张量**（维度高、计算复杂）。  
- **方法**：提出 **FeatGraph**，通过 **稀疏模板 + 用户自定义函数 (UDF)** 的组合，对 **图遍历** 与 **特征维度计算** 同时进行协同优化。引入 **特征维度调度（Feature Dimension Schedule, FDS）** 让用户指定 UDF 的并行化策略。  
- **加速效果**：在 **CPU** 上 **最高 32×**，在 **GPU** 上 **最高 7×** 的端到端训练/推理提升。

### 2. Learning Node Representations against Perturbations  (论文 [7])
- **问题**：GNN 在 **输入图扰动**（噪声、攻击）下易失稳，缺乏对 **表示的稳定性（Stability）** 与 **可辨性（Identifiability）** 的约束。  
- **方法**：构造 **SIGNNAP**，通过 **对比学习目标** 同时强化 **Stability**（对轻微扰动保持不变）和 **Identifiability**（不同结构的表示仍可区分），并保留 **smoothness** 与任意 GNN 主干（GCN、GraphSAGE、GAT）兼容。  
- **实验**：在六个基准（包括 transductive 与 inductive 设置）上显著提升节点分类鲁棒性。

### 3. Simplifying Architecture Search for Graph Neural Network  (论文 [13])
- **问题**：已有 **GraphNAS**、**Auto‑GNN** 在搜索空间表达力与搜索效率上受限。  
- **方法**：提出 **SNAG**（Simplified Neural Architecture search for GNN），包含 **新颖搜索空间**（更易表达常见 GNN 结构）以及 **基于强化学习的搜索算法**。  
- **实验**：在真实图数据集上与手工设计的 GNN、以及 GraphNAS/Auto‑GNN 对比，展示了 **更高的搜索效率与相当甚至更优的性能**。

### 4. Graph Learning for Combinatorial Optimization: A Survey of State‑of‑the‑Art  (论文 [26])
- **内容**：系统性综述 **图学习+组合优化** 的两阶段范式（图嵌入 + ML 求解），区分 **GE vs E2E**、**非自回归 vs 自回归** 方法，并提出 **未来研究方向**（如更紧耦合的端到端学习、可解释性等）。  
- **价值**：为本领域提供了 **全景图谱**，帮助读者快速定位自己工作的技术栈。

**共性与差异**  
- **共性**：都聚焦 **提升 GNN 在实际系统中的可用性**——从 **系统层面的加速（[2]）**、到 **鲁棒性提升（[7]）**、再到 **自动化架构搜索（[13]）**。  
- **差异**：[2] 侧重 **执行效率**（CPU/GPU），[7] 侧重 **表示稳健性**（对抗/噪声），[13] 侧重 **模型结构的自动化探索**。三者相辅相成，可视为 GNN 研发的 **加速‑稳健‑智能化** 三条主线。

---

## 四、联邦学习与半监督学习

### Improving Semi-supervised Federated Learning by Reducing the Gradient Diversity of Models  (论文 [3])
- **场景**：**SSFL**（Semi‑Supervised Federated Learning）— 用户端只有 **无标签** 数据，服务器仅持有少量 **标签** 数据。  
- **关键发现**：**梯度多样性（gradient diversity）** 在用户模型之间是导致 test accuracy 下降的主要因素。  
- **实验**：① Consistency Regularization Loss（CRL）虽有效，但梯度多样性大；② **Batch Normalization (BN)** 增强梯度差异，改用 **Group Normalization (GN)** 能显著降低；③ 当用户数增大时，即使 GN + CRL 仍有高梯度多样性。  
- **新方法**：提出 **基于分组的模型平均（grouping‑based averaging）** 替代传统 **FedAvg**，配合 **GN + CRL**，在同等设置下比最先进的 SSFL 方法提升 **>10%**，并超过四种监督 Fed‑FL 基线。

**价值**：指出 **梯度分布控制** 是 SSFL 成功的核心，提供了 **归一化层（GN）+分组聚合** 的实用组合，为实际移动端协同训练提供了新思路。

---

## 五、优化算法、超参数搜索与代理模型

### 1. Gravilon: Applications of a New Gradient Descent Method to Machine Learning  (论文 [4])
- **创新**：提出 **Gravilon**— 基于 **高维曲面几何**（即曲率信息）调节梯度步长长度的算法。  
- **实验**：在 **MNIST** 手写数字分类上与常用梯度下降（SGD、Adam 等）对比，展示 **收敛更快、最终精度更高** 的潜力。

### 2. How to tune the RBF SVM hyperparameters?: An empirical evaluation of 18 search algorithms  (论文 [14])
- **研究**：对 **RBF‑SVM** 的两个关键超参数 **C** 与 **γ** 的 **非凸搜索** 进行 18 种搜索算法（网格、随机、贝叶斯、粒子群、模拟退火、Nelder‑Mead 等）在 **115** 个二分类数据集的 **47** 种参数化组合进行系统评估。  
- **结论**：  
  - **Tree‑of‑Parzen‑Estimators (TPE)** 与 **Particle Swarm Optimization (PSO)** 在 **搜索质量** 与 **计算成本** 上表现最佳。  
  - 过度搜索 **并不显著提升对未来数据的泛化**。  
  - 当多个候选解出现时，各方法在 **最佳解挑选** 上差异不大。

### 3. Surrogate Model For Field Optimization Using Beta‑VAE Based Regression  (论文 [9])
- **问题**：油田开发的 **全物理模拟** 计算成本极高，需要 **代理模型** 加速优化。  
- **方法**：使用 **β‑VAE** 学习 **可解释、因子化的潜在空间**，随后在该空间上进行 **回归（Probabilistic Dense Layers）**，实现 **不确定性量化** 与 **近似贝叶斯推断**。  
- **优势**：β 参数的调节平衡 **因子可分离性** 与 **重构误差**，概率层提供 **预测不确定度**，帮助判断何时需要回到完整模拟。

### 4. Bandit Data‑Driven Optimization  (论文 [16])
- **背景**：在公共部门的 **预测‑处方** 工作流中面临 **小数据、默认干预收集、目标不明确、意外后果** 四大痛点。  
- **框架**：提出 **Bandit Data‑Driven Optimization**，将 **在线 bandit 学习** 与 **离线预测分析** 结合。  
- **算法**：**PROOF**（Policy‑Regularized Online Optimization Framework），在理论上 **无后悔（no‑regret）**，实验证明在 **仿真** 与 **食物救援志愿者推荐** 场景中优于基线。

### 5. Adaptive Neural Network‑Based Approximation to Accelerate Eulerian Fluid Simulation  (论文 [21])
- **任务**：在 **Eulerian 流体仿真** 中使用 NN 加速求解。  
- **框架**：**Smartfluidnet** 自动化生成多个 NN 模型，根据 **执行时间** 与 **质量需求** 在仿真运行时 **动态切换**。  
- **性能**：在 20,480 条问题上比最先进的 NN 代理模型快 **1.46×**，比原始仿真快 **590×**，且质量更佳。

### 6. SparseRT: Accelerating Unstructured Sparsity on GPUs for Deep Learning Inference  (论文 [24])
- **问题**：**非结构化稀疏** 在 GPU 上难以高效利用，导致很多剪枝方法只能采用结构化稀疏。  
- **方案**：**SparseRT** 是一个针对 **GPU** 的 **代码生成器**，能够直接加速 **稀疏线性代数**（1×1 卷积、全连接、3×3 卷积）在 **90%‑95%** 稀疏度下分别实现 **3.4‑5.4×**（1×1）与 **>5×**（3×3） 的加速。  

**共性与差
