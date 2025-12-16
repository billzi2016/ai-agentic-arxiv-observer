# 2025-12-15 · cs.CV · Part 1/1

> 论文数：111 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑15 cs.CV 研究动态报告**  
（共 111 篇论文，按研究主题划分，力求完整呈现每篇工作的核心创新、方法细节、实验任务与评估结果，帮助读者快速把握当日学术热点与技术趋势。）

---

## Ⅰ. 组织概览  

| 主流热点方向 | 涉及篇数 | 关键技术关键词 |
|-------------|----------|----------------|
| 医学影像与跨模态医学基础模型 | 1、15、30、54、64、77、94 | 2D/3D 基础模型、跨模态检索、弱监督分割、DINO、CLIP、SAM2 |
| 基于 **Foundation Model** 的跨任务迁移 / 适配 | 1、3、4、11、12、25、28、31、35、39、48、55、60、73、84、92、101 | Prompt‑tuning、插件化 Adaptation、LoRA、知识蒸馏、对比学习、可解释热图 |
| **Gaussian Splatting / 3D 表示** 的进阶与扩展 | 2、14、57、81、96、98、101 | 高保真 Gaussian Splatting、光场、光线追踪、NeRF、光流、运动图 | 
| 视频检索 / 多模态时序检索 | 5、6、70、71、73、78、102 | 时序聚合、跨模态对齐、动态记忆、检索‑强化学习 |
| 视频生成、时序合成与控制 | 8、9、17、19、44、46、51、69、86、96、100、104、112（未列出） | Diffusion、Transformer、因果推理、跨模态控制、Prompt‑Steering |
| 视觉‑语言‑动作（VLA） 与机器人感知 | 18、20、21、22、23、24、27、34、36、41、45、56、58、62、83、85、88、90、93、106、110 | VLM、RL、奖励稀疏、行动生成、可解释感知 |
| 目标检测 / 压缩感知 | 7、10、13、15、16、24、31、33、38、40、44、57、61、63、67、71、74、84、87、92、97、102、106、108、110 | 编码‑缓存、轻量化插件、低比特率压缩、变形对齐 |
| 生成模型安全与检测 | 11、12、22、28、48、49、52、57、62、68、71、78、82、84、87、89、93、95、99、105、112（未列出） | 生成内容鉴别、对抗鲁棒、概念擦除、可解释不确定性 |
| 其他新颖方法 | 19、20、21、23、26、27、32、37、39、42、43、45、46、47、59、60、66、72、79、80、91、94、95、98、99、103、105、111 | 多模态推理、记忆增强、元学习、链式任务、跨域自适应 |  

> **注**：表中“篇数”仅指在本报告中出现的论文编号；若同一篇涉及多个方向，则出现在所有相关栏目中。

---

## Ⅱ. 详细分主题报告  

### 1️⃣ 医学影像 3D/2D 基础模型与跨模态检索  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| **[1]** | **Revisiting 2D Foundation Models for Scalable 3D Medical Image Classification** | 将成熟的 2D 基础模型迁移到 3D 医学分类，实现“一模型多任务”。 | 1. 只需轻量插件（≈1M 参数）即可适配新任务；2. 支持多视角输入、像素级监督、可解释热图；3. 系统化 12 项任务的基准评估，首次在 VLM3D 挑战中夺冠。 | 12 种不同解剖、模态、病理的 3D 影像分类（MRI/CT/超声等）。 |
| **[15]** | **TWLR: Text‑Guided Weakly‑Supervised Lesion Localization and Severity Regression for Explainable Diabetic Retinopathy Grading** | 通过视觉‑语言模型将医学文本知识注入 DR 分级，实现无像素标注的病灶定位与严重度回归。 | 1. Ⅰ 阶段采用 VLM 将眼科概念映射到文本嵌入；2. Ⅱ 阶段迭代生成病灶掩码并用 **in‑painting** 降低病变程度，实现从“病”到“健康”的可视化解释。 | FGADR、DDR 公开数据集；对比 SOTA 分类与分割指标。 |
| **[30]** | **Harmonizing Generalization and Specialization: Uncertainty‑Informed Collaborative Learning for Semi‑supervised Medical Image Segmentation** | 双教师框架（冻结通用 FM + 自适应教师）通过 **不确定性引导** 的伪标签学习，实现少标注分割的“几乎满标”效果。 | 1. 采用 **Dirichlet** 分布对 CLIP 输出进行不确定性校准；2. 预测不确定度用于动态抑制噪声伪标签。 | 多中心 2D/3D 医学分割基准（Brain MRI、Abdominal CT）。 |
| **[54]** | **Unlocking Generalization in Polyp Segmentation with DINO Self‑Attention “keys”** | 首次把 **DINO ViT** 的 self‑attention **key** 直接用于多中心息肉分割，抛弃专用网络。 | 1. 只用最浅层的 key 特征 + 轻量卷积解码器；2. 在 Domain Generalization / Extreme Single‑Domain 设置下显著超越 nnU‑Net。 | 多中心结直肠息肉数据（DG / ESDG） |
| **[64]** | **IMILIA: interpretable multiple instance learning for inflammation prediction in IBD from H&E whole slide images** | 采用 **MIL** + 解释模块 (HistoPLUS & EpiSeg) 对 IBD 病理切片预测炎症并解释驱动细胞。 | 1. 对每张 WSI 进行 tile‑level 多实例学习；2. 解释模块输出细胞密度、上皮占比等显著性特征。 | 多中心 IBD 病理数据（内部 + 两个公开验证集）。 |
| **[77]** | **DBT‑DINO: Towards Foundation model based analysis of Digital Breast Tomosynthesis** | 首个面向 **Digital Breast Tomosynthesis (DBT)** 的大规模自监督模型（25 M 切片），评估在乳密度、癌症风险、病灶检测三任务的迁移表现。 | 采用 **DINOv2** 的 2D 切片自监督预训练；3 项下游任务的系统对比显示在密度与风险预测上领跑。 | 487 k DBT 体积（25 M 切片），包括 5 k 乳密度、106 k 风险、393 病灶标注。 |
| **[94]** | **STAR: STacked AutoRegressive Scheme for Unified Multimodal Learning** | 通过 **AR‑stack** 结构实现 **多模态理解‑生成‑编辑** 的统一学习，避免跨任务梯度冲突。 | 1. 冻结底层 AR 模型；2. 逐层堆叠等价 AR 子模块完成生成/编辑；3. 引入高容量 VQ 提升图像细节。 | 多模态基准（GenEval、DPG‑Bench、ImgEdit）均取得 SOTA。 |

**共性洞察**  
- 2D 基础模型（尤其是 **DINO / CLIP**）在 3D / 多模态医学任务中表现出意想不到的迁移潜力，关键在于 **轻量化插件 / 不确定性校准** 来抑制噪声。  
- **弱监督 / 弱标签**（如文本引导、MIL、伪标签）成为突破高标注成本的主流手段，且大多数工作通过 **可解释热图 / 多模态对齐** 提升临床可信度。  
- 数据规模继续向 **上亿切片** 扩张（DBT‑DINO），但 **跨任务统一框架**（STAR、TWLR）正被用于统一不同医学下游任务的训练流程。

---

### 2️⃣ 高效适配 & 插件化的 Foundation Model  

| 编号 | 题目 | 关键方法 | 亮点 |
|------|------|----------|------|
| **[3]** | Predictive Sample Assignment for Semantically Coherent Out‑of‑Distribution Detection | **PSA** 双阈值 ternary 采样 + 对比学习 | 大幅提升 SCOOD 基准，噪声样本被有效剔除 |
| **[4]** | Sharpness‑aware Dynamic Anchor Selection for Generalized Category Discovery | **Loss Sharpness Penalty (LSP)** + **Dynamic Anchor Selection (DAS)** | 抑制模型对伪特征的过拟合，提高未知类聚类质量 |
| **[11]** | Scaling Up AI‑Generated Image Detection with Generator‑Aware Prototypes | **GAPL** 生成器感知原型 + 低秩适应 (LoRA) | 解决“多生成器导致的特征混叠”难题，显著提升跨生成器检测 |
| **[12]** | Calibrating Uncertainty for Zero‑Shot Adversarial CLIP | **Dirichlet‑based uncertainty** + 对抗微调 | 恢复对抗扰动下的置信度校准，兼顾鲁棒性与零样本准确率 |
| **[25]** | Forging a Dynamic Memory: Retrieval‑Guided Continual Learning for Generalist Medical Foundation Models | **检索增强生成 (RAG)** + 动态知识蒸馏 | 在 **MGTIL** 连续学习基准上全指标 SOTA，兼顾域适应与细粒度保持 |
| **[28]** | UniVCD: A New Method for Unsupervised Change Detection in the Open‑Vocabulary Era | 冻结 **SAM2** + **CLIP** + 薄层特征对齐模块 | 无标注、跨类目、跨几何的变更检测，显著优于已有 OOV 方法 |
| **[35]** | Weight Space Correlation Analysis: Quantifying Feature Utilization in Deep Learning Models | **权重‑空间相关性** 分析工具 | 在 **SA‑SonoNet** 上验证模型未利用不相关元数据，提供可信度审计手段 |
| **[39]** | Seeing the Whole Picture: Distribution‑Guided Data‑Free Distillation for Semantic Segmentation | **BN‑统计驱动的 ADS** + **Weighted Distribution Progressive Distillation** | 解决像素级蒸馏的结构连续性缺失，提升无数据蒸馏的分割性能 |
| **[48]** | CausalCLIP: Causally‑Informed Feature Disentanglement and Filtering for Generalizable Detection of Generated Images | **Gumbel‑Softmax masking** + **HSIC** 约束 | 明确分离因果特征与噪声特征，跨生成器检测提升 6%+ |
| **[55]** | Beyond the Visible: Disocclusion‑Aware Editing via Proxy Dynamic Graphs | **Proxy Dynamic Graph** + **双区 KV 缓存** | 在 **diffusion** 基础上实现用户对消失区的可控编辑，无需重新训练 |

**共性洞察**  
- **插件化 / 轻量适配**（如 AnyMC3D、PSA、LSP、DAS、GAPL、RAG）成为让大模型 **快速迁移到新任务**（尤其是医学、OOD 检测、跨语言） 的主流手段，显著降低训练成本。  
- **不确定性建模**（Dirichlet、预测能量、权重相关）被普遍用于 **提升模型可靠性**，尤其在对抗、生成检测、跨域任务中表现突出。  
- **因果推断**（CausalCLIP）和 **分布对齐**（VLCache、UniVCD）显示出在 **跨模态/跨生成器** 环境下，保持特征稳定性的必要性。

---

### 3️⃣ Gaussian Splatting 与高保真 3D 表示  

| 编号 | 题目 | 关键创新 | 实验/数据 |
|------|------|----------|-----------|
| **[2]** | Towards High‑Fidelity Gaussian Splatting with Queried‑Convolution Neural Networks | **Qonvolution**（查询‑卷积）将坐标查询与邻域卷积相结合，实现残差输出，提高细节重建。 | 在真实场景 NVS 上超越 Zip‑NeRF，兼容 1D/2D 回归与超分辨。 |
| **[14]** | Light Field Based 6DoF Tracking of Previously Unobserved Objects | 用 **光场 + FM** 生成视角‑依赖 Gaussian splats，支持 **无模型** 的 6DoF 追踪。 | 新建 Light‑field 追踪数据集，挑战性反射物体；与基于显式模型的追踪器竞争。 |
| **[81]** | Charge: A Comprehensive Novel View Synthesis Benchmark and Dataset to Bind Them All | 提供电影级别的 **4D NVS** 数据集（RGB+Depth+Normal+Seg+Flow），三种稀疏/密集设置。 | 为 **Gaussian Splatting / NeRF** 等方法统一评测基准。 |
| **[96]** | Nexels: Neurally‑Textured Surfels for Real‑Time Novel View Synthesis with Sparse Geometries | **Surfels** + **全局神经纹理** + **Per‑primitive 颜色**，显著降低原始 3D‑Gaussian 需要的原语数量。 | 在室内外数据上实现 9.7×‑31× 原语压缩，渲染速度提升 2×。 |
| **[101]** | SAGE: Training Smart Any‑Horizon Agents for Long Video Reasoning with Reinforcement Learning | 虽不直接属于 3D 表示，但在 **长时序推理** 中使用 **Gaussian‑Splatting** 作为视觉前置，验证 Any‑Horizon 能力。 | 合成长视频数据集 SAGE‑Bench，提升 6%‑8% 任务成功率。 |
| **[67]** | Transform Trained Transformer: Accelerating Naive 4K Video Generation Over 10× | **T3‑Video** 通过 **多尺度窗口注意力** 与 **层级块化** 将已有全注意力模型转化为 **4K** 生成器，间接展示 **高分辨率 Splatting** 的可扩展性。 | VQA/ VTC 指标显著提升，生成速度 >10×。 |

**共性洞察**  
- **查询‑卷积 (Qonvolution)** 与 **Surfels+神经纹理** 两类方法共同证明：**将局部几何信息与全局神经场相结合** 能显著提升**保真度**与**渲染效率**。  
- **光场 + Gaussian splat** 方案展示了 **无模型、全视角对象追踪** 的潜力，为 AR/VR、机器人抓取提供了新的定位手段。  
- 大规模 **NVS Benchmark (Charge)** 为后续 **高分辨率 Splatting**、**NeRF** 及 **Diffusion‑Based** 方法提供统一、可重复的评测环境。

---

### 4️⃣ 视频检索 / 多模态时序检索  

| 编号 | 题目 | 方法概览 | 亮点 |
|------|------|----------|------|
| **[5]** | MADTempo: An Interactive System for Multi‑Event Temporal Video Retrieval with Query Augmentation | 事件级连续相似度累计 + Google Image Search 进行 **查询扩增** | 解决 OOD 查询、跨事件检索的时序连贯性 |
| **[6]** | Unified Interactive Multimodal Moment Retrieval via Cascaded Embedding‑Reranking and Temporal‑Aware Score Fusion
