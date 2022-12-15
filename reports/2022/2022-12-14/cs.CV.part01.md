# 2022-12-14 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑12‑14  cs.CV  研究动态报告  

**数据来源**：本日 arXiv cs.CV 分类共收录 53 篇论文（标题 + 摘要）。本报告严格依据摘要内容撰写，所有模型、数据集、方法名均保留英文原词，不作臆断或补充。  

---  

## Ⅰ 热点研究方向概览  

| 序号 | 热点主题 | 涉及论文（标题） | 关键技术/数据集 |
|------|----------|------------------|----------------|
| 1 | **生物特征防伪与鲁棒认证** | ① A Novel Active Solution for Two‑Dimensional Face Presentation Attack Detection；⑤ Understanding Zero‑Shot Adversarial Robustness for Large‑Scale Models；21 Uncertain Facial Expression Recognition via Multi‑task Assisted Correction；33 Child PalmID: Contactless Palmprint Recognition | 2‑D PA（Presentation Attack）数据集、CLIP、AU graph、PalmMobile SDK |
| 2 | **跨域/零样本视觉任务** | 2 EgoLoc；4 Cross‑Domain Video Anomaly Detection without Target Domain Adaptation；5 Understanding Zero‑Shot Adversarial Robustness；19 Domain Generalization by Learning and Removing Domain‑specific Features；32 One‑Shot Domain Adaptive and Generalizable Semantic Segmentation；34 Trust, but Verify (HD Map Change Detection) | Ego4D‑VQ3D、zxvad、CLIP、LRDG、OSUDA/OSDG、TbV 数据集 |
| 3 | **多模态与视觉常识** | 3 Find Someone Who: Visual Commonsense Understanding in Human‑Centric Grounding；7 Multi‑Modal Domain Fusion for Multi‑modal Aerial View Object Classification；17 NLIP: Noise‑robust Language‑Image Pre‑training；30 ContraFeat：Contrasting Deep Features for Semantic Discovery | HumanCog、PBVS MAVOC、CLIP‑style、StyleGAN、FFHQ |
| 4 | **高效/轻量化模型** | 9 Shared Coupling‑bridge for Weakly Supervised Local Feature Learning；10 PD‑Quant；14 Deep Negative Correlation Classification；23 Establishing a stronger baseline for lightweight contrastive models；24 Event‑based YOLO Object Detection；50 RTMDet；52 ExReg | SCFeat、ResNet‑18、MobileNet‑V3‑Large、EfficientNet‑B0、YOLOv5、RTMDet、RTX 3090 |
| 5 | **复杂数据（SAR、InSAR、LiDAR、事件相机）处理** | 6 Object Delineation in Satellite Images；16 FC2MFN for Building Segmentation of InSAR images；22 Fully complex‑valued deep learning model for visual perception；26 MAELi: Masked Autoencoder for Large‑Scale LiDAR Point Clouds；38 Fast Geometric Regularizer for Event Collapse；39 Bi‑Noising Diffusion | Sentinel‑2、InSAR、LiDAR、Event Camera、Mixture of Experts |
| 6 | **3D 重建、姿态与数字孪生** | 8 3D Neuron Morphology Analysis；12 VINet: Cooperative Perception for 3D Object Detection；18 Interactive Sketching of Mannequin Poses；28 HOOD: Hierarchical Graphs for Clothing Dynamics；29 PhoMoH；41 3DHumanGAN；42 NoPe‑NeRF；43 BKinD‑3D；44 Self‑Supervised Geometry‑Aware Encoder for 3D GAN Inversion；46 ECON；49 IMos | 3D‑point clouds、Cooperative Perception、NeRF、Graph Neural Networks |
| 7 | **生成、压缩与超分辨** | 15 Cross‑Modal Similarity‑Based Curriculum Learning for Image Captioning（辅以生成评价）；37 Mitigating Artifacts in Real‑World Video Super‑Resolution；39 Bi‑Noising Diffusion；40 Image Compression with Product Quantized Masked Image Modeling；45 Towards Smooth Video Composition | COCO、Flickr30k、Real‑BasicVSR、HiFiC、B‑Spline |
| 8 | **行业落地与系统化平台** | 20 AI‑driven Digital Twin of a Modern House; 34 Trust, but Verify (HD Map Change Detection); 51 THMA: Tencent HD Map AI System; 48 Plastic Contaminant Detection in Aerial Imagery of Cotton Fields; 35 Mathematical Model of Printing‑Imaging Channel for CDP; 33 Child PalmID | VR、AR、UAV、AR AV2、PalmMobile SDK、CDP |

> **总体趋势**：2022 年12 月的 CV 研究呈现“多模态+跨域+轻量化+可解释/鲁棒” 四大关键词交叉融合的格局。尤其是跨域零样本学习、复杂传感数据（SAR、事件、LiDAR）以及 3D‑GAN/NeRF 系列的高效实现，均在学术与产业之间形成了快速的技术迁移。

---  

## Ⅱ 代表性工作细分（按主题组织）

### 1️⃣ 生物特征防伪与鲁棒认证  

| 编号 | 论文 | 任务与创新点 | 数据/评估 |
|------|------|--------------|-----------|
| 1 | **A Novel Active Solution for Two‑Dimensional Face Presentation Attack Detection** | 提出 **无需训练数据、CPU 轻量、对低质量图像鲁棒** 的主动式防伪方案。通过实时活体交互（如轻微眨眼）实现 2‑D PA 检测，克服传统方法对大规模标注数据的依赖。 | 综合比较了现有 PA 方法在 **attack type、评估指标、准确率、数据集**（如 REPLAY‑ATTACK、CASIA‑FASD）上的表现；在多年龄段用户实验中验证了友好性与强鲁棒性。 |
| 5 | **Understanding Zero‑Shot Adversarial Robustness for Large‑Scale Models** | 研究 **CLIP** 零样本鲁棒性，提出 **text‑guided contrastive adversarial training loss**，并分别在 **模型微调 (finetuning)** 与 **视觉提示调优 (visual prompt tuning)** 两种适配方式上验证。 | 在 ImageNet 与 15 个零样本数据集上提升 **31 %**（分类）和 **15 %**（零样本）的大幅鲁棒性提升。 |
| 21 | **Uncertain Facial Expression Recognition via Multi‑task Assisted Correction (MTAC)** | 融合 **置信度估计、加权正则化、动作单元 (AU) 检测、情感维度 (valence‑arousal) 估计** 三个子任务，针对标注噪声与情感不确定性进行 **样本级重加权** 与 **自动重新标记**。 | 在 RAF‑DB、AffectNet、AffWild2 上显著超越基线，尤其在合成与真实不确定样本上提升稳健性。 |
| 33 | **Child PalmID: Contactless Palmprint Recognition** | 首次在 **1‑5 岁儿童** 进行 **无接触掌纹识别** 的系统评估，建立 1000 张手掌图像（500 名儿童）数据库，报告 **90.85 % @ FAR = 0.01 %** 的认证率。 | 使用 **PalmMobile SDK (Armatura)**，实现闭集 Rank‑1 99 %以及开放集 FPIR = 0.01 % @ FNIR = 0.3。 |

**共性**：均聚焦 **降低对大规模标注数据的依赖**（主动交互、对抗训练、任务辅助、轻量模型），并兼顾 **跨场景鲁棒性**（跨年龄、跨设备、跨噪声），为金融、医疗、教育等高安全需求的生物认证提供了更易部署的技术路径。

### 2️⃣ 跨域 / 零样本视觉任务  

| 编号 | 论文 | 关键方法与贡献 | 主要数据集 |
|------|------|----------------|------------|
| 2 | **EgoLoc: Revisiting 3D Object Localization from Egocentric Videos with Visual Queries** | 将 **多视角几何** 与 **2D 检索置信度** 融合，提升相机姿态估计数量，进而 **3D 多视图位移聚合**；实现 **VQ3D** 成功率 **87.12 %**，刷新 SOTA。 | Ego4D‑Episodic Memory Benchmark（VQ3D、VQ2D 任务） |
| 4 | **Cross‑Domain Video Anomaly Detection without Target Domain Adaptation (zxvad)** | 引入 **未训练卷积网络** 生成伪异常（foreign objects），并通过 **相对 Normalcy Classifier** 学习 normal‑vs‑pseudo‑abnormal 特征，实现 **Zero‑shot** 跨域 VAD。 | 常用 VAD 数据集（如 ShanghaiTech、UCSD Ped） |
| 19 | **Domain Generalization by Learning and Removing Domain‑specific Features (LRDG)** | 采用 **域分类器 + 编码‑解码器** 把输入映射到去除域特征的空间，再用 **域不变分类器** 完成识别。 | 多源领域图像分类基准（如 PACS、Office‑Home） |
| 32 | **One‑Shot Domain Adaptive and Generalizable Semantic Segmentation with Class‑Aware Cross‑Domain Transformers** | 只利用 **单张真实图像** 生成伪目标域（风格迁移），再通过 **类感知跨域 Transformer + 中间域随机化** 学习域不变特征；在 GTA→Cityscapes、SYNTHIA→Cityscapes 等任务上提升 **10‑16 mIoU**。 | GTA、SYNTHIA、Foggy Cityscapes |
| 34 | **Trust, but Verify: Cross‑Modality Fusion for HD Map Change Detection** | 构建 **TbV** 数据集（7.8 M 张图像、6 城市），提供 **鸟瞰视角 & 车载视角** 双模态检测框架；利用 **合成地图变更** 进行训练，验证在真实地图变更上的迁移能力。 | TbV 数据集（公开） |
| 5 (另) | **Understanding Zero‑Shot Adversarial Robustness** | 同上，兼具 **零样本** 与 **对抗鲁棒** 两大跨域需求。 | CLIP、ImageNet、15 零样本数据集 |

**共性**：**降低目标域样本需求**（Zero‑shot、One‑Shot、无需目标训练），通过 **伪异常 / 伪目标** 或 **跨模态特征对齐** 来实现 **域不变学习**；同时强调 **效率**（如 zxvad 少参数、低能耗）与 **实用性**（VINet、EgoLoc 为真实系统提供 API）。

### 3️⃣ 多模态学习与视觉常识  

| 编号 | 论文 | 任务与创新 | 亮点 |
|------|------|-----------|------|
| 3 | **Find Someone Who: Visual Commonsense Understanding in Human‑Centric Grounding** | 新任务 **Human‑centric Commonsense Grounding**，要求模型依据“之前发生的事、精神/物理状态、意图”等描述定位人物。 | 提出 **HumanCog** 数据集（130 k 条描述、67 k 张图像），并实现 **上下文‑对象感知** 基线，显著超越传统预训练模型。 |
| 7 | **Multi‑Modal Domain Fusion for Multi‑modal Aerial View Object Classification** | 将 **SAR（合成孔径雷达）** 与 **EO（光学）** 融合，通过 **Multi‑Modal Domain Fusion (MDF) 网络** 学习 **域不变特征**，在 PBVS MAVOC 挑战赛上分别取得 **Top‑10 (25.3 %)** 与 **Top‑5 (34.26 %)** 成绩。 |
| 17 | **NLIP: Noise‑robust Language‑Image Pre‑training** | 两阶段噪声处理：① **噪声自适应正则化**（基于 Transformer 记忆效应估计噪声概率），② **噪声补全**（概念‑条件跨模态解码器生成语义一致的合成描述）。 | 在仅 26 M 图文对的情况下，超越 CLIP、FILIP、BLIP 在 12 个零样本分类、MSCOCO 生成、检索任务的表现。 |
| 30 | **ContraFeat: Contrasting Deep Features for Semantic Discovery** | 使用 **attention‑equipped navigator + deep‑feature contrastive loss** 自动挑选 **StyleGAN** 的中间潜层，提取 **二元/原型** 对比语义；提出 **两套评价指标** 量化语义发现效果。 | 在 FFHQ 上实现 **SOTA** 语义发现，无需手动层选。 |
| 15 | **Cross‑Modal Similarity‑Based Curriculum Learning for Image Captioning** | 通过 **预训练视觉‑语言模型** 计算 **跨模态相似度** 作为难度度量，进行 **Curriculum Learning**；不需手工启发式或额外训练成本。 | 在 COCO、Flickr30k 上显著提升指标，尤其在“困难样本”和“未见数据”上表现更佳。 |

**共性**：均围绕 **跨模态对齐**、**噪声/常识融入** 与 **任务自适应难度度量** 进行方法创新，展示了 **大规模预训练模型 + 任务定制层** 的强大适配能力。  

### 4️⃣ 高效/轻量化模型（硬件友好）  

| 编号 | 论文 | 核心技术 | 效果 |
|------|------|----------|------|
| 9 | **Shared Coupling‑bridge for Weakly Supervised Local Feature Learning (SCFeat)** | 四项轻量改进：F2R‑Backbone、共享耦合‑桥归一化、峰值检测、基于基础矩阵误差的奖励；使用 **相机姿态监督**；在图像匹配、视觉
