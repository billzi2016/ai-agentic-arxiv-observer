# 2026-02-09 · cs.CV · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑09 cs.CV 研究动态报告  

> **报告目的**：对本日 cs.CV 版块（共 96 篇论文）进行系统梳理，突出热点方向、代表性工作、创新技术以及未来值得关注的趋势。全文严格基于摘要，不自行推断。专有名词、模型、数据集均保留原文英文。  

> **报告结构**  
> 1️⃣ 热点方向概览  
> 2️⃣ 细分主题深度综述（按研究任务划分）——每篇论文的核心贡献、技术要点、实验设置与主要结果均有简要阐述。  
> 3️⃣ 方法创新与技术趋势  
> 4️⃣ 潜在研究机遇与挑战  

---  

## 1️⃣ 热点方向概览  

| 序号 | 研究大类 | 关键技术关键词 | 代表论文（标题） |
|------|----------|----------------|-------------------|
| 1 | **高分辨率遥感/农业语义分割** | 双 Atrous 可分离卷积、Selective‑Kernel、轻量化 DeepLabV3、UAV‑edge 部署 | DAS‑SK、Geospatial‑Reasoning‑DRiven Vocabulary‑Agnostic Remote Sensing Semantic Segmentation |
| 2 | **3‑D 形状/运动生成与个性化** | Geometry‑Appearance 属性抽取、跨类别概念学习、Diffusion‑based 运动建模 | PEGAsus、TriC‑Motion、MotionCrafter、GrowFlow |
| 3 | **医学影像分析** | 生成式回归、时序 fMRI 建模、半监督分割、体积 CT 检测、跨模态体区定位 | MCSDR (LVEF 估计)、DeCI (fMRI 分类)、Tighnari v2、RealSynCol、E‑VAds、Zero‑shot Body Region Detection、KidMesh、Brain Tumor Risk 等 |
| 4 | **视频/图像分割与编辑** | SAM2 加速、Sparse Window Routing、实例插入、稀疏控制、光照/阴影感知 | Efficient‑SAM2、PISCO、GeoEdit、D$^{2}$‑VR、TIBR4D、FLAG‑4D、RotLight、FusionEdit |
| 5 | **多模态大语言模型 (MLLM) 与视觉推理** | Chain‑of‑Thought / Caption、工具使用、视觉想象、长时记忆、过程奖励模型 | Chain‑of‑Caption、AVS‑Point‑Cloud Compression Review、AVS、VLM‑UQBench、Process Reward Model Benchmark、HATCH、AVS‑Point‑Cloud Compression Review |
| 6 | **事件相机安全 & 对抗攻击** | Point‑cloud 表示、Diffusion 平滑、运动感知 | MA‑ADV |
| 7 | **Transformer/ViT 结构改进** | CLS 与 Patch Token 交互、稀疏注意、可分离注意、层压缩 | Revisiting [CLS] and Patch Token Interaction、FlattenGPT、OneVision‑Encoder、Codec‑Aligned Sparsity |
| 8 | **跨域/通用多模态嵌入** | 城市图结构、图‑文本对齐、语义空间 | UrbanGraphEmbeddings、OneVision‑Encoder、UGData/UGE/UGBench |
| 9 | **视频生成 & 音视频同步** | Text‑to‑Video‑Audio、Diffusion‑Transformer、Mixture‑of‑Experts | ALIVE、MOVA、Omni‑Video 2、ArcFlow、VLM‑Guided Iterative Refinement（Surgical） |
|10| **点云/3‑D SLAM & 视觉定位** | SuperPoint + LightGlue, Thermal‐SLAM, 点云压缩, 4D Gaussian 复原 | Thegra、Thegra、Thegra、GeoFocus、Thegra、Thegra、GeF、Thegra |
|11| **自监督/稀疏匹配 & 关键点** | LightGlue、Detector‑agnostic 匹配、稀疏记忆检索 | Understanding and Optimizing Attention‑Based Sparse Matching、Efficient‑SAM2 |
|12| **压缩/高效推理** | 深度压缩、层扁平化、稀疏注意、低位量化 | FlattenGPT、OneVision‑Encoder、Codec‑Aligned Sparsity、ArcFlow |

> **总体趋势**：  
> ① 轻量化与边缘部署（UAV、实时视觉）的需求驱动了 **双 Atrous‑SK‑Conv**、**Sparse Window Routing** 等模块化设计；  
> ② **生成式逆向模型**（Diffusion / Score‑Based）正从单帧图像向 **时空连续体**（4D Gaussian、流场、视频）扩展；  
> ③ **多模态大语言模型** 与 **视觉世界模型** 的交叉正在形成“**视觉想象‑推理‑控制循环**”，可通过 **自适应 test‑time imagination**、**过程奖励模型**、**Semantic‑Moments** 等手段提升可靠性；  
> ④ **跨域/跨模态对齐**（城市图、医学体模、遥感词汇）通过 **图‑文本对齐**、**知识蒸馏**、**混合专家** 等手段实现 **统一表示**；  
> ⑤ **安全与鲁棒性**（对抗事件相机、源‑free 领域适配）重新受到关注，**CLIP‑Guided Alignment**、**MA‑ADV** 等方案提供新思路。

---  

## 2️⃣ 细分主题深度综述  

> 为便于阅读，本文将 96 篇论文按 **任务/场景** 划分为 12 大子主题。每篇论文均列出 **核心贡献**、**模型/方法要点**、**实验对象/数据集** 以及 **主要定量结果**（若摘要中给出）。

### 2.1 高分辨率遥感与农业语义分割  

| # | 题目 | 核心贡献 | 方法要点 | 实验数据集 | 关键结果 |
|---|------|----------|----------|------------|----------|
| 1 | **DAS‑SK: An Adaptive Model Integrating Dual Atrous Separable and Selective Kernel CNN for Agriculture Semantic Segmentation** | 将 **Selective‑Kernel Conv (SK‑Conv)** 融入 **Dual Atrous Separable Conv (DAS‑Conv)**，并强化 **ASPP**，实现在 **MobileNetV3‑Large / EfficientNet‑B3** 之上极轻量的 **DeepLabV3** 变体。 | 1）双尺度空洞卷积 + SK‑Conv 进行多尺度特征学习； 2）改进 ASPP 捕获局部细节与全局上下文； 3）参数/计算量相比最新 transformer‑based 语义分割模型下降 21× / 19×。 | LandCover.ai、VDD、PhenoBench（均为高分辨率 UAV 农业影像） | 在三套基准上实现 **state‑of‑the‑art (SOTA)** 性能，且 **显著降低参数和 GFLOPs**；对比 CNN/Transformer/Hybrid 方案均更高效。 |
| 4 | **Geospatial‑Reasoning‑Driven Vocabulary‑Agnostic Remote Sensing Semantic Segmentation** | 首次在遥感开放词汇分割中引入 **Geospatial Reasoning Chain‑of‑Thought (GR‑CoT)**，通过离线知识蒸馏和在线实例推理生成 **image‑adaptive vocabulary**。 | 1）离线构建类别解释标准；2）在线实现宏观场景锚定、视觉特征解耦、知识驱动决策合成；3）通过 **LoveDA** 与 **GID5** 评估虚词表的适应性。 | LoveDA、GID5 | 显著提升整体 IoU，且在语义冲突场景（相似光谱/结构类别）中预测更为 **语义连贯**。 |

**分析**：两篇工作分别从 **网络结构轻量化**（DAS‑SK）和 **语义推理层面**（GR‑CoT）出发，验证了 **多尺度特征 + 循环推理** 在遥感高分辨率图像中的有效性。后者的 **online‑offline 双流** 设计为后续 **open‑vocabulary** 研究提供了新范式。

---

### 2.2 3‑D 形状、运动与跨类别生成  

| # | 题目 | 核心贡献 | 方法要点 | 实验对象/数据集 | 关键结果 |
|---|------|----------|----------|--------------------|----------|
| 2 | **PEGAsus: 3D Personalization of Geometry and Appearance** | 将 **几何属性** 与 **外观属性** 同时抽取为 **可复用、跨类别的概念向量**，并通过 **文本** 进行属性组合，实现 **个性化 3‑D 形状生成**。 | 1）进度式优化分别学习几何/外观概念；2）区域化概念学习 + context‑aware / context‑free 损失；3）属性‑文本组合生成新形状。 | 多类别 3‑D 模型库（未指明） | 在 **定量**（属性重建误差）与 **定性**（多样化外观）上均优于现有 SOTA。 |
| 23 | **TriC‑Motion: Tri‑Domain Causal Modeling Grounded Text‑to‑Motion Generation** | 首次实现 **空间‑时间‑频率三域联合建模**，并引入 **因果干预** 消除噪声导致的运动失真。 | ① Temporal Motion Encoding；② Spatial Topology Modeling；③ Hybrid Frequency Analysis；④ Score‑guided Tri‑domain Fusion；⑤ Causality‑based Counterfactual Motion Disentangler。 | HumanML3D（文本‑动作对），HumanML3D 评测 | R@1 = **0.612**（显著领先）; 生成的动作在 **时序连贯、拓扑一致、频谱平滑** 方面表现优异。 |
| 66 | **MotionCrafter: Dense Geometry and Motion Reconstruction with a 4D VAE** | 将 **密集 3‑D 点图** 与 **3‑D 场景流** 融合进 **共享坐标系的 4D VAE**，并提出 **数据归一化 + VAE 训练策略**，解决了 **VAE‑Diffusion 对齐** 的难题。 | 1）4D VAE 学习点图+流的联合潜在；2）不强制 3‑D 与 VAE 潜在对齐；3）噪声注入提升解码器鲁棒性。 | 多个公开数据集（未指明） | ① 几何重建误差提升 **38.64%**；② 场景流误差提升 **25.0%**；无需后处理。 |
| 65 | **GrowFlow: 4D Reconstruction of Growing Plants with Gaussian Flow Fields** | 建立 **Gaussian Flow Field**（位置、尺度、方向的 ODE）来描述 **植物生长的连续几何流**，实现 **时空一致的 4D Gaussian** 表示。 | 1）先重建成熟植株的 Gaussian；2）逆向学习生长过程构造 **reverse‑growth**；3）流场驱动每个 Gaussian 的连续变化。 | 新收集的 **多视角植物生长时序数据集**（未公开） | 在图像质量、几何连贯性上均 **优于** 先前方法；首次提供 **完整时空对应** 的植物生长表示。 |
| 31 | **TIBR4D: Tracing‑Guided Iterative Boundary Refinement for Efficient 4D Gaussian Segmentation** | 提出 **两阶段迭代边界细化**：① **Iterative Gaussian Instance Tracing (IGIT)** 进行时间段级别的概率迭代；② **Gaussian Rendering Range Control (RCC)** 在帧级抑制不确定高斯。 | 结合 **实例追踪** 与 **不确定性削减**，兼顾 **身份一致性** 与 **细粒度边界**。 | HyperNeRF、Neu3D（动态 4D 场景） | 在边界精度、运行效率上超越 SOTA，显著提升 **实例级别的 4D 高斯分割**。 |
| 33 | **FLAG‑4D: Flow‑Guided Local‑Global Dual‑Deformation Model for 4D Reconstruction** | 采用 **双‑deformation 网络**（Instantaneous Deformation Network + Global Motion Network）并利用 **光流特征‑attention 融合** 来驱动 **3‑D Gaussian** 的局部细粒度与全局长程运动。 | 1）局部 IDN 捕获细致瞬时变形；2）全局 GMN 捕获长距离运动；3）相互学习 + 流‑guided attention 对齐。 | 多视角动态场景（Sparse 输入） | 在 **细节保留** 与 **时间连贯** 上明显优于单‑MLP 基线；在定量指标上提升 **~10%**。 |

**分析**：该组研究从 **概念化分解**（PEGAsus）到 **三域因果建模**（TriC‑Motion），再到 **高维时空 VAE**（MotionCrafter）以及 **基于流场的连续体**（GrowFlow、FLAG‑4D），展现了 **3‑D/4‑D 生成** 正向从 **离散属性** 向 **连续空间流** 演进的趋势。  

---

### 2.3 医学影像 & 生理信号  

| # | 题目 | 核心贡献 | 方法要点 | 实验对象/数据集 | 关键结果 |
|---|------|----------|----------|-------------------|----------|
| 3 | **Generative Regression for Left Ventricular Ejection Fraction Estimation from Echocardiography Video** | 将 **LVEF** 估计从 **确定性 MSE 回归** 改为 **多模态条件 Score‑based Diffusion（MCSDR）**，直接建模 **后验分布**（考虑噪声、视角、人口属性先验）。 | 1）Conditional Score‑based Diffusion；2）引入患者人口属性先验；3）对 EchoNet‑Dynamic / EchoNet‑Pediatric / CAMUS 进行评估。 | 超声心动图视频（3 数据集） | 达到 **SOTA** 性能；生成轨迹显示在噪声/高变异情形下的 **解释性增强**。 |
| 9 | **Moving Beyond Functional Connectivity: Time‑Series Modeling for fMRI‑Based Brain Disorder Classification** | 首次对 **原始 BOLD 时序** 直接使用 **PatchTST / TimesNet / TimeMixer** 等时间序列模型，证实 **时序信息** 远优于传统 **功能连通性（FC）**。 | 1）直接对原始 4D BOLD 进行端到端建模；2）提出 **DeCI**：周期‑漂移分解 + 渠道独立建模。 | 5 公开 fMRI 数据集（未列名） | 所有时间序列基线均 **显著超越** FC 方法；DeCI 在 **分类精度 & 泛化** 上进一步提升。 |
| 11 | **Tighn
