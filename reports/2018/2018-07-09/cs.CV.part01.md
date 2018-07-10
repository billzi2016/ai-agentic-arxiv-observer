# 2018-07-09 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑07‑09 计算机视觉（cs.CV）当日研究动态报告  

## 1. 当日热点方向概览  

| 方向 | 核心议题 | 代表论文（序号） |
|------|----------|-------------------|
| **医学影像深度模型的安全性与可靠性** | 对胸部 X‑光、CT、MRI、超声等医学影像分类/分割网络进行对抗攻击分析、鲁棒性增强以及高精度诊断 | 1、2、7、9、10、11、12、13、14、15、16、17、22、23、28、33、34、35 |
| **弱/半监督学习在时空定位与检测中的应用** | 利用仅有视频级标签或图像级标签进行动作检测、目标检测、图像配准等任务 | 5、27、30、31 |
| **对抗样本与模型改进** | 评估与提升模型在对抗扰动下的性能，提出新的对抗攻击或改进网络结构（如 CoordConv） | 1、24、26 |
| **强化学习在视觉任务中的新探索** | 将强化学习用于三维解剖标记、视频摘要、弱监督检测等，提出部分策略或自适应奖励机制 | 2、5、18、24 |
| **注意力机制与多尺度特征融合** | 通过位置注意、通道重校准或全局‑局部注意力提升语义分割、疾病分类、群体情感识别等 | 3、17、32 |
| **生成模型与合成数据** | 基于图像完成、GAN、动态图片等技术生成车辆、场景文字、乳腺影像、点云等，用于数据增强或新任务 | 4、13、33、34 |
| **跨模态对应与多源信息融合** | 稠密语义对应、音视频对应、极化雷达、身体形状‑服装偏好等多模态学习 | 6、19、21、24 |
| **高效网络结构与轻量化设计** | 通过共享预测头、池化金字塔、复数卷积等实现模型压缩或精度提升 | 25、24、28 |
| **特定任务的深度方法创新** | 心脏运动追踪、血糖预测、极化雷达分类、摄影测量几何校正等 | 9、15、10、16 |

> **总体趋势**：  
> 1. **医学影像**仍是最活跃的领域，重点从单纯提升准确率转向**安全性、解释性、自动化标注**以及**跨域/跨模态融合**。  
> 2. **弱监督 / 半监督**方法逐渐成熟，尤其在**视频层级动作检测**与**无像素级标注的配准**上取得突破。  
> 3. **对抗样本研究**从传统图像分类扩展到**序列任务（场景文字）**和**网络结构根本缺陷（卷积的坐标感知缺失）**。  
> 4. **强化学习**不再局限于游戏或机器人控制，进入**医学标记、视频摘要**等高维空间决策任务。  
> 5. **多尺度、注意力与生成模型**继续成为提升视觉系统鲁棒性和数据多样性的关键手段。  

下面对每一方向的代表性工作进行更细致的拆解，兼顾每篇论文的核心贡献、方法特点、实验数据与应用场景。

---

## 2. 代表性工作细分  

### 2.1 医学影像安全与诊断  

| 编号 | 题目 | 贡献要点 | 方法/模型 | 数据集/实验 |
|------|------|----------|-----------|-------------|
| **1** | *Vulnerability Analysis of Chest X‑Ray Image Classification Against Adversarial Attacks* | 首次系统评估两种胸片分类网络在 **梯度/评分/决策** 三类（共 10 种）对抗攻击下的脆弱性；亦探讨 **池化层改造** 对鲁棒性的影响。 | 两个 SOTA 分类网络（未命名）+ 10 种白盒/黑盒攻击（gradient‑based, score‑based, decision‑based） | ChestX‑ray14 公开数据集 |
| **2** | *Partial Policy-based Reinforcement Learning for Anatomical Landmark Localization in 3D Medical Images* | 将 3D 解剖点定位建模为 **Actor‑Critic** 强化学习；提出 **Partial Policy**（每个子空间单独学习）显著降低试验次数。 | 多子 Actor + 独立 Critic → 局部二元决策 + 全局策略重建 | 未披露具体数据集，实验表明收敛速度快于传统 RL |
| **7** | *Multi-Scale Coarse-to-Fine Segmentation for Screening Pancreatic Ductal Adenocarcinoma* | 采用 **多尺度体素分割‑分类** 流程，先粗分割后精细分割，结合后处理过滤误报，实现 94.1% 灵敏度、98.5% 特异度。 | 体积卷积网络（多尺度输入）+ 粗‑细金字塔 + 后处理过滤 | 新收集 439 例腹部 CT（136 例 PDAC） |
| **9** | *Flow Network Tracking for Spatiotemporal and Periodic Point Matching: Applied to Cardiac Motion Analysis* | 将心室点对应建模为 **时空流网络**，强制 **全周期一对一** 匹配并鼓励 **循环运动**，在合成与活体 4D 超声上取得高精度位移/应变估计。 | 图网络节点 = 心肌表面点，边缘 = 时间邻接，加入循环约束 | 8 组合成 + 8 只开放胸犬 4D 超声（带晶体标注） |
| **10** | *Polarimetric Convolutional Network for PolSAR Image Classification* | 提出 **稀疏散射编码** 完整保留极化散射矩阵信息，再结合卷积网络进行分类，显著提升 AIRSAR 与 RADARSAT‑2 数据集的精度。 | 稀疏散射编码 + Polarimetric Convolutional Network | PolSAR 数据（AIR‑SAR、RADARSAT‑2） |
| **11** | *Dynamic Objects Segmentation for Visual Localization in Urban Environments* | 在动态城市场景中自动分割 **动态对象实例**，通过 **半监督** 训练（合成+真实）提升视觉里程计与定位的鲁棒性。 | CNN（合成+真实混合）→ 动态实例掩码 | 自建及公开城市数据集，实验展示对多种动态对象的检出能力 |
| **12** | *External Patch-Based Image Restoration Using Importance Sampling* | 将 **外部非局部均值** 推广为 **自归一重要性抽样** 框架，可灵活处理任意噪声统计；对大规模外部数据集（通用或特定类别）均表现出色。 | MMSE 估计 + 自归一重要性抽样 | 大规模通用与类别特定外部数据集 |
| **13** | *Verisimilar Image Synthesis for Accurate Detection and Recognition of Texts in Scenes* | 三步合成：① 语义位置约束；② 视觉显著性定位；③ 自适应文字外观模型，生成大规模标注场景文字图像，显著提升 5 大公开数据集的检测/识别性能。 | 语义分割标注 + Saliency + Adaptive Text Appearance | 5 大场景文字数据集（如 ICDAR 系列） |
| **14** | *Image Restoration Using Conditional Random Fields and Scale Mixtures of Gaussians* | 将 **CRF** 用于 **内部**（不依赖外部数据）补丁恢复，提出 **尺度混合高斯** 作为新先验，实验显示在去噪、插值/修补任务上超越 GMM 与最新方法。 | CRF（全图后验）+ 多维尺度混合高斯先验 | 多种图像去噪、插值基准 |
| **15** | *Convolutional Recurrent Neural Networks for Glucose Prediction* | 设计 **卷积‑循环网络** 预测 30/60 min 血糖，分别在 UVa/Padova 模拟数据（10 例）和真实患者（10 例）上取得 RMSE≈21‑33 mg/dL，且在 Android 手机端 6 ms 推理。 | CNN + RNN（时序特征） | 10 例模拟 + 10 例真实患者，含血糖、胰岛素、餐量 |
| **16** | *Deriving Neural Network Architectures using Precision Learning: Parallel-to-fan Beam Conversion* | 基于 **精确学习（Precision Learning）** 将已知几何算子固定，只学习少量参数，实现 **平行束 → 扇形束** 重建，优于传统插值，提升图像锐度。 | 解析模型 + 少量可学习参数（网络） | MRI 与 X‑ray 融合的混合成像实验 |
| **17** | *ChestNet: A Deep Neural Network for Classification of Thoracic Diseases on Chest Radiography* | 将 **注意力分支** 引入全卷积网络，自动聚焦病灶区域；在 ChestX‑ray14 官方 patient‑wise 分割上，仅使用原始数据即超越三大 SOTA 方法。 | 主干网络 + 分类分支 + 注意力分支 | ChestX‑ray14 |
| **22** | *Automatic multi-objective based feature selection for classification* | 提出 **MO‑FS**（多目标特征选择）框架，以 **灵敏度 / 特异度** 为双目标，配合 **METC** 自动终止、**SMOLER** 选取 Pareto 解；在低剂量 CT 肺结节与数字乳腺层析的恶性判别上显著提升。 | 多目标进化算法 + 自适应变异 + 证据推理 (SMOLER) | 低剂量 CT 肺结节、数字乳腺层析 |
| **23** | *Exploring Brain-wide Development of Inhibition through Deep Learning* | 开源 **DeNeRD** 系统：① 参考 atlas 配准；② 神经元检测（跨尺寸、跨形态）；③ 神经密度定量；在 P4、P14、P56 三阶段揭示 6 类 GABA 能神经元发育模式。 | 完全卷积网络 + atlas 注册 + 统计分析 | 小鼠发育脑图像（多个时间点） |
| **28** | *Complex Fully Convolutional Neural Networks for MR Image Reconstruction* | 首次在 MRI 重建中直接使用 **复数卷积**、复数 BN 与激活，形成 **$\mathbb{C}$DFNet**，相较实值网络恢复更好解剖细节。 | 复数密集全卷积块（Complex Conv/BN/ReLU） | 采样下采样 MRI 数据 |
| **33** | *High-Resolution Mammogram Synthesis using Progressive GANs* | 使用 **Progressive GAN** 逐层增长的训练方式，成功生成 1280×1024 像素的全视野数字乳腺摄影图像，突破医用图像合成最高分辨率限制。 | Progressive GAN（层级增长） | 公开乳腺影像数据（FFDM） |
| **34** | *High Fidelity Semantic Shape Completion for Point Clouds using Latent Optimization* | 通过 **点云自编码器 + GAN 生成器** 学习潜在空间；对缺失点云先编码再在 **GAN 潜在流形上优化**（保持特征与输出相似），实现大缺口点云的高保真恢复。 | PointNet‑like 自编码 + GAN 潜在流形 + 双目标优化 | 多类对象点云（ShapeNet 等） |
| **35** | *Barqi Breed Sheep Weight Estimation based on Neural Network with Regression* | 提出 **分割 + 神经网络回归** 管线，利用图像估计巴尔奇羊体重，显著降低人工测量工作量。 | 语义分割 + 回归网络 | 现场羊只图像数据 |

> **小结**：医学影像方向从 **安全性评估**（#1）→ **弱监督标记**（#2）→ **高分辨率合成**（#33）等形成闭环；同时多种 **新型网络结构**（复数 CNN、Precision Learning、注意力）被用于提升诊断/重建质量。

---

### 2.2 弱/半监督时空检测与配准  

| 编号 | 题目 | 核心贡献 | 方法要点 | 数据集 |
|------|------|----------|----------|--------|
| **5** | *Step-by-step Erasion, One-by-one Collection: A Weakly Supervised Temporal Action Detector* | 通过 **步骤式擦除** 让一系列分类器不断“发现”新动作片段，最终在测试时把各阶段分类器的检测结果 **逐一收集**；加入 **全连接 CRF** 细化时序定位。 | 分类器+擦除迭代 + 逐步收集 + CRF | THUMOS'14、ActivityNet |
| **27** | *PCL: Proposal Cluster Learning for Weakly Supervised Object Detection* | 首创 **proposal cluster** 概念：同一簇的 proposals 在空间上相邻、指向同一对象；利用 **多流 MIL** 网络实现 **实例分类器的迭代精炼**，显著提升 WSOD 效果。 | MIL 主流 + 多流 instance‑refinement (cluster‑based) | PASCAL VOC、ImageNet Detection、MS‑COCO |
| **30** | *Weakly‑Supervised Convolutional Neural Networks for Multimodal Image Registration* | 利用 **解剖标签**（而非 voxel‑level 对齐）推断 **位移场**，在训练时仅需带标记的配对图像，推理阶段无需任何标签，实现 3‑D 多模态（MRI‑US）实时配准。 | 端到端 CNN → 位移场预测；多种标签兼容 | 前列腺 MRI 与 3D 超声（108 对） |
| **31** | *Beyond Pixels: Image Provenance Analysis Leveraging Metadata* | 采用 **元数据（时间戳、地理标签、相机 ID）** 替代像素相似度，构建 **图像/视频的溯源图**，在数字取证与文化分析两大场景均展示可行性。 | 元数据驱动图构建 + 两类实验（取证、文化） | 两类真实网络数据集（未细化） |

> **趋势**：在缺乏细粒度标注的情况下，研究者倾向于 **利用高层次线索**（视频标签、图像标签、解
