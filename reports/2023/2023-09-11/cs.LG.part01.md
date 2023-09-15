# 2023-09-11 · cs.LG · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑11 cs.LG 每日研究动态报告  

**数据来源**：本报告基于 arXiv 2023‑09‑11 号 cs.LG 分类下的 40 篇论文标题与摘要。所有阐述严格依据摘要内容，未进行任何捏造或超范围推断，专有名词、模型、数据集均保留原英文形式。

---

## 一、热点方向概览  

1. **时序数据与图结构的融合**  
   - 多变量时间序列（MTS）在工业、医疗等领域普遍存在，序列内部的**时间一致性**与传感器之间的**空间关联**是提升分类/预测性能的关键。  
   - 本天大量工作（[1]、[7]、[32]、[31]、[33]）提出**图感知的对比学习**、**全连接时空图**、**残差式异常检测**等，以统一建模时间与空间依赖。

2. **资源受限的联邦学习**  
   - 边缘设备算力、内存、通信受限时，传统联邦学习难以直接训练大模型。  
   - 新提出的**层级训练**、**深度 dropout**、**只共享表征**、**差分隐私表示学习**（[2]、[17]、[12]）通过只训练/共享局部子模型或表征，显著降低了每轮资源开销。

3. **物理/先验信息与深度学习的结合**  
   - 将**物理规律**、**Koopman 操作**、**肌肉骨骼动力学**等嵌入网络（[4]、[8]、[36]）提升了模型解释性与对稀缺数据的学习能力。

4. **自监督 / 对比学习的专用设计**  
   - 对音频健康信号、时间序列和图数据进行**数据增强与对比损失**的细粒度研究（[1]、[31]、[33]、[7]），展示了在有限标注情况下的高效表征学习。

5. **隐私保护与鲁棒 Byzantine 学习**  
   - 同时面对**恶意节点**与**服务器隐私泄露**的双重风险，提出同态加密的鲁棒聚合器（[12]）及基于差分隐私的表征共享机制（[17]）。

6. **模型压缩、初始化与高效推理**  
   - 量化的**Fourier / Polynomial 特征**、**部分范数初始化**以及 **bfloat / posit** 解压技术（[15]、[39]、[40]），在保持精度的前提下大幅降低计算与存储需求。

7. **强化学习在安全、风险与真实世界系统中的应用**  
   - 引入**物理感知强化学习**、**风险感知模型预测控制**、**基于协同调整的 RL**（[13]、[19]、[21]）以提升在不确定、实时环境中的学习效率与安全保障。

8. **结构化学习（图、超图、置换群）**  
   - **子群发现**、**链接预测的中心性/相似度特征**、**超图自监督对比学习**（[10]、[14]、[25]）展示了利用图结构先验提升任务表现的多样方式。

9. **可解释/交互式表征学习**  
   - 通过**交互驱动的几何表征**、**键盘点检测对比**以及**神经 Koopman 先验**（[9]、[10]、[8]）实现了从原始感知数据到空间几何信息的直接映射。

---

## 二、代表性工作细览  

下面按照主题对每篇论文进行 **核心贡献、方法亮点、实验验证** 的梳理，保证信息完整且通俗易懂。

### 1. 时序-图混合建模  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[1]** | **Graph-Aware Contrasting for Multivariate Time-Series Classification** | 首次在对比学习中加入**图感知的空间一致性**，兼顾节点（传感器）与边（传感器间相关性）的增强。 | - **节点/边增强**：随机删除/添加节点/边，以保留传感器稳定性。<br>- **节点级 & 图级对比**：分别提取局部与全局特征。<br>- **多窗口时间对比**：在不同时间窗口上实现时间一致性。 | 在多个公开 MTS 分类基准上取得 **SOTA**，代码已公开。 |
| **[7]** | **Fully-Connected Spatial-Temporal Graph for Multivariate Time-Series Data** | 通过 **全连接时空图**（FC‑graph）捕捉 **不同时间戳的跨传感器关联**（DEDT），弥补现有方法仅分别处理时空的缺陷。 | - **衰减图**：依据时间距离为所有时间步之间的传感器创建加权边。<br>- **FC‑graph convolution** + **moving‑pooling GNN**：在全连接图上进行卷积并聚合。 | 在多组 MTS 数据集上超过现有 GNN 方法，代码开源。 |
| **[32]** | **Effective Abnormal Activity Detection on Multivariate Time Series Healthcare Data** | 针对 **异常活动检测** 提出 **残差式异常检测（Rs‑AD）**，融合时间依赖与跨变量关系。 | - 采用残差网络学习时序表示，随后基于阈值进行异常判定。 | 在真实步态数据集上获得 **F1=0.839**。 |
| **[31]** | **Optimizing Audio Augmentations for Contrastive Learning of Health-Related Acoustic Signals** | 研究 **音频增强** 对 **SimCLR + Slowfast NFNet** 的影响，发现多种增强组合可产生 **协同增益**。 | - 系统评估单一与组合音频增强（噪声、时频掩蔽、速度变换等）。<br>- 通过对比学习获得通用健康音频表征。 | 在多任务健康音频基准上显著提升下游任务表现。 |
| **[33]** | **ChemSpaceAL: An Efficient Active Learning Methodology Applied to Protein‑Specific Molecular Generation** | 将 **主动学习** 与 **GPT‑类分子生成模型** 结合，实现 **只评估少量生成分子** 即可引导模型生成目标蛋白的抑制剂。 | - 基于 **主动学习** 选取最有信息量的分子进行评价。<br>- 在 **c‑Abl** 与 **Cas9 HNH** 两个蛋白上完成目标分子探索。 | 成功生成与已知抑制剂相同的分子，公开 **ChemSpaceAL** 包。 |

### 2. 资源受限的联邦学习  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[2]** | **Towards Federated Learning Under Resource Constraints via Layer-wise Training and Depth Dropout** | 引入 **Federated Layer‑wise Learning**（每轮仅训练单层）和 **Federated Depth Dropout**（随机丢弃冻结层），显著降低 **内存/计算/通信** 开销。 | - 客户端只更新一层梯度，其他层保持不变。<br>- 训练期间随机“深度 dropout”以进一步削减资源。 | 在自监督表示学习任务上 **5×** 以上内存降低，精度几乎不降。 |
| **[17]** | **Share Your Representation Only: Guaranteed Improvement of the Privacy‑Utility Tradeoff in Federated Learning** | 将 **表征共享** 与 **差分隐私** 结合，提出 **DPFEDREP**，在 **线性表征** 设置下证明收敛到全局最优的 **线性速率**。 | - 只上传共享表征，个性化层本地保留。<br>- 理论上证明误差半径随隐私预算 **1/ε** 递减。 | 在 CIFAR‑10/100、EMNIST 上实现 **√d** 级别的效用提升。 |
| **[12]** | **SABLE: Secure And Byzantine robust LEarning** | 首个 **同态加密 + 鲁棒聚合** 的分布式学习框架，支持 **坐标修剪均值（trimmed mean）** 与 **同态中位数**。 | - 设计 **HTS**：高效同态实现坐标修剪均值。<br>- **HMED**：同态中位数聚合器。 | 在标准任务上实现 **近乎非私有** 的准确率，且计算开销可接受。 |
| **[21]** | **EANet: Expert Attention Network for Online Trajectory Prediction** | 针对 **在线学习** 场景的轨迹预测，提出 **Expert Attention**（自适应层深度权重）以及 **短期运动趋势核函数**，有效缓解梯度爆炸/消失。 | - 受 **Hedge Propagation** 启发，动态调节层权重。<br>- 在线增量更新，不需要完整数据集。 | 实验表明在突发场景下预测误差快速恢复至 SOTA 水平。 |
| **[22]** | **Temporal Patience: Efficient Adaptive Deep Learning for Embedded Radar Data Processing** | 将 **Early‑Exit** 思路与 **时间相关性** 融合，提出 **Temporal Patience** 决策机制，在嵌入式雷达平台上提前退出推理。 | - 基于时间序列的统计特征判断是否需要继续深层计算。<br>- 兼容传统硬件加速手段。 | 在商用嵌入设备上实现 **最高 26%** 运算削减，精度损失极小。 |

### 3. 物理先验与可解释学习  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[4]** | **A physics-informed and attention‑based graph learning approach for regional electric vehicle charging demand prediction** | 将 **物理信息（价格‑需求逆关系）** 与 **图/时间注意力** 融合，并在预训练阶段使用 **meta‑learning** 来实现跨城市知识迁移（模型名 **PAG**）。 | - **图注意力 + 时间注意力** 捕获空间‑时间特征。<br>- **Physics‑informed meta‑learning** 引入价格弹性约束。 | 在深圳 18 k 条充电桩数据上获得 **SOTA** 预测误差，并能够解释价格变化对需求的影响。 |
| **[8]** | **Neural Koopman prior for data assimilation** | 利用 **Koopman 操作符** 将非线性动力系统映射到 **线性潜在空间**，实现长期重建、时序插值等自监督任务。 | - 采用 **Koopman‑inspired 网络** 学习线性时演化矩阵。<br>- 支持 **不规则采样** 与 **变分数据同化**。 | 在合成和真实时序数据上展示了高质量的长期预测与缺失值填补。 |
| **[36]** | **The bionic neural network for external simulation of human locomotor system** | 将 **肌肉骨骼（MSK）动力学** 视为 **ODE 损失** 融入深度网络，自动学习 **肌肉激活与收缩参数**。 | - MSK 微分方程嵌入网络训练过程。<br>- 通过 **deep embedding clustering** 生成高置信度伪标签。 | 在公开基准与自采集的 6 人数据上，关节运动与肌肉力预测误差低于传统方法。 |
| **[13]** | **Physics-informed reinforcement learning via probabilistic co-adjustment functions** | 提出 **共克隆（CKA）** 与 **Ridge Regression Adjustment（RRA）** 两种方式，将 **简化仿真模型** 与 **少量真实交互数据** 融合，以实现 **高效、具不确定性量化的 RL**。 | - 基于 **AR1 共克隆** 与 **GP 先验** 的混合模型。<br>- 在线校正仿真模型参数。 | 在控制二连杆人臂的任务中，比纯 GP 和 AR1 方法均表现更好，且训练样本需求显著下降。 |
| **[19]** | **Mind the Uncertainty: Risk‑Aware and Actively Exploring Model‑Based Reinforcement Learning** | 在 **模型基强化学习** 中引入 **风险约束** 与 **不确定性区分**（乐观‑悲观权衡），提升在安全关键控制任务中的鲁棒性。 | - 使用 **随机神经网络 ensembles** 估计 **epistemic** 与 **aleatoric** 不确定性。<br>- 通过 **轨迹采样** 施加概率安全约束。 | 实验显示在不确定环境下的 MPC 方案表现优于传统基于单一模型的实现。 |

### 4. 自监督 / 对比学习的细粒度设计  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[1]**（已列）| | 引入 **图增强** 与 **多窗口时间对比**，提升 MTS 对比学习的空间/时间一致性。 |
| **[31]**（已列）| | 系统评估音频增强组合，在 **SimCLR + Slowfast NFNet** 上实现跨任务的表征提升。 |
| **[33]**（已列）| | 主动学习驱动的分子生成，显著降低评估成本。 |
| **[25]** | **Enhancing Hyperedge Prediction with Context‑Aware Self‑Supervised Learning** | 首次将 **上下文感知节点聚合** 与 **双重对比学习（节点层 & 超边层）** 结合，用于 **超图** 的超边预测。 | - **Hyperedge‑aware augmentation**：在超边层面进行噪声注入。<br>- **Dual contrast**：同時对节点和组进行对比学习。 | 在 6 大真实超图数据上显著超越已有方法，F1 提升 5% 以上。 |
| **[16]** | **Learning Objective‑Specific Active Learning Strategies with Attentive Neural Processes** | 使用 **Attentive Conditional Neural Process** 学习 **主动学习策略**，能够适配 **非均衡误差目标**。 | - 从 **myopic oracle** 学习策略。<br>- 利用 **对称性/独立性** 减少样本需求。 | 在多种分类任务上比传统主动学习基线更稳健，尽管对分类器选择仍敏感。 |
| **[28]** | **KD
