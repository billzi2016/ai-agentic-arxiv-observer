# 2024-09-27 · cs.CV · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑27 计算机视觉 (cs.CV) 研究动态报告**  
*共 67 篇最新论文（第 1/1 部分），全文基于摘要原文撰写，未进行任何捏造或推断。以下报告分为热点概览、代表性工作、创新方法、值得关注的趋势四大版块，并在每个版块中对相近主题的论文进行归类、共性总结以及逐篇细化阐述，力求为非专业读者提供可读性强的科普解释。*

---

## Ⅰ. 热点方向概览

| 序号 | 主题 | 涉及论文 (标题) |
|------|------|----------------|
| 1 | **医学影像增强与分析** | SinoSynth、Underwater Image Enhancement with Physical‑based Denoising Diffusion Implicit Models、ReviveDiff、Periorbital Distance Prediction、CemiFace、Explainable Artifacts for Synthetic Western Blot Source Attribution |
| 2 | **3D 重建、分割与姿态估计** | Search3D、DynaWeightPnP、Space‑time 2D Gaussian Splatting、SurfaceAI、Gaussian Heritage、S2O、FlashMix、UniCal、MASt3R‑SfM |
| 3 | **跨模态/多模态大模型 (MLLM / Diffusion)** | YOSS、GenesisTex2、FoodMLLM‑JP、UW‑DiffPhys、Emu3、Multimodal Pragmatic Jailbreak、Mark‑upDM、MM‑PlanLLM、Show and Guide、Fusion‑is‑all‑you‑need、ReviveDiff |
| 4 | **生成式模型 / Diffusion 的效率与安全** | Pruning then Reweighting (Diffusion), ReviveDiff, UW‑DiffPhys, Emu3, Multimodal Pragmatic Jailbreak, Detecting Dataset Abuse in Stable Diffusion, ReviveDiff (again), UW‑DiffPhys (again) |
| 5 | **域自适应、鲁棒性与噪声抵抗** | Robust Network Learning via Inverse Scale Variational Sparsification、Probabilistic Prototypical Pixel Contrast、Prompt‑Driven Temporal Domain Adaptation for Nighttime UAV Tracking、Inverse Scale Sparsification、Robust Network Learning、Query Matching for Spatio‑Temporal Action Detection |
| 6 | **主动学习、少样本与自监督** | AL‑GTD、Low‑Shot Counting by Detection and Segmentation (GeCo)、Self‑Supervised Controllable Generation (SCG)、Unsupervised Fingerphoto PAD with Diffusion、MinerU (文档抽取) |
| 7 | **知识蒸馏 & 模型压缩** | Harmonizing knowledge Transfer with Unified Distillation、Student‑Oriented Teacher Knowledge Refinement、MiniVLN、SoKD、LW2G、MCUBench、MiniVLN、MiniVLN (again) |
| 8 | **视频理解统一框架** | Temporal2Seq、Show and Guide、MM‑PlanLLM、Temporal2Seq |
| 9 **对象检测、跟踪与动作检测** | Query matching for spatio‑temporal action detection、PiVOT (视觉提示跟踪)、YOLOv8‑ResCBAM (儿童手腕骨折检测)、EyeTrAES (事件相机眼动跟踪)、Denoising Diffusion Implicit Model (UIE) |
| 10 **新型任务/数据集** | Off to new Shores (coastal flood forecasting)、FoodMLLM‑JP (日语食谱生成)、CVI‑to‑VR (犯罪现场 VR)、Chart QA for LLM evaluation、FlashMix、S2O、SurfaceAI、RevilDiff、Various benchmarks (MCUBench、CEMIFace等）|

> **总体趋势**  
> 1. **生成式模型+物理先验**：SinoSynth、GenesisTex2、UW‑DiffPhys、PhysGen、ReviveDiff 等将物理渲染或成像模型嵌入扩散网络，以提升可控性和跨域泛化。  
> 2. **跨模态大模型向“统一”迈进**：从传统的单模态任务（如目标检测）到多模态对话、计划指导、图文生成，出现了 **Emu3**、**MM‑PlanLLM**、**Temporal2Seq** 等“一体化”框架。  
> 3. **鲁棒/低资源学习**：逆尺度稀疏化、概率原型像素对比、主动学习 (AL‑GTD) 与自监督控制生成 (SCG) 等方法在噪声、域偏移、标注匮乏情景下表现突出。  
> 4. **3D 与真实世界交互**：Search3D、S2O、FlashMix、MASt3R‑SfM 等让 3D 场景从“静态模型”向“可交互·可感知”转变，对机器人、AR/VR、数字文物保护等应用意义重大。  
> 5. **模型压缩与边缘部署**：MiniVLN、LW2G、MCUBench、FlashMix 等聚焦在 **轻量化**、**实时** 与 **硬件友好** 的实现方式，符合嵌入式 AI 趋势。

---

## Ⅱ. 代表性工作详述

### 1. 医学影像——从物理模拟到跨域鲁棒

| 论文 | 关键贡献 | 方法亮点 | 任务/应用 |
|------|-----------|----------|-----------|
| **SinoSynth** | 提出基于物理的 CBCT 降解模型，实现无对齐数据的高质量合成 CT → CBCT 转换 | 使用物理参数随机化模拟噪声、金属伪影等；无需真实配准即可训练各种生成网络 | CBCT 图像增强、跨机构通用性 |
| **UW‑DiffPhys** | 将轻量化物理‑based 前置网络与 DDIM 结合，实现低算力水下图像增强 | 替换 UW‑DDPM 中重型 U‑Net 为轻量化物理网络+U‑Net；非马尔科夫采样加速 | 水下机器人实时视觉 |
| **ReviveDiff** | 统一恢复模型，兼容雨天、低光、烟雾、夜雾、浸水等 5 大恶劣天气 | 基于扩散的宏观‑微观质量因子（锐度、噪声、颜色等）并使用统一网络结构 | 恶劣天气图像恢复，提升下游任务可靠性 |
| **Periorbital Distance Prediction** | 结合专用 segmentation网络与传统测距，取得比 SAM 更低误差；在 OOD 环境下仍保持鲁棒 | 在健康眼部数据上训练，评估多疾病、不同成像条件；距离特征对 OOD 分类尤为有效 | 眼眶距离测量、疾病分类 |
| **CemiFace** | 基于扩散的“半硬”合成，生成与身份中心相似度可控的合成脸，实现更具判别力的合成数据 | 通过控制采样的相似度分布实现“中心‑半硬”样本；对比传统 GAN/扩散生成的识别性能 | 隐私友好的人脸识别训练数据 |
| **Explainable Artifacts for Synthetic Western Blot** | 首次从可解释的伪影角度出发，对合成科研图像进行来源 attribution | 通过分析 GAN / Diffusion 生成的微观伪影，实现开放集模型识别 | 科研图像伪造检测、学术诚信保障 |

**科普解释**：这些工作共同强调“**物理先验+生成模型**”的价值——先用已知的成像规律（光的吸收、散射、相机噪声等）生成合成图像，再用强大的扩散网络学习细节，从而在数据稀缺、跨机构或恶劣环境下仍能保持高质量输出。

### 2. 3D 场景感知与交互

| 论文 | 核心创新 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **Search3D** | **层级化的开放词汇 3D 分割**：支持对象、部件、材料等多粒度检索 | 采用层级标签结构，将 CLIP‑style 文本嵌入投射到点云特征；新建 MultiScan‑Part 基准 | 在 MultiScan、ScanNet++ 上显著超越基线 |
| **DynaWeightPnP** | **实时、无对应点的 PnP 求解**：通过 RKHS + 动态加权消除旋转‑平移歧义 | 迭代加权最小二乘 + 动态权重子问题；在血管中心线配准实验达 60 Hz | 用于介入手术导航 |
| **Space‑time 2D Gaussian Splatting** | 对 **复杂动态场景** 的高精度表面重建 | 学习 2D Gaussian splat，施加深度与法线正则；可分离视角遮挡 via compositional opacity | 多人交互、人与物体交互视频集 |
| **SurfaceAI** | 自动从街景影像生成 **道路表面质量** 大规模数据集 | 基于 Mapillary 开源影像训练分类/质量预测网络，生成 GPS 对齐的路面标签 | 为城市道路维护、自动驾驶提供基础资产 |
| **Gaussian Heritage** | 基于 Gaussian Splatting 完成 **文化遗产数字化**，并在同一框架内完成 3D 语义分割 | 只需普通手机拍照，利用新颖的分割头实现对象级分割 | 适用于博物馆文物的快速数字化 |
| **S2O** | **静态 → 可打开** 任务：从静态 3D 模型自动生成可开合部件、内部几何 | 检测可开部件 → 运动预测 → 内部几何补全；提供全新数据集 | 为机器人抓取、交互式虚拟实验提供素材 |
| **FlashMix** | **地图‑自由 LiDAR 定位**：利用 frozen backbone + MLP mixer 快速收敛 | 本地特征混合 + 对比学习正则；训练时间提升数十倍 | 在公开 LiDAR 本地化基准上实现实时姿态预测 |
| **UniCal** | **无标定点的多传感器标定**：差分体素渲染 + 表面对齐 loss | 同时学习 LiDAR、摄像头外参与 scene representation；无需棋盘格 | 大规模车队标定实验展示出与传统方法相当甚至更优的精度 |
| **MASt3R‑SfM** | **基于 3D 基础模型的全局 SfM**：局部重建 → 低内存全局对齐；线性检索替代二次匹配 | 可处理任意顺序图像，显著降低算力需求 | 在小/中规模 SfM 数据集上表现均衡 |

**科普解释**：过去的 3D 重建往往需要**密集的手工标注**或**精确的相机/激光雷达标定**。上述工作利用**自监督特征、物理约束、以及大模型的通用特征**，实现了 **“无标定、少标注、实时”** 的 3D 场景感知，让机器人、AR/VR、城市管理等场景的部署成本大幅降低。

### 3. 多模态大模型的演进与安全

| 论文 | 目标 | 方法 | 实验亮点 |
|------|------|------|----------|
| **YOSS** (“You Only Speak Once to See”) | 首次将 **语音** 用作视觉对象 grounding 信号 | 预训练音频模型 + 视觉模型，使用对比学习实现跨模态对齐 | 在 Audio Grounding 场景中显著提升定位准确性 |
| **GenesisTex2** | 高质量 **文本到纹理** 生成，解决 2D‑3D 域差 | 局部注意力重加权 + 潜空间合并，保持跨视角一致性 | 在纹理一致性指标上领先现有方法，且无需额外 fine‑tune |
| **FoodMLLM‑JP** | 使用多语言 MLLM (LLaVA‑1.5、Phi‑3 Vision) 生成 **日语菜谱** | 在 5k 日式菜谱上微调，超越 GPT‑4o 的配料召回 | 验证 MLLM 在非英语专业领域的潜力 |
| **Emu3** | 只靠 **next‑token 预测** 统一视觉、文本、视频生成与感知 | 将图像/视频离散化 → 单一 Transformer 训练；与 SDXL、LLaVA‑1.6 比肩或超越 | 展示了统一 token 模型在多模态任务上的强大潜力 |
| **MM‑PlanLLM** | 支持 **计划执行** 的多模态对话模型 | 两大任务：视频片段检索 + 步骤生成；多阶段多任务微调 | 在计划‑导向对话基准上表现领先 |
| **Show and Guide** | 通过视觉提示辅助 **指令计划** 的生成 | 交叉模态检索 + 视觉‑感知步骤生成 | 能实现跨模态 “计划↔视频” 对齐 |
| **Multimodal Pragmatic Jailbreak** | 揭露 T2I 扩散模型在 **多模态组合攻击** 下的安全漏洞 | 构建“视觉文本”混合 jailbreak 数据集，评估 9 大模型 | 所有模型均出现 10%‑70% 的不安全生成，现有过滤失效 |
| **Detecting Dataset Abuse in Stable Diffusion** | 在 **Stable Diffusion** 细调阶段检测数据泄露 | 两阶段水印 + 隐写 + 少量修改 (2% 数据) 即可高检出率 | 提供了实用的版权保护工具 |
| **ChartQA‑Driven LLM Evaluation** | 用 VQA 对 LLM 生成的图表进行 **自动评估** | 通过 ChartQA、PlotQA 测试 GPT‑3.5 Turbo、Llama 3.1‑70B | 发现 LLM 仍远不及人类手绘图表的准确性 |
| **ReviveDiff** (同上) | 统一的恶劣天气图像恢复网络 | 基于扩散模型，兼顾宏观‑微观图像质量因素 | 在 7 大基准上均领先目前 SOTA |

**科普解释**：多模态大模型正从“**单一语言或视觉**”走向“**语言‑视觉‑音频‑视频**”的统一体。**Emu3** 展示了仅靠下一个 token 预测就能兼容所有模态的可能；**YOSS** 与 **MM‑PlanLLM** 则把**语音**、**计划**、**视频**引入交互式 AI，打开了更自然的人机交互大门。同时，**安全与版权** 的关注也在同步上升：从 **Jailbreak** 到 **Dataset Watermarking**，说明社区已意识到大模型的“双刃剑”属性。

### 4. 域自适应、鲁棒性与少标注学习

| 论文 | 关键技术 | 适用场景 | 主要实验 |
|------|----------|----------|----------|
| **Robust Network Learning via Inverse Scale Variational Sparsification** | 逆尺度变分稀疏化，层级学习大尺度特征，抑制小尺度噪声 | 自然噪声、对抗攻击、低分辨率 | 在多种噪声基准上显著提升鲁棒性 |
| **Probabilistic Prototypical Pixel Contrast (PPPC)** | 像素 embedding 用多元高斯建模，概率原型对比 | 语义分割跨域 (合成→真实、昼→夜) | 在最困难的白天→夜晚任务上 +5.2% mIoU |
| **Prompt‑Driven Temporal Domain Adaptation (TDA) for Nighttime UAV Tracking** | 时间特征生成器 + 逐帧判别器，使用 **Prompt‑driven Object Miner** 自动标注夜间视频 | UAV 夜间目标跟踪 | 在自建长时序夜间基准上显著提升 |
| **Query Matching for Spatio‑Temporal Action Detection** | 在 DETR 基础上跨帧 **query 匹配** 保持对象一致性 | JHMDB21 动作检测 | 通过 query shift 提升显著 |
| **AL‑GTD** | 主动学习 + 超参数自适应采样 + 伪标签，减少对全量标注的依赖 |
