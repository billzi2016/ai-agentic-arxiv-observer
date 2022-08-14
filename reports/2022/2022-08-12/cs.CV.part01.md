# 2022-08-12 · cs.CV · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑12 cs.CV 每日研究动态报告**  
（共计 30 篇论文，按主题归类并逐篇概述核心贡献）

---

## 一、热点方向概览

| 方向 | 关键技术关键词 | 代表性论文（篇号） |
|------|----------------|-------------------|
| **自监督 / 对比学习** | Contrastive Learning、Supervised Contrastive、Motion‑Sensitive CL、Patch‑Quilting GAN、Mask‑Image‑Modeling | 2、5、14、16、21、23、24 |
| **跨域与少样本语义分割** | Domain‑Invariant Prototypes、Mix‑up 边界、Class‑Specific Transfer、Few‑Shot Learning | 3、4、26 |
| **医学/生物图像分割** | 牙斑分割、核分割、IHC→H&E 翻译、细胞聚类 | 15、17、24 |
| **视频表征与行为分析** | Motion Sensitive CL、Skeleton‑GCN、Engagement Prediction、MTVG | 5、11、13、28 |
| **生成式视觉与风格迁移** | Fourier 分析、Style‑Spectroscope、OmniVoxel、CycleGAN、PRIF、Patch‑Quilting GAN | 8、9、16、20、27 |
| **目标检测 / OOD / 解释性** | 超监督对比、类排名、Weighting Game、YOLOv4、YOLOv5 | 2、12、23、25、6 |
| **姿态检索与几何匹配** | Contrastive Pose Retrieval、Occlusion Augmentation、PRIF | 14、9 |
| **人机交互 & 智慧物联网** | 表情识别+描述生成、智能垃圾桶、焦虑检测 | 6、22、29 |
| **传统视觉基础** | 边缘/角点/边界检测综述 | 30 |

> **整体趋势**：2022 年 8 月的 CV 研究继续围绕“**从大数据到小样本**”展开——自监督与对比学习被大量用于降低标注需求；跨域适配与少样本分割方法日趋“一体化”，常与 few‑shot 思想合并；在医学影像、视频理解等高价值任务上，**多模态融合**（视觉+光流、视觉+语言、视觉+生理信号）成为提升性能的关键手段。

---

## 二、代表性工作细读

### 1. 对比学习与自监督的多元化探索  

| 论文 | 方法亮点 | 任务/数据集 | 实验结果 |
|------|----------|------------|----------|
| **[2] Contrastive Learning for OOD in Object detection** | 将 **用户定义的类相似度排序** 融入 **Supervised Contrastive** 框架，探讨人类偏好对表征的影响。 | 目标检测 + OOD 检测（未给出具体数据集） | 与标准 Supervised Contrastive 相当，但在 OOD 检测上仍有局限，指出了人类 bias 可能提升类间区分度。 |
| **[5] Motion Sensitive Contrastive Learning (MSCL)** | 引入 **光流 (optical flow)** 到 **RGB**，提出 **Local Motion Contrastive Learning (LMCL)**、**Flow Rotation Augmentation (FRA)** 与 **Motion Differential Sampling (MDS)**。 | 视频分类（UCF101、Something‑Something v2）与视频检索 | UCF101 Top‑1 91.5 %，Something‑Something v2 Top‑1 50.3 %，检索 Recall 65.6 %，显著超越前沿。 |
| **[14] Category‑Level Pose Retrieval with Contrastive Features** | **对比损失 + 动态 margin** + **合成遮挡**，把姿态检索转化为 **检索‑匹配** 而非直接回归。 | PASCAL3D、OccludedPASCAL3D、KITTI3D | 在所有基准上刷新 SOTA，尤其在遮挡环境下表现突出。 |
| **[21] BEiT v2** | 使用 **Vector‑Quantized Visual Tokenizer**（通过 **知识蒸馏**）替代像素作为 MIM 重建目标，引入 **Patch Aggregation** 强化全局语义。 | ImageNet‑1K、ADE20K | Base‑size Top‑1 85.5 %（fine‑tune）/ 80.1 %（linear），Large‑size Top‑1 87.3 %，ADE20K mIoU 56.7 %。 |
| **[24] CCRL (Contrastive Cell Representation Learning)** | 对 **细胞图像** 进行 **Self‑Supervised Contrastive** 学习，随后聚类实现 **细胞自动识别**，无需大量标注。 | 两种组织切片的细胞数据集 | 在两套数据上均显著优于所有已有细胞聚类方法，尤其在类别数量较少时表现更佳。 |
| **[16] Scale‑free Patch‑Quilting GAN (PQ‑GAN)** | 首个 **尺度无关** 的生成式对抗攻击网络，可对任意分辨率图像生成 **真实感强**、**可迁移** 的对抗纹理；核心是 **Patch‑Quilting Generator**。 | ImageNet、CityScapes 攻击实验 | 在 9 种最先进攻击中均领先；对防御模型具有更强鲁棒性。 |

**共性**：均通过 **对比/自监督** 手段压缩标注需求，同时加入 **任务特化的增强**（光流、遮挡、尺度无关、视觉 Tokenizer），证明对比学习已从 **“学习好特征”** 进入 **“嵌入任务先验”** 阶段。

---

### 2. 跨域/少样本语义分割的“一体化框架”

| 论文 | 创新点 | 关键技术 | 评测数据 | 性能 |
|------|--------|----------|----------|------|
| **[3] Domain‑Invariant Prototypes** | 将 **域适配** 与 **Few‑Shot** 融合，利用 **少量目标域标注图像的类原型** 同时对源/目标像素进行分类。只需 **单阶段训练**，不依赖大规模未标注目标数据。 | 原型提取、原型驱动像素分类 | GTA5→Cityscapes、SYNTHIA→Cityscapes | 与 SOTA 接近，且训练成本大幅下降。 |
| **[4] Exploring High‑quality Target Domain Information (EHTDI)** | 两大模块：① **目标域边界 Mix‑up**（高置信度目标区域粘贴至源图），② **多层级对比损失**（像素‑级、原型‑级）。 | Mix‑up、Pixel‑Level & Prototype‑Level Contrastive | 同上 | 在 SYNTHIA→Cityscapes 达 **57.8 % / 64.6 %** mIoU（16/13 类），刷新纪录。 |
| **[26] Continual Unsupervised Domain Adaptation (CACE)** | 面向 **连续多目标域** 的 UDA，提出 **类条件 AdaIN**（两层），利用 **未过滤伪标签** 获得 **类特定统计量**。 | Class‑Specific AdaIN、轻量风格迁移 | 合成序列 + 实际多域序列 | 在视觉质量和 mIoU 上均显著优于传统 AdaIN / Fourier 方法。 |

**共性**：三篇均尝试 **“少量目标域标注 → 充分利用目标信息”**，采用 **原型/统计** 替代传统的大规模自训练或对抗训练，显著降低算力需求，且更易部署到实际行业（如自动驾驶、遥感）。  

---

### 3. 医学影像分割与细胞/组织分析

| 论文 | 任务 | 方法 | 数据集 | 结果 |
|------|------|------|--------|------|
| **[15] Image Translation Based Nuclei Segmentation** | IHC 图像的核分割 | **GAN** 将 IHC → H&E（保持核位置信息），再使用已有 H&E 核分割模型（Cellpose、HoVer‑Net） | 两个公开 IHC 数据集 | 超越直接迁移与 DeepLIIF 等基线，显著提升分割准确度。 |
| **[17] Semantic Decomposition Network (SDNet)** | 牙斑与牙齿分割（Stained Dental Plaque） | 双支路网络（分别学习牙齿、牙斑），加入 **Contrastive Constraint Module (CCM)** 与 **Structural Constraint Module (SCM)** | 新建公开数据集 **SDPSeg** | 在 SDPSeg 上刷新 SOTA；对模糊边界和形状多样性表现尤佳。 |
| **[24] CCRL**（已在对比学习部分出现） | 细胞聚类与识别（H&E 切片） | 对比自监督 + K‑means 聚类 | 两种组织切片 | 在同类任务中领先，可大幅降低标注成本。 |

**趋势**：医学影像从 **单一模型** 向 **跨模态+任务分解** 方向发展，尤其是 **图像合成（GAN）+预训练分割** 与 **任务分支+约束模块** 的组合，能够在 **标注稀缺** 的场景下取得可观提升。

---

### 4. 视频与动作理解的多模态对比学习

| 论文 | 场景 | 方法 | 数据集 | 关键指标 |
|------|------|------|--------|----------|
| **[5] MSCL** | 短时运动捕捉 | 光流+RGB 双模态对比 | UCF101、Something‑Something v2 | Top‑1 91.5 % / 50.3 % |
| **[11] Two‑person GCN (2P‑GCN)** | 骨骼交互行为 | **统一两人体图** + 多种 **节点标记策略** | SBU、NTU‑RGB+D（交互子集） | SOTA（四个基准） |
| **[13] MTVG Winning Solution** | “化妆步骤” 视频瞬时定位 | 强调 **特征多样性**，从特征提取、网络优化到模型融合的全流程 | PIC Challenge (MTVG) | 获 3️⃣ 名，说明对细粒度视频‑文本对齐的有效性 |
| **[28] Class‑Attention Video Transformer (CavT)** | 学生参与度强度预测 | **Class‑Attention** 统一长/短视频表示 + **二阶采样 (BorS)**| EmotiW‑EP、DAiSEE | MSE 0.0495 (EmotiW‑EP) / 0.0377 (DAiSEE) – SOTA |

**共性**：通过 **对比学习** 或 **注意力机制** 将 **时间维度的细粒度信息** 融入特征空间，显著提升 **细粒度动作/情感识别** 能力；与此同时，多模态（光流、骨骼、文本）融合已成为提升鲁棒性的关键。

---

### 5. 生成式视觉、风格迁移与新颖隐式表示

| 论文 | 生成方向 | 核心技术 | 适用场景 | 亮点 |
|------|----------|----------|----------|------|
| **[8] Style Spectroscope** | 通用风格迁移 | **傅里叶域等价分析** → 将 **Gram 矩阵 ↔ 幅度**、**重构损失 ↔ 相位** 联系起来，进而实现 **结构保留** 与 **风格控制** | 任意内容‑风格对 | 首次以 **频域视角** 解释 UST 结构差异，提供两种可操作的改进（相位调节、幅度加权）。 |
| **[9] PRIF** | 隐式形状表示 | **Primary Ray‑based Implicit Function**，直接预测光线命中点，省去 **球面追踪** | 单体形状、类别生成、姿态估计、神经渲染 | 在多个几何任务中展示更快的形状提取和可微渲染。 |
| **[16] Patch‑Quilting GAN** | 对抗攻击 | **Scale‑free Patch‑Quilting Generator**，可在任意尺度上生成 **光照真实感** 的对抗纹理 | ImageNet、CityScapes 防御评估 | 在 9 大 SOTA 攻击中均占优势，兼具视觉质量与迁移性。 |
| **[20] OmniVoxel** | 全景 NeRF 重建 | **球形体素化** + **轴对齐位置编码**，对 **全景等距图** 进行 **快 速 20‑40 min/scene** 重建 | 合成与真实全景场景 | 训练时间比传统 NeRF 降低约 80 %，且保持或提升渲染质量。 |
| **[27] CycleGAN with three datasets** | 无配对图像翻译 | 实验性评估 **CycleGAN** 在三套不同数据集上的迁移表现 | 未指明 | 通过对比实验强调 **循环一致性** 在不同域间的稳健性。 |

**趋势**：2022 年的视觉生成研究正从 **“黑盒”** 向 **“可解释/可控”** 迁移——通过 **频域分析**、**光线-导向**、**尺度无关** 的生成器，提供了更直观的控制手段，同时保持高效性。

---

### 6. 目标检测、异常检测与可解释性

| 论文 | 任务 | 方法 | 数据/实验 |
|------|------|------|----------|
| **[2] / [23]** | OOD 检测 + 目标检测 | 人类偏好类排序的 **Supervised Contrastive** | 与标准对比学习相当 |
| **[12] The Weighting Game** | 解释热图质量评估 | **Weighting Game**（类分割掩码覆盖率）+ 稳定性度量（Zoom/Pan） | CAM 系列方法在多个网络上评估 |
| **[25] Real‑Time Accident Detection** | 交通事故检测 | **YOLOv4** + Kalman‑Hungarian 目标跟踪 + 轨迹冲突分析 | 实时检测，低误报率，公开数据集 Github |
| **[6] Facial Expression + Vietnamese Description** | 表情识别 + 图像描述（越语） | **YOLOv5**（表情+颜色） + VGG16 + LSTM（描述） | KDEF 表情数据集 (YOLOv5 0.938 ACC), Flickr8k 越语 (BLEU‑4 0.174) |
| **[22] SFF‑DA** | 焦虑非侵入式检测 | 3D‑CNN+LSTM 融合面部行为 & 非接触生理；相似度评估缓解小样本问题 | 实际船员数据 + UBFC‑Phys、SWELL‑KW | 超过所有对比方法 |

**共性**：从 **检测精度** 向 **解释可靠性** 与 **跨模态融合** 延伸，同时强调 **实时性** 与 **数据稀缺** 的挑战。

---

### 7. 其他值得关注的工作
