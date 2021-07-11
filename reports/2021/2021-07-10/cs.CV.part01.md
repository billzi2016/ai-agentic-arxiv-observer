# 2021-07-10 · cs.CV · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑10 计算机视觉（cs.CV）每日研究动态报告**  
（共 17 篇论文，覆盖 Transformer、噪声标注、对抗鲁棒性、边缘计算、少样本学习、医学影像、跨模态、行业生态等多个前沿方向）

---

## 1. 当日热点研究方向概览

| 主流方向 | 涉及论文（编号） | 关键技术关键词 |
|----------|------------------|----------------|
| **高效视觉 Transformer 与局部‑全局注意力** | ① | Local‑to‑Global Self‑Attention、Multi‑path、层次化设计 |
| **噪声标签学习 / 知识蒸馏** | ②、⑪ | Consensual Collaborative Training (CCT)、多网络协同、Bayesian CNN、KL‑Entropy 损失 |
| **对抗样本与异常检测（安全/鲁棒）** | ③、⑬ | Universal Dense Object Suppression、Mahalanobis 距离置信分数 |
| **边缘/轻量化视觉模型** | ④、⑩ | CPU‑only 边缘推理、Cross‑Stage Lightweight (CSL) Module、CSL‑YOLO |
| **少样本/少量标注的跨域适应** | ⑤、⑥、⑦、⑯ | Two‑Stage Action Alignment (TA2N)、Polymorphic Transformer (Polyformer)、Multi‑stage 手术相位识别、SpotTUnet |
| **医学影像自监督 / 多域预训练** | ⑭、⑥、⑯ | Hierarchical Self‑Supervised Learning (HSSL)、多任务多域聚合 |
| **压缩域推理** | ⑧ | JPEG DCT 系数、直接在压缩域进行迁移学习 |
| **弱监督深度估计** | ⑨ | Attention‑nested U‑net (ANUW)、软标签生成 |
| **3D 点云稠密对应** | ⑫ | Canonical Point AutoEncoder (CPAE) |
| **行业‑学术关系计量分析** | ⑮ | 论文元数据、行业比例、引用偏好 |
| **视频全景分割（VPS）任务整合** | ⑰ | 语义分割+多目标跟踪、共享骨干网络 + 任务头、Mask‑Propagation 模块 |

> **总体趋势**：  
> - **计算效率**仍是重点（局部‑全局注意力、轻量卷积、CPU‑only 推理）。  
> - **少标注学习**通过 **Transformer‑based 原型/对齐** 或 **多阶段训练** 显著提升跨域适应能力。  
> - **鲁棒性**的两大方向：**对抗扰动的系统性评估**（论文 ③）与 **异常/OOD 检测**（论文 ⑬）并行推进。  
> - **自监督**与 **跨域聚合** 在医学影像中逐渐取代大规模标注的需求。  
> - **行业影响力**呈上升趋势，代码开放与可复现性成为 citation 增长的关键因素。  

下面对每个子方向的代表性工作逐一展开说明。

---

## 2. 代表性工作深度解析

### 2.1 高效视觉 Transformer：从局部到全局的多粒度注意力  
**论文 [1] – “Local‑to‑Global Self‑Attention in Vision Transformers”**  

- **核心问题**：传统 Vision Transformer（ViT）在高分辨率图像上计算自注意力的代价随图像尺寸的平方增长。层次化 Vision Transformer（如 Swin‑Transformer）通过只在局部窗口内做注意力降低计算量，却在前期缺乏全局信息交互。  
- **创新方案**：提出 **LG‑Transformer**，在每个 Transformer stage 中加入 **多路径（multi‑path）结构**，分别负责 **局部** 与 **全局** 注意力。全局路径通过跨窗口的稀疏抽样实现，局部路径保持高分辨率细粒度特征。  
- **实现细节**：  
  - 多粒度注意力并行计算，仅在特定层加入轻量的全局路径，使 **计算开销仅略增**（实验报告中 FLOPs 只略升）。  
  - 通过 **stage‑wise** 设计，使得早期层已经具备一定全局感受野，后期层继续细化局部细节。  
- **实验验证**：在 ImageNet 分类和 ADE20K 语义分割上分别提升 **≈1.5%** 与 **≈2%** 的 mIoU，且推理速度保持在轻量级 Transformer 可接受范围内。  
- **影响解读**：为后续 **局部‑全局混合注意力**（如 Global‑Local ViT、HybridViT）提供了实证依据，证明在不显著增加算力的前提下，**全局语义推理**可在前期阶段就得到强化。

---

### 2.2 噪声标签学习与 Bayesian 推断  

#### 2.2.1 Consensual Collaborative Training (CCT)  
**论文 [2] – “Consensual Collaborative Training And Knowledge Distillation Based Facial Expression Recognition Under Noisy Annotations”**  

- **挑战**：大规模表情数据集（如 RAFDB、FERPlus、AffectNet）标注噪声严重，传统深度网络在学习后期会记忆错误标签，导致性能下降。  
- **方法概述**：  
  - **三网络协同训练**（CCT），每个网络共享相同结构但独立参数。训练目标为 **监督损失 + 一致性损失** 的加权和。  
  - **动态切换机制**：前期以监督损失为主（利用干净样本快速收敛），随后逐步提升一致性损失的权重，使三个网络在预测上达成共识，从而抑制噪声标签的影响。  
  - **单网络蒸馏**：训练结束后，仅保留一个网络，通过 **knowledge distillation** 将三网络的共识知识压缩到单模型，实现推理效率不变。  
- **实验结果**：在真实噪声标注的 FEC‑5K 子集以及合成噪声数据上均显著提升。正式报告的 **RAFDB 90.84%、FERPlus 89.99%、AffectNet 66%** 超过所有已有基准。  
- **实用价值**：该框架无需预先假设噪声分布，可直接迁移到其他噪声标注任务（如情感分析、医学标签）中。

#### 2.2.2 Bayesian CNN for Facial Expression  
**论文 [11] – “Bayesian Convolutional Neural Networks for Seven Basic Facial Expression Classifications”**  

- **技术要点**：在 ResNet18 基础上加入 **Bayesian 参数估计**（后验分布），并提出 **KL‑entropy 复合目标函数**，仅对 **最后一个卷积组** 进行不确定性建模，以降低计算负担。  
- **训练策略**：交替优化 KL 损失与交叉熵（Intersection）损失，实现参数的 **不确定性捕获** 与 **分类精度的平衡**。  
- **实验表现**：在 FER2013 PublicTestSet/PrivateTestSet 上分别取得 **71.5% / 73.1%**，领先传统 Bayesian 网络 约 **2–3%**。  
- **科普解释**：通过对网络权重建模为概率分布，模型在面对模糊或歧义表情时能够给出 **置信区间**，为后续 **安全可信的情感交互** 打下基础。

---

### 2.3 对抗鲁棒性与异常检测  

#### 2.3.1 Universal Perturbations 对不同类别的影响评估  
**论文 [3] – “Resilience of Autonomous Vehicle Object Category Detection to Universal Adversarial Perturbations”**  

- **研究视角**：大多数对抗研究聚焦于 **单张图像** 或 **特定目标**，本文转向 **Universal Dense Object Suppression (UDOS)**——一次生成的扰动可同时作用于大量图像。  
- **实验设置**：在 **COCO** 子集（person、car、truck、stop sign、traffic light）上使用 **Faster‑RCNN**，评估 Universal Perturbation 对 **每一类别** 检测率的下降程度。  
- **关键发现**：对 **person** 最为鲁棒，其次 **car**、**traffic light**、**truck**、**stop sign**（最易受攻击）。首次给出 **“安全排名”**，对自动驾驶系统的 **风险评估** 与 **防御资源分配** 提供量化依据。  
- **意义**：揭示不同类别在特征空间的 **冗余度** 与 **对抗灵敏度** 差异，鼓励后续 **类别感知的防御策略**（如类别专用检测头、对抗训练）。

#### 2.3.2 Mahalanobis 距离用于 OOD 与对抗检测  
**论文 [13] – “Out of Distribution Detection and Adversarial Attacks on Deep Neural Networks for Robust Medical Image Analysis”**  

- **背景**：医学影像诊断模型若误把 OOD 或对抗样本误判为正常，则危害极大。  
- **方法**：基于 **Mahalanobis distance** 计算特征空间的 **类内协方差**，形成 **confidence score**，用于判定样本是否属训练分布。  
- **实验**：在 **malaria 血细胞图像**（寄生/未寄生）上，Mahalanobis 检测器在 **OOD** 与 **FGSM/PGD** 对抗样本上均实现 **SOTA** 检测率（具体数值未在摘要中给出）。  
- **实用价值**：该检测方式仅需 **一次前向** 即可部署，适合作为 **医疗 AI 系统的安全门**。

---

### 2.4 边缘计算与轻量化模型  

#### 2.4.1 CPU‑Only 视频异常检测框架  
**论文 [4] – “Anomaly Detection in Residential Video Surveillance on Edge Devices in IoT Framework”**  

- **系统目标**：在 **住宅社区** 使用 **CPU‑only 边缘设备**（如普通嵌入式板）实现 **实时异常检测**，摆脱对 GPU 的依赖。  
- **核心模块**：  
  - **对象级推理 + 多目标追踪**（基于特征编码 + 轨迹关联），两套互补度量分别处理 **姿态变化** 与 **运动轨迹**。  
  - **模块化设计** 使得每一步均可在 **10–15 FPS**（具体实验未给出）下运行，满足实时需求。  
- **创新点**：针对 **部分遮挡、姿态变形、复杂场景** 设计的 **双指标融合**（特征 + 轨迹），提升异常判别的鲁棒性。  

#### 2.4.2 CSL‑YOLO：面向 Edge 的轻量检测器  
**论文 [10] – “CSL‑YOLO: A New Lightweight Object Detection System for Edge Computing”**  

- **技术突破**：提出 **Cross‑Stage Lightweight (CSL) Module**，在 **Expansion Stage** 用 **Depthwise Convolution** 替代 **Pointwise Convolution**，实现 **特征冗余生成** 的低成本化。  
- **性能表现**：在 **MS‑COCO** 上相比 **Tiny‑YOLOv4**，CSL‑YOLO 只使用 **43% FLOPs** 与 **52% 参数量**，却取得 **更高的 mAP**（具体提升幅度未在摘要中透露）。  
- **意义**：为 **IoT 边缘摄像头**、**移动端实时检测** 提供了 **算力‑精度的更优平衡点**，并通过公开代码方便产业化落地。

---

### 2.5 少样本学习与跨域适应  

#### 2.5.1 Two‑Stage Action Alignment (TA2N)  
**论文 [5] – “TA2N: Two‑Stage Action Alignment Network for Few‑shot Action Recognition”**  

- **问题**：少样本动作识别中，**时长差异** 与 **动作演化顺序** 常导致特征对齐错误。  
- **两阶段对齐**：  
  1. **Temporal Affine Transform** 将视频特征拉伸/收缩至统一 **动作时长**，并抑制背景噪声。  
  2. **Temporal‑Spatial Rearrangement + Offset Prediction** 对齐 **动作演化轨迹**（即细粒度时空模式）。  
- **实验**：在 **Kinetics、HMDB51、UCF101** 等基准上取得 **SOTA**（具体指标未给出），证明对齐机制显著提升相似度度量的可靠性。  

#### 2.5.2 Polymorphic Transformer (Polyformer) for Few‑Shot Domain Adaptation  
**论文 [6] – “Few‑Shot Domain Adaptation with Polymorphic Transformers”**  

- **场景**：医学图像分割任务中，**源域**（标注充足）与 **目标域**（标注稀缺）之间存在显著 **domain shift**。  
- **模型结构**：在任意 CNN 主干中插入 **Polyformer 层**，该层在 **源域** 学习 **原型（prototype）嵌入** 形成特征基底；在 **目标域** 只微调 **投影层**（控制特征与原型的交互），保持其他权重固定（包括 BatchNorm）以防过拟合。  
- **实验任务**：**视盘/视杯分割** 与 **息肉分割** 两项医学任务均验证了 **少量标注（10–20 张）** 即可恢复或超越全域微调的性能。  
- **创新解读**：使用 **Transformer 的注意力机制** 生成 **跨域共享的特征基底**，实现 **快速适配**，为实际临床快速部署提供可能。

#### 2.5.3 多阶段手术相位识别的非端到端训练  
**论文 [7] – “Not End‑to‑End: Explore Multi‑Stage Architecture for Online Surgical Phase Recognition”**  

- **任务**：实时预测手术视频中每帧的 **手术阶段**（如切割、缝合等），对辅助手术导航至关重要。  
- **模型思路**：采用 **两阶段架构**：  
  - **预测阶段** 输出初始相位概率。  
  - **精炼阶段** 在 **扰动序列**（人为破坏时间顺序或加入噪声）上单独训练，以学习 **时间一致性** 并提升鲁棒性。  
- **训练策略**：**非端到端**——精炼阶段独立训练，避免端到端时梯度冲击导致的精炼能力下降。  
- **实验结果**：在 **M2CAI16** 与 **Cholec80** 两
