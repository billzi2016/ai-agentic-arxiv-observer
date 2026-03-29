# 2026-03-25 · cs.LG · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑25 cs.LG 每日研究动态报告（第 1 部分，共 90 篇）**  

> **说明**  
> 1. 本报告全部基于论文标题与摘要，未进行任何推测或补写。  
> 2. 为保持信息密度，摘要中的关键术语、模型名称、数据集、方法名均保留原英文。  
> 3. 为帮助非专业读者理解，每个方向先给出通俗解释，再逐篇列出核心贡献、方法特点、实验场景与主要发现。  

---

## 一、热点方向概览

| 方向 | 关键关键词 | 代表性论文（编号） | 主要趋势 |
|------|------------|--------------------|----------|
| **物理约束机器学习（Physics‑Informed / 科学机器学习）** | PINNs、Neural ODE、Invariant compiler、高维零阶估计、数字孪生 | 1、7、21、70、55 | ① **梯度冲突**已被系统化的几何门控（CGGS）所缓解；② **不变性编译**把守恒律硬编码进 Neural ODE；③ **零阶/随机维度无关估计**让 10M‑维 PINN 在单卡 GPU 上可训；④ **数字孪生**通过物理残差与数据损失的统一优化实现了几乎无误差的蒸馏模型。 |
| **深度网络理论与可解释性** | Neural Collapse、隐藏凸性、激活曲率、对称性学习、Symbolic‑KAN | 2、4、6、5、67 | ① **Deep Neural Regression Collapse**揭示在回归网络中，层间特征空间会自动对齐目标子空间；② **ReLU 网络的隐藏凸性**与稀疏信号处理的等价关系被系统化，为理论分析提供了新的凸优化工具；③ **激活函数二阶导数**被证明是对抗鲁棒性的关键因素，最优区间约在 $[4,10]$；④ **Symbolic‑KAN**在网络内部直接学习离散符号结构，实现了“训练即符号化”。 |
| **Transformer / 大模型结构分析** | 电路复杂度、log‑precision Transformer、LoRA、MoE‑Sieve、Luna、TC⁰、TC⁰‑Transformer | 3、11、24、23、25、46、31 | ① 通过**电路复杂度**框架，阐明了层次化知识追踪的计算上限与 Transformer 的 TC⁰ 能力；② **Luna** 用 C++ 重写了 alpha‑CROWN，显著提升了验证速度；③ **MoE‑Sieve** 通过路由统计仅对高频专家做 LoRA，削减 70% 参数；④ 在**图神经网络**上加入**PageRank‑中心度**的传感器布局提升了泄漏检测的鲁棒性。 |
| **鲁棒性 / 安全学习** | 对抗稳健、VLM 推理、隐私攻击、梯度纠缠、响应同质化 | 6、9、12、30、31、39、58、90 | ① 激活曲率、梯度冲突与对抗稳健性形成明确的欧几里得几何关联；② **VLM** 在视觉演绎推理下的协变量移位表现不佳，需要 **神经符号** 组合（VLC）才能恢复；③ **安全 RL** 通过乐观探索与分位数评价实现了约束满足的高效学习；④ **响应同质化**（Alignment Tax）被发现是 RLHF 对齐的副作用，会削弱不确定性估计；⑤ **梯度纠缠**在 Generalized Category Discovery 中导致已知/未知类混叠，EAGC 通过能量调节的梯度投影成功缓解。 |
| **强化学习与决策优化** | Hybrid Distillation、Off‑policy安全 RL、经验利用、偏好‑贝叶斯、LSTM‑World‑Model、RL‑Curriculum | 10、12、13、26、34、57、84 | ① **HDPO** 用自蒸馏解决了数学推理 RL 的“悬崖”问题；② **COX‑Q** 在离线安全 RL 中加入成本‑乐观探索与截断分位数 critic，兼顾样本效率与安全；③ **Dual Guidance Optimization (DGO)** 通过经验库与内部知识双重指导提升 RLVR 效率；④ **多模态贝叶斯优化** 将数值反馈与人类偏好融合，实现了自动驾驶轨迹规划的显著加速；⑤ **Sequential‑AMPC** 通过共享 Horizon 参数的递归网络，使 NMPC 的学习成本大幅下降。 |
| **大语言模型（LLM）效率与可迁移** | 维度剪枝、知识蒸馏、微调迁移、自动超参、工具链编排 | 18、60、71、74、85、86、87 | ① **DIET** 通过跨任务重要度投票完成 20% 稀疏度下的极少精度下降；② **TuneShift‑KD** 用 perplexity 差异生成蒸馏数据，实现跨模型的专业知识迁移；③ **Centaur** 融合 CMA‑ES 与 LLM 代码编辑，展示了 LLM 在超参搜索中的辅助角色；④ **Tool‑Orchestration** 通过约束数据合成与分层奖励显著提升 LLM 对多步骤 API 的执行成功率；⑤ **Fed‑CMP** 首次在跨机构上对 MLLM 进行 **联邦预训练**，解决了投影层的参数干扰与动量漂移问题。 |
| **图/网络表示学习及多模态融合** | GNN、Multiplex 图、KCLNet、CSNA、SRG、DyMRL、RGC‑Net、KCLNet | 25、28、27、46、23、66、33、41、45 | ① **PageRank‑中心度** 传感器布局显著提升了水网泄漏检测；② **CaDeM** 通过因果对齐把公共/私有嵌入分离，实现了多层次图的解释性提升；③ **KCLNet** 以 Kirchhoff 电流律为灵感的状态变量网络，在 PDE 求解与 ImageNet 分类上取得新冠；④ **CSNA** 揭示了在对抗式/信息式异质图上，成本敏感的邻居路由何时有益；⑤ **SRG** 用 Transformer‑score 直接生成 MILP 可行解，显著压缩求解时间；⑥ **DyMRL** 将欧氏、双曲、复空间的结构特征统一进消息传递，实现了多模态事件预测的最先进水平。 |
| **应用驱动的深度学习** | 计算化学、药物响应、地震、船舶滚动、气象、数字孪生、视觉聚类、遥感 | 8、44、17、52、51、70、45、76、78、79 | ① **CNN‑FTIR** 在有机分子 FTIR 谱上实现了最高优先官能团的自动判别；② **DeepDTF** 通过双分支 Transformer 将多组学与分子图融合，显著提升抗癌药物响应预测；③ **QC‑GAN** 将量子特征通道与卷积通道相结合，实现了地震波形的高保真去噪与插值；④ **LSTM‑Ship‑Roll** 捕捉了海浪‑船舶耦合导致的参数滚动与统计偏移；⑤ **Marchuk** 以 Flow‑Matching 潜空间生成技术实现 30 天全球天气预报，且模型仅 276 M 参数；⑥ **KCLNet**、**RGC‑Net**、**Light‑Cones**等模型在视觉层次结构、脑图生成、物理对称性学习上提供了强有力的解释性依据。 |

---

## 二、细分主题深度解读

### 1. 物理约束机器学习（Physics‑Informed ML）

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验对象 | 主要结果 |
|------|------|----------|----------|----------|----------|
| 1 | **Resolving gradient pathology in physics-informed epidemiological models** | 提出 **conflict‑gated gradient scaling (CGGS)**，用 **余弦相似度** 动态调节物理约束权重，从而根除 data‑loss 与 physics‑residual 之间的梯度冲突。 | - 保持 $O(1/T)$ 收敛率；<br>- 产生类似 **curriculum learning** 的自动进度安排。 | SEIR 流行病模型（含高刚度参数） | 与基于梯度幅度平衡的基线相比，峰值恢复更快、收敛更稳。 |
| 7 | **An Invariant Compiler for Neural ODEs in AI‑Accelerated Scientific Simulation** | **Invariant compiler** 把守恒律等约束提升为 **type‑level**，通过 LLM‑驱动的代码生成，自动构造保守结构的 Neural ODE。 | - 结构化的 **物理不变性类型系统**；<br>- 编译时即保证解轨迹不离约束流形（仅受数值积分误差影响）。 | 各类连续时间科学模拟（流体、动力学） | 实现了 **零漂移** 的长时预测，可直接嵌入现有仿真框架。 |
| 21 | **Stochastic Dimension‑Free Zeroth‑Order Estimator for High‑Dimensional and High‑Order PINNs** | **SDZE** 通过 **共随机数同步 (CRNS)** 与 **矩阵自由子空间投影** 同时克服维度灾难和高阶导数的内存瓶颈。 | - 空间复杂度 $O(1)$，内存 $O(1)$；<br>- 只需 1 张 A100 GPU 即可训练 10M 参数的 PINN。 | 高维（$d\ge 20$）高阶 PDE（如 Navier–Stokes） | 与最新 ZO‑PINN 基准相比，训练速度提升 3–5×，内存占用下降 80%。 |
| 70 | **Physics‑Informed Neural Network Digital Twin for Dynamic Tray‑Wise Modeling of Distillation Columns** | 将 **蒸馏塔的每一托盘** 质量与能量平衡、Raoult 方程、McCabe‑Thiele 图形化约束写进 PINN 损失。 | - **自适应损失权重** 平衡大量传感器数据与严格热力学残差；<br>- 端到端直接预测每托盘温度/组分。 | 16‑托盘二元蒸馏（Aspen HYSYS 生成 961 条时序） | RMSE=0.00143（相较于最优数据‑only 基线提升 44%），并严格满足热力学约束。 |
| 55 | **Uniform Laws of Large Numbers in Product Spaces** | 研究 **产品分布** 下的 **Uniform LLN**，提出 **线性 VC 维**（axis‑parallel VC）作为必要且充分条件。 | - 与传统 VC 维相比可大幅降低复杂度；<br>- 给出 **估计器** 超出经验均值的构造。 | 理论统计，适用于高维特征子空间的 LID 与泛化分析 | 为后续 **LID‐估计**（论文 50）提供理论支撑，说明在产品结构数据上可用更轻量的复杂度度量。 |

**趋势解读**  
- **梯度冲突**被正式建模并用几何门控解决，标志着 **Hybrid PINN** 训练进入可预测的收敛阶段。  
- **编译器思路**（Invariant Compiler）把 **物理不变性** 变为可验证的 **类型**，对长时序模拟的可靠性提供了硬保证。  
- **零阶/随机估计**突破了传统 PINN 受限于梯度的 “必须 BP” 框架，使得 **超大维度** 的微分方程（>10⁷ 参数）成为实际可训练任务。  

---

### 2. 深度网络理论与可解释性

| 编号 | 题目 | 核心发现 | 方法阐释 | 影响范围 |
|------|------|----------|----------|----------|
| 2 | **Deep Neural Regression Collapse** | 证实 **Neural Regression Collapse (NRC)** 在 **所有层** 均出现：特征子空间与目标子空间对齐，权重子空间与特征子空间同向。 | - 通过特征协方差与目标协方差的对齐指标量化；<br>- 解析 **权重衰减** 对 NRC 的必要性。 | 任意深层回归网络（CNN、MLP、Transformer） | 解释了深层回归网络为何能在低秩目标上“自动发现”内在维度。 |
| 4 | **Unveiling Hidden Convexity in Deep Learning** | 整理了 **ReLU 网络** 的 **凸等价形式**，并将其与 **稀疏信号处理**（如 LASSO）对应起来。 | - 两层 ReLU 可化为 **线性规划**；<br>- 更深网络的凸松弛通过 **层级分块** 实现。 | 经典视觉/语音任务（MNIST、CIFAR） | 为 **可解释优化** 与 **理论分析** 打开了新的数学工具箱。 |
| 6 | **Why the Maximum Second Derivative of Activations Matters for Adversarial Robustness** | 通过 **RCT‑AF** 参数化的激活曲线，发现 **$\max|\sigma''|$** 与 **对抗鲁棒性** 呈 **U‑形** 关系，最佳区间约 4–10。 | - 解析 **Hessian 对角线** 随曲率变化的放大效应；<br>- 兼容多种网络结构与对抗训练策略。 | CIFAR‑10/100、ImageNet 对抗训练 | 为 **激活函数设计** 提供了明确的数值目标。 |
| 67 | **How unconstrained machine‑learning models learn physical symmetries** | 引入 **对称性度量** 与 **等变误差**，评估 **Transformer / PointNet** 在无约束情况下的对称学习能力。 | - 通过层级分析发现对称信息在 **浅层** 更容易抓取；<br>- 结合 **最小必要归纳偏置** 可显著提升数值稳定性。 | 原子模拟、粒子物理数据 | 为 **兼顾表达力与物理一致性** 的模型设计提供了经验法则。 |

**趋势解读**
