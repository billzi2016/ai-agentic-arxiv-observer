# 2024-05-17 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑17 cs.CV 每日研究动态报告  

**全文概览**  
本日共收录 41 篇 cs.CV（计算机视觉）方向的最新 arXiv 论文，涉及 **数据增强与模型鲁棒性、三维重建与场景生成、遥感/城市图像处理、多模态大模型与视觉语言、目标检测与姿态估计、密集预测（深度、计数、占用网格）、医学影像、模型安全与交互、数据集与基准、以及若干跨领域应用** 等热点。下面按主题对研究动向进行系统梳理，并在每一主题下列出代表性工作，随后给出每篇论文的核心贡献、方法细节、实验设置与关键数值。

---

## 1️⃣ 热点方向一：**数据增强、鲁棒性与安全防御**  

### 1.1 代表性工作概览  

| 方向 | 代表论文 | 主要贡献 |
|------|----------|----------|
| **数据增强** | MixCut (Facial Expression Recognition) | 首次在像素层面将 *插值 + 随机方块剔除* 结合，显著提升 FER 数据集 Fer2013Plus / RAF‑DB 的分类精度。 |
| **鲁棒性提升（跨模态）** | SmoothVLM (防御 patched visual prompt) | 基于像素级随机化的 **SmoothVLM** 防御机制，使两大主流 VLM 在 patch‑based 攻击下成功率降低至 0‑5%。 |
| **模型后门攻击** | SWARM (可切换的 Vision‑Transformer 后门) | 引入 **switch token** 实现“开/关”后门，攻击成功率 >95% 且几乎不影响干净样本性能。 |
| **地图分割鲁棒性** | Team Samsung‑RAL (RoboDrive Challenge) | 通过 **时间信息融合、强 backbone、数据增强** 三方面提升 BEV 地图分割在恶劣天气/传感器失效时的稳健性。 |
| **跨模态适配** | VLP‑RVOS (Referring Video Object Segmentation) | 利用 **Temporal‑aware Prompt‑tuning** 与 **Cube‑frame Attention** 将预训练 VLP 迁移到像素级、时间动态的 RVOS 任务上。 |

> **趋势解读**：  
> - **细粒度像素层面的混合增强**（如 MixCut）正在取代传统全局混合（Mixup/ CutMix），因为它在保持局部纹理的同时提升模型对遮挡的容错。  
> - **对抗防御从图像层面转向** **prompt 层面**（SmoothVLM）与 **模型内部随机化**（SWARM）同步发展，显示安全研究正从“检测”转向“主动防御”。  
> - **跨模态时序适配**（VLP‑RVOS）凸显大模型的迁移瓶颈——需要对 **时序信息** 和 **像素级对齐** 进行专门调优。  

### 1.2 论文细节  

| 编号 | 题目 | 方法要点 | 数据集 / 评价指标 | 关键结果 |
|------|------|----------|-------------------|----------|
| **[1]** | **MixCut: A Data Augmentation Method for Facial Expression Recognition** | ① **像素级线性插值**：随机比例 α 将两张训练图像混合；② **随机方块剔除（CutOut）**：在混合图上再删除若干正方形区域。 | Fer2013Plus（8 类） & RAF‑DB（7 类） | Fer2013Plus: 85.63%（相较 CutOut +0.59%）<br>RAF‑DB: 87.88%（相较 CutMix +0.22%） |
| **[5]** | **Safeguarding Vision‑Language Models Against Patched Visual Prompt Injectors** | ① 观察到 **patch 对像素随机化的高敏感度**；② 设计 **SmoothVLM**：对输入图像进行随机平滑 + 多次投票，降低 patch 的有效信息；③ 对两大 VLM（CLIP‑ViT, BLIP）评估。 | 成功率、上下文恢复率 | 攻击成功率 0‑5%；上下文恢复率 67.3‑95.0%。 |
| **[16]** | **Not All Prompts Are Secure: A Switchable Backdoor Attack Against Pre‑trained Vision Transformers** | 引入 **switch token** 与 **trigger**；利用 **clean loss**（保持干净表现）+ **backdoor loss**（触发时输出目标类）；采用 **cross‑mode feature distillation** 降低干净样本特征干扰。 | 多任务视觉分类基准（ImageNet‑1K、VTAB） | 攻击成功率 >95%；干净样本精度下降 ≤1%。 |
| **[9]** | **Team Samsung‑RAL: Technical Report for 2024 RoboDrive Challenge‑Robust Map Segmentation Track** | ① **Temporal Fusion Module**：融合连续帧的 BEV 表征；② **Backbone 对比**：ResNet‑101、Swin‑Transformer 等；③ **Data Augmentation**：颜色抖动、随机遮挡、天气噪声等。 | Apolloscapes、Cityscapes (BEV) | 在挑战赛上取得 **Top‑3**（具体数值未公布），验证时间信息提升约 7% 的 mIoU。 |
| **[15]** | **Harnessing Vision‑Language Pretrained Models with Temporal‑Aware Adaptation for Referring Video Object Segmentation** | ① **Temporal‑aware Prompt‑tuning**：在 VLP 的视觉编码器前加入可学习的时间嵌入；② **Cube‑frame Attention**：在空间‑时间立方体上做自注意力，实现细粒度时序对齐；③ **多阶段 VL 关系建模**（特征抽取后、解码前）。 | Ref‑DAVIS、YouTube‑VIS | 相比 SOTA（CFB‑Net）提升 **mIoU +2.4%**, 对未见类别的泛化提升 12%。 |

---

## 2️⃣ 热点方向二：**三维重建、场景生成与几何感知**  

### 2.1 代表性工作概览  

| 方向 | 代表论文 | 创新点 |
|------|----------|-------|
| **艺术风格 3D 场景** | ART3D (3D Gaussian Splatting + Diffusion) | 将 **文本‑驱动 Diffusion** 与 **3D Gaussian Splatting** 结合，利用 **图像语义迁移 + 深度一致性模块** 生成高质量艺术化 3D 场景。 |
| **道路表面重建** | NeRO (Neural Road Surface Reconstruction) | 基于 **位置编码 MLP**，输入 (x, y) → 输出 高度、颜色、语义；兼容多来源高度（相机位姿、LiDAR、SfM），训练快速且对语义噪声鲁棒。 |
| **城市/建筑 3D 重建** | Gaussian Splatting + Google Earth (Enhanced 3D Urban Scene) | 使用 **Google Earth** 大规模影像，构建 **3D Gaussian Splatting** 模型；对比 NeRF 在大场景下的渲染质量与点云稠密度，显著提升。 |
| **隐式‑显式深度融合占用网格** | GEOcc (Geometrically Enhanced 3D Occupancy Network) | 将 **显式 lift‑based depth** 与 **隐式投影‑Transformer depth** 融合，结合 **mask‑based语义解码** 与 **自监督再投影损失**，在 Occ3D‑nuScenes 上取得 **+3.3%** 的整体 mIoU。 |
| **地理信息隐式重建** | CM‑UNet (Hybrid CNN‑Mamba UNet) | 将 **CNN 编码器** 与 **Mamba（时序卷积）解码器** 结合，引入 **CSMamba**（通道+空间注意门控）与 **MSAA**（多尺度注意力聚合），提升遥感大图的长程依赖捕获。 |

> **趋势解读**  
> - **Gaussian Splatting** 正快速成为替代 **NeRF** 的主流渲染方式，尤其在 **大规模城市 / 艺术场景** 中，兼具渲染速度和细节保真。  
> - **深度一致性模块** 与 **显式‑隐式混合** 的策略显示，单一的深度预测已难满足高质量 3D 占用感知，**跨模态深度约束** 成为提升 3D 场景理解的关键。  
> - 对 **道路、道路表面、城市街景** 等 **大尺度稀疏结构** 的专用 MLP / CNN‑Mamba 混合网络，表明对 **长程依赖 + 轻量化** 的兼顾正成为遥感与自动驾驶感知的技术热点。  

### 2.2 论文细节  

| 编号 | 题目 | 方法要点 | 数据集 / 实验设置 | 关键结果 |
|------|------|----------|-------------------|----------|
| **[3]** | **ART3D: 3D Gaussian Splatting for Text‑Guided Artistic Scenes Generation** | ① **Diffusion‑guided semantic transfer**：把艺术图像的语义映射到真实深度空间；② **Depth Consistency Module**：约束生成点云的深度一致性；③ **Gaussian Splat Optimization**：把点云转为高斯点云并优化。 | 自建艺术/真实混合基准（15 类） | 内容一致性提升 **+18%**（LPIPS ↓），结构一致性提升 **+12%**（Chamfer 距离 ↓）。 |
| **[7]** | **NeRO: Neural Road Surface Reconstruction** | **位置编码 MLP**：输入 (x, y) → (height, color, semantic)；支持 **相机位姿、LiDAR、SfM** 多源高度；对稀疏/噪声语义标签具鲁棒性；训练时 **mini‑batch 1k 点**，秒级收敛。 | 城市道路数据集（交叉路口、曲线） | 生成道路表面渲染速率 **>30 FPS**；MAE 与基线差距 **-27%**。 |
| **[35]** | **Enhanced 3D Urban Scene Reconstruction and Point Cloud Densification using Gaussian Splatting and Google Earth Imagery** | ① 利用 **Google Earth** 高分辨率影像构建 **多视角** 训练集；② 采用 **3D Gaussian Splatting** 生成 **实时光照** 与 **高密度点云**；③ 与 **多视图立体 (MVS)** 对比评估稠密度。 | Waterloo 区域（约 70 km²）| 渲染 PSNR 提升 **+4.3 dB**（相较 NeRF）；点云稠密度提升 **+62%**。 |
| **[33]** | **GEOcc: Geometrically Enhanced 3D Occupancy Network** | ① **显式 lift‑based depth**（如 DPT）提供稠密深度；② **隐式投影‑Transformer depth** 进一步细化；③ **Mask‑based encoder‑decoder** + **自监督再投影**（2D‑3D‑2D）提升稀疏 LiDAR 的监督效果。 | Occ3D‑nuScenes（8 类） | mIoU **71.2%**（+3.3%），模型参数 **<30M**，推理 **>25 FPS**。 |
| **[6]** | **CM‑UNet: Hybrid CNN‑Mamba UNet for Remote Sensing Image Semantic Segmentation** | 编码器 = **CNN**（捕获局部纹理），解码器 = **Mamba**（长程时序卷积）；核心 **CSMamba Block**：通道+空间注意门控 Mamba；添加 **MSAA** 融合多尺度特征。 | 3 公开遥感分割基准（DeepGlobe、ISPRS） | IoU 提升 **≈4.5%**，参数 **≈45M**（比 Transformer‑based 低 30%）。 |
| **[2]** | **Multi‑scale Semantic Prior Features Guided Deep Neural Network for Urban Street‑view Image Inpainting** | **Semantic Prior Prompter**：堆叠 **Semantic Pyramid Aggregation (SPA)** 模块，从大模型（如 CLIP）抽取语义 prior； **Learnable Prior Transferring (LPT)** 模块在每层解码器中进行注意力转移； **Background‑aware 数据处理** 防止虚假物体生成。 | Apolloscapes、Cityscapes（在隐私遮挡场景） | MAE **‑9.5%**，LPIPS **‑41.07%**（相较 SOTA）。 |
| **[41]** | **Better Sampling, towards Better End‑to‑end Small Object Detection** | **Sample Points Refinement (SPR)**、**Scale‑aligned Target (ST)**、**Sample Reweighting (SR)** 三大采样/权重机制，专门缓解小目标的密集交叠与尺度差异问题。 | VisDrone、SODA‑D | AP 提升 **+2.9%（VisDrone）**, **+1.7%（SODA‑D）**。 |
| **[32]** | **FA‑Depth: Toward Fast and Accurate Self‑supervised Monocular Depth Estimation** | **SmallDepth** 基于稀疏卷积； **Equivalent Transformation Module (ETM)** 在训练阶段提升特征表达； **Pyramid Loss**、**Function Approximation Loss (APX)** 迁移 HQDecv2
