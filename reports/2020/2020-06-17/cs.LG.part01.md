# 2020-06-17 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑17  cs.LG  研究动态报告**  
（基于 arXiv 当日 60 篇论文标题 & 摘要，全部信息均直接来源于摘要，未作任何杜撰）

---  

## 一、热点研究方向概览  

| 方向 | 关键关键词 | 代表性论文（编号） |
|------|------------|-------------------|
| **轻量化神经网络与高效搜索** | NAS、差分搜索、结构稀疏、量化感知、分组卷积、动态显存回收 | ①‑FiGS、⑨‑FrostNet、⑥‑Dynamic Tensor Rematerialization、⑯‑GSPC、⑧‑ADMM for CASH、⑭‑Quantization‑aware NAS |
| **联邦学习 / 非 IID 场景** | FedAvg、模型克隆/删除、鲁棒聚合、异构数据、通信压缩 | ⑤‑FedCD、⑨‑Mix2FLD、⑨‑Communication‑Efficient FL、⑨‑BaaL、⑨‑Robust Federated Learning |
| **强化学习、元学习与自动课程** | DRL、目标分布、控制回路、可迁移模型、模型基RL、主动控制 | ②‑LwD (MIS)、⑥‑Automatic Curriculum、⑧‑Parameterized MDPs (Max‑Ent)、⑭‑NODEC、⑫‑Delta Schema Network、⑬‑ATTN、⑭‑Green‑Simulation‑RL |
| **图神经网络与图生成** | 对比学习、预训练、图流、归一化流、图结构生成 | ⑧‑GCC、⑲‑Categorical Normalizing Flows、⑲‑GraphCNF、⑲‑Self‑Supervised GNN、⑲‑SnapBoost (异构 Boost) |
| **多臂赌博、约束优化与后验推断** | Con‑LCB、Constrained Regret、NDPP、R‑ENN、RENN、MDL‑COMP、OPLB | ⑧‑Con‑LCB、⑨‑Constrained Regret、⑩‑NDPP‐Linear, ⑱‑RENN、⑲‑MDL‑COMP、⑲‑OPLB |
| **公平性、鲁棒性、可解释性** | Fair‑Lloyd、Robustness‑Bias、LimeOut、SNGP、Constraint‑Regularization | ⑦‑Fair‑Lloyd、⑧‑Fairness‑Through‑Robustness、⑱‑LimeOut、⑲‑SNGP、⑲‑Constraint‑Based Reg. |
| **理论与算法新框架** | ADMM 分解、动态张量再现、顺序决策熵最大化、最大熵 OPE、Smoothed Analysis、MDL‑C, 在线 DRO | ④‑ADMM‑CASH、③‑Dynamic Tensor Rematerialization、⑦‑Max‑Ent MDP、⑲‑Maximum‑Entropy OPE、⑲‑Smoothed‑Analysis、⑲‑Online‑DRO、⑲‑MDL‑COMP |

> **通俗解释**：这些热点大致可以归结为两类需求——（1）**“用更少算力、内存、带宽做更多事”**（轻量模型、量化、分组卷积、显存回收、联邦学习等）；（2）**“让模型在复杂、约束或不公平的真实环境里可靠、透明、可迁移”**（强化学习控制、约束优化、鲁棒性检测、公平性约束、理论保证）。

下面对每个方向进行更细致的梳理，列出每篇论文的核心贡献、方法特点、实验场景与亮点，并在同一方向内部先给出共性，再逐篇对比。

---  

## 二、细分主题与代表性工作  

### 1. 轻量化神经网络与高效自动架构搜索  

**共性**  
- 大多数工作聚焦 **“在保持（或提升）精度的前提下，大幅压缩模型参数、计算或显存”**。  
- 采用 **差分可微搜索**（①FiGS）或 **量化感知训练**（⑨FrostNet）等端到端的梯度驱动方式，避免传统 NAS 的昂贵搜索成本。  
- 扩展 **搜索空间**：①FiGS 引入 *Logistic‑Sigmoid* 结构稀疏正则，使搜索能够在更大子空间中自由选择与修改算子；⑨FrostNet 通过 **StatAssist + GradBoost** 把量化误差直接加入搜索目标；⑯GSPC 用 **Grouped Spatial Pack Convolutions** 重新实现分组卷积，以极致速度适配边缘设备。  
- **实验验证** 均在 **ImageNet / COCO**（目标检测）或 **Edge‑device基准** 上进行，展示了 **模型参数在 2‑3M 量级** 时仍可获得 **75%+ Top‑1** 或 **mAP 超过 MobileNetV3** 的成绩。

**单篇亮点**  

| 编号 | 题目 | 方法核心 | 关键实验/结果 | 与同类的差异 |
|------|------|----------|---------------|--------------|
| ① | Fine‑Grained Stochastic Architecture Search (FiGS) | 在可微 NAS 基础上，引入 **结构稀疏正则**（Logistic‑Sigmoid），实现 **选择+修改** 双向搜索；支持 **3 现有搜索空间** 的大幅扩张 | ImageNet 75.4% top‑1 with 2.6 M params；使用同架构在 SSDLite 检测上 COCO mAP 25.8（3 M params），显著优于 MobileNetV3 / MnasNet | 与传统 DNAS（搜索子空间受限）相比，搜索空间更大，且不依赖离线离散化 |
| ⑨ | FrostNet: Towards Quantization‑Aware NAS | **StatAssist**（统计信息辅助）+ **GradBoost**（梯度放大）嵌入 **QAT**；发现 **Frost bottleneck** 作为量化友好块 | 在 INT8 量化下平均 **65% 延迟降低**，且 FLOAT32 精度不降；在移动端基准上优于 MobilenetV3 / EfficientNet‑lite | 首次把 **量化感知** 与 **梯度驱动 NAS** 串联，直接搜索兼顾两种精度 |
| ⑯ | Optimizing Grouped Convolutions on Edge Devices (GSPC) | 在 TVM 中实现 **Grouped Spatial Pack Convolutions**，通过 **空间打包** 与 **向量化** 大幅提升算子调度效率 | 在多种 Edge 设备上，较 TVM、PyTorch、TensorFlow‑Lite 分别提升 **3.4× / 8× / 4×**；对 **group 数量** 具良好伸缩性 | 与现有框架的实现不同，侧重 **底层算子调度** 而非模型搜索；可直接用于已有网络的加速 |
| ③ | Dynamic Tensor Rematerialization (DTR) | **在线贪婪 checkpointing**，基于 **淘汰策略** 动态决定哪些张量保留、哪些需要重新计算；证明确保 **Ω(√N) 内存** 可训练 **N‑层线性网络**，且只需 **O(N)** 次张量操作 | 在模拟实验中几乎匹配 **最优离线 checkpointing**；原型已在 **PyTorch** 中实现，仅拦截张量分配/调用并收集轻量元数据 | 与传统 **静态检查点**（需离线图分析）不同，直接适用于 **动态图**（如 PyTorch） |

**趋势解读**  
- **稀疏正则 + 量化感知** 正在融合，未来可能出现 **统一的“硬件感知搜索”** 框架，以单一搜索过程直接输出 **FP32、INT8、Edge‑optimized** 三种模型。  
- **在线显存管理（DTR）** 与 **分组卷积加速（GSPC）** 的组合，意味着 **端到端训练/推理** 在边缘设备上将不再受显存瓶颈限制。  

---

### 2. 联邦学习 & 非 IID 场景  

**共性**  
- 所有工作都针对 **数据分布不均（non‑IID）** 以及 **通信/存储受限** 的边缘设备。  
- 采用 **动态模型聚合**（FedCD、Mix2FLD）或 **鲁棒聚合**（Robust FL、FRPG）来提升 **收敛速度** 与 **最终精度**。  
- 大多数实验使用 **CIFAR‑10**、**COCO** 或 **真实工业数据**，并报告 **通信轮数**、**模型大小** 与 **准确率提升**。

| 编号 | 题目 | 方法亮点 | 实验/指标 | 与同类差异 |
|------|------|----------|-----------|------------|
| ⑤ | FedCD: Improving Performance in non‑IID Federated Learning | **模型克隆 & 删除**，动态把相似数据的设备 **分组**；只在组内进行 FedAvg，组间保持独立 | CIFAR‑10 上 **精度提升 + 收敛更快**，且计算/通信/存储开销极小 | 只在 **模型层面** 进行分组，不改变协议细节；对比传统 FedAvg 只在全局聚合 |
| ⑭ | Mix2FLD: Downlink Federated Learning After Uplink Federated Distillation With Two‑Way Mixup | **上行** 上传 **模型输出**（类似 FD），**下行** 下载 **模型参数**（FL）；使用 **线性混合（mixup）** 保证 **隐私** 与 **准确率** | 在 **上下行不对称** 通道中，比传统 FL 提高 **16.7%** 准确率、收敛时间缩短 **18.8%** | 将 **FD** 与 **FL** 结合并引入 **双向混合**，首次在 **通信不对称** 情况下展示优势 |
| ⑨ | Communication‑Efficient Robust Federated Learning Over Heterogeneous Datasets | 引入 **FRPG**（带 Nesterov 加速的容错近端梯度）+ **本地 FRPG**（间歇式通信） | 在多真实数据集上 **加速收敛**，对 **强凸** 损失函数提供 **更快的理论收敛速率** | 关注 **容错**（未知故障节点）与 **加速**，而非单纯的非 IID 处理 |
| ⑨ | Bayesian Active Learning for Production (BaaL) | 系统性分析 **模型收敛、标注错误、数据不平衡** 对 AL 的影响；提出 **部分不确定采样** 与 **大查询批次** 两种加速技巧 | 开源库 **BaaL**，在工业数据上显著减少标注成本 | 把 **贝叶斯视角** 带入 **生产级主动学习**，为联邦学习提供数据层面的高效标注方案 |

**趋势解读**  
- **模型拆分/混合（FedCD、Mix2FLD）** 表明未来联邦学习将不再是单一全局模型的聚合，而是 **多层次、异构** 的模型协同。  
- **容错聚合（FRPG）** 与 **贝叶斯主动学习（BaaL）** 结合，可在 **不确定通信/数据质量** 环境下实现 **端到端闭环** 的高效学习。

---

### 3. 强化学习、元学习与自动课程  

| 编号 | 题目 | 关键贡献 | 实验任务/环境
