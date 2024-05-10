# 2024-05-06 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑06 cs.LG 研究动态报告  
（共 67 篇论文，全文均来自 arXiv）

---

## Ⅰ 整体热点概览  

| 方向 | 关键趋势 | 代表性工作 |
|------|----------|------------|
| **模型压缩 / 低精度训练** | 通过结构保持、低秩诱导或新数值格式，在不牺牲准确率的前提下降低 FLOPs、参数量或显存占用。 | LoRITa [1]、Student Float [4]、Quantifying LLM Capabilities [6]、Collage [50] |
| **LLM 隐私与可忘记性** | 针对模型记忆导致的隐私/版权风险，提出度量、攻击与 provably‑unlearnable 机制；同时研究规模与量化对性能的影响。 | To Each (Textual Sequence) Its Own [3]、Provably Unlearnable Data Examples [22] |
| **时序 / 多变量时间序列预测** | 引入弱监督、多尺度、连续隐函数等手段提升局部模式定位与长时依赖捕获，兼顾计算效率。 | TimeMIL [5]、Boosting MLPs with Coarsening [11]、Functional Latent Dynamics [46]、ReCycle [37] |
| **图神经网络 & 图生成** | 在超图、超曲率或张量分解视角下提升拓扑保留、表达能力与可扩展性。 | Hyperbolic Geometric Latent Diffusion [9]、Coefficient Decomposition [20]、AnchorGT [40]、E2GNN [34] |
| **强化学习与策略优化** | 从去中心化 Stackelberg、联邦约束、演示驱动 curriculum、LLM‑heuristic Q‑learning 等多角度提升样本效率与约束满足。 | Decentralized Online Learning in General‑Sum Stackelberg Games [7]、Federated Reinforcement Learning with Constraint Heterogeneity [13]、LLM‑guided Q‑learning [26]、Reverse Forward Curriculum Learning [30] |
| **物理驱动 / PDE 求解** | 探索 loss‑switch 引发的频谱跳变，提出理论频率偏好解释；几何感知能量方法 GADEM 在结构力学中展示强鲁棒性。 | Loss Jump During Loss Switch [2]、Geometry‑aware Deep Energy Method [36] |
| **联邦学习 & 隐私通信** | 动态带宽自适应压缩、稀疏采样的轨迹恢复、梯度逆向攻击、基于表示的分布式学习，均在降低通信开销或提升攻击/防御强度上取得进展。 | AdapComFL [16]、LightTR [35]、GI‑SMN [42]、Interpretable Data Fusion [59] |
| **生成模型与理论分析** | 在高维空间采用超曲率、软最大、输入维度自适应等方法提升生成质量与可解释性；对 SAM、softmax 等优化特性进行深入理论剖析。 | Hyperbolic Geometric Latent Diffusion [9]、Exploring the Frontiers of Softmax [17]、Why is SAM Robust to Label Noise? [53]、Optimal Input Dimension for GANs [54] |
| **数据价值评估 & 选择** | 对 Data Shapley、Outlier Gradient Analysis 等工具进行局限性与有效性分析，提出新的评估准则。 | Rethinking Data Shapley [64]、Outlier Gradient Analysis [63] |
| **跨领域实际应用** | 在医疗（COPD 早筛）、交通（时空隐式神经表示）、药物发现（Diffusion GNN Syngand）、随机数检测（Transformer 替代 NIST STS）等方向展示模型的落地潜力。 | DeepSpiro [14]、Spatiotemporal Implicit Neural Representation [8]、Syngand [61]、Transformer models as efficient replacement for statistical test suites [67] |

---

## Ⅱ 模型压缩与低精度训练  

### 1. **Structure‑Preserving Network Compression Via Low‑Rank Induced Training (LoRITa) [1]**  
- **核心贡献**：提出 **Low‑Rank Induced Training (LoRITa)**，在训练阶段通过 **线性层组合** 强制网络权重向低秩方向收敛；训练结束后直接 **奇异值截断** 获得压缩模型，**不需要结构改动、额外约束或预训练**。  
- **技术要点**：只在常规 **weight‑decay** 基础上加低秩正则，无需每次迭代计算 SVD，避免了传统低秩压缩的高开销。  
- **实验设置**：在 **MNIST (FCN)、CIFAR‑10 (ViT)**、**CIFAR‑10/100 & ImageNet (CNN)** 上验证。相较于最新结构化剪枝、低秩训练方法，在 **FLOPs / 参数下降** 上实现 **竞争或 SOTA**。  
- **意义**：提供一种 **训练同步压缩** 的范式，可直接用于资源受限设备的部署。  

### 2. **Learning from Students: Applying t‑Distributions to Explore Accurate and Efficient Formats for LLMs [4]**  
- **核心贡献**：大规模统计 **30 种 LLM** 的权重/激活分布，发现其大体符合 **Student’s t 分布**。据此构造 **Student Float (SF4)**，在保留硬件面积的前提下提升 **模型精度**。  
- **技术要点**：基于 **t‑分布** 的理论最优量化格式，进一步在 **E2M1** 上加入 **supernormal support**（超常数值）两种变体，实现 **INT4‑E2M1‑Super** 的 **Pareto** 效率曲线。  
- **实验结果**：在 **LLaMA2‑7B** 上提升 **0.76%** 准确率；在 **Phi‑2** 上通过 **E2M1‑Super** 获得 **2.19%** 的精度提升，仅增加 **1.22%** 芯片面积，证明 4‑bit 量化在 LLM 上已可行。  

### 3. **Quantifying the Capabilities of LLMs across Scale and Precision [6]**  
- **核心贡献**：系统评估 **模型规模**（7B–70B）与 **量化位宽**（fp32 → 4‑bit）对 **零样本推理** 的影响。  
- **实验任务**：NLP 理解、推理、误信息检测、幻觉检测等多任务基准。  
- **主要发现**：(1) **规模**仍是提升性能的首要因素；(2) **大模型在 4‑bit 量化下仍保持高准确率**，在相同显存下优于小模型的高精度版本。  

### 4. **Collage: Light‑Weight Low‑Precision Strategy for LLM Training [50]**  
- **核心贡献**：提出 **多组件 Float 表示**（如 **(8,8)**）并在 **关键算子** 处补偿数值误差，实现 **仅使用低位宽**（8‑bit、16‑bit）完成 **大模型预训练**。  
- **创新度量**：引入 **信息损失度量**，量化训练过程中的精度下降，帮助对比不同低精度策略。  
- **实验效果**：在 **Llama‑13B** 预训练上，使用 **Collage** 达到 **与 (16,32)‑混合精度相当或更好** 的性能，训练速度提升 **至 3.7×**，显存减少 **15‑23%**。  

### 5. **趋势解读**  
- **训练同步压缩**（LoRITa）正逐渐取代 **后训练剪枝**，因为它无需额外的优化步骤。  
- **分布驱动的数值格式**（SF4、Collage）展示了 **统计建模** 与 **硬件实现** 的深度耦合，未来可能出现 **自适应位宽** 的硬件加速器。  
- **规模‑量化协同**（[6]）表明 **大模型的鲁棒性** 为低精度部署提供了理论依据。  

---

## Ⅲ 大语言模型的隐私、可忘记性与规模效应  

### 1. **To Each (Textual Sequence) Its Own: Improving Memorized‑Data Unlearning in Large Language Models [3]**  
- **问题定位**：LLM 会 **逐字记忆训练句子**，导致隐私/版权泄露。  
- **方法创新**：① 提出 **记忆度量**（基于梯度相似度）来评估每条文本的记忆程度；② 两种 **unlearning** 方法：**Gradient Ascent**（对记忆文本梯度上升）和 **Task Arithmetic**（基于线性组合的任务参数调节）。  
- **实验**：在 **12 项 NLP 任务** 中对比 SOTA forget 方法，显示在 **不同模型容量** 与 **忘记集大小** 下，新方法可显著提升 **忘记质量** 而不显著降低下游性能。  

### 2. **Provably Unlearnable Data Examples [22]**  
- **核心概念**：提出 **$(q,\eta)$‑Learnability** 通过 **参数平滑** 进行 **证据化**，为 **Unlearnable Examples (UEs)** 提供 **可证明的鲁棒性**。  
- **技术要点**：改进 **证书紧致度**，并基于该度量设计 **Provably Unlearnable Examples (PUEs)**，其 **$(q,\eta)$‑Learnability** 更低，意味着在面对 **不同训练算法与初始化** 时更难被学习。  
- **实验**：在 **CIFAR‑10/100、ImageNet** 上的多种网络结构（ResNet、ViT）验证 PUEs 的防御优势。  

### 3. **Loss Jump During Loss Switch in Solving PDEs with Neural Networks [2]**  
- **现象发现**：从 **数据损失** 切换到 **模型损失**（含高阶导数信息）时出现 **loss‑jump**——网络解瞬间偏离真实解。  
- **理论解释**：通过 **频谱偏好分析**，指出不同损失函数导致网络在 **低/高频** 成分上的学习倾向不同，解释了 **loss‑jump** 的根本原因。  

### 4. **趋势解读**  
- **可忘记性** 正从 **经验性扰动**（UE）转向 **理论可证的度量**（$(q,\eta)$‑Learnability），为数据共享提供更可靠的法律/伦理保障。  
- **记忆度量** 与 **梯度上升/任务算术** 的结合，为后续 **差分隐私 + 可忘记性** 的统一框架奠定基础。  

---

## Ⅳ 时序与多变量时间序列预测  

### 1. **TimeMIL: Advancing Multivariate Time Series Classification via a Time‑aware Multiple Instance Learning [5]**  
- **创新点**：将 **MTSC** 重构为 **弱监督** 多实例学习（MIL），使用 **时间感知 MIL pooling** 与 **可学习的 Wavelet 位置 token**，在 **Transformer** 上捕获时序局部模式。  
- **实验**：在 **26 种 SOTA** 方法中领先，验证了 **局部模式定位 + 时间依赖** 的有效性。  

### 2. **Boosting MLPs with a Coarsening Strategy for Long‑Term Time Series Forecasting [11]**  
- **核心思路**：在传统 **MLP** 上加入 **Coarsening**（信息粒度化）形成 **信息粒子**，并通过 **双阶段**（语义提取 + 语境建模）以及 **多尺度融合**，在 **线性计算复杂度** 下提升 **长时预测**。  
- **结果**：在 **7 大基准** 上相较于 SOTA 提高 **4.1%**。  

### 3. **Functional Latent Dynamics for Irregularly Sampled Time Series Forecasting [46]**  
- **方法概述**：使用 **连续曲线**（如多项式、Fourier）直接定义 **latent 动力学**，避免 ODE 求解的高计算与内存开销。曲线系数仅从 **观测值** 学习，缺失值自动被忽略。  
- **优势**：相比最强 ODE‑based 基线 **推理时间提升 10×**，且 **预测误差更低**。  

### 4. **ReCycle: Fast and Efficient Long Time Series Forecasting with Residual Cyclic Transformers [37]**  
- **技术突破**：引入 **Primary Cycle Compression** 对注意力的 **循环结构** 进行压缩，配合 **Residual‑Cyclic** 机制学习 **残差平滑**，实现 **精度领先** 且 **能耗降低 10 倍** 的长序列预测。  

### 5. **趋势解读**  
- **弱监督 MIL 与粒度化** 正成为捕获 **稀疏异常**（如 ECG 中的疾病点）的主流手段。  
- **连续隐函数（FLD）** 与 **循环 Transformer（ReCycle）** 为 **不规则采样** 与 **边缘设备** 场景提供了 **计算友好** 的解决方案。  

---

## Ⅴ 图神经网络与图生成新进展  

### 1. **Hyperbolic Geometric Latent Diffusion Model for Graph Generation [9]**  
- **核心思路**：在 **超曲率（hyperbolic）** 潜在空间中
