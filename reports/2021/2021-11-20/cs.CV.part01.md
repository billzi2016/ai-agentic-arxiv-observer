# 2021-11-20 · cs.CV · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑20 cs.CV 当日研究动态报告  

## 一、整体概览  

本轮 cs.CV 板块共收录 **23 篇** 论文，涵盖 **视觉 Transformer 稳健性、跨模态感知、实时视频分割、图像/形状编辑、三维姿态估计、点云压缩与增强、轻量化检测、以及特征/模型鲁棒性提升** 等热点方向。整体趋势可以概括为：

1. **提升模型鲁棒性与可解释性**：通过离散化表示、温度标度、对抗学习等手段，使 Vision Transformer、光流、姿态估计等在噪声、遮挡、对抗攻击等条件下保持性能。  
2. **跨模态融合的结构创新**：摄像头‑LiDAR、2D‑3D、图像‑3D 形状等多源信息的双向/对称融合网络不断出现，显著提升光流、场景流、6 DoF 位姿等任务的精度且参数更紧凑。  
3. **实时与轻量化**：针对边缘设备或实时交互，出现了 **极低参数的光流估计、视频分割、点云压缩、目标检测** 等方案，兼顾速度、功耗和精度。  
4. **可控图像/形状编辑**：从 **StylePart** 到 **PASTA‑GAN** 再到 **AdaReLU**，借助属性引导、局部 Patch 路由、可调激活函数等，实现对图像风格、结构、局部部件的直接编辑，且兼顾真实感与多样性。  
5. **自监督/弱监督学习的深化**：包括 **Teacher‑Student + Triplet**, **Unsupervised Domain Adaptation**, **Weakly‑Supervised Visual Warping**, **Temporal‑MPI** 等，利用未标记数据或少量标签提升模型泛化。  

下面按照上述主题对每篇论文的核心贡献、方法亮点、实验设置与应用前景进行逐一解析，并在每个主题下先概括共性，再指出个别差异。

---

## 二、热点方向与代表性工作  

### 1. Vision Transformer（ViT）鲁棒性研究  
| 论文 | 关键贡献 | 方法亮点 | 实验与结果 |
|------|----------|----------|------------|
| **[1] Discrete Representations Strengthen Vision Transformer Robustness** | 通过在 ViT 输入层引入 **向量量化（Vector‑Quantized）** 产生的离散 token，提升对局部纹理噪声的免疫力，促使模型学习全局形状信息。 | - 离散 token 对小扰动不敏感；<br>- 与原始连续像素 token 组合使用；<br>- 只改动输入层，保持原有 ViT 架构与 ImageNet 精度。 | 在 **7 大 ImageNet 鲁棒性基准** 上提升 **最高 12%**，且在原始 ImageNet 分类上不降性能。 |
| **[21] Are Vision Transformers Robust to Patch Perturbations?** | 系统评估 ViT 对 **自然腐蚀 patch** 与 **对抗性 patch** 的鲁棒性，发现自然噪声下 ViT 更稳，而对抗攻击更易被注意力机制误导。 | - 对比 CNN 与多种 ViT 变体；<br>- 分析注意力权重的变化；<br>- 提出 **温度标度（temperature scaling）** 方案抑制对抗 patch 的影响。 | 通过温度标度，显著提升对抗 patch 下的准确率；对自然噪声的鲁棒性已有天然优势。 |

**共性**：两篇都围绕 **ViT 对输入扰动的敏感性**，分别从 **离散化输入** 与 **后处理注意力** 两个层面提供解决方案。  
**差异**：第一篇侧重 **结构改动**（离散 token），兼具提升鲁棒性与保持精度；第二篇侧重 **分析驱动的防御**（温度标度），更像是一种 **后处理** 手段。两者可结合：先使用离散 token 减少纹理依赖，再对注意力进行温度调节，进一步提升安全性。

---

### 2. 跨模态（Camera‑LiDAR、2D‑3D）融合与 6 DoF 位姿估计  

| 论文 | 任务 | 关键创新 | 实验平台 |
|------|------|----------|----------|
| **[2] CamLiFlow** | 同时估计 **光流 (optical flow)** 与 **场景流 (scene flow)** | - 双分支 (2D 图像 + 3D 点云)；<br>- 多层 **双向连接**；<br>- **对称可学习算子** 融合稠密图像特征与稀疏点特征。 | 在 **KITTI Scene Flow** 基准上 **以 1/7 参数** 获得第一名。 |
| **[4] ACR‑Pose** | **类别级 6D 位姿** 重建 | - **Adversarial Canonical Representation Reconstruction**：重构 canonical 3D 表征；<br>- **Pose‑Irrelevant Module (PIM)** 消除旋转/平移影响；<br>- **Relational Reconstruction Module (RRM)** 融合多模态关系信息；<br>- 对抗训练提升生成表征真实性。 | 在 **NOCS‑CAMERA / NOCS‑REAL** 上实现 SOTA。 |
| **[22] VideoPose** | 从 **视频序列** 估计 **6D 目标位姿** | - 采用 **预训练 2D 检测器** + **循环神经网络 (RNN)** 跨帧特征聚合；<br>- 完全基于 **CNN+RNN** 的端到端框架，速度 **30 fps**。 | **YCB‑Video** 数据集上性能与 SOTA 持平但更快。 |

**共性**：三篇均聚焦 **多源信息（2D 图像、3D 点云、时间序列）** 的 **高效融合**，通过 **特征对齐** 或 **对抗学习** 提升姿态/流场估计的精度。  
**差异**：
- **CamLiFlow** 强调 **对称双向融合** 与 **轻量化**（参数最小化），适用于 **实时自动驾驶** 场景。  
- **ACR‑Pose** 通过 **canonical 重建 + 对抗约束** 解决 **类别级位姿** 的 **姿态不变性**，更关注 **结构化 3D 表征** 的质量。  
- **VideoPose** 则侧重 **时序信息**，使用 **RNN** 把视频连续性转化为位姿推断的增益，适用于 **机器人抓取、AR**。

---

### 3. 实时/轻量化视频对象分割（VOS）  

| 论文 | 模块划分 | 关键技术 | 结果 |
|------|----------|----------|------|
| **[5] FAMINet** | **F**eature extraction, **A**ppearance, **M**otion, **I**ntegration | - 超轻量 **光流网络**（参数极少），采用 **Relaxed Steepest Descent** 在线快速优化；<br>- 结合外观网络的初始分割与运动网络的光流进行细化。 | 在 **DAVIS / YouTube‑VOS** 上超越多数 SOTA，同时保持 **实时**（具体帧率未给但描述为“good trade‑off”）。 |
| **[16] FlowVOS** | **视觉 warping** + weak supervision | - **前景‑目标 warp**：仅对前景 mask 学习光流；<br>- 两个 **弱监督 loss** （无额外光流标签）；<br>- 可直接插入任何分割网络提升细节与时序一致性。 | 在 **DAVIS‑17 / YouTube‑VOS** 上超越多数 **offline** 方法，且运行快于多数 **online** 方案。 |

**共性**：两篇均把 **光流** 视为 **细化工具**，但 **FAMINet** 更强调 **参数极简** 与 **在线优化**；**FlowVOS** 强调 **弱监督学习** 与 **前景‑专注 warp**，避免全局光流的计算成本。两者都展示了 **实时分割** 的可行路径。

---

### 4. 图像/形状编辑与可控生成  

| 论文 | 任务 | 方法核心 | 创新点 |
|------|------|----------|--------|
| **[3] StylePart** | 基于 **图像** 的 **部件**（例如椅背、杯柄） **形状操控** | - **形状一致的潜在映射**：图像 latent ↔ 3D shape 属性 latent；<br>- **前向映射** → 3D 属性；**后向映射** → 图像 latent。 | 第一次在 **图像‑3D 双向潜空间** 中实现 **部件级可编辑**。 |
| **[7] PASTA‑GAN** | **无配对** 虚拟试衣 | - **Patch‑routed 解耦模块**：将服装分割成归一化 patch，去除空间信息后再根据目标姿态重建；<br>- **空间自适应残差块** 细化纹理细节。 | 在 **无监督** 条件下保持 **纹理完整** 与 **姿态一致**。 |
| **[8] Delving into Rectifiers in Style‑Based Image Translation** | **风格控制** 的图像翻译 | - **AdaReLU**：激活函数的斜率随目标风格自适应；<br>- **结构自适应函数**（StruConv）根据 **AdaIN** 的均值/方差挑选激活区域。 | 通过 **激活函数** 而非网络结构实现 **风格引导**，显著提升 **输出多样性**。 |
| **[11] AGA‑GAN** | **面部超分辨率 (Face Hallucination)** | - **属性引导注意力 (AGA)** 模块定位关键面部特征；<br>- **U‑Net** 细化高层特征；<br>- 判别器利用 **属性信息** 强化真实感。 | 在 **属性缺失** 情况下仍表现鲁棒。 |
| **[18] Identity‑Preserving Pose‑Robust Face Hallucination** | **高分辨率人脸恢复** | - **人脸子空间先验**：强制重建落在训练人脸子空间；<br>- **3D 字典对齐** 处理非受控姿态。 | 在 **身份保持** 与 **姿态鲁棒** 方面显著超越现有 SOTA。 |

**共性**：这些工作均围绕 **可控、细粒度的图像/形状编辑**，通过 **潜在空间映射、Patch 路由、激活函数调节、属性注意力** 等手段实现 **“从局部到全局”** 的编辑能力。  
**差异**：  
- **StylePart** 将 **图像↔3D** 双向映射作为桥梁，凸显 **几何一致性**。  
- **PASTA‑GAN** 通过 **Patch 歧义消除** 实现 **无配对** 试衣，侧重 **纹理保真**。  
- **AdaReLU** 与 **StruConv** 侧重 **网络激活层面的风格调控**，与传统的 **AdaIN** 形成互补。  
- **AGA‑GAN** 与 **Identity‑Preserving** 则专注 **面部特征保真**，前者利用 **属性驱动注意力**，后者采用 **子空间约束** 与 **3D 对齐**，两者分别从 **属性信息** 与 **几何子空间** 两个方向提升面部细节。

---

### 5. 语义/特征层面的鲁棒与自监督提升  

| 论文 | 任务 | 方法概述 |
|------|------|----------|
| **[9] Teacher‑Student Training and Triplet Loss to Reduce the Effect of Drastic Face Occlusion** | 在 **VR 头显** 与 **口罩** 场景下的 **表情、性别、年龄** 识别 | - **教师‑学生蒸馏**（全模型）与 **基于 Triplet 的蒸馏**（新颖）；<br>- 在 **遮挡** 条件下显著提升 3 种网络 (VGG‑f / VGG‑face / ResNet‑50) 的准确率。 |
| **[12] Unsupervised Domain Adaptation for RF‑based Gesture Recognition** | **RF** 手势识别跨环境适配 | - **伪标签 + 一致性正则**；<br>- **Confidence Constraint Loss** 强化伪标签可靠性；<br>- **Cross‑Match Loss** 融合两大模块；<br>- 结合 **RF‑特征增广**（针对 WiFi 与 mmWave）提升鲁棒性。 |
| **[15] Extracting Deformation‑Aware Local Features by Learning to Deform (DEAL)** | **非刚性物体** 匹配的局部特征 | - 极坐标采样 + **Spatial Transformer** 扭曲实现旋转、尺度、形变不变性；<br>- 端到端训练使用 **等距非刚性变形** 生成的合成数据。 |
| **[13] Exploiting Multi‑Scale Fusion, Spatial Attention and Patch Interaction Techniques for Text‑Independent Writer Identification** | 手写作者识别 | - **多尺度特征融合**、**空间注意力**、**Patch‑CNN** 三重机制捕捉笔迹独特局部与全局信息。 |
| **[17] Sparse Tensor‑based Multiscale Representation for Point Cloud Geometry Compression** | 点云几何压缩 | - **SparseCNN** 只在 **Most‑Probable Positively‑Occupied Voxels (MP‑POV)** 上卷积；<br>- **SOPA**（占据概率估计）与 **SLNE**（局部嵌入）双管齐下；实现 **lossless / lossy** 双模式的 SOTA 压缩。 |
| **[19] Simulated LiDAR Repositioning: a novel point cloud data augmentation method** | LiDAR 数据增强 | - 根据几何约束选取 **二次扫描位置**；<br>- 通过 **投影** 估计对应点云，评估距离、遮挡、角分辨率对相似性的影响。 |
| **[20] Real‑time Human Detection Model for Edge Devices** | 边缘实时人体检测 | - 轻量 CNN 结构专为 **Raspberry Pi** 设计；<br>- 在多个基准数据集上实现 **尺寸小、帧率高、F‑score 可比** 的平衡。 |
| **[14] A photosensor employing data‑driven binning for ultrafast image recognition** | 超快速光学分类 | - 将 **像素 binning** 推到极限：全感光芯片单个 **superpixel**；<br>- 通过 **机器学习** 训练得到最优 binning 形状，实现 **ns 级** 分类且不失精度。 |

**共性**：这些工作均围绕 **鲁棒性提升**（遮挡、域迁移、非刚性形变）或 **高效编码/增强**（点云压缩、LiDAR 增强、边缘检测），采用 **对抗学习、蒸馏、伪标签、稀疏张量卷积** 等技术实现 **更少参数 / 更强适应**。  
**亮点**：  
- **[9]** 引入 **Triplet‑based 蒸馏**，在遮挡任务中首次证明可跨模型迁移。  
- **[12]** 通过 **Confidence Constraint** 与 **Cross‑Match** 两层次的统一损失，使 **RF 手势** 在新环境下实现 **2–4%** 提升。  
- **[15]** 使用 **Spatial Transformer** 让局部描述子在 **非刚性** 场景下仍保持判别力。  
- **[17]** 通过 **稀疏张量**
