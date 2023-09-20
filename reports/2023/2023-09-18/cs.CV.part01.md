# 2023-09-18 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑18 cs.CV 当日研究动态报告  

> **报告撰写原则**  
> - 完全依据摘要内容，严禁捏造或推断。  
> - 所有专有名词、模型、数据集、方法均保留原英文写法。  
> - 对每篇论文提供核心贡献、关键技术、实验任务/数据集以及亮点。  
> - 同一研究方向先给出共性概述，再逐篇指出差异与创新。  
> - 结构化呈现：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  
> - 兼顾科研深度与科普性，帮助非专业读者快速把握要点。  

---

## Ⅰ. 今日热点概览  

| 热点方向 | 涉及论文（编号） | 关键关键词 |
|----------|----------------|------------|
| **医学影像 & 早期病灶检测** | 1, 11, 25, 38, 49 | MIL、saliency‑attention、分布式不确定性、旋转等变、领域泛化、数据冗余 |
| **高光谱 / 遥感 & 大规模标注削减** | 2, 3, 18, 20, 34, 35, 36, 37, 45, 58, 66 | Transformer‑factorization、Self‑supervised、Footpath、Panorama‑MixSwap、建筑向量化、频域特征、合成数据预训练 |
| **多模态大模型 & 开放词汇** | 6, 14, 24, 31, 41, 44, 57, 58, 63, 64, 67, 70 | Diffusion‑progressive、Audio‑Queried Transformer、视觉‑语言对齐、视频‑文本检索、LLM‑驱动、事件‑帧融合 |
| **自监督、对比学习与知识蒸馏** | 2, 8, 14, 21, 23, 26, 32, 33, 45, 46, 51, 55 | MVC‑Survey、跨域对比、Grad‑Approx、SV‑Mix、H‑GKD、梯度引导填充、频域学习、生成式蒸馏 |
| **3D 场景理解 & 占用预测** | 15, 16, 28, 30, 42, 44, 51, 56, 57 | 2D‑渲染监督、代码生成布局、跨模态骨架、Evidential不确定性、几何保持深度、雷达点云跟踪、事件‑视觉里程计 |
| **对抗鲁棒性 & 伪造检测** | 5, 9, 10, 21, 36, 45, 71 | Gradient‑Approx、物理遮罩攻击、视频拼接定位、增量深度伪造学习、频域伪造检测、噪声标签处理 |
| **自动驾驶 & 航天导航** | 27, 50, 57, 66, 70 | 视觉‑导航、真实‑世界世界模型、事件‑帧VO、合成轨迹预训练、Logo 检索 |
| **数据集/基准 & 评估方法** | 20, 47, 49, 62, 69 | NOMAD、后验验证框架、冗余样本剔除、轻量化长尾学习、形式化检索 |

---

## Ⅱ. 细分方向详细报告  

### 1️⃣ 医学影像与早期病灶检测  

#### 共性概述  
- **核心难点**：病灶体积极小（<1% WSI）、数据标注成本高、跨中心分布差异大、模型需提供可解释性。  
- **技术趋势**：在不依赖细粒度标注的前提下，引入 **跨注意力（cross‑attention）**、**负样本表征学习**、**分布式不确定性估计**、**旋转等变** 与 **域不变特征**，以及 **数据冗余剔除** 来提升鲁棒性和泛化。  

| 编号 | 论文题目 | 关键技术 | 任务/数据集 | 主要贡献 | 实验亮点 |
|------|----------|----------|------------|----------|----------|
| 1 | **Cross‑attention‑based saliency inference for predicting cancer metastasis on whole slide images** | **CASiiMIL**：基于 saliency‑informed attention 的 MIL；**负样本表征学习** | 乳腺癌淋巴结微转移检测（两个公开 WSI 数据集） | 第一次在 MIL 中通过跨注意力引入显著性权重，实现对 <1% 微小肿瘤的高灵敏检测；无需任何局部标注 | 超越所有 SOTA MIL，跨中心（不同医院）泛化显著，解释性来自显著性注意权重 |
| 11 | **Distributional Estimation of Data Uncertainty for Surveillance Face Anti‑spoofing** | **DisE**：从点估计转为 **分布式估计**（均值 + 方差） | 低分辨率监控场景，SuHiFiMask 大规模 FAS 数据集 | 在训练时显式建模特征不确定性，提升对噪声样本的鲁棒性 | 在 ACER 与 AUC 上与最优模型持平，展示了不确定性对 FAS 的价值 |
| 25 | **RIDE: Self‑Supervised Learning of Rotation‑Equivariant Keypoint Detection and Invariant Description for Endoscopy** | **组卷积 + 自监督**；隐式 **旋转等变** 结构 | 内镜视频关键点检测与相对姿态估计（SuPeR、SCARED） | 在缺乏“正上方”参考的内镜环境中实现 **旋转等变检测** 与 **不变描述**，并保持学习优势 | 在匹配、姿态估计上刷新 SOTA，展示大幅旋转鲁棒性 |
| 38 | **DGM‑DR: Domain Generalization with Mutual Information Regularized Diabetic Retinopathy Classification** | **MI‑正则** + 大预训练模型 | 糖尿病视网膜病变（DR）跨中心分类 | 通过 **互信息最大化** 让特征保持与标签的高关联，提升跨域稳健性 | 在公开 DR 数据集上提升 5.25% 平均准确率，显著降低方差 |
| 49 | **Semantically Redundant Training Data Removal and Deep Model Classification Performance: A Study with Chest X‑rays** | **熵‑评分** 过滤语义冗余 | NIH Chest X‑ray（8 类） | 通过信息论手段删除高度相似样本，提高训练效率并提升外部测试 Recall | 只用约 70% 数据即可超越使用全部数据的基线（Recall ↑ ~7%） |
| 60 | **Universal Photorealistic Style Transfer** | **轻量 StyleNet + 实例自适应优化** | 高分辨率图像/视频 | 首个 **无需预训练、支持视频** 的全局光照保真风格迁移 | 在保持内容结构的前提下实现 2–3 倍显存节省，适用于实用部署 |

#### 代表性工作  
- **CASiiMIL**（编号 1）展示了 **cross‑attention** 在 MIL 中的全新用法，解决了极度不平衡的微小病灶检测问题。  
- **DisE**（编号 11）把 **不确定性** 直接嵌入 FAS 的特征学习中，提供了对低质量监控图像的稳健防伪。  

#### 价值趋势  
- **跨注意力 + 负样本学习** 将成为处理极度不平衡医学任务的标准套路。  
- **分布式不确定性** 与 **自监督旋转等变** 预计在手术导航、内镜分析等对姿态鲁棒性要求高的场景大放异彩。  

---

### 2️⃣ 高光谱 / 遥感图像分析  

#### 共性概述  
- **关键挑战**：光谱‑空间信息利用不均衡、标注稀缺、跨地区/跨传感器泛化。  
- **技术趋势**：**Factorized Transformer**（光谱‑空间分离）、**Self‑supervised Masked Modeling**、**大规模合成数据**、**结构化代码生成布局**、**多尺度数据增强**（如 Panorama‑MixSwap）以及 **2D‑渲染监督** 替代 3D 标注。  

| 编号 | 论文题目 | 关键技术 | 任务/数据集 | 主要贡献 | 实验亮点 |
|------|----------|----------|------------|----------|----------|
| 2 | **FactoFormer: Factorized Hyperspectral Transformers with Self‑Supervised Pretraining** | **光谱‑空间 factorization** + **两段 Masked Pretraining** | 6 大公开 HSI 分类数据集 | 第一次在 Transformer 中 **同步学习光谱与空间依赖**；自监督预训练提升小数据场景 | 在全部 6 数据集上取得 SOTA |
| 3 | **Scalable Label‑efficient Footpath Network Generation Using Remote Sensing Data and Self‑supervised Learning** | **自监督特征学习 → U‑Net 编码器** + **少标注** | 城市步道遥感影像（无公开数据） | 从自监督预训练到足迹分割 → 自动生成 GIS 多边形网络 | 与手动 GIS 层 > 90% IoU，成本显著降低 |
| 18 | **PanoMixSwap Panorama Mixing via Structural Swapping for Indoor Scene Understanding** | **结构化全景混合**（背景 / 前景 / 布局） | 室内 360° 图像 | 通过 **三元组合** 实现 **立方级** 数据增广；提升语义分割与布局估计 | 双任务指标均提升 ~2–3% |
| 20 | **NOMAD: A Natural, Occluded, Multi‑scale Aerial Dataset, for Emergency Response Scenarios** | **新数据集**（5 距离、10 可视度） | Aerial 人体检测（小样本、遮挡） | 首个专注 **遮挡** 与 **多尺度** 的应急响应航拍数据集 | 为跨视角、遮挡检测提供统一基准 |
| 34 | **Designing a Hybrid Neural System to Learn Real‑world Crack Segmentation from Fractal‑based Simulation** | **分形模拟 + 点‑互信息 + Adaptive Instance Norm** | 合成裂缝 + 实际混凝土图像 | 通过 **模拟→真实桥接** 显著提升 OOD 泛化 | 在真实混凝土数据集上 F1 ↑ 12% |
| 35 | **HiT: Building Mapping with Hierarchical Transformers** | **两阶段检测 + 多头变压器多序列顶点** | CrowdAI、Inria 建筑遥感数据 | **端到端** 直接输出矢量多边形，省去后处理 | 在实例分割及多边形度量上刷新 SOTA |
| 36 | **UFAFormer: Unified Frequency‑Assisted Transformer for Detecting and Grounding Multi‑Modal Manipulation** | **离散小波分解 +
