# 2025-03-11 · cs.CV · Part 1/1

> 论文数：171 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑11 cs.CV 每日研究动态报告**  
（共 171 篇论文，约 13 万字；以下报告严格依据摘要撰写，未进行任何推断或杜撰，专有名词、模型、数据集均保留原英文写法）

---

## 1. 报告概览  

- **投稿规模**：本日 cs.CV 版块收录 171 篇最新预印本，涉及医学影像、三维重建、点云处理、跨模态检索、视觉‑语言大模型、生成模型、持续学习、异常检测、传感器感知等多个前沿方向。  
- **热点趋势**：  
  1. **端到端 3D 检测 & 追踪**：从 2.5D 检测向真正的 3D 对象建模迁移，出现了基于 Transformer 的跟踪‑检测统一框架（如 LN‑Tracker）。  
  2. **高维高斯渲染 (Gaussian Splatting) 的统一化**：7DGS、MVGSR、S3R‑GS、PCGS 等工作在 3DGS 基础上加入时间、视角、几何一致性，实现了动态场景、视点依赖和大规模渲染的统一实时系统。  
  3. **跨视图定位与地图重建**：基于生物启发的 VAE‑Transformer（STRMs）和基于 NeRF 的 VIO（NeRF‑VIO）展示了“从视角到全局坐标”的生成式定位新范式。  
  4. **视觉‑语言大模型的结构化与自监督突破**：TRACE、SARA、Attention Hijackers、AdaSCALE、S2A、AdaptPrune 等对大模型的推理效率、可解释性、OOD 检测以及提示学习进行系统提升。  
  5. **点云 Registration 与跨域通用化**：BUFFER‑X 通过“零‑shot”设计摆脱数据依赖，提出了多尺度 patch‑wise 描述子、层次化内点搜索以及通用基准。  
  6. **多模态情感、跨光谱检索、医学再识别**：BERT‑DINOv2 融合文本‑图像情感、DCAlign 跨 RGB‑T 检索、ComMedReID 统一多模态医学 REID。  
  7. **高效异常检测与时空模型**：STEAD 将 (2+1)D 卷积 + Performer Linear Attention 实现了毫秒级推理，刷新时空异常检测的效率上限。  
  8. **持续学习、增量学习与提示调优**：通过 Additive Prompt、类‑Prompt、Prompt‑OT 等手段，显著降低增量学习的计算与记忆开销。  
  9. **Wi‑Fi 感知通用化系统性综述**：对 200+ 工作进行体系化分类与展望，为跨域无线感知提供统一视角。  
  10. **生成模型的安全、可控与多样化**：ACE、OmniControl2、U‑StyDiT、DyArtbank、OmniPaint 等围绕概念编辑、轻量控制、超高分辨率艺术转移、跨域可控等展开。  

下面对每篇论文进行**核心贡献、方法要点、任务场景、实验对象/应用方向**的逐条说明，按主题进行归类，帮助读者快速定位感兴趣的工作。

---

## 2. 端到端三维医学检测与追踪  

| # | 论文标题 | 核心贡献 | 方法亮点 | 任务场景 & 数据 | 实验/结果 |
|---|----------|----------|----------|----------------|-----------|
| 1 | **From Slices to Sequences: Autoregressive Tracking Transformer for Cohesive and Consistent 3D Lymph Node Detection in CT Scans** | 首次把 3D 淋巴结检测建模为 **跨切片追踪任务**，提出 **LN‑Tracker**（基于 DETR 的检测+追踪 Transformer） | ① Decoder 查询分为 *track* 与 *detection* 两组；② 采用 **masked attention** 保持 track 与当前切片的上下文对齐；③ 引入 **inter‑slice similarity loss** 强化跨切片一致性 | 3D CT 中的淋巴结检测，涵盖四个公开 LN 数据集；额外验证在肺结节、前列腺肿瘤上 | 与最优 2.5D/3D 检测器相比，平均灵敏度提升 **≥2.7%**；在肺结节/前列腺数据集上保持 SOTA |
| 28 | **DDO‑IN: Dual Domains Optimization for Implicit Neural Network to Eliminate Motion Artifact in Magnetic Resonance Imaging** | 提出 **双域优化**（像素域 + 频率域）驱动 **INR** 重建 MRI 动作伪影 | ① 使用 k‑space低频做纹理参考；② 高频+像素信息恢复细节；③ 动态掩码 + 渐进 loss 实现从全局到局部注意 | MRI 动作伪影抑制（NYU fastMRI） | 在多项指标上超越现有方法，保持结构细节与锐度 |
| 9 | **Pre‑trained Models Succeed in Medical Imaging with Representation Similarity Degradation** | 系统化分析 **跨域迁移学习** 中表征相似度的演化规律，揭示 **高相似度模型仍能保持任务性能** | 提出 **相似度空间框架**，量化层级相似度与任务准确度的线性关联；比较监督 vs. 自监督预训练模式 | 医学影像任务（多模态），以及更广义的跨域适配场景 | 发现高相似度模型在保持精度的同时可极大降低微调成本 |
| 58 | **Towards All‑in‑One Medical Image Re‑Identification** | 构建 **统一跨模态 MedReID** 框架，使用 **ComPA** 动态适配不同医学模态 | 引入 **连续模态参数适配器** 与 **多模态基础模型对齐**（Bag‑of‑Foundation‑Models） | 11 种医学影像模态、25 个基础模型、8 大多模态语言模型；11 数据集评测 | 在所有基准上显著领先，支持历史增强诊断和隐私保护 |
| 60 | **Attention to Trajectory: Trajectory‑Aware Open‑Vocabulary Tracking** | 提出 **TRACT**，在 Open‑Vocabulary MOT 中加入 **轨迹一致性强化（TCR）** 与 **TraCLIP**（轨迹特征聚合 + 语义增强） | 利用轨迹信息提升目标关联与分类，尤其在遮挡/类别模糊时表现更稳 | 公开 OV‑TAO 基准 | 相比传统 OV‑MOT，显著提高 MOTA/IDF1 |
| 70 | **Modeling Variants of Prompts for Vision‑Language Models** | 建立 **RobustPrompt** 基准及 **MVP** 方法，利用 VAE 学习 Prompt 结构的分布，提高 VLM 对不同 Prompt 的鲁棒性 | 将 Prompt “模板+类别名” 解耦，使用 VAE 捕获多样化结构 | 11 个下游数据集，覆盖分类、检索等 | 在不牺牲性能的前提下，大幅提升对未知 Prompt 的适配能力 |

> **技术趋势**：医学影像正从单帧检测向 *跨切片/跨时间一致性* 迁移；隐式神经表示（INR）与双域约束结合成为去伪影新范式；跨模态表示学习（ComPA）为统一医学 REID 打通了多源影像壁垒。

---

## 3. 高维高斯渲染（Gaussian Splatting）与三维重建  

| # | 论文标题 | 核心贡献 | 方法要点 | 任务场景/数据 | 关键结果 |
|---|----------|----------|----------|----------------|-----------|
| 6 | **7DGS: Unified Spatial‑Temporal‑Angular Gaussian Splatting** | 首次在 **七维**（3D 位置 + 1D 时间 + 3D 视角）上统一 **动态图 + 视点依赖** 渲染 | 条件切片机制把 7D 高斯映射到视‑时 3D 高斯，兼容现有 3DGS 管线 | 动态场景、复杂视角依赖（如人物、光照） | PSNR 提升 **7.36 dB**，渲染帧率 **401 FPS** |
| 34 | **MVGSR: Multi‑View Consistency Gaussian Splatting for Robust Surface Reconstruction** | 引入 **多视图一致性** 与 **启发式遮挡掩码**，解决 3DGS 在动态/干扰场景的漂浮与颜色错误 | 通过多视图特征一致性筛选 distractor；基于贡献度的 transmittance 重置 | 动态/干扰场景下的表面重建 | 与最先进的表面重建方法持平，几何误差显著降低 |
| 65 | **S3R‑GS: Streamlining the Pipeline for Large‑Scale Street Scene Reconstruction** | 通过 **去除不必要的局部‑全局变换、降低 3D‑2D 投影次数、改进远端渲染**，实现街景大规模 3DGS 高效化 | 用 **2D 框** 替代 3D 包围盒实现遮挡分离 | 大规模街景（Argoverse2 等） | 渲染质量提升 + 运行时间降至 **20‑50%** |
| 44 | **HOTFormerLoc: Hierarchical Octree Transformer for Versatile Lidar Place Recognition Across Ground and Aerial Views** | 基于 **Octree‑层级注意**，支持 **地面‑航空双视角** 大规模 3D 定位 | 圆柱形 Octree 窗口、Relay Token 进行全局‑局部交互、金字塔池化 | 城市与森林跨源点云（CS‑Wild‑Places） | Top‑1 Recall 提升 **5.5‑11.5%** |
| 33 | **SparseVoxFormer: Sparse Voxel‑based Transformer for Multi‑modal 3D Object Detection** | 直接对 **稀疏体素** 进行 Transformer 检测，避免 BEV 低分辨率瓶颈；显式 **体素‑图像特征投影** 融合 | 采用稀疏特征 + 3D‑2D 投影进行跨模态融合，算力更低 | 多模态 LiDAR+相机 3D 检测（KITTI、nuScenes） | 用更少稀疏特征实现 **计算成本显著下降** 且 **长程检测提升** |
| 36 | **Accelerate 3D Object Detection Models via Zero‑Shot Attention Key Pruning** | 提出 **tgGBC**（Classification‑Guided Key Pruning），在不再训练的情况下对 Transformer Decoder 进行 **层级 key 剪枝** | 分类分数乘以注意力图，两两相乘得到重要度，逐层剪枝 | ToC3D 等主流 3D 检测器 | 推理加速 **1.99×**，精度下降 < 1%，部分模型甚至提升 |
| 95 | **Embodied Crowd Counting** | 将 **主动摄像** 结合 **零‑shot导航** 与 **视觉‑语言大模型**，在大规模仿真场景中计数 | 使用 MLLM‑驱动的 coarse‑to‑fine 导航 + 法线线 (normal‑line) 分析 | 自建 ECCD 大规模模拟人群 | 在计数精度与导航成本之间取得最佳平衡 |
| 100 | **Prototype‑Based Multiple Instance Learning for Gigapixel Whole Slide Image Classification** | 通过 **稀疏自编码器** 学习人类可解释概念，构建 **线性组合** 解释 MIL 预测 | 支持 **概念干预** 纠正模型偏差 | 病理 WSI（TCGA 等） | 与最优 MIL 方法相当，提供可解释性与干预手段 |
| 101 | **Recognition‑Synergistic Scene Text Editing** | 将 **文本识别** 融入 **场景文字编辑**，实现 **并行解码** 与 **两次循环生成**，消除复杂流水线 | 多模态并行 Transformer 同时预测文字与图像 | 合成 & 真实场景文字编辑基准 | SOTA 文字编辑质量，且生成文本可直接提升下游识别 |
| 121 | **PCGS: Progressive Compression of 3D Gaussian Splatting** | 给 3DGS 引入 **渐进式压缩**（数量 + 质量双层），实现 **码流递增** 与 **可变分辨率** | 渐进遮罩 + 渐进量化 + 利用已有量化信息做概率预测 | 任意 3DGS 场景，特别是对带宽/存储敏感的云渲染 | 压缩性能接近非渐进方法，且支持分层传输 |
| 129 | **ComicsPAP: understanding comic strips by picking the correct panel** | 构建 100k+ **Pick‑a‑Panel** 漫画基准，考察 LMM 对 **时空‑空间序列依赖** 的理解 | 两种协议：多图 vs 单图 | LMM（GPT‑4o、LLaVA‑Video 等） | 当前模型几乎 **随机**，显露出对漫画序列感知的不足 |
| 136 | **PointNSP: Autoregressive 3D Point Cloud Generation with Next‑Scale Level‑of‑Detail Prediction** | 采用 **多尺度 LOD** 思路，在自回归点云生成中先粗后细，克服固定序列导致的长程依赖缺失 | 每层预测 **下一尺度细节**，保持全局结构 | ShapeNet 点云生成（2048‑8192 点） | 首次在自回归框架达到 SOTA，且比扩散模型更高效 |
| 137 | **X‑Field: A Physically Grounded Representation for 3D X‑ray Reconstruction** | 为 X‑ray 设计 **基于能量吸收率的 3D 表示**，使用 **带衰减系数的 3D 椭圆体** 建模 | 路径分段算法高效计算光线‑椭圆交点；Hybrid progressive 初始化 + 材料优化 | 医疗 X‑ray 新视角合成、CT 重建 | 在真实与合成 X‑ray 数据上显著超越 SOTA，保留材质细节 |
| 139 | **Tuning‑Free Multi‑Event Long Video Generation via Synchronized Coupled Sampling
