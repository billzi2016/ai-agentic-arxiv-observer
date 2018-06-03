# 2018-05-30 · cs.LG · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑05‑30 cs.LG 当日研究动态报告**  
（共 16 篇论文，覆盖模型压缩、对抗安全、图/结构学习、样本‑高效强化学习、多目标贝叶斯优化、可解释性等前沿方向）

---

## 1. 本日热点方向概览  

| 方向 | 主要关注点 | 代表性论文 (编号) |
|------|------------|-------------------|
| **模型压缩与加速** | 通过结构改造、稀疏化或矩阵重排在保持或提升精度的前提下降低参数量、FLOPs 与实际推理延迟 | ①、⑪ |
| **对抗鲁棒性与安全** | 交互式攻击/防御工具、基于物理/压缩原理的防御、对软件配置的对抗生成、数据离线隐私保护 | ②、⑥、⑦、⑧ |
| **图/结构化数据表示** | 无监督的整图嵌入、基于匿名游走的特征抽取、在大规模基因变异上进行深度聚类 | ④、⑮ |
| **时序建模与未来预测** | 在混沌道路环境中进行视觉预测、在 LSTM 中加入隐藏层提升序列建模能力 | ①、③ |
| **样本‑高效强化学习 & 机器学习理论** | 不确定性感知的动态模型、随机标量化的多目标贝叶斯优化、过参数化对泛化的理论解释 | ⑫、⑬、⑩ |
| **可解释性与新颖学习范式** | “Conductance”衡量隐藏单元重要性、基于哈希的音乐片段检索、Sobolev 视角下的 GAN 训练 | ⑭、⑯、⑨ |
| **跨模态/应用创新** | 采用压缩音频、隐私扰动、音乐生成等跨领域的深度学习创新 | ②、⑧、⑭ |

> **科普说明**：  
> - **模型压缩**：把大模型“瘦身”，让它在手机、嵌入式设备上跑得更快。  
> - **对抗鲁棒性**：研究如何让模型不被精心设计的“小噪声”骗倒。  
> - **图表示**：把网络（社交、基因）等不规则结构转化为向量，便于机器学习。  
> - **样本‑高效 RL**：在只给少量交互数据的情况下学会控制机器人。  
> - **可解释性**：帮助我们看清模型内部“谁在出力”。

---

## 2. 代表性工作及其核心贡献  

### 2.1 模型压缩与加速  

| 论文 | 关键技术 | 主要实验 & 效果 |
|------|----------|----------------|
| **① Grow and Prune Compact, Fast, and Accurate LSTMs** | - **H‑LSTM**：在 LSTM 门内部加入隐藏层，使单层控制门拥有更强表达力。<br>- **Grow‑and‑Prune (GP) 训练**：先用梯度增长新连接，再用权重幅值剪枝，自动学习稀疏结构。 | - 在 **NeuralTalk + MS‑COCO** 上，参数削减 **38.7×**、FLOPs **45.5×**、延迟 **4.5×**；CIDEr 提升 **2.6**。<br>- 在 **DeepSpeech2 + AN4** 上，参数削减 **19.4×**、FLOPs **23.5×**、延迟下降 **15.7 %**，WER 从 **12.9 %** 降至 **8.7 %**。 |
| **⑪ MPDCompress – Matrix Permutation Decomposition** | - **随机掩码 + 矩阵置换**：在训练期间强制权值矩阵呈块状结构，便于 GPU 的 **block‑based** 运算。<br>- 与传统剪枝不同，生成 **硬件友好** 的稠密子块。 | - **LeNet‑300‑100 (MNIST)**、**Deep MNIST**、**CIFAR‑10**：实现 **10×** 压缩，精度损失 < 1 %。<br>- **AlexNet (ImageNet)**：实现 **8×** 压缩，Top‑1 = 56.4 %，Top‑5 = 79.6 %。<br>- 在移动 GPU 上推理速度提升约 **4×**。 |

> **共同点**：两篇均通过 **结构化稀疏**（而非单纯剪枝）在保持或提升精度的同时大幅降低计算量，展示了“压缩 + 结构化”是当前硬件部署的核心路径。

### 2.2 对抗鲁棒性与安全  

| 论文 | 场景与攻击/防御 | 关键方法 | 实验结论 |
|------|----------------|----------|----------|
| **② ADAGIO** | 交互式 **音频** 对抗攻击（针对 ASR） | - 实时可视化/听觉展示攻击过程。<br>- 将 **AMR**、**MP3** 压缩（基于心理声学）作为防御手段，用户可交互启用。 | 对 **Mozilla Common Voice** 数据，攻击成功率从 **92.5 %** 降至 **0 %**。 |
| **⑥ Robustifying Models Against Adversarial Attacks by Langevin Dynamics** | 任意 **视觉** 对抗攻击（白盒/黑盒） | - **MALADE**：利用 Metropolis‑adjusted Langevin Algorithm 将对抗样本沿数据分布梯度流“拉回”至高密度区域。<br>- 采用感知边界约束，使投影分布**广泛**，防止攻击者精准定位“投影陷阱”。 | 在多种强攻击（PGD、CW、DeepFool 等）下实现 **state‑of‑the‑art** 防御，显著提升鲁棒性。 |
| **⑦ Towards Adversarial Configurations for Software Product Lines** | 软件产品线的 **配置合法性** 检测 | - 将 **Adversarial Machine Learning** 用于生成 **对抗配置**（微小特征变动即导致可接受↔不可接受切换）。<br>- 用生成的对抗配置提升分类器、变体模型、测试 oracle 的覆盖率。 | 在工业视频生成器案例中，证明对抗配置能够 **显著改进** 分类准确率和变体实现的健壮性。 |
| **⑧ Privacy Aware Offloading of Deep Neural Networks** | 边缘设备 **隐私** 与 **计算资源** 的权衡 | - **数据混淆/隐蔽化**：对图像进行不可辨识的扰动后发送至云端；云端模型在 **未混淆** 数据上训练，使其对混淆数据仍保持高识别率。 | 在保持 **高分类准确率** 的前提下，实现了对人类窃听者的 **隐私保护**。 |

> **趋势**：从 **单一防御**（如压缩/投影）向 **交互式、跨模态、系统层面**（音频、配置、隐私）扩展；工具化（ADAGIO）与理论化（MALADE）并进。

### 2.3 图/结构化数据表示  

| 论文 | 方法概览 | 实验场景 |
|------|----------|----------|
| **④ Anonymous Walk Embeddings** | - 引入 **anonymous walk**（忽略节点标识的随机游走）作为图的结构基元。<br>- 两种学习方式：**显式**（统计计数）和 **分布式**（神经网络）得到整图向量。 | 在多种 **图分类** 基准上，配合 **SVM** 能提升 **CNN** 与传统图核的准确率，表现可扩展到大图。 |
| **⑮ Convolutional Embedded Networks for Population Scale Clustering and Bio‑ancestry Inferencing** | - **Convolutional Embedded Clustering (CEC)** 与 **Convolutional Auto‑Encoder (CAE) classifier** 组合。<br>- 在 **95 M** 基因变异上学习稠密嵌入，实现高效聚类与地理族群预测。<br>- 通过 **GBT + SHAP** 解释关键生物标记。 | - 聚类 22 h 完成，Adjusted Rand Index = 0.915，NMI = 0.92，准确率 = 89 %。<br>- 族群预测 F1 = 0.9004，MCC = 0.8245，显著优于 **VariantSpark** 与 **ADMIXTURE**。 |

> **共性**：均为 **无监督/弱监督** 的图或高维稀疏数据嵌入方法，强调 **可扩展性** 与 **解释性**，为基因组学、社交网络等领域提供了新的特征抽取途径。

### 2.4 时序建模与未来预测  

| 论文 | 模型/创新点 | 应用与实验 |
|------|------------|------------|
| **① H‑LSTM**（同上） | 在 LSTM 控制门内部加入 **隐藏层**，并通过 **GP** 训练实现结构自适应。 | Image captioning、Speech recognition（两大序列任务）均取得显著压缩与性能提升。 |
| **③ Foresee** | - **单向 GRU + Attention** 结构，用于 **图像级别的未来帧投影**。<br>- **在线训练**：模型在新视频流中持续更新，可实时预测 **0.5 s** 前景。<br>- **无监督** 学习，不需人工标注。 | 在 **Delhi 道路视频** 上超越 **PredNet** 与 **Encoder‑Decoder LSTM**；同样适用于公开未来投影数据集，展示了对 **混沌交通环境** 的有效预测能力。 |

> **亮点**：把 **注意力机制** 与 **循环网络** 结合，针对**高动态、多人/多车交互** 的现场环境进行短期视觉预测，为自动驾驶感知提供了新的前瞻感知层。

### 2.5 样本‑高效强化学习 & 机器学习理论  

| 论文 | 核心思想 | 关键实验 |
|------|----------|----------|
| **⑫ Deep Reinforcement Learning in a Handful of Trials using Probabilistic Dynamics Models** | - **PETS**（Probabilistic Ensembles with Trajectory Sampling）：使用 **不确定感知的深度动力学模型**（ensemble）并进行 **trajectory‑level采样** 传播不确定性。<br>- 通过概率模型显著降低环境交互次数。 | 在 **Half‑Cheetah** 等 MuJoCo 基准上，所需样本量分别是 **Soft Actor‑Critic** 的 **1/8**、**PPO** 的 **1/125**，且最终性能与最强的模型‑自由方法相当。 |
| **⑬ A Flexible Framework for Multi‑Objective Bayesian Optimization using Random Scalarizations** | - 采用 **随机标量化**（Random Scalarizations）把多目标函数映射为单目标，从而灵活聚焦 **Pareto 前沿的特定区域**。<br>- 证明 **子线性 regret**，并在计算上比传统 **ε‑constraint**、**Hypervolume Improvement** 方法更高效。 | 在合成函数与真实工业案例（如超参数调优）上展示 **更快收敛**、**更低 regret**，且用户可通过采样分布控制关注的 Pareto 区域。 |
| **⑩ Towards Understanding the Role of Over‑Parametrization in Generalization of Neural Networks** | - 引入 **unit‑wise capacity**（每个神经元的可容纳信息量）作为复杂度度量，推导 **更紧的泛化上界**（两层 ReLU 网络）。<br>- 给出 **匹配的下界**，提升对
