# 2023-08-27 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑27 cs.CV 每日研究动态报告  

**全文基于 44 篇论文的标题与摘要撰写，严格不添加未出现的信息；专有名词、模型、数据集均保留原英文。**  

---

## 目录
1. 本日热点研究方向概览  
2. 代表性方向的共性与细分论文  
   - 2.1 法医学与医学影像的 AI 分割/诊断  
   - 2.2 视觉定位、地图构建与全景深度校准  
   - 2.3 计算高效深度学习与轻量模型  
   - 2.4 跨模态/多模态理解（检索、情感、广告、跟踪）  
   - 2.5 Transformer 在域适应、对比学习与自监督中的新用法  
   - 2.6 稀疏视角下的 3D 重建与点云域适应  
   - 2.7 长尾/少样本/持续学习与数据不平衡  
   - 2.8 生成模型与 AIGC（文字‑草图、文‑图、文‑3D）  
   - 2.9 其他细分任务（牙科、字体、雨滴去除、文档阴影、边缘检测等）  
3. 新颖方法细节摘录  
4. 价值关注的趋势与潜在研究机会  
5. 论文信息快速索引表  

---

## 1. 本日热点研究方向概览  

| 序号 | 方向 | 相关文章数量 | 关键技术词 |
|------|------|---------------|------------|
| 🔎1 | 法医学/医学影像 AI 分割与诊断 | 6 (血迹、PE、FPath、SAM‑医学、4D 心肌、Brain‑Tumor) | Segment Anything Model (SAM)、自监督对比学习、跨模态对齐、LoRA 微调 |
| 🔎2 | 视觉定位、全景深度与地图构建 | 5 (LDL、Panoramic depth calibration、Deep‑Loc Survey、点云粗配、Sparse3D) | 线段距离函数、全景深度自校准、Neural Radiance Field、Score‑Distillation Sampling |
| 🔎3 | 计算高效深度学习 | 3 (Computation‑efficient survey、MB‑TaylorFormer、Practical Edge Detection) | 轻量 backbone、Taylor‑approximate attention、协作学习 |
| 🔎4 | 跨模态/多模态检索、情感、广告、跟踪 | 6 (SelfAlign、MM‑AU、MMTrack、UBVMT、PECon、MM‑Track) | 自监督对齐、跨模态 Transformer、对比学习、语言模型 zero‑shot |
| 🔎5 | Transformer 与域适应/自监督 | 4 (DSiT、Domain‑Specificity‑inducing Transformer、Contrastive + OT for point clouds、Hierarchical Contrastive Learning) | Vision Transformer、Domain‑Representative Input、Optimal Transport、层次对比 |
| 🔎6 | 稀疏视角 3D 重建与点云域适应 | 3 (Sparse3D、Unaligned 2D‑3D Diffusion、Synergizing Contrastive + OT) | 多视图一致 Diffusion、Category‑SDS、点云对齐 |
| 🔎7 | 长尾/少样本/持续学习 | 5 (Balanced Representation Learning for skeleton action, Semi‑Supervised Few‑Shot, Endoscopy Continual Seg,   etc.) | 长尾平衡、伪回放、噪声交叉熵、Mini‑batch pseudo‑replay |
| 🔎8 | 生成模型与 AIGC | 4 (SketchDreamer、AIGC Survey、Text‑augmented Sketch,  Unaligned 2D‑3D Diffusion) | 文本‑条件 Diffusion、向量量化、跨模态生成 |
| 🔎9 | 其他细分任务（牙科/字体/雨滴/文档阴影/人机对话/接触估计） | 8 | 多模态 Transformer、VQ‑GAN、稀疏采样 Transformer、Human‑Attention‑Aided Transformer、Region‑Unwrapping Transformer |

> **快速结论**：本日论文聚焦于 **“基础大模型的少样本微调 + 跨模态对齐”**、**“几何（线、点云、全景）驱动的定位/重建”**以及 **“计算高效/轻量化转型”** 三大趋势。尤其是 **Segment Anything Model (SAM)** 与 **Vision Transformer** 的大量衍生应用，显示了“通用视觉基座模型+任务特化微调”正在成为新常态。

---

## 2. 代表性方向的共性与细分论文  

### 2.1 法医学与医学影像的 AI 分割/诊断  

| 论文 | 任务 | 方法亮点 | 数据与实验 |
|------|------|----------|------------|
| **[1] Enhancing Bloodstain Analysis Through AI-Based Segmentation** | 血斑图像分割（犯罪现场） | 直接使用 **Segment Anything Model (SAM)** 的预训练模型和微调模型；微调提升 **2.2 %** 准确度、加速 **4.70 %** 速度 | 多种背景血斑数据，开源代码 |
| **[11] Forensic Histopathological Recognition via a Context‑Aware MIL Network** | 法医组织组织切片分类（7 类组织） | 双重对比学习 + 上下文感知 **Multiple‑Instance Learning (MIL)**，采用多尺度放大对比损失 | 19,607 只大鼠图 + 3,378 人类真实图，SOTA 准确率 |
| **[15] PECon** | 肺栓塞诊断（CT + EHR） | **Supervised contrastive pretraining** 将 CT 与电子健康记录（EHR）特征对齐；类内拉近、类间拉远 | RadFusion 数据集，F1 = 0.913，AUROC = 0.943 |
| **[36] Cheap Lunch for Medical Image Segmentation by Fine‑tuning SAM on Few Exemplars** | 医学分割（脑肿瘤、CT 多器官） | **LoRA** + **exemplar‑guided synthesis**，在仅数张标注下实现 SAM 微调 | BraTS & Synapse，展示少样本可行性 |
| **[25] 4D Myocardium Reconstruction with Decoupled Motion and Shape Model** | 心肌 4D 重建（稀疏切片） | **神经运动模型 + 隐式 ED 形状模型**，无需真实变形标签；公开首个 4D 心肌数据集 | 多公开跨模态数据集、显著提升重建质量 |
| **[24] Reconstructing Interacting Hands with Interaction Prior from Monocular Images** | 双手交互重建 | **交互先验 VAE** + **Interaction Adjacency Heatmap (IAH)** + **ViT** 直接从图像采样交互码 | 多模态交互数据集，验证交互先验有效性 |

**共性**  
- **大模型微调 + 对比学习**：SAM、LoRA、VAE‑先验、对比学习均在数据稀缺（法医学、医学）场景取得突破。  
- **跨模态信息融合**：PECon 将 CT 与结构化 EHR 对齐，FPath 融合多尺度组织切片，体现 **跨模态对齐** 在医学诊断中的价值。  
- **少样本/弱标注策略**：使用合成/生成式样本（[36]）或对比学习的自监督信号（[11]）来降低标注成本。  

### 2.2 视觉定位、地图构建与全景深度校准  

| 论文 | 任务 | 方法亮点 | 实验 |
|------|------|----------|------|
| **[3] LDL: Line Distance Functions for Panoramic Localization** | 全景图定位至 3D 地图 | 采用 **2D/3D 线段距离函数**，先粗估姿态再局部特征匹配；无需专门的线特征学习 | 大规模室外、光照/布局变化场景，毫秒级姿态搜索 |
| **[6] Calibrating Panoramic Depth Estimation for Practical Localization and Mapping** | 全景深度校准（自监督） | 通过 **合成全景视角** 与 **几何一致性** 在测试阶段细调；不额外收集数据 | 机器人导航、无地图定位显著提升 |
| **[13] Deep Learning for Visual Localization and Mapping: A Survey** | 综述 | 提出分类框架，覆盖 **视觉里程计、全局重定位、SLAM** 等 | 为后续工作提供研究路线图 |
| **[14] Automatic coarse co‑registration of point clouds from diverse scan geometries** | 点云粗配（UAV vs 自行车） | 对比 **NARF、ISS、ISS‑3D** 等 4 种检测器 + 3 种描述子；发现 NARF 速度最快且精度相近 | 真实 UAV 与地面 LiDAR 数据 |
| **[23] Sparse3D: Distilling Multiview‑Consistent Diffusion for Object Reconstruction from Sparse Views** | 稀疏视角 3D 重建 | **多视图一致 Diffusion** + **Category‑SDS**，融合 epipolar特征，引导 NeRF | CO3DV2 数据集，显著提升 NVS 与几何质量 |
| **[24] Reconstructing Interacting Hands…**（亦涉及 3D 重建）| 双手交互 3D 重建 | 交互先验 + ViT 的条件采样 | 交互数据集 |

**共性**  
- **几何先验 + 学习驱动**：LDL 只用线几何，Sparse3D 用 Diffusion + epipolar，均在 **极少视角** 下实现可靠 3D 重建。  
- **自监督校准**：[6] 通过合成全景视角实现深度自校准，体现 **测试时自适应** 的趋势。  
- **跨平台点云配准**：[14] 关注 **不同采集几何**（空中 vs 地面）对齐，指向实际测绘、无人机/移动机器人系统的需求。

### 2.3 计算高效深度学习与轻量模型  

| 论文 | 任务 | 方法亮点 | 实验 |
|------|------|----------|------|
| **[5] Computation‑efficient Deep Learning for Computer Vision: A Survey** | 综述 | 四大板块：轻量 backbone、任务专用网络、模型压缩、硬件部署；系统性挑战及未来方向 | 归纳最新 “EfficientNet‑V2、MobileViT、Distillation” 等 |
| **[12] MB‑TaylorFormer: Multi‑branch Efficient Transformer Expanded by Taylor Formula for Image Dehazing** | 图像去雾 | **Taylor 展开近似 softmax‑attention**（线性复杂度）+ **多尺度注意力细化** + **多分支嵌入**（可变感受野） | 多个去雾基准，SOTA+轻量 |
| **[26] Practical Edge Detection via Robust Collaborative Learning** | 边缘检测 | **协作学习**：不同时间/结构模型的特征协同，免去预训练 backbone；对噪声标签鲁棒 | BSDS500、NYUD，速度/参数均优于竞争方法 |

**共性**  
- **线性/近似注意力**（Taylor）和 **协作学习** 是降低 Transformer/卷积网络计算的重要手段。  
- **任务‑专用轻量设计** 与 **模型压缩并行**（Survey 中提到）正成为工业落地的关键（移动端、边缘设备、自动驾驶）。

### 2.4 跨模态/多模态检索、情感、广告、跟踪  

| 论文 | 任务 | 方法亮点 | 数据 |
|------|------|----------|------|
| **[7] Towards Fast and Accurate Image‑Text Retrieval with Self‑Supervised Fine‑Grained Alignment** | 图文检索 | **SelfAlign**：概念层 + 上下文层对比学习；保持 **独立编码器**，无需跨模态交互 | Flickr30K、MSCOCO (1K/5K) |
| **[16] MM‑AU: Towards Multimodal Understanding of Advertisement Videos** | 广告视频三维任务（主题、语调、社会信息） | 建立 **MM‑AU** 基准（8.4K 多语言多模态广告），零‑shot大语言模型 + **多模态 Transformer** | 多平台广告 |
| **[30] Towards Unified Token Learning for Vision‑Language Tracking (MMTrack)** | 视觉‑语言目标跟踪 | 把 **语言描述 + 边框** 统一为离散 **token** 序列，使用 **自回归** 跨模态预测，统一交叉熵损失 | TNL2K、LaSOT、OTB99‑Lang |
| **[39] A Unified Transformer‑based Network for multimodal Emotion Recognition** | 情感识别（ECG/PPG + 面部） | **UBVMT**：同构 Transformer 处理 2D 生理信号 + 脸部帧；掩码重建 + 对比对齐 | MAHNOB‑HCI、DEAP |
| **[15] PECon**（同样跨模态）|肺栓塞诊断 | **对比预训练** 把 **CT** 与 **EHR** 对齐 | RadFusion |
| **[31] Unified and Dynamic Graph for Temporal Character Grouping in Long Videos** | 长视频人物聚类 | **UniDG**：统一表示网络 + 动态邻居图 + 渐进关联 | 自建 MTCG 数据集 |

**共性**  
- **自监督对齐**（SelfAlign、PECon、UBVMT）在不依赖大量跨模态标注的情况下提升检索/诊断/情感识别。  
- **统一 token 化**（MMTrack）展示了把 **语言、空间坐标** 合并进同一序列的可行性，为跨模态 Tracking 的轻量化提供新思路。  
- **多语言、多模态基准**（MM‑AU）预示未来 **跨语言、跨媒体** 广告理解将成为新挑战。

### 2.5 Transformer 在域适应、对比学习与自监督中的新用法  

| 论文 | 任务 | 方法亮点 |
