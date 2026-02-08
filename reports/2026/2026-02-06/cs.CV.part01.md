# 2026-02-06 · cs.CV · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑06 cs.CV 当日研究动态报告  
（共 77 篇论文，约 12 KB 内容）

---

## Ⅰ. 当日热点方向概览  

| 方向 | 关键技术/概念 | 研究热度（稿件数） | 代表性工作 |
|------|--------------|-------------------|------------|
| **多模态‑大模型（VLM / VLA）** | Vision‑Language Pre‑training、Prompt‑tuning、跨模态推理、视觉大语言模型（VLM） | 20+ | ChatUMM、POINTS‑GUI‑G、DriveWorld‑VLA、SPARC、ConceptBank |
| **测试时适应 / 持续域自适应（CTTA / TTT‑M​M​R）** | Test‑time training、重初始化策略、层级过滤、跨模态重建 | 12+ | ABR、CER、TTT‑MMR、FlowConsist、Adaptive‑Information‑Fusion |
| **生成式视觉模型的高效化 & 硬件加速** | 速度‑/容量‑压缩、流模型、量化、专用加速单元（BPU） | 10+ | FlowConsist、Efficient‑LVSM、NanoFLUX、Accelerating Vision Transformers on BPU |
| **3D 重建、渲染与场景模型** | 4D Gaussian Splatting、Gaussian POP、Relightable 3DGS、Neural Motion Tokenizer | 9+ | U‑4DGS、GaussianPOP、Zero‑Shot UAV Navigation via Relightable 3DGS |
| **医学图像诊断与跨模态配准** | 解释性 Transformer、无监督 MR‑US 配准、医学文档 VLM、跨模态检测 | 8+ | Interpretable Vision Transformer for fingerprint‑based syndrome diagnosis、MCPO、MeDocVL |
| **开放域检测与伪造鉴别** | 语义‑驱动特征空间、光照不一致检测、全局‑局部抗扰 | 6+ | SRI‑Net、ForgeryEraser、SICA、Specular‑Reflection‑Inconsistency‑Network |
| **新数据集与基准** | 观察者中心显著性、GUI Grounding、跨域改变检测、真实场景安全基准 | 7+ | OC‑SODBench、POINTS‑GUI‑G、PlanViz、RoadSafe365、CytoCrowd |
| **轻量化和资源受限学习** | 超轻量 ConvLSTM、参数路由适配、低功耗视觉推理 | 3+ | MicroBi‑ConvLSTM、ParaX、TFusionOcc（多传感器融合） |

> 综上，**多模态大模型的全链路优化（从预训练、Prompt‑再注入到测试时扩展）**仍是最大焦点；**模型压缩 & 硬件协同**紧随其后；**3D 生成/渲染**与**医学跨模态配准**成为同层次的技术突破点。

---

## Ⅱ. 代表性工作深度拆解（按主题归类）

### 1. 医学图像诊断与跨模态配准  

| 论文 | 任务/场景 | 方法亮点 | 数据/实验 |
|------|----------|----------|-----------|
| **[1] Interpretable Vision Transformer for Fingerprint‑Based Diagnosis** | 利用指纹图像诊断 **Kabuki Syndrome** 与 **Wiedemann‑Steiner Syndrome** | - 基于 **Vision Transformer (ViT)** 的二/三分类模型<br>- 采用 **Attention 可视化** 标注对指纹局部最具辨识度的区域（可解释）<br>- 多任务 (KS vs. 控制, WSS vs. 控制, KS vs. WSS) 同时训练 | AUC: 0.80 / 0.73 / 0.85；F1: 0.71 / 0.72 / 0.83。首次展示指纹在遗传综合征诊断中的 AI 可行性。 |
| **[3] Unsupervised MR‑US Multimodal Image Registration (MCPO)** | 术中 **MRI ↔︎ 超声 (US)** 影像配准 (Learn2Reg 2025) | - **Multilevel Correlation Pyramidal Optimization (MCPO)**：在特征空间做 **dense correlation + weight‑balanced convex optimization**；<br>- 多尺度金字塔实现全局‑局部互补；<br>- 完全 **unsupervised**（无需标注配准点） | 在 ReMIND2Reg 任务中 **验证/测试阶段第一名**；在 Resect 数据集上平均 TRE = **1.798 mm**，显示跨模态配准的通用性。 |
| **[16] MeDocVL – Visual‑Language Model for Medical Document Understanding** | 医疗票据/OCR（高精度字段匹配） | - **Training‑driven Label Refinement**：对噪声标注进行自我纠正，构建干净监督；<br>- **Noise‑aware Hybrid Post‑training**：RL + 监督微调，使模型对噪声鲁棒；<br>- 采用 **query‑driven** 解析方式，直接输出结构化字段 | 在多个医疗票据基准上 **显著优于传统 OCR** 与最新 VLM，尤其在 **仅有 9% 真实标注** 情形下仍保持 SOTA。 |
| **[44] CytoCrowd – Multi‑Annotator Benchmark for Cytology** | 细胞学图像（检测 / 分类） | - 447 张高分辨率细胞图像，**四位病理专家的冲突标注 + 金标准**；<br>- 同时提供 **对象检测、分类** 两类任务基准；<br>- 为 **标注聚合算法**（如众数、贝叶斯聚合）提供真实冲突场景 | 基线实验显示 **单一专家标注 vs. 众包聚合** 差距显著，验证冲突标注对模型训练的重要性。 |
| **[60] Reliable Mislabel Detection for Video Capsule Endoscopy** | 视频胶囊内镜数据标注质量控制 | - 基于 **不确定性估计 + 模型一致性** 自动检测潜在误标；<br>- 采用 **三位胃肠科医生二次审阅** 验证检测有效性；<br>- 清洗后显著提升异常检测 AP | 在公开的 VCE 数据集上 **误标检测率 > 85%**，清洗后异常检测 **提升 12%**。 |
| **[69] Privacy in Image Datasets – Pregnancy Ultrasound Case Study** | 大规模公开图像数据的隐私泄漏 | - 使用 **CLIP 相似度检索** 定位孕妇超声图像；<br>- 自动 OCR 抽取 **姓名、地点等元信息**；<br>- 量化泄漏风险，提出 **数据清洗/审查框架** | 在 LAION‑400M 中发现 **上千张** 含敏感信息的超声图，证明了 **大模型训练数据的隐私风险**。 |
| **[74] 3D‑TBM – Transport‑Based Morphometry Toolkit** | 3D 医学影像形态学分析 | - 基于 **可逆正则化最优传输** 将体积映射到 **transport domain**；<br>- 提供 **统计特征、可视化、逆向投影** 三套工具；<br>- 易于与机器学习管线结合 | 开源 **PyTransKit**，示例代码涵盖 **脑部、肝脏、肺部** 多模态数据，降低 TBM 上手门槛。 |

> **趋势**：医学 AI 正从“单一影像分类”向 **跨模态配准 + 解释性 + 文档理解** 迁移，**无监督** 与 **少标注** 方法（MCPO、MeDocVL）成为关键。

---

### 2. 多模态/跨模态视觉模型的测试时适应与持续学习  

| 论文 | 核心任务 | 创新点 |
|------|----------|--------|
| **[2] MMEarth‑Bench & TTT‑MMR** | 地球观测 **多模态** 测试‑时适应 | - **12 种模态 + 全球分布** 的基准；<br>- **TTT‑MMR**：使用 **所有可用模态的自监督重建任务** 进行 **test‑time training**，无需模型结构改动；<br>- 通过 **geographic batch** 平衡正则化与专化。 |
| **[5] Adaptive‑and‑Balanced Re‑initialization (ABR)** | **Continual Test‑time Domain Adaptation (CTTA)** | - 通过 **标签翻转频率** 检测长期漂移趋势；<br>- 动态 **自适应重新初始化间隔**（权重重置）以保持长期性能。 |
| **[6] Halt the Hallucination – Cascaded Early Rejection (CER)** | **Out‑of‑Distribution (OOD) 检测** | - 两层过滤：① **Structural Energy Sieve (SES)** 用 Laplacian 捕获低层信号异常；② **Semantically‑aware Hyperspherical Energy (SHE)** 解耦特征幅度与方向，提高细粒度语义判别。 |
| **[7] ConceptBank – 校准 SAM3 在概念漂移下的表现** | **Open‑Vocabulary Segmentation (OVS)** | - **无参** 的 **概念库 (Concept Bank)** 从目标统计中 **抽取视觉原型**，对 **数据漂移** 与 **概念漂移** 双向校正，提升 SAM3 在自然场景与遥感中的鲁棒性。 |
| **[8] SPDA‑SAM – 自提示深度感知的 SAM** | **实例分割** | - **Semantic‑Spatial Self‑Prompt Module (SSSPM)** 自动生成语义/空间提示；<br>- **Coarse‑to‑Fine RGB‑D Fusion (C2FFM)** 把 **单目深度估计** 融入 SAM，显著提升边界精度。 |
| **[9] U‑4DGS – 不确定性感知的 4D Gaussian Splatting** | **单目视频人形渲染（遮挡）** | - **Probabilistic Deformation Network + Joint Rasterization**；<br>- 渲染时输出 **像素级不确定度图** 作为 **梯度调制器**，自动抑制不可靠观测导致的伪影；<br>- **Confidence‑Aware Regularization** 防止几何漂移。 |
| **[10] FlowConsist – 使快速流模型轨迹一致** | **Fast Flow / ODE‑based 生成** | - 通过 **边际速度 (marginal velocity)** 替代 **随机噪声‑数据对**，消除 **条件速度误差**；<br>- **Trajectory Rectification** 在每一步匹配真实边际分布，显著提升 1‑step 采样的 FID（**1.52**）。 |
| **[11] Di3PO – 目标导向的 Diffusion‑DPO** | **文本‑图像偏好微调** | - **Diptych‑Diffusion DPO** 通过 **局部‑全局正负对** 对齐，仅在 **目标局部区域** 进行改进，显著提升 **文字渲染** 质量。 |
| **[12] AUNet – 不确定模态的自适应行人检测** | **RGB‑NIR‑TIR 三模态行人检测** | - **Unified Modality Validation Refinement (UMVR)** 动态判断哪些模态可用并对其特征进行 **语义细化**；<br>- **Modality‑Aware Interaction (MAI)** 根据 UMVR 的输出 **激活/关闭** 跨模态交互。 |
| **[13] OC‑SOD – 观察者中心的显著目标检测** | **显著目标检测 → 观察者偏好** | - 采用 **多模态大语言模型** 产生 **文本提示**（偏好/意图）来驱动显著性预测；<br>- 首个 **33k 图像、152k 文本提示** 数据集 **OC‑SODBench**；<br>- **OC‑SODAgent** 模仿 **感知‑反思‑调整** 人类过程。 |
| **[14] POINTS‑GUI‑G – 从基础模型到 SOTA GUI Grounding** | **图形用户界面 (GUI) 定位** | - **数据工程**：统一多
