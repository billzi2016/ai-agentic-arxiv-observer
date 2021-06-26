# 2021-06-25 · cs.CV · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑25 计算机视觉（cs.CV）研究动态报告**  
（共 36 篇论文，依据摘要信息撰写，未进行任何虚构或推断）

---

## 一、热点方向概览

| 方向 | 包含论文（序号） | 主要创新点 | 代表性技术/模型 |
|------|----------------|-----------|----------------|
| 自动驾驶 & 大范围 LiDAR 3D 检测 | 1、2 | **极限检测距离**（150 m × 150 m）+ **实时运行**（>60 fps）| **Range Sparse Net (RSN)**、**Graph Convolution Kernels in range images** |
| 生物特征、医学影像与公平/可解释学习 | 3、15、25、32、34 | **贝叶斯眼动追踪**、**自监督预训练提升糖尿病视网膜病变检测**、**投影式去偏差的公平特征**、**低数据量下的超声神经束检测**、**半监督 raw‑to‑raw 颜色映射** | c‑BCNN、ImageNet‑+‑自监督、Projection‑wise disentangling、U‑Net、半监督对齐 |
| 注意力/显著性、姿态与动作理解 | 4、5、13、14 | **能量‑基生成式显著性**、**纯自注意力骨架手势网络**、**只用文字描述的 VQA**、**全 Transformer 的视觉嵌入提升 VLP** | 条件 LVM+EBM、Hierarchical Self‑Attention (HAN)、语言‑only Transformer、Mask‑Feature‑Regression |
| 多任务/跨模态学习 & 视觉‑语言预训练 | 8、14、17、35、36、11 | **共享生成模型促进多任务学习**、**Transformer‑only 视觉编码**、**图模式损失的多样化注意力**、**冻结语言模型的多模态 few‑shot 学习**、**视频+语言的因果推理**、**基于对象的 Video‑QA** | Multi‑task Generative Modeling (MGM)、Inter‑Modality Flow (IMF)、GPLDAN、iReason |
| 对抗鲁棒性与不确定性评估 | 7、33 | **JPEG‑友好量化 + 噪声训练的组合防御**、**Wellington Posterior：从场景角度估计分类不确定性** | 改进量化表、模型集成、数据增强+Dropout/Ensemble/NeRF 等 |
| 生成模型、图像合成与编辑 | 10、12、21、24、26、28、30 | **类‑层级 VAE 细粒度控制**、**非参数结构化 latent DRAW**、**可动画 NeRF**、**Vision Transformer Architecture Search (ViTAS)**、**Zero‑Shot 点云上采样**、**Pyramid Vision Transformer v2**、**单图纹理翻译（SITTA）**| 多潜在空间 VAE、Transformer‑DRAW、Pose‑guided NeRF、循环权重共享、点云自训练、线性复杂度注意力 |
| 数据增强、低资源学习与边缘推理 | 20、31、34、29、23、27 | **热成像的真实‑合成混合增强**、**EARLY OOD 检测**、**半监督 raw‑to‑raw**、**高效文档图‑CNN**、**Label‑CycleGAN**、**StyleTune 移动端多层笔触控制** | 合成‑真实混合、浅层特征距离判别、少量配对+大量无配对、Region‑based GNN、标签条件 CycleGAN、Stroke‑adaptive Feed‑forward 网络 |
| 模型结构创新（Transformer、Sphere‑Manifold 等） | 16、22、24、28、24 | **层级球面流形正则化**、**Transformer 用于非刚性点云配准**、**ViTAS**、**PVT v2** | 球面全连接层+层级层、Transformer‑based 注册、循环权重共享、线性注意力 |
| 机器人导航与场景理解 | 9、18、19、6 | **模块化+显式地图的长期导航**、**相似度驱动的细胞/核检测**、**视频片段‑文本多对多检索**、**问卷视频融合抑郁检测** | 强化学习 + 模块化、SRPN、潜在相关对、层次注意力 RAS |

> **总体趋势**：  
> 1. **实时性 + 大尺度感知**（RSN、Graph‑kernel range image）在自动驾驶中继续占主导。  
> 2. **生成式模型与不确定性**（EBM、NeRF、Wellington Posterior）被用于解释视觉注意力、提升鲁棒性以及提供多样化输出。  
> 3. **全 Transformer 体系**（ViTAS、PVT v2、全 Transformer VLP）已从“局部CNN + Transformer”向纯 Transformer 迁移，推动了视觉特征学习的范式变化。  
> 4. **跨模态/多任务共享生成**（MGM、iReason、GPLDAN）表明视觉‑语言、视觉‑医学等多源信息的统一建模正成为提升各子任务性能的关键。  
> 5. **低资源与边缘推理**（EARLIN、Zero‑Shot 点云、SITTA、Label‑CycleGAN）通过数据增强、半监督或无需外部标注的自训练，缓解了标注成本高、算力受限的实际痛点。  

下面对每一方向进行更细致的论文梳理。

---

## 二、详细工作拆解

### 1. 自动驾驶与大范围 LiDAR 3D 检测
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] RSN** | 首次在 **150 m × 150 m** 区域实现 **>60 fps** 的 LiDAR 3D 检测，**AP** 超越所有已发布模型，位列 Waymo Open Dataset（WOD）leaderboard 首位（APH/LEVEL 1） | ① 通过 **range image → 前景点筛选 → 稀疏卷积** 的两阶段管线；② 2D 卷积在密集 range image 上预测前景点，大幅降低后续稀疏卷积的点数；③ 融合 range‑image 特征提升精度 | Waymo Open Dataset，检测范围 150 m × 150 m，实时运行 |
| **[2] To the Point** | 在 **range image** 上使用 **图卷积核**（Transformer、PointNet、Edge Conv）直接学习 3D 表征，**180 倍** FLOPs 与参数削减，仍超越 PointPillars | ① 2D 卷积网络保留 **像素球坐标** 贯穿全网；② 替换默认卷积核为 **四种图卷积**，捕获局部几何；③ 与摄像头图像进行 **跨模态融合**，进一步提升行人 AP（69.7 % → 75.5 %） | Waymo Open Dataset，行人检测 AP 提升显著，模型极轻量 |

**共性**：均利用 **range image** 这一密集 2D 表示，将稀疏 LiDAR 点投影为规则网格，从而在 **2D 卷积** 中完成粗筛，再用 **稀疏卷积** 或 **图卷积** 完成精细检测，实现 **高效+高精**。  
**差异**：RSN 更侧重 **稀疏卷积** 的计算效率，采用前景点采样；To the Point 则创新 **可替换的图卷积核**，并引入 **跨模态融合**，在参数规模上更具优势。

---

### 2. 生物特征、医学影像与公平/可解释学习
| 论文 | 贡献 | 方法 | 数据/结果 |
|------|------|------|------------|
| **[3] Bayesian Eye Tracking** | 引入 **贝叶斯框架**，在 **c‑BCNN** 中捕捉 **眼部外观 ↔ 关键点** 的概率关系，直接输出 **视线分布** 与 **不确定度**，无需显式关键点检测或专门训练 | 级联‑贝叶斯卷积网络 + 几何眼模型；基于 **贝叶斯推断** 产生视线后验 | 多个公开眼动基准（包括野外场景），在泛化、噪声鲁棒性上显著优于 SOTA |
| **[15] Diabetic Retinopathy Pretraining** | 系统评估 **ImageNet 预训练** 与 **对比学习自监督预训练** 对糖尿病视网膜病变分级的影响，覆盖 **性能、特征统计、可解释性、噪声鲁棒性** | 对比 **监督 vs. 自监督**（SimCLR/MoCo 等）+ ImageNet 初始化 | 发现 ImageNet + 自监督 **显著提升** 小病灶检测、抗噪声能力，提供医学影像预训练的全局视角 |
| **[25] Projection‑wise Disentangling** | 在 **3D 脸部形状** 表征学习中，仅在 **投影方向** 上强制 **偏差独立**，保留几乎全部信息，实现 **公平**（去除多偏差）且 **可解释**（投影采样与重建） | 投影向量学习 + **投影‑wise disentangling** 采样/重建 | 5011 受试者的 3D 脸部数据，达成 **SOTA 公平预测** 与可视化解释 |
| **[32] Ultrasound Vagus Nerve Detection** | 基于 **弱标注 U‑Net** 的分割网络，使用 **极少（20%）训练数据** 即实现 **>90%** 的定位精度，实时运行 | 3D CNN (U‑Net) → 分割 → 后处理追踪 | 两类超声数据集（Vagus 神经），在小样本下优于现有实时检测模型 |
| **[34] Semi‑Supervised Raw‑to‑Raw Mapping** | 通过 **少量配对 + 大量无配对** 图像实现 **sensor raw‑RGB** 颜色映射，摆脱繁琐的校准板采集 | 半监督学习 + 对齐损失；新建 **双手机 raw 数据集** | 在两个智能手机传感器间的颜色映射误差低于传统配对校准与其他域适应方法 |

**共性**：聚焦 **小样本/弱标注** 与 **模型不确定性**，通过贝叶斯推断、投影约束或自监督预训练提升 **泛化** 与 **解释性**，对应医学/生物特征的实际部署需求。  
**亮点**：Bayesian Eye Tracking 将 **不确定度** 直接输出；Projection‑wise 方法在 **公平性** 角度提供新思路；Raw‑to‑Raw 提供了更**实际可操作** 的摄像头颜色迁移方案。

---

### 3. 注意力、显著性与姿态/动作理解
| 论文 | 关键创新 | 方法细节 | 实验亮点 |
|------|----------|----------|----------|
| **[4] Energy‑Based Generative Cooperative Saliency** | 将 **条件 latent variable model (LVM)** 与 **条件 energy‑based model (EBM)** 结合，实现 **先粗后细** 的显著图生成，并能在 **弱监督** 场景下工作 | LVM 生成快速粗图 → EBM 用 **Langevin 动力学** 细化；提出 **cooperative learning while recovering** | 在全监督与弱监督基准上均创 **SOTA**，可生成多样化、合理的显著图 |
| **[5] HAN (Hierarchical Self‑Attention Network)** | 完全基于 **自注意力**（无 CNN/RNN/GCN）的 **层级手势骨架识别**，从 **关节 → 手指 → 手部** 多层抽象 | Joint Self‑Attention 捕获局部指尖特征；Finger Self‑Attention 融合指间信息；Temporal Self‑Attention 捕捉时序 | 在三大手势数据集上实现 **竞争性** 精度，且 **计算量显著降低** |
| **[13] 文本‑Only VQA** | 用 **约百字的自然语言描述** 替代传统视觉特征，直接喂入 **语言‑only Transformer**，验证文字表征足以支撑 VQA 任务 | 将 **图片描述 + 问题** 拼接为 **description‑question 对**；使用数据增强提升多样性 | 在 VQA‑2.0 与 VQA‑CP‑v2 上仅用文本即可达到 **接近视觉特征** 的性能 |
| **[14] Vision‑Language Pre‑training with Fully Transformer Vision Encoder** | 替换 VLP 中的 CNN 为 **全 Transformer 视觉编码器**，专门学习 **视觉关系**；提出 **Inter‑Modality Flow (IMF)** 与 **Masked Feature Regression (MFR)** 促进视觉‑语言交互 | 完全 Transformer 视觉流 → IMF 衡量跨模态信息流；MFR 通过遮挡特征回归强化学习 | 在 Image‑Text Retrieval、VQA、Visual Entailment 等任务上均 **超越** 现有 VLP，IMF 指标显著提升 |

**共性**：四篇工作均围绕 **注意力机制**（自注意力、Transformer、能量模型）提升 **细粒度视觉推理**，并在 **计算效率** 或 **跨模态信息融合** 上做出突破。  
**差异**：HAN 针对 **骨架动作**，强调 **层级结构**；[4] 与 [14] 关注 **生成式/对比式** 注意力，分别面向 **显著性** 与 **跨模态预训练**；[13] 则从 **纯语言** 视角挑战视觉特征的必要性。

---

### 4. 多任务 / 跨模态学习 & 视觉‑
