# 2023-10-19 · cs.CV · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑19 cs.CV 研究动态报告  
（共 50 篇论文）  

---

## 一、当日热点研究方向概览  

| 方向 | 涉及篇数 | 核心议题 | 主要技术路线 |
|------|----------|----------|--------------|
| **1. 视频实例分割 / 长视频理解** | 2（[1], [20]） | 同时实现目标检测、分割与跨帧追踪；长视频的查询定位与关系推理 | 深度学习全流程框架、查询感知的跨模态检索、基于大模型的帧筛选 |
| **2. 基础模型安全与弱监督** | 4（[3], [38], [41], [42]） | 对 **Segment Anything Model (SAM)** 的通用对抗扰动、利用大型视觉基础模型进行弱标签分割、对抗补丁的可证鲁棒性、音视频多模态深度伪造检测 | UAP‑CL 生成、图像‑层级记忆、PatchCURE 可调防御、音视频 Transformer 融合 |
| **3. 少样本 / 零样本分割（尤其遥感）** | 2（[4], [38]） | 在仅有极少标注的情况下完成目标分割，处理遥感图像的类内变异 | 双向挖掘网络 DMNet（跨图‑自挖掘）、利用 SAM 进行图像级弱监督 |
| **4. 点云 / 3D 感知** | 5（[5], [7], [26], [30], [31]） | lidar 全景分割与追踪、点云颜色校正、2D‑3D 跨模态特征融合、LLM‑驱动的程序化 3D 建模、异构多线段 Transformer 预测 | 检测‑中心‑分割、自动颜色重染、交叉注意力 Transformer、指令驱动的 3D‑GPT、KNARPE/HPTR 递归注意力 |
| **5. 农业 & 医疗图像分析** | 5（[2], [6], [9], [13], [28]） | 文档结构化、长尾杂草分类、叶病分类综述、胎儿超声无标注聚类、医学图像合成提升分割 | 开源文档流水线、对比学习＋类‑优化损失、数据/技术综述、基于自监督聚类、文本引导的 Diffusion 合成 |
| **6. 自监督 / 表征学习** | 4（[11], [17], [18], [22]） | 提升生成图像多样性、跨视图一致聚类、低置信度伪标签利用、极简 ViT 语义分割 | 多向量距离采样、随机划分一致分配 (CARP)、LPU‑PST‑LSCL、PlainSeg‑仅三层卷积 |
| **7. 隐私保护与可恢复加密** | 4（[12], [19], [41], [50]） | 基于生成模型的图像隐私、噪声‑对抗可恢复加密、对抗补丁防御、差分隐私合成 | PrivacyGAN、Noise‑like Adversarial Example、PatchCURE、PRIVIMAGE |
| **8. 异构任务的统一建模（多模态、VQA、深度伪造）** | 4（[14], [44], [45], [43]） | 历史地图时空分割、遥感 VQA 适配器、轻量化传感器融合、文本‑驱动室内纹理生成 | 跨时空注意力 U‑SpaTem、Adapter‑轻量微调、CvT‑多任务、全景纹理‑双层对齐 |
| **9. 新颖生成模型与框架** | 6（[15], [23], [27], [35], [46], [47]） | ECG 图像诊断、原型‑混合 Whole‑slide 表征、全能图像恢复、波动方程不变量、条件流/扩散、循环一致 Diffusion | Vision Transformer、ProtoMixer、神经退化表示 (NDR)、Wave‑Equation 编码、NN‑ODE、CycleNet |
| **10. 其它值得关注的跨领域创新** | 2（[24], [25]） | 机器人作物表型图像增强、开放集异常检测的异质学习 | DT/MARS‑CycleGAN、Anomaly Heterogeneity Learning (AHL) |

> **总体趋势**  
1. **基础模型的“双刃剑”**：SAM、ViT、LLM 在提升能力的同时也引发安全与鲁棒性研究；UAP‑CL、PatchCURE、PrivacyGAN 等工作展示了对抗/隐私的紧迫性。  
2. **从“数据‑驱动”向“自监督‑驱动”转变**：CARP、FUSC、WeedCLR、Diverse Diffusion 等方法用无标签或少标签信息获得强表征，降低标注成本。  
3. **跨模态融合越发细粒**：2D‑3D 交叉注意力、音视频 Transformer、文本‑驱动 3D‑GPT 等体现了多源信息统一建模的趋势。  
4. **面向实际系统的轻量化与模块化**：PlainSeg、LeTFuser、RSAdapter、PatchCURE 等在保证性能的同时追求计算/参数效率，适配真实部署。  
5. **生成模型的“可控性”与“多样性”**：Diverse Diffusion、DiffBoost、CycleNet 通过采样空间约束或循环一致性提升生成图像的多样性与一致性。  

---

## 二、代表性工作深度剖析  

### 1. 视频实例分割与长视频理解  
- **[1] Deep Learning Techniques for Video Instance Segmentation: A Survey**  
  - 综述自 2019 年以来的 **Video Instance Segmentation (VIS)** 方法，覆盖架构范式（检测‑中心、分割‑中心、跨时空 Transformer 等），并对 **功能性能、模型复杂度、计算开销** 进行系统对比。  
  - 重点讨论 **辅助技术**（如多尺度特征、图像/光流对齐）以及面临的 **挑战**（实时性、跨域泛化、长时依赖）和 **未来方向**（跨模态、弱监督等）。  

- **[20] Query-aware Long Video Localization and Relation Discrimination for Deep Video Understanding**  
  - 针对 **长视频** 中的查询定位与关系判别，利用 **预训练的图像‑语言模型** 直接挑选与查询相关的帧，避免构建完整的电影级知识图谱。  
  - 在 **DVU Challenge** 中取得 **第一/第四** 名，验证了 **查询感知帧筛选** 的有效性与鲁棒性。  

### 2. 基础模型安全、弱监督与可解释分割  
- **[3] SAM Meets UAP: Attacking Segment Anything Model With Universal Adversarial Perturbation**  
  - 首次探讨对 **Segment Anything Model (SAM)** 进行 **图像无关的 Universal Adversarial Perturbation (UAP)**。  
  - 提出 **基于对比学习 (CL) 的扰动生成框架**：把 UAP 视作 **锚样本**，正样本为 UAP 的数据增强，负样本来自 **图像编码器的预存特征**。实验表明该 CL‑UAP 在 **量化与定性** 指标上均显著破坏 SAM 的遮罩输出。  

- **[38] Weakly‑Supervised Semantic Segmentation with Image‑Level Labels: from Traditional Models to Foundation Models**  
  - 对 **WSSS**（仅图像级标签）进行 **全景调研**，并评估 **Segment Anything Model (SAM)** 在 **文本提示** 与 **零样本** 两种场景下的潜力与局限。  

- **[41] PatchCURE: Improving Certifiable Robustness, Model Utility, and Computation Efficiency of Adversarial Patch Defenses**  
  - 提出 **可调节的防御框架 PatchCURE**，在 **可证鲁棒性、模型实用性、计算效率** 三者之间提供 **灵活权衡**。通过“knobs”可得到 **极端鲁棒** 或 **极端高效** 的防御实例，实验证明在 **16‑23%** 的 **干净准确率** 与 **证书鲁棒率** 上均优于既有方法。  

- **[42] AVTENet: A Human‑Cognition‑Inspired Audio‑Visual Transformer‑Based Ensemble Network for Video Deepfake Detection**  
  - 采用 **音频‑视觉 Transformer Ensemble**，融合 **音频、视觉、音视频显著特征**，在 **FakeAVCeleb** 数据集上显著超越人类与所有已有模型，展示 **多模态融合** 在深度伪造检测中的强大潜能。  

### 3. 少样本/零样本遥感分割  
- **[4] Not Just Learning from Others but Relying on Yourself: A New Perspective on Few‑Shot Segmentation in Remote Sensing**  
  - 提出 **Dual‑Mining 网络 (DMNet)**，包括 **Class‑public Region Mining (CPRM)** 与 **Class‑specific Region Mining (CSRM)**，分别抑制无关特征、过滤并纯化查询图像内部的类特定语义。  
  - 额外加入 **Known‑class Meta Suppressor (KMS)** 防止已知类干扰。实验在 **iSAID** 与 **LoveDA** 上实现 **mIoU 49.58% / 51.34%**（1‑shot/5‑shot），较前沿提升 **1.8% / 1.12%**，且模型参数极少。  

### 4. 点云 / 3D 感知的检测‑中心范式  
- **[5] Lidar Panoptic Segmentation and Tracking without Bells and Whistles**  
  - 颠覆 **分割‑中心** 思路，采用 **检测‑中心** 网络，仅使用 **点级 (modal) 注释** 训练检测分支，并通过 **轨迹级监督** 回归 **模态中心** 与 **对象范围**。  
  - 在多个 **3D/4D LPS** 基准上取得 **开源模型新 SOTA**，兼顾 **分割与追踪**。  

- **[7] RecolorCloud: A Point Cloud Tool for Recoloring, Segmentation, and Conversion**  
  - 开发 **自动颜色重染** 工具，用户仅提供 **包围盒** 即可 **删除/重染异常点**，显著提升大型点云的 **照片级真实性**，并支持 **语义分割颜色快速映射**。  

- **[26] 2D‑3D Interlaced Transformer for Point Cloud Segmentation with Scene‑Level Supervision**  
  - **MIT** 使用 **双编码器（3D 点云、2D 多视图）+ 单解码器** 的交叉注意力机制，在仅有 **场景级类标签** 的弱监督下实现 **点云分割**。  
  - 通过交替 **query/key‑value** 角色实现 **2D‑3D 特征的互相强化**，在 **S3DIS、ScanNet** 上显著领先现有弱监督方法。  

- **[30] 3D‑GPT: Procedural 3D Modeling with Large Language Models**  
  - 将 **LLM** 作为指令解析器，分派任务给 **任务调度、概念化、建模** 三个子代理，自动从 **自然语言描述** 生成 **可交互的 3D 场景**（通过 Blender 等工具），实现 **文本‑驱动的程序化建模**。  

- **[31] Real‑Time Motion Prediction via Heterogeneous Polyline Transformer with Relative Pose Encoding**  
  - 引入 **K‑Nearest‑Neighbor Attention with Relative Pose Encoding (KNARPE)**，在 **Transformer** 中显式建模 **相对位姿**，并通过 **层次化 HPTR** 实现 **异构多线段** 的在线 **运动预测**，保持 **实时性** 与 **精度**（Waymo、Argoverse‑2）。  

### 5. 农业与医学图像的自监督与合成  
- **[2] DocXChain: A Powerful Open‑Source Toolchain for Document Parsing and Beyond**  
  - 提供 **文本检测/识别、表格结构识别、版面分析** 基础能力，并构建 **通用文字阅读、表格解析、文档结构化** 流水线，可直接与 **LangChain、ChatGPT** 等大型语言模型对接。  

- **[6] WeedCLR: Weed Contrastive Learning through Visual Representations with Class‑Optimized Loss in Long‑Tailed Datasets**  
  - 在 **长尾杂草** 数据集上采用 **自监督对比学习 + 类‑优化损失（Von Neumann Entropy）**，显著提升 **CottonWeedID15（+4.3%）** 与 **DeepWeeds（+5.6%）** 的分类准确率，且无需人工标注。  

- **[9] Machine Learning for Leaf Disease Classification: Data, Techniques and Applications**  
  - 综述 **叶斑病** 领域的 **公开数据集、传统/深度/增强学习技术** 与 **实际应用**，为植物病理学的智能化提供完整资源图谱。  

- **[13] FUSC: Fetal Ultrasound Semantic Clustering of Second Trimester Scans Using Deep Self‑supervised Learning**  
  - 利用 **88k+** 胎儿超声图像进行 **自监督聚类**，在 **8k+** 未见数据上实现 **>92%** 的聚类纯度，显著降低人工标注需求。  

- **[28] DiffBoost: Enhancing Medical Image Segmentation via Text‑Guided Diffusion Model**  
  - 使用 **可控扩散模型** 通过 **边缘信息引导** 合成 **医学图像**，在 **超声乳腺 (+13.87%)、CT 脾脏 (+0.38%)、MRI 前列腺 (+7.78%)** 多任务上提升分割性能，展示 **文本‑驱动扩散合成** 的实用价值。  

### 6. 自监督表征学习与多样性提升  
- **[11] Diverse Diffusion**  
  - 在 **Stable Diffusion** 潜空间中搜索 **距离足够远的向量**，生成一批 **多样化的 latent**，从而提升 **颜色多样性、LPIPS、性别/种族表现** 等指标。  

- **[17] CARP: Representation Learning via Consistent Assignment of Views over Random Partitions**  
  - 通过 **随机划分原型集合** 设计的 **一致分配预任务**，在 **无非可微模块** 的前提下实现 **端到端聚类式自监督学习**，在 **17** 个下游基准上平均领先 11 种现有 SSL 方法。  

- **[18] Exploiting Low‑confidence Pseudo‑labels for Source‑free Object Detection**  
  - 引入 **高／低置信度双阈值**，低置信度伪标签经 **Proposal Soft Training (PST)** 与 **Local Spatial Contrastive Learning (LSCL)** 进行软标签与局部对比学习，显著提升 **Source‑free OD** 的跨域适应性能。  

- **[22] Minimalist and High‑Performance Semantic Segmentation with Plain Vision Transformers**  
  - **PlainSeg** 仅使用 **三层 3×3 卷积** 接在 **ViT**（或其解码器）后，证明只要 **高分辨率特
