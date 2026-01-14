# 2026-01-13 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑01‑13 **Computer Vision（cs.CV）** 研究动态报告  
**共计 84 篇最新 arXiv 论文（第 1/1 部分）**  

> 本报告全部依据各篇摘要撰写，未对内容进行任何捏造或推断。所有模型、数据集、算法名称均保持原英文形式。为帮助非专业读者理解，每个章节均提供简要科普说明。

---

## 1️⃣ 生成式模型 & 合成数据（Diffusion / GAN / Diffusion‑Transformer）

| 论文 | 关键贡献 | 主要方法 | 适用场景 |
|------|----------|----------|-----------|
| **[1] From Prompts to Deployment** | 提出三阶段自动化流水线，用 **Diffusion** 模型生成 **领域特定合成数据**，并通过多模态评估（目标检测、审美评分、视觉‑语言对齐）筛选，最后使用用户偏好分类器捕获主观选择标准。 | ① 受控 inpainting 合成目标对象并嵌入特定背景 ② 多模态质量评估 ③ 用户偏好分类器 | 减少真实数据采集，提升模型在真实部署环境的分布匹配能力。 |
| **[2] PathoGen** | 将 **Diffusion** 用于 **病理学图像** 病灶合成，能够在良性组织上 “inpaint” 高保真病变，保持细胞结构与染色特性。 | 迭代扩散过程 + 像素级病灶掩码 + 生成的像素级真值标注 | 病理学 AI 的数据稀缺问题，提升分割模型在少样本场景下的表现。 |
| **[27] SnapGen++** | 为 **Diffusion‑Transformer (DiT)** 设计 **轻量化** 架构：稀疏全局‑局部注意 + 弹性子‑DiT 超网络 + Knowledge‑Guided Distribution Matching Distillation（4‑step 生成）。 | 稀疏注意 + 超网络训练 + 步数蒸馏 | 在移动/边缘设备上实现实时高保真图像生成。 |
| **[64] SafeRedir** | 在推理阶段通过 **Prompt Embedding Redirection** 对 **图像生成模型** 进行安全“去学习”，不改变原模型权重，仅在嵌入层将不安全提示重定向到安全语义区域。 | 多模态安全分类器 + Token‑level delta 生成器 | 防止生成模型产生 NSFW、版权侵权等不安全内容，兼容多种 Diffusion 主干。 |
| **[31] IGAN** | 将 **Inception** 与 **Dilated Convolution** 融合进 **GAN** 框架，实现 **高保真图像合成 + 训练稳定性**（使用 dropout 与 spectral norm）。 | 深层 Inception‑style 卷积 + 稳定化技巧 | 解决传统 GAN 在深层网络中出现的模式崩溃和梯度爆炸。 |
| **[68] CycleGAN 示例** | 展示 **Cycle‑Consistent GAN** 在医学领域的 **未配对显微镜 → 伪 H&E** 图像翻译。 | CycleGAN | 为医学图像域适配提供低成本无配对解决方案。 |
| **[71] Near‑perfect photo‑ID** | 零样本 **深度局部特征匹配** 在青蛙个体识别上达到 98% Top‑1，对比全局特征模型显著优势。 | Deep local‑feature pipeline (no fine‑tuning) | 生物多样性监测中的非侵入式个体辨识。 |
| **[59] MoCha** | **End‑to‑End 视频角色替换**，仅需单帧掩码，使用 **condition‑aware RoPE** 与 RL‑后训练，配合三类高保真数据集（UE5 渲染、表情驱动、增强视频‑mask 对）。 | 无结构指导的条件适配 + RL 优化 | 解决角色替换中的遮挡、姿态、光照等难题。 |
| **[74] Motive** | **运动归因框架** 为视频生成模型提供 **motion‑centric数据重要性评估**，利用运动加权损失掩码挑选对时序影响大的样本，实现 74% 人类偏好提升。 | 梯度‑based motion attribution + 数据筛选 | 提升文本‑to‑video 生成的时序连贯性。 |

**科普小结**：Diffusion 模型通过逐步“噪声‑去噪”过程能够生成与真实数据高度相似的合成样本，尤其在医学、机器人、航空等高成本领域展现出“以少补多”的价值。为降低计算负担，当前研究正向**稀疏注意、弹性子模型、蒸馏**方向发展，使得高质量合成能够在移动端实时运行。

---

## 2️⃣ Vision‑Language Model (VLM) 适配、鲁棒性与推理增强

| 论文 | 核心创新 | 适用任务 |
|------|----------|-----------|
| **[4] Subspace Alignment for VLM Test‑time Adaptation** | **SubTTA**：在测试时提取视觉/文本 **主子空间**，最小化 chordal distance 对齐视觉流形至文本锚点，并在对齐后投影到任务‑specific 文本子空间进行 TTA。 | 零样本分类、跨域适配 |
| **[5] Where Does Vision Meet Language?** | 通过 **层级遮罩分析** 揭示视觉‑语言融合层次；提出 **Contrastive Attention**（训练‑free）来放大有意义的注意变化，提升多模态推理。 | 多模态推理、解释性分析 |
| **[34] Semantic Misalignment in VLMs under Perceptual Degradation** | 在 **Cityscapes** 上人为引入轻度感知噪声，发现视觉分割指标略降但 VLM 在语言输出上出现 **严重幻觉 / 关键实体遗漏**；提出语言层级错位度量。 | 自动驾驶、嵌入式 AI 安全 |
| **[51] Cross‑modal Proxy Evolving for OOD Detection** | **CoEvo**：双向、样本条件的文本/视觉 proxy 共同进化，动态挖掘文本负例、细化视觉负例，提升 ImageNet‑1K OOD AUROC。 | 开放域安全检测 |
| **[63] SoC: Semantic Orthogonal Calibration** | 基于 **Huber 正则** 的 **Semantic Orthogonal Calibration**，在保持语义相近性的同时强制文本 Prompt 向量正交化，显著改善校准错误率。 | VLM 零样本推理的置信度校准 |
| **[22] HIPPO** | **Holistic‑aware Parallel Speculative Decoding**：在视频‑LLM 中引入 **语义感知 token 保留** 与 **并行草稿‑验证**，实现最高 3.51× 加速。 | 视频大语言模型推理加速 |
| **[57] VideoHEDGE** | **Entropy‑based Hallucination Detection**：在视频问答中通过高温采样、时空扰动、语义聚类产生 **SE / RadFlag / VASE** 可信度分数；验证在 SoccerChat 上显著提升检测 AUC。 | 视频‑LLM 可信度评估 |
| **[20] Improving Zero‑shot ADL Recognition with LLMs** | 引入 **事件‑基分割** 替代时间窗口划分，并提出 **预测置信度估计**，在智能家居 ADL 零样本识别上超越监督基线。 | 智能家居感知 |
| **[3] How Do Optical Flow and Textual Prompts Collaborate…** | 设计 **SSP (Stepping Stone Plus)** 框架，将 **光流** 与 **文本 Prompt** 结合，先给出预掩码再进行语义细化，引入 **视觉‑文本对齐模块 (VTA)**，在 AVSS 上取得更准确分割。 | 音视频语义分割 |
| **[19] Knowledge-based learning in Text‑RAG and Image‑RAG** | 将 **EVA‑ViT** 与 **LLaMA / ChatGPT** 结合，使用 **文本‑RAG** 降低胸片 hallucination，使用 **图像‑RAG** 通过 KNN 改善置信度校准。 | 医学影像问答 |
| **[13] GI‑Bench** | 首个 **胃肠内镜全流程多模态基准**，评估 12 大 MLLM 在 5 步临床流程中的定位、诊断、报告生成等，发现 **空间定位瓶颈** 与 **流畅性‑准确性悖论**。 | 医学大语言模型评估 |

**科普小结**：VLM 通过联合视觉和语言的嵌入实现 **零样本识别**，但在 **分布漂移**、**感知噪声**、**不确定性校准** 等方面仍易出现 **幻觉** 与 **错误推理**。当前研究通过 **子空间对齐、动态负样本进化、Prompt 正交校准、跨模态代理演化** 等手段，提高在未知环境下的可靠性。

---

## 3️⃣ 医学影像智能化 & 多模态临床大模型

| 论文 | 任务 | 创新点 | 结果 |
|------|------|--------|------|
| **[2] PathoGen** | 病理学图像病灶合成 + 语义分割 | Diffusion‑based lesion inpainting，提供像素级真值 | 在四大病理数据集上超过 Conditional GAN、Stable Diffusion |
| **[15] R⁴ (Route‑Retrieve‑Reflect‑Repair)** | 胸片报告生成 + 弱监督检测 | 四代理框架（Router、Retriever、Reflector、Repairer），无梯度微调提升 LLM‑as‑Judge ≈ +2.0，mAP₅₀ ≈ +3.0 | 在多个 VLM Backbone 上显著提升 |
| **[16] Unified Multi‑Site Multi‑Sequence Brain MRI Harmonization** | 跨中心 MRI 风格统一 | 两阶段 Diffusion‑based 全球‑局部风格对齐 + BiomedCLIP 三视图注意 | 在 4,163 例 T1/T2 上在特征聚类、分割、年龄/站点分类均领先 |
| **[24] KidVis** | 视觉原始能力测评 | 6‑year‑old 视觉原子能力 Benchmark（Concentration, Tracking, …） | GPT‑5 仅 67.33% vs 人类 95.32%，揭示“尺度律悖论” |
| **[43] Incentivizing Cardiologist‑Like Reasoning in MLLMs** | 超声心动图多视图诊断 | **CRT**（诊断模板）+ **CardiacMind**（RL‑reward）三奖激励 | 对 15 类心脏疾病诊断提升 48%，多视图一致性提升 5% |
| **[46] Predictive Radiomics for Chemotherapy Response** | 高级卵巢癌化疗应答预测 | 对特征选择加入 **随机化模拟观察者差异**，并在多部位 lesion 上分别评估 CRS、RECIST、VolR、DiaR | AUC 最佳 0.83（全体体积），展示强鲁棒性 |
| **[61] Interpretability and Individuality in Knee MRI** | 膝关节 MRI 诊断解释 | **Radiomic Fingerprint**（患者特定特征子集）+ **Healthy Persona**（Diffusion 生成健康基线） | 与 SOTA DL 相当或更好，且提供可视化生物解释 |
| **[67] ISLA** | 急性缺血性脑卒中 MRI 分割 | U‑Net 结构深度监督 + attention + 跨域自适应 | 在外部测试集上优于两大 SOTA 方法 |
| **[70] DentalX** | 牙科 X‑ray 病变检测 | 结构上下文提取模块（解剖分割辅助）强化微弱病灶检测 | 在专用基准上显著提升检测准确率 |
| **[78] Variance‑Penalized MC‑Dropout (UAMSA‑UNet)** | 脑肿瘤分割 | MC‑Dropout + 变异惩罚 → 学习平滑先验 | BraTS2023/2024 Dice 提升 3‑4% 且 FLOPs 降 42% |
| **[73] Reasoning Matters for 3D Visual Grounding** | 3D 目标指代 | 自动生成 3D 视觉指代数据 + 推理过程；Fine‑tune 成 **Reason3DVG‑8B**，仅 1.6% 训练数据量即可超越 3D‑GRAND | 说明 **推理** 对 3D 语言模型提升关键 |
| **[77] Adaptive Few‑shot Learning for Two‑Photon Lithography** | 微纳制造质量检测 | LDA‑based 新颖性检测 + 两阶段少样本增量学习 + Few‑shot DANN | 新类检测 99‑100% 准确；5‑shot 目标域适配 96% |
| **[80] SAM‑pose2seg** | 人体实例分割（遮挡） | 将 SAM‑2.1 与 **PoseMaskRefine**（利用高可视关键点）融合，仅 3 关键点即可提示 | 对遮挡场景显著提升鲁棒性 |
| **[81] Instance Camera Focus Prediction** | 晶体聚集分类 | 预测相机焦点层级 + 实例分割，克服焦外/焦内混淆 | 在两类晶体数据上提升分割与聚集分类精度 |

**科普小结**：医学影像 AI 正从“数据匮乏”转向“可解释、跨域、少样本增量”。**Diffusion** 用于合成训练样本、**强化学习** 用于驱动临床推理、**知识蒸馏 / 对齐** 用于跨机构、跨序列（T1/T2）统一，**个体化特征指纹** 与 **健康基线** 为医师提供可验证的解释。

---

## 4️⃣ 3D 感知、点云与跨平台检测

| 论文 | 亮点 |
|------|------|
| **[9] Cross‑Platform 3D Detection (RoboSense2025)** | 基于 **PV‑RCNN++**，通过专属数据增强 + 伪标签自训练，获得 Car 类 3D AP = 62.67%（Phase‑1） |
| **[36] LoGo (Source‑Free Domain Adaptation for Point Cloud Segmentation
