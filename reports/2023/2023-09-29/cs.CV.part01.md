# 2023-09-29 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑29 cs.CV 每日研究动态报告  

**概览**  
本日共收录 77 篇 **Computer Vision**（cs.CV）方向的预印本文献。整体来看，报告可以围绕以下 **五大热点** 进行归纳：

| 热点 | 代表性方向 | 关键技术/模型 | 主要数据/评估 |
|------|------------|----------------|----------------|
| 1️⃣ 多模态感知与融合（点云、事件相机、音频、雷达、Wi‑Fi） | 点云/点云‑图像协同、事件相机 + 图像、跨模态检索、LiDAR‑Radar、Wi‑Fi 姿态 | adapter、伪标签、跨模态匹配、图卷积、Transformer、跨模态原型 | MSD、PointDA、GraspNetPC、IRV2V、DAIR‑V2X、MS‑COCO、S3DIS、ScanNet、MSR‑VTT 等 |
| 2️⃣ 扩散模型与生成式 AI（Diffusion Bridge、控制、跨模态语言、视频） | Diffusion Bridge、Adaptive Diffusion、LLM‑Guided、文本‑3D、视频‑去雨、图像编辑 | DDBM、AdaDiff、LVD、GPT‑4V、TADP、Consistent123、FashionFlow | 各类标准图像/视频/3D 数据集（ImageNet、COCO、KITTI、DD‑MOT 等） |
| 3️⃣ 大模型与基础模型的迁移/蒸馏（SAM、CLIP、ViT、GPT‑4V、LLM） | SAM → 局部特征、SAM + nnUNet、SAM 作为教师、CLIP‑Guided 等 | SAMFeat、nnSAM、iMOS、Region‑Centric Pre‑training、LLM‑Guided Image Editing | HPatches、Aachen Day‑Night、Brain/Heart/Lung、ADE20K、Cityscapes、LAION、DataComp‑1B |
| 4️⃣ 弱监督 / 零标注 / 数据合成（公式驱动、合成数据、伪标签、数据蒸馏） | *公式驱动* 语义分割、伪标签自适应、数据合成、Dataset Distillation | SegRCDB、PC‑Adapter、Pseudo‑heatmap、DataDAM、FreeSel、Feedback‑Driven Synthesis | MS‑COCO、ADE20K、ImageNet‑1K、ImageNet‑LT、NICO++ |
| 5️⃣ 高效、稳健、可解释的模型设计（压缩、量化、迁移、解释） | 模型压缩、量化、迁移学习、解释、偏差发现、失败模式 | HASTE、JLCM、PAU、FACTS、Prototype Generation、PRIME、AdaDiff‑UEM | CIFAR‑10/100、ImageNet、MS‑COCO、MS‑COCO‑Captions、SOTA 检测/分割/检索指标 |

下面 **按热点逐层展开**，在每个热点中先 **概括共性**，再 **逐篇列出核心贡献**（保持与摘要一致），并提供 **科普说明**，帮助非专业读者快速把握技术要点。

---

## 1️⃣ 多模态感知与融合  

### 1.1 共性概述  
- **任务驱动**：跨传感器/跨模态的 **感知、分割、检测、姿态估计** 等是核心。  
- **核心瓶颈**：① **域转移**（不同传感器视角、尺度、噪声差异），② **标签稀缺**（尤其是点云、Wi‑Fi、雷达），③ **计算开销**（自监督、对抗训练）。  
- **主流思路**：  
  - **Adapter / Attention** 结构在保持源域几何的同时，学习目标域局部特征（如 PC‑Adapter、PC‑Adapter 中的 attention‑based adapter）。  
  - **伪标签自适应**：基于 **类‑别置信度分布** 调整伪标签（PC‑Adapter），或 **跨模态最近邻** 填补缺失模态（PCCA）。  
  - **跨模态特征对齐**：利用 **原型**、**图卷积**、**特征‑层级对齐**，降低模态间差距（PAU、PCCA、CrossZoom）。  

### 1.2 代表性工作  

| 编号 | 题目 & 核心技术 | 任务/场景 | 数据集/实验 | 亮点/创新点 |
|------|------------------|-----------|------------|--------------|
| **[4]** | **PC‑Adapter**：Topology‑Aware Adapter + Rectified Pseudo‑label | 点云 **域适应**（对象尺度、传感器角度、自遮挡） | PointDA、GraspNetPC、PointSegDA | **两层 Adapter**（全局形状注意力 + 局部图卷积） + **类‑别置信度分布校正** 的伪标签 |
| **[5]** | **CoBEVFlow**：Bird’s‑Eye‑View Flow 处理异步协作感知 | 多车协作感知（V2X） | 新合成 IRV2V 数据集 + DAIR‑V2X 真实数据 | **BEV‑Flow** 用运动向量对齐异步特征；支持 **连续时间戳**；仅搬运原始特征避免噪声 |
| **[10]** | **AdaPose**：Domain Adaptation for Device‑Free Human Pose via Wi‑Fi CSI | Wi‑Fi **姿态估计**（无摄像头） | 自建两场景 Wi‑Fi CSI 数据集 | **Mapping Consistency Loss** 对齐源/目标域映射；弱监督学习消除环境动态影响 |
| **[13]** | **CrossZoom**（CZ‑Net）：运动去模糊 + 事件超分辨率 | **帧‑事件联合** 重建清晰图像 & 高分辨率事件 | 新构建 HR‑LR 事件流数据集 | **多尺度 Blur‑Event 融合** + **注意力自适应增强**；跨模态互补提升 |
| **[14]** | **SpikeMOT**：Event‑Based Multi‑Object Tracking | 事件相机 **多目标跟踪**（真实场景） | DSEC‑MOT（首个大型标注）+ FE240hz | **Spiking Neural Network** 提取稀疏时空特征 + 同步检测器；对抗复杂背景与相机运动 |
| **[20]** | **5‑Point Minimal Solver** for Event‑Camera Relative Motion | 事件相机 **线特征运动估计**（已知 IMU 旋转） | 合成 + 真实数据 | **事件线（eventails）** 精准非线性参数化 + **最小化 5‑点** 求解，提高成功率至 100% |
| **[26]** | **PAU**：Prototype‑based Aleatoric Uncertainty for Cross‑modal Retrieval | 视觉‑语言检索（不确定性建模） | MSR‑VTT、MSVD、DiDeMo、MS‑COCO | **多原型 + Dempster‑Shafer & Subjective Logic** 形成证据‑Dirichlet 结构，量化 aleatoric 不确定性 |
| **[28]** | **PCCA**：Prototype‑guided Cross‑modal Completion & Alignment for Incomplete Text‑based ReID | 文本‑驱动的行人 **ReID**（缺失模态） | 多个 ReID 基准，设置不同缺失比例 | **跨模态最近邻** 引导缺失特征补全；**原型与关系图** 双重生成；**原型感知对齐损失** 缩小模态差距 |
| **[53]** | **Cross‑modal Feature Augmentation** for Robust 3D Object Detection (LiDAR‑Radar) | **LiDAR ↔ Radar** 3D 目标检测 | View‑of‑Delft (VoD) 数据集 | **空间对齐 + 特征对齐** 双层匹配；在推理阶段仅单模态输入，提升鲁棒性 |
| **[57]** | **Forward Flow for Dynamic NeRF** | 动态场景 **新视点渲染**（前向流） | 多种动态数据集（合成 & 真实） | **前向流** 平滑连续；**体素网格 + 可微分前向映射** 解决多对一/一对多映射 |
| **[58]** | **IFAST**：Weakly Supervised Interpretable Face Anti‑spoofing (Binocular NIR) | 单张 **NIR 双目** 防伪 | BNI‑FAS（30 万张） | **双目视差 Transformer** + **双教师蒸馏** 生成像素级深度/可信度图；解释性强 |

> **科普小结**：这些工作在 **跨传感器协同** 方面不断突破——从点云到雷达、从 Wi‑Fi 信号到姿态估计、从事件相机到运动去模糊，核心思路是 **用注意力/原型/对齐层** 把不同源的特征映射到统一空间，随后在此空间进行任务（分割、检测、跟踪）或进行 **伪标签** 修正，使得模型在 **数据分布不一致** 的情况下仍能保持性能。

---

## 2️⃣ 扩散模型与生成式 AI  

### 2.1 共性概述  
- **核心挑战**：传统扩散模型 **生成速度慢**、**只能从噪声起始**、**对非噪声输入的编辑能力弱**。  
- **突破方向**：  
  1. **Diffusion Bridge**（DDBM）把 **两端分布**（如噪声 ↔ 输入图像）直接桥接，实现 **图像翻译** 与 **编辑**。  
  2. **自适应计算**（AdaDiff）在每一步估计 **不确定性**，决定是否提前结束推理。  
  3. **LLM、CLIP** 作为 **控制/指导**（LLM‑Guided Video Diffusion、Text‑Image Alignment、GPT‑4V）为生成提供 **语义约束**。  
  4. **跨模态 3D 生成**（TextField3D、Consistent123、FashionFlow）通过 **噪声文本场** 或 **2D/3D 扩散先验** 获得 **开放词汇、纹理细节**。  

### 2.2 各篇亮点  

| 编号 | 题目 & 主创新 | 任务/场景 | 关键数据/评价 | 亮点概括 |
|------|----------------|-----------|----------------|----------|
| **[6]** | **Denoising Diffusion Bridge Models (DDBM)** | **两端分布桥接**（任意分布 ↔ 目标分布） | 像素/潜空间图像翻译 | 学习 **桥接分数**，统一 **Score‑Based**、**OT‑Flow‑Matching**；在标准图像翻译上显著超越基线 |
| **[23]** | **AdaDiff**：Step‑wise Adaptive Computation | 加速扩散采样 | 采用 **Uncertainty Estimation Module (UEM)** 评估每一步重要性 | **动态计算资源分配**，在保持 FID 的情况下显著提速 |
| **[46]** | **Consistent123**：Case‑aware 2‑stage 3D asset reconstruction | 单图像 → **3D 重建**（结构 + 纹理） | 多数据集，显著优于 SOTA | 第一步 3D 结构先验（CLIP 案例感知检测），第二步 2D 纹理精化，实现 **高度一致的 3D** |
| **[48]** | **Structure‑based Training** for SMLM | 单分子定位显微镜 (SMLM) | 舒适的检测率 & 3D 位置精度提升 | 用 **结构化样本** 训练，避免检查板纹理伪影 |
| **[59]** | **DRaFT**：Direct Reward Fine‑Tuning | 用**可微分奖励**（如人类偏好）微调扩散模型 | 多种奖励函数，提升 Stable Diffusion 1.4 质量 | **全梯度回传** 通过采样过程；提出 **DRaFT‑K/LV** 变体降低方差 |
| **[60]** | **GPT‑4V (Vision)** 初探 | 多模态大模型设计与能力评估 | 多任务（视觉‑语言、指示、视觉标记） | 揭示 **交
