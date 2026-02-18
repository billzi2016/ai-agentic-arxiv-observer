# 2026-02-17 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑17 cs.CV 研究动态报告  

**数据来源**：当天 arXiv cs.CV 板块第 1/1 部分的 54 篇论文（标题 + 摘要）。  

> 本报告严格依据摘要撰写，未对未出现的信息进行推断。所有模型、数据集、方法名称均保留英文原文。  

---

## 1. 当日热点方向概览

| 热点方向 | 涉及篇数 | 关键关键词 |
|---|---|---|
| **数据压缩 & 高效训练** | 1, 12, 18, 24, 26, 49 | Dataset Distillation、Adjoint Schrödinger Bridge Matching、Dynamic LoRA Fusion、Bayesian Optimization、Token‑Channel Selection、Learnable Geometric Quantization |
| **多模态视觉‑语言模型（VLM）安全、可解释性 & 评估** | 2, 13, 19, 40, 41 | Visual Persuasion、Morphing Attack Detection、Positive Attention Dynamics、Visual Memory Injection、Text‑Recognition limitation |
| **视频生成 / 视‑语言推理的加速** | 3, 5, 6, 32, 36 | Flow‑matching Video Generation、Speculative Decoding、Hierarchical Event Memory、NeRFscopy、Sequential Sketch Generation |
| **3D 重建、Gaussian Splatting 与场景理解** | 9, 16, 29, 46 | Diffusion‑Active‑View Sampling、Semantic‑guided Transient Removal、Language‑&‑Geometry Grounded Sparse Voxels、SAM 3D Body |
| **医学影像多模态分析 & 报告生成** | 4, 7, 14, 15, 20, 22, 34, 35, 47, 48, 51 | Zero‑Shot Anomaly Detection, Multi‑Attention Integration Learning, Infrared SR, Minutiae Extraction, OCT Vessel Classification, Concept‑Enhanced RAG, Graph Transformers for Cell Classification, Continual Adapter Routing, Deterministic Feature‑based RRG, Probabilistic CLIP, Shortcut‑learning Mitigation |
| **数据集/基准构建** | 8, 21, 23, 33, 38, 45, 53 | CREMD, IRIS‑v2, Strawberry Ripeness, PV‑Forecast with Sky Images, EarthSpatialBench, Neuromorphic Dataset Survey, KazakhOCR |
| **模型压缩、结构化剪枝 & 高效推理** | 26, 30, 31, 49 | ToaSt, RaCo, Reason‑Reflect‑Refine, LGQ |
| **检索增强、RAG 与工具使用** | 22, 27, 37 | Concept‑Enhanced Multimodal RAG, Retrieval‑augmented VLN, Mask‑and‑Select VQA |
| **跨域/跨模态对齐 & 迁移** | 10, 11, 42, 50 | Generative Modality Alignment, Hallucination‑Suppressed Day‑Night Translation, Deformation‑Free Registration, Mobile AR Ultrasound |

> 以上划分并非互斥，多个论文跨越多个方向（例如 9 同时涉及 **3D 重建** 与 **数据高效**）。

---

## 2. 代表性工作深度剖析（按主题划分）

### 2.1 数据压缩与高效训练  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|---|---|---|---|
| **[1] Accelerating Large‑Scale Dataset Distillation via Exploration‑Exploitation Optimization** | 提出 **E²D**（Exploration–Exploitation Distillation），在保持语义完整性的全图初始化基础上，先统一更新后聚焦高损失区域，实现 **18×**（ImageNet‑1K）与 **4.3×**（ImageNet‑21K） 的加速，且精度超 SOTA。 | 两段式优化：探索阶段均匀更新 → 利用阶段只在高损失区域更新；避免冗余计算。 | 大规模图像分类（ImageNet‑1K /‑21K）。 |
| **[12] Efficient Generative Modeling beyond Memoryless Diffusion via Adjoint Schrödinger Bridge Matching** | **ASBM**：先学习 **Schrödinger Bridge** 前向耦合，再用匹配损失学习逆向生成，摆脱传统扩散的记忆‑无关噪声。样本路径更直、采样更少步骤即可达到高保真。 | ① 将 SB 视作 **data‑to‑energy** 采样；② 通过 **adjoint** 计算实现高维可训练。 | 图像生成（ImageNet、CIFAR‑10 等），并演示 **一‑步生成器蒸馏**。 |
| **[18] Dynamic Training‑Free Fusion of Subject and Style LoRAs** | 在 **Diffusion** 生成全过程中 **动态** 计算 KL 散度，依据输入特征在每层自适应选取 “subject LoRA” 与 “style LoRA”。逆向去噪阶段再利用 CLIP / DINO 评分作梯度校正，实现 **无再训练** 的高质量主题‑风格融合。 | 两层动态机制：① 前向层级权重选择；② 逆向基于评价指标的梯度微调。 | 多种主题‑风格组合，显著优于固定‑权重 LoRA 融合。 |
| **[24] Bayesian Optimization for Design Parameters of 3D Image Data Analysis** | 两阶段 **Bayesian Optimization**：① 自动选模型 & 后处理参数（ segmentation 质量度量 ；② 优化分类器结构 & 预训练策略，配合 **类‑实例交互标注**，降低人工标注需求。 | 引入 **segmentation quality metric** 作为 BO 目标；采用 **类‑实例抽取** 的交互式标注工作流。 | 四个 3D 生物医学案例，显著缩短模型/参数搜索时间。 |
| **[26] ToaSt: Token Channel Selection and Structured Pruning for Efficient ViT** | **ToaSt** 将 **Head‑wise结构化剪枝** 与 **Token‑Channel Selection (TCS)** 相分离：① 对 Multi‑Head Self‑Attention 使用耦合剪枝；② 对 Feed‑Forward 网络使用 TCS，避免全局传播导致的训练不稳定。 | TCS 通过 **Median Absolute Deviation** 过滤冗余通道，提升压缩比且保持精度。 | 多模型评估（DeiT、ViT‑MAE、Swin 等），在 ViT‑MAE‑Huge 上实现 **+1.64 %** 准确度 + **39.4 %** FLOPs 减少。 |
| **[49] LGQ: Learning Discretization Geometry for Scalable and Stable Image Tokenization** | 通过 **软分配 + 温度调度** 让向量量化（VQ）过程可微，学习 **高斯混合** 的离散几何，配合 **峰度正则化** 与 **全局使用正则化**，实现 **代码本体利用率** 与 **FID** 的双重提升。 | 软分配在低温极限恢复硬最近邻；两层正则避免 **代码本体崩溃** 与 **利用率失衡**。 | ImageNet 上不同码本大小的 VQ‑GAN 实验，16 K 码本时 rFID 提升 11.88 %，激活码本数下降约 50 %。 |

> **共性**：均围绕 **“在不牺牲精度的前提下，显著降低计算与存储成本”** 展开；区别在于 **（1）目标层面**（数据压缩 vs 生成路径优化），**（2）优化手段**（显式探索‑利用、贝叶斯搜索、结构化剪枝、可微量化），以及 **（3）应用场景**（数据蒸馏、生成模型、3D 医学分析、ViT 推理）。

---

### 2.2 多模态视觉‑语言模型（VLM）安全、可解释性与评估  

| 论文 | 核心贡献 | 方法亮点 | 评估/实验 |
|---|---|---|---|
| **[2] Visual Persuasion: What Influences Decisions of Vision‑Language Models?** | **视觉偏好揭示框架**：通过在受控选择任务中对图像进行系统化扰动，使用 **显式的视觉效用函数**（Revealed Preference）推断 VLM 的潜在偏好。 | ① 视觉 Prompt 优化（继承文本 Prompt 优化 思路） ② 自动解释管线通过聚类发现 **一致的视觉主题**。 | 大规模实验（多种前沿 VLM），证明编辑后显著改变选择概率。 |
| **[13] Emergent Morphing Attack Detection in Open Multi‑modal Large Language Models** | 首次 **Zero‑Shot** 评估开源 MLLM（如 LLaVA1.6‑Mistral‑7B）在 **单图像人脸 morph 攻击检测** 上的能力，证明无需微调即可比专用 MAD 基线低 **23 % EER**。 | 采用统一 **Prompt‑基准 + 统计评估**，揭示 VLM 预训练已隐式学习细粒度人脸不一致特征。 | 多种 morph 技术、公开数据集，全部代码/协议将在发布时公开。 |
| **[19] Revealing and Enhancing Core Visual Regions: Harnessing Internal Attention Dynamics for Hallucination Mitigation in LVLMs** | 提出 **Positive Attention Dynamics Enhancement (PADE)**：通过 **PAD 图**（Positive Attention Dynamics）定位核心视觉区域，采用 **Median Absolute Deviation Scaling** 自适应干预强度，并使用 **System‑Token Compensation** 保持对指令的关注。 | 完全 **无训练**、仅在推理时插入注意力干预，解决 “attention sink” 现象。 | 多个 LVLM（如 LLaVA、GPT‑4V）在视觉 grounding 与 hallucination 指标上显著提升。 |
| **[40] Visual Memory Injection Attacks for Multi‑Turn Conversations** | 首次提出 **长对话情境下的视觉记忆注入 (VMI)** 攻击：攻击者通过篡改图像植入 “记忆”，在触发提示后让 LVLM 输出预设信息，且在普通对话中表现正常。 | 与 **单轮对抗** 不同，攻击在 **多轮交互** 中仍保持激活；在多个开源 LVLM 上验证。 | 攻击成功率、对话保持自然性、对比基线。 |
| **[41] Can Vision‑Language Models See Squares? Text‑Recognition Mediates Spatial Reasoning Across Three Model Families** | 通过 **二值格子实验** 表明 VLM 在 **非文本视觉要素** 上的空间定位能力极差（60‑73 % 准确率），而在 **文本符号** 场景则可达 90 % 以上。结论是 VLM 依赖 **高 fidelity 文本识别通路** 来完成空间推理。 | 细致的 **F1、准确率** 对比；分析了 **Claude Opus、ChatGPT‑5.2、Gemini‑3** 三大模型的不同失误模式。 | 15 张不同密度的 15×15 网格图像，分别使用文本符号与纯填充方块进行实验。 |

> **共性**：围绕 **VLM 的内部偏好、鲁棒性、安全性** 进行系统评估
