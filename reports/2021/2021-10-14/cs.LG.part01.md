# 2021-10-14 · cs.LG · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑10‑14  cs.LG 当日研究动态报告**  
（共 51 篇论文，约 15,000 字）

---  

## 一、整体概览与热点方向  

| 序号 | 关键研究主题 | 代表性论文（标题） | 主要贡献概括 |
|------|--------------|-------------------|--------------|
| 1 | **可解释性与安全性** | 1. *Making Corgis Important for Honeycomb Classification*；10. *DI‑AA*；43. *Don’t Knock! Rowhammer at the Backdoor of DNN Models* | 揭示概念解释工具（TCAV、faceted visualization）本身易受对抗攻击；提出解释感知的白盒攻击 DI‑AA；在真实硬件上利用 Rowhammer 实现后门注入，强调解释、攻击、硬件安全的交叉。 |
| 2 | **图神经网络（GNN）与图学习新结构** | 2、3、20、31、33、38、40、41 | ① **二阶卷积**（SoGCN）实现轻量且具完整滤波能力；② **标签技巧的统计理论**（Label Trick）阐明标签‑特征并行的正则化本质；③ **有向图专用表示**（Asymmetric GNN、MGC）通过分别学习入/出嵌入或磁拉普拉斯实现方向信息保留；④ **图凝练**（Graph Condensation）压缩大图而几乎不损性能；⑤ **去偏置嵌入**（Residual2Vec）通过随机图消除随机游走偏差；⑥ **图神经网络在漏洞检测中的端到端复现**（ReGVD）。 |
| 3 | **强化学习 & 多智能体** | 15、16、26、45、35 | ① **全去中心化通信**提升 MARL 的 regret 与采样效率；② **软行为正则化（SBAC）**在离线 RL 中实现状态依赖的正则化，提高稳健性；③ **Omni‑Training** 通过并行预训练/元学习流实现跨域跨任务的 Few‑Shot；④ **Neural Data Router** 为 Transformer 引入控制流门控，实现算法任务的系统性泛化；⑤ **Neural MMO** 提供大规模多智能体实验平台。 |
| 4 | **持续学习 & 记忆管理** | 7、46 | ① **Carousel Memory** 利用移动/IoT 设备的 Flash 存储构建层次化经验回放，显著降低遗忘；② **Self‑Purified Replay** 在噪声标签流中通过自监督与中心性过滤维持高纯度回放缓冲。 |
| 5 | **生成模型、物理感知与逆问题** | 13、14、32、34、21、22 | ① **Physics‑Informed NN + 区域分解** 解决微观力学非线性局部化；② **Isotropic Gaussian Posterior** 改进 VAE 的潜空间利用率；③ **Diffusion Normalizing Flow** 兼具 Normalizing Flow 与 Diffusion Model 的优势；④ **Unsupervised Full‑Waveform Inversion** 将 PDE 与 CNN 循环耦合，省去标注速度图；⑤ **利用预训练对比表征的逆问题** 在强扰动下仍保持高表征质量；⑥ **混合量子‑经典 NN** 用于车载 CAN 攻击检测。 |
| 6 | **黑箱优化、贝叶斯优化与约束学习** | 4、25、30、48、24 | ① **Procrastinated Tree Search (PCTS)** 在延迟、噪声、多保真反馈下保持 HOO 的 regret；② **VABO** 通过“预算化违规”在闭环控制系统中学习约束；③ **FedOVA** 将一对多的二分类器集成用于异构 FEEL；④ **利用空间/时间相关性的稀疏均值估计** 改进联邦学习/分布式 SGD 的通信效率；⑤ **Group‑Invariant 线性读出容量** 给出等变表示可分离二分 dichotomy 的理论上限。 |
| 7 | **隐私、差分隐私与公平学习** | 19、41、9 | ① **自适应 DP（ADP）** 将噪声幅度随学习率自适应，显著提升同等隐私预算下的效用；② **分布自由联邦学习 + 置信预测** 为医学影像提供覆盖保证；③ **ML 任务不等价于 MOO** 用实验说明多任务学习的目标不冲突，呼吁重新设计公平/多目标基准。 |
| 8 | **系统平台、自动化与工具链** | 29、31、40、45、17、23、24、27、28、33、36、37、44、47、49、50、51 | ① **Looper** 面向产品化的全链路 ML 平台，实现千万 QPS 级别实时决策；② **MGC** 通过磁拉普拉斯实现复值有向图卷积；③ **大规模网络日志异常预测** 采用半监督依赖捕获；④ **NDR** 为 Transformer 引入可解释的路由机制；⑤ **自动音频字幕** 实证表明 YAMNet+BERT 最优；⑥ **全序回归一致性** 通过马尔可夫链约束实现 rank‑consistent 输出；⑦ **覆盖数理论** 解释等变表征的线性可分容量；⑧ **多目标聚类（MOCLE / MOCK / Δ‑MOCK）** 对比分析；⑨ **人类行为时间序列聚类（MTpattern）** 提出新距离度量与示例聚类框架；⑩ **图凝练** 大幅压缩图数据；⑪ **勒索软件检测** 基于传感器数据的机器学习管线；⑫ **Mixup 数据依赖性** 给出理论与经验阐释；⑬ **离散单元网络的 HNCA** 低方差信用分配；⑭ **无注意力关键词检测** 通过门控 MLP 替代自注意力；⑮ **请求式人机交互框架** 让智能体主动索取上下文信息；⑯ **1‑D 分段线性逼近的 LNN** 通过理论与实验验证；⑰ **定点迭代抽象解释（CRAFT）** 为单调网络提供高效验证。 |

> **总体趋势**  
> - **安全‑可解释性联合**：解释工具本身的对抗脆弱性受到关注，解释/攻击二者的交叉成为新兴安全议题。  
> - **图学习的结构化突破**：二阶卷积、方向感知、随机图去偏、图凝练等多维度提升 GNN 表示能力，同时兼顾可解释性与计算效率。  
> - **分布式与资源受限学习**：在联邦/边缘、延迟/噪声反馈、约束/预算违规等真实系统约束下的优化算法得到系统化理论（regret、收敛速率）与实践验证。  
> - **生成模型的混合范式**：把 Diffusion、Normalizing Flow、Physics‑Informed NN、对比学习等方法交叉，引入更高效的采样或更强的物理约束。  
> - **系统化平台化**：从 Looper 到 Neural MMO，再到自动化音频字幕、异常检测平台，学术成果快速向工业化、产品化落地。  

下面对每篇论文作 **核心贡献、方法要点、实验场景** 的详细阐述（保持原文专有名词不翻译），并在同一方向的论文之间给出共性与差异。

---  

## 二、详细论文解读  

### 1. 可解释性与安全性  

| 编号 | 题目 | 核心贡献 | 方法特点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[1]** | *Making Corgis Important for Honeycomb Classification: Adversarial Attacks on Concept‑based Explainability Tools* | 首次系统性展示概念可解释工具（TCAV、faceted feature visualization）可被对抗扰动攻击，导致解释失真。 | 通过对概念示例（concept exemplars）加入细微扰动，使解释输出出现正向或负向误导（如“斑点是斑马的重要概念”）。 | 在 ImageNet‑style 分类任务上对 TCAV 与 faceted visualization 进行攻击实验，量化解释偏差与原模型误差的关系。 |
| **[10]** | *DI‑AA: An Interpretable White‑box Attack for Fooling Deep Neural Networks* | 将 **Deep Taylor Decomposition** 用于挑选对模型贡献最大的特征，再在 **Lagrangian relaxation** 框架下限制 **L_p** 范数，实现低扰动白盒攻击并提供解释。 | 1）解释层面：选取最关键特征；2）优化层面：对数 logits 与 L_p 正则的拉格朗日松弛。 | 与 AutoAttack、其他六种基线对比；在 CIFAR‑10、ImageNet‑like 数据上突破 TRADES、RobustBench 等鲁棒模型的防御。 |
| **[43]** | *Don’t Knock! Rowhammer at the Backdoor of DNN Models* | 首次在真实硬件（使用 Rowhammer）上实现 **后门注入**，并提出 **约束优化** 的训练方法，使少量位翻转即可在目标模型中植入高成功率的后门。 | 1）约束优化把位翻转数、层级一致性等硬件限制形式化；2）联合优化触发模式与参数分布。 | 在 CIFAR‑10 上的 ResNet‑20 实验：仅 10 位翻转（2.2M 位中）即实现 92% 后门成功率，同时保持 89% 原始测试精度。 |

> **共性**：三篇均关注 **模型解释/安全** 的互相渗透，指出解释工具本身可被攻击，或攻击过程可解释。**差异**在于攻击对象（解释器 vs. 模型本身）、攻击方式（概念示例扰动 vs. 对特征贡献的优化扰动 vs. 硬件位翻转）以及对 **实际系统**（软件模拟 vs. 硬件实现）的考量。  

---

### 2. 图神经网络（GNN）与图结构学习  

| 编号 | 题目 | 关键贡献 | 方法亮点 | 实验数据 |
|------|------|----------|----------|----------|
| **[2]** | *SoGCN: Second‑Order Graph Convolutional Networks* | 证明 **二阶图卷积 (SoGC)** 能完整表示任意多项式谱滤波器，且模型参数量远低于多跳或跳连结构。 | 将 SoGC 视作 **3×3 CNN 核心**，构建 **SoGCN**，提供合成滤波器拟合实验验证表达完整性。 | 在 Cora、PROTEINS、QM9 等节点/图分类、回归基准上取得 SOTA。 |
| **[3]** | *Why Propagate Alone? Parallel Use of Labels and Features on Graphs* | 对 **Label Trick**（在 GNN 输入中并入部分训练标签）进行理论拆解，证明其等价于 **数据拟合项 + 基于图结构的正则化项**。 | 在简化假设下推导确定性目标函数；基于该视角提出 **标签技巧的扩展用例**（如多标签、异构图）。 | 在 Open Graph Benchmark (OGB) 各任务上复现提升，并通过消融实验验证理论预测。 |
| **[20]** | *Asymmetric Graph Representation Learning* | 为 **有向图** 设计 **入/出嵌入** 双向表征，两个步骤分别聚合入向/出向信息，利用 **边的似然** 作为正则化缓解 **过平滑**。 | 边的对数似然由 **起点的出嵌入** 与 **终点的入嵌入** 组合；提供两层信息流的显式建模。 | 在 **Cora‑Di**, **Citation‑V** 等真实有向图上实现 **节点分类** 与 **图分类** 的显著提升。 |
| **[31]** | *MGC: A Complex‑Valued Graph Convolutional Network for Directed Graphs* | 引入 **磁拉普拉斯**（Magnetic Laplacian）把有向性编码为 **复相位**，并设计 **低通/高通** 复值滤波（Linear‑Rank）实现 **有向同质/异质图** 的高效卷积。 | 通过 **电荷参数** 调节方向信息强度；模型在电荷为特定值时退化为实数 GCN。 | 在 **Cora‑Di**, **Wiki‑Talk** 等有向基准上实现 **更快收敛、较高准确率**。 |
| **[33]** | *Graph Condensation for Graph Neural Networks* | 将 **图凝练** 定义为 **在小图上模拟大图的 GNN 训练轨迹**，通过 **梯度匹配损失** 同步节点特征与结构信息，压缩率达 **>99.9%**。 | 同时匹配 **节点的未来状态** 与 **邻接结构**；支持多种 GNN 架构的 **迁移学习**。 | 在 Reddit、Flickr、Citeseer 上保留 95‑99% 原始测试准确度。 |
| **[38]** | *Residual2Vec: Debiasing graph embedding with random graphs* | 通过 **随机图** 作为基准，对 **随机游走采样偏差（度偏置）** 进行 **残差校正**，得到更公平的图嵌入。 | 任何基于随机游走的嵌入方法（DeepWalk、Node2Vec）均可套用 Residual2Vec 进行后处理。 | 在链路预测、节点聚类上均超过原始方法 3‑10%（显著提升）。 |
| **[11]** | *ReGVD: Revisiting Graph Neural Networks for Vulnerability Detection* | 将源码视为 **token 序列** 建图，仅使用 **预训练语言模型的 token embedding** 作为节点特征，配合 **残差 GNN** 与 **混合池化**。 | 1）语言模型跨语言统一特征；2）结构信息仅通过轻量 GNN 捕获。 | 在 CodeXGLUE 漏洞检测基准上超越前沿模型，提升 **5‑8%** 准确率。 |
| **[40]** | *A Semi‑Supervised Approach for Abnormal Event Prediction on Large Operational Network Time‑Series Data* | 针对 **大规模网络时序日志** 的异常预测，提出 **半监督依赖捕获模型**（基于图卷积 + 时间卷积），使用 **有标签/无标签混合学习** 形成可分离的嵌入空间。 | 通过 **图‑时序耦合层** 捕获跨设备依赖；在少量异常标签情境下仍保持高召回率。 | 在真实运营网络日志（数十亿记录）上 **提升 12‑18%** 的 F1 分数。 |
| **[41]** | *Distribution‑Free Federated Learning with Conformal Predictions* | 在 **联邦学习** 框架中加入 **自适应共形预测**，为每个客户端生成 **分布自由的预测集**（coverage 保障），无需额外模型修改。 | 采用 **局部非参数校准** 与 **全局聚合**，并将 **类别熵** 与 **预测集大小** 关联度量不确定性。 | 在 MedMNIST 6 种医学影像任务中实现 **更紧的覆盖**（相较于单机共形）且保持或提升精度。 |
| **[24]** | *Capacity of Group‑invariant Linear Readouts from Equivariant Representations*
