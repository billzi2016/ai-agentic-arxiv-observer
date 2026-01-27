# 2026-01-26 · cs.CV · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑26 cs.CV 研究动态报告  
**报告撰写人： arXiv 学术舆情分析师**  

---

## Ⅰ 总体概览  

本日 **cs.CV**（计算机视觉）板块共收录 **74 篇** 预印本文献，涵盖 **高光谱图像分类、场景文本检测、视频理解与异常检测、长时程视觉‑语言模型、医学影像智能化、三维几何与配准、生成式视觉模型、资源受限大规模图像处理** 等八大热点方向。  
从方法创新、任务场景、实验平台以及对行业应用的潜在影响来看，本文献呈现出以下几大趋势：

| 热点方向 | 关键技术关键词 | 代表性创新点 |
|----------|----------------|--------------|
| **1 高光谱图像分类 & 跨域学习** | 半监督学习、超像素标签传播、边缘感知；自监督光谱‑空间 Transformer；轻量化边缘计算 | **EASLP + DREPL**（论文 [1]）有效抑制边界标签扩散；**S2Former + DAFT**（[2]）实现无源标签跨域适配；**AI‑edge 轻量框架**（[45]）在卫星上实现 “few‑shot” 分类 |
| **2 场景文本检测 & 高效检测** | Band‑pass‑filter‑模仿、特征‑过滤对、REU、FPU、特征解耦 | **Text‑Pass Filter**（[3]）直接分割任意形状文字，摆脱 shrink‑mask 扩张的细节损失；**YOLO‑DS**（[10]）通过 **Dual‑Statistic Synergy** 对通道均值 / 峰均差进行解耦，提高小目标检测精度 |
| **3 视频理解 & 异常检测** | 前向一致学习、跨帧预测、时间扩散、长时程空间推理 | **FoGA**（[7]）在仅 2 M 参数下实现 155 FPS 的前向一致异常检测；**EGAgent**（[8]）基于实体‑场景图的长时程检索；**Self‑refining Video Sampling**（[46]）把生成器自视为去噪器，实现迭代细化 |
| **4 多模态视觉‑语言模型（VLM）** | 检索增强生成、关键词引导、跨模态对齐、视觉‑语言推理 | **QualiRAG**（[14]）通过训练‑免费 RAG 让大模型直接进行细粒度质量解释；**MPS‑CLIP**（[12]）利用 LLM‑抽取关键词 + SamGeo 进行细粒度遥感检索；**DisasterInsight**（[39]）提供灾害评估指令集并用 LoRA 微调提升实用度 |
| **5 医学影像 AI 与因果/公平/质量评估** | 因果表征、图像‑语言大模型、跨模态对齐、可解释不确定性 | **LungCRCT**（[6]）通过图自动编码器学习肺癌因果表征，实现 93.91 % AUC；**OrthoFoundation**（[19]）用 1.2 M 膝关节影像预训练得到跨解剖通用模型；**Fair‑Eye Net**（[38]）加入公平约束，显著降低种族误诊差异 |
| **6 3D 几何与配准** | 流匹配、结构感知 PnP、投影选择、神经皮层映射 | **HomoFM**（[15]）把 flow‑matching 引入同伦化同伦映射，实现跨域鲁棒同位形估计；**TempDiffReg**（[9]）用时间扩散捕捉血管变形，实现 0.51 mm MAE；**NC‑Reg**（[68]）用神经皮层特征实现 30× 加速的刚性配准 |
| **7 生成式模型与智能控制** | 代理式推理、可微渲染、适配器合并、交互式滑动 | **GenAgent**（[41]）把工具调用、反思回路装进多轮对话，实现文本‑图像生成的自适应迭代；**GimmBO**（[47]）通过偏好贝叶斯优化交互式合并扩散适配器；**SwipeGen**（[24]）利用量化的 swipe 维度生成近人类的 GUI 拖拽 |
| **8 大规模/资源受限图像处理** | 零训练前向框架、流式切片、显存压缩、跨域自监督 | **Larger‑than‑Memory**（[34]）提供 DSL 让超大体积（PB 级）图像流式处理实现近线性 I/O；**Complex‑Valued kViT**（[33]）在 k‑Space 直接分类，显存下降 68 ×；**PPISP**（[26]）把相机 ISP 物理模型嵌入可微渲染，提升新视角颜色一致性 |

以下将 **按方向逐篇** 详细阐述每篇论文的核心贡献、技术要点、实验设置及其意义，帮助非专业读者快速把握当日研究动向。

---

## Ⅱ 热点方向详细解读  

### 1️⃣ 高光谱图像分类 & 跨域学习  

| 编号 | 题目 | 核心贡献 & 方法 | 任务/场景 | 实验/数据 | 亮点 |
|------|------|----------------|----------|----------|------|
| **[1]** | **Semi‑Supervised Hyperspectral Image Classification with Edge‑Aware Superpixel Label Propagation and Adaptive Pseudo‑Labeling** | - **EASLP**：在超像素层面加入 **edge intensity penalty** 与 **邻域校正**，抑制边界标签泄漏。<br>- **DREPL**（Dynamic Reliability‑Enhanced Pseudo‑Label Framework）：结合 **Dynamic History‑Fused Prediction (DHP)** 与 **Adaptive Tripartite Sample Categorization (ATSC)**，实现伪标签随时间平滑、分层利用易/难样本。 | 半监督 HSI 分类（标注成本高） | 四个公开基准（如 Indian Pines、Pavia University） | 同时在空间与时间上提升标签一致性，显著降低伪标签波动。 |
| **[2]** | **Cross‑Domain Transfer with Self‑Supervised Spectral‑Spatial Modeling for Hyperspectral Image Classification** | - **S2Former**：双分支 **Spatial‑Spectral Transformer**，通过 **bidirectional cross‑attention** 实现光谱‑空间协同。<br>- **Frequency Domain Constraint (FDC)**：利用 rFFT 与高频幅值损失保持频域细节。<br>- **DAFT**：教师‑学生蒸馏对齐语义演化轨迹，实现 **few‑shot** 目标域适配。 | 跨域 HSI 分类（无源标签） | 四个数据集，目标域仅 5‑10% 标注 | 在跨域分布漂移下保持稳定精度，证明自监督可完全摆脱源域标签。 |
| **[45]** | **AI‑enabled Satellite Edge Computing: A Single‑Pixel Feature based Shallow Classification Model for Hyperspectral Imaging** | - **两阶段像素级标签传播**：仅使用 **单像素光谱特征**（不依赖空间结构），实现 **few‑shot** 分类。<br>- **Sparse‑graph闭式解** 替代迭代优化，极大降低计算。 | 卫星端实时 HSI 分类（灾害监测） | 自建少样本实验，显示在资源受限卫星平台上可做到 **<1 s** 推理 | 完全摆脱深度网络的空间需求，开启 **边缘 AI** 在高光谱领域的可能。 |

**趋势解读**：  
- **空间先验 + 动态伪标签** 成为半监督 HSI 关键；  
- **光谱‑空间 Transformer** 与 **频域约束** 为跨域自监督提供新思路；  
- **极端轻量 / 单像素** 方案表明在卫星边缘计算环境中，**不需要卷积网络** 也能实现可靠分类。  

---

### 2️⃣ 场景文本检测与高效目标检测  

| 编号 | 题目 | 核心贡献 & 方法 | 任务/场景 | 实验/数据 | 亮点 |
|------|------|----------------|----------|----------|------|
| **[3]** | **Text‑Pass Filter: An Efficient Scene Text Detector** | - 受 **band‑pass filter** 启发，用 **Feature‑Filter 对** 为每条文本构造专属过滤器，实现 **直接全文本分割**。<br>- **REU**（Reinforcement Ensemble Unit）放大过滤器感受野；<br>- **FPU**（Foreground Prior Unit）提升前景‑背景区分。 | 任意形状文字检测 | ICDAR‑2015、Total‑Text 等多套基准 | 可自然分离粘连文字，推理时无需复杂解码，实时性显著提升。 |
| **[10]** | **YOLO‑DS: Fine‑Grained Feature Decoupling via Dual‑Statistic Synergy Operator for Object Detection** | - **Dual‑Statistic Synergy Operator (DSO)**：同步建模 **通道均值** 与 **峰‑均差**，实现特征解耦。<br>- **Dual‑Statistic Synergy Gating (DSG)** 与 **Multi‑Path Segmented Gating (MSG)** 轻量化门控。 | 单阶段目标检测（尤其小/稠密目标） | MS‑COCO 多尺度模型（N‑X） | 在保持 YOLOv8 轻量性的同时，AP提升 1.1‑1.7%，仅导致 **<2 ms** 延迟增长。 |
| **[49]** | **EFSI‑DETR: Efficient Frequency‑Semantic Integration for Real‑Time Small Object Detection in UAV Imagery** | - **DyFusNet**：频率‑空间统一融合网络，可动态加权高频细节。<br>- **ESFC**：低成本深层语义抽取。<br>- **FFR** 保留细粒度浅层特征。 | UAV 小目标检测（VisDrone、CODrone） | 188 FPS（RTX 4090） | 在小目标 AP
