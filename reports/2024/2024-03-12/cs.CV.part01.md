# 2024-03-12 · cs.CV · Part 1/1

> 论文数：108 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑12 cs.CV 每日研究动态报告  
**（共 108 篇论文）**  

> **报告撰写原则**  
> - 仅依据论文标题与摘要提供信息，严禁捏造。  
> - 保留所有英文专有名词（模型、数据集、方法等）原样。  
> - 对同一研究方向的论文先给出共性概述，再逐篇指出差异和亮点。  
> - 结构化呈现：热点方向 → 代表性工作 → 创新方法 → 未来值得关注的趋势。  
> - 兼顾技术细节与科普解释，使非专业读者也能把握核心贡献。  

---

## 1️⃣ 热点方向概览

| 序号 | 方向 | 主要技术关键词 | 涉及论文（编号） |
|------|------|----------------|-------------------|
| **A** | **多模态/跨模态大模型在检索、生成、校准中的新用法** | Diffusion‑based Sketch‑Image matching、CLIP‑prompt融合、视觉‑语言对齐、Zero‑Shot检索 | 1、3、5、7、9、28、31、45、46、66、92、93 |
| **B** | **3D 视觉感知与多传感器融合** | LiDAR‑Camera BEV 融合、稀疏‑LiDAR‑Camera 融合、光场、事件相机、点云姿态估计、全景 3D 场景生成 | 8、12、30、40、41、42、63、82、86、88、106 |
| **C** | **医学/健康影像的跨域、鲁棒与自适应技术** | AR 手术导航、DeepFake 检测、OOD 可靠性、深度图超分辨率、时空表征、基因表达预测、心脏 Echo 分割 | 2、6、11、15、17、19、47、59、62、89、101 |
| **D** | **域适应、通用化与鲁棒性** | Frequency‑aware 检测、单源领域泛化、统一无源迁移、对抗模态冲突 | 6、48、65、87 |
| **E** | **高效推理、轻量化与模型压缩** | 少步 Diffusion、残差‑Shift、LoRA 精细化、模块化剪枝、负向提示优化、事件流压缩 | 19、45、66、90、103 |
| **F** | **生成模型在内容控制与交互上的突破** | 视频运动控制、虚拟试衣、化妆迁移、故事生成、工件追踪、4D 生成、风格迁移 | 39、44、49、71、85、94、95、96、98、100 |
| **G** | **数据集、基准与评估体系建设** | 多语言文字检测、食品识别、室内定位、压缩暗图增强、儿童绘画审美、遥感建筑、3D 稠密字幕 | 13、35、67、68、70、72、76、96 |
| **H** | **可解释性、可靠性与不确定性量化** | 对象搜索的对比学习、Bounding Box 不确定性、深度估计的自蒸馏、解释性 XAI、置信度度量 | 4、10、27、30、41、58、81、84、104 |

> **总体趋势**：  
> 1. **跨模态大模型**（CLIP、LMM、LLM）被用于 **Zero‑Shot** 检索、视觉‑语言对齐、任务校准，且逐步摆脱大规模微调，转向 **轻量化 Prompt/Adapter** 方法。  
> 2. **3D 传感器融合** 正在从 **BEV 冲突消解**、**稀疏查询** 向 **事件相机/光场** 兼容的 **统一表示** 演进。  
> 3. **医学影像** 越来越依赖 **生成式模型**（Diffusion、VAE）进行 **自监督 / 低标注** 学习，以解决数据匮乏和域偏移。  
> 4. **安全与鲁棒**（DeepFake、OOD、域适应）仍是热点，**频域特征**、**因果发现**、**对抗模态冲突** 成为新思路。  
> 5. **高效推理** 通过 **少步扩散、LoRA 细粒度调优、模块化剪枝、负向提示** 等手段，显著降低计算成本，兼顾生成质量。  

下面对每一热点方向进行深入解读，并逐篇列出核心贡献。

---

## 2️⃣ 多模态/跨模态大模型的创新与应用  

### 2.1 共同特征  
- 大多数工作基于 **预训练的 CLIP / LLM** 进行 **跨模态特征提取**，但侧重点不同：检索、校准、文本生成或任务推理。  
- **Prompt / Adapter** 被普遍用于 **调动模型内部层次信息**（如 visual / textual prompts, sketch adapters），而不需要全模型微调。  
- 在 **Zero‑Shot** 场景下，**形状偏差（shape bias）** 与 **跨模态对齐** 成为提升性能的关键。  

### 2.2 代表性论文  
| 编号 | 题目 | 关键贡献 | 任务/数据集 | 亮点 |
|------|------|----------|-------------|------|
| **1** | Text-to-Image Diffusion Models are Great Sketch‑Photo Matchmakers | 首次把 **text‑to‑image diffusion** 用于 **Zero‑Shot Sketch‑Based Image Retrieval (ZS‑SBIR)**；发现 diffusion 模型天然具备跨模态桥接能力，提出 **层选取 + Visual/文本 Prompt** 两大技巧。 | 多个 SBIR 基准（Sketchy、TU-Berlin） | 大幅提升 category 与 fine‑grained 检索准确率。 |
| **3** | You'll Never Walk Alone: A Sketch and Text Duet for Fine‑Grained Image Retrieval | **双模态（Sketch+Text）** 组合，利用 **预训练 CLIP** 进行 **组合检索**，实现 **属性（颜色、上下文）** 与细节的共同表达。 | Fine‑grained 检索基准 | 触发 **Compositional Retrieval** 与 **属性转移** 新应用。 |
| **5** | It's All About Your Sketch: Democratising Sketch Control in Diffusion Models | 通过 **抽象感知框架**（Sketch Adapter + Adaptive Time‑step + Discriminative Guidance）让 **业余素描直接生成高质量图像**，且不再依赖文本 Prompt。 | 多类图像生成（LSUN、CelebA‑HQ） | 首次实现 **无文本、仅草图** 的高保真扩散生成。 |
| **7** | Calibrating Multi‑modal Representations: A Pursuit of Group Robustness without Annotations | 提出 **轻量级表示校准**：使用 **对比学习** 在不需要组标签的情况下提升 CLIP 对 **偏差特征** 的鲁棒性。 | Waterbirds、CelebA（带 spurious correlation） | 通过 **Deep Feature Reweighting** 实现 **group robustness** 的显著提升。 |
| **9** | Towards Zero‑shot Human‑Object Interaction Detection via Vision‑Language Integration | 利用 **CLIP 文本编码** 初始化 HOI 分类器，引入 **verb extraction decoder**、**additive self‑attention** 与 **跨模态交叉注意**，实现 **zero‑shot HOI** 检测。 | HICO‑DET、V‑COCO | 在全监督与 zero‑shot 两种设置下均领先。 |
| **28** | Textual Knowledge Matters: Cross‑Modality Co‑Teaching for Generalized Visual Class Discovery | **两阶段框架**（检索式文本生成 + 跨模态共教）利用 **LLM 生成类标签文本**，再通过 **视觉‑语言对齐** 改进 **Generalized Category Discovery (GCD)**。 | ImageNet‑1k、CUB、其他 GCD 数据集 | 在 **All accuracy** 上分别提升 7.7% / 10.8%。 |
| **31** | NavCoT: Boosting LLM‑Based Vision‑and‑Language Navigation via Learning Disentangled Reasoning | 为 **VLN** 任务设计 **Navigational Chain‑of‑Thought** 微调，使 LLM 能在每一步 **预测未来观测**、**匹配候选**、**决定动作**。 | R2R、RxR、R4R | 在 **LLM‑only** 路线上超过 GPT‑4 基线约 7% 相对提升。 |
| **45** | Block‑wise LoRA: Revisiting Fine‑grained LoRA for Effective Personalization and Stylization in Text‑to‑Image Generation | 对 **Stable Diffusion** 的每个 Transformer Block 施行 **细粒度 LoRA** ，实现 **概念个性化 + 风格迁移** 的高保真控制。 | 多种 T2I 场景 | 参数量与显存占用大幅下降，生成质量仍优于全微调。 |
| **46** | MoAI: Mixture of All Intelligence for Large Language and Vision Models | 利用 **外部视觉模型（分割、检测、SGG、OCR）** 的输出进行 **辅助信息压缩 + Mixture‑of‑Experts 融合**，显著提升 **Zero‑Shot VL** 任务。 | 多模态 VQA、OCR、关系推理 | 在 **不增模型体积** 情况下突破 SOTA。 |
| **66** | Optimizing Negative Prompts for Enhanced Aesthetics and Fidelity in Text‑To‑Image Generation | 引入 **NegOpt**：通过 **监督微调 + 强化学习** 自动优化 **负向 Prompt**（描述不希望出现的特征），提升 **Inception Score + 25%**。 | 大规模 T2I 基准 | 首个系统化负向提示学习方法。 |
| **92** | Bridging Different Language Models and Generative Vision Models for Text‑to‑Image Generation | **LaVi‑Bridge**：使用 LoRA + Adapter 将任意 **语言模型** 与 **视觉生成模型** 组合，无需改动原权重，实现 **跨模型即插即用**。 | 多种 T2I 场景 | 验证了 **语言/视觉模型自由组合** 的可行性。 |
| **93** | Beyond Text: Frozen Large Language Models in Visual Signal Comprehension | 将 **冻结的 LLM** 视作 **视觉推理器**，利用 **Vision‑to‑Language Tokenizer (V2T)** 将图像转为 LLM 词表，完成 **识别 / 生成 / 修复** 无需微调。 | ImageNet、COCO、VQA、去噪任务 | 开创 “**LLM 直接看图**” 的范式。 |

### 2.3 发展趋势与值得关注的方向  
- **Prompt‑Only 与 Adapter‑Only** 方案将继续取代大规模微调，尤其在资源受限的行业（医疗、AR）中。  
- **多模态共教（Co‑Teaching）** 与 **跨语言文本生成** 将进一步提升 **Zero‑Shot 分类/发现** 能力，研究重点可能转向 **自动文本标注质量提升**（如检索式生成的噪声过滤）。  
- **负向 Prompt** 的优化已展现显著提升，未来可能与 **安全检测（防止有害内容）** 结合，形成 **双向约束** 的生成控制框架。  

---

## 3️⃣ 3D 视觉感知与多传感器融合  

### 3.1 共性技术  
- **BEV（鸟瞰视图）空间** 仍是多模态融合的核心，但 **跨模态冲突**（Extrinsic 与 Inherent）被逐步识别并消除。  
- **稀疏查询 / Sparse‑LIF**：通过 **视角感知查询** 与 **不确定性感知融合** 提升稀疏 3D 检测性能。  
- **事件相机** 与 **Coded‑Aperture** 正被用于 **高帧率/低延迟光场、深度、场景流** 捕获。  

### 3.2 代表性工作  
| 编号 | 题目 | 创新点 | 任务/数据集 | 关键成果 |
|------|------|--------|-------------|----------|
| **8** | Time‑Efficient Light‑Field Acquisition Using Coded Aperture and Events | **单曝光** 同时获取 **图像帧 + Event 编码**，利用 **深度光学** 端到端训练；原型硬件 22 ms 完成光场采集。 | 自
