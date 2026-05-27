# 2026-05-26 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑26 cs.CV 论文每日研究动态报告  

> **报告目标**  
> - 依据所有 114 篇论文的标题与摘要，客观提炼每篇工作的核心贡献、技术亮点、任务场景与实验对象。  
> - 归纳当日的热点研究方向，列出同一方向的共性与各篇差异，指出新颖方法与值得关注的趋势。  
> - 文字面向非专业读者，兼顾科普性与信息密度，专有名词、模型/数据集/方法名称均保留原英文。

---

## 1. 当日热点方向概览  

| 序号 | 热点方向 | 代表性论文（题目） | 主要技术趋势 |
|------|----------|-------------------|--------------|
| ① | **视觉‑语言模型 (VLM) 与跨模态推理** | OmniGF、The Rescue Effect、HydraPrompt、OmniInteract、PinPoint、MMAS、OmniRetriever、MM‑DiTs‑AnchorDiff、Multi‑Modal Adversarial Synergy、Uncertainty‑Aware Gaussian Map、OM‑Retriever、DV‑SFT、Respecting Modality Gap、Memory‑Distilled Selection、Multi‑Shot Video Extrapolation、Once‑For‑All (OFA)、I‑PIBench 等 | 将 VLM 的语义理解与高精度空间定位相结合；多模态提示、对抗、早退出、跨模态检索、文本‑图像‑音频统一嵌入、在线推理、模型蒸馏、鲁棒性与安全性。 |
| ② | **3D Gaussian Splatting 与全景／水下重建** | Underwater360、3D Gaussian Map for VLN、Uncertainty‑Aware Gaussian Map、TrackRef3D、Gaussian‑Voxel Duet、DelowlightSplat、G3T Up!、R³、G3T‑Long、3D Gaussian‑Map‑相关工作 | 将 3D Gaussian Splatting 与物理/几何约束、语义分组或稀疏深度信息融合，实现 360°、水下、低光、长尺度等极端场景的高保真渲染与重建。 |
| ③ | **Diffusion / Transformer 生成模型的加速、控制与评估** | Scheduled Style Injection、SoftCap、Triadic Dynamics‑Aware Posterior Sampling、Timestep‑Aware SVDQuant‑GPTQ、JLT、PARE、AdaMerge、Dynamic Programming Thresholding、CodecCap、Code‑Inspired Residual Modeling、Representation‑Conditioned Diffusion、Diffusion‑Based Ukrainian Handwritten Text Generation、DinoComplete、SVDQuant‑4‑bit Quantization、Timestep‑Aware Quantization、Re‑Sparse Contrastive 等 | 通过层次调度、早退出、控制‑策略、低位量化、特征蒸馏等手段显著降低 FLOPs / 内存，同时保持或提升生成质量；还提出了新评估基准（如 3‑视角因果 World、Codec‑VDC‑100K）。 |
| ④ | **视频/时序理解与多模态交互** | Rethinking Weakly‑supervised Video Temporal Grounding、DynFrame、InterSketch、OmniInteract、OM‑Retriever、OmniInteract、Q‑GeoMem、Video‑LLM 动态干扰 (DistractionBench)、ChartAct、PlayClass、RoadGIE、Audio‑Video‑Text Retrieval、Multimodal Retrieval Heads、MRT、OM‑Retriever、Adaptation‑Free Collaborative Perception、Adaptive‑Memory‑Based History 等 | 采用游戏‑理论、动态帧增强、交叉模态记忆、主动/被动交互、实时流媒体、长时记忆、目标‑导向记忆、协同感知等，实现更精准的时序定位、问答与交互。 |
| ⑤ | **医学影像与临床 AI** | Clinically‑Grounded Counterfactual Reasoning for Medical Video Diagnosis、MedVol‑R1、Cesarean Scar Defect Segmentation、Melanoscope AI CDSS、CIV‑MedGCN、MedVCR、Ben‑Counter‑R1、Novel‑Cognitive Datasets、Touch‑R1、Medical‑Volumentric Segmentation、Counterfactual Generator、Evidence‑Grounded Segmentation 等 | 引入对抗/反事实推理、强化学习、跨模态证据检索、轻量化检测管线；针对手术、产科、皮肤科、内镜等场景提供高精度、可解释、面向临床的模型。 |
| ⑥ | **协同感知、持续学习与边缘部署** | Sparse‑LiDAR Prompting of Monocular Geometry Foundations、ALF、O‑MARC、Once‑For‑All、ReCA、COVD、DAL‑Ble等 | 利用稀疏 LiDAR、跨模态 transformer、无适配增量协同、持续概念注入、压缩蒸馏等实现资源受限环境下的高效感知与学习。 |
| ⑦ | **安全、鲁棒性、隐私** | Multi‑Modal Adversarial Synergy、Uncertainty‑Aware Gaussian Map、MM‑AS、Membership Inference Attacks on Diffusion、Robustness of VLM Unlearning、OOD Detection with VLMs、Receipt Replay OOD、Screen‑Content Video Compression (NeR‑SC)、Self‑Intersection‑Aware Human Motion Generation、Metal‑PatchCore、Mahalanobis PatchCore、Black‑Box MIA、Security‑focused Benchmarks 等 | 通过跨模态对抗、量化鲁棒、检测 OOD、隐私推断、异常检测等多维度审视大模型的安全与可靠性。 |
| ⑧ | **基础模型与数据资源建设** | FTibSuite (Tibetan VLM), 3D‑Gaussian‑Maps, Mega‑Bench, SpatialBench, OSMa‑Bench++, FTibData, Benchmarks (OmniInteract、ChartAct、RoadGIE、CIRCLED、METATR、Brain‑Segmentation 等) | 大规模、跨语言、跨场景、跨任务数据集与基准的发布，为模型评估、对齐、迁移学习提供统一测试平台。 |

> **整体趋势**：  
> 1. **VLM 与空间/时序推理深度融合**——从纯语言/视觉检索向“视觉‑语言‑几何‑时间”统一表示转变。  
> 2. **高效生成与推理**——通过层级调度、低位量化、缓存/剪枝、控制‑策略等让大模型在资源受限硬件上可部署。  
> 3. **跨模态交互与实时流媒体**——在真实音视频流、AR/VR、移动端等场景中，模型需要主动决定何时何地检索、何时回答。  
> 4. **安全与可解释性并重**——对抗、隐私泄露、OOD、模型忘记等问题得到系统化的评估与新方法。  
> 5. **数据与基准驱动**——大量新数据集（FTibSuite、OmniInteract、OmniRetriever‑Bench、ChartAct 等）让研究更具可重复性和实用价值。  

---

## 2. 代表性方向详细工作（含每篇核心贡献）

下面按方向逐一列出 **所有 114 篇论文**（每篇均给出 1‑2 句核心描述），方便快速检索。

### 2.1 视觉‑语言模型 (VLM) 与跨模态推理  

| 编号 | 论文标题 | 核心贡献 / 方法亮点 | 任务/实验对象 |
|------|----------|-------------------|----------------|
| **[1]** | **OmniGF** | 双分支解码器：语言分支输出离散推理状态，空间分支直接利用 VLM 隐层实现高分辨率热图监督；加入 Head‑Embedding 指导多人物并行推理。 | 人体凝视跟踪（多人物） |
| **[2]** | **The Rescue Effect** | 提出 Layer‑wise Representation‑Aware Early Exit (LRA‑EE) 以规避 INT8 量化导致的表示塌陷；使用 Spatio‑Semantic Aggregation 替代 CLS token。 | CLIP 零样本图像分类 (ImageNet‑1K) |
| **[3]** | **HydraPrompt** | Asymmetric Prompt Adapter：真实类别使用单套提示，伪造类别采用样本自适应提示；加入 Conditional Supervised Contrastive (CSC) 强化区分。 | 合成图像检测 (SID) |
| **[4]** | **Rethinking Weakly‑supervised Video Temporal Grounding** | 采用多变量合作博弈模型，将每帧/词视为玩家，学习合作得分，以帧‑词协同度量替代预定义提案。 | Charades‑STA、ActivityNet Caption |
| **[12]** | **OmniInteract** | 首个原始流媒体交互基准，要求模型在音‑视频流上实时检测触发、响应时机并给出答案；引入 IA‑QTF1、Interrupt‑Diagnostic、Nested‑Chain 等评测指标。 | 250 条流媒体视频、1 430 条实时问答槽 |
| **[13]** | **LongCat‑Video‑Avatar 1.5** | 规模化升级：Whisper‑Large 音频编码、RLHF 微调、8‑step 推理蒸馏；在 500+ 多样化测试上匹配或超越闭源系统。 | 音‑驱动全身视频生成 |
| **[20]** | **InterSketch** | 交错视觉‑文本链式思考（VT‑CoT）+ 自我纠错草图生成；使用反思机制与逐步奖励强化长程推理。 | 多轮视觉推理基准 |
| **[21]** | **CmIVTP** | 跨模态交互式航运轨迹预测：AIS 动态特征 + CCTV 场景特征；引入船舶‑环境注意力融合 Transformer。 | Maritime‑MmD⁺ 数据集 |
| **[23]** | **A Hybrid Vision‑Language Architecture for Automated Defect Reasoning** | 三段式边缘‑桥‑脑 pipeline；使用 4‑bit 量化 Qwen‑2.5‑1.5B + QLoRA、RAFT；在风机叶片检测/报告生成上显著超过端到端 VLM。 | 风机叶片缺陷检测 + 报告自动生成 |
| **[24]** | **Scheduled Style Injection** | 多维度（层、时间、ControlNet）风格注入调度；发现“从浅层/早时刻注入结构信号”始终优于逆向。 | 训练‑免费文本‑到‑图像风格迁移 |
| **[25]** | **TrackRef3D** | Track‑then‑label：多视图一致的轨迹聚类 + 语义共识，解耦对象发现与语言 grounding；可在 3DGS 中实现开放词汇分割。 | 3D Gaussian Splatting 场景 |
| **[28]** | **Gaussian‑Voxel Duet** | 双支架：稀疏 voxel SDF scaffold 约束 Gaussians 到窄带；引入隐式表面 tethering loss。 | 室内 ScanNet++/v2 重建、表面几何 |
| **[29]** | **MedVol‑R1** | 基于 RL 的体积分割：LVLM 先定位 2D 证据切片 → 通过 MedSAM2 扩展至 3D；奖励包括证据质量、跨切片一致性。 | CT/腹部/肾脏等体积数据 |
| **[30]** | **MSC‑GCN‑KAN** | 在 EEG 基础模型上加入多尺度因果图卷积 + Kolmogorov‑Arnold 非线性映射，实现更强的时空情感特征提取。 | FACED、SEED‑VII EEG 情感分类 |
| **[31]** | **DelowlightSplat** | 低光适配的 Feed‑Forward Gaussian Splatting：Lowlight Adapter + 成本体积匹配，显著提升低光条件下的渲染与重建。 | 自建低光 3‑视图基准 |
| **[32]** | **A2ONet** | 引入 IFC 块提升暗区可视性 + 频‑方向过滤抑制纹理噪声；交替 Seg‑Curve 优化实现弧形肝脏标记。 | L3D‑2K、L3D、P2ILF 肝脏内镜标记 |
| **[34]** | **OmniRetriever** | 融合‑教师蒸馏：光谱多模态 (A,V,T) 融合向量作为 teacher；Tuple‑InfoNCE 监督 fused embedding。 | 六大零样本检索基准 |
| **[35]** | **Adaptation‑Free Heterogeneous Collaborative Perception** | 零适配协同感知：Box‑level 消息转 pseudo‑BEV → 与 ego 特征融合；仅 120 B/帧带宽。 | V2X‑Real 多车协同检测 |
| **[36]** | **DV‑SFT** | 为视觉 token 构造 OCR‑级别对齐标签，实现纯文本‑token 目标的直接监督，无需额外网络或前向。 | OCR 场景多语言细粒度理解 |
| **[37]** | **Respecting Modality Gap in Post‑hoc OOD Detection** | 在线伪监督在视觉特征空间学习类原型，理论证明文本原型的模态差距；提供收敛保证。 | 多种 VLM OOD 场景 |
| **[38]** | **Memory‑Distilled Selection (MeDS)** | 多记忆子抽取 + 距离蒸馏，解决带噪标签的异常检测；在 40% 噪
