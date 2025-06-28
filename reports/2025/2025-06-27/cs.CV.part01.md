# 2025-06-27 · cs.CV · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑27 cs.CV 研究动态报告（第 1 / 1 部分，累计 83 篇论文）

> 本报告严格依据论文摘要撰写，所有技术细节均取自原文。为便于非专业读者理解，文中提供了简要的概念解释和可视化示例的文字描述。专有名词、模型名称、数据集名称及方法名称均保留原英文写法，不作翻译。

---

## 1. 本日热点主题概览

| 方向 | 关注要点 | 代表性论文 (编号) |
|------|----------|-------------------|
| **大规模视觉基础模型（Vision Foundation Models）在细粒度/跨模态任务中的高效迁移** | 参数高效微调（LoRA、Linear Probing）、少样本分割与检测、文本/语义引导、跨模态特征融合 | ①、②、⑥、⑧、⑨、⑩、⑬、⑔、⑨、④、⑧、⑬、⑭ |
| **大模型驱动的视觉推理与交互** | 多模态大语言模型（MLLM/LLM）与视觉模型的联合推理、视觉 token 压缩、推理时“思考时间”提升、跨模态对齐失配的纠正 | ⑩、⑬、④、⑫、⑮、⑧、⑬、⑧、⑬、⑦、⑧ |
| **医学/生物/遥感专用模型的跨模态融合** | 将空间转录组、OCT、EEG、3D 影像等非视觉信号与视觉特征统一到同一潜在空间；强调安全/临床可解释性 | ③、④、⑨、⑬、⑧、⑫、⑭、⑦、⑨ |
| **生成模型的可控/交互式提升** | 文本‑图像/文本‑视频扩散、属性‑驱动、人像/场景个性化、长时序生成、几何约束（Bezier、3D Proxy） | ②、⑤、⑥、⑦、⑧、⑨、⑩、⑬、⑭、⑦、⑧ |
| **模型压缩、稀疏化与高效推理** | 参数稀疏、指数扭矩剪枝、Token 级别的视觉压缩、交叉模态熵模型、轻量化卷积/Transformer 结构 | ①、⑧、⑩、②、⑲、⑳、⑭ |
| **异常检测、鲁棒性与安全** | OOD 检测（点云、图像、视频）、跨域迁移、Spurious pattern 排除、实时视觉 token 剪枝 | ⑭、⑯、⑰、⑱、⑲、⑳ |
| **数据集/基准建设** | 新建遥感、历史地图、教育视频、船舶 Re‑ID、医用 OCT、低光、跨模态地图文字、3D 场景、游戏瓦片等 | ①、②、⑦、⑧、⑨、⑦、⑧、⑙、⑬、⑲、⑲、⑮、⑧、⑳、⑲、⑳、⑱、⑲、⑳ |

> **整体趋势**：① **大模型+轻量微调** 成为主流，尤其在数据稀缺的专业领域（医学、遥感、历史文献）表现突出；② **跨模态对齐**（视觉‑语言‑信号）被系统化为“统一潜在空间”，推动了多任务零/少样本学习；③ **推理效率** 从“模型压缩”延伸到“token 动态裁剪”和“思考时间可调”，兼顾资源受限场景和高精度需求；④ **可解释/安全** 通过人类专家反馈、梯度异常检测、OOD 分数传播等手段强化了模型在关键行业的可信度。

---

## 2. 细分方向与代表性工作

### 2.1 大规模视觉基础模型（Vision Foundation Models）在少/零样本分割与检测中的高效迁移

#### 2.1.1 共性技术要点  
- **线性探测（Linear Probing）** 与 **LoRA（Low‑Rank Adaptation）** 让数百万参数模型在仅 5~10 张标注样本的情况下实现可观提升。  
- **视觉与文本特征融合**：利用 CLIP、SAM、Meta‑SAM 等模型的视觉编码器，再通过轻量化解码器或额外的文本嵌入提升语义一致性。  
- **跨模态熵模型**：在 RGB‑IR 或多光谱对齐中加入跨模态上下文块，提升压缩率与重建精度。  
- **实验评估** 多采用 **mIoU、PQ、mean‑AP** 等常用分割/检测指标，并在公开基准（Siegfried、ICDAR 2021、LLVIP、KAIST）上进行对比。

#### 2.1.2 代表性论文

| # | 题目 | 任务 | 方法亮点 | 实验结果 | 代码/数据 |
|---|------|------|----------|----------|------------|
| **①** | *Few‑Shot Segmentation of Historical Maps via Linear Probing of Vision Foundation Models* | 历史地图的少样本分割（葡萄园、铁路） | 采用 Vision Foundation Model 的 **语义嵌入 + 参数高效微调**；仅 689k 可训练参数（0.21% 总模型） | 在 **Siegfried** 10‑shot mIoU 提升 +5%（葡萄园）/ +13%（铁路），5‑shot 约 +20%；ICDAR 2021 建筑块 segmentation PQ 67.3% | https://github.com/RafaelSterzinger/few-shot-map-segmentation |
| **②** | *TaleForge: Interactive Multimodal System for Personalized Story Creation* | 交互式个性化故事生成（文本 + 角色图像） | 将 **LLM** 用于故事生成，**Stable Diffusion** 用于将用户面部照片与服装融合进角色插画；三模块实时预览 | 用户研究显示出现身为主角时参与感显著提升；用户期待更细粒度的叙事编辑 | — |
| **⑧** | *Periodic‑MAE: Periodic Video Masked Autoencoder for rPPG Estimation* | 远程光电容积描记（rPPG）信号提取 | **Video‑MAE** 自监督学习捕获皮肤色调周期变化；帧采样时进行 **周期性遮挡**，并加入 **生理频带约束** | 在 PURE、UBFC‑rPPG、MMPD、V4V 上跨数据集显著提升，尤其在跨域评估中表现稳健 | https://github.com/ziiho08/Periodic-MAE |
| **⑨** | *SPADE: Spatial Transcriptomics and Pathology Alignment Using a Mixture of Data Experts* | 病理图像 + 空间转录组的联合表示学习 | **Mixture‑of‑Data‑Experts**：两阶段聚类的图像‑基因特征专家；在 **HEST‑1k** 大规模病理数据上预训练 | 在 20 项下游任务中 **few‑shot** 表现显著优于基线，验证了形态‑分子融合价值 | https://github.com/uclabair/SPADE |
| **⑭** | *GRASP‑PsONet: Gradient‑based Removal of Spurious Patterns for Psoriasis Severity Classification* | 皮肤病严重度分类（手机拍照） | **梯度解释 + 训练样本剔除** 用于识别标注不一致或非临床伪影；删除 8.2% 数据后 AUC‑ROC 从 0.85 提升至 0.90 | — | — |
| **⑮** | *Integrating Multi‑Modal Sensors: A Review of Fusion Techniques for Intelligent Vehicles* | 自动驾驶感知多模态融合综述 | 将融合策略归纳为 **数据级 / 特征级 / 决策级**；重点讨论 **VLM、LLM** 在端到端驾驶中的潜在作用 | — | — |
| **⑬** | *Grounding‑Aware Token Pruning* | 视觉 Grounding 中的 token 剪枝 | 通过 **位置 ID 对齐** 修正剪枝后导致的 grounding 崩溃；在 **RefCOCO** 上剪枝前 56.14% → 剪枝后 15.34%，经校正回升至 51.42%（约 90% 原始性能） | 不需额外训练、内存或计算开销 | — |
| **⑧** (再) | *LLaVA‑Scissor: Token Compression with Semantic Connected Components for Video LLMs* | 视频多模态 LLM token 压缩 | **Semantic Connected Components (SCC)** 在空间‑时间维度识别不冗余语义块，实现极低保留率（低至 5%）仍保持或提升 **视频 QA、长视频理解** 表现 | — | https://github.com/HumanMLLM/LLaVA-Scissor |
| **⑨** | *Remote Sensing Large Vision‑Language Model* | 遥感图像‑语言理解 | **Semantic‑augmented Multi‑level Alignment** 与 **Semantic‑aware Expert Modeling**，利用遥感语义库检索并注入细粒度语义；在 **RS‑VQA、RS‑Scene Classification** 上持续提升 | — | — |
| **⑪** | *Dual‑Perspective United Transformer (DPU‑Former) for Object Segmentation in Optical Remote Sensing Images* | 光学遥感目标分割 | **全局‑局部混合注意力** + **Fourier‑space 融合**；提出 **gated linear FFN** 增强表达力 | 在多套遥感数据集上超越 SOTA | https://github.com/CSYSI/DPU-Former |
| **⑧** (再次) | *Attention‑disentangled Uniform Orthogonal Feature Space Optimization for Few‑shot Object Detection* | 少样本目标检测 | 将特征空间解耦为 **幅度（objectness） + 角度（分类）**，并通过 **Hybrid Background Optimization** 与 **Spatial‑wise Attention Disentanglement** 纠正背景噪声与类间偏差 | 在 FSOD 基准上显著领先 | — |

> **科普解释**：大模型（如 CLIP、SAM）本身已经在海量通用图像上学习到了丰富的视觉概念，但直接使用往往需要数十万甚至上百万的标注样本。**线性探测**、**LoRA** 等技术只调节模型极少的参数（如几千到几十万），相当于在已有“通用语言”上快速学会新词，从而在**5‑10 张标注**的极端稀缺条件下仍能实现可观的分割或检测精度。

---

### 2.2 多模态大语言模型（MLLM / LLM）驱动的视觉推理与交互

| # | 题目 | 关键技术 | 主要贡献 | 实验亮点 |
|---|------|----------|----------|----------|
| **④** | *ProSAM: Enhancing the Robustness of SAM‑based Visual Reference Segmentation with Probabilistic Prompts* | **变分 Prompt Encoder** 生成 **多元高斯 Prompt 分布**，避免边缘不稳 | 在 **Pascal‑5ⁱ / COCO‑20ⁱ** 上持续超越 SOTA，提升鲁棒性 | — |
| **⑩** | *LLaVA‑Scissor*（已列） | **Semantic Connected Components** | 训练‑无 token 压缩，保持或提升多视频任务表现 | — |
| **⑬** | *Grounding‑Aware Token Pruning*（已列） | **位置 ID 对齐** | 恢复 Visual Grounding 在高剪枝率下的性能 | — |
| **⑭** | *Reasoning in machine vision: learning to think fast and slow* | **双系统 (System I & System II)**：快速模块 + **自我对抗强化学习**迭代细化 | 在 **计算机视觉基准** 与 **5 大器官癌症定位** 上优于大模型、监督学习、甚至人类专家 | — |
| **⑧** | *Periodic‑MAE*（已列） | **周期性遮挡 + 生理频带约束** | rPPG 的跨数据集鲁棒性 | — |
| **⑦** | *End‑to‑End RGB‑IR Joint Image Compression With Channel‑wise Cross‑modality Entropy Model* | **CCEM**（Cross‑modality Entropy Model）+低频上下文模块 | 在 **LLVIP** 上比 CVPR 2022 最强编解码器压缩率提升 23.1% | — |
| **⑭** | *Visual Structures Helps Visual Reasoning: Addressing the Binding Problem in VLMs*（VISER） | 在图像上叠加 **低层空间结构** 并加入 **文本提示** 诱导顺序注意 | 在 **GPT‑4o** 上提升视觉搜索 25%、计数 27%等 | — |
| **⑧** | *Test‑Time Consistency in Vision Language Models* | **Cross‑Entropy Agreement** + **Pseudo‑Label Consistency**（推理时一致性正则） | 在 **MM‑R3** 基准上显著提升模型输出的一致性 | — |
| **⑧** | *R1‑Track* | **LLM (Qwen2.5‑VL)** + **GRPO** 强化学习进行视觉跟踪 | 在 **GOT‑10k** 上实现可接受的跟踪性能，同时支持 **文字描述** 初始化 | — |
| **⑧** | *Grounding‑Aware Token Pruning*（已列）| — | — | — |
| **⑧** | *Q‑Frame* | **训练‑无查询感知帧采样**（CLIP 句‑图匹配 + Gumbel‑Max） | 在 **MLVU / LongVideoBench / Video‑MME** 上显著提升低预算下时空信息捕获 | — |

> **科普**：传统视觉模型一次性一次性 “看完全部图像”，需要大量算力。**Token 剪枝**、**查询感知帧采样** 通过对“重要区域”/“关键帧”进行筛选，只让模型处理最有信息的部分，从而在资源受限的设备（移动端、车载）上仍能保持高质量理解。

---

### 2.3 医学、遥感、生物与其他专业领域的跨模态模型

| # | 题目 | 应用场景 | 跨模态要点 | 关键结果 |
|---|------|----------|------------|----------|
| **③** | *PrefPaint: Enhancing Medical Image Inpainting through Expert Human Feedback* | 医学图像（胃肠道息肉）合成 | **Stable Diffusion + D3PO（偏好学习）**，直接采集 **肿瘤学家** 反馈，提供 **Model Tree** 可视化版本管理 | 用户研究显示生成息肉在解剖上更真实，显著优于已有方法 |
| **⑥** | *3D‑Telepathy: Reconstructing 3D Objects from EEG Signals* | 脑‑机接口（EEG → 3D） | **双自注意力 EEG 编码器** + **Stable Diffusion 先验 + 变分得分蒸馏 (VSD)** 训练 **NeRF** | 首次展示从
