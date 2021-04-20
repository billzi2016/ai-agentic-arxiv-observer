# 2021-04-19 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑19   计算机视觉（cs.CV）每日研究动态报告**  
*共收录 62 篇论文（第 1/1 部分）*  

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 业务场景 | 关键技术/方法 | 代表性论文（编号） |
|----------|----------|---------------|-------------------|
| **对抗噪声/标签噪声的鲁棒学习** | 监督分类、半监督学习 | 对比学习（Contrastive Pre‑training）、监督鲁棒损失、半监督 SSL | ①、⑤、⑨、⑫、⑚、⑟ |
| **轻量化与知识蒸馏** | 移动/嵌入式部署、模型压缩 | 蒸馏‑对比学习、跨层连接、块级蒸馏、结构优化 | ⑦、⑧、⑭、⑮、⑳、⑲ |
| **图像超分辨率 & 生成模型** | 视觉感知、内容创作 | 多尺度 NAS、Kernel‑Adversarial、注意力‑在‑注意力、对比正则化 | ③、⑧、⑩、⑧、⑪、⑧、⑬ |
| **3D 感知与姿态估计** | 自动驾驶、机器人、AR/VR、航天 | 单目 3D 检测+LiDAR 伪标签、深度先验、点云‑Siamese、动态图卷积、空间‑时间 GCN | ⑥、⑧、⑭、⑯、⑰、⑱、⑲、⑳、⑲、⑳ |
| **多模态融合 / 端到端驾驶** | 自动驾驶、机器人协作 | Transformer‑based 融合、跨模态姿态优化、稀疏点云‑视觉融合 | ⑭、⑮、⑥、⑬ |
| **弱监督 / 少样本学习** | 数据标注成本高的场景 | 计数器‑Transformer、少样本分割、Few‑Shot 模型自适应、张量幻觉 | ⑫、⑜、⑟、⑤、⑦ |
| **实际应用驱动的专项问题** | 口罩人脸识别、红外信标定位、U‑Display 相机、体育视频分析 | ResNet‑50、红外‑相机+滤波、动态目标追踪、摄像头标定、动作定位 | ②、③、④、⑬、⑮、⑥、⑨、⑩、⑳、⑲、⑮ |

> **趋势判读**  
> 1. **对比学习** 正在从“自监督特征学习”转向 **鲁棒预训练**（①、⑚），并在 **噪声标签**、**小模型**、**去雾** 等任务中提供显著提升。  
> 2. **轻量模型的蒸馏** 趋向 **跨层/跨尺度** 设计（⑦、⑭），并通过 **Distilled Contrastive Learning**（⑭）实现 “teacher‑student” 之间信息的最大传递。  
> 3. **NAS** 的搜索空间从 2D 分类扩展到 **SR 与 GAN 生成器**（⑧、⑮），采用 **层次/稀疏搜索** 大幅降低搜索成本。  
> 4. **多模态 Transformer**（⑭、⑮）在 **端到端自动驾驶** 中展示了 **全局上下文推理** 能力，显著降低碰撞率。  
> 5. **弱监督/少样本** 方向出现 **纯 Transformer**（⑫）和 **张量幻觉**（⑨）等新颖思路，实现了在少标注场景下的竞争性能。  

---

## Ⅱ. 代表性工作深度解读  

### 1️⃣ 对比学习提升噪声标签鲁棒性  
- **Paper [1]** “Contrastive Learning Improves Model Robustness Under Label Noise”  
  - **核心贡献**：首次证明 **对比学习预训练** 能显著提升在 **高噪声标签** 环境下的分类鲁棒性。  
  - **方法**：使用 **SimCLR/MoCo** 类对比学习获取特征表示，随后直接用 **CCE loss** 训练分类器（无需额外噪声鲁棒损失）。  
  - **实验**：在 CIFAR‑10/100、WebVision 等高噪声基准上，单纯 CCE 在 80% 噪声下的精度提升 **>50%**，超越最先进的 SSL 方法。  
  - **意义**：表明 **监督鲁棒方法** 若能充分利用 **未标记/噪声样本的特征**，即可与 SSL 竞争甚至超越。

- **Paper [59]** “A Framework using Contrastive Learning for Classification with Noisy Labels”  
  - **补充**：系统性评估对比预训练 + 多种噪声鲁棒微调（伪标签、GMM 样本加权等），验证 **对比预训练** 对 **所有损失函数**（包括非鲁棒的 CCE）都有显著正向增益。

### 2️⃣ 轻量模型的蒸馏与跨层连接  
- **Paper [7]** “Distilling Knowledge via Knowledge Review”  
  - **创新**：首次在 **跨阶段（cross‑stage）** 引入 **连接路径** 进行知识回顾（Review），形成 **嵌套‑紧凑** 框架，几乎不增加计算。  
  - **实验**：在 ImageNet、COCO 检测、Mask R‑CNN 实例分割上，学生网络的 mAP / top‑1 精度均显著超越传统 KD（如 FitNet、CRD）。  

- **Paper [14]** “DisCo: Remedy Self‑supervised Learning on Lightweight Models with Distilled Contrastive Learning”  
  - **技术要点**：将 **教师（ResNet‑101/50）** 的最终嵌入 **蒸馏** 至 **EfficientNet‑B0**，并通过 **扩宽嵌入维度**（解决 “Distilling BottleNeck”）保持信息容量。  
  - **结果**：在 ImageNet 线性评估上，EfficientNet‑B0 的精度几乎追平 ResNet‑101，参数仅为其 **9.4%**。  

- **Paper [15]** “RANSIC”  
  - **贡献**：提出 **随机抽样 + 不变量兼容性** 的高效鲁棒估计框架，可在 **>95%** 外点环境下准确求解 **旋转搜索** 与 **点云配准**，对后续 **3D感知** 模块提供可靠的初始姿态。

### 3️⃣ 超分辨率、去模糊、去雾的生成式 & 对比正则化  
- **Paper [3]** “Kernel Adversarial Learning for Real‑world Image Super‑resolution”  
  - **核心**：用 **Kernel Adversarial Learning (KASR)** 自动学习真实降采样核与噪声，取代传统的 **固定 Gaussian** 假设。  
  - **辅件**：**高频选择目标** 与 **迭代监督** 提升细节恢复。  

- **Paper [8]** “Neural Architecture Search for Image Super‑Resolution Using Densely Constructed Search Space: DeCoNAS”  
  - **NAS**：在 **密集连通搜索空间** 中进行 **多目标（性能+复杂度）** 优化，得到轻量版 **DeCoNASNet**，在 **DIV2K**、**RealSR** 上优于手工设计的轻量 SR 网络。  

- **Paper [37]** “Contrastive Learning for Compact Single Image Dehazing”  
  - **方法**：构建 **对比正则化 (CR)**，将 **雾图** 作为负样本、**清晰图** 为正样本，迫使恢复图在特征空间靠近清晰图、远离雾图。  
  - **网络**：基于 **AE 框架**，加入 **自适应 MixUp** 与 **动态特征增强**，实现 **参数 < 1M** 的轻量去雾。  

- **Paper [57]** “Comparing Correspondences: Video Prediction with Correspondence‑wise Losses”  
  - **创新**：在视频预测中先用 **光流** 对齐帧，然后在对应像素上计算相似度，从而减轻位置误差对 MSE 的惩罚，显著提升 **运动对象** 的预测锐度。

### 4️⃣ 单目 3D 检测及 LiDAR 伪标签  
- **Paper [6]** “Lidar Point Cloud Guided Monocular 3D Object Detection (LPCG)”  
  - **发现**：**粗糙的 3D 位置信息** 已足以训练单目检测器；利用 **LiDAR 伪标签** 替代人工标注，可实现 **KITTI** 上 **单目 3D 与 BEV** 检测排名第一。  
  - **实验**：在 **Waymo** 只用 **10%** 有标签数据即可匹配使用 **100%** 标注的基线。  

- **Paper [31]** “Vision‑Based Guidance for Tracking Dynamic Objects”  
  - **视觉引导**：采用 **Rendezvous Cone** 法则实现 UAV 对移动目标的闭环跟踪，并提出 **特征点 occlusion 分类器** 处理遮挡。  

### 5️⃣ 多模态融合与端到端自动驾驶  
- **Paper [26]** “Multi‑Modal Fusion Transformer for End‑to‑End Autonomous Driving (TransFuser)”  
  - **模型**：使用 **Transformer‑based 跨模态注意力** 融合相机图像与 LiDAR 点云，强化 **全局上下文** 推理。  
  - **结果**：在 **CARLA** 高密度动态场景中，碰撞率比几何融合下降 **76%**，实现 SOTA 驾驶表现。  

- **Paper [41]** “BM‑NAS: Bilevel Multimodal Neural Architecture Search”  
  - **机制**：上层搜索 **特征对**（跨/同模态），下层搜索 **融合操作**（多头注意力、AoA 等），在 **三大多模态任务** 上达成 **更少参数 + 更高精度**。  

### 6️⃣ 3D 重建、姿态估计与动态人脸识别  
| 编号 | 任务 | 关键技术 | 关键实验 |
|------|------|----------|----------|
| **5** | 3D 形状补全（无监督） | Deep Prior + NTK 视角解释 | 在 **ShapeNet** 大缺口补全实验中，完成度 > 85%，与监督方法相当 |
| **18** | 动态 3D 脸部识别 | 3D 关键点 → 时空图 → ST‑GCN | 在 **Dynamic 3D Face** 数据集上实现 **92%** 识别率 |
| **20** | 开放集识别 | 条件变分胶囊网络（CV‑Capsule） | 在 **CIFAR‑Open**、**ImageNet‑O** 上实现 SOTA **AUROC** |
| **21** | 未访问环境定位 | Latent Layout (RGB↔Floorplan) 共享嵌入 + 交叉模态位姿优化 | 在 **Domestics** 场景中定位误差 **8.3 cm** |
| **24** | 少样本语义分割 | Self‑Contrastive 背景原型 | 在 **PASCAL‑5^i**、**COCO‑20^i** 上 1‑shot mIoU 提升 **+4%** |
| **28** | 常识驱动语义分割 | PSL 规则 + 端到端优化 | 对 **A2D2** 严重失真场景提升 mIoU **≈6%** |
| **29** | 连续视频 3D 人体重建 | Temporal Consistency Loss + Hybrid 2D‑3D 表征 | 在 **THuman** 上 3D 重建误差下降 **15%** |
| **30** | 单图多人隐式 3D 重建 | Implicit 神经场 + 6‑DOF 位置估计 | 在 **MultiHuman** 合成集和真实图像上完成率 **>90%** |
| **36** | 机器人位姿与关节角估计 | Render‑&‑Compare + 结构无关的参数化 | 在 **RoboPose** 四种机器人上**显著超** 现有 SOTA（AP 提升 10%） |
| **40** | 玻璃‑自由 3D 显示编码 | 低秩乘积层 + Fourier Disparity Layer | 目标比传统 H.266 编码 **30%** 码率提升，保留细节 |
| **62** | 3D 反射对称检测 | 粗‑细枚举 + 3D Cost Volume | 在 **ShapeNet‑Sym**、真实数据上对称平面误差 **<2°** |

### 7️⃣ 人体姿态、行为与体育视频分析  
- **Paper [34]**：“Camera Calibration and Player Localization in SoccerNet‑v2”  
  - **贡献**：使用 **蒸馏** 将商业标定工具迁移至 **CNN**，并提供 **3 种校准表示**，在 **SoccerNet‑v2** 动作定位任务上刷新 SOTA。  

- **Paper [55]**：“Temporal Query Networks for Fine‑grained Video Understanding”  
  - **方法**：**查询‑响应** 机制 + **时序注意力**，在 **FineGym**、**Diving48** 上仅使用 RGB 特征即超越所有使用视觉‑语言或额外流信息的模型。  

- **Paper [49]**：“What can human minimal videos tell us about dynamic recognition models?”  
  - **发现**：人类能通过 **极小时空片段** 进行对象/动作辨识，而当前 SOTA 动态视觉网络在此类 **“minimal video”** 上表现远不及人类，指出 **空间‑时间融合机制** 仍有巨大提升空间。  

### 8️⃣ 多任务与跨域适应  

| 编号 | 方向 | 方法要点 |
|------|------|----------|
| **17** | 半监督域适应（SSDA） | **ECACL** 通过 **类级对齐 + 数据增强
