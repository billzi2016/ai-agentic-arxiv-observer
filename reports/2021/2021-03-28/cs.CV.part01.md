# 2021-03-28 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑28 cs.CV 当日研究动态报告  

**数据来源**：本日 arXiv cs.CV 类别共 25 篇论文（标题 + 摘要），报告全部基于摘要内容，未经任何推断或增补。  

---

## Ⅰ. 报告结构概览  

| 章节 | 主题 | 包含的论文编号 |
|------|------|----------------|
| 1 | 引言与总体概览 | – |
| 2 | 3D 点云与几何深度学习 | 1, 2, 6, 8, 22, 23 |
| 3 | 数据稀缺 / 不平衡学习（长尾、噪声标签、开放集、元学习） | 3, 5, 9, 12, 14 |
| 4 | Transformer 与对比学习在多模态、跟踪与行为定位 | 4, 11, 17, 24, 25 |
| 5 | 轻量化与高效网络 | 12, 15, 25 |
| 6 | 生成式模型、图像合成与可微渲染 | 10, 18, 20, 21 |
| 7 | 研究趋势与未来展望 | – |
| 8 | 详细论文列表（核心贡献摘要） | – |

下面依次展开。

---

## Ⅱ. 热点一：**3D 点云与几何深度学习**  

### 2.1 共性与研究动机  
- **几何信息显式利用**：多数工作在点云、网格或平面特征中加入法线、局部曲率、平面/曼哈顿框等几何约束，以突破仅靠点坐标的表达局限。  
- **鲁棒性与计算效率并重**：通过噪声注入正则、GPU‑加速求解或稀疏图结构，提升在噪声、稠密采样甚至大规模 SLAM 场景中的稳健性。  
- **跨任务统一**：同一技术（如 DropCluster、局部几何增强）在 **形状分类 → 部分分割 → 语义分割** 等多任务上均得到验证，体现方法的通用性。

### 2.2 代表性工作与亮点  

| 论文编号 | 题目 | 核心贡献 | 实验亮点 |
|----------|------|----------|----------|
| **1** | *Noise Injection‑based Regularization for Point Cloud Processing* | 提出 **DropFeat、DropPoint、DropCluster** 三种噪声注入正则，分别在特征层、点层、聚类层进行随机丢弃；系统性分析 dropout 率、聚类大小、丢弃位置等因素。 | 在 ModelNet40 分类上，DropCluster 使 **PointNet / PointNet++ / DGCNN** 分别提升 **1.5% / 1.3% / 0.8%**；在 ShapeNet 部分分割上提升 **0.5% / 0.5% / 0.2%** mIoU；在 S3DIS 语义分割上提升 **2.9%–3.7%** mIoU。 |
| **2** | *LSG‑CPD: Coherent Point Drift with Local Surface Geometry* | 在经典 CPD 框架中引入 **局部表面几何信息**，将 isotropic 高斯核升级为 **各向异性协方差**；采用 EM 进行最大似然估计，E 步可化为矩阵运算并在 GPU 上高效实现。 | 在多源扫描（RGB‑D、LiDAR）数据集上，准确率、鲁棒性均显著超越最新 CPD 变种，同时速度快数倍。 |
| **6** | *ManhattanSLAM: Robust Planar Tracking and Mapping Leveraging Mixture of Manhattan Frames* | 将 **Mixture of Manhattan Frames** 用于室内 RGB‑D SLAM；在曼哈顿场景中实现 **无漂移旋转估计**，非曼哈顿场景则结合点、线、面特征进行全姿态追踪；提出 **平面 surfel** 与 **非平面 surfel** 的混合稠密映射。 | 在公开基准上，姿态漂移、重建误差均优于同类最先进方法，且全程在 CPU 上运行。 |
| **8** | *Picasso: A CUDA‑based Library for Deep Learning over 3D Meshes* | 完整的 **GPU‑加速网格降采样**、**facet2vertex / vertex2facet / facet2facet** 三类卷积；使用 **Gaussian Mixture** 为 facet2vertex 提供模糊滤波，利用 **重心插值** 实现其余卷积；支持 **on‑the‑fly** 多尺度网格处理。 | 在 S3DIS 语义分割任务上取得竞争性结果，展示了加速的全流程对大规模真实网格的适用性。 |
| **22** | *Exploiting Local Geometry for Feature and Graph Construction for Better 3D Point Cloud Processing with GNNs* | 两项改进：① 用 **MLP 投影** 将点的局部几何（曲率、法线等）嵌入顶点特征；② 提出 **改进的邻域图构造**，解决 k‑NN 在稠密采样下覆盖不足的问题。 | 在 ModelNet40、ShapeNet、Stanford 3D Indoor Scenes 上均达到 SOTA；训练收敛速度提升约 **40%**（分类）。 |
| **23** | *ReAgent: Point Cloud Registration using Imitation and Reinforcement Learning* | 将点云配准视为 **强化学习** 任务；先用 **模仿学习** 初始化离散配准策略，再通过 **策略优化**（基于自定义对齐奖励）提升；网络轻量，推理时延低。 | 在 ModelNet40（合成）和 ScanObjectNN（真实）上获得 SOTA 对齐精度；在 LINEMOD 目标姿态细化任务中超越最先进的姿态 refinement 方法。 |

### 2.3 小结  
- **正则化、概率建模、图神经网络、强化学习** 四种技术路线共同推动点云与网格任务的精度和鲁棒性提升。  
- **GPU‑原生实现**（Picasso、LSG‑CPD）以及 **CPU‑轻量 SLAM**（ManhattanSLAM）显示了在真实系统中落地的可行性。  

---

## Ⅲ. 热点二：**数据稀缺 / 不平衡学习**  

### 3.1 背景  
视觉任务常面临 **类别极度不平衡、标签噪声、开放类别** 三大挑战。2021 年的这批工作倾向于 **在训练阶段生成或重新权重“虚拟”样本**，并提供 **更合理的评价指标**，以避免传统 CIFAR‑10/100 基准的误导。

### 3.2 关键工作  

| 论文编号 | 题目 | 方法核心 | 关键实验 |
|----------|------|----------|----------|
| **3** | *Distilling Virtual Examples for Long‑tailed Recognition* | 将 **教师模型的预测** 视作 **虚拟样本**；证明在 **标签分布学习** 视角下，通过 **平坦化虚拟样本分布** 能显著提升尾部类别。 | 在 iNaturalist 大规模长尾数据集上显著超越 SOTA；对比实验验证“虚拟样本平坦化”对尾部类提升贡献最大。 |
| **5** | *Friends and Foes in Learning from Noisy Labels* | 首次指出 **CIFAR‑based噪声标签数据集与评估指标** 不适用于真实噪声场景；提出 **nCIFAR** 与 **新的准确率评估**；融合 **自监督学习、warmup、实例过滤、标签纠正** 四大“friend”组件。 | 在 nCIFAR 与真实 **Clothing1M** 上均显著领先；对照实验展示每个“friend”组件的独立增益。 |
| **9** | *Learning Placeholders for Open‑Set Recognition* (Proser) | 引入 **data placeholder**（通过 **Manifold Mixup** 生成未知类样本）和 **classifier placeholder**（为未知类别预留边界）；在训练时将闭集任务转化为 **开集** 任务。 | 在多种公开数据集（CIFAR‑10/100、TinyImageNet 等）上实现 **未知类识别率** 与 **已知类精度** 双提升。 |
| **12** | *BA²M: A Batch Aware Attention Module for Image Classification* | 在 **注意力机制** 中加入 **跨样本权重归一化**，得到 **Sample‑wise Attention Representation (SAR)** 并对整个 batch 进行 **权重分配**，从而区分不同难度样本的重要性。 | 在 CIFAR‑100 与 ImageNet‑1K 上均提升基准网络的 Top‑1 / Top‑5 准确率，且参数/计算开销极低。 |
| **14** | *Meta‑Mining Discriminative Samples for Kinship Verification* | **元学习** 框架：对每次迭代采样 **不平衡训练批** 与 **平衡元训练批**，利用 **meta‑gradient** 学习对负样本的再加权。 | 在 KinFaceW‑I/II、TSKinFace、Cornell Kinship 等四个数据集上均取得 SOTA，验证了“利用全部负样本”而非固定子集的有效性。 |

### 3.3 共性洞见  
- **虚拟/占位样本**（DiVE、Proser）为稀缺类或未知类提供了训练信号；  
- **元学习或跨批次权重**（DSMM、BA²M）通过 **动态样本重要性估计** 抑制噪声或不平衡对模型的负面影响；  
- **评价体系改革**（Friends & Foes）提醒社区重新审视噪声标签实验的基准与指标。  

---

## Ⅳ. 热点三：**Transformer 与对比学习在多模态、时序与跟踪任务**  

### 4.1 研究动力  
Transformer 的自注意力结构已在 **跨模态对齐、目标关联、序列建模** 中显示强大表达能力。当前工作多聚焦于 **层次化特征、
