# 2020-11-19 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑11‑19 cs.CV 当日研究动态报告**  
（共 41 篇论文，全文基于摘要原文，未增添未出现的信息）

---

## 一、热点方向概览

| 序号 | 研究主题 | 关键技术/方法 | 主要贡献 |
|------|----------|--------------|----------|
| 1‑2  | **深度视觉几何（多视图深度、3D 分割）** | 密集光流 + 三角测量、双向 GRU、Few‑Shot 学习 | ① 通过不确定性预测提升多视图深度精度；② 在极少标注下实现 3D 医学器官分割，逼近全监督水平。 |
| 3‑4‑5‑40 | **时空运动分析（光流、场景流、异常检测、视频稳像）** | GAN、Transfer Learning、Hybrid Matching、模型展开（unrolling） | ① 利用 GAN 与光流实现异常事件检测；② 加入全局匹配模块 HMFlow 捕捉小而快的目标；③ 自建数据集实现运动盲视频稳像；④ 基于模型展开的自监督场景流估计在 KITTI 上大幅领先。 |
| 6‑7‑14‑15‑38 | **视频/图像中的跨模态/跨时空检索与理解** | 自监督跨模态映射、噪声鲁棒对抗、文本笔画检测、时空聚类、图‑语言图匹配 | ① 通过自监督和对抗学习实现句子‑视频双向检索；② 新数据集 “ApartmenTour” 与 “STVText4” 推动视频文字检测；③ VLG‑Net 用图匹配实现语言‑视频定位。 |
| 8‑9‑21‑31‑30 | **生成模型与高效表示** | 纯生成式视频稳像、Style‑Intervention、DCT‑Mask、Dual‑Contradistinctive VAE、像素级对比学习 | ① 在无运动估计的情况下实现 3× 加速的视频稳像；② Style‑Intervention 在 StyleGAN 中实现局部编辑无空间纠缠；③ DCT‑Mask 用离散余弦变换压缩 mask 表示；④ DC‑VAE 用双重对抗损失提升 VAE 生成质量；⑤ PixPro 在像素层面对比学习显著提升密集预测性能。 |
| 10‑22‑25‑32‑33 | **自监督 / 对比学习与标签噪声** | 因果上下文预测、异构对比学习、地理感知 SSL、误差界噪声标签修正、混合一致性训练 | ① 因果上下文模型在学习图像压缩时实现更低码率；② HCL 在编码阶段加入空间信息以提升表示效率；③ Geo‑aware SSL 利用遥感时空结构缩小监督‑无监督差距；④ 提供理论证明并实现噪声标签的误差‑有界校正；⑤ 在 Few‑Shot 学习中引入插值与数据增强一致性。 |
| 11‑23‑24‑34‑35 | **安全、解释与高层推理** | 3D 分解、对抗攻击、单目 3D 预测、先验‑驱动注意力、逻辑一致损失 | ① 通过 3D 形状、光照分解捕捉伪造痕迹；② 展示 DeepFake 检测器在黑盒对抗下的脆弱性；③ 仅用单张 RGB 图实现 3D 边框预测；④ 把先验知识嵌入注意力层以提升场景图分类；⑤ VQA 中引入逻辑一致损失提升答案一致性。 |
| 12‑13‑17‑36 | **实例/全景分割与多目标跟踪** | Transformer‑DETR、前景关联网络、动态 Rank‑1 卷积、delta‑GLMB 过滤 | ① Cell‑DETR 用 Transformer 简化细胞实例分割；② FarSeg 在高分辨遥感图像中用前景‑关系建模克服尺度与前景失衡；③ DR1Mask 只加一层即可实现实例 + 语义统一的全景分割；④ 基于 delta‑GLMB 的在线 MOT 通过出生模型和相似度度量显著降低 ID‑switch。 |
| 16‑29‑37 | **创意视觉表达与交互** | 向量绘图信息嵌入、创意草图 GAN、机器人摄像机语义控制 | ① DeepMorph 用可微光栅化在 SVG 中嵌入位串；② DoodlerGAN 生成具部件结构的创意草图；③ 构建语义控制空间让非专业用户操控无人机摄像机。 |
| 18‑19‑20‑26‑27‑28‑41 | **细粒度几何、数据集与工具** | 边缘去混叠、可微数据增强、SignGAN、盒子程序归纳、Cube++、柱面‑非对称卷积、鲁棒椭圆检测 | ① CATS 通过特征去混叠提升边缘定位；② Kornia DDA 为 PyTorch 提供可微增强库；③ SignGAN 直接从语音生成逼真手语视频；④ BPI 用箱体先验从单幅图恢复多平面程序；⑤ Cube++ 为颜色恒常性提供 4890 张标注图像；⑥ 柱面‑非对称 3D 卷积在 LiDAR 分割上夺冠；⑦ 新鲁棒椭圆/圆柱检测算法在实际点云中实现 99% F‑measure。 |

> **总体趋势**：  
> 1. **跨模态自监督** 正在快速扩展，从视频‑文本匹配到地理时空对比学习；  
> 2. **高效表示**（DCT‑Mask、因果上下文、HCL）成为压缩、检索与生成的关键；  
> 3. **小样本 / Few‑Shot** 方案结合元学习、原型适配或多 RPN 等技巧在医学、目标检测等任务上逼近全监督；  
> 4. **安全与可解释性**（DeepMorph、3D 分解、对抗攻击分析）受到持续关注；  
> 5. **专用数据集**（SFChairs、ApartmenTour、STVText4、Cube++、Creative Sketch、Small‑Fast‑Moving Chairs）不断涌现，支撑新任务的实验验证。

---

## 二、细分方向及代表性工作

### 1. 多视图深度估计与 3D 视觉几何  

| 编号 | 方法概述 | 创新点 | 实验/数据 |
|------|----------|--------|-----------|
| **[1] Deep Multi‑view Depth Estimation with Predicted Uncertainty** | 先用密集光流网络得到像素对应，再三角化得到粗深度图；随后使用 **Depth‑Refinement Network (DRN)** 进行上下文驱动的迭代优化；DRN 同时输出 **uncertainty**。 | - 引入 **Iterative Refinement Module (IRM)** 让深特征在迭代中自我提升；- 预测不确定性，便于后续测量选择。 | 在公开多视图基准上超越 SOTA，预测不确定性与真实误差高度相关。 |
| **[24] Learning to Predict the 3D Layout of a Scene** | 只使用单张 RGB，基于 **Faster R-CNN** 的特征图在 ROI 上加 **3D 检测头**，把 3D 边框的 7 个自由度转化为 **分类** 任务。 | - 通过分类而非回归降低 3D 预测的不确定性；- 细致分析子任务对整体性能的影响。 | 在 **KITTI** 上取得 47.3% mAP（IoU≥0.7），显著领先仅 RGB 方法。 |

**共性**：均采用 **单张图像或少量视图**，通过深层特征融合提升空间几何信息；都在公开基准上实现 **SOTA** 或大幅提升。

**差异**：[1] 强调 **不确定性建模** 并在多视图三角化后做细化；[24] 侧重 **单目 3D 检测**，把 3D 预测视为离散分类问题。

---

### 2. 少样本（Few‑Shot）3D/医学分割  

| 编号 | 方法概述 | 创新点 | 实验/数据 |
|------|----------|--------|-----------|
| **[2] Bidirectional RNN‑based Few Shot Learning for 3D Medical Image Segmentation** | 将 **U‑Net** 与 **双向 GRU** 结合，学习支撑切片与查询切片之间的特征一致性；提出 **transfer learning** 步骤在测试前微调模型。 | - 在 3D 体数据中引入 **slice‑wise recurrent一致性**；- 支持 **任意支撑‑查询配对**。 | 在 3 个 CT 数据集上超越现有 Few‑Shot 方法，接近全监督基准。 |
| **[39] Cooperating RPN’s Improve Few‑Shot Object Detection** | 多个 **独立但协同** 的 **Region Proposal Networks (RPN)**，通过相互约束提升在极少标注（1‑2 张）下的提议覆盖率。 | - 通过 **RPN 多样性** 减少漏检对少样本分类器的影响；- 与检测头解耦，可迁移至不同检测框架。 | 在 COCO 与 PASCAL VOC 极少样本设置下显著超过 SOTA。 |

**共性**：均针对 **标注稀缺** 场景，通过 **结构化的跨切片/跨模型信息共享** 来弥补数据缺口。

**差异**：[2] 面向 **3D 医学体数据**，使用 **GRU** 捕捉相邻切片的空间连续性；[39] 关注 **2D 目标检测**，通过 **多 RPN 合作** 提高 proposal 质量。

---

### 3. 时空运动感知与异常检测  

| 编号 | 场景 | 方法关键点 | 数据集 / 性能 |
|------|------|------------|----------------|
| **[3] Abnormal Event Detection in Urban Surveillance Videos Using GAN and Transfer Learning** | 城市监控异常事件 | - **GAN** 生成正常模式并利用 **光流**；- 对预训练 **CNN** 进行 **Transfer Learning**；- 结合 **AUC / TPR** 评估。 | 在 **UCSD Ped1 / Ped2** 上取得领先 AUC/TPR。 |
| **[5] HMFlow: Hybrid Matching Optical Flow Network for Small and Fast‑Moving Objects** | 光流估计，关注小快目标 | - 在传统 **Coarse‑to‑Fine** 框架中加入 **Global Matching Component (GMC)**；- 轻量化设计，兼容现有网络；- 新建 **SFChairs** 数据集。 | 在小快目标区域误差显著下降。 |
| **[40] FlowStep3D: Model Unrolling for Self‑Supervised Scene Flow Estimation** | 场景流（3D 运动） | - **模型展开**（unrolling）单步迭代校正；- 强正则化促使收敛；- 只在 **FlyingThings3D** 训练，直接迁移至 **KITTI**。 | KITTI 自监督基准上领先所有已有方法。 |
| **[8] Deep Motion Blind Video Stabilization** | 视频稳像，去除运动估计模块 | - 构建 **配对运动/静止视频** 数据集；- 采用 **纯生成网络** + **Curriculum‑Adversarial** 训练；- 3× 速度提升。 | 在多项定量指标上超越 SOTA 稳像方法。 |
| **[30] Propagate Yourself: Exploring Pixel‑Level Consistency for Unsupervised Visual Representation Learning** | 对比学习的像素层次扩展 | - **像素级对比** 与 **像素‑传播一致性** 两大任务；- 在 **Pascal VOC、COCO、Cityscapes** 上分别提升 AP / mAP / mIoU。 | 超越所有基于实例对比的自监督方法。 |

**共性**：**时空信息** 被统一视为 **跨帧对应**（光流、光流‑GAN、场景流、视频序列），并引入 **自监督/生成式** 手段提升鲁棒性。

**亮点**：  
- **HMFlow** 的 **全局‑局部混合匹配** 成为捕捉小快目标的新思路；  
- **FlowStep3D** 展示了 **模型展开** 与 **自监督** 的高效结合；  
- **Deep Motion Blind** 通过 **配对数据** 打破了 “必须先估运动” 的传统限制。

---

### 4. 跨模态/跨时空检索与语言‑视觉对齐  

| 编号 | 任务 | 方法 | 数据集 / 结果 |
|------|------|------|----------------|
| **[4] Watch and Learn: Mapping Language and Noisy Real‑world Videos with Self‑supervision** | 句子‑视频映射检索 | - **自监督跨模态学习框架**；- **对抗噪声模块** 抑制字幕‑视频不对齐；- 新数据集 **ApartmenTour**。 | 在双向检索上刷新 SOTA。 |
| **[15] Towards Spatio‑Temporal Video Scene Text Detection via Temporal Clustering** | 视频文字检测（空间＋时间） | - 新基准 **STVText4**（>1.4M 实例）+ **STDM** 评估指标；- **Temporal Clustering** 作为基线，自动聚类同一文字跨帧实例。 | 明显提升时空检测精度，提供首个大规模视频文字数据集。 |
| **[38] VLG‑Net: Video‑Language Graph Matching Network for Video Grounding** | 语言查询定位视频片段 | - 将视频‑语言匹配视作 **图匹配**；- 双图（视频 snippet、query token）CNN + GCN；- **Masked Moment Attention Pooling** 产生候选时刻。 | 在 **ActivityNet‑Captions、TACoS、DiDeMo** 三大基准均取得领先。 |
| **[20] Everybody Sign Now: Translating Spoken Language to Photo Realistic Sign Language Video** | 语音‑手语视频合成 | - **Transformer + Mixture Density Network** 产生骨骼序列；- **Pose‑conditioned 人体合成网络**；- **关键点损失** 解决手部模糊。 | 在 8 位手语演员数据上显著超越所有基线，获得更好的人类感知评分。 |

**共性**：利用 **自监督/对抗** 手段在 **噪声跨模态对齐** 中提升鲁棒性，并通过 **图结构/时序聚类** 捕捉 **跨帧/跨模态关系**。

**亮点**：  
- **Watch and Learn** 为 **噪声视频‑文本** 对齐提供了 **对抗噪声模块**；  
- **VLG‑Net** 把 **图匹配** 引入视频定位，显著提升跨模态对齐表达能力；  
- **STVText4** 是首个提供 **时空标注** 与 **属性标签** 的大规模视频文字数据集。

---

### 5. 高效表示、生成与压
