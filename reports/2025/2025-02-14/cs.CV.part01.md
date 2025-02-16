# 2025-02-14 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑14 cs.CV 日度研究动态报告  

**概览**  
2 月 14 日共收录 52 篇 cs.CV（计算机视觉）领域的预印本，围绕 **多模态大模型、扩散模型创新、医学影像、弱/自监督学习、视觉异常检测、3D 感知与机器人、模型压缩与高效推理、指令微调与任务多样化、可解释与公平性** 等八大热点展开。以下按照主题对共性进行概括，并逐篇阐释每篇论文的核心贡献、方法要点、实验场景及潜在影响，力求让非专业读者也能把握技术价值。

---

## 1. 多模态大模型与指令微调（Multimodal LLMs & Instruction Tuning）

### 1.1 公共趋势  
- **统一视觉‑语言建模**：多数工作采用 **Large Language Model (LLM)** 为语言骨干，配合视觉感知模块（Encoder‑Decoder、Cross‑Attention）实现“看懂‑会说”。  
- **任务多样化**：通过大规模、层次化的任务指令集（数万至数十万种）提升模型的开放域适应能力。  
- **专域微调**：针对医学、昆虫、企业文档、病理等特定领域构建专属数据集或微调策略，以弥补通用模型的知识盲区。  
- **轻量化与可商用**：在保证性能的前提下，发布 **2B‑级**、**Apache‑2** 授权的轻量模型，降低企业部署门槛。  

### 1.2 代表性论文  

| 论文 | 核心贡献 | 方法亮点 | 任务场景 / 数据 |
|------|----------|----------|-------------------|
| **HealthGPT** (1) | 首个 **Medical Large Vision‑Language Model**，实现医学图像的统一**理解‑生成**。 | 提出 **H‑LoRA**（heterogeneous low‑rank adaptation）在 LLM 上进行异构知识适配；层级视觉感知 + 三阶段学习；配套 **VL‑Health** 医学多模态数据集。 | 医学影像报告生成、疾病问答、手术视频解读等统一任务。 |
| **Insect‑Foundation** (5) | 基于 **Insect‑LLaVA** 的昆虫视觉‑语言模型，填补昆虫知识缺口。 | 大规模 **Multimodal Insect Dataset**；**Patch‑wise Relevant Attention** 捕捉细微形态；**Description Consistency loss** 强化文本‑图像对应；引入 **微特征自监督学习**。 | 农业精准识别、昆虫分类、科普问答。 |
| **TaskGalaxy** (7) | 自动扩展到 **19,227** 层级任务类型、**413,648** 样本的指令微调数据集。 | 使用 **GPT‑4o** 扩充任务；**CLIP** + **GPT‑4o** 双过滤；多模型质量把控；几乎零人工标注。 | 对 **LLaVA‑v1.5**、**InternVL‑Chat‑v1.0** 等模型进行指令微调，提升 16 项 benchmark。 |
| **Granite Vision** (8) | 2 B 参数 **decoder‑only** 多模态模型，专注企业文档理解。 | 视觉‑语言对齐 + 轻量 **sparse‑attention** 安全分类；在 **LiveXiv**（防泄露）基准上表现突出。 | 表格、图表、草图、信息图等文档内容抽取。 |
| **PolyPath** (45) | 将 **Gemini 1.5 Flash**（拥有 1 M token 上下文）用于 **多切片病理报告生成**。 | 轻量 **10×** 放大图像切片（最多 40 k），结合长上下文 LMM；实现跨 5 张切片的诊断报告自动化。 | 病理学多切片病例的诊断与报告。 |
| **V2V‑LLM** (19) | 首个 **Vehicle‑to‑Vehicle** 协同感知 + 大语言模型框架，用于 **联合感知‑规划**。 | 新建 **V2V‑QA** 数据集；使用 **多模态 LLM** 融合多车感知信息，回答定位、显著目标、规划等问题。 | 自动驾驶车辆间协同感知与决策。 |
| **HIPPo** (50) | 零样本 6 DoF 目标姿态估计，利用 **Diffusion‑based Image‑to‑3D** 先验。 | **HIPPo Dreamer**：多视角 Diffusion + 3D 重建基础模型；基于测量引导的迭代优化。 | 机器人即时抓取、装配。 |

**值得关注的趋势**  
- **LLM‑驱动的数据生成**：TaskGalaxy、Insect‑Foundation 等通过 LLM 自动产生任务指令或视觉‑语言对，显著降低标注成本。  
- **专域大模型**：HealthGPT、Insect‑LLaVA、Granite Vision 展示了“在已有通用基座上加入轻量专域适配层” 的高效路径。  
- **长上下文能力**：PolyPath 证明 1 M‑token LMM 能处理 **上万张** 医学切片，为未来**跨文档、多模态推理**提供范例。  

---

## 2. 扩散模型创新与加速（Diffusion Models: Efficiency & Text‑Control）

### 2.1 公共趋势  
- **一次性/单步扩散**：为缓解多步采样的高计算成本，出现 **CODiff**、**Region‑Adaptive Sampling (RAS)** 等“一步”或“区域自适应”框架。  
- **精细文本控制**：通过 **Parameter Localization**、**β‑CFG** 实现对文字内容的高效编辑与噪声调节。  
- **多模态/3D 噪声引导**：结合深度 3D 信息或场景约束提升视频生成的连贯性（RealCam‑I2V、Step‑Video‑T2V）。  

### 2.2 代表性论文  

| 论文 | 核心贡献 | 方法亮点 | 实验 / 数据 |
|------|----------|----------|--------------|
| **CODiff** (3) | **一键式 JPEG artifacts 去除** 的压缩感知扩散模型。 | **CaVE**（Compression‑aware Visual Embedder）提取 JPEG 先验；**显式+隐式双学习**（质量预测 + 重建）。 | 超越最新 JPEG 修复方法，在 PSNR/SSIM 上领先。 |
| **Precise Parameter Localization** (12) | 发现 **<1 %** 参数（注意力层）决定扩散模型的文字生成。 | 通过 **Attention Activation Patching** 定位；**LoRA** 只调这些层即提升文字质量；可用于编辑、去毒文本。 | 在 SDXL、DeepFloyd‑IF、Stable‑Diffusion‑3 上实验。 |
| **Region‑Adaptive Sampling (RAS)** (41) | **Diffusion Transformer**（DiT） 的区域自适应采样，显著加速。 | 依据前一步 token 的关注区域，只更新聚焦区域；其它区域使用噪声缓存。 | 在 Stable‑Diffusion‑3 与 Lumina‑Next‑T2I 上 2.3‑2.5× 加速，质量几乎不降。 |
| **β‑CFG** (47) | 动态自适应的 **Classifier‑Free Guidance**，平衡质量与文本匹配。 | 基于 **β‑distribution** 的时间‑依赖曲线；梯度归一化保证稳定。 | 在 FID、CLIP 相似度上均优于传统 CFG。 |
| **Step‑Video‑T2V** (31) | 规模化 **30 B** 文本‑到‑视频扩散模型，支持 204 帧。 | **Video‑VAE** 高压缩；双语文本编码；**3D‑Full‑Attention DiT** + **Flow Matching**；**Video‑DPO** 降噪。 | 在自建 **Step‑Video‑T2V‑Eval** 基准上超越所有公开/商用系统。 |
| **RealCam‑I2V** (23) | 真实图像到视频的交互式相机控制。 | 前置 **单目度量深度** 重建 3D 场景；**场景约束噪声整形** 保证连贯性；直观 UI 支持拖拽轨迹。 | 在 RealEstate10K 与跨域图像上提升可控性和画质。 |
| **Generating on Generated** (16) | 将 **递归自我提升（RSI）** 引入文本‑图像扩散模型，缓解合成数据坍塌。 | 三大策略：感知对齐的 Prompt 过滤、偏好采样、基于分布加权的幻觉惩罚。 | 实验显示可在不降质量的前提下进行自我迭代。 |
| **Classifer‑free Guidance with Adaptive Scaling** (47) | 同上，已列入。 |

**值得关注的趋势**  
- **稀疏调参**：仅调节细小比例的注意力参数即可显著改变文字生成，对 **资源受限的微调** 具有重要意义。  
- **区域自适应采样**：利用 DiT 的 token 可变性，实现 **“只更新重要区域”** 的加速思路，可能成为未来实时生成的标准做法。  
- **跨模态视频生成**：RealCam‑I2V 与 Step‑Video‑T2V 展示了 **深度估计 + 扩散** 的组合，有望推动 **建造/室内设计** 等行业的自动化可视化。  

---

## 3. 医疗影像与诊断（Medical Imaging & AI Diagnostics）

### 3.1 公共趋势  
- **跨模态融合**：将医学图像（CT、MRI、病理切片）与文本信息统一到大型 Vision‑Language 框架，提升报告生成、问答等临床任务的自动化水平。  
- **弱监督 / 少标注**：利用 **自监督预训练**、**图结构** 或 **注意力引导** 在仅少量标注下实现高质量分割/检测。  
- **解释与公平**：对 AI 在医学诊断中的 **偏差监控** 与 **可解释性** 进行系统评估（如乳腺癌检测偏差检测）。  

### 3.2 代表性论文  

| 论文 | 核心贡献 | 方法亮点 | 实验/临床场景 |
|------|----------|----------|----------------|
| **HealthGPT** (1) | 同上（医学多模态大模型）。 | H‑LoRA + VL‑Health 数据集。 | 医学图像问答、报告生成。 |
| **TransGUNet** (10) | 融合 **Transformer** 与 **Graph Neural Network** 的跳连结构，用于医学图像分割。 | **ACS‑GNN** 把跨尺度特征图转为图；**Entropy‑driven Feature Selection (EFS)** 过滤高熵特征。 | 6 种已见数据集 + 8 种未见数据集，显著提升分割鲁棒性。 |
| **AffectSRNet** (11) | **表情‑感知超分辨率**，在提升图像清晰度的同时保持情感信息。 | **Expression‑preserving loss**；新建 **情感保持指标**。 | CelebA、FFHQ、Helen 上验证，FER 任务的精度提升。 |
| **QMaxViT‑Unet+** (36) | **scribble‑supervised** 医学分割，使用 **MaxViT** 与 **query‑based transformer decoder**。 | 边缘增强模块补足 scribble 边界缺失；在四大医学数据集上 Dice > 88%。 | 心脏、结直肠息肉、乳腺等。 |
| **PolyPath** (45) | 同上（多切片病理报告生成）。 | Gemini 1.5 Flash 长上下文，最多 40 k 图像块。 | 病理诊断报告，医生偏好度 68%。 |
| **人工智能评估牙科全景片** (35) | 多国（荷兰、巴西、台湾）数据集上，AI 与人类读片员的对比评估。 | **检测‑分割混合**；8 类牙科异常；79× 推理加速。 | AUC‑ROC 96.2%，在缺牙、根尖病变等上超越人类。 |
| **乳腺癌检测偏差监控** (46) | 对 AI 乳腺影像模型的 **亚群偏差** 进行系统检测与漂移预警。 | 多属性（6 种）子群评估；基于 drift‑alert 的持续监控框架。 | EMBED 与 RSNA2022 两大数据集。 |
| **MRNet** (15) | 月球岩石图像分类网络 **MoonRockNet**，解决稀少标注的岩石种类识别。 | VGG16 编码 + 膨胀卷积 + U‑Net 解码；CE5ROCK 数据集（100 张）。 | 识别准确率从 40% 提升至显著水平。 |
| **Self‑Consistent Model‑based Adaptation (SCMA)** (6) | 视觉强化学习的 **模型‑无关适配**，通过去噪模型转化噪声观测。 | **无监督分布匹配** 目标；使用预训练世界模型估计干净观测分布。 | 多个视觉通用基准与真实机器人实验，提升样本效率。 |
| **3D Dynamics‑Aware Manipulation** (21) | 引入 **3D** 世界建模（深度、RGB‑D、3D flow）以提升机器人抓取的前瞻性。 | 三个自监督任务互补，实现 **3D 先见**；保持实时推断。 | 仿真 + 真实机器人上表现显著提升。 |
| **V2V‑LLM** (19) | 同上（跨车协同感知 & 语言融合）。 | 多车感知信息融合于 LLM，回答驾驶相关多任务（定位、目标、规划）。 | V2V‑QA 数据集，显著优于传统融合基线。 |
| **HIPPo** (50) | 同上（模型‑自由 6 DoF 姿态估计）。 | Diffusion‑based 3D Mesh 生成 + 在线观测细化。 | 多基准机器人抓取实验。 |

**值得关注的趋势**  
- **跨模态医学报告**：HealthGPT 与 PolyPath 展示了 **视觉‑语言统一模型** 能同时完成图像理解和自然
