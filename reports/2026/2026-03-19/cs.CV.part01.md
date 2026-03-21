# 2026-03-19 · cs.CV · Part 1/1

> 论文数：134 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑19 cs.CV 当日研究动态报告  

**数据来源**：本日收录的 134 篇论文（标题 + 摘要）。  
**报告原则**：全部依据摘要原文撰写，专有名词、模型/数据集名称均保持原英文不翻译；不进行任何未在摘要中出现的推断或捏造；尽可能覆盖每篇论文的核心贡献、方法亮点、实验任务及数据集。

---

## Ⅰ 热点方向概览

| 方向 | 论文数量 | 主要研究问题 |
|------|----------|---------------|
| **视觉语言模型（VLM）对视觉 grounding、推理及安全的评估** | 15 | 视觉‑语言模型是否真正利用视觉信息、是否能进行可靠的诊断推理、是否能识别游戏中的人类参与度、空间关系推理、计数电路、异常检测等。 |
| **4D/3D Gaussian Splatting 与实例分解、在线映射** | 8 | 通过 4DGS / 3DGS 实现高质量渲染、实例分解、长期轨迹、在线全景映射、记忆化重建、几何一致性。 |
| **合成数据、数据增强与跨域/少样本检测** | 9 | 使用可控 diffusion、diffusion‑based 量化、伪标签、synthetic‑data‑augmentation、跨域少样本检测、目标域“散光”问题等。 |
| **医学影像/检测/诊断的跨模态建模** | 15 | 大规模皮肤病诊断、乳腺、前列腺、病理影像基因表达估计、医学图像质量评估+修复、精准彩色编辑、肺部/脑部 PET↔MRI 翻译等。 |
| **视频生成、压缩、时空一致性** | 11 | Efficient Video Diffusion、Sparse‑Information Transmission、Training‑free Sparse Attention、Orthogonal‑View 图形引导、3D 几何一致性度量等。 |
| **新颖的注意力/Transformer 结构** | 9 | HAViT、FILT3R、Temporal‑Quadruple‑Pattern‑Matching、CausalVAD、SEAR、Adaptive‑Auxiliary‑Prompt‑Blending、Sparse‑Embedding‑Modulation、历史注意力、Kalman‑style 状态过滤等。 |
| **任务‑特定的几何/运动建模** | 7 | 轨迹‑驱动视频推理、光谱‑引导噪声表、点云先验 3D 生成、Motion‑o、Motion‑Chain‑of‑Thought、3‑D Gaussian‑Splatting 持续记忆、姿态‑感知接触感知。 |
| **多模态对齐、检索、解释** | 8 | 解释性前列腺癌检测、自然语言解释的弱监督、结构化文本‑图像对齐、Zero‑Shot Sim2Real、视觉‑语言对齐的 OOD 检测、Causal 训练、交叉‑模态上下文学习等。 |
| **更高效的模型压缩与量化** | 4 | SynQ 零‑shot量化、Efficient Video Diffusion、Mixed‑Precision Video Diffusion、PCA‑style Quantization、SVD‑style 参数压缩等。 |
| **机器人/嵌入式视觉** | 5 | AndroTMem 长程 GUI 记忆、OnlinePG 在线 3D Panoptic Mapping、SR‑Nav 空间关系导航、HO​MEY 房产风险检测、GSMem 持续 3D 记忆等。 |
| **其它** | 5 | 牙齿、指纹、手‑对象交互重建、纹理编辑、快速 3D 服装生成、etc. |  

可以看到，**视觉语言模型的 grounding 与可靠性**、**Gaussian Splatting 的几何/实例扩展**、**医学多模态模型的质量评估与诊断**、以及**视频生成/压缩的高效时空一致性** 是本日最活跃的研究热点。

下面将 **按主题** 对代表性工作进行细致梳理，随后列出 **各方向的趋势与新颖方法**，并给出 **每篇论文的核心要点**（在章节 “论文逐条概览” 中）。

---

## Ⅱ 代表性工作深度解读  

### 1️⃣ 视觉语言模型（VLM）与视觉 grounding  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|----------|----------|--------------|
| **[1] To See or To Please** | 首次系统化诊断 VLM 是否真正使用视觉信息，引入 *三层诊断框架*（Latent Anomaly Detection、Visual Necessity Score、Competition Score）。 | 统计 **Visual Sycophancy**（72.9%样本）与 **Split Beliefs**（内部证据保留却生成幻觉答案）现象；在 9 种 VLM 与 9,000 对模型‑样本上进行 *盲视*、*噪声*、*冲突* 三类干预。 | 评估对象：Qwen‑VL 系列等；诊断指标用于 *训练‑free 选择预测* 可提升 9.5% 准确度。 |
| **[4] Mind the Rarities** | 构建 **DermCase**：26,030 对多模态图文、6,354 罕见皮肤疾病案例，附完整诊疗推理链。 | 引入 **DermLIP‑based 相似度度量** 对比诊断质量；系统评测 22 种 LVLM，展示在罕见病诊断、差分诊断、临床推理方面仍有显著缺陷。 | 任务：罕见皮肤病诊断与一步‑步推理评估。 |
| **[14] Do VLMs Understand Human Engagement in Games?** | 首次系统评估 VLM 对**玩家沉浸感**的推理能力。 | 使用 **GameVibe Few‑Shot** 数据集、六种提示策略（零‑shot、理论‑导向、检索增强）。发现 **零‑shot表现弱**，检索‑增强可提升点预测，但 **对比变化预测**仍难。 | 任务：点域沉浸度预测、对比变化预测；模型：3 种 VLM。 |
| **[25] Counting Circuits** | 通过 *视觉激活修补* 与 *HeadLens* 揭示 LVLM 中的 **计数电路**，并实现轻量化微调提升计数能力。 | 利用 **计数电路** 进行 **计数微调**（仅使用 synthetic 数据）即可在 OOD 计数基准提升 **+8.36%**，并对整体视觉推理任务提升 **+1.54%**。 | 任务：计数基准、合成/真实计数数据。 |
| **[31] HAViT** | 在 Vision Transformer 中跨层 **历史注意力** 传播，提升信息流动性。 | 通过保存并融合历史注意力矩阵（α=0.45）实现 *层间细化*；对 CIFAR‑100、TinyImageNet 提升约 **+1.3%**。 | 任务：分类（ViT）。 |
| **[32] Visual Grounding Score Guided Decoding (VGS‑Decoding)** | 针对医学 VLM **幻觉**问题，提出 **视觉依赖得分**（VGS）在解码阶段动态加权。 | 通过对比原图与失真图的 token 分布得到 VGS；在 MIMIC‑Diff‑VQA、VQA‑RAD 上提升 **+9.12%** 整体准确率，且推理仅增加 2× 开销。 | 任务：医学 VQA，模型：LLaVA‑Med、CheXagent、MedGemma。 |
| **[45] SAVeS** | 探索 **语义线索** 对 VLM 安全决策的影响。 | 构建 **semantic steering** 框架，对 VLM 输入加入受控文本/视觉/认知干预，展示安全判断极度受语义线索左右。 | 任务：安全决策评估基准。 |
| **[60] Perceptio** | 在 LVLM 中显式加入 **空间 token**（语义分割 + 深度）实现细粒度空间推理。 | 通过 **VQVAE 深度码本** 与 **SAM2** 分割 token，先生成空间 token 再回答；在 RefCOCO、HardBLINK 等基准上提升 **10.3%** 细粒度定位。 | 任务：指代分割、空间理解。 |
| **[76] SEM** | 提出 **稀疏嵌入调制**（Sparse Embedding Modulation）在 **CLIP** 隐空间中实现后置去偏。 | 利用 **Sparse Autoencoder** 将 CLIP 文本嵌入解耦成稀疏神经元，识别并调制偏见神经元，保持语义完整性。 | 任务：公平检索、零样本分类。 |
| **[96] Do VLMs Need Vision Transformers?** | 评估 **State Space Model (SSM)** 视觉骨干在 VLM 中的表现。 | 在相同 ImageNet‑1K 初始化下，SSM 骨干在 VQA 与定位任务上 **整体领先**；在检测/分割微调后仍保持竞争力且模型体积更小。 | 任务：VQA、定位、检测。 |
| **[100] Generation Models Know Space** | 利用 **视频生成模型的隐式 3D 先验** 为 VLM 提供 **空间感知**。 | 通过 **VEGA‑3D** 抽取视频扩散模型中间特征，融合到 LVLM，实现几何推理提升。 | 任务：3D 场景理解、空间推理。 |
| **[112] Reverse**（未列出） | — | — | — |

**洞察**：  
- **视觉依赖度不足**：多数 VLM 在视觉信息缺失或扰动时仍能给出高置信度答案，表现出 *visual sycophancy* 与 *split beliefs*。  
- **诊疗推理仍不可靠**：在罕见病例与游戏沉浸度任务上，模型缺少稳健的多步推理链。  
- **计数、空间定位、医学安全等细粒度任务** 通过 **显式结构化 token**（如 depth token、空间注意力、计数电路）显著提升。  
- **去偏与公平性** 方面，稀疏嵌入调制（SEM）和层级注意力（HAViT）提供了新的方向。  

---

### 2️⃣ 4D/3D Gaussian Splatting 与实例分解  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[3] Inst4DGS** | 首次在 **4DGS** 中实现 **实例‑分解**，解决跨视频实例标签不一致的问题。 | 引入 **视频标签置换潜变量** + **Sinkhorn 层** 学习跨视频实例匹配；采用 **运动 scaffold** 为每个对象提供低维运动基。 | 数据：Panoptic Studio、Neural3DV；PSNR 从 26.10→28.36，instance mIoU 0.631→0.912。 |
| **[23] OnlinePG** | 将 **3D Gaussian Splatting** 用于 **在线全景映射**，支持 **开放词汇** 感知。 | Sliding‑window 局部‑全局策略；3D segment clustering graph 融合几何‑语义；双向 3D Gaussian 实例匹配。 | 实验：多数据集在线映射，实时效率优。 |
| **[89] GSMem** | 将 **3DGS** 作为 **持久空间记忆** 用于 **零‑shot嵌入式探索** 与推理。 | 3DGS 提供**可重新渲染视角**；结合对象层级 scene‑graph 与语言字段进行检索。 | 评测：嵌入式问答、终身导航。 |
| **[108] Matryoshka Gaussian Splatting (MGS)** | **连续 LoD**（Level‑of‑Detail）训练框架，使单模型在任意渲染预算下均能产生平滑质量递增。 | **随机预算训练**：每次采样渲染预算，优化对应前缀与全体 Gaussians；仅两次前向即可完成。 | 四基准 + 六对比模型，保持满容量质量。 |
| **[93] Reconstruction Matters (Splat2BEV)** | 将 **3DGS** 拓展到 **Bird’s‑Eye‑View**（BEV）感知，先显式重建 3D 再投影 BEV。 | 预训练 Gaussian 生成器用于几何对齐；BEV 特征在 downstream 任务中使用。 | nuScenes、Argoverse，BEV‑seg、检测、预测均获 SOTA。 |
| **[107] Cubic Discrete Diffusion (CubiD)** | 首次在 **高维表示（768‑1024）** 上实现离散扩散生成，使 **视觉 token** 同时兼顾 **理解** 与 **生成**。 | 维度‑级掩码与预测，固定生成步数 T，显著提升离散生成质量。 | ImageNet‑256，生成与表示两端均有提升。 |
| **[112] Factored LM for Diffusion (CRAFT)** | – (不在 4D/3D） | – | – |
| **[113] 3D Gaussian‑Splatting 持续记忆（GSMem）** | 同上 | – | – |

**趋势**：  
- **实例化** 与 **长时轨迹** 成为 4DGS 的关键需求；通过 **标签置换 + Sinkhorn** 的端到端学习解决跨视角一致性。  
- **在线/实时映射** 通过 **局部‑全局分层** 与 **双向匹配** 在 SLAM 与机器人中获得突破。  
- **Level‑of‑Detail** 与 **连续 LoD**（MGS）解决了部署时的硬件预算波动，使 3DGS 在移动/嵌入式环境可行。  
- **离散高维 token**（CubiD）为 **统一的视觉‑语言‑生成框架** 打下基础。

---

### 3️⃣ 合成数据、数据增强与跨域/少样本检测  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[5] SynQ** | **Zero‑shot Quantization**（ZSQ）新框架，显式抑制合成噪声、误导标签、异常硬标签。 | (1) 低通滤波清噪声；(2) 对齐 class activation map 与原模型；(3) 仅使用 **soft label** 对难样本。 | 在多网络上实现 SOTA ZSQ 精度。 |
| **[6] R&D** | 将 **可控 Diffusion** 迁入像素级 **语义分割** 数据增强。 | 类‑感知提示 + 视觉先验融合；生成的合成图与 GT 对齐度高。 | 在 PASCAL VOC、BDD100K 上显著提升稀缺数据场景下的分割鲁棒性。 |
| **[27] Remedying Target‑Domain Astigmatism** | 揭示 **跨域少样本检测** 中的 **注意力散焦**（Astigmatism）并提出 **中心‑周边注意力细化**。 | Positive Pattern Refinement（类中心），Negative Context Modulation（背景），Textual Semantic Alignment（跨模）。 | 6 大 CD‑FSOD 基准均创 SOTA。 |
| **[28] CoDA** | 构建 **Chain‑of‑Distribution Attacks (CoDA)** 评估 **医学 VLM** 在真实临床 pipeline 变化下的鲁棒性。 | 多阶段（采集‑重建‑显示‑传输）组合、Masked‑SSIM 约束；后续 **Token‑Space Repair** 通过教师对齐恢复性能。 | 在脑
