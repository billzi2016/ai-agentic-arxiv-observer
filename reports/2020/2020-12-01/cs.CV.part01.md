# 2020-12-01 · cs.CV · Part 1/1

> 论文数：59 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑12‑01 cs.CV 每日研究动态报告**  
（共 59 篇论文，全文摘要已在下面列出，报告仅依据摘要内容撰写，未进行任何推断或增添信息）

---

## Ⅰ. 当日热点方向概览  

| 大类 | 代表性主题 | 关键技术/模型 | 主要实验/数据集 |
|------|------------|----------------|-----------------|
| **三维感知与几何建模** | 点云骨架、点云分割、深度/去模糊、相对姿态、全景拼接、场景流、网格细化 | Point2Skeleton、RaP‑Net、Dual‑Pixel‑based DDDNet、RA​FT‑3D、Facetwise Mesh Refinement、DiffusionNet、Displacement‑Invariant Cost | 2D‑3D‑S、MPI‑SIntel、KITTI、FlyingThings3D、Sun360、SceneFlow、Middlebury |
| **视频理解、压缩与传输** | 高效视频分类、运动捕捉、低码率视频会议、视频问答、运动预测 | VoV3D、DeFMO、低码率视频‑Chat、Ultra‑low‑bitrate Conferencing、Just‑Ask、MOJO、DCS‑Video Coding | Something‑Something、Kinetics‑400、HEVC、HowToVQA69M、AMASS |
| **弱/自监督学习 & 领域适应** | 无监督部件发现、弱标签分割、Sim2Real、跨模态翻译、半监督聚类、标签分布解耦 | UPFlow、Unsupervised Part Discovery、Sim2Real (twin VAE)、LETIT、LADE、Multi‑level Knowledge Distillation、Self‑Supervised Clustering | KITTI、MPI‑SIntel、2D‑3D‑S、COCO、ImageNet、CIFAR‑100‑LT、Places‑LT |
| **公平性、隐私与安全** | 公平图像翻译、指纹伪造、对抗攻击与防御、伪造图像检测 | FairFaceGAN、CycleGAN‑no‑checkerboard、One‑Pixel Attack, Compositional Defense, Robustness Across Representation Spaces | CelebA、TUPAC16、GTSRB、MS‑COCO、CrowdHuman |
| **高效网络结构 & 新型算子** | 动态特征金字塔、快速特征检测、哈希、轻量化 Transformer、全景检测无 NMS | DyFPN、FFD、Fast Class‑wise Updating (FCOH)、Pre‑trained Image Processing Transformer (IPT)、Confluence (NMS 替代) | MS‑COCO、ImageNet、COCO、Kitti |
| **新数据集与评测** | 3‑D 打印丝径传感、室内定位、书籍章节、鼠标姿态、指纹、手语、情感等 | Open‑Source 3‑D Filament Diameter Sensor、OpenLORIS‑Location、HORAE、GM‑SCENet、RA​FT‑3D、MaX‑DeepLab | 多个自建或公开数据集 |

---

## Ⅱ. 细分方向及代表性工作  

### 1️⃣ 三维感知与几何建模  

#### 1.1 点云骨架与分割  
- **Point2Skeleton**（第 3 篇）提出一种 **无监督** 的骨架学习框架，利用 **中轴变换（MAT）** 的几何洞察，从点云直接预测骨架点并推断连通性，生成骨架网格。实验表明在 **表面重建** 与 **分割** 两个下游任务上均优于现有方法。  
- **SRG‑Net**（第 25 篇）针对 **兵马俑点云** 提出 **seed‑region‑growing + CNN** 的两阶段管线，实现了 **无监督分割** 与 **有监督细化**，在 **ShapeNet** 与实际文物数据上取得领先精度。  

#### 1.2 深度/去模糊 & 双像素  
- **DD​DNet**（第 11 篇）分析 **双像素（Dual‑Pixel）** 成像模型，提出 **reblur loss** 来约束深度估计，并设计 **DP‑image simulator** 生成训练数据，实验证明在 **synthetic/real DP** 数据上与最先进方法竞争。  

#### 1.3 相对姿态与全景拼接（利用重力先验）  
- **Globally Optimal Relative Pose Estimation with Gravity Prior**（第 29 篇）利用 IMU 提供的 **重力向量** 固定相机 **y 轴**，把 6‑DOF 相对姿态约束到 **1‑DOF**，并通过 **二次多项式求根** 获得全局最优解，实验覆盖 **≈5 万对图像**。  
- **Minimal Solutions for Panoramic Stitching Given Gravity Prior**（第 30 篇）在相同前提下，推出四种 **焦距/径向畸变** 配置的 **极小求解器**，在 **Sun360** 与自建 500k 对图像上显著提升精度与速度。  

#### 1.4 场景流与 Mesh Refinement  
- **RAFT‑3D**（第 47 篇）在 **RAFT** 光流框架上引入 **刚体运动嵌入（rigid‑motion embeddings）** 与 **Dense‑SE3** 层，实现 **像素级 SE3** 预测。相较于旧方法在 **FlyingThings3D** 上从 34.3% 提升至 83.7% 准确率。  
- **Facetwise Mesh Refinement**（第 35 篇）在传统 **Delaunay‑based 多视图重建** 基础上，针对每个面 **选择最优相机对** 进行细化，避免全局使用所有相机对导致的噪声累积。  

#### 1.5 其他三维相关  
- **Open Source 3‑D Filament Diameter Sensor**（第 1 篇）提供一种 **模块化光学直径测量系统**，对 **ABS / PLA** 以及不同颜色的再生丝进行 **全长历史记录** 与 **缺陷标记**，为分布式回收与复合材料制造提供硬件基础。  
- **A Unified Structure for Efficient RGB and RGB‑D Salient Object Detection**（第 26 篇）设计 **CRACE** 跨模态注意力模块，统一 **RGB** 与 **RGB‑D** 突显目标检测网络，仅用单一 **FPN‑like** 架构即可在众多基准上超越专门模型。  

---

### 2️⃣ 视频理解、压缩与传输  

#### 2️⃣1 高效时序建模  
- **VoV3D**（第 14 篇）提出 **Temporal‑OSA**（多尺度时间聚合） + **Depthwise (2+1)D** 分解卷积，实现 **6× 参数、16× 计算** 的轻量化 3D 网络。 **VoV3D‑L** 在 **Something‑Something** 与 **Kinetics‑400** 上均超过最先进时序模型。  

#### 2️⃣2 运动捕捉与去模糊  
- **DeFMO**（第 38 篇）针对 **高速运动物体的模糊**，在单帧+背景估计下生成 **多子帧**（类似高速摄像），通过 **自监督损失** 与 **生成式潜空间** 学习，显著优于前沿去模糊方法。  

#### 2️⃣3 低码率视频通信  
- **Low Bandwidth Video‑Chat Compression**（第 17 篇）在发送端只传输 **面部关键点**，接收端使用 **First‑Order Animation** + **SPADE** 进行 **实时（iPhone 8 CPU）** 重建，码率降至 **几 kbps**，比现有方案低一个数量级。  
- **Ultra‑low bitrate video conferencing**（第 19 篇）通过 **关键点位移** 编码运动信息，以 **端到端** 方式训练网络，实验显示相同视觉质量下 **比 HEVC 节省 >80%** 码率。  

#### 2️⃣4 视频问答与高亮剪辑  
- **Just Ask**（第 27 篇）利用 **自动跨模态监督**：用 **question‑generation transformer** 从 **视频旁白** 合成 69 M Q‑A 对（HowToVQA69M），并通过 **对比学习** 训练 **video‑question transformer** 与 **answer transformer**，在 **MSRVTT‑QA、MSVD‑QA、ActivityNet‑QA** 上均刷新记录。  
- **A New Action Recognition Framework for Video Highlights Summarization in Sporting Events**（第 7 篇）结合 **YOLO‑v3** 与 **OpenPose** 的三层预测，在少量运动视频上实现 **高精度** 的赛事精彩片段自动剪辑。  

---

### 3️⃣ 弱/自监督学习、领域适应与标签分布  

| 方法 | 主要创新 | 训练/测试数据 | 关键指标 |
|------|----------|---------------|----------|
| **UPFlow**（第 2） | **自导向上采样模块** + **金字塔蒸馏损失** → 解决双线性上采样模糊 | MPI‑SIntel、KITTI‑2012/2015 | KITTI‑2012 **EPE=1.4**，KITTI‑2015 **F1=9.38%** |
| **Unsupervised Part Discovery**（第 13） | 基于 **特征对齐** 的类内姿势统一，利用 **平均对齐特征图** 生成伪标签 | VehiclePart、其他数据集 | **mAP 37.8**，比前作高 4.2 |
| **Sim2Real for Self‑Supervised Monocular Depth and Segmentation**（第 5） | **Twin VAE + 共享潜空间 + 辅助解码器**，仅在仿真域使用配对标注 | 模拟数据（合成） | 与监督网络对比，展示跨域迁移能力 |
| **3D Guided Weakly Supervised Semantic Segmentation**（第 6） | 使用 **稀疏 2D 边框 + 3D 点云** 生成 **像素级伪标签**，递归细化 | 2D‑3D‑S（手标框） | 在仅少量框标记的情况下仍能得到高质量分割 |
| **LADE (Label distribution DisEntangling)**（第 16） | 通过 **Donsker‑Varadhan 上界** 推导 **标签分布分离 loss**，在 **训练阶段** 解耦源标签分布与预测 | CIFAR‑100‑LT、Places‑LT、ImageNet‑LT、iNaturalist‑2018 | 在各种 **目标标签偏移** 下均为 SOTA |
| **Boosting the Performance of Semi‑Supervised Learning with Unsupervised Clustering**（第 32） | **交替训练**：分类任务 + **同一网络的聚类任务**（无标签） + **图像旋转** 预训练 | CIFAR‑10、SVHN | **92.6%**（CIFAR‑10）/ **96.9%**（SVHN）仅 4 标注/类 |
| **Three‑Stage Self‑Training for Semi‑Supervised Semantic Segmentation**（第 53） | **粗伪掩码 → 统计信息降低不确定性 → 多任务一致性** 的三阶段自训练框架 | 多个语义分割基准 | 超越现有半监督分割方法，达到 SOTA |

> **趋势**：大量工作把 **几何/3D 信息**、**跨模态对齐** 以及 **自监督聚类** 融入弱标注场景，显示“**少标注‑多模态‑自监督**” 正成为语义分割和光流等任务的核心方向。

---

### 4️⃣ 公平性、隐私与安全  

| 研究 | 目标 | 关键技术 | 实验/数据 |
|------|------|----------|-----------|
| **FairFaceGAN**（第 9） | 在 **人脸属性编辑** 中防止 **受保护属性**（性别、年龄、种族）被意外改变 | **双潜变量**（目标属性 vs 受保护属性）+ **FPAD (Frechet Protected Attribute Distance)** | CelebA，展示比现有翻译模型更高公平性 |
| **CycleGAN without checkerboard artifacts**（第 10） | 消除 **GAN 生成伪造图像检测** 常利用的 **checkerboard** 伪迹 | 改进的 **CycleGAN** 生成无网格伪迹图像 | 用于对抗现有伪造检测方法的 **counter‑forensics** |
| **One‑Pixel Attack**（第 33） | 演示 **单像素对抗** 在 **癌症组织检测**（TUPAC16）中的毁灭性影响 | **差分进化** 优化一像素 | 攻击成功即可逆转自动诊断结果 |
| **Com
