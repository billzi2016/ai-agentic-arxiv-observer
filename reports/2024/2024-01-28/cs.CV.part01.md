# 2024-01-28 · cs.CV · Part 1/1

> 论文数：27 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑28 cs.CV 研究动态报告  

## 一、整体热点概览  

| 方向 | 代表性论文（序号） | 关键技术 | 主要应用场景 |
|------|-------------------|----------|--------------|
| **医学影像与健康风险评估** | ①、⑧、⑬、⑭、⑯、⑰、⑲、⑳、⑳①、⑳② | PCAT‑radiomics、Whole‑cell分割、Data‑free ZSL、DeepFake‑Lip‑Sync 检测、绘制速度分析、跨模态面部动画、零样本学习、主动学习 | 心血管风险预测、全细胞分割、零样本疾病识别、伪造检测、神经心理评估 |
| **红外/小目标检测** | ④、⑤ | ASCNet（非对称采样校正）、SCTransNet（空间‑通道交叉 Transformer） | 红外条纹噪声去除、小目标检测 |
| **三维姿态、空间感知 & 森林/气象预测** | ⑥、⑧、⑳①、⑳② | 多视图深度相机、PointGroup树冠分割、物理‑条件台风轨迹预测 | 多人3D姿态、树冠检测、台风路径 |
| **扩散生成模型的突破** | ②、⑦、⑪、⑫、⑱、⑲、⑳、⑳③ | B‑rep 结构化扩散、FreeStyle 零优化文本驱动风格迁移、Content‑Preserving Diffusion、Positional‑Query One‑Step Outpainting、Media2Face 跨模态动画、CompAgent LLM‑引导组合生成、Object‑Driven One‑Shot Fine‑Tuning、程序化地形 + 风格迁移 | CAD/B‑rep 自动建模、艺术风格迁移、水平图像外推、3D 面部动画、复合概念图像合成、单图对象注入、游戏/影视地形 |
| **视觉基础模型分析与安全** | ③、⑭、⑮、⑱、⑲、⑳ | 视觉 Transformer 表示等价结构、音视频不同步检测、实时口罩检测、全局‑局部特征融合、注意力网络、主动学习 | 解释性分析、伪造检测、公共安全监控 |
| **语义分割与高效网络** | ⑳⑤、⑳⑥ | SERNet‑Former、Efficient‑ResNet、Attention‑Boosting Gates | 城市道路、实时分割 |
| **其它应用** | ⑩（无监督裂缝检测）、⑮（口罩检测）、⑳⑦（农业机器人） | 对抗图像恢复、YOLO‑based 农业机器人 | 基础设施检测、农业自动化 |

> **总体趋势**：  
> 1. **跨模态 / 多源信息融合** 越来越常见（如视觉‑语音‑文本联合的 Media2Face、Lips‑Sync 检测、PCAT‑CTCS 与 CCTA 对齐）。  
> 2. **扩散模型从图像合成向结构化、几何约束方向渗透**（BrepGen 直接输出 B‑rep，PQDiff 实现一次性大倍率外推）。  
> 3. **医学/安全场景的低成本、无标注或隐私‑友好学习**（Data‑free ZSL、无监督裂缝检测、主动学习在医学影像）。  
> 4. **对大模型内部表征的系统性剖析**（Vision Transformer 等价子空间、对抗噪声的鲁棒性）为后续可解释性与安全防护奠定基础。  

下面分别对每一方向进行详细梳理，确保每篇论文的核心贡献、方法细节、实验设置与创新点都得到完整呈现。  

---

## 二、热点方向细分与代表性工作  

### 2.1 医学影像与健康风险评估  

| 序号 | 论文题目 | 任务 | 方法亮点 | 数据/实验 | 主要结论 |
|------|----------|------|----------|-----------|----------|
| **①** | *Pericoronary adipose tissue feature analysis in CT calcium score images with comparison to coronary CTA* | 从非增强 CT 钙化评分（CTCS）图像中提取 PCAT（冠周脂肪）特征，评估与重大不良心血管事件（MACE）的关联 | - 首创 **axial‑disk** 配准方法，将 CTCS 与配对 CCTA 对齐<br>- 手工 + **radiomic** 特征并用 **logistic regression** 预测 MACE<br>- 与 CCTA 对比验证特征一致性 | 采用配对 CTCS/CCTA 数据集，MACE 组对比，AUC CTCS‑handcrafted = 0.82，CCTA‑handcrafted = 0.79 | 非增强 CTCS 已能获得与 CCTA 相近的风险预测能力，且避免了碘剂的干扰，具备低成本临床转化潜力。 |
| **⑧** | *Cyto R‑CNN and CytoNuke Dataset: Towards reliable whole‑cell segmentation in bright‑field histological images* | 明场组织切片的 **全细胞**（核+细胞质）分割 | - 新建 **Cyto R‑CNN** 网络，融合检测与分割的两阶段结构<br>- 发布 **CytoNuke** 数据集（上千手工标注头颈鳞癌细胞）<br>- 评估 **AP50 / AP75** 与 17 项形态特征的 Kolmogorov‑Smirnov 距离 | 与 QuPath、StarDist、Cellpose 对比，AP50 = 58.65%（最高），AP75 = 11.56%（最高） | 在亮场图像中实现了细胞全貌的高精度分割，为数字病理工作流提供了更可靠的量化依据。 |
| **⑬** | *Data‑Free Generalized Zero‑Shot Learning* | **无数据** 零样本学习（只使用 CLIP 预训练分类器） | - 将 CLIP 基础类的特征视为 **von Mises‑Fisher** 分布，采样**虚拟特征**<br>- **Feature‑Language Prompt Tuning (FLPT)** 对齐虚拟图像特征与文本特征<br>- 在对齐后训练 **conditional generative model** 生成新类别特征 | 在 5 个常用 GZSL 基准和 11 个 Base‑to‑New ZSL 基准上评测，显著领先已有方法 | 证明在无真实图像的前提下仍能实现高质量的零样本分类，为版权/隐私受限场景提供了可行方案。 |
| **⑭** | *Lips Are Lying: Spotting the Temporal Inconsistency between Audio and Visual in Lip‑Syncing DeepFakes* | 检测 **口型伪造**（不改变身份，仅修改嘴形） | - 捕捉 **音‑视频时间不一致**，并建模 **唇部‑头部微小生物关联**<br>- 构建高质量 **AVLips** 数据集（使用最新 Lips 生成器）<br>- 多种变换下鲁棒性实验 | 在 AVLips 上准确率 > 95.3%，真实场景（如 WeChat 视频通话）中 90.2% | 首次专注于 **音视频同步** 的 DeepFake 检测，填补了传统视觉伪造检测的空白。 |
| **⑯** | *Assessment of Autism and ADHD: A Comparative Analysis of Drawing Velocity Profiles and the NEPSY Test* | 利用数字笔迹 **速度曲线** 区分自闭症 vs. ADHD | - 采集手写速度、时长等时序特征<br>- 与传统 **NEPSY‑II** 纸笔测评对比，提出 **观测量表** 进行融合分析 | 小规模实验验证速度特征在区分两类障碍上的潜在价值 | 为数字化、客观化的神经心理评估提供了新思路。 |
| **⑰** | *Prediction of Breast Cancer Recurrence Risk Using a Multi‑Model Approach Integrating Whole Slide Imaging and Clinicopathologic Features* | 预测乳腺癌 **复发风险**（低/高） | - **CNN** 提取 WSIs（Whole‑Slide Images）特征<br>- **Vision Transformer** 进行上下文聚合<br>- **Logistic Regression** 融合临床病理特征<br>- 训练集 993 例，内部测试 198 例，外部测试 418 例 | 内部 AUC = 0.92，外部 AUC = 0.85 | 通过图像‑临床多模态融合，可作为 Oncotype DX 之外的经济可行替代方案。 |
| **⑳** | *A Study of Acquisition Functions for Medical Imaging Deep Active Learning* | **主动学习** 在医学图像（ISIC 2016 皮肤癌）标注预算受限情形下的效用 | - 比较 **BALD、MeanSTD、MaxEntropy** 三种不确定性采样<br>- 分析 **池大小** 对模型性能的影响<br>- 发现所有函数在正样本（癌变）上表现差，提示需考虑类别不平衡 | 实验显示 **BALD** 平均略优，但在正例召回率上仍低于期望 | 为医学图像标注策略提供了实证指引，强调了不平衡问题的进一步研究必要性。 |
| **⑳①** | *Long‑Term Typhoon Trajectory Prediction: A Physics‑Conditioned Approach Without Reanalysis Data* | **台风轨迹预测** （6 h 步长，最长 72 h） | - 使用 **实时 Unified Model (UM)** 预报数据，摆脱 **ERA5** 等再分析依赖<br>- 将物理约束嵌入深度网络（Physics‑Conditioned）<br>- 发布 **PHYSICS TRACK** 数据集（含 ERA5、最佳路径、UM 预报） | 与 SOTA 数据驱动模型、数值天气预报比较，取得更低误差 | 为应急预报提供了更实时、无需后置再分析的解决方案。 |
| **⑳②** | *SegmentAnyTree: A sensor and platform agnostic deep learning model for tree segmentation using laser scanning data* | **激光点云** 中的 **单树冠** 分割（适用于航空、地面、移动激光） | - 基于 **PointGroup** 改进的 3D CNN，双头（语义 + 实例）<br>- 对 **稀疏化点云** 进行实验，发现稀疏化可提升稀疏数据的分割鲁棒性<br>- 在 LAUTx、Wytham、TreeLearn 三大数据集上 **F1** 超过现有方法 | 对 > 50 pts/m² 表现优秀，10 pts/m² 时出现漏检测增多 | 首个真正 **平台无关** 的树冠分割模型，为森林资源监测提供统一技术框架。 |

**综合评述**  
- **低成本/无标注学习** 正在成为主流：① 通过非增强 CTCS 直接提取风险特征；⑬、⑳ 通过虚拟特征或主动学习降低真实标注需求。  
- **跨模态融合**（图像 + 文本/临床）在癌症风险预测（⑰）和台风预测（⑳①）中展示了显著提升。  
- **数据集建设**（CytoNuke、AVLips、PHYSICS TRACK）仍是推动该领域快速迭代的关键。  

---

### 2.2 红外成像与小目标检测  

| 序号 | 论文 | 任务 | 方法要点 | 关键实验 |
|------|------|------|----------|----------|
| **④** | *ASCNet: Asymmetric Sampling Correction Network for Infrared Image Destriping* | 红外图像 **条纹噪声去除** | - **Residual Haar Discrete Wavelet Transform (RHDWT)** 兼顾条纹方向先验与数据驱动特征<br>- **Pixel Shuffle** 作为上采样防止过度先验解码<br>- **Column Non‑uniformity Correction Module (CNCM)** 捕捉长程列关联 | 在合成、真实红外数据及小目标检测任务上均超过 SOTA，视觉/定量均有明显提升 |
| **⑤** | *SCTransNet: Spatial‑channel Cross Transformer Network for Infrared Small Target Detection* | 红外 **小目标检测**（目标与背景相似度高） | - **Spatial‑embedded Single‑head Channel‑cross Attention (SSCA)** 实现空间特征 ↔ 全局通道信息交互<br>- **Complementary Feed‑forward Network (CFN)** 进行多尺度、跨空间‑通道增强<br>- 基于 **U‑shape** 长程跳连 + **SCTB** 跨层特征混合 | 在 NUDT‑SIRST、NUAA‑SIRST、IRSTD‑1k 三大公开数据集上均刷新领先指标 |
| **⑦** | *FreeStyle: Free Lunch for Text‑guided Style Transfer using Diffusion Models* | **文本驱动** 风格迁移（无需额外迭代） | - 将传统 **U‑Net** 替换为 **双流编码器‑单流解码器**<br>- 内容图像与风格文本分别进入两条编码支路，实现 **内容‑风格解耦**<br>- 解码阶段根据文本提示调制特征 | 与需数千次迭代的 SOTA 方法相比，计算量下降数千倍，在 CLIP Aesthetic、CLIP Score 等指标上保持或超越 |
| **⑭** | *Lips Are Lying*（已列入医学） | 同上，提供辅助说明 | - 通过 **音‑视频时间不一致** 检测 → 提升安全检测能力 | - |

**综合评述**  
- 红外领域继续围绕 **噪声抑制 + 小目标** 两大关键难点展开，**全局列关联建模**（CNCM）和 **空间‑通道跨注意力**（SSCA）是最近的技术热点。  
- **文本‑驱动的风格迁移**（FreeStyle）展示了 **扩散模型** 在低算力环境下的实用潜力，暗示未来的 **实时视觉增强** 可能直接从 CLIP／StableDiffusion 等大模型迁移。  

---

### 2.3 三维姿态、空间感知与气象/林业预测  

| 序号 | 论文 | 任务 | 方法创新 | 数据/对比 |
|------|------|------|----------|-----------|
| **⑥** | *Multi‑Person 3D Pose Estimation from Multi‑View Uncalibrated Depth Cameras* | **多视角、未标定深度相机** 下的人体多人体 3D 姿态估计 | - **无需深度姿态回归网络**，仅利用 **3
