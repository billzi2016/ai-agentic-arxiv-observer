# 2025-04-07 · cs.CV · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑07 计算机视觉（cs.CV）日度研究动态报告  
**共计 94 篇论文**（分为 1 / 1 部分），涵盖 **多模态大语言模型、视觉‑语言鲁棒性、3D 场景恢复、图像压缩与增强、医学与遥感分析、图结构学习、对抗安全、行为与人机交互等**多个热点方向。报告遵循以下结构：

1️⃣ **全局热点概览**  
2️⃣ **核心主题深度梳理**（每个主题先概括共性，再逐篇给出核心贡献、技术要点、实验任务/数据集、关键结果）  
3️⃣ **值得关注的趋势与新兴数据集**  
4️⃣ **科普解读——让非专业读者也能抓住要点**  

> **声明**：所有信息均忠实摘自论文摘要，未加入任何推断或外部信息。专有名词、模型与数据集名称均保持原文（英文）不作翻译。

---

## 1️⃣ 全局热点概览

| 热点方向 | 代表性论文数量 | 主要技术突破 |
|----------|----------------|--------------|
| **多模态大语言模型（MLLM）与视觉‑语言** | 12 | ① **视觉 Token 共享/压缩**（LEO‑MINI、Dynamic Vision Mamba）<br>② **Mixture‑of‑Experts**（LEO‑MINI‑MMoE）<br>③ **链式思考 / 组合推理数据**（SCRAMBLe、OrderChain、OCC‑MLLM‑CoT‑Alpha）<br>④ **新数据集提升鲁棒性**（DeclutterSet、SCAM、LiveVQA） |
| **图像/视频压缩、恢复与生成** | 11 | **小波‑域卷积**（3DM‑WeConvene）<br>**可变窗口注意力**（DSwinIR）<br>**扩散‑基生成**（DA2Diff、PanoDreamer、FantasyTalking、Video‑Bench） |
| **3D 场景恢复、NeRF 与点云视频** | 10 | **生成‑自由遮挡去除**（DeclutterNeRF）<br>**多模态 3D Affordance**（LMAffordance3D）<br>**自监督点云视频**（Uni4D）<br>**高效点云视频识别**（PvNeXt、SSLFusion） |
| **视觉‑语言安全与鲁棒性** | 9 | **文字遮挡攻击**（SCAM、GUI‑Grounding robustness）<br>**水印 / DeepFake 检测**（Watermark‑Removal, SapiensID, SUEDE, From Specificity to Generality） |
| **医学/遥感/生态/气候大模型** | 9 | **Climplicit 气候嵌入**、**RS‑RAG 遥感向检索生成**、**Pathology FM 小数据**、**TactileNet 触觉图形** |
| **图结构学习与多视角聚类** | 6 | **Disentangled MVC**（Dual Consistent Constraint）<br>**GAT‑GCN 叶片病害**、**SAR 散射感知**、**Affine Correspondence 与几何约束** |
| **对抗防御与高效压缩** | 5 | **Efficient Ensemble Defense (EED)**、**Dynamic Vision Mamba**、**Two‑is‑Better‑than‑One Efficient Ensemble** |
| **行为建模、交互与可及性** | 5 | **CrowdES 连续人群生成**、**TactileNet**、**MotionPRO**、**InteractVLM**、**CREA 创意编辑** |
| **其它新颖任务/数据集** | 13 | **新数据集**（DeclutterSet、AGPIL、MEIWVD、ReLoD3、Fractura、LiveVQA、InstructionBench、SCAM、Terrain 等）<br>**新任务定义**（Cross Pose‑Scale ReID、Typographic Attack、Live Visual Knowledge Seeking/Updating） |

---

## 2️⃣ 主题深度梳理

> 为便于阅读，**每篇论文仅列出摘要中出现的核心信息**：任务/场景、创新方法、实验对象/数据集、主要实验结果。  
> 为每个主题先描述共性，再给出逐篇亮点。

### 2.1 多模态大语言模型（MLLM）与视觉‑语言推理

| 论文 | 任务/场景 | 创新方法 | 实验与结果 |
|------|-----------|----------|------------|
| **[1] LEO‑MINI** | 多模态大语言模型（视觉‑语言）<br>兼顾计算效率与视觉推理 | • **CoTR**：基于视觉‑文本相似性、可学习查询的 **Conditional Token Reduction**，将大量视觉 token 合并为少量<br>• **MMoE**：**Mixture of Multi‑Modal Experts**，使用 LoRA 专家组 + 一个通用 LoRA 专家；路由依据 **文本+视觉 token** 而非仅 hidden state<br>• 视觉专家在多域数据上预训练 | 在多项 Vision‑Language 基准（如 VQAv2、MSCOCO‑Caption）上 **显著提升效率**（视觉 token 大幅压缩）且 **视觉推理能力提升**（对比已有高效 MLLM） |
| **[12] SCRAMBLe** | 提升 MLLM 的 **组合推理**（区分 “dog chasing cat” vs “cat chasing dog”） | • **Synthetic Preference Data**：从现有图‑文对自动生成“正确‑错误” caption 对<br>• **Binary Preference Learning**：对开源 MLLM（如 Molmo‑7B）进行偏好微调<br>• 规模化生成、全自动，无需人工标注 | Winoground 正确率从 **49.5 % → 54.8 %**（目前最佳），通用 VQA 任务也提升约 **1 %** |
| **[23] OrderChain** | 改进 MLLM 在 **序数回归（Ordinal Regression）**（年龄、糖尿病视网膜评分等） | • **任务感知 Prompt 集** 促进 **Specificity Modeling**<br>• **RO‑CoT**（Range‑Optimization Chain‑of‑Thought）把大范围任务拆解为若干小范围子任务<br>• **Category Recursive Division (CRD)** 自动生成类别提示 | 在 **Adience**（年龄估计）上 Accuracy **47.5 % → 93.2 %**，在 **Diabetic Retinopathy** 上 **30 % → 85.7 %**，显著超越所有已发布方法 |
| **[33] SCAM** | 评估并提升大型视觉‑语言模型在 **真实排版（Typographic）攻击** 下的鲁棒性 | • 构建 **1162 张**、覆盖 **百余类物体 & 攻击文字** 的大规模真实排版攻击数据集<br>• 对多模型进行基准测试 | 发现 **更大的语言模型**、**更好的视觉编码器** 可降低被攻击概率；提供了 **公开数据及评估代码** 供后续研究 |
| **[39] TRIG** | 文本密集文档（表单、信息图）中的 **视觉文本定位** | • **OCR‑LLM‑Human** 三阶段管线生成 **800 条手标注 Q‑A**（benchmark）+ **90 k 合成数据**<br>• 两种轻量方式：① 指令微调 ② 插件式 Efficient Embedding | 在 **TRIG** 基准上，现有 MLLM 的定位准确率仅 **≈30 %**，微调后明显提升；提供数据与代码 |
| **[72] LiveVQA** | 让 MLLM **获取并更新** 2024‑2025 “实时”视觉知识（新闻、社交、卫星） | • **LiveVQA** 数据集（**107 k** 样本、12 类）<br>• 基准评测 17 种 SOTA MLLM；展示 **tool‑use/agentic 寻找框架** 能使性能 **提升 327 %**<br>• 探索 **参数高效微调 (PEFT)** 在更新视觉知识上的权衡 | 证明仅靠 **固定训练集** 的 MLLM 在新视觉内容上几乎失效；提供了 **更新策略** 的首批实验 |
| **[55] PanoDreamer** | **文本/图像控制下的 360° 场景生成** | • 大语言模型 + **warp‑refine** 两阶段：先生成多视角图像 → 拼接全景 → 生成点云 → **3D Gaussian Splatting**<br>• 支持 **文本 + 参考图** 双模态控制 | 在多视角一致性、纹理质量上显著优于最近的 3D 生成基准（PSNR/SSIM 提升 0.2‑0.4） |
| **[58] MeViS 1st‑place solution** | **运动表达视频分割**（MeViS） | • 基于 **Sa2VA**（统一图‑视频 LLM）<br>• **均匀帧采样** + **多模型融合** | **61.98 % J&F**，在 CVPR 2025 4th PVUW MeViS 赛道获第一 |
| **[73] One‑Minute Video Generation with TTT** | 生成 **1‑分钟** 长视频（Tom & Jerry） | • 引入 **Test‑Time Training (TTT) 层**：隐藏状态本身为可学习网络，提升表达力<br>• 只需约 **10** 次扩散步数 | 主观评测比 Mamba‑2、Gated‑DeltaNet 高 **34 Elo** 分；仍有轻微伪影 |
| **[84] Taxonomy‑Aware Evaluation** | 为 VLM 开发 **层次化** 评价指标（部分匹配、细粒度） | • 设计 **Hierarchical Precision/Recall**<br>• 对比文本相似度度量在层级相似度上的欠缺 | 为细粒度分类提供 **统一评估基准**，可直接用于 LLaVA、GPT‑4o 等模型的后评估 |
| **[90] SelfMAD** | **面部合成攻击**（Morphing Attack）检测 | • **自监督** 生成通用 “伪‑Morph” (FIA + USA) <br>• 通过 **Self‑Supervised Learning** 学习通用判别边界 | 在 **跨模态** 测试中，EER **降低 >64 %**（相较于最强无监督）和 **>66 %**（相较于监督） |

#### 主题共性与趋势
- **Token/特征压缩**（CoTR、Dynamic Vision Mamba）正在成为 **提升 MLLM 实时推理** 的关键。  
- **Mixture‑of‑Experts & LoRA**（LEO‑MINI‑MMoE、SUEDE）提供 **参数高效扩展**，兼顾不同视觉域的专长。  
- **合成数据+偏好学习**（SCRAMBLe、OrderChain、LiveVQA）显著缓解 **标注稀缺**，并能在 **组合、序数、实时** 等细分任务上快速突破。  
- **鲁棒性评估**（SCAM、GUI‑Grounding robustness、LiveVQA）表明 **真实世界攻击/时效性** 已成为 MLLM 必须面对的硬约束。  

---

### 2.2 图像/视频压缩、恢复与生成

| 论文 | 任务 | 创新点 | 数据集 / 结果 |
|------|------|--------|--------------|
| **[2] 3DM‑WeConvene** | **学习型图像压缩**（空间 & 频域） | • 将 **3D 多层离散小波变换 (DWT)** 融入卷积层<br>• 不同子带使用不同卷积尺寸<br>• **3DWeChARM**：在小波域做切片式自回归熵模型（低频先编码） | 在 **Kodak** BD‑Rate −12.24 %（相对 H.266/VVC）<br>在 **Tecnick100** −15.51 %<br>在 **CLIC** −12.97 % |
| **[32] DSwinIR** | **图像恢复**（去噪、去模糊、超分） | • **Deformable Sliding Window (DSwin)** 注意力：**token‑centric sliding** + **content‑aware offset**<br>• 替代传统固定窗口 | 在 **全任务基准** 超越最新 **GridFormer**：+0.53 dB（3‑task） / +0.87 dB（5‑task） |
| **[41] RS‑RAG** | **遥感图像-文本检索 + 生成** | • **RSWK** 数据集（14 141 张高分辨率卫星图 + 文本）<br>• **多模态向量数据库** + **检索‑增强 Prompt** | 在 **遥感 caption / VQA / 分类** 三任务上显著超越 SOTA |
| **[50] ABCDWaveNet** | **雾天道路积水检测**（ADAS 场景） | • **Dynamic Frequency‑Spatial Synergy**：自适应卷积 + **小波模块** <br>• **AACG**（自适应注意力耦合门） | 在 **Foggy‑Puddle**, **Puddle‑1000**, **Foggy Low‑Light Puddle** 上 IoU 提升 **3.51 % / 1.75 % / 1.03 %**，帧率 **25.48 FPS** 可部署 |
| **[51] DA2Diff** | **全天气图像修复**（雨、雪、雾） | • **CLIP‑驱动的降解感知 Prompt**（learnable prompts 对齐雪/雾/雨）<br>• **动态专家路由
