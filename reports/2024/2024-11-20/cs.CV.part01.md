# 2024-11-20 · cs.CV · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑20 cs.CV 研究动态报告  
**数据来源**：本日共 80 篇（第 1/1 部分）论文标题与摘要，全部来自 arXiv cs.CV 分类。  

---

## Ⅰ. 当日热点方向概览  

| 热点方向 | 涉及论文数量 | 主要技术趋势 |
|---|---|---|
| **多模态视觉‑语言模型（VLM/LLM）** | 19 篇 | 大模型对齐、提示/指令微调、检索增强、可靠性（一致性、对抗鲁棒性）以及在特定领域（自动驾驶、医学报告、视频理解）中的任务适配 |
| **三维/点云/几何感知** | 15 篇 | Transformer／NeRF／3D‑Gaussian‑Splatting 进阶、跨模态对齐（2D‑3D‑文本）、稀疏视角/多帧融合、开放词汇分割、数据集构建（BelHouse3D、WHALES、YCB‑LUMA、DroneBird） |
| **弱监督／半监督与开放集/异常检测** | 12 篇 | 对比学习、特征‑logits 互补、标签空间不一致（Open‑Set SSOD、Open‑World Amodal Completion）、生成式负样本（GCA‑HNG）以及基于合成噪声的 OOD 检测（NCIS） |
| **视频／时序理解** | 11 篇 | 长时序视频大模型、计时检索增强（Video‑RAG）、自监督视频计数（E‑MAC）、视频‑MAE 长帧扩展（LVMAE）以及视频生成评估（VBench++、VAMP） |
| **鲁棒/噪声‑适应与高效推理** | 9 篇 | DWT‑驱动的噪声鲁棒预训练（RobustFormer）、测试时对抗提示（TAPT）、极端稀疏剪枝（EAST）以及轻量化自监督压缩感知（PCNet） |
| **任务‑专用细分** | 14 篇 | 热门应用包括：热成像多目标跟踪、红外小目标检测、云去除、姿态估计、辐射场重建、眼动重定向、身体语言助力的说话者检测、行人意图推理等 |

> **总体趋势**：  
> 1. **多模态大模型从“覆盖”向“专化”迁移**——通过细粒度提示、任务‑特定适配层或少量领域数据实现快速落地。  
> 2. **三维视觉系统正从单一视角走向跨视图、跨语言的统一表示**，尤其是使用 3D‑Gaussian‑Splatting 与扩散模型进行高保真渲染、语义对齐。  
> 3. **开放集/异常检测的研究正从“检测”转向“生成”。** 通过对抗/生成硬负样本、合成 OOD 数据，使模型在分布漂移下仍保持可靠。  
> 4. **效率与鲁棒性并重**——在噪声、对抗攻击和极端稀疏的极限下保持性能的方案（DWT‑MAE、EAST、PCNet、TAPT）数量激增。  

---

## Ⅱ. 代表性工作与核心贡献（按方向细分）

### 1. 多模态视觉‑语言模型（VLM/LLM）

| 编号 | 论文 | 核心贡献与技术要点 |
|---|---|---|
| **[2]** | *On the Consistency of Video Large Language Models in Temporal Comprehension* | 首次系统化评估 Video‑LLM 在**时间一致性**上的脆弱性。提出 **prediction‑consistency** 测评框架；发现现有模型对内容、查询、任务设定的微小变化极其敏感。进一步提出 **event temporal verification tuning**，显著提升时序 grounding 与一致性。 |
| **[19]** | *Hints of Prompt: Enhancing Visual Representation for Multimodal LLMs in Autonomous Driving* | 为自动驾驶场景设计三类 **Hint**（Affinity、Semantic、Question），通过 **Hint Fusion** 模块在 CLIP‑based MLLM 前端注入结构化驾驶知识，仅用少量 domain‑data 即可实现显著提升。 |
| **[22]** | *Video‑RAG: Visually‑aligned Retrieval‑Augmented Long Video Comprehension* | **训练‑免费**的长视频理解方案：利用开源工具自动提取音频、光学字符、目标检测等 **视觉对齐辅助文本**，与现有 LVLM 进行 Plug‑and‑Play 融合；在 Video‑MME、MLVU、LongVideoBench 上超越 GPT‑4o、Gemini‑1.5‑Pro。 |
| **[36]** | *ViSTa Dataset: Do vision‑language models understand sequential tasks?* | 构建 **ViSTa**（4K+视频）数据集，专门评估 VLM 对 **多步骤任务**的理解能力。实验表明，仅 GPT‑4o 能取得非零分，凸显当前 VLM 在序列推理上的明显不足。 |
| **[24]** | *SURDS: Benchmarking Spatial Understanding and Reasoning in Driving Scenarios with Vision Language Models* | 在 nuScenes 上构建 **SURDS** 基准，覆盖 6 类空间关系（方向、深度、像素定位等），评测 GPT、Gemini、Claude 等 VLM，发现空间推理整体落后。提出基于空间奖励的 **GRPO** 强化学习对齐，使性能跃升至 40.8 分（超过 GPT‑4o 的 13.3）。 |
| **[40]** | *VideoAutoArena: An Automated Arena for Evaluating Large Multimodal Models in Video Analysis through User Simulation* | 首个 **自动化竞技场**（VideoAutoArena）用于大模型视频评测，结合 **用户模拟** 生成开放式提问，使用修改版 ELO 评分与 **fault‑driven evolution** 机制驱动模型迭代。 |
| **[41]** | *DATTA: Domain‑Adversarial Test‑Time Adaptation for Cross‑Domain WiFi‑Based Human Activity Recognition* | 将 **Domain‑Adversarial Training + Test‑Time Adaptation** 融入 WiFi 活动识别，显著提升跨环境鲁棒性（+8.1% F1），展示对抗适配在非视觉模态的可迁移性。 |
| **[46]** | *Teaching VLMs to Localize Specific Objects from In‑context Examples* | 通过 **Few‑shot personalized localization**：利用 video‑tracking 序列构造指令微调数据、伪标签化对象名称、并在 7B‑72B VLM 上实现显著定位提升，首次系统性评估 VLM 的 **上下文驱动定位** 能力。 |
| **[71]** | *Decompose and Leverage Preferences from Expert Models for Improving Trustworthiness of MLLMs* | 提出 **DecompGen**，将长答案拆分为原子验证任务，交给**多个开源专家模型**打分，生成偏好数据集 **DGPref**，随后对 MLLM 进行偏好学习，实现可解释且更可信的输出。 |
| **[70]** | *Extending Video Masked Autoencoders to 128 frames* | 引入 **adaptive decoder masking** 与 MAGVIT‑tokenizer，优先保留关键 token，成功训练 128‑frame 长视频 MAE（LVMAE），在 Diving48 与 EPIC‑Kitchens‑100 上均刷新 SOTA。 |
| **[65]** | *Principles of Visual Tokens for Efficient Video Understanding* | 通过大量实验归纳 **5 条 token 价值规律**（Pareto 分布、信息冗余等），在此基础上设计轻量型视频模型 **LITE**，在 Kinetics‑400 与 Something‑Something‑V2 上兼顾 GFLOPs 与精度，验证 token 选择的理论依据。 |

#### 共性与亮点  

- **一致性/鲁棒性**：多篇工作（[2]、[19]、[27]、[71]）围绕 **“可信度”**（Temporal consistency、adversarial robustness、preference alignment）展开，表明社区已从单纯提升 **准确率** 转向 **可靠性** 评估。  
- **检索增强**：Video‑RAG（[22]）与 SURDS‑GRPO（[24]）展示了 **外部信息检索**（视觉对齐文本、空间奖励）对大模型的 **上下文扩充** 效果。  
- **少样本/提示微调**：Teaching VLMs（[46]）以及 Hints of Prompt（[19]）显示 **提示层/少量标注** 已足以在特定域实现跨模态定位和推理。  

---

### 2. 三维重建、点云与开放词汇分割  

| 编号 | 论文 | 核心创新 |
|---|---|---|
| **[4]** | *GazeGaussian: High‑Fidelity Gaze Redirection with 3D Gaussian Splatting* | 首个 **双流 3DGS**（面部 + 眼部）模型，实现精细 **刚体眼球旋转** 控制；引入 **expression‑guided 模块** 使跨人物生成更稳健，渲染速度与准确度均优于 NeRF 基准。 |
| **[6]** | *DT‑LSD: Deformable Transformer‑based Line Segment Detection* | 将 **Deformable Transformer** 与 **Line Contrastive DeNoising (LCDN)** 融合，显著提升交叉尺度交互、训练速度加速 34×，在 Wireframe 与 YorkUrban 数据集上均超过 CNN 与 LETR。 |
| **[12]** | *Unsupervised Homography Estimation on Multimodal Image Pair via Alternating Optimization* | **AltO** 将 **Barlow Twins** 与新提议的 **Geometry Barlow Twins** 用于几何‑模态双缺口，对齐多模态（可见‑红外、昼夜）对，摆脱标注需求，可迁移至任意同构或异构图像对。 |
| **[13]** | *RobustFormer: Noise‑Robust Pre‑training for images and videos* | 利用 **离散小波变换 (DWT)** 的多分辨率特性，在 **MAE** 框架中消除高频噪声，省去 IDWT，兼容视频输入，提升 ImageNet‑C / ImageNet‑P 与 UCF‑101 噪声鲁棒度。 |
| **[26]** | *Adapting Vision Foundation Models for Robust Cloud Segmentation in Remote Sensing Images* | 只对 **0.6%** 参数进行 **Cloud‑Adapter** 微调，从冻结的 VFM 中抽取 dense spatial 表征，再通过轻量 **spatial perception module** 调制 Transformer 层，实现跨卫星、跨传感器的云分割 SOTA。 |
| **[27]** | *TAPT: Test‑Time Adversarial Prompt Tuning for Robust Inference in Vision‑Language Models* | 在 CLIP 推理阶段学习 **防御性双模态 Prompt**，通过 **多视图熵最小化 + 对抗‑清洁对齐** 使鲁棒性提升 ≥48.9%（AutoAttack），并保持干净样本性能。 |
| **[31]** | *RAW‑Diffusion: RGB‑Guided Diffusion Models for High‑Fidelity RAW Image Generation* | 将 **RGB‑Guidance** 融入 **扩散逆过程**，仅用 25 张样本即可生成高质量 RAW 图像，成功扩展到 BDD100K‑RAW 与 Cityscapes‑RAW，展示跨传感器数据生成的 **数据效率**。 |
| **[36]** | *ViSTa Dataset* | 首个关注 **序列任务** 的 VLM 评测数据集（游戏、虚拟家居、真实环境），提供 **层级任务结构** 用于细粒度能力剖析。 |
| **[38]** | *BelHouse3D: Benchmark for Occlusion Robustness in 3D Point Cloud Semantic Segmentation* | 基于真实住宅的 **synthetic‑real hybrid** 点云，提供 **OOD occlusion 测试集**，首次在 3D 语义分割中正式评估 **遮挡鲁棒性**。 |
| **[43]** | *DATAP‑SfM: Dynamic‑Aware Tracking Any Point for Robust Structure from Motion in the Wild* | 提出 **DATAP**，在全局 Bundle Adjustment 前完成 **稠密点跟踪 + 动态点可见性预测**，显著提升在 Sintel、TUM‑RGBD 等动态序列上的相机轨迹估计。 |
| **[45]** | *A Resource Efficient Fusion Network for Object Detection in Bird's‑Eye View using Camera and Raw Radar Data* | 直接使用 **原始 RD 谱** 进行雷达特征提取，结合 Camera BEV‑Polar 特征进行 **跨模态轻量融合**，在 RADIal 数据集上实现高精度且低算力的 BEV 检测。 |
| **[58]** | *Find Any Part in 3D* | 通过 **2D 基础模型驱动的自动标注引擎** 扩增 1755× 现有部件类型，使用对比学习训练 **开放词汇 3D 部件分割** 模型，零样本 mIoU 提升 260%，推理速度提升 6‑300×。 |
| **[59]** | *REDUCIO! Generating 1K Video within 16 Seconds using Extremely Compressed Motion Latents* | 设计 **极度压缩的 Motion Latents**（64×比 2D VAE），采用两阶段 **文本‑图像‑视频** 生成流水线，训练 3.2K A100‑GPU‑hour，单卡 15.5 s 生成 1024×1024×16 帧视频。 |
| **[61]** | *Video2BEV: Transforming Drone Videos to BEVs for Video‑based Geo‑localization* | 从 **Drone 视频 → 3D Gaussian Splatting → BEV 投影**，并通过 **Diffusion Hard‑Negative Generator** 强化 intra‑platform 表征，显著提升跨平台 (无人机‑卫星) 检索 Recall。 |
| **[64]** | *Unsupervised Foundation Model‑Agnostic Slide‑Level Representation Learning* | 通过 **COBRA**（多模型对比、Mamba‑2 编码器）在特征空间对 WSIs 进行 unsupervised slide‑level学习，超越 SOTA slide encoder 4.4% AUC，且与 **未知特征提取器** 即插即用。 |
| **[66]** | *MambaDETR: Query‑based Temporal Modeling using State Space Model for Multi‑View 3D Object Detection* | 将 **Mamba (S4) 状态空间模型** 用于 3D 检测的时间融合
