# 2023-06-19 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑19   Computer Vision (cs.CV) 研究动态报告**  
*共计 47 篇论文，涵盖对象拓扑认知、医学影像、3D 感知与自动驾驶、生成模型、视觉 Transformer 高效化、知识蒸馏与跨模态学习、少样本/增量学习、手部/姿态动作、SLAM 与点云、零样本分割、遥感、隐私/公平等多个子方向。以下按照技术热点进行梳理，先概括共性，再逐篇阐述核心贡献、方法要点、实验对象及应用前景，最后给出本日值得关注的趋势与潜在研究机会。*  

---

## 1. 热点方向概览

| 序号 | 主题 | 涉及论文（题目） |
|------|------|-------------------|
| **1** | **对象拓扑认知 & 形状表示** | [1] Object Topological Character Acquisition by Inductive Learning |
| **2** | **医学影像分类 / 分割** | [2] Dual‑view Correlation Hybrid Attention Network for Robust Holistic Mammogram Classification <br> [11] SegT: A Novel Separated Edge‑guidance Transformer Network for Polyp Segmentation <br> [9] A HRNet‑based Rehabilitation Monitoring System <br> [41] Graph Self‑Supervised Learning for Endoscopic Image Matching |
| **3** | **3D 感知、自动驾驶与运动预测** | [4] Frame Fusion with Vehicle Motion Prediction for 3D Object Detection <br> [10] PowerBEV: A Powerful Yet Lightweight Framework for Instance Prediction in Bird's‑Eye View <br> [14] SelfTalk: A Self‑Supervised Commutative Training Diagram to Comprehend 3D Talking Faces (虽侧重 3D 生成，但涉及姿态驱动) <br> [18] 3D VR Sketch Guided 3D Shape Prototyping and Exploration (3D 生成) <br> [19] RedMotion: Motion Prediction via Redundancy Reduction <br> [26] Adaptive Distance Interval Separation for Monocular 3D Object Detection <br> [32] Tame a Wild Camera: In‑the‑Wild Monocular Camera Calibration |
| **4** | **生成模型 / Diffusion / 3D 渲染** | [6] Renderers are Good Zero‑Shot Representation Learners … <br> [15] Conditional Text Image Generation with Diffusion Models <br> [42] GD‑VDM: Generated Depth for better Diffusion‑based Video Generation <br> [7] UniG3D: A Unified 3D Object Generation Dataset |
| **5** | **视觉 Transformer 高效化 & 可解释性** | [21] Vision Transformer with Attention Map Hallucination and FFN Compaction <br> [22] Handwritten Text Recognition from Crowdsourced Annotations (虽然是 OCR，但使用 Transformer) <br> [23] B‑cos Alignment for Inherently Interpretable CNNs and Vision Transformers <br> [30] RaViTT: Random Vision Transformer Tokens |
| **6** | **知识蒸馏与跨模态学习** | [3] Categories of Response‑Based, Feature‑Based, and Relation‑Based Knowledge Distillation <br> [24] Instruct‑NeuralTalker: Editing Audio‑Driven Talking Radiance Fields with Instructions (利用扩散 + KD 思路) |
| **7** | **少样本 / 增量学习** | [28] Knowledge Transfer‑Driven Few‑Shot Class‑Incremental Learning <br> [20] Multi‑Granularity Hand Action Detection (提出新数据集 FHA‑Kitchens) |
| **8** | **手部/姿态动作 & 细粒度动作检测** | [8] WiCo: Win‑win Cooperation of Bottom‑up and Top‑down Referring Image Segmentation <br> [20] Multi‑Granularity Hand Action Detection |
| **9** | **SLAM 与点云分析** | [12] PartSLAM: Unsupervised Part‑based Scene Modeling for Fast Succinct Map Matching <br> [35] UncLe‑SLAM: Uncertainty Learning for Dense Neural SLAM <br> [36] Concavity‑Induced Distance for Unoriented Point Cloud Decomposition |
| **10** | **零样本 / 通用分割** | [38] Primitive Generation and Semantic‑related Alignment for Universal Zero‑Shot Segmentation |
| **11** | **遥感 & 多模态大模型** | [33] RemoteCLIP: A Vision‑Language Foundation Model for Remote Sensing |
| **12** | **公平、隐私、联邦学习** | [25] Fairness Index Measures to Evaluate Bias in Biometric Recognition <br> [34] FSAR: Federated Skeleton‑based Action Recognition with Adaptive Topology Structure and Knowledge Distillation |
| **13** | **数据集、评测基准** | [7] UniG3D (3D 生成数据集) <br> [24] MotionGPT (动作生成基准) <br> [44] AVOIDDS (飞机视觉避让数据集) <br> [45] Pre‑Pruning and Gradient‑Dropping for Differentially Private Image Classification |
| **14** | **其他创新** | [31] Eigenpatches – Adversarial Patches from Principal Components <br> [43] Hyperbolic Active Learning for Semantic Segmentation under Domain Shift <br> [0‑?] (其余未列入表格的论文均分布在上述领域) |

---

## 2. 代表性工作细分与核心贡献

### 2.1 对象拓扑认知  
**[1] Object Topological Character Acquisition by Inductive Learning**  
- **核心问题**：传统机器学习在对象识别中缺乏先验的结构知识，依赖大量标注；难以解释“怎么做”而不解释“为什么”。  
- **方法创新**：提出 **RTS（Skeleton‑based Topological Structure）** 形式化表示；采用 **归纳学习**（inductive learning）在少量正例上抽取共性拓扑特征，实现“寻找共同点”。  
- **实验与结果**：在公开数据集上，使用极少训练样本即可获得与深度网络相近的识别准确率，且得到显式的拓扑描述（如骨架连通性）。  
- **意义**：把对象识别从经验主义迁向理性主义，为后续可解释的几何推理提供了理论框架。

### 2.2 医学影像  
| 论文 | 任务 | 方法亮点 | 数据集 / 结果 |
|------|------|----------|---------------|
| **[2] Dual‑view Correlation Hybrid Attention Network (DCHA‑Net)** | 乳腺全片恶性/良性分类（双视图 CC 与 MLO） | - **Hybrid Attention**：局部关联 + 非局部注意力，缓解两视图空间错位。<br>- **Dual‑view Correlation Loss**：强制对应距离胸壁相等的条纹区域特征相似。 | 在 **INbreast** 与 **CBIS‑DDSM** 上均超越最新 SOTA，证明跨视图特征关联是提升整体分类的关键。 |
| **[11] SegT** | 胶囊肠镜息肉分割 | - 使用 **Transformer Encoder** 捕获全局上下文，克服传统 CNN 的局部感受野限制。<br>- **Separated Edge‑guidance 模块**：两路分支（separator & edge‑guidance）专注边缘强化，提升边界定位精度。<br>- **Cascade Fusion** 融合多层特征，实现细粒度分割。 | 在 5 大公开息肉分割数据集上取得 **SOTA**（mDice、mIoU 均领先 1‑2%），尤其在小目标和模糊边界上提升显著。 |
| **[9] HRNet‑based Rehabilitation Monitoring System** | 动作相似度评估与康复计数 | - 基于 **HRNet** 的姿态估计 + 服务器端相似度打分；端到端系统（iOS 前端 + 后端）实现 **F1≈0.9**、重复计数 **>90%** 正确率。 | 直接面向真实康复场景，解决患者忘记动作或动作错误的问题，展示了计算机视觉在远程健康监测中的落地潜力。 |
| **[41] Graph Self‑Supervised Learning for Endoscopic Image Matching** | 内镜图像特征匹配（无标注） | - 结合 **CNN**（局部纹理）与 **注意力 Graph NN**（空间关系）实现自监督学习。<br>- 通过图结构传播提升关键点描述子区分度。 | 在自建内镜数据集上 **匹配准确率 99.3%**，显著超过手工特征和最新深度匹配网络，凸显自监督在医学稀缺标注场景的价值。 |

### 2.3 3D 感知、自动驾驶与运动预测  
| 论文 | 任务 | 方法亮点 |
|------|------|----------|
| **[4] FrameFusion** | LiDAR‑based 3D 目标检测（利用历史帧） | - 将历史帧 *前向* 到当前帧（基于 **车辆运动模型**）并使用 **加权 NMS** 合并冗余框。<br>- 提出两种运动模型：改进的转向模型克服 **Constant Velocity** 在转弯时的失效。<br>- 在 **Waymo Open Dataset** 上提升 **2.0 APH**，且对 **MPPNet** 的时序融合仍有增益。 |
| **[10] PowerBEV** | BEV 实例预测 + 运动预测 | - **非自回归**：并行多尺度 2D 卷积取代递归生成，显著降低延迟。<br>- **仅使用分割 + 逆向流** 两个输出，摒弃冗余的多任务头。<br>- **Flow‑warping** 后处理提升跨帧实例关联稳定性。<br>- 在 **NuScenes** 上超越多任务自回归基线。 |
| **[19] RedMotion** | 运动预测（Transformer） | - 两层 **冗余降低**：① Decoder 将可变数量的道路/Agent token 压缩为固定全局向量；② 自监督 **视图增强** 对齐产生的嵌入。<br>- 在 **Waymo Motion Prediction Challenge** 中的 **semi‑supervised** 设定下胜过 **PreTraM**, **Traj‑MAE**, **GraphDINO**，并在全监督对比中保持竞争力。 |
| **[26] ADISN** | 单目 3D 检测（深度图利用） | - **自适应距离区间分割**：将深度图切分为若干子图，每个子图仅保留特定距离范围像素；利用曲线边缘捕获深度纹理信息。<br>- 引入 **不确定性模块** 抑制深度估计误差。<br>- 多分支分别学习**检测**与**外观**任务，实现对伪LiDAR 与 纯图像方法的兼容。 |
| **[32] Tame a Wild Camera** | 单张图片无标定相机内参恢复 | - 首次利用 **Incidence Field**（像素‑空间光线）作为与图像裁剪/缩放无关的内参不变量。<br>- 通过 **RANSAC** 在深度图或法线图上恢复 **4‑DoF** 内参，适用于真实野外数据（无需 checkerboard）。<br>- 实验展示在合成与零样本数据集上显著优于传统几何估计。 |

### 2.4 生成模型、Diffusion 与 3D 渲染  
| 论文 | 贡献 |
|------|------|
| **[6] Renderers are Good Zero‑Shot Representation Learners** | 将 **Shap‑E**（神经渲染生成模型）潜在空间用于 **Zero‑Shot Metric Learning**（检索）。实验表明，仅使用渲染器特征即可在 **ShapeNet** 上超越 **EfficientNet**，并在对比学习微调后仍保持竞争。提示 3D 渲染模型可直接充当跨模态特征提取器。 |
| **[7] UniG3D** | 构建 **UniG3D** 数据集：统一 **Objaverse** 与 **ShapeNet**，经渲染引擎与多模态模型生成 **<text, image, point cloud, mesh>** 四模态。数据规模与文本质量均显著提升（百千万级点云 + 高质量描述），并在 **Point‑E** 与 **SDFusion** 上验证可提升生成质量。 |
| **[15] CTIG‑DM** | **Conditional Diffusion** 用于 **文本图像合成**（手写、场景文字）。提出三类条件：**图像、文字、风格**，形成 **4 种生成模式**（合成、增强、恢复、模仿）。在手写与场景文字上提升下游 OCR 准确率，并展示对 **OOV** 词的生成能力。 |
| **[42] GD‑VDM** | 两阶段 **Diffusion‑Video**：先生成 **深度序列**，再用 **Vid2Vid Diffusion** 将深度转化为 RGB 视频。针对 **Cityscapes**，生成的城市驾驶视频在多样性与细节上超过基线，证实深度先行的生成策略能显著改善时空一致性。 |

### 2.5 视觉 Transformer 轻量化、可解释性与随机化  
| 论文 | 主要创新 |
|------|----------|
| **[21] Attention Map Hallucination & FFN Compaction** | 观察 **ViT** 中多数 **Attention Map** 具高度相似性，提出 **hallucinated‑MHSA (hMHSA)** 用简单运算生成一半注意力图；通过 **re‑parameterization** 对 **FFN** 进行低秩分解得到 **compact‑FFN (cFFN)**，在 **DeiT / NextViT / PVT** 系列上实现 **10‑20% FLOPs/Params** 减少且性能持平甚至略升。 |
| **[23] B‑cos Alignment** | 将传统线性层替换为 **B‑cos** 变换，使 **权重–输入对齐** 成为训练目标；得到的 **单一线性等价变换** 可直接解释网络决策；在 **ResNet、ConvNext、Vision Transformer** 上保持 ImageNet 精度的同时，解释性指标（如 CAM 可视化、梯度有效性）显著提升。 |
| **[30] RaViTT** | 传统 ViT 使用规则网格划分 **Patch Tokens**，本工作提出 **随机采样 Token**（RaViTT），可在保持或提升准确率的同时 **显著降低 token 数量**，从而降低计算成本。实验在 **ImageNet‑1k, CIFAR‑100, 等 4 套数据** 上均展示 **+1.2%~+4.3%** 的精度提升。 |
| **[22] Handwritten Text Recognition from Crowdsourced Annotations** | 对噪声众包标注的 **HTR** 进行多策略训练（单一、全部、聚合）并分析 **一致性过滤** 的影响，发现 **共识转录** 与 **多标注联合训练** 同样有效，且过滤低一致性样本会引入偏差。提供了公开 **Belfort 手稿数据**，为 OCR 噪声标注提供基准。 |

### 2.6 知识蒸馏与跨模态学习综述  
**[3] Categories of Response‑Based, Feature‑Based, and Relation‑Based Knowledge Distillation**  
- **系统化**：对 **KD** 的知识抽取方式（Response、Feature、Relation）与蒸馏流程（offline、online、self、cross‑modal、data‑free、adversarial）进行全景式梳理。  
- **实验对比**：在 **ImageNet、CIFAR‑100** 等基准上对 **多种 KD** 实现进行统一评测，指出 **多教师、跨模态、注意力‑KD** 在不同资源受限场景下的优势。  
- **未来展望**：指出 **可解释 KD、隐私‑Preserving KD、跨任务 KD** 为未被充分探索的方向。  

### 2
