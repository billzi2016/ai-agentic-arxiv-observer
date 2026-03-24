# 2026-03-23 · cs.CV · Part 1/1

> 论文数：153 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑23 cs.CV（计算机视觉）每日研究动态报告  

> **报告说明**  
> - 全文采用中文，所有专业名词、模型、数据集、方法名均保留原英文形式。  
> - 基于每篇摘要的真实信息进行归纳，未出现的内容不作推断。  
> - 153 篇论文按照研究主题进行分组，先概括该主题的共同趋势，再逐篇列出核心贡献、技术亮点、实验设置以及取得的主要结果。  
> - 为帮助非专业读者理解，每个技术点都配有简要的科普解释。  

---

## Ⅰ 热点主题概览  

| 主题 | 涉及论文数 | 关键趋势 |
|------|------------|----------|
| **遥感与卫星图像匹配 / 3D 重建** | 9 | 1）从传统的 pinhole‑camera 视角迁移到 **卫星/航拍几何**（EpiMask、SatGeo‑NeRF、FSCE 等）；2）引入 **几何正则化、光线追踪、强约束的注意力掩码**；3）针对 **全景 / 360°** 场景提出端到端 4D/3D 高效重建框架（4DGS360、FullCircle、CAM3R）。 |
| **医学影像与临床 AI** | 23 | 1）**跨模态、跨任务的联合学习**（OmniFM、FedCVU、PGR‑Net、CataractSAM‑2）；2）**弱监督 / 少样本** 方案结合大规模视觉‑语言模型（WSI‑FSWC、Parameter‑efficient Prompt Tuning、ADAPT‑VI‑C）；3）**结构化隐私、可解释诊断**（CPRT、PPGL‑Swarm、CGMD）。 |
| **大型多模态模型与视觉‑语言对齐** | 27 | 1）**跨模态对齐的细粒度蒸馏**（ALADIN、ALADIN‑Scene‑Aware Prompt Generator）；2）**对话式 / 连续视频推理**（TrajSeg、StreamingEval、Video‑LLM 实时评估）；3）**新型推理机制**（MetaCompress、DaP‑ICoT、Meta‑Prompt‑Tuning）。 |
| **3‑D 生成、几何推理与高效表示** | 19 | 1）**Gaussian Splatting** 与 **NeRF** 结合，实现 **360° 动态对象**、**折射水面**、**柔性部件** 重建（4DGS360、RefracGS、FreeArtGS、GTSR）；2）**结构感知的片段拼装**（SARe、SARe‑Gen/Refine）；3）**点云/3D‑Gaussian 轻量化**（Camera‑Agnostic Pruning、Cross‑Instance Gaussian Splatting Registration）。 |
| **安全、鲁棒性、隐私** | 14 | 1）**深度伪造 / 对抗防御**（VIGIL、OmniFake、Adversarial Camouflage、NullSteer、ACPO）；2）**概念忘记 & 拒绝**（Continual Unlearning with Concept Modulator）；3）**视频/图像检测的训练‑free / 轻量方案**（Efficient Zero‑Shot AI‑Generated Image Detection、StreamingEval、Training‑Free AI‑Generated Image Detection）。 |
| **自监督 / 无监督 & 小样本学习** | 12 | 1）**持续学习、概念拆解**（Which Concepts to Forget…）；2）**跨域/多任务自监督**（ChronoCon、Temporal Contrastive Learning、Unsupervised Continuous Anomaly Detection）；3）**少样本/弱监督的显著提升**（HACMatch、Parameter‑efficient Prompt Tuning for WSIs、Dynamic Exposure Burst Image Restoration）。 |
| **系统级、效率与部署** | 12 | 1）**联邦学习在跨视角 / 多模态场景**（FedCVU、OmniFM、TCEI、StreamingEval、Ctrl‑A）；2）**稀疏/无密集张量的感知**（SparseVoxelDet、Camera‑Agnostic Pruning、Unified Spatiotemporal Token Compression、MetaCompress）；3）**实时推理、资源受限的优化**（AdaEdit、AdaEdit‑Progressive Injection、Dynamic Exposure Burst Image Restoration）。 |
| **Benchmark / 数据集 / 评测框架** | 15 | 1）**新建大规模基准**（OmniFake、StreamingEval、ChronoCon、SteelDefectX、EgoGroups、HumanOmni‑Speaker、PPGL‑Swarm、OpenEarth‑Bench、Omni‑WorldBench、Version‑4DGS Benchmark）；2）**细粒度评估指标**（Spatially‑Aware Evaluation for LiDAR Segmentation、Compositional Privacy Risk Framework、PEARL Training‑Free OVSS、PEARL‑Procrustes Alignment）。 |

> **整体趋势**：大模型（Vision‑Language、3D‑NeRF、Diffusion）正向 **跨任务、跨模态、跨域** 方向融合；与此同时，**效率、可部署性和安全性** 仍是各类工作最关注的约束，出现了大量 **training‑free、parameter‑efficient、sparse** 的创新。  
> **应用端口**：遥感/卫星图像匹配、医学诊断/手术导航、深度伪造检测、无人机定位、工业缺陷检测、3D 内容创作、机器人路径规划等。

---

## Ⅱ 主题细分与代表性工作  

### 1️⃣ 遥感与卫星图像匹配 / 3D 重建  

| # | 论文 | 关键技术 | 数据/实验 | 主要提升 |
|---|------|----------|-----------|----------|
| **[1]** | **EpiMask** | 1）**Patch‑wise affine approximation** 把卫星相机的行扫描几何映射到局部仿射模型；2）**Epipolar‑distance based attention mask** 在 Cross‑Attention 中只关注几何上可能的匹配区域；3）在 **SatDepth** 数据集上微调 **Foundation Image Encoder**。 | SatDepth（卫星深度图） | 匹配精度提升约 **30 %**（相较于基于地面数据训练的网络）。 |
| **[58]** | **SatGeo‑NeRF** | 三个几何正则化器：① **Gravity‑Aligned Planarity**（深度法线对齐重力轴）；② **Granularity Regularization**（从粗到细的层次学习）；③ **Depth‑Supervised Regularization**（早期深度监督）。 | DFC2019 卫星重建基准 | Mean Altitude Error 提升 13.9 %（相较于 EO‑NeRF）。 |
| **[14]** | **FSCE (Frequency‑Spatial CE)** | ① **DSAF**（空间多尺度卷积 + 频域小波卷积）对浅层特征进行增强；② **教师‑学生** 与 **Online Knowledge Distillation** 引导学生聚焦目标区域；③ 两种网络：轻量 DSAFNet‑M、精确 DSAFNet‑L。 | MSTAR、FUSARShip、OpenSARShip 三大 SAR‑ATR 数据集 | DSAFNet‑L 在所有数据集上 **竞争或超越** 现有方法；DSAFNet‑M 大幅降低模型复杂度。 |
| **[34]** | **SHARP** | 1）在 **FLUX** 基础上微调 100k 张遥感图像得到 **RS‑FLUX**；2）**Spectrum‑aware Highly‑dynamic Adaptation**：引入随时间变化的 RoPE 缩放因子 `k_rs(t)`，在布局生成早期强位置信息、后期逐渐放松。 | 六种遥感分辨率（方形/矩形） | 在 CLIP Score、Aesthetic Score、HPSv2 上均显著优于所有训练‑free 基线，尤其在高倍率放大时优势更大。 |
| **[20]** | **4DGS360** | 1）**3D‑native 初始化** 消除 2D‑native 先验导致的遮挡歧义；2）**AnchorTAP3D** 用可信 2D 跟踪点作为锚点生成稳健 3D 点轨迹；3）提供 **iPhone360** 基准（视角间距最高 135°）。 | iPhone360、iPhone、DAVIS 数据集 | 在 360° 重建任务上 **SOTA**（定量/定性），显著提升视角外部的几何一致性。 |
| **[125]** | **FullCircle** | 直接从 **原始 360° 双鱼眼图像** 重建 3D 场景；无需特殊捕获协议或预处理，鲁棒于拍摄者出现。 | 新建多层次 360° 捕获数据集 | 超越传统 3DGS 与基于透视的基准，展示 360° 捕获在随意建模中的优势。 |
| **[134]** | **CAM3R** | **Camera‑Agnostic** 双视角网络：① **Ray Module** 估计每像素光线方向；② **Cross‑view Module** 预测径向距离与相对姿态；③ **Ray‑Aware Global Alignment** 用于全局姿态/尺度统一。 | 多摄像头模型数据集（全景、鱼眼、针孔） | 在姿态估计与重建精度上树立 **SOTA**，实现对非针孔相机的即插即用。 |
| **[129]** | **FontCrafter** | **Element‑driven** 字体生成：将风格元素（object / amorphous）作为视觉上下文，使用 **In‑context Generation**+**CMA**（Context‑aware Mask Adapter） 进行像素级风格迁移；辅以 **Attention Redirection** 防止笔画幻觉。 | 自建 **ElementFont** 大规模元素‑字体数据集 | 在零样本字体生成中保留结构 & 纹理细节，支持风格混合。 |
| **[130]** | **GeoFlow** | **Iterative Flow Prediction**：在 **Cross‑View Geolocalization** 中预测位移向量；采用 **Iterative Refinement Sampling**，在推理时对大量假设进行“流动”收敛。 | KITTI、VIGOR 基准 | 实时（29 FPS）且定位精度具竞争力，突破精度‑速度权衡。 |

> **科普说明**  
> - **卫星图像匹配** 与普通相机不同：卫星一次只拍摄地面的一行，导致视角与针孔相机模型不匹配。EpiMask 通过几何约束让网络只在可能的匹配区域搜索，从而显著提升配准质量。  
> - **NeRF 与 Gaussian Splatting** 本质是把 3D 场景表示成可微分的体素或高斯点；4DGS360 在此基础上加入 **全局 3D 初始化**，解决了只能看到的视角导致的洞穴（holes）问题。  
> - **频域正则化**（如 FSCE、SHARP）通过把图像转换到频率空间来强化结构信息，类似于在噪声中寻找规律的“频谱警察”。  

---

### 2️⃣ 医学影像、临床 AI 与跨模态学习  

| # | 论文 | 任务 & 方法亮点 | 数据/实验 | 关键结果 |
|---|------|----------------|-----------|----------|
| **[2]** | **ALADIN** | 从 **CLIP** 冻结老师蒸馏到轻量学生；使用 **Scene‑Aware Prompt Generator** 生成图像特定软提示；**属性‑局部对齐** 与 **跨模态对比/关系蒸馏**；结构化属性描述由 **Multimodal LLM** 产生。 | Market‑1501、DukeMTMC‑reID、MSMT17 三大 ReID 数据集 | 超越 CNN/Transformer/CLIP 基线，提升解释性与跨域鲁棒性。 |
| **[6]** | **Parameter‑efficient Prompt Tuning for WSI** | 将 Prompt 参数化为 **Text Encoder 中的 Scale‑Shift**，显著降低可训练参数；**软层级文本引导** 替代硬实例过滤，保留低对齐实例。 | 乳腺、肺、卵巢癌 WSI 病理数据 | 分类提升分别 **+10.9 %、+7.8 %、+13.8 %**；参数量下降 5–18 %。 |
| **[15]** | **CataractSAM‑2** | 在 **Segment Anything Model 2** 基础上进行 **域适配**，针对白内障手术视频实现实时语义分割；配合 **稀疏提示 + 视频蒙版传播** 的交互标注工具。 | 白内障手术视频（实时） + Glaucoma Trabeculectomy 零样本测试 | 真实手术场景中实现高精度、实时分割，并公开模型/标注工具。 |
| **[22]** | **PGR‑Net** | 引入 **空间先验 (Prior‑Guided ROI)**：基于肿瘤出现概率的 **Top‑K ROI** 决策；使用 **WinGS‑ROI**（多窗口高斯‑空间衰减）生成中心强化的引导图；搭配 **RetNet** 主干。 | BraTS‑2019/2023、MSD Task01 | Dice 分别 **89.02% / 91.82% / 89.67%**，仅 8.64 M 参数。 |
| **[24]** | **SparseVoxelDet** |
