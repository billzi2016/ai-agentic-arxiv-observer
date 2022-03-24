# 2022-03-23 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑03‑23 计算机视觉（cs.CV）每日研究动态报告**  
*共收录 58 篇论文，涵盖从模型结构搜索、参数高效调优到多模态理解、隐私保护、事件相机、医学影像等多个前沿方向。以下内容全部基于论文摘要，未作任何推断或捏造。专有名词、模型/数据集名称保持原英文。*  

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（编号） | 研究动机/核心问题 | 近期趋势 |
|------|-------------------|------------------|----------|
| **参数高效调优 & 训练‑免费搜索** | 3, 14 | 大规模 Transformer 训练成本高；寻找无需或极少参数更新的替代方案。 | 从 **Visual Prompt Tuning (VPT)** 的输入空间微调，到 **Training‑free Transformer Architecture Search (TF‑TAS)** 通过 **DSS‑indicator** 零成本评估，强调“少量参数、零训练”已成主流探索路径。 |
| **开放‑集与通用分割** | 2, 23, 37 | 传统语义分割只能识别已知类别，难以处理未知或异常像素。 | **Generalized Open‑set Semantic Segmentation (GOSS)** 将未知像素聚类标记；**Domain‑Generalized Textured Surface Anomaly Detection** 通过元学习提升跨域异常检测；**Importance Sampling CAMs** 用采样与特征相似度强化弱监督分割。 |
| **自监督 / 低标注学习** | 10, 12, 13, 24, 46, 55, 56 | 数据标注成本高或场景分布不断变化。 | **PDF 对齐的自监督 Scene Flow**、**条件自监督学习的肺癌复发预测**、**对抗性自监督深假检测**、**自监督 HDR**、**VideoMAE**（极高掩码率）以及**连续自监督学习**的挑战与 replay‑buffer 改进，显示自监督技术正向“更少标注+更强鲁棒”迈进。 |
| **少样本 / Few‑Shot 能力** | 7, 15, 29, 58 | 真实系统常面对数据稀缺，需在少量样本上快速适应。 | **Adaptive ViT for cross‑domain face anti‑spoofing**, **Efficient Few‑Shot Object Detection (KI)**、**Adaptive Confidence Margin for facial expression**, **Multidimensional Belief Quantification** 通过任务不确定性指导元学习，凸显“少样本+高效适配”成为重要研究脉络。 |
| **事件相机及其周边技术** | 8, 19, 20, 25 | 事件相机提供高时间分辨率，却缺少成熟的算法生态。 | **统一的基于事件的去模糊+帧插值**、**Ev‑TTA**（测试时自适应微调）、**事件‑密集重建管线**以及**基于事件的自动对焦**，表明事件相机正从感知硬件向完整算法栈快速靠拢。 |
| **医学图像与生物特征** | 4, 12, 13, 34, 39 | 医疗/生物特征识别对隐私、跨域鲁棒性要求极高。 | **弱监督息肉帧检测**（利用视频级标签）、**肺鳞癌复发自监督预测**、**对抗性深假检测**、**MasterFace 攻击分析**、**带遮罩的人脸重建**均聚焦于“隐私友好、跨域泛化”。 |
| **多模态融合与跨任务统一** | 33, 40, 45, 57 | 单模态已难以支撑复杂认知任务，需融合视觉、语言、音频、极化等多源信息。 | **Transformer‑based 多模态情感分析**、**CroMo（极化 + ToF + 结构光）**、**NeuMan（单视频人体 NeRF）**、**UMT（视频时刻检索 + 高光检测）**均展示了“统一 Transformer 框架 + 多源感知”趋势。 |
| **高效实时感知 & 流式预测** | 28, 52, 58 | 自动驾驶、机器人要求低延迟与高精度兼得。 | **Real‑time Streaming Perception (DualFlow)**、**Revisiting Multi‑Scale Fusion (ESeg)**、**Meta‑Learning 任务不确定性量化** 通过轻量化设计或新评价指标提升了实时系统的可用性。 |

---

## Ⅱ. 代表性工作深度剖析  

### 1. 参数高效调优与结构搜索  
- **Visual Prompt Tuning (VPT)【3】**  
  - 灵感来源于语言模型的 *Prompt‑tuning*，在 Vision Transformer（ViT）前端仅插入 **<1% 参数** 的可学习向量（称为 visual prompts），其余 backbone 完全冻结。  
  - 在多种下游识别任务上，VPT 超越传统 Full‑Fine‑Tuning，且每个任务的模型存储成本显著下降。  
- **Training‑free Transformer Architecture Search (TF‑TAS)【14】**  
  - 首次提出 **训练‑免费** 评估 ViT 架构的 **DSS‑indicator**（Synaptic Diversity + Synaptic Saliency）。  
  - 只需 <0.5 GPU‑day 即可在搜索空间中定位媲美手工设计或训练‑后搜索的网络，显著降低了架构搜索的算力壁垒。  

> **趋势解读**：从调参层面（VPT）到结构层面（TF‑TAS），社区正努力把“巨量计算”转化为“轻量搜索/微调”。未来可预见更多 **零成本指标 + Prompt‑style 微调** 的组合方案。  

### 2. 开放集合与异常检测  
- **Generalized Open‑set Semantic Segmentation (GOSS)【2】**  
  - 将 **OSS** 与 **Generic Segmentation (GS)** 融合：已知像素进行类别分类，未知像素先 **聚类** 再标记为 “未知”。  
  - 为兼顾分类与聚类，提出 **new metric** 对两者进行平衡评估，并提供基准数据集与简易联合预测网络作为基线。  
- **Domain‑Generalized Textured Surface Anomaly Detection【23】**  
  - 采用 **patch‑based meta‑learning**，只使用 **图像级标签**，在多个源域上学习后可在 **未见域** 只给少量正常样本的情况下完成异常定位。  
- **Importance Sampling CAMs【37】**  
  - 通过 **class‑wise probability mass function** 对 CAM 进行重要性采样，使得激活区域更广；并加入 **feature‑similarity loss** 使边缘更锐利。  

> **趋势解读**：从“只检测未知”向“检测‑定位‑聚类”全面感知迁移，评价指标也从单一像素准确率转向 **分类‑聚类综合**。  

### 3. 自监督与低标注学习  
- **Self‑Supervised Scene Flow via PDF Alignment【10】**  
  - 将点云视为 **Gaussian Mixture Model（GMM）**，利用 **Cauchy‑Schwarz divergence** 直接对概率密度函数对齐，摆脱硬配对的最近邻约束。  
  - 在 FlyingThings3D 与 KITTI 上的自监督实现已超越部分监督方法。  
- **Conditional Self‑Supervised Learning for LSCC Recurrence【12】**  
  - 先在 **Tile‑level** 使用条件 SSL 学习特征，后通过聚类得到 **tile‑level 语义簇**，将其与生存模型结合实现肺鳞癌复发预测。  
  - 该方法在 TCGA、CPTAC 两个公开数据集上均超越基于病理分期的传统方案，同时提供可解释的风险因素。  
- **Self‑Supervised Deepfake Detection (SLADD)【13】**  
  - 通过 **Forgery Configuration Augmentation**（构造多样化伪造） + **Adversarial Forgery Synthesis**，让模型学习对各种伪造的 **敏感度**。  
  - 在跨数据集、跨方法的深假检测基准上取得显著提升。  

> **趋势解读**：自监督不再单纯靠 **视角/时间** 的一致性，开始引入 **任务感知的多样性（伪造配置、PDF 对齐）**，并逐步实现跨域、跨任务的 **通用表示**。  

### 4. 少样本学习与快速适配  
- **Adaptive Transformers for Robust Few‑shot Cross‑domain Face Anti‑spoofing【7】**  
  - 在 ViT 中加入 **Ensemble Adapters** 与 **Feature‑wise Transformation Layers**，使模型仅需少量目标域样本即可快速适配。  
- **Efficient Few‑Shot Object Detection via Knowledge Inheritance (KI)【15】**  
  - 基于 **Pretrain‑Transfer Framework (PTF)**，提出 **KI** 初始化器与 **Adaptive Length Re‑scaling (ALR)**，显著提升新类检测的 **适配速度**（最高 100× 加速）。  
- **Adaptive Confidence Margin (Ada‑CM) for Semi‑supervised Facial Expression【29】**  
  - 动态学习阈值，将 unlabeled 数据划分为 **高置信度伪标签** 与 **低置信度对比学习** 两部分，兼顾准确性与特征丰富性。  

> **趋势解读**：少样本任务正从 **“更大模型+更少数据”** 向 **“结构/适配器+快速初始化”** 迁移，强调 **效率** 与 **可解释性**。  

### 5. 事件相机及其系统级突破  
- **Unifying Motion Deblurring and Frame Interpolation with Events【8】**  
  - 通过 **双积分网络** 建模模糊帧 ↔ 锐帧映射，随后 **融合网络** 结合事件流细化结果，配合 **自监督** 训练可在真实事件视频上实现领先性能。  
- **Ev‑TTA: Test‑Time Adaptation for Event‑based Object Recognition【19】**  
  - 根据事件的 **时空相邻性** 与 **极性空间相关性** 设计在线损失，在测试阶段即时微调分类器，显著提升在极端光照/快速运动下的识别。  
- **Event‑Based Dense Reconstruction Pipeline【20】**  
  - 步骤：① 用深度网络从事件恢复强度图 → ② 通过 **SfM** 计算稀疏点云与相机位姿 → ③ 用 **MVS** 完成 **密集** 重建，从“仅边缘”到全密度的突破。  
- **Autofocus for Event Cameras【25】**  
  - 引入 **Event Rate (ER)** 作为专属对焦度量，并使用 **Event‑based Golden Search (EGS)** 实现快速、鲁棒的自动对焦；配套 **EAD** 数据集验证了在极端光照/运动下的优势。  

> **趋势解读**：事件相机技术正从 **感知硬件** 向 **算法全链路**（去模糊、插帧、重建、对焦、适配）快速扩展，且 **自监督/在线学习** 成为关键技术。  

### 6. 多模态融合大模型  
- **Transformer‑based Multimodal Fusion for Facial Expression Analysis【33】**  
  - 融合 **spoken words, speech prosody, facial features**，采用 **cross‑attention** 将静态视觉与动态多模态信息统一，分别在 **AU 检测** 与 **表情识别** 两个子任务上取得第一名。  
- **CroMo: Cross‑Modal Learning for Monocular Depth Estimation【40】**  
  - 通过 **极化、ToF、结构光** 三类模态的相互约束，利用 **可微分析模型** 实现 **自监督 / 跨模态** 深度学习；首次公开 **CroMo** 数据集。  
- **NeuMan: Neural Human Radiance Field from a Single Video【45】**  
  - 仅用 10 秒的 **in‑the‑wild 视频**，分别训练 **Human NeRF** 与 **Scene NeRF**，通过 **粗几何+warping field** 将观察空间映射至姿态无关的 canonical 空间，实现高质量 **姿态/视角可变渲染**。  

> **趋势解读**：多模态信息不再局限于 **视觉‑音频**，极化、事件等新型感知也被纳入统一的 **Transformer** 框架，实现 “**一次训练，多任务多模态**”。  

---

## Ⅲ. 新颖方法细节（按技术层级归类）

| 技术层面 | 方法 | 创新要点 | 典型实验/数据集 |
|----------|------|----------|-----------------|
| **向量量化 / 编码** | 多段向量量化 (VQ) 用于在线签名识别【1】 | 将签名时序特征压缩为 **codebook**，实现 **计算 47× 低于 DTW**，并具备 **不可逆恢复** 的隐私优势。 | MCYT（330 用户）→99.76% 识别率；SVC→100% 识别率、0% EER（两段 VQ） |
| **自监督对齐** | PDF 对齐的场景流估计【10】 | 用 **GMM** 表示点云 → **Cauchy‑Schwarz
