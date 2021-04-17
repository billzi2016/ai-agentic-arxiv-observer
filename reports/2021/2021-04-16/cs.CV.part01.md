# 2021-04-16 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑04‑16 计算机视觉（cs.CV）每日研究动态报告  

**报告结构**  
1️⃣ **热点方向概览**  
2️⃣ **代表性工作细分**（按照主题聚类，先给出共性总结，再逐篇阐述亮点）  
3️⃣ **值得关注的技术趋势**  
4️⃣ **跨领域应用与数据资源**  

> 本报告全部依据论文摘要撰写，未对未出现的信息进行推测；所有专有名词、模型名、数据集名均保留原文英文形式，便于检索。  

---

## 1️⃣ 热点方向概览

| 主题 | 涉及篇数 | 核心技术关键词 |
|------|----------|----------------|
| **少样本 / 自监督学习** | 1, 7, 25, 47 | Pareto 多目标优化、Polynomial NN、Grassmann 迭代 LDA、Few‑shot 回归 |
| **3D 点云、网格、体数据处理** | 2, 12, 13, 15, 18, 27, 41, 45 | 超点云半监督、OmniFlow 数据集、Res‑UNet、稀疏视角重建、Piecewise Transformation Fields、全身 Avatar |
| **实时分割与恶劣天气** | 3, 26, 40 | 轻量化 DRSNet、空间‑通道注意力、雨滴特征、口罩下表情识别 |
| **跨模态检索 & 视觉问答** | 5, 16, 24, 35 | Ego‑Exo 迁移、Self‑supervised Transformer、Cross‑modal 对齐、Generalized Distillation |
| **视频理解 / 在线动作检测** | 9, 20, 30, 31, 32, 34, 36, 42 | NMN、未来预测循环一致、时空变形图、语义抠图、音频驱动 3D 表情、轨迹预测 |
| **弱监督 / 无监督学习** | 8, 21, 28, 44 | 综述、噪声感知训练、Shadow‑Mapping 因果发现、Temporal Cycle Confusion |
| **解释性、可信度、模型不确定性** | 10, 29, 37, 38, 46 | 人类感知原则、Epistemic 不确定性、几何‑Guided 不确定性、稀疏卷积、算术分布网络 |
| **农业／医学等专用应用** | 4, 6, 11, 14, 19, 33, 34, 43, 49 | WSI 检索、植物旱情时序分析、叶面积指数、遮挡跟踪、牛姿态、点云服装、车牌 OCR、欺骗检测、压缩感知 |
| **轻量化/边缘部署** | 22, 23, 38, 39, 40 | 文本本地化+脚本聚类、截图布局、稀疏卷积、VVC 质量增强、口罩表情 |

> **整体趋势**：在 2021 年 4 月，**少样本+自监督**、**跨模态检索**、**轻量化实时模型** 以及 **可解释/不确定性** 仍是社区的主流热点；且**多视角稀疏重建**与**大规模合成数据集**（OmniFlow、SSPC‑Net 等）为数据瓶颈提供了新方案。

---

## 2️⃣ 代表性工作细分  

下面分别对每个热点方向的共性进行概括，随后列出每篇论文的核心贡献、方法细节、实验任务与主要数据集。  

### 2.1 少样本学习 与 自监督 / 多目标优化  

**共性**：所有工作都围绕 **“少标注数据 + 辅助学习”** 进行。传统少样本学习依赖单一线性权重混合（FSL + SSL），导致任务冲突；本文系列通过 **多目标优化（Pareto 前沿）**、**多项式视角** 或 **Grassmann 流形** 来 **显式建模任务权衡**，从而在保持主任务性能的同时提升鲁棒性。

| 编号 | 论文标题 | 方法核心 | 关键创新 | 数据集 / 实验 |
|------|----------|----------|----------|----------------|
| **[1]** | Pareto Self‑Supervised Training for Few‑Shot Learning | 将 Few‑Shot Auxiliary Learning 拆解为**受约束的多目标子问题**，搜索**首选 Pareto 区域** | ① 多偏好子问题分解 ② Preferred‑Pareto 探索策略 | 多个公开 few‑shot 基准（mini‑ImageNet 等），取得 SOTA |
| **[7]** | Augmenting Deep Classifiers with Polynomial Neural Networks | 把 **Residual / Non‑local** 等网络视作 **输入多项式**，统一归纳 | ① 多项式视角解释 **归纳偏置** ② 基于多项式的 **模型压缩** 与 **长尾数据** 增强 | ImageNet、AudioSet 等分类基准，显著提升少数据场景 |
| **[25]** | Grassmann Iterative Linear Discriminant Analysis with Proxy Matrix Optimization | 在 **Grassmann 流形** 上用 **Proxy Matrix Optimization**（自动微分 + SGD）求解 LDA | ① 流形上全局最优投影 ② 与传统流形优化对比更优 | 多类模式识别数据集，实验显示优于主流流形方法 |
| **[47]** | Learning To Count Everything | 把 **计数任务** 视为 **Few‑Shot 回归**，利用 **查询图 + 少量示例** 预测密度图 | ① 新的 **Few‑Shot 计数** 框架 ② 提供 147 类、6000+ 图像的 **Few‑Shot Counting 数据集** | 在该新数据集上超越现有检测/计数模型 |

> **技术趋势**：从单一任务加权到 **Pareto 前沿、流形优化、多项式统一框架**，体现了“**任务冲突显式建模**”的研究新方向。未来可能出现更通用的 **多任务自适应权重学习** 机制。

---

### 2.2 3D 点云／网格重建 与 稀疏视角

**共性**：针对 **稀疏标注 / 少视角** 的 3D 场景，提出 **超点云图、超图、分层 GCN、稀疏视角注意力融合** 等策略，实现 **高效特征聚合 + 结构保持**。同时，**合成数据集**（OmniFlow、SSPC‑Net）为模型训练提供大规模标注。

| 编号 | 论文标题 | 方法核心 | 关键创新 |
|------|----------|----------|----------|
| **[2]** | SSPC‑Net: Semi‑supervised Semantic 3D Point Cloud Segmentation Network | **超点（superpoint）图 + 动态标签传播** + **Coupled Attention** | 超点 dropout 动态挑选伪标签，半监督提升，在 3D 点云上显著超越已有半监督方法 |
| **[12]** | OmniFlow: Human Omnidirectional Optical Flow | **全景合成数据**（23 653 对）+ **前向/后向光流**，室内人类活动 | 为光流网络提供**全向、逼真**合成数据，促进稀疏标注学习 |
| **[13]** | Advanced Deep Networks for 3D Mitochondria Instance Segmentation | **Res‑UNet‑R/H** + **各向异性卷积块** + **多尺度训练 + 去噪前处理** | ISBI 2021 大赛 1st，展示在显微镜体数据上的极致性能 |
| **[15]** | Learning to Reconstruct 3D Non‑Cuboid Room Layout from a Single RGB Image | **CNN 检测平面 & 垂直线** → **几何推理 + 端到端优化** | 摒弃传统立方体假设，可重建任意纵向墙面布局 |
| **[18]** | Data‑Driven 3D Reconstruction of Dressed Humans From Sparse Views | **注意力融合层** + **空间一致隐式表示** + **多视点局部 3D 模式编码** | 少视角（2‑4）即可接近 MVS 效果，适用于动态场景 |
| **[27]** | Locally Aware Piecewise Transformation Fields for 3D Human Mesh Registration | **PTF（局部平移场）** + **多类占用网络** → **姿态初始化 → 最小二乘求解关节** | 用 ½ 参数量实现最先进的穿衣人体配准，对极端姿势尤佳 |
| **[41]** | StylePeople: A Generative Model of Full‑body Human Avatars | **参数化网格 + 神经纹理** + **多帧反向传播** → **生成式全身 Avatar** | 支持单/少图像快速创建，兼容衣物、发型等非网格特征 |
| **[45]** | Optimal Pose and Shape Estimation for Category‑level 3D Object Perception | **半正定松弛 + 闭式解** + **图论 outlier 剪枝** | 在 PASCAL3D+、ApolloScape 上实现 70%‑90% outlier 抗性，姿态精度新高 |

> **技术趋势**：  
- **超点/超图** 与 **注意力融合** 成为稀疏标签的主流解决方案。  
- **合成全向光流** 与 **稀疏视角隐式表示** 为训练大规模 3D 网络提供低成本数据。在 **人体 / 室内** 场景中，**姿态初始化** 与 **局部变换场** 成为破解高维姿态估计的关键。

---

### 2.3 实时分割与恶劣天气 / 口罩环境

**共性**：针对 **实时性** 与 **外部干扰**（雨滴、口罩、强光），论文通过 **轻量化模块设计 + 多尺度/注意力** 达到 **极低 FLOPs** 同时保持或提升 **前景准确率**。

| 编号 | 论文标题 | 方法核心 | 关键创新 |
|------|----------|----------|----------|
| **[3]** | A De‑raining semantic segmentation network for real‑time foreground segmentation | **MultiScaleSE Block**（多尺度空洞卷 + SE）+ **Asymmetric Skip**（上采样 + 1×1 卷） | 参数 0.54 M、0.20 GFLOPs，跑在 1 GFLOPs 以下，雨天前景分割 SOTA |
| **[26]** | Exploiting Global and Local Attentions for Heavy Rain Removal on Single Images | **三子网络**：全局 SCA‑U‑Net、残差 Inception、通道‑注意力 Inception → **注意力混合** | 同时去除雨滴与雾，在合成 & 真雨数据集上显著领先 |
| **[40]** | I Only Have Eyes for You: The Impact of Masks On Convolutional‑Based Facial Expression Recognition | 评估 **FaceChannel** 在口罩场景下的 **微调/迁移** 策略 + **特征可视化** | 揭示口罩导致的特征偏移，提供针对性微调建议 |
| **[38]** | High Performance Convolution Using Sparsity and Patterns for Inference in Deep CNNs | **CPO / CPS**：利用激活稀疏性做 **Sparse Matrix‑Vector** 卷积 | 在 CPU 上层层卷积加速 up to 63% 时间，压缩率最高 26×，对轻量化模型极友好 |

> **技术趋势**：**空间‑通道注意力 + 多尺度空洞** 成为雨天/口罩场景的标准模块；**稀疏卷积** 与 **极低 FLOPs** 网络（< 1 GFLOPs）让 **实时部署** 在移动端成为可能。

---

### 2.4 跨模态检索、视觉问答与知识增强

**共性**：大多数工作利用 **大规模外部数据**（第三人称视频、文本‑图像对、语言模型）进行 **预训练/蒸馏**，帮助 **细粒度的跨模态对齐** 和 **检索增强**。

| 编号 | 论文标题 | 方法核心 | 关键创新 |
|------|----------|----------|----------|
| **[5]** | Ego‑Exo: Transferring Visual Representations from Third‑person to First‑person Videos | **知识蒸馏**：在第三人称数据上发现 **潜在 egocentric 信号**，加入蒸馏损失 | 在 Charades‑Ego、EPIC‑Kitchens‑100 上取得 SOTA |
| **[16]** | Self‑supervised Video Retrieval Transformer Network | **自监督预训练 + Transformer** 聚合帧特征 → **Clip‑level 表征** | 在 FIVR‑200K、SVD 上兼顾 **准确性** 与 **存储/搜索效率** |
| **[24]** | Cross‑Modal Retrieval Augmentation for Multi‑Modal Classification | **图像‑标题对齐模型** → **检索增强的多模态 Transformer** 用于 VQA | 在 VQA 上提升显著，展示 **检索‑热插拔** 的实用价值 |
| **[35]** | TEACHTEXT: CrossModal Generalized Distillation for Text‑Video Retrieval | **Generalized Distillation**：多文本编码器提供 **增强监督**，并可 **在测试时削减模态** | 在多项视频检索基准上取得大幅提升，无额外推理成本 |
| **[9]** | VGNMN: Video‑grounded Neural Module Network to Video‑Grounded Language Tasks | **NMN** 框架扩展到 **视频‑语言**：先解析实体/动作，再实例化模块提取视觉线索 | 在 video‑
