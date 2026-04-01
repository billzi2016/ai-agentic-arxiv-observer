# 2026-03-30 · cs.CV · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑30 计算机视觉（cs.CV）每日研究动态报告**  
（共 123 篇论文，按技术主题归类，力求在不增添未出现信息的前提下，完整呈现每篇工作的核心贡献、方法要点、任务场景以及实验对象或应用方向）

---

## Ⅰ. 生成式模型与高效合成（Diffusion / NeRF / 3D‑GS 系列）

| 论文 | 关键贡献 | 方法亮点 | 任务 / 场景 | 实验对象 |
|------|----------|----------|--------------|----------|
| **FlashSign** | 首个 **pose‑free** 的手语视频生成框架，实现实时合成。 | 基于最先进的 **diffusion backbone**，直接从自然语言映射到手语视频；提出 **Trainable Sliding Tile Attention (T‑STA)**，在训练与推理阶段均引入可学习稀疏性，利用时空局部性加速推理。 | 手语视频合成（自然语言 → 手语） | 公开手语数据集；代码已开源 |
| **Drift‑AR** | 将 **预测熵** 统一用于 AR‑阶段与 Diffusion‑阶段的加速，实现 **1‑NFE**（单步）视觉解码。 | 采用 **Entropy‑Informed Speculative Decoding** 与 **Anti‑Symmetric Drifting** 两个熵驱动模块；熵一次计算即可驱动两阶段，无额外开销。 | 文本到图像的自回归‑Diffusion 混合生成 | MAR、TransDiff、NextStep‑1 基准 |
| **Attention Frequency Modulation (AFM)** | 在 **Cross‑Attention** 频谱层面实现训练‑free 控制，能够细粒度调节局部与全局注意力。 | 将跨模态注意力视作时空信号，提取 **Fourier Power**；通过频谱重加权并结合 **token‑allocation entropy** 实现可插拔的推理时干预。 | Diffusion 文本‑图像生成的编辑与风格控制 | Stable Diffusion 系列 |
| **EdgeDiT** | 系列硬件感知的 **Diffusion Transformers**，在移动 NPU（Qualcomm Hexagon、Apple ANE）上实现 **20‑30% 参数削减、36‑46% FLOPs 下降、1.65× 延迟降低**。 | 硬件感知的结构冗余裁剪 + 端到端训练；保持原有 DiT 扩展性与高质量图像合成。 | 通用图像生成（手机端） | 官方 DiT 基准（FID、推理时延） |
| **DreamLite** | 首个 **统一 on‑device** 的扩散模型，兼顾 **T2I 生成** 与 **文本驱动编辑**，参数仅 **0.39B**，支持 **4 步** 采样（<1 s/1024²）在普通手机上运行。 | 移动 U‑Net 剪枝 + **Spatial‑Concat** 条件化；**任务渐进预训练**（生成 → 编辑 → 联合）+ RL 微调。 | 文本到图像生成 / 文本引导编辑 | 小米 14、Xiaomi 14 等手机实测 |
| **On‑the‑fly Repulsion** | 在 **Diffusion Transformers** 的 **Contextual Space** 中注入 **即时排斥**，在保持语义对齐的前提下显著提升多样性，且对 Turbo/Distilled 模型仍有效。 | 通过在 Transformer Block 间插入 **Repulsion Layer**，调节跨模态注意力的相似度分布；计算成本极低。 | 文本到图像的高多样性生成 | 多个 SD 系列模型 |
| **PhysHDR‑GS** | 首个 **物理驱动 HDR‑NVS** 框架，显式建模 **内在反射** 与 **可调环境光**，突破传统 **Tone‑Mapping** 约束。 | 双分支结构：**Image‑Exposure (IE)** 与 **Gaussian‑Illumination (GI)**；引入 **HDR‑Consistency Loss** 与 **illumination‑guided gradient scaling**。 | 多曝光 LDR 转 HDR 新视图合成 | 合成/真实 HDR 数据集（PSNR +2.04 dB） |
| **RehearsalNeRF** | 在强动态光照下实现 **NeRF** 的几何一致性学习，显式分离 **投射光颜色** 与 **场景辐射**。 | 利用静态灯光 **rehearsal stage** 捕获的图像约束光照向量；引入 **光照向量可学习** 与 **光流正则** 解耦动态物体。 | 动态光照场景编辑、Novel View Synthesis | 合成/真实动态光照数据 |
| **SVGS** | 单视角 **3D Gaussian Splatting** 文本驱动编辑，解决多视图编辑不一致问题。 | 只使用 **一致视角** 的 multi‑view diffusion 为编辑提供参考；稀疏 3D‑GS 作为几何载体，实现 **编辑效率** 与 **视图一致性** 双提升。 | 文本驱动 3D 场景编辑 | 多视图基准（速度 + 质量） |
| **ObjectMorpher** | 将 2D 编辑映射到 **可微分的 3D Gaussian Splatting**，实现 **非刚性变形** 与 **光照/颜色统一**。 | 通过 **ARAP** 约束的图形非刚性变形 + **Composite Diffusion** 融合；支持交互式控制点拖拽。 | 高保真 2D‑3D 融合编辑 | 多类别图像编辑基准（KID、LPIPS） |
| **4DSurf** | 泛化 **动态场景表面** 重建的 **Gaussian‑Splatting** 框架，克服大形变与时间不一致。 | 引入 **Gaussian‑Deformation‑induced SDF Flow Regularization** 与 **Overlapping Segment Partitioning**，在时间段内保持小形变。 | 大变形动态场景表面重建 | Hi4D、CMU Panoptic（Chamfer 距离提升） |
| **PhysHDR‑GS** 已列，**Phys‑HDR‑GS** 与 **PhysHDR‑GS** 为同一篇（避免重复）。 |

---

## Ⅱ. 多模态视觉语言模型（VLM）与跨视角推理

| 论文 | 关键贡献 | 方法亮点 | 任务 / 场景 | 数据 / 评测 |
|------|----------|----------|--------------|--------------|
| **JaWildText** | 首个 **日文场景文本** 基准，覆盖 **垂直排版、混合文字** 等语言特性。 | 3,241 张现场图像、1.12 M 字符标注；提供 **STVQA、Receipt KIE、Handwriting OCR** 三种任务。 | VLM 在日文场景文字理解 | 3 大任务的 14 种 VLM 评测（平均 0.64） |
| **CDH‑Bench** | 提出 **Commonsense‑Driven Hallucination (CDH)** 测评，实现 **视觉证据 vs. 常识** 冲突诊断。 | 构造 **计数、关系、属性** 三类冲突；提供 **CF‑Acc、CS‑Acc、CFAD、CCR、RPD** 指标。 | VLM 视觉可信度评估 | 多个前沿 VLM（二选一）实验 |
| **XVR (Cross‑View Relations)** | 大规模 **跨视角空间关系** 数据集（100K QA），促进 VLM 多视角空间推理。 | 包含 **Correspondence / Verification / Localization** 三大任务；配合机器人轨迹，验证在 **MindCube, RoboSpatial, RoboCasa** 上的提升。 | 多视角空间推理、机器人操作 | 18K 3D 场景、70K 轨迹 |
| **MolmoPoint** | 为 VLM 引入 **Grounding Tokens**，实现直接 **视觉 token 选取** 而非坐标生成。 | 三层指向 token（粗选 → 细选 → 位置），顺序生成、相对位置编码、**No‑More‑Points** 类别。 | 视觉定位、GUI 操作、视频追踪 | PointBench（70.7%）、ScreenSpotPro（61.1%）等 |
| **CLIP‑AUTT** | **Action Unit** 作为结构化提示，引入 **测试时个性化** (TTA) 来适应未见主体的细粒度情绪。 | 通过 **Entropy‑guided temporal window** 与 **prompt tuning** 实现视频级 AUs 动态适配。 | 视频细粒度情绪识别（BioVid、StressID、BAH） | 超越所有 CLIP‑based FER 与 TTA 基线 |
| **ExFusion** | 将 **Mixture‑of‑Experts (MoE)** 能力迁移到 **Transformer** 预训练，无额外存储/部署开销。 | 初始化阶段将 FFN 扩展为多专家；训练期间 **权重融合** 成单一专家用于前向计算；训练后 **融合权重** 合并专家。 | 视觉 / 语言多任务的 Transformer 预训练 | 多个 CV 与 NLP 基准验证 |
| **CLIP‑Explanation (EZPC)** | 将 **CLIP** 零样本预测映射到可解释 **概念空间**，无需概念标注。 | 使用语言描述学习 **概念投影**，对齐与重构双目标保持语义结构。 | 零样本图像分类可解释性 | CIFAR‑100、CUB‑200‑2011、Places365、ImageNet‑100/1k |
| **Domain‑Invariant Prompt Learning (DiCoOp)** | 在 **CoOp** 基础上加入 **对抗训练**，学习 **域不变的软提示**。 | 通过对抗 loss 强制提示在不同域间保持不变性。 | 视觉语言模型在 **Domain Generalization** 场景下的零样本分类 | 多域视觉分类基准 |
| **Hydra** | 单模型兼顾 **检索（ColBERT‑style）** 与 **生成（autoregressive）** 两大功能。 | 使用 **LoRA** 适配检索分支，关闭时恢复原始生成权重，实现 **KV‑cache‑aware** 解码。 | 文档检索 + 生成统一部署 | Qwen3.5‑4B、0.8B 规模 |
| **AIBench** | 第一次用 **VQA** 来评估 **学术插图** 的 **视觉‑逻辑一致性**，并提供美学评分。 | 四层层级问题从方法描述抽象至细节；利用 VLM 进行答案评估，降低对评估模型的依赖。 | 学术插图生成质量评估 | 公开评测代码与基准 |
| **GEditBench v2** | 更加人类对齐的 **图像编辑** 基准，覆盖 23 类编辑任务 + 开放式指令。
