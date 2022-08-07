# 2022-08-06 · cs.CV · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑06 计算机视觉（cs.CV）日度研究动态报告**  
（共 21 篇论文，全文基于作者提供的标题与摘要，未进行任何捏造或推断）

---

## Ⅰ. 当日热点方向概览

| 序号 | 方向 | 涉及论文（标题） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | **多视角 / 多模态融合** | ① Multi‑view deep learning for reliable post‑disaster damage classification ③ Exploring the Effects of Data Augmentation for Drivable Area Segmentation 4 Deep Uncalibrated Photometric Stereo via Inter‑Intra Image Feature Fusion 13 Semiconductor Defect Detection by Hybrid Classical‑Quantum Deep Learning 14 Multiplex‑detection Based Multiple Instance Learning Network for Whole‑Slide Image Classification 21 Improved Pancreatic Tumor Detection by Utilizing Clinically‑Relevant Secondary Features | MV‑CNN、数据增强、特征融合、量子‑经典混合、MIL、U‑Net |
| 2 | **Transformer 在视觉任务中的渗透** | ② IVT: An End‑to‑End Instance‑guided Video Transformer 10 HaloAE: An HaloNet based Local Transformer Auto‑Encoder 15 MonoViT: Self‑Supervised Monocular Depth Estimation with a Vision Transformer 16 Frozen CLIP Models are Efficient Video Learners 20 Transformer‑based Assignment Decision Network for Multiple Object Tracking | Video‑Transformer、HaloNet、ViT、CLIP、Transformer‑Decoder、跨尺度注意力 |
| 3 | **3D 动作 / 人体姿态估计** | ② IVT (3D pose) 5 AFE‑CNN (3D skeleton) 11 Contrastive Positive Mining for Unsupervised 3D Action Representation Learning | 实例引导 token、特征增强、正样本挖掘 |
| 4 | **医学影像分割与诊断** | 7 Analyzing Deep Learning Based Brain Tumor Segmentation with Missing MRI Modalities 21 Improved Pancreatic Tumor Detection 4 Deep Uncalibrated Photometric Stereo (光照‑法） 10 HaloAE (异常检测) | 缺失模态、U‑Net、光照·法、局部自注意力 |
| 5 | **自监督 / 无监督学习** | 3 数据增强对可驾区分割的影响 10 HaloAE 15 MonoViT 16 Frozen CLIP 11 CPM  | 数据增强、对比学习、无标签特征学习 |
| 6 | **分布外（OOD）泛化与不变性学习** | 6 Class Is Invariant to Context and Vice Versa | 对比损失、上下文‑类不变性 |
| 7 | **深度伪造（DeepFake）与行为特征** | 18 Study of detecting behavioral signatures within DeepFake videos | 行为签名、跨说话人/跨语句对比 |
| 8 | **视频记忆 / 可记性分析** | 9 Analysing the Memorability of a Procedural Crime‑Drama TV Series, CSI | Vision‑Transformer → 视频记忆预测 |
| 9 | **情感计算（Affective Computing）** | 12 Multi‑Task Transformer with uncertainty modelling for Face Based Affective Computing | 多任务、Uncertainty‑Weighted Loss |
|10| **强化记忆单元（RMU）** | 8 Learning Human Cognitive Appraisal Through Reinforcement Memory Unit | 强化记忆、情感评估 |

> **总体趋势**  
> 1. **Transformer 已成为跨任务的“全能骨干”。** 无论是视频姿态、深度估计、异常检测还是多目标跟踪，作者们均借助自注意力机制提升全局建模能力。  
> 2. **多视角/多模态信息的融合被广泛用于提升鲁棒性。** 灾后建筑评估、半导体缺陷、医学分割等场景均展示了“把不同视角/模态喂进同一网络”可以显著改善细粒度识别。  
> 3. **自监督与对比学习正驱动低标注/无标注任务。** 通过数据增强、正样本挖掘或冻结大模型（如 CLIP）实现高效学习。  
> 4. **对 OOD 与上下文不变性的关注升温。** 论文 6 从理论层面指出“类别不随上下文变化，反之亦然”，提供了新的无标签上下文估计思路。  
> 5. **跨学科融合（量子‑经典、认知心理学）逐步进入 CV 前沿。** 半导体缺陷检测使用量子电路，RMU 融合认知强化记忆，实现更贴近人类感受的评估。  

---

## Ⅱ. 代表性工作细分

### 1. 多视角／多模态视觉感知

| 论文 | 任务场景 | 方法核心 | 数据集 / 实验 | 关键结论 |
|------|----------|----------|---------------|----------|
| **① Multi‑view deep learning for reliable post‑disaster damage classification** | 将建筑在飓风 Harvey 之后的损毁程度进行自动分级（符合标准损伤尺度） | **MV‑CNN**：多视角卷积网络，输入地面视图 + 航拍/卫星视图，空间 3D 上下文帮助判别细粒度损伤 | 采用实地勘察后标注的 **reconnaissance visual dataset**（配有地理标签） | 在该数据集上实现“相当不错的准确率”，验证多视角信息对灾后评估的可靠性提升 |
| **③ Exploring the Effects of Data Augmentation for Drivable Area Segmentation** | 实时航路可行区分割（自动驾驶感知） | 系统性评估 **多种数据增强**（颜色抖动、几何变换、噪声等）对 **Cityscapes** 数据集上 SOTA 模型的影响 | 在 **Cityscapes** 上实验，保持模型结构不变 | 仅靠增强即可显著提升分割鲁棒性和准确率，且不增加推理时间或模型复杂度 |
| **4 Deep Uncalibrated Photometric Stereo via Inter‑Intra Image Feature Fusion** | 在未知光照条件下恢复材质表面的法向量（光度立体） | **Inter‑Intra Image Feature Fusion**：在每张图像特征抽取阶段注入跨图像（inter‑image）表示，引导法向估计，特别改善暗材质 | 合成数据 + 实际拍摄的多光照图像 | 在合成与真实数据上均显著超过最先进方法，验证跨图像特征融合的有效性 |
| **13 Semiconductor Defect Detection by Hybrid Classical‑Quantum Deep Learning** | 半导体制造缺陷检测（缺陷图、热点定位等） | **Hybrid Classical‑Quantum architecture**：在近端量子处理器上运行可调参数的量子电路，配合经典深度网络实现 **DLDR**（defect‑learning‑defect‑review）任务 | 实验涵盖 **wafer defect map classification、defect pattern classification、hotspot detection**，评估不同量子电路的可表达性与纠缠能力 | 展示了量子电路在特定视觉子任务上的潜在优势，为量子‑深度学习在工业检测中的路线图提供参考 |
| **14 Multiplex‑detection Based Multiple Instance Learning Network for Whole‑Slide Image Classification** | 病理全切片图像（WSI）诊断 | **MDMIL**：内部查询生成模块 (IQGM) + 多路检测模块 (MDM) + 记忆式对比损失。通过内部查询 (IQ) 与可训练的变异查询 (VQ) 建模实例间关联，实现对异质肿瘤的鲁棒分类 | 三个公开病理数据集：**CAMELYON16、TCGA‑NSCLC、TCGA‑RCC** | 在准确率和 AUC 上均超过现有 SOTA，证明多实例学习在 WSI 上的有效性 |
| **21 Improved Pancreatic Tumor Detection by Utilizing Clinically‑Relevant Secondary Features** | 胰腺癌（PDAC）检测与定位（CT） | 基于 **U‑Net‑like Deep CNN**，输入 **CT 原始切片 + 3 个二级结构特征**（胰管、胆管、胰腺轮廓）以体现放射科医生的经验 | 自建数据集：99 例 PDAC，97 例对照 | 达到 **99% 灵敏度** 与 **99% 特异度**，比前沿方法提升 5% 灵敏度，并且推理更快，突显临床二级特征的价值 |

#### 综述与差异化亮点
- **信息来源多样化**：①、4、13、14、21 均通过 **“多视角 / 多模态 / 多实例”** 增强模型对细粒度或稀有目标的辨识能力；但实现方式差异显著——① 采用 **多视角卷积并行**，4 引入 **跨图像特征融合**，13 采用 **量子电路** 处理特定子任务，14 用 **MIL + 记忆对比**，21 则把 **临床经验特征** 融入 U‑Net。
- **数据与标注成本**：③ 通过 **数据增强** 在不改变模型规模的前提下提升性能，提供了低成本提升方案；而 13、14、21 需要 **专门标注**（如专家标记的缺陷图、二级结构分割），体现了不同任务对标注资源的需求差异。

---

### 2. Transformer 及自注意力模型的广泛渗透

| 论文 | 应用任务 | Transformer 关键设计 | 实验与效果 |
|------|----------|------------------------|------------|
| **② IVT: An End‑to‑End Instance‑guided Video Transformer** | 视频 3D 人体姿态估计（从原始视频直接预测 3D 关节点） | 将视频帧转化为 **实例引导 token**（包含关节点偏置信息），通过 **跨尺度实例引导注意力** 学习时空深度特征 | 在 **三个主流 3D 姿态基准**（如 Human3.6M、MPI‑INF 等）上实现 **SOTA** |
| **10 HaloAE: An HaloNet based Local Transformer Auto‑Encoder** | 无监督异常检测与定位（MVTec） | **HaloNet**：局部 2D 块式自注意力（降低全局注意力计算量），结合卷积层形成 **Hybrid Auto‑Encoder**，一次性完成检测 + 分割 | 在 **MVTec** 数据集上取得竞争性结果，验证局部自注意力在异常分割中的有效性 |
| **15 MonoViT: Self‑Supervised Monocular Depth Estimation with a Vision Transformer** | 单目深度估计（自监督） | **ViT + CNN 混合**：卷积对局部特征建模，Transformer 块提供全局推理；采用自监督视差损失 | 在 **KITTI** 上实现 **SOTA**，并在 **Make3D、DrivingStereo** 上展现出色的迁移能力 |
| **16 Frozen CLIP Models are Efficient Video Learners** | 视频识别（高效、低资源） | **冻结 CLIP 图像编码器**，使用轻量 **Transformer Decoder** 与 **查询 token** 收集帧级特征；加入 **局部时间模块** 捕获短时动态 | 在多个视频识别基准上取得与全端训练相当的表现，且训练成本大幅降低 |
| **20 Transformer‑based Assignment Decision Network for Multiple Object Tracking** | 多目标跟踪（基于检测的关联） | **TADN**：Transformer 直接输出检测‑轨迹配对，无需每帧求解优化问题；设计 **端到端训练策略** | 在 **MOT17、MOT20、UA‑DETRAC** 上取得稳健的在线跟踪成绩，尽管结构相对简洁（未加入遮挡处理/重识别） |
| **12 Multi‑Task Transformer with uncertainty modelling for Face Based Affective Computing** | 脸部情感识别（Valence‑Arousal、AU、基本情绪） | **任务令牌 (task‑wise token)** 共享 Transformer 主干；采用 **不确定性加权 loss** 适配不同标注噪声 | 在 **ABAW3/ABAW4** 多任务基准上实现联合学习，提升跨任务一致性 |

#### 综述
- **全局建模优势**：ViT 与局部卷积的混合（15）或局部块自注意力（10）解决了传统 CNN 受限感受野的问题，提升了细粒度异常定位或深度细节恢复。
- **效率驱动**：16 与 20 通过 **冻结大模型 / 直接输出** 避免了传统的帧级优化或大规模微调，展示了 **高效视频学习** 的新路径。
- **任务专属性**：12 引入 **任务令牌** 与 **不确定性加权**，针对情感计算中多标签、不同噪声水平的挑战，提供了统一的 Transformer 框架。

---

### 3. 3D 动作/姿态估计与表示学习

| 论文 | 目标 | 创新点 | 数据集 / 成效 |
|------|------|--------|----------------|
| **② IVT**（已在 2 中出现） | 视频 3D 人体姿态 | 实例引导 token + 跨尺度注意力 | 多基准 SOTA |
| **5 AFE‑CNN** | 3D 骨架动作识别 | **Action Feature Enhancement**（从关键关节、骨骼向量、关键帧、时间维度四方面增强特征）+ **轻量 CNN**，提升对摄像头视角与体型变化的鲁棒性 | 在 **NTU RGB+D、NTU RGB+D‑120、UTKinect‑Action3D** 上实现显著性能提升 |
| **11 Contrastive Positive Mining (CPM)** | 无监督 3D 动作特征学习（骨架） | 在对比学习框架中 **挖掘非自身正样本**（queue‑based），并通过 **正样本增强** 提升潜在空间对 intra / inter 类变化的鲁棒性 | 在 **NTU** 与 **PKU‑MMD** 上超过现有无监督方法 |

#### 综述
- **从“单一视角”转向“多实例/多尺度”**：IVT 通过实例 token 捕获每个人的结构信息；AFE‑CNN 通过多视角特征增强降低视角/体形敏感性；CPM 通过正样本挖掘拓宽对比学习的正负定义，突破传统“自‑正样本”限制。
- **轻量化趋势**：AFE‑CNN 强调 **轻量 CNN**，在保持高精度的同时降低计算负担，符合移动端或实时系统需求。

---

### 4. 医学影像分割 / 诊断（缺失模态、异常检测、肿瘤检测）

| 论文 | 病例 / 任务 | 方法要点 | 结果亮点 |
|------|--------------|----------|----------
