# 2023-10-26 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑26 cs.LG 研究动态报告**  
（共 77 篇论文，约 7 千字）  

---

## 1. 引言  

10 月 26 日的 cs.LG 版面呈现出 **“大模型 ⇄ 大规模训练”** 与 **“结构化/时空学习”** 的双重热潮。  
- **大学习率与优化隐式偏置** 再次进入聚光灯，既有理论揭示“大学习率导致的良性振荡”，也有统一的 **edge‑of‑stability / catapult / balancing** 视角。  
- **Transformer 在上下文学习（In‑Context Learning, ICL）** 中被证明隐式模拟了 **二阶优化（Newton）**，暗示了模型内部的**算法学习能力**。  
- **图神经网络（GNN）** 与 **大语言模型（LLM）** 的交叉渗透加速：从“图结构编辑”到 “动态图空间‑时间推理”，再到“上下文稀疏推理”。  
- **扩散模型（Diffusion）** 与 **概率时空图学习** 进入 **生成‑判别协同** 阶段：新型 **分数‑混合**、**分数‑伪逆**、**分数‑分形** 等技术显著提升采样速度与多样性。  
- **强化学习（RL）** 侧重 **离线 RL / 多智能体协商 / 可靠性**，出现 **bisimulation、保守奖励、对偶策略评估** 等突破。  
- 可解释性、公平性、联邦学习、低秩适配（LoRA）等 **系统层面** 的方法也呈现快速增长。  

以下章节按 **研究热点** 进行归类，并在每个热点下对 **代表性工作** 逐篇概括核心贡献、技术要点、实验场景与创新亮点。

---

## 2. 热点方向概览  

| 热点 | 涉及论文（编号） | 关键关键词 |
|------|----------------|------------|
| **大学习率与 SGD 隐式偏置** | 1、3 | benign oscillation、edge‑of‑stability、catapult、balancing、非光滑目标、全局收敛 |
| **Transformer‑ICL 与二阶收敛** | 2 | 在上下文线性回归中实现 Newton 迭代、层‑到‑迭代对应、恶劣条件下的收敛 |
| **图神经网络设计与知识迁移** | 4、6、37、53、67 | 梯度编辑、Bi‑directional Knowledge Transfer、Prompt‑Tuning、BLIS‑Net、Gated GNN |
| **LLM 与时空/动态图推理** | 5、12、65 | LLM4DyG 基准、DST2 提示、上下文稀疏、嵌入式动作策略 |
| **大模型稀疏与加速推理** | 12、66、69、47 | DejaVu 上下文稀疏、ZeroQuant‑HERO、PockEngine、LoRA 表达能力 |
| **扩散模型加速、改进与 OOD** | 14、57、40、33 | 角度重参数化、分数‑分形、复杂度校正似然比、统一时空扩散 |
| **离线/半离线 RL 与安全 RL** | 8、9、16、22、41、44、28、73、75、70 | Bisimulation、Counterfactual‑IS、DSAC‑C、CROP、合作车辆路由、量化世界模型、奖励尺度鲁棒性 |
| **可解释性、表示学习与概念发现** | 18、21、38、55、56、31、52 | Binding ID、Codebook Features、Invariance Measures、Partial Orthogonality、Geometric Harmonization |
| **联邦学习与隐私** | 19、43、45 | 网络控制变量、Transformer‑Fed‑Learning、PEA‑T 组合 |
| **优化理论与特征学习** | 34、76、11、70、48、36、49、60、71、72 | PAC‑Bound、光谱尺度、层级半隐式变分、梯度复杂度、UCB^τ、差分隐私、层级特征选择、通用知识迁移 |
| **因果推断、结构学习与时间序列** | 39、62、59, 74, 68, 32, 33, 61 | Stationary Diffusion, BOSS+GST, 高维预测, 交互扩散 TPP, OrionBench, Trie‑of‑Rules, USTD, CL4ST |
| **其它新颖方法** | 17、31、58、64、23、24、25、27、29、30、51、52、57、58、63、66, … | 适应性采样 Deep Ritz、TCN+RNN 反应生成、转移攻击防御、对抗公平、Grokking 现象、输入‑输出搜索、差分公平正则、因果解耦、预测稳定性、EEG 去噪、自然梯度、RNN 分岔、分数‑分形扩散、对抗防御、Sliceformer、硬件量化 |

---

## 3. 代表性工作详解  

### 3.1 大学习率与 SGD 隐式偏置  

| 编号 | 核心贡献 | 方法要点 | 任务/实验 |
|------|----------|----------|----------|
| **1** “Benign Oscillation of Stochastic Gradient Descent with Large Learning Rates” | 理论证明 **大学习率导致权重振荡** 能显著提升 **弱特征学习** 能力，解释为何大 LR 能提升泛化。 | 构造 **特征‑噪声数据模型**（弱特征 ℓ₂ 小、强特征出现频次低），使用 **特征学习视角** 推导 **大 LR SGD** 能同时捕获弱特征；对比小 LR 只能学习强特征。 | 在合成数据上验证“良性振荡”，并在 CIFAR‑10/ResNet 上展示实验提升。 |
| **3** “Good regularity creates large learning rate implicit biases: edge of stability, balancing, and catapult” | 将 **edge‑of‑stability、balancing、catapult** 统一为 **同一冰山的不同尖峰**，并指出 **目标函数正则性** 决定这些现象出现的概率。 | 发展 **全局收敛理论**，放宽 **梯度 Lipschitz** 假设；给出 **非渐近收敛率**（首个大 LR 非凸收敛率）。 | 在多层感知机、不同激活与 BatchNorm 组合下的实验验证，证明正则性（如激活平滑度）显著影响训练动态。 |

> **趋势**：大学习率不再单纯被视作“调参技巧”，而是 **隐式正则化机制**，未来可能用于 **自适应学习率调度** 与 **更稳健的网络初始化**。

---

### 3.2 Transformer 在 ICL 中的二阶收敛  

| 编号 | 核心贡献 | 方法要点 | 实验 |
|------|----------|----------|------|
| **2** “Transformers Learn to Achieve Second‑Order Convergence Rates for In‑Context Linear Regression” | 揭示 **Transformer** 能在 **ICL** 中逼近 **迭代 Newton 方法** 的二阶收敛速度，远快于 GD。 | 将 **Transformer 层** 映射为 **Newton 迭代** 的一次近似；实现 **k 层 ≈ k + O(1) 次 Newton**；对 **条件数差** 的线性回归任务进行分析。 | 通过层间输出与 Newton 迭代的相似度度量，展示 **每层≈3 次迭代**；在 Ill‑conditioned 数据上显著超越 GD。 |

> **启示**：Transformer 在 **内部实现优化算法** 的能力为 **元学习** 与 **算法级可解释性** 打开新窗口。或进一步探索 **高阶优化器学习**（如共轭梯度、BFGS）在更复杂 ICL 场景的可行性。

---

### 3.3 图神经网络（GNN）设计、编辑与知识迁移  

| 编号 | 贡献 | 方法 | 任务 |
|------|------|------|------|
| **4** “Network Design through Graph Neural Networks: Identifying Challenges and Improving Performance” | 系统分析 **基于梯度的图编辑** 的偏差，提出 **ORE（Iterative Editing + Re‑embedding）**，显著降低结构偏差。 | 检测 **结构偏差**（边梯度受结构属性支配），在每轮编辑后 **重新嵌入图** 以刷新梯度；实验覆盖 **网络结构优化、路径规划** 多任务。 | 在 6 项设计基准上提升 **最高 50%**。 |
| **6** “Unleashing the potential of GNNs via Bi‑directional Knowledge Transfer” | **BiKT** 通过 **特征变换层** 的 **双向知识传递**（GNN ↔ 派生模型）提升 0.5%‑4% 性能。 | 将 **特征变换** 看作独立的 **表示学习子模型**，共享参数；在 **客户端** 直接预测提供 **拓扑无关的知识反馈**。 | 在 7 个数据集、5 种 GNN（GCN、GAT、GraphSAGE 等）上验证。 |
| **37** “PSP: Pre‑Training and Structure Prompt Tuning for Graph Neural Networks” | **结构提示 (Structure Prompt)** 融合 **双视图对比学习** 与 **提示‑层**，在 **少样本** 场景提升显著。 | 1) 预训练阶段对 **节点属性‑结构对齐** 进行对比学习；2) 提示阶段通过 **结构化图提示** 构造更精准的 **类原型向量**。 | 在 **同质 & 异质** 图分类、节点分类上均优于 SOTA，尤其在 **5‑shot** 场景。 |
| **53** “BLIS‑Net: Classifying and Analyzing Signals on Graphs” | 针对 **图上信号分类**（非节点标签）提出 **Bi‑Lipschitz Scattering Net**，捕获 **高频‑低频** 双尺度信息。 | 在几何散射网络上加入 **可训练的局部/全局过滤**，并证明 **双向 Lipschitz** 性质。 | 在 **交通流** 与 **fMRI** 信号上取得 **显著提升**（相较 GCN、GAT）。 |
| **67** “Improving Traffic Density Forecasting in Intelligent Transportation Systems Using Gated Graph Neural Networks” | 系统实验比较 **GCN、GraphSAGE、GGNN**，证实 **GGNN** 在 **MAE** 与 **RMSE** 上表现最佳。 | 对三种 GNN 完整调参（层数、激活、学习率），在 **真实城市路网** 上进行 24h 负荷预测。 | 结果显示 **GGNN** RMSE ≈ 9.15、MAE ≈ 7.1，领先其他两种模型。 |

> **趋势**：GNN 已进入 **“可编辑‑可解释‑可迁移”** 的多维度演进，**梯度编辑 → 结构提示 → 双向知识传递** 形成技术链。未来可能出现 **端到端的图结构搜索 + 预训练‑微调统一框架**。

---

### 3.4 大语言模型（LLM）在时空/动态图任务中的探索  

| 编号 | 贡献 | 方法 | 实验 |
|------|------|------|------|
| **5** “LLM4DyG: Can Large Language Models Solve Spatial‑Temporal Problems on Dynamic Graphs?” | 首次系统化评估 **LLM** 在 **动态图（空间‑时间）** 上的推理能力，构建 **LLM4DyG 基准**（9 项任务）。 | 设计 **Temporal‑Spatial 提示**；提出 **Disentangled Spatial‑Temporal Thoughts (DST2)**，将空间‑时间信息解耦并在
