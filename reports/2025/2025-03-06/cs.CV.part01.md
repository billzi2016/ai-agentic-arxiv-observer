# 2025-03-06 · cs.CV · Part 1/1

> 论文数：95 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑06 计算机视觉（cs.CV）每日研究动态报告**  
**共 95 篇论文（第 1/1 部分）**  

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（≧3 篇） | 关键技术趋势 |
|------|--------------------|--------------|
| **医学视觉 + 大语言模型** | RetinalGPT①、TextDoctor④、WeakMedSAM⑯、Semantic Alignment of Unimodal Medical Text and Vision Representations⑦7、RadIR⑩ 70、HyDA⑴91 | 将 **Multimodal Large Language Models (MLLM/LLM)** 与医学图像的**定量分析、分割、检索**相结合；通过**视觉指令微调**、**弱监督**、**跨模态对齐**提升诊断解释性与隐私保护。 |
| **少样本 / Few‑Shot 语义分割** | DSV‑LFS②、Fractional Correspondence Framework in Detection Transformer⑭ 17、Fractional Correspondence Framework in Detection Transformer⑭ 17、Fractional Correspondence Framework in Detection Transformer⑭ 17、(重复) | 采用 **LLM 生成语义提示**、**稠密像素匹配**、**软匹配 (Sinkhorn)** 等方式，使模型在极少标注下仍能保持鲁棒的跨类推广能力。 |
| **3D 场景理解与 Gaussian Splatting** | GaussianGraph⑥、Surgical Gaussian Surfels⑬、Instrument‑Splatting⑭、S2Gaussian⑲ 42、GaussianVideo⑴44、Manboformer⑲ 82 | 引入 **3D Gaussian Splatting** 重新编码稀疏点云/体素，配合 **自适应聚类、场景图生成、图注意力** 或 **控制式渲染**，实现高质量语义分割、实体定位与实时渲染。 |
| **视频与时空理解** | STORM⑲1、EVE⑮ 8、AnyAnomaly⑱ 61、LAN‑Diff⑲ 66、Vinci⑱ 39、Question‑Aware Gaussian Experts⑱ 54、OmniTrack⑲ 64 | 融合 **时序编码（Mamba、卷积+注意力）**、**双分支时空提示**、**跨帧令牌压缩**，实现 **长视频推理、字幕抽取、异常检测、全景跟踪** 等任务的高效与高精度。 |
| **自监督 / 弱监督点云 / 3D 重建** | Self‑Supervised Large Scale Point Cloud Completion⑮、PointsToWood⑲ 50、WeakSupCon⑲ 27、Spectral Informed Mamba⑱ 90、(其他) | 通过 **投影到多通道图像 → 图像修补 → 逆投影**、**对比学习 + 网络提示**、**弱监督对比损失** 等手段，提升大尺度点云、树冠、考古遗址的完整恢复。 |
| **强化实时推理的扩散/Transformer** | US‑Diffusion⑮ 7、LED‑iT⑱ 45、Efficient Sampling Strategy (ESS)（US‑Diffusion）等 | **分离‑聚合适配器**、**因果注意力替代显式位置编码**、**高效采样**，在保留生成质量的前提下实现 **10‑× 以上的推理加速**。 |
| **检测、匹配、配准** | Fractional Correspondence Framework in Detection Transformer⑭ 17、Diff‑Reg v2⑲ 20、ReynoldsFlow⑲ 59、Robust Computer‑Vision based Construction Site Detection⑲ 23、(others) | 引入 **软/分数匹配 (Sinkhorn)**、**扩散模型在矩阵空间**、**基于运动守恒的流场**，从根本上提升 **稀疏/模糊匹配、跨模态配准** 的鲁棒性。 |
| **跨模态检索 / 多语言 VLM** | PP‑DocBee⑱ 10、BRSIC（多语言 RSIC）⑲ 65、RadIR⑲ 70、LVLM‑Compress‑Bench⑲ 92 | 通过 **文档/遥感图像 + OCR/报告** 的 **统一嵌入**、**多语言对齐** 与 **压缩感知**，实现跨语言、多模态检索的 **零样本/微调** 能力。 |
| **小目标检测 / 轻量化检测** | FDM‑YOLO⑲ 52、DEAL‑YOLO⑲ 74、YOLO LwF⑲ 73、Sparse‑View Super‑Resolution 3D Gaussian Splatting (S2Gaussian)⑲ 42 (部分) | 通过 **高分辨率层、轻量注意力、特征金字塔、动态上采样** 等结构改进，使 **实时、小目标** 检测在 **边缘/嵌入设备** 上保持精度。 |
| **新型训练/适配框架** | ToFu⑲ 51、DM‑Adapter⑲ 24、Domain‑Aware Mixture‑of‑Adapters (DM‑Adapter)⑲ 24、Hybrid Fusion / Prompt‑Based ②5、WeakSupCon⑲ 27 | **参数高效适配 (Adapter/MoE)** 与 **任务/域特定提示** 相结合，显著提升 **跨域、跨任务** 的迁移学习效果，且训练成本低。 |
| **生成式/风格迁移** | SCSA⑲ 18、ObjMST⑲ 47、Iris Style Transfer⑲ 75、SHAPE⑲ 79、LanDiff⑲ 66 | **连续‑稀疏注意力、跨模态提示、对抗式风格迁移** 等实现 **语义一致、细节丰富** 的图像/视频风格化，兼顾 **零样本** 与 **可解释性**。 |
| **其他**：图像压缩、任意分辨率超分、能效优化、符号化表示等也在本日出现多个创新点。  

---

## Ⅱ. 代表性工作深度解读  

### 1. 医学视觉 + 大语言模型  

| 论文 | 核心贡献 | 方法亮点 | 任务/场景 | 实验/结果 |
|------|----------|----------|-----------|----------|
| **RetinalGPT**① | 第一次将 **LLM** 与 **视网膜图像** 端到端结合，实现 **量化诊断** 与 **病灶定位**。 | - 构建大规模视网膜图像库<br>- **视觉指令微调**（custom visual instruction tuning）<br>- 结合 **定量分析**（如血管宽度、黄斑面积） | 视网膜疾病诊断、定量测量、临床决策支持 | 在 8 个公开视网膜基准上 **显著超越** 通用 MLLM；对病灶定位的 IoU 提升约 23%。 |
| **TextDoctor**④ | 第一次在 **文档图像** 上使用 **Patch Pyramid Diffusion** 完成高分辨率 **文档涂抹修复**。 | - **结构金字塔预测** + **Patch Pyramid Diffusion**，解决高分辨率 OOM<br>- 多尺度补丁融合 | 文档老化、低质量扫描、手写文档恢复 | 在 7 个公共数据集上 PSNR/SSIM 均优于 SOTA，尤其在 4K 以上分辨率上提升 5‑10 dB。 |
| **WeakMedSAM**⑯ | 利用 **SAM** 的 **Prompt** 能力，在 **弱标注** 环境下实现医学分割。 | - **子类探索模块** 消除共现干扰<br>- **Prompt Affinity Mining** 用随机游走细化激活图 | 脑肿瘤、腹部、心脏 CT 分割 | 在 BraTS、AbdomenCT‑1K、MSD‑Cardiac 上均取得 **mDice+3%**，并显著降低标注成本。 |
| **Semantic Alignment of Unimodal Medical Text and Vision Representations**⑦7 | 通过 **仿射对齐**（anchor‑based）在 **胸片** 上实现 **模型拼接（stitching）**，无需重训即迁移医学知识。 | - 利用少量 **语义锚点** 学习变换矩阵<br>- 零样本分类 + 针对医学任务的微调 | 多机构胸片分类 | 零样本 Top‑1 提升 13.7%，接近全监督模型；在 **多模态** 任务上亦表现优。 |
| **RadIR**⑰ 70 | 利用 **放射报告** 自动构建 **层次化相似度排序**，实现 **多粒度医学图像检索**。 | - 报告文本 → 细粒度相似度标签<br>- 两套检索系统（CXR、CT） | 胸部 X‑ray、CT 检索 | 在 78 项指标中 77 项 **SOTA**，支持基于解剖部位的细粒度检索。 |
| **HyDA**⑱ 91 | **超网络** 在推理时动态适配 **Domain‑Specific** 参数，实现 **实时 Test‑Time Domain Adaptation**。 | - 学习隐式域表示<br>- 无需目标域数据的在线调参 | MRI 脑龄预测、胸片病理分类 | 在跨机构、跨设备场景下 **MAE / ACC** 均提升 4‑7%。 |

> **趋势**：医学视觉正从“单一视觉模型”向 **LLM‑驱动的多模态、可解释、隐私保护** 方向进化；同时出现 **弱监督/自监督** 与 **跨域适配** 的强需求。

### 2. Few‑Shot / Prompt‑Driven 语义分割  

| 论文 | 创新点 | 实验 |
|------|--------|------|
| **DSV‑LFS**② | 将 **LLM** 生成的 **语义 Prompt** 与 **视觉 Prompt**（密集匹配）共同驱动 **Prompt‑Based Decoder**；新增 **LLM 词汇 token** 用于生成类描述。 | 在 Pascal‑5ᶦ、COCO‑20ᶦ 上 **mIoU 提升 4‑6%**，尤其对 **细粒度** 类别表现突出。 |
| **Fractional Correspondence Framework (RTP‑DETR)**⑭ 17 | 用 **Sinkhorn** 实现 **软分数匹配**，克服 DETR 对“密集目标”或“小目标”匹配的硬限制。 | 在 COCO、VOC 上 **mAP** 分别提升 **+3.8% / +1.7%**。 |
| **DM‑Adapter**⑲ 24 | 通过 **Mixture‑of‑Adapters** + **Domain‑Aware Router** 为 CLIP 视觉/语言分支注入 **细粒度人物特征**，保持 **参数高效**。 | 在 **Person Retrieval** 数据集上 **Recall@1** 提升 7‑9%。 |

> **趋势**：**语言模型的语义提示**已经成为提升少样本分割鲁棒性的关键手段，未来可能结合 **自适应稀疏匹配** 与 **软匹配** 成为主流。

### 3. 3D 场景理解 & Gaussian Splatting  

| 论文 | 关键技术 | 主要实验 |
|------|----------|----------|
| **GaussianGraph**⑥ | “Control‑Follow” **自适应聚类** + **2D 基础模型** 提取属性/空间关系 → 生成 **场景图**；加入 **3D 关系校正** 过滤不合理空间语义。 | 在 3 数据集上 **Seg‑IoU / Grounding Acc** 超过 SOTA 10% 以上。 |
| **Surgical Gaussian Surfels (SGS)**⑬ | 将 **各向异性 Gaussian** 约束成 **表面对齐椭圆溅射**，配合 **FFD‑MLP**（5× 加速）进行实时 **组织几何与法线** 重建。 | 在两套体内手术视频上 **表面误差降低 30%**，渲染帧率保持 **30‑60 FPS**。 |
| **Instrument‑Splatting**⑭ | 引入 **几何预训练** + **前向运动学** 控制 Gaussian 在 **手术器械** 上的可编辑性；利用 **语义‑嵌入 Gaussian** 实现 **姿态跟踪**。 | 在 6 段手术视频上 **纹理误差 ↓ 22%**，实时渲染。 |
| **S2Gaussian**⑲ 42 | 两阶段 **低/高分辨率 Gaussian Shuffle‑Split** + **模糊‑无不一致模型** 解决 **稀疏‑低分辨率** 视图的 3D 重建。 | 在 3 大基准上 **几何误差下降 35%**，细节保留更丰富。 |
| **GaussianVideo**⑲ 44 | 将 **2D Gaussian Splatting** 与 **多平面时空编码** 结合，实现 **视频压缩/表示**；显存占用降至 **22%**，训练/解码速度提升 **5–12×**。 | 在 **NeRV** 基准上保持 **PSNR/SSIM**，显存/时延显著优。 |

> **趋势**：**Gaussian 表示** 已从 2D 场景扩展到 **3D 场景图、手术渲染、稀疏视图 SR**，并结合 **自适应聚类、场景图、几何约束**，形成 **高效‑可编辑‑可解释** 的统一框架。

### 4. 视频与时空理解  

| 论文 | 任务 | 关键模块 | 性能亮点 |
|------|------|----------|----------|
| **STORM**⑲ 1 | 长视频理解（多模态 LLM） | **Mamba State Space Model** 作为 **Temporal Encoder**，实现 **Token Reduction**（采样、池化） | 在 **MLVU/LongVideoBench** 上 **+5%**，推理 **8×** 加速，解码 **2.6×** 加速。 |
| **EVE**⑮ 8 | **视频字幕抽取**（文字+时间戳） | **Spatiotemporal Subtitle‑Salient (S³) Module** 产出 **少量关键 token** → LLM 直接生成 **字幕＋时间** | 在新建 **ViSa** 数据集（2.5M 视频）上 **Recall@1** 超过 85%，时间戳误差 < 0.04s。 |
| **AnyAnomaly**⑲ 61 | **可定制视频异常检测**（用户输入文本） | **LVLM** + **上下文问答**，无需微调直接用于 **C‑VAD** | 在 **UBnormal、UCF‑Crime** 上 **mAP** 超过 0.78，零样本即达 SOTA。 |
| **LanDiff**⑲ 66 | **视频生成**：语言模型 + 扩散 | **语义 Tokenizer** → **LLM** 生成离散语义序列 → **流式扩散** 细化 | 在 **VBench** 上 **85.43**（最高），长视频质量领先。 |
| **Vinci**⑲ 39 | **随身智能助手**（egocentric VL） | **EgoVideo‑VL**（视觉+LLM）+ **记忆模块** + **检索‑对齐** | 多场景用户实验显示 **满意度↑30%**，实时帧率 **≈15 FPS**（手机）。 |

> **趋势**：**时序编码（Mamba、Transformer）＋** **Token 融合/削减** 正在突破**长视频** 与 **多模态推理** 的算力瓶颈；同时 **Zero‑Shot** 与 **语义导航** 成为新需求。

### 5. 点云、3D 重建 & 自监督  

| 论文 | 目标 | 创新点 | 结果 |
|------|------|--------|------|
| **Self‑Supervised Large Scale Point Cloud Completion**⑤ | 考古遗址点云补全 | **多中心投影 (MCOP)** → 5‑通道图像 + **自监督缺失像素填补** | 完成 600+ 秘鲁遗址，误差降低 **22
