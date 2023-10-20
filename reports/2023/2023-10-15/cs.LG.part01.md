# 2023-10-15 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑15 cs.LG 当日研究动态报告  

**总体概览**  
本日 33 篇论文涵盖了生成式人工智能、强化学习、图神经网络、联邦学习、组合优化、时间序列预测、可解释性方法以及面向工业、医疗等实际场景的应用。可以将研究热点归纳为以下七大方向：

| 热点方向 | 代表性子主题 | 主要技术/模型 |
|---|---|---|
| **1️⃣ 生成式 AI 与生物/材料设计** | 蛋白质 de novo 设计、数字电路数据合成 | 语言模型、Diffusion、Diffusion‑based 数据蒸馏 |
| **2️⃣ 强化学习（单体 / 多体）与鲁棒/元学习** | 独立自然策略梯度、鲁棒多智能体、跨域记忆、稀疏矩阵填充 | NPG、MIR3、AMAGO、AlphaElimination |
| **3️⃣ 图神经网络（GNN）及其安全/增强** | 有符号图、对比学习、模型逆向、节点生成 | SGA、DropMix、HomoGMI / HeteGMI、LLM4NG |
| **4️⃣ 联邦学习（水平、垂直、多目标）** | 资源高效、攻击防御、跨任务多目标 | FLrce、VFLAIR、FMOL、Federated Multi‑Objective Learning |
| **5️⃣ 组合优化与离散求解** | 列生成+RL、分支界限学习、稀疏矩阵重排、K‑means 大规模优化 | RLHH、AlphaElimination、ML‑for‑B&B、Score‑Based Discrete Opt. |
| **6️⃣ 时间序列与需求预测** | 跨域统一模型、波动预测、概率预测 | UniTime、XRMDN |
| **7️⃣ 可解释性与公平性** | PCA 公平性、非对称 Shapley、ALE 推断、Topological 特征解释 | Item‑Weighted PCA、ASV、ALE‑based CI、PH‑ML XAI |

下面对每个方向进行详细展开，并在每个子主题中逐篇说明核心贡献、方法特点、实验设置以及可能的影响。

---

## 1️⃣ 生成式 AI 与生物/材料设计  

### 1.1 生成式 AI 在 **de novo 蛋白质设计**  
**论文 [1] – *Generative artificial intelligence for de novo protein design***  
- **核心贡献**：系统综述了语言模型、Diffusion、Transformer 等生成式架构在蛋白质序列/结构生成中的最新进展。  
- **方法特点**：  
  - **语言模型**（如 Protein‑BERT、ESM）捕捉序列共演化信息；  
  - **Diffusion 过程** 用于在连续潜空间中平滑采样，从而生成折叠可行的三维结构。  
- **关键挑战**：缺乏统一的 **in‑silico 评价指标**（如结构预测分数、功能预测分数）导致实验优先级难以确定；难以生成 **大幅构象变化** 或 **受翻译后修饰调控** 的蛋白。  
- **对行业的意义**：实验成功率已逼近 20%，预示着从“自然进化”向“机器驱动”的蛋白质工程转型。  

### 1.2 生成式 AI 在 **数字电路数据合成**  
**论文 [29] – *Enhancing ML model accuracy for Digital VLSI circuits using diffusion models***  
- **核心贡献**：首次将 **Diffusion Model** 用于生成 **22 nm CMOS** 电路仿真数据（HSPICE），解决真实电路仿真数据稀缺的问题。  
- **实验流程**：  
  1. 采集真实仿真得到的电压/功耗时序；  
  2. 用 Diffusion 训练条件概率模型；  
  3. 生成合成数据后，与原始数据一起训练回归/分类模型。  
- **结果**：合成数据在预测模型上的提升显著（MAE、R² 均优于仅使用少量真实数据的基线），证明 **数据蒸馏** 能够直接提高 VLSI 设计的预测精度。  

### 1.3 **自回归数据蒸馏**（与上述方向相辅）  
**论文 [27] – *Farzi Data: Autoregressive Data Distillation***  
- 通过 **逆向微分** 与 **Adam 的 Hessian‑Vector Product** 对自回归任务（如语言模型、序列推荐）进行 **极度压缩**（仅 0.1% 原始样本），在 **SeqRec** 与 **LM** 上保持 98‑120% 完整数据性能。  
- 该技术为 **大模型的训练数据需求** 提供了新思路，可直接服务于后续的 **Protein‑design** 或 **VLSI** 领域的高质量 synthetic data 生成。

---

## 2️⃣ 强化学习（单体 / 多体）与鲁棒/元学习  

### 2.1 **独立自然策略梯度（NPG）在马尔可夫潜在博弈**  
**论文 [5] – *Provably Fast Convergence of Independent Natural Policy Gradient for Markov Potential Games***  
- 证明在 **Markov Potential Game** 中，**独立 NPG**（每个智能体独立执行 NPG，依赖精确的策略评估 oracle）能够在 **O(1/ε)** 迭代内达到 **ε‑Nash**。  
- 该收敛速率与 **单智能体** 情形相同，显著优于以往 **O(1/ε²)** 的多智能体结果。  
- 实验：在 **synthetic 潜在游戏** 与 **拥堵游戏** 上验证理论界限。  

### 2.2 **鲁棒多智能体强化学习**  
**论文 [15] – *Robust Multi-Agent Reinforcement Learning by Mutual Information Regularization***  
- 将 **鲁棒性** 表述为 **信息瓶颈**：在常规训练中加入 **Mutual Information Regularization (MIR3)**，最大化对 **最坏情境** 的下界。  
- 关键发现：MIR3 等价于抑制智能体对同伴行为的过度依赖，从而在 **StarCraft II** 与 **机器人群体控制** 中提升 **鲁棒性 14.29%**（真实部署）且不牺牲合作性能。  

### 2.3 **大尺度 In‑Context RL**  
**论文 [26] – *AMAGO: Scalable In-Context Reinforcement Learning for Adaptive Agents***  
- 使用 **长序列 Transformer** 直接在 **完整 rollout** 上做 **并行训练**，克服了过去 **off‑policy in‑context RL** 的记忆、规划时限和模型规模瓶颈。  
- 通过 **多目标回溯标签（hindsight relabeling）** + **稀疏奖励**，在 **open‑world procedurally‑generated 环境** 中完成 **多指令执行**，展示了 **元学习** 与 **长期记忆** 的极佳兼容性。  

### 2.4 **使用强化学习优化稀疏矩阵填充**  
**论文 [17] – *Alpha Elimination: Using Deep Reinforcement Learning to Reduce Fill-In during Sparse Matrix Decomposition***  
- 将 **稀疏矩阵重排** 视为 **单玩家博弈**，采用 **Monte‑Carlo Tree Search + NN**（类似 AlphaZero）搜索最优“消元顺序”。  
- 实验表明在 **LU 分解** 中生成的非零数显著低于传统启发式（如 Minimum Degree、Nested Dissection），而 **运行时** 与启发式相当。  

---

## 3️⃣ 图神经网络（GNN）及其安全/增强  

### 3.1 **有符号图神经网络的图增强**  
**论文 [4] – *SGA: A Graph Augmentation Method for Signed Graph Neural Networks***  
- 针对 **正负链接** 的 **稀疏性** 与 **不平衡三角形**，提出 **Signed Graph Augmentation (SGA)**：  
  1. 用已有 SGNN（如 SGCN、GAT）**编码** 生成潜在结构候选边；  
  2. **评估** 候选边的 “训练难度”，挑选最有价值的进行 **数据增强**；  
  3. 引入 **难度感知的训练策略**（类似 curriculum learning）。  
- 在 **6 大真实有符号网络**（Bitcoin‑alpha、Epinions 等）上，AUC、F1 均提升 **22.2%–48.8%**，显著突破当前基准。  

### 3.2 **图对比学习的硬负样本生成**  
**论文 [8] – *DropMix: Better Graph Contrastive Learning with Harder Negative Samples***  
- 传统 **Mixup** 在图对比学习中会导致 **信息丢失**；DropMix 先 **hard‑negative selection**（局部 & 全局视角），再在 **子维度** 上混合，降低信息稀释。  
- 在 **6 个 benchmark**（包括 PCQM4M）上提升 **对比学习下游任务**（节点分类、图分类）的表现。  

### 3.3 **GNN 模型逆向攻击**  
**论文 [12] – *Model Inversion Attacks on Homogeneous and Heterogeneous Graph Neural Networks***  
- 提出 **HomoGMI** 与 **HeteGMI** 两种基于 **梯度下降** 的 **模型逆向攻击**，目标是最大化 **交叉熵损失** 与 **1/2‑order proximity**，从而 **重建训练图结构**。  
- 首次对 **异构 GNN（HeteGNN）** 进行逆向攻击，实验在 **Cora‑Het** 与 **ACM** 等数据集上显著超越现有攻击。  
- 对 **GNN 隐私防护**（如 differential privacy、graph perturbation）提出了更高的安全要求。  

### 3.4 **利用大语言模型为图节点生成**  
**论文 [20] – *Leveraging Large Language Models for Node Generation in Few-Shot Learning on Text-Attributed Graphs***  
- **LLM4NG** 使用 **LLM**（如 GPT‑4）**从标签语义抽取**并 **生成** 新的 **文本节点**，随后通过 **edge predictor** 将这些节点接入原图。  
- 在 **ogbn‑arxiv**（1‑shot）上提升 **76%**，在 **few‑shot** 场景中显著提升 **节点分类** 的准确率，展示了 **跨模态**（语言 ↔ 图）协同的潜力。  

---

## 4️⃣ 联邦学习（水平、垂直、多目标）  

### 4.1 **资源高效的联邦学习**  
**论文 [11] – *FLrce: Resource-Efficient Federated Learning with Early-Stopping Strategy***  
- 引入 **关系型客户端选择**（基于贡献度） + **早停机制**，在 **IoT 边缘** 场景下显著降低 **计算**（≥30%）与 **通信**（≥43%）成本。  
- 通过 **效果显著的客户端** 加速全局模型收敛，提升了 **异构数据** 环境下的收敛速度。  

### 4.2 **垂直联邦学习的开源基准**  
**论文 [14] – *VFLAIR: A Research Library and Benchmark for Vertical Federated Learning***  
- **VFLAIR** 提供 **统一框架**，支持 **多模型**、**多数据集**（包含金融、广告、医疗），并实现 **11 种攻击** 与 **8 种防御** 的统一评估。  
- 基准实验揭示：在 **特征切分** 场景下，**加密（Homomorphic）** 与 **差分隐私** 防御的 ** trade‑off**。  

### 4.3 **联邦多目标学习（FMOL）**  
**论文 [19] – *Federated Multi-Objective Learning***  
- 将 **多目标优化（MOO）** 引入 **联邦学习**：不同客户端可拥有 **不同目标函数**（如 精度 vs 能耗）。  
- 提出 **FMGDA** 与 **FSMGDA** 两种 **多梯度聚合** 方法，保持 **单目标 FL** 的 **收敛速率**（相同的 O(1/√T)）。  
- 实验覆盖 **图像分类**、**时间序列预测**，显示在 **非同构目标** 情况下仍能实现 **Pareto 前沿** 的合理逼近。  

### 4.4 **联邦强化学习在 V2X 资源分配**  
**论文 [18] – *Federated Reinforcement Learning for Resource Allocation in V2X Networks***  
- 通过 **FRL** + **ADMM** 的 **inexact** 迭代（policy‑gradient 子问题 + 自适应二阶步长），实现 **V2X** 中的 **频谱 / 时隙** 分配。  
- 收敛性得到理论保证，实验在 **CARLA‑V2X** 环境中相较于单端 RL 与传统优化提升 **收敛速度** 与 **系统吞吐**。  

---

## 5️⃣ 组合优化与离散求解  

### 5.1 **列生成（CG）+ 强化学习超启发式**  
**论文 [2] – *Enhancing Column Generation by Reinforcement Learning-Based Hyper‑Heuristic for Vehicle Routing and Scheduling Problems***  
- **RLHH** 在每轮 CG 中 **选择** 低层启发式（构造 **reduced network**），从而 **加速** 约束最短路径求解。  
- 在 **VRPTW** 与 **BDSP** 上分别实现 **成本下降 27.9% / 15.4%**，且 **计算时间不增**，为 **CG** 与 **RL** 的深度融合提供了新范式。  

### 5.2 **机器学习加速分支界限**  
**论文 [28] – *On Statistical Learning of Branch and Bound for Vehicle Routing Optimization***  
- 训练 **GCNN / GraphSAGE / GAT** 来 **模仿 Strong Branching** 决策，显著降低 **B&B** 中的节点选择成本。  
- 在 **CVRPLIB** 7 种拓扑上，模型预测的分支策略能 **匹配或超越** 强分支效果，同时把 **求解时间** 降至 **1/5‑1/3**。  

### 5.3 **稀疏矩阵填充的强化学习**（已在 2.4 中说明）  

### 5.4 **大规模 K‑means 优化综述**  
**论文 [13] – *Comparative Analysis of Optimization Strategies for K‑means Clustering in Big Data Contexts: A Review***  
- 对 **并行化、近似、采样** 三大类技术做 **LIMA（Less Is More）** 评价（速度、聚类质量、实现简洁度）。  
- 结论：**分布式 Spark‑Kmeans** 对极大数据集最快；**Mini‑Batch** 在速度‑质量平衡上最优；**coreset** 则在极端规模下提供最小的 **存储** 开销。  

### 5.5 **离散优化的 Score‑Based 方法**  
**论文 [22] – *Score-Based Methods for Discrete Optimization in Deep Learning***  
- 用 **score function** 代替 **边际增益**，结合 **embedding** 与 **自动微分** 的并行优势，在 **对抗集合分类** 上实现 **更快**、**更好** 的近似解。  

---

## 6️⃣ 时间序列与需求预测  

### 6.
