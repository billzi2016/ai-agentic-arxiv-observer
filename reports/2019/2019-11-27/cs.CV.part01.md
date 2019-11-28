# 2019-11-27 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑11‑27 计算机视觉（cs.CV）当日研究动态报告**  
（共计 42 篇论文，涵盖模型轻量化、生成式视觉、3D 感知、跨域适应、弱监督/自监督、可解释性与鲁棒性、多任务与跨模态学习等多个热点方向）

---

## 一、整体概览

| 主题 | 代表论文（序号） | 关键技术关键词 |
|------|------------------|----------------|
| **模型轻量化与高效网络** | 3‑GhostNet、5‑CSPNet、26‑Orthogonal CNN、19‑Residual Bi‑Fusion FPN、39‑Soft Anchor‑Point Detector | Ghost module、Cross‑Stage Partial、正交卷积、双向特征金字塔、软锚点 |
| **生成式模型与图像合成** | 2‑AttentionGAN、8‑LucidDream、21‑SpoC、33‑Masked Spatial‑Channel Attention (MSCA)、41‑DoveNet | 注意力引导 GAN、Temporal‑Consistent DeepDream、相机指纹欺骗、跨场景跨模态注意力、域验证判别器 |
| **3D 感知与几何重建** | 4‑Shape* / Shape#、13‑UCS‑Net、30‑Multi‑View Matching for 6D pose、31‑Transparent‑Container shape、27‑PointRGCN、35‑PointPWC‑Net | SOS 证明、适应性薄体积、6‑DoF 位姿匹配、生成式透明容器建模、图卷积细化、层级场景流 |
| **跨域/领域适应** | 10‑CCDA、16‑DADA、17‑Locality‑Aware Appearance Metric、18‑Frequency‑Domain Interpretation、40‑Object‑Detection Upper‑Bound分析 | 类别条件判别、互抑式对抗、局部外观度量、频域滤波、误差来源定量 |
| **弱监督、弱标签与自监督** | 9‑AdapNet、15‑Weighted Text‑Field Combination、24‑Weakly‑Supervised Object Detection、36‑Predict & Cluster、38‑Weakly‑Labeled Patch Classification、28‑Action‑Recognition Survey | 可适应分解、加权帧融合、端到端 MIL + 回归、无标签骨架聚类、弱标签病理切片 |
| **注意力与鲁棒性** | 7‑Attention‑Mask for Adversarial Robustness、22‑Decision Propagation Networks、23‑AdaSample、34‑Multimodal Attention for VLN、29‑PanDA | 前景遮罩、决策传播、硬正样本自适应、跨模态注意力、像素级增强 |
| **多任务与跨模态学习** | 6‑SAMNet、37‑AdaShare、34‑PTA, 30‑Multi‑View Matching, 32‑MediaEval Emotional Impact | 递归推理网络、可学习共享策略、全 Transformer 融合、姿态‑视觉对应、情感预测 |
| **应用驱动的专门任务** | 11‑HBAN、12‑Facial Reflectance, 25‑Document Structure, 42‑Eye‑Blink Survey、41‑DoveNet、29‑PanDA | 头部‑身体对齐、光照模型+3DMM、层次语义分割、眨眼检测、图像调和、全景增强 |

---

## 二、热点方向深入解析

### 1. 轻量化网络与高效推理
- **GhostNet (3)** 提出了 **Ghost Module**：从少量“内在”特征通过线性、低成本变换生成大量“幽灵”特征，实现比 MobileNetV3 更高的 top‑1（75.7%）但计算量相当。模块可直接替换传统卷积层，展示了 **特征冗余利用** 的新思路。
- **CSPNet (5)** 通过 **Cross‑Stage Partial** 结构在每个阶段融合前后特征，削减约 20% FLOPs 且在 ImageNet 与 COCO 上保持或提升精度，说明 **梯度信息去重** 对提升计算效率有效。
- **Orthogonal CNN (26)** 采用 **双块 Toeplitz** 表示实现卷积正交化，不增参量、几乎无额外计算，却在分类、图像修复等任务上提升 **训练稳定性、特征多样性**，验证了正交约束在提升泛化上的潜力。
- **Residual Bi‑Fusion FPN (19)** 在特征金字塔中加入 **双向（自上而下 + 自下而上）残差融合**，显著提升小目标检测，且层数增长不导致位置信息衰减，为 **多尺度特征交互** 提供了新范式。
- **Soft Anchor‑Point Detector (39)** 通过 **软权重锚点 + 软金字塔选择**，在保持单阶段检测速度的前提下实现 COCO AP 47.4%，展示了 **软化训练策略** 在 anchor‑free 检测中的优势。

**趋势**：从“更少卷积” → “梯度信息分离” → “正交约束” → “双向特征金字塔”，轻量化研究正向 **结构层次化分解 + 软约束** 方向聚拢，兼顾 **硬件友好** 与 **精度提升**。

---

### 2. 生成式视觉与图像合成
- **AttentionGAN (2)** 在 **无配对图像翻译** 中引入 **注意力生成掩码** 与 **注意力判别器**，实现前景保留、背景最小修改，显著提升生成质量（代码已开源）。
- **LucidDream (8)** 为 **DeepDream** 增加 **类目标控制** 与 **时间一致性 loss**，有效抑制视频帧间闪烁，实现艺术化视频的 **可控、平滑** 效果。
- **SpoC (21)** 通过 **GAN** 将指定相机指纹注入合成图像，成功欺骗多种相机取证模型，证明 **伪造指纹** 的可行性，提示取证需防御对抗式指纹注入。
- **Masked Spatial‑Channel Attention (33)** 解决 **跨场景、语义不对齐** 的示例引导合成问题，利用 **MSCA** 跨注意力捕获对应关系，并通过 **patch‑based self‑supervision** 学习，显著胜过传统方法。
- **DoveNet (41)** 引入 **Domain Verification Discriminator**，把前景“翻译”到背景的同一域，实现图像调和的 **端到端** 训练，配套提供四子数据集（HCOCO、HAdobe5k、HFlickr、Hday2night）。

**趋势**：从 **全局像素匹配** 向 **局部注意力掩码**、**跨域判别**、**时序一致性** 迁移，生成式模型正逐步融合 **可解释的注意力机制** 与 **对抗防御**，并向 **高分辨率、跨场景** 方向发展。

---

### 3. 3D 几何感知与姿态估计
- **Shape* / Shape# (4)** 首次将 **SOS（Sum‑of‑Squares）** 低阶松弛证实可**全局最优**求解 3D‑2D 形状恢复问题，并通过 **TLS + Graduated Non‑Convexity** 抗噪，能够容忍 70% 外点。
- **UCS‑Net (13)** 提出 **Adaptive Thin Volumes (ATV)**：基于前一层深度预测的不确定性动态分配每平面深度范围，仅用少量平面即可实现 **细粒度、层次化** 深度细化，显著提升多视图立体重建精度。
- **6D Pose Matching (30)** 与 **Multi‑View Matching Net** 将 **单张 RGB** 与 **渲染图像** 对齐，实现 6‑DoF 位姿的 **检测‑跟踪‑细化**（可与检测/分割前置）。
- **Transparent Container Shape (31)** 采用 **双摄像头、圆形对称假设 + 稀疏环采样 + 语义分割掩码**，在仅 RGB 的情况下超越基于深度的方案，展示 **透明物体建模** 的可行性。
- **PointRGCN (27)** 将 **残差图卷积 (R‑GCN, C‑GCN)** 融入 **两阶段 LiDAR 3D 检测**，实现对提议的 **上下文共享** 与 **细化**，在 BEV 检测上达到优秀成绩。
- **PointPWC‑Net (35)** 首创 **Cost Volume 离散化至点云** 并使用 **PointConv** 进行卷积，使用 **粗到细** 结构实现 **大位移场景流**，在 FlyingThings3D 和 KITTI 上显著领先。

**趋势**：从 **静态 2D‑3D 对齐** → **不确定性自适应体积** → **图卷积上下文共享** → **点云专属 cost volume**，3D 感知正向 **自适应采样 + 图结构 + 端到端不确定性估计** 融合，解决 **稀疏、透明、实时** 场景。

---

### 4. 跨域/领域适应与鲁棒性
- **CCDA (10)** 在 **语义分割** 中加入 **类条件多尺度判别器 + 类条件损失**，解决低频类被压制的问题，实验表明与最先进方法相当。
- **DADA (16)** 通过 **集成类别与域判别器** 实现 **互抑式对抗目标**，理论上保证 **联合分布对齐**，并推广至 **partial / open set** 场景，实现三种设置的 SOTA。
- **Locality‑Aware Appearance Metric (17)** 为 **MTMCT** 设计 **局部内外相机匹配度量**，利用 **局部采样** 替代全局 re‑ID 特征，显著提升 DukeMTMC 与 CityFlow。
- **Frequency‑Domain Interpretation (18)** 通过 **控制训练时的频率过滤比例** 探索 CNN 对 **高/低频特征** 的依赖，证明 **增加高频比例** 能提升对常见 corruptions 的鲁棒性，并提出 **可学习的频率调制**。
- **Attention‑Mask for Adversarial Robustness (7)** 用 **前景注意力掩码** 去除背景信息，在 GTSRB 与 MS‑COCO 上对对抗训练的分类器提升 20%+ 的鲁棒性。

**趋势**：领域适应从 **全局分布匹配** 向 **类条件、局部、频域、注意力遮罩** 等 **细粒度约束** 迁移，强调 **对抗鲁棒性** 与 **跨域一致性** 同时优化。

---

### 5. 弱监督、弱标签与自监督学习
- **AdapNet (9)** 通过 **双向点过程 + 适应性分解** 将 **trimmed → untrimmed 视频** 的知识安全迁移，分离 **domain‑adaptable** 与 **domain‑specific** 特征，实现 THUMOS14 与 ActivityNet1.3 上的显著提升。
- **Weighted Text‑Field Combination (15)** 针对 **移动端视频流文字识别**，提出 **加权融合** 与 **帧级权重准则**，实验表明能提升噪声场景下的识别质量。
- **Weakly‑Supervised Object Detection (24)** 将 **MIL** 与 **Bounding‑Box Regression** 融为 **单一端到端网络**，并加入 **Guided Attention** 让分类梯度自动捕获位置提示，取得 SOTA。
- **Predict & Cluster (36)** 完全 **无标签** 的 **骨架动作** 聚类框架，利用 **预测‑解码** 训练的编码器自动形成可区分的特征空间，在跨视角、2D/3D 骨架上超过已有无监督与半监督基准。
- **Weakly‑Labeled Patch Classification in Digital Pathology (38)** 通过 **弱标签（非医学专家）** 学习可迁移特征，仅使用 **十分之一** 的标注数据即可在 CRC 与 PCam 上获得竞争力表现。

**趋势**：弱监督方法正从 **单一任务的 MIL** 发展到 **跨域适应分解、序列预测驱动特征学习、加权帧融合**，强调 **利用结构化先验（点过程、骨架）** 与 **最小标注成本**。

---

### 6. 可解释性、注意力与训练策略创新
- **Decision Propagation Networks (22)** 在 **早期层** 生成
