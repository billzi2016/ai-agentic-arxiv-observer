# 2023-09-29 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑29 cs.LG 论文日报**  
（共 81 篇，全部标题已列于原始材料，以下报告严格依据摘要撰写，不加入任何未出现的推断或假设）

---

## 1. 本日研究全景

本日的 cs.LG 论文集中体现了 **可解释性、图神经网络、联邦学习/隐私、低精度与硬件加速、强化学习‑离线‑在线融合、算子学习、模型鲁棒性与安全、自动特征工程、生成模型压缩、概念瓶颈与干预** 等八大热点。  
这些方向相互交叉：例如解释方法（[1]、[2]、[4]）与图模型相结合；联邦学习的理论分析（[3]）与实际系统实现（[31]、[64]、[67]）同步推进；低位宽训练（[41]、[59]）与大模型部署（[11]、[60]）形成技术链路。整体来看，**“从理论到系统、从高维到低位、从单模型到协同学习”** 是本日研究的主线。

下面分别对每一热点方向展开，概述共性、代表性工作、创新点，并对值得关注的趋势做出点评。

---

## 2. 热点方向详细梳理

### 2.1 可解释性与模型干预  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] ONNXExplainer** | 在 ONNX 生态中实现 **Shapley 值** 的高效解释框架，支持 one‑shot 部署并显著降低内存/时延。 | 自研自动微分 + 优化算法，使 VGG19/ResNet50 等模型解释延迟提升最高 **500 %**；提供等价实现于 TensorFlow/ PyTorch 进行公平对比。 | 基准对比 SHAP，覆盖四大视觉网络。 |
| **[2] ACGAN‑GNNExplainer** | 将 **Auxiliary Classifier GAN** 引入图神经网络解释，解决解释的实例依赖性、泛化性差、无效解释等问题。 | 生成器产生解释子图，判别器监督解释真实性，提升解释 fidelity 与 accuracy。 | 在合成与真实图数据集上超越现有 GNN 解释器。 |
| **[4] Intervention‑aware Concept Embedding Models (IntCEMs)** | 为 **概念瓶颈模型 (CBM)** 注入训练时对概念干预的激励，实现模型在测试时对概念修正的高接收度。 | 端到端学习概念干预策略，模拟多条干预轨迹；通过采样干预序列对模型进行训练。 | 在多任务基准上，提供概念干预时显著优于 SOTA CBM。 |
| **[23] DeltaXplainer** | 首个 **模型间差异解释** 方法，生成二元分类器之间的规则式差异说明。 | 通过模型无关的规则抽取，兼容概念漂移情境。 | 合成与真实数据集验证了对比解释的有效性。 |
| **[15] Medical Foundation Models are Susceptible to Targeted Misinformation Attacks** | 揭示只需 **1.1 % 权重** 修改即可在医学 LLM 中植入错误事实，且不影响其它任务性能。 | 精准权重定位攻击实验，覆盖 1038 条错误医学事实。 | 对医疗 AI 的安全与可信度提出警示。 |

**共性**：均聚焦于 **解释/干预** 的可操作性、**跨模型/跨任务** 的通用性以及 **对实际部署的影响**（如一键部署、实时干预、攻击防护）。方法上倾向于 **生成式、对抗式或规则式** 框架，以提升解释的有效性和可控性。

---

### 2.2 图神经网络、图算法与图理论  

| 论文 | 研究焦点 | 创新点 | 实验/数据 |
|------|----------|--------|-----------|
| **[2] ACGAN‑GNNExplainer** | GNN 解释 | 生成式解释 + 判别式 fidelity | 合成 + 真实图 |
| **[7] G4SATBench** | GNN 用于 **SAT 求解** 的统一基准 | 统一 7 种 SAT 任务 + 3 难度层级，系统对比多种 GNN 结构与求解策略 | 给出 GNN 与传统启发式的差距：能学习贪心搜索，难以学习回溯 |
| **[20] WL‑test 对图 Motif 参数的能力** | 形式化 **k‑WL** 与图子结构计数的对应关系 | 完整刻画 **WL‑dimension**，提供多项多标签子图计数的多项式时间算法 | 对任意标记模式 P 给出 WL‑dimension 的精确判定 |
| **[25] Meta‑Path Learning for Multi‑relational GNNs** | 自动学习 **meta‑path**，解决手工构造或权重学习难题 | 基于增量评分函数的路径构造 + 仅需少量 informative meta‑paths | 在合成与真实知识图上显著超越现有方法 |
| **[26] Sheaf Hypergraph Networks** | 将 **cellular sheaf** 引入超图，以增强高阶关系表达 | 两种 sheaf‑laplacian（线性/非线性） → Sheaf‑HGNN & Sheaf‑HGConv，理论上更具表达力 | 在多个超图节点分类基准上创纪录表现 |
| **[58] Networked Inequality** | 揭示 GCN 链接预测中的 **preferential attachment** 偏差 | 理论证明对称归一化滤波器导致同群不公平；提出训练时缓解策略 | 在引用、协作、社交网络三类真实图上验证 |
| **[75] One for All (OFA)** | **统一图模型** 兼容多任务、多域 | 文本属性图 + “节点‑of‑interest” 统一任务表示，使用 **graph prompting** 进行 in‑context 学习 | 同时在节点、链接、图分类的监督/少样本/零样本任务上表现优异 |
| **[68] RL for Node Selection in Branch‑and‑Bound** | 用 **RL+GNN** 对 B&B 树的节点选择进行全局学习 | 训练 GNN 预测根‑叶路径分布 → RL 优化全树级选择策略 | 在 TSP 实例上显著降低最优差距与搜索时间 |
| **[79] On the Equivalence of Graph Convolution and Mixup** | 理论上把 **GCN** 看作 **Mixup** 的特例 | 两个弱条件（同质标签、测试时 Mixup） → 形式化等价并经 MLP 验证 | 为 GCN 的特性提供新的解释视角 |

**共性**：**理论‑实践双向驱动**。从 **WL‑test、Sheaf、Meta‑Path** 等数学结构提供表达上限，到 **生成式解释、统一模型、RL‑驱动搜索** 等系统实现提升实际任务表现。**跨任务统一**（OFA）和**跨域可解释性**（ACGAN‑GNNExplainer）是显著趋势。

---

### 2.3 联邦学习、隐私与协同学习  

| 论文 | 主题 | 创新点 | 验证 |
|------|------|--------|------|
| **[3] Mode Connectivity & Data Heterogeneity** | 通过 **mode connectivity** 分析 FL 中的客户端/全局模型关系 | 实证发现降低数据异质性提升低误差重叠；理论给出基于均值场或 dropout 稳定性的全局‑mode 连通性上界 | 数值实验验证 |
| **[31] FedZeN** | **零阶** 联邦学习的 **超线性收敛**（增量 Hessian 估计） | 在服务器端同步 Stiefel‑manifold 随机搜索方向，实现梯度 & Hessian 的通信‑高效估计 | 在 convex 问题上证明局部二次收敛，全局线性收敛，实验验证 |
| **[24] Benchmarking Collaborative Learning for Prostate Segmentation** | 比较 **Federated Learning (FL)** 与 **Consensus‑Based Methods (CBM)** 在医学影像分割中的成本‑效益 | 首次将标签融合的 CBM 用作协同学习 | 在真实医院数据上 CBM 与 FL 旗鼓相当，且更省成本 |
| **[64] Enabling DP‑FL for Speech Recognition** | 首个 **DP‑FL** 在 **端到端 ASR** 的大规模 Transformer 场景 | **层级梯度裁剪 + 层归一化** 缓解深层模型梯度异质性；在 10⁶‑级用户规模下实现 (7.2,10⁻⁹) 与 (4.5,10⁻⁹) 的用户级 DP，WER 下降 ≤ 4.6% | 实验覆盖多语言、不同规模 |
| **[67] FedAIoT** | **IoT 场景** 的联邦学习基准，提供 8 种真实 IoT 数据集 | 统一端到端 FL 框架，系统化评估训练/通信开销 | 基准结果展示 AIoT 的挑战与机会 |
| **[31]** 与 **[3]** 共同提供 **理论** 与 **系统** 两层面的 **数据异质性 / 零阶信息** 研究。

**共性**：在 **隐私/通信受限** 环境下，**降低数据异质性、提升算法收敛速度、以及高效的梯度/ Hessian 估计** 成为核心技术路径；同时 **医学/语音/IoT** 场景的实际基准推动了方法的落地。

---

### 2.4 大模型训练、硬件加速与低位宽算子  

| 论文 | 核心贡献 | 关键技术 | 实验场景 |
|------|----------|----------|----------|
| **[11] Benchmarking LLM on Habana Gaudi** | 系统化评估 **Gaudi** 上 **Transformer** 的 **MME** 与 **TPC** 两大算子；提供 **矩阵乘** 与 **张量核** 对比 | 深度剖析长序列、批次大小对性能的影响；实现 LLM（GPT‑like、Llama‑2）端到端评测 | 对比 GPU 与 Gaudi，提供实用优化指南 |
| **[41] Training & inference of LLMs using 8‑bit floating point** | **FP8** 训练/推理的 **scale 动态更新** 方法，覆盖权重、梯度、激活 | 细粒度 per‑tensor scaling + 动态调节 | 在 111M‑70B GPT / Llama2 上展示无显著精度损失 |
| **[59] PB‑LLM** | **部分二值化** 大语言模型；保留关键权重以高位存储，使用 **Hessian‑guided 重构** 与 **scale‑derived残差二值化** | 首次提出 **salient‑weight 过滤** + PTQ/GPTQ‑式恢复 | 在多模态/视觉 LLM 上恢复推理能力 |
| **[60] LoRA ensembles for LLM fine‑tuning** | 用 **LoRA** 构建 **大规模低参数集合**，实现 LLM 的 **不确定性量化** 与 **性能提升** | LoRA 参数量级远低于全模型 | 在多任务微调上提升准确率与校准 |
| **[42] Spurious Feature Diversification** | 对 **WiSE‑FT** 权重空间集成的 OOD 提升机理进行 **理论解释** 并提出 **BAlanced averaGing (BANG)** | 利用大量 **spurious feature** 多样化提升 OOD 泛化 | 在 MultiColorMNIST 上验证 |

**趋势**：**低位宽训练**（FP8、8bit、二值化）正快速成熟；硬件侧 **专用矩阵乘** 与 **张量核** 的协同优化（Gaudi）为 **大模型** 训练提供可观加速；同时 **参数高效组合**（LoRA ensembles）成为在资源受限环境下使用 LLM 的新方向。

---

### 2.5 强化学习、离线‑在线融合与高效策略  

| 论文 | 重点 | 方法创新 |
|------|------|----------|
| **[10] RO2O** | 解决 **offline‑to‑online RL** 中的分布漂移导致的性能骤降 | 引入 **Q‑ensemble 不确定性惩罚** + **对抗样本平滑**，保持学习过程一致性 |
| **[12] Consistency Models for RL** | 用 **Consistency model** 替代 **Diffusion** 作为 **RL policy** 表示，显著加速采样 | 在离线、离线‑在线、在线三种
