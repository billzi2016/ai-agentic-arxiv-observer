# 2022-11-21 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑21 计算机视觉（cs.CV）每日研究动态报告  

**总览**  
本日 arXiv cs.CV 章节收录了 114 篇论文，涵盖了 **感知安全、轻量化/高效网络、对比学习与自监督、生成式扩散模型、多模态对齐、3D 与几何感知、以及新兴任务（视频配乐、自动化报告、非可见光成像）** 等多个热点方向。以下报告先概括全局热点与趋势，再对每一主题进行**系统总结**，并在每篇论文后给出**核心贡献、方法要点、实验设置与主要结果**，力求让非专业读者也能快速把握技术要义。

---

## 1. 关键热点与趋势  

| 热点方向 | 代表性工作（↑） | 主要技术趋势 |
|----------|----------------|---------------|
| **1. 鲁棒感知与自动驾驶** | [1] Doubly Contrastive Segmentation, [2] Attention‑enhanced Steering, [23] RobustLoc, [32] FlowLens (FoV‑扩展), [110] LoopDA (夜间适应) | - 对比学习在轻量模型上提升 **恶劣天气/光照** 适应性<br>- **注意力机制** 与 **神经微分方程** 用于提升姿态/转向鲁棒性<br>- 多视角/时间信息（视频‑inpainting、跨帧场景图）被用于 **超视野感知** |
| **2. 轻量‑高效 Vision Transformer** | [9] Super Token Sampling, [37] Token‑重要性+多样性剪枝, [65] N‑Gram Swin‑SR, [70] Random‑Weight‑Perturbation (RWP) | - 通过 **Super Token**、**稀疏关联** 降低早期 self‑attention 开销，保持全局建模<br>- **Token 多样性** 与 **重要性** 双重考虑的剪枝方案显著压缩 FLOPs<br>- **N‑Gram** 跨窗口交互提升 SOTA 轻量 SR<br>- **RWP** 通过随机扰动实现 SAM 同等或更好泛化，且训练成本减半 |
| **3. 对比学习 / 自监督的跨模态扩展** | [4] SGDiff (Scene‑Graph‑Diffusion), [15] Cross‑Modal CL for VQA, [18] ConMH (Video‑Hashing), [22] Global Momentum Initialization, [28] Soft‑Contrastive All‑in‑One, [33] SeeABLE (DeepFake), [48] Blind Knowledge Distillation, [60] Deep Hierarchical OT, [63] EMCL (Compact VL Representations) | - **Masked Auto‑Encoding + 对比** 用于 **图结构‑图像对齐**（SGDiff）<br>- **跨模态对比** 在 VQA、视频检索、跨模态检索等任务中取代手工负例设计<br>- **全局动量** 与 **软对比** 进一步提升 **迁移鲁棒性** 与 **新类发现**<br>- **层次 OT** 融合 **域‑层级** 与 **图像‑层级** 对齐，实现更细粒度的域自适应 |
| **4. 生成式扩散 & NeRF 进阶** | [4] SGDiff, [16] FLNeRF (3D 面部关键点), [17] Next3D (3D‑aware 头像), [19] SegNeRF (3D 部分分割), [20] STGlow (Pedestrian Trajectory), [41] D‑NeuS (细节恢复), [58] DyNCA (实时动态纹理), [59] BiT (Blur‑to‑Motion), [90] Bootstrapped NeRF Inversion, [92] PointCLIP‑V2, [94] DDCap (离散扩散字幕), [95] Perceiver‑VL, [96] ESLAM (dense SLAM), [101] SPARF (稀疏姿态), [103] SinFusion (单图/单视频扩散) | - **扩散模型** 与 **NeRF** 正在融合：从 **图‑到‑图像**（SGDiff）到 **3D 语义分割**（SegNeRF）再到 **姿态/关键点回归**（FLNeRF）<br>- **实时、可控** 的动态纹理生成（DyNCA）突破传统迭代优化瓶颈<br>- **离散扩散** 用于文本生成（DDCap）拓宽扩散模型的非连续输出场景 |
| **5. 多模态、跨域与少样本学习** | [5] MuE (多路 Early‑Exiting), [6] Unsupervised Domain Adaptive Gait, [8] CCVReID (换衣视频 Re‑ID), [27] CIADA (光学畸变分割), [28] SAN (软对比 + All‑in‑One), [34] Twin‑VAE 跨域迁移, [46] Multiple Space Learning for Text‑Video Retrieval, [56] LR²VQ (模型压缩), [70] RWP (泛化提升), [71] ClipCrop (意图驱动裁剪), [78] SLLEN (低光增强), [84] PPAL (Plug‑and‑Play Active Learning) | - **早退出**、**多任务 Early‑Exiting** 与 **自适应激活门** 让大模型在 **计算受限** 场景仍保持性能<br>- **不确定性估计** 与 **伪标签正则化** 成为 **跨域 gait、Re‑ID、姿态** 迁移的关键手段<br>- **特征增强、语义编辑** 与 **视觉‑语言模型** 通过 **少量标注** 或 **无标注** 实现 **跨域/跨任务** 泛化 |
| **6. 任务特定的数据/标注创新** | [24] L‑MAE (标签‑MAE 增强), [25] SymMV + V‑MusProd (视频配乐), [31] VIPriors Instance Segmentation (数据‑高效), [45] Rooms with Text (Overlay Text), [46] 多空间检索, [69] Background‑Mixed Augmentation (弱监督 CD), [71] ClipCrop, [74] ProSFDA (医学分割 Prompt‑Learning) | - **标签自动补全**（L‑MAE）与 **合成数据集**（SymMV、VIPriors）显著降低标注成本<br>- **任务特化 Augmentation**（如背景混合）在 **弱监督** 场景表现突出 |
| **7. 可靠性、可解释性与安全** | [22] Global Momentum (对抗转移), [33] SeeABLE (DeepFake OOD), [36] BASAR (黑盒攻击), [48] Blind Knowledge Distillation (噪声标签), [61] 微表情数据泄漏, [62] L‑CRP (概念解释) | - 对抗 **迁移攻击**、**离群检测** 与 **标签噪声** 的新方法不断出现，表明 **模型安全** 正成为主流关注点 |
| **8. 新兴跨学科应用** | [12] Laser Scanning 在地下矿业综述, [57] Implicit Dental Model, [111] Trans‑perceptual 软组织模拟, [112] NLOS 重建, [113] 超光谱去马赛克, [114] Prompt Engineering 调研 | - **硬件＋算法** 的协同进步（激光扫描、超光谱）在工业与医学领域正加速落地<br>- **跨感官**（音‑图）与 **非可见光** 成为新型内容生成与分析的研究热点 |

> **一条核心趋势**：从**“更大”**向**“更轻、更鲁棒、更可解释”**的转变。轻量化 Vision Transformer、对比自监督、早退出、以及可解释的概念瓶颈模型等技术共同推动模型在资源受限、恶劣环境或安全需求高的实际场景中落地。

---

## 2. 主题详解（按方向组织）

### 2.1 鲁棒感知与自动驾驶  

| # | 论文 | 核心贡献 | 方法要点 | 实验/数据 | 结果亮点 |
|---|------|----------|----------|-----------|----------|
| **[1]** | *Doubly Contrastive End‑to‑End Semantic Segmentation for Autonomous Driving under Adverse Weather* | 在轻量模型（SwiftNet, ResNet‑18）上通过 **图像‑与像素‑层面对比** 提升恶劣天气下分割性能，无需记忆库或预训练 | 同时最大化 **image‑level** 与 **pixel‑level** 对比损失；端到端监督；可选自监督图像层面 | ACDC 数据集（雾、夜、雨、雪） | mIoU 提升 **1.34%p**，实时 **66.7 FPS** (2048×1024) 于 RTX3080 Mobile |
| **[2]** | *Enhancing Accuracy and Robustness of Steering Angle Prediction with Attention Mechanism* | 将 **注意力模块** 融入 ResNet / Inception 系列，提高 **转向角 MSE** 与 **对抗鲁棒性** | 注意力通过自适应聚焦关键图像区域；系统评估不同模型规模 | Kaggle SAP + 自建公开数据集 | 注意力带来 **>6%** 误差下降，鲁棒性提升 **56.09%** |
| **[23]** | *RobustLoc: Robust Camera Pose Regression in Challenging Driving Environments* | 通过 **神经微分方程扩散块** 改进多视角特征融合，使姿态回归对季节、天气、动态物体变化具有鲁棒性 | CNN 编码 → **Diffusion‑style** 扩散块（交互式信息扩散） → 多层训练的分支姿态解码器 | 多视角驾驶数据集（含季节/天气变化） | 在多种环境中 **超越当前 SOTA** |
| **[32]** | *Beyond the Field-of-View: Enhancing Scene Visibility and Perception with Clip‑Recurrent Transformer* | 引入 **FlowLens**：利用光流与 **Clip‑Recurrent Transformer** 对历史视频进行 **online inpainting**，实现摄像头 FoV 超视野感知 | Clip‑Recurrent Hub 采用 **3D‑Decoupled Cross‑Attention (DDCA)**，MixF3N 融合局部流特征；构造 **KITTI‑360‑FoV** 数据集 | KITTI‑360 FoV‑mask 场景 | 在 **语义分割** 与 **目标检测** 上实现 SOTA 超视野表现 |
| **[110]** | *LoopDA: Constructing Self‑loops to Adapt Nighttime Semantic Segmentation* | 利用 **自环重建**（预测语义图 → 渲染回特征）进行 **昼‑夜对齐**，并加入 **Day‑Night Agreement (DNA)** 的在线共教机制 | 两阶段：① Warm‑up（内环‑局部、外环‑跨域）② Self‑training（离线伪标签 + 在线 DNA） | Dark Zurich、Nighttime Driving | 夜间 mIoU 超过前沿方法，F1 提升显著 |
| **[33]** | *SeeABLE: Soft Discrepancies and Bounded Contrastive Learning for Exposing Deepfakes* | 将深伪检测建模为 **单类 OOD 检测**，通过 **soft‑discrepancies** + **bounded contrastive loss** 提升对未知生成技术的泛化 | 自动生成多种局部扰动，学习将扰动后人脸映射到 **原型空间** | 多个公开 DeepFake 数据集 | 在跨手法、跨数据集上显著优于 SOTA，泛化提升 10% 以上 |
| **[36]** | *Understanding the Vulnerability of Skeleton‑based Human Activity Recognition via Black‑box Attack* | 首次提出 **BASAR**：仅利用 **输入/输出** 接口进行 **黑盒攻击**，并分析 **on‑manifold** 与 **off‑manifold** 对抗样本分布 | 通过 **分类边界 ↔ 动作流形** 交互搜索，实现高成功率攻击 | 多种骨骼动作数据集 | 证实 **on
