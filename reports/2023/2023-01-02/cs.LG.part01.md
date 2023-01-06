# 2023-01-02 · cs.LG · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑01‑02 cs.LG 每日研究动态报告**  
（共 18 篇论文，按主题归类并逐篇阐释核心贡献、技术路径、实验设置及潜在影响，兼顾非专业读者的可读性）

---

## 一、热点方向概览

| 主题 | 代表性论文 | 关键技术关键词 |
|------|-----------|----------------|
| **投影自由的在线学习与高效优化** | ① Efficient Online Learning with Memory via Frank‑Wolfe Optimization、⑦ Stochastic Variable Metric Proximal Gradient with variance reduction | Online Convex Optimization with Memory、Frank‑Wolfe (OFW)、Hedge、变量度量、SPIDER、方差约减 |
| **强化学习在时序决策与控制中的应用** | ② On the Challenges of using Reinforcement Learning in Precision Drug Dosing、⑯ Deep reinforcement learning for irrigation scheduling | PAE‑POMDP、马尔可夫假设、递归策略、深度RL、农业灌溉、药物血糖控制 |
| **隐私保护与鲁棒决策** | ⑤ Local Differential Privacy for Sequential Decision Making…、⑨ Training Differentially Private Graph Neural Networks…、⑭ Robust Average‑Reward Markov Decision Processes | 本地差分隐私 (LDP)、非平稳 bandit、随机游走子图、鲁棒 MDP、相对价值迭代 |
| **噪声标签学习与样本选择** | ③ Knockoffs‑SPR: Clean Sample Selection in Learning with Noisy Labels | Scalable Penalized Regression、Knockoff 过滤、False‑Selection‑Rate 控制 |
| **特征/样本压缩与模型裁剪** | ④ Learning to Maximize Mutual Information for Dynamic Feature Selection、⑩ SparseGPT: Massive Language Models Can Be Accurately Pruned in One‑Shot、⑱ GPU accelerated matrix factorization… | 条件互信息、Amortized Optimization、一次性稀疏化、半结构化稀疏、GPU‑Block SGD |
| **高维缺失值插补与表格数据聚类** | ⑥ Chains of Autoreplicative Random Forests…、⑪ Deep Clustering of Tabular Data by Weighted Gaussian Distribution Learning | 多标签随机森林、SNP 数据、Gaussian Cluster Embedding、Autoencoder |
| **知识图谱的归纳链接与排序** | ⑧ IRT2: Inductive Linking and Ranking in Knowledge Graphs of Varying Scale | 归纳链接预测、低质量文本、排名评估 |
| **时空序列预测与社会网络动力学** | ⑫ A Concurrent CNN‑RNN Approach for Multi‑Step Wind Power Forecasting、⑬ Tweet's popularity dynamics | CNN‑RNN 融合、全局风电预测、LGBM‑CNN 混合、社交媒体病毒传播模式 |
| **能源系统与跨地区转移学习** | ⑰ Transferable Energy Storage Bidder | 卷积 LSTM、模型‑基优化、转移学习 |
| **新颖的无监督表征学习** | ⑮ OF‑AE: Oblique Forest AutoEncoders | 斜树（oblique）分割、稀疏线性约束、AutoEncoder |

上述主题在本日提交的 18 篇论文中呈现出**方法创新与实际场景并重**的趋势：一方面，学者们不断突破传统的投影、梯度或隐私约束；另一方面，针对**工业、能源、农业、医疗**等真实业务的端到端实验验证也日渐增多。

---

## 二、主题拆解与代表性工作

### 1. 投影自由的在线学习与高效非凸优化  
**代表论文**：①、⑦  

- **核心贡献**  
  - **①** 首次将 **Online Frank‑Wolfe (OFW)** 与 **Hedge** 融合，形成 **带记忆的投影自由在线学习算法**，在 **动态 regret**（对随时间变化的最优策略的累计差距）上给出理论上界。算法被成功用于 **线性时变系统的在线控制**，在噪声环境下实现对任意时变线性反馈控制策略的有界 regret。  
  - **⑦** 提出 **3P‑SPIDER**（Perturbed Proximal Preconditioned SPIDER），在 **非凸复合优化**（finite‑sum + 变量度量 + 前向‑后向分解）场景下实现 **方差约减** 与 **预条件化** 的双重加速，并给出 **ε‑近似 stationary** 的显式收敛率。实验以 **带随机效应的逻辑回归** 为例，说明不同预条件矩阵和 minibatch 大小对收敛速度的影响。  

- **技术亮点**  
  - 取消 **投影**（投影到可行域）带来的 O(d³) 计算瓶颈，改用 **Frank‑Wolfe** 的线性优化子步骤。  
  - **记忆机制** 让当前损失依赖过去的决策，适配 **控制系统**、**统计套利** 等时序依赖强的任务。  
  - **3P‑SPIDER** 将 **SPIDER**（方差约减）与 **可变度量前向-后向** 框架结合，首次在 **复合非凸** 场景下提供 **统一的收敛分析**。  

- **实验场景**  
  - ① 在 **线性时变系统**（LTV）仿真实验中，与传统投影‑based 在线控制方法相比，表现出更小的累计 regret。  
  - ⑦ 在 **含随机效应的逻辑回归** 中，对比 **SGD、Adam、原始 SPIDER** 等基线，展示了更快的收敛并在相同计算预算下取得更低的目标函数值。  

### 2. 强化学习在精准药物剂量与灌溉调度中的挑战  
**代表论文**：②、⑯  

- **核心贡献**  
  - **②** 针对 **药物剂量** 中的 **延迟 & 持续作用**（prolonged action effect）导致的 **马尔可夫假设** 失效，提出 **PAE‑POMDP** 框架，并给出一种 **将 PAE‑POMDP 转化为 MDP** 的简单转换（通过在状态中显式加入动作持续时间的统计特征）。在 **血糖控制** 任务上，转换后模型在 **奖励函数**（基于血糖水平的临床指标）上显著优于直接使用原始 POMDP 的基线。  
  - **⑯** 构建了 **基于深度强化学习的灌溉调度框架**，输入 9 维作物/土壤/气象状态，输出 **5 种灌溉量的概率分布**。使用 **APSIM‑Wheat** 作物模型仿真 1981‑2010 年气象数据进行训练，并在 2011‑2020 年的真实气象序列上做前向测试，整体利润提升最高 **17%**。  

- **技术亮点**  
  - **②** 通过 **状态扩展**（加入动作持续效应的计数）实现 **Markov化**，使得所有 **off‑the‑shelf RL** 算法（如 DDPG、PPO）可直接使用，且在 **时间与内存** 消耗上比 **递归网络**（RNN）更经济。  
  - **⑯** 将 **深度 RL** 与 **作物模型仿真** 紧密耦合，提供了 **可解释的策略**（灌溉量概率），并通过 **跨年验证** 展示出稳健性。  

- **实验设置**  
  - **②**：构造了一个 **toy 控制任务**（延迟动作的经典摆动系统）和 **真实血糖控制**（使用公开的 **UVa‑MIMIC** 数据），两者均使用同一 **临床奖励**（血糖波动最小化）。  
  - **⑯**：在 **APSIM‑Wheat** 中模拟 7 条不同土壤层的水分动态，比较了 **深度 RL**、**传统经验规则** 与 **线性回归** 基线。  

### 3. 隐私保护与鲁棒决策  
**代表论文**：⑤、⑨、⑭  

- **⑤ – 本地差分隐私 (LDP) 与非平稳多臂赌博**  
  - 将 **non‑stationary stochastic corrupt bandits** 引入 **LDP** 约束，提出 **SW‑KLUCB‑CF**（Sliding‑Window KL‑UCB with Corrupt Feedback）。在 **环境突变次数** 已知/未知两种设定下，理论上证明 **regret 上界** 与 **最佳已知**（如 **EXP3.S**）相匹配，且满足 **ε‑LDP** 要求。  

- **⑨ – 隐私保護的图神经网络 (GNN) 训练**  
  - 通过 **随机游走采样** 将原图划分为 **不相交子图**，对每个子图独立执行 **DP‑SGD**，实现 **节点级别的差分隐私**。三种采样策略（**simple random walk、biased walk、Metropolis‑Hastings**）分别在 **节点度分布**、**信息保真度** 上进行分析，实验在 **Reddit、ogbn‑arxiv、Protein‑Protein** 等大规模图上显著超过 **DP‑GNN‑Baseline**（仅在浅层 GCN 上可行）。  

- **⑭ – 鲁棒平均奖励 MDP**  
  - 先用 **折扣 MDP** 近似 **平均奖励**，证明当 **γ → 1** 时 **robust discounted value** 收敛到 **robust average‑reward**，并给出 **discounted → average** 的策略迁移理论。随后直接推导 **robust Bellman 方程**，设计 **robust 相对价值迭代 (R‑RVI)**，在 **随机游动** 和 **库存管理** 两个实验中验证了 **最坏情形下的收益上限**。  

- **共同趋势**  
  - **理论上界与实际实现相结合**：①、⑤、⑨ 均在 **隐私/鲁棒性约束** 下提供 **近似最优 regret/accuracy**；  
  - **数据划分/滑动窗口** 成为**降低依赖性**、**控制泄露**的核心手段。  

### 4. 噪声标签学习与干净样本筛选  
**论文**：③ Knockoffs‑SPR  

- **主要思路**  
  - 将 **网络特征 → one‑hot 标签** 的线性关系建模为 **Scalable Penalized Regression (SPR)**，其中 **均值偏移参数** 为噪声指示。若偏移为 **0**，对应样本被判定为 **干净**。  
  - 在 **一般情形** 下，部分噪声样本仍可能被误判。为此引入 **Knockoff 过滤器**，构造 **伪标签 (knockoff)**，在 **控制 False‑Selection‑Rate (FSR)** 的前提下进一步过滤。  

- **创新点**  
  - **理论保证**：在满足特定 **稀疏可辨识条件** 时，SPR 能 **精确恢复干净样本**；加入 Knockoff 后即使条件不满足，也能 **上界 FSR**。  
  - **可扩展性**：采用 **split‑and‑parallel** 策略，将大规模训练集拆分为若干块并行求解，大幅降低内存占用。  

- **实验**  
  - 在 **CIFAR‑10 / Clothing1M** 等噪声标签基准以及真实 **WebVision** 数据上，与 **Co‑Teaching、MentorNet** 等强基线相比，**准确率提升 2–5%**，且在 **半监督** 设置下进一步提升。  

### 5. 动态特征选择与模型压缩  
**论文**：④、⑩、⑱  

- **④ – 基于互信息的动态特征选择**  
  - 将 **条件互信息 (CMI)** 视作 **贪心准则**，提出 **Amortized Optimization** 框架学习 **CMI 近似函数**，使得在训练阶段无需访问完整 **数据分布 oracle**。实验在 **UCI、Finetune‑BERT** 等数据上显示，所学策略接近 **optimal greedy**，在 **特征获取成本** 受限的任务中显著优于 **RL‑based** 方法。  

- **⑩ – SparseGPT：一次性大模型稀疏化**  
  - 研发 **SparseGPT**：在 **GPT‑family**（OPT‑175B、BLOOM‑176B）上通过 **一次性无再训练** 的 **二阶近似剪枝** 把 **权重矩阵** 按 **列/行** 方向压缩至 **50%–60%** 稀疏度，仍保持 **perplexity** 几乎不变。方法支持 **半结构化模式 (2:4、4:8)**，并可与 **量化 (int8、float16)** 兼容。整体剪枝耗时 **<4.5h**（单机 8×A100），实现了 **“可即插即用”** 的模型压缩。  

- **⑱ – GPU‑Block 基于 SGD 的矩阵分解**  
  - 针对 **GPU 显存限制**，提出 **Block‑based SGD**，将矩阵分解任务划分为 **相互独立的块**（Block Diagonal），每块在单个 GPU 或多个 GPU 上并行执行。实验在 **MovieLens‑20M、Yahoo! Music** 等大规模推荐数据上，**RMSE** 与 CPU‑基准相差 <0.01，但 **加速比** 达 **10‑30×**。  

- **共性与趋势**  
  - **一次性/单步处理**：④ 的 **amortized** 学习、⑩ 的 **一次性稀疏化**、⑱ 的 **块并行** 均追求 **降低训练/推理成本**，避免多轮迭代。  
  - **可解释性/结构化**：④ 直接对应 **信息论** 解释，⑩ 支持 **半结构化稀疏**（硬件友好），⑱ 保持 **块稀疏结构** 便于分布式部署。  

### 6. 高维缺失值插补与表格数据聚类  
**论文**：⑥、⑪  

- **⑥ – Autoreplicative Random Forest Chains**  
  - 将 **缺失值插补** 视为 **多标签分类**：每个特征的缺失状态是一个标签。提出 **Chains of Autoreplicative Random Forests**：先用已观测特征训练随机森林预测缺失特征，然后将预测结果 **回填** 并进入下一轮链式学习。相较于 **Denoising Autoencoders**，该方法在 **极低样本数**（SNP 数据仅几百个个体）下仍能有效学习，因为 **随机森林** 参数量小、对噪声鲁棒。实验在多个 **SNP** 数据集上 **MAE** 与 **R²** 均优于 **k‑NN、Mean Imputation**。  

- **⑪ – G‑CEALS (Gaussian Cluster Embedding in Autoencoder Latent Space)**  
  - 设计 **深度自编码器** + **加权高斯分布** 的 **端到端聚类** 框架。自编码器学习低维表征，随后在潜在空间利用 **
