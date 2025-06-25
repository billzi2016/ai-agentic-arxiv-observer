# 2025-06-24 · cs.CV · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑24 cs.CV 研究动态报告  

**本文根据 arXiv 当日 75 篇 cs.CV 论文的标题与摘要，客观梳理出当前的热点研究方向、代表性工作、技术创新点以及值得关注的趋势。**  
所有专有名词、模型、数据集均保留原英文形式，避免自行推断未在摘要出现的信息。为帮助非专业读者，我们在每段后附上简要科普解释。

---

## 1️⃣ 当日热点方向概览  

| 序号 | 方向 | 关键技术/关键词 | 代表性论文（标题） |
|------|------|----------------|-------------------|
| 🔹 | **开放词汇视觉‑语言模型（Open‑Vocabulary VLM）** | 语言感知嵌入、Grounding‑DINO、SAM、Chain‑of‑Thought、跨模态安全 | OpenWildlife、Open‑VOC Camouflaged Object Segmentation、MSR‑Align、Emergence of Text Readability、Visual Hallucination Detection |
| 🔹 | **长时视频理解与高效注意力** | KV‑稀疏化、Chunk‑Prefill、Parallel Encoding、Radial Attention、Decomposable Flow Matching | Video‑XL‑2、PEVLM、Radial Attention、Decomposable Flow Matching |
| 🔹 | **多模态/多源数据融合与域适应** | 自监督、协同‑对抗学习、特征对齐、跨模态对齐、记忆机制 | Self‑Paced CAN、Progressive Modality Cooperation、MSR‑Align、AMF‑MedIT、Memory‑Augmented Multimodal Survival Prediction |
| 🔹 | **医学影像与临床大语言模型** | CT VQA、报告纠错、跨模态安全、光学–电磁多模态、少样本、特征调制 | MedErr‑CT、ReMAR‑DS、UltraAD、AMF‑MedIT、PathLUPI、Surgery‑R1 |
| 🔹 | **遥感、航空与高分辨率图像处理** | 3D‑Selective Scan、全局‑局部交叉注意、频域特征、谱感知、超高分辨率分割 | 3D‑SSM、GLCANet、MambaOutRS、SMARTIES、HMSViT |
| 🔹 | **数据集与基准建设** | UAV V2X、航空‑地面协同、古文字、弱光去模糊、海底显著实例分割、3D‑Part 语义分割 | OpenWildlife、AirV2X‑Perception、Ancient Script Review、Deblurring‑in‑the‑Wild、USIS16K、3D‑PU |
| 🔹 | **生成模型与高效训练** | 分层扩散、层次化采样、噪声‑抑制采样、迁移学习、Few‑Shot CLIP 调整 | Hierarchical Diffusion Downscaling、SimpleGVR、Decomposable Flow Matching、UltraAD、GenHSI |
| 🔹 | **模型效率、去重与压缩** | 自适应数据去重、Token Merging、稀疏注意、低秩适配、梯度积分抽样 | AdaDeDup、ToSA、Radial Attention、Sampling Matters in Explanations |
| 🔹 | **机器人/嵌入式感知与导航** | 视觉‑语言‑动作、记忆‑空间层次、空中‑地面协作、气体‑声‑视觉融合 | Mem4Nav、UniVLA、AirV2X、Airway Skill Assessment、Gait‑Based Guiding System |
| 🔹 | **其他细分应用** | 人体姿态、船舶字幕、MAV 检测、运动捕捉、体育视频分析、群体计数等 | Da Yu、EvDetMAV、3D‑Affordance Detection、ZIP、Bind‑Your‑Avatar、HOIverse |

> **科普提示**：  
> - **VLM**（Vision‑Language Model）指能够同时理解图像与文字的模型，常通过对比学习让图像特征与语言特征在同一向量空间对齐。  
> - **开放词汇**意味着模型可以接受任意自然语言描述的类别，而不局限于预先定义的标签。  
> - **KV‑稀疏化**是指在 Transformer 的 Key‑Value 记忆中仅保留对当前任务重要的条目，从而降低显存占用。

---

## 2️⃣ 方向细分与代表性工作详解  

下面按照上述热点方向逐一展开，**先概括共性挑战与解决思路，再对每篇论文进行核心贡献、方法要点、实验场景与数据集的简要描述**（约 1‑2 句科普解释）。

### 2.1 开放词汇视觉‑语言模型（Open‑Vocabulary VLM）

| # | 论文 | 核心贡献 & 方法亮点 | 任务/场景 | 数据/实验 |
|---|------|-------------------|-----------|-----------|
| 1 | **OpenWildlife** | 将 **Grounding‑DINO** 与语言感知嵌入相结合，实现 **open‑vocabulary 多物种野生动物检测**；提出 **k‑NN + BFS** 搜索算法，仅查看 33% 图像即可覆盖 95% 目标。 | 航拍（陆地、海洋）生物多样性监测 | 15 公开数据集，7 个全新物种测试集，mAP50 达 0.981（微调）/0.597（零样本） |
| 12 | **Open‑Vocabulary Camouflaged Object Segmentation (OVCOS)** | **VLM‑guided级联框架**：用 VLM 特征为 **Segment Anything Model (SAM)** 生成显式提示；分类阶段使用 **alpha‑channel 软空间先验** 保持全图上下文，避免硬裁剪导致的域差距。 | 隐蔽目标检测与分类（自然、海底等） | 在 OVCOS 基准与传统隐蔽目标分割数据上均取得显著提升 |
| 24 | **Emergence of Text Readability in Vision Language Models** | 系统性分析 VLM 训练过程，发现 **文本可读性** 在训练后期突现；对比 **语义理解** 的渐进式提升，提出针对文本阅读的训练策略建议。 | VLM 训练行为分析 | 在多种 VLM（如 CLIP、BLIP）上进行实验，对比不同迭代阶段的文本识别能力 |
| 5 | **MSR‑Align** | 构建 **Multimodal Safety Reasoning** 数据集，包含 **policy‑grounded** 文本与视觉安全准则；引入 **多模态审判器** 过滤低质量样本；Fine‑tune 后显著提升对 **文本/视觉‑语言 jailbreak** 的鲁棒性。 | VLM 安全对齐、风险评估 | 在多种 VLM（如 LLaVA、MiniGPT‑4）上评估，误触率下降 30%+ |
| 37 | **Visual Hallucination Detection via Evidential Conflict** | **PRE‑HAL** 数据集覆盖感知与推理层面的视觉幻觉；提出基于 **Dempster‑Shafer 证据冲突** 的不确定性估计方法，使用 **mass function** 计算特征冲突度。 | LVLM 幻觉检测 | 在 LLaVA‑v1.5、mPLUG‑Owl2/3 上实现 AUROC 提升 4‑10% |
| 48 | **PEVLM** | **Parallel Encoding**：将长视频划分为块 + 共享 sink 块，保持 **Full‑Attention** 的位置信息；将注意力复杂度从 $O((TN)^2)$ 降至 $O(TN)$，在 **长视频 VLM** 中实现 **7.47×** 加速与 **40%** 端到端延迟下降。 | 长视频理解（多模态） | 在多模型（FrozenBiLM、Flamingo）上实验，验证在 **Task Completion**、**VQA** 等指标上不降分甚至提升 |
| 4 | **Video‑XL‑2** | **Task‑aware KV 稀疏化**：① **Chunk‑based pre‑filling**（块内全注意力、块间稀疏注意力），② **Bi‑level key‑value decoding**（依据任务重要性重新加载稠密或稀疏 KV）。 | 超长视频（>10k 帧）理解 | 在 5 大长视频基准上超越现有轻量模型，单 NVIDIA A100 可在数秒内处理千帧 |

> **科普**：VLM 通过学习图像与文本的对应关系，能够在“看到图像后说话”。开放词汇 VLM 进一步让用户用自然语言随意指定检测目标，而不需要预先训练的固定类别。

### 2.2 长时视频理解与高效注意力

| # | 论文 | 方法要点 | 适用任务 | 数据/基准 |
|---|------|----------|----------|-----------|
| 4 | **Video‑XL‑2**（同上） | KV 稀疏化（块级+双层） | 长视频分类、检索 | 长视频基准（e.g., Ego4D、Charades） |
| 48 | **PEVLM**（同上） | 并行编码 + 共享 sink block | 长视频 VLM 预训练/微调 | 多模型、多基准 |
| 67 | **Radial Attention** | **$O(n \log n)$ 稀疏注意**：利用 “Spatiotemporal Energy Decay” 令远时空 token 的注意窗口随距离指数衰减；兼容 LoRA 微调扩展生成长度 4×。 | 视频生成（Diffusion） | Wan2.1‑14B、HunyuanVideo、Mochi 1 |
| 60 | **Decomposable Flow Matching (DFM)** | 在 **Laplace 金字塔** 多尺度上独立执行 **Flow Matching**，实现 **Progressive Generation** 的简洁方案；保持单模型、无额外 stage 设计。 | 图像/视频生成 | Imagenet‑1k 512px、FLUX 微调 |
| 59 | **SimpleGVR** | 为 **latent‑cascaded 视频超分辨率** 设计两套 **降质策略**，匹配底层生成模型特征；引入 **时序单元交叉** 与 **稀疏局部注意**，显著降低计算。 | 视频超分辨率 | 对比 VDM、LDM 等基线 |
| 46 | **VideoPCDNet** | **频域相位相关** + **对象原型**，在频率域递归解析视频，得到对象基元的变换表示；实现无监督对象分解与预测。 | 无监督对象追踪、未来帧预测 | 多个合成数据集 |
| 62 | **Active View Selector** | 将 **主动视角选择** 视为 **2D IQA** 任务，使用 **CrossScore** 预测多视图 SSIM，以识别当前渲染最差视角并补采。 | Novel View Synthesis、3D 重建 | NeRF‑based 数据集，速度提升 14‑33× |

> **科普**：视频模型的计算瓶颈主要在于 **self‑attention** 的二次复杂度。稀疏或并行化技术通过只关注局部或重要信息，大幅削减显存和算力需求。

### 2.3 多模态/多源数据融合与域适应

| # | 论文 | 创新点 | 任务 | 实验数据 |
|---|------|--------|------|----------|
| 8 | **Self‑Paced CAN (SPCAN)** | **Collaborative + Adversarial** 双策略统一为 **正/负 权重** 的域分类器；低层协同学习 **domain‑specific**，高层对抗学习 **domain‑invariant**；引入 **自适应伪标签** 逐步加硬 | 无监督域适应（分类、视频动作） | Office‑31、ImageCLEF‑DA、VISDA‑2017、UCF101‑10、HMDB51‑10 |
| 15 | **Progressive Modality Cooperation (PMC)** | 两阶段 **模态可靠伪标签** 选取 + **跨模态生成 (MMG)** 在目标域缺失模态时生成补全；使用 **对抗学习** 解决分布差， **加权伪语义** 保持语义一致。 | 多模态域适应 (RGB+Depth) 与 **PI** 场景 | 3 图像、8 视频跨域数据集 |
| 5 | **MSR‑Align**（同上） | **policy‑grounded** 多模态推理数据集，强化 **安全** 方向的对齐；多模态审判器过滤低质量样本。 | VLM 安全对齐 | 多种 VLM |
| 29 | **AMF‑MedIT** | **Align‑Modulation‑Fusion** 框架：① 维度对齐的 **Adaptive Modulation**，② **FT‑Mamba** 高效表格编码，③ **噪声/泄漏** 损失抑制表格噪声。 | 医学图像+表格（影像‑临床） | 多模态医学基准（CT+血液指标等） |
| 17 | **Memory‑Augmented Incomplete Multimodal Survival Prediction** | 使用 **超图学习** 跨 Slide 与基因特征，同时引入 **记忆模块** 在缺失模态时补偿；解决 **模态不平衡** 与 **不完整数据**。 | 病理‑基因生存预测 | TCGA 5 数据集 |
| 16 | **RetCoP** | **Continual Vision‑Language Pre‑training**：增量加入不同视网膜成像模态；**离线回放** + **非对角信息蒸馏** 防止灾难遗忘。 | 视网膜多模态统一模型 | Fundus 多模态数据（彩照、OCT、红外等） |
| 30 | **Sampling Matters in Explanations** | 通过 **特征抑制** 生成满足自然图像分布的采样，提升 **梯度积分** 的解释确定性；对比噪声加入导致的低可信度。 | 可解释性归因（Grad‑CAM、Integrated Gradients） | ImageNet 大规模评估 |
| 70 | **ToSA** | 融入 **深度图生成的空间 Token** 与视觉 Token，以 **空间感知** 引导 **Token Merging**，在 ViT 前层保持结构信息。 | ViT 加速 | 多视觉与 Embodied QA 基准 |
| 72 | **AdaDeDup** | **Hybrid Data Pruning**：先基于密度剔除冗余，再用 **代理模型** 按聚类自适应阈值微调；显著降低大规模检测数据集（Waymo、COCO、nuScenes）训练成本。 | 大规模目标检测数据高效训练 | 数据集裁剪 20% 仍
