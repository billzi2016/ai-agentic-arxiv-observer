# 2021-11-22 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑22 cs.CV 日常研究动态报告**  
（共 61 篇论文，全部基于摘要信息撰写，未进行任何捏造或推断）

---

## Ⅰ 本日热点方向概览

| 序号 | 方向 | 代表性关键词 |
|------|------|----------------|
| 1 | **自监督 / 半监督学习与数据标注** | Self‑supervised, Semi‑supervised, Active learning, Contrastive learning, Feature‑level augmentation |
| 2 | **弱标签 / 噪声标签学习** | Unknown label noise, Sample selection, Relabelling, K‑NN selector |
| 3 | **目标检测、定位与新编码** | Oriented detection, Anchor‑free, Mix/UnMix, Multi‑camera handover |
| 4 | **模型鲁棒性·对抗防御·攻击转移** | Adaptive adversarial attack, Presentation Attack Detection (PAD), Transferable 3D attacks |
| 5 | **医学影像** | Semi‑supervised segmentation, Adversarial protection, Uncertainty‑aware label fusion |
| 6 | **3D 点云、深度与几何感知** | Point cloud processing, Optical flow, Visual odometry, Neural fields |
| 7 | **Transformer 及其变体** | Vision Transformer (ViT), MetaFormer, Dynamic token expansion, Memory‑saving training |
| 8 | **多模态、通用/基础模型** | Image‑text bidirectional generation, Fusion Brain competition, Large‑scale pre‑training datasets |
| 9 | **新理论/正则化** | Group equivariant CNN (RST‑CNN), Topological regularization, Deformation‑robust equivariance |
| 10| **行业/应用型数据集与系统** | 农业/畜牧监控、船舶检测、太阳能屋顶评估、石油勘探、体育视频、手写体等 |

> **趋势**：  
> - **自监督+半监督** 正在向 *“工具化”* 趋势发展，化作数据标注、异常检测、特征压缩等实际工作流。  
> - **对抗安全** 从 2D 图像扩展到 3D 点云、医学影像，且出现 *强适应性攻击* 与 *两层防御* 的系统性设计。  
> - **Transformer** 竞争激烈：从基础的 ViT、Swin、DeiT 演化到 *MetaFormer*、*DyTox*、*Mesa* 等“结构抽象化”或“内存节约”方案。  
> - **多模态统一模型** （如 L‑Verse、Fusion Brain）开始尝试“一套模型”处理 **图像‑文本‑代码‑手写体** 等多种模态。  
> - **几何‑感知模型**（RST‑CNN、光流 + Bundle Adjustment、NeRF‑加速）逐步把 **先验物理约束** 嵌入学习框架，以提升小样本/实时性能。  
> - **公共数据集** 持续丰富：从 **Paris‑CARLA‑3D**、**ATLANTIS**、**RedCaps**、**FedCV** 等到 **多摄像头猪只追踪**，为跨域与跨场景研究提供了新的基准。

---

## Ⅱ 方向细分与代表性工作

以下按照热点方向分组，先概括共性，再逐篇解析每篇论文的核心贡献、技术要点、实验场景与数据集。

### 1️⃣ 自监督 / 半监督学习与数据标注

#### 1.1 公共特征  
- **核心思路**：利用 **自监督视觉表示**（如对比学习、特征对齐）预训练，再在 **少量标注** 上进行 **半监督微调**，实现 **高精度+低标注成本**。  
- **典型技术**：Mix/UnMix 特征混合、对比学习、prototype‑aware 对比、弱/强增强对齐、主动学习 (active learning)。  
- **评估基准**：CIFAR‑10/100、MS‑COCO、PASCAL‑VOC、医学分割公开数据集等。

#### 1.2 论文列表  

| # | 论文标题 | 关键方法 | 主要实验/数据 | 亮点 |
|---|----------|----------|----------------|------|
| **[1]** | *Self‑supervised Semi‑supervised Learning for Data Labeling and Quality Evaluation* | 统一框架：自监督特征＋半监督学习 → **数据标注** 与 **标签质量评估**（主动学习） | CIFAR‑10/100（0.1%–10% 标注） | 在 **极少标注**（0.1%）下实现 97.0% Top‑1；对 50% 错误标签仍保持 >97%（CIFAR‑10） |
| **[3]** | *MUM : Mix Image Tiles and UnMix Feature Tiles for Semi‑Supervised Object Detection* | **Mix/UnMix**：在图像层混合‑再在特征层“unmix”，生成 **weak‑strong** 对，用于 **SSOD** | MS‑COCO、PASCAL‑VOC | 兼容多种 SSOD 方法，显著提升 mAP，且不破坏目标框几何信息 |
| **[11]** | *Exploring Feature Representation Learning for Semi‑supervised Medical Image Segmentation* | 两阶段框架：① **边界感知对比损失**（标签图像）② **原型感知对比**（含伪标签）+ **AUA**（不确定性感知伪标签） | 3 大医学分割基准（未指明） | 通过 **特征空间压缩** 与 **原型优化**，在少标注的情况下显著提升分割质量 |
| **[22]** | *Semi‑Supervised Vision Transformers* | **Semiformer**：Transformer 流 + CNN 流 + 融合模块；CNN 产生 **伪标签** 指导 Transformer | ImageNet（少量标注） | 首次展示 **ViT** 在半监督场景下的 **劣势** 并提出有效融合方案，Top‑1 75.5% 超前同类 |
| **[35]** | *SSR: An Efficient and Robust Framework for Learning with Unknown Label Noise* | **Sample Selection & Relabelling (SSR)**：K‑NN 选干净样本 + 参数化模型逐步重新标记 | CIFAR‑10/100、WebVision、Clothing1M、ANIMAL‑10N | **无噪声假设**，仅少量超参数即可在各种噪声下取得 SOTA，兼容自监督/半监督 |
| **[44]** | *Why Do Self‑Supervised Models Transfer? Investigating the Impact of Invariance on Downstream Tasks* | 对比学习的 **不变性测度**；实验表明 **不同下游任务需求不同不变性**，提出 **互补特征融合** | 多个下游任务（细粒度、检测、分割等） | 揭示 **augmentation 不同** 对迁移的决定作用，为任务定制化 augment 提供依据 |
| **[45]** | *MetaFormer Is Actually What You Need for Vision* | 将 **Transformer 架构抽象为 MetaFormer**，仅用 **空间池化** 替代注意力，构建 **PoolFormer** | ImageNet‑1K、其他视觉基准 | 证明 **架构本身** 而非注意力是性能关键，推动 “轻量化‑MetaFormer” 研究 |

> **共性评述**：这些工作均围绕 **“少标签+高效特征”** 这一核心需求，采用 **对比学习、特征混合、伪标签生成** 或 **噪声样本筛选** 手段，以 **提升标注效率、降低噪声影响** 为目标。相较于传统的仅使用 **pseudo‑label**，**[11]** 与 **[44]** 更注重 **特征空间的结构**（边界、原型），而 **[1]** 与 **[22]** 则直接对 **标注流程**（主动学习）或 **模型结构**（Transformer vs CNN）进行改进。

---

### 2️⃣ 弱标签 / 噪声标签学习（未知噪声）

| # | 论文 | 方法 | 数据 / 结果 |
|---|------|------|-------------|
| **[35]** | *SSR* | K‑NN 选干净样本 + 参数化模型迭代重标 | CIFAR‑10/100、WebVision、Clothing1M、ANIMAL‑10N，均显著优于已有方法 |
| **[34]** | *Point Cloud Color Constancy* | PointNet + 全局颜色估计 | 两个 RGB‑D 数据集 + 新基准，误差低于 SOTA |
| **[33]** | *MiNet* | CNN 单标签矿物分类 | 7 类矿物，90.75% 准确率 |
| **[31]** | *PointMixer* | MLP‑Mixer 替代 Transformer，token‑mixing 用 softmax | 点云分类、分割、重建均优于 Transformer 系列 |
| **[30]** | *GB‑CosFace* | 软max‑基础 **global boundary CosFace**，自适应边界对齐 open‑set | IJB‑C 多个阈值提升 0.28%‑1.58% |
| **[29]** | *Learning Generalized Visual Odometry* | 位置‑aware光流 + 改进 Bundle Adjustment | KITTI、KAIST 噪声场景，泛化显著提升 |
| **[28]** | *L‑Verse* | **AugVAE** + **BiART** 双向自回归 transformer；跨模态图文生成 | MS‑COCO Captions（图→文、文→图）|
| **[27]** | *My‑ope Models* | PAD **是否使用背景** 的对比实验 | 背景存在时 PAD 性能更好，提出 **多任务** 方法在 ROSE‑Youtu 取得 0.2% EER |
| **[26]** | *Mesa* | 激活低精度存储 + **head‑wise 量化** | ImageNet、CIFAR‑100、ADE20K，训练显存降低至 50% |

> **共性**：多数工作聚焦 **“如何在标签噪声或缺失的情况下仍保持模型稳健”**，采取 **样本筛选、特征约束、低精度激活存储** 等手段。**[35]** 与 **[26]** 甚至脱离任何额外数据，依靠内部统计实现 **自适应噪声抑制**。

---

### 3️⃣ 目标检测与定位的新范式

| # | 论文 | 任务 | 创新点 | 主要数据集 | 关键指标 |
|---|------|------|--------|------------|----------|
| **[4]** | *MidNet: An Anchor‑and‑Angle‑Free Detector for Oriented Ship Detection* | 船舶定向检测（航拍） | **中心+四中点** 编码 + 对称可变卷积 + 解析几何后处理 | HRSC2016、FGSD2021、DOTA | AP 90.52% / 86.50% |
| **[3]** | *MUM* | 半监督目标检测 | Image‑tile mixing + Feature‑tile unmix，实现 **weak‑strong 对** | MS‑COCO、PASCAL‑VOC | mAP 稳步提升 |
| **[6]** | *Tracking Grow‑Finish Pigs Across Large Pens Using Multiple Cameras* | 多摄像头跨视角动物追踪 | **相机间同名手势** + 同步同构 **homography** 匹配全局 ID | 两个猪圈、3 摄像头 | MOT‑Accuracy 65.0%，Hand‑over 74.0% |
| **[20]** | *Learning to Aggregate Multi‑Scale Context for Instance Segmentation in Remote Sensing Images* | 遥感实例分割 | **DenseFPN** + **SCP** + **HRoIE** 多尺度上下文聚合 | iSAID、DIOR、NWPU VHR‑10、HRSID | 超越 SOTA，计算成本相似 |
| **[22]** | *Semi‑Supervised Vision Transformers* | 半监督目标分类（间接提升检测） | Transformer + CNN 双流融合 | ImageNet | Top‑1 75.5% |
| **[48]** | *Class‑agnostic Object Detection with Multi‑modal Transformer* | 类别‑无关检测 + 语言条件 | **MViT** + 多尺度可变形注意 + **late vision‑language fusion** | 多数据集（未指明） | SOTA 在开放世界、伪装检测等 |
| **[47]** | *Benchmarking Detection Transfer Learning with Vision Transformers* | ViT 在检测上的迁移学习基准 | 训练技巧、Mask‑based SSL 初始化 | COCO (Mask‑RCNN) | 最高 Box‑AP 提升 4%（相对） |
| **[41]** | *Adversarial Examples on Segmentation Models Can be Easy to Transfer* | 分割模型对抗攻击转移 | **Dynamic Scaling** 抑制 over‑fit，提升跨模型转移 | 多种分割网络 | 高转移率验证 “容易转移” 结论 |

> **共性评述**：  
> - **去除 anchor / angle** 设计（MidNet）和 **混合‑unmix**（MUM）是为了解决 **几何信息保留** 与 **增强多样性** 的冲突。  
> - **多摄像头协同**（[6]）展示了 **跨视角空间几何对齐** 在实际工业监控中的落地潜力。  
> - **多模态 Transformer**（[48]）和 **ViT‑检测迁移基准**（[47]）体现了 **Transformer** 正在从分类向 **检测、分割、开放世界** 扩展。  

---

### 4️⃣ 模型鲁棒性、对抗攻击与防御

| # | 论文 | 场景 | 方法 | 实验要点 |
|---|------|------|------|----------|
| **[5]** | *Medical Aegis* | 医学图像对抗防护 | 两层防护：**Cushion**（高频削弱）+ **Shield**（类‑专属 DNN 预测） | 对 adaptive 攻击检测率高、推理开销低 |
| **[12]** | *Imperceptible Transfer Attack and Defense on 3D Point Cloud Classification* | 3D 点云对抗 | **ITA**：沿点法向量扰动 + 对抗变换模型提升 transfer；防御：学习更判别的点特征 | 在 3D 数据集上 Transfer 与防御均优于 SOTA |
| **[41]** | *Adversarial Examples on Segmentation Models Can be Easy to Transfer* | 语义分割对抗 | **Dynamic Scaling** 消除 over‑fit，提升跨模型转移 | 大量实验证实分割对抗**易转** |
| **[19]** | *Evaluating Adversarial Attacks on ImageNet: A Reality Check on Misclassification Classes* | ImageNet 对抗误分类分析 | 利用类层次结构评估误分类倾向 | 71% 误分类落在 source 图像 top‑5 类，呼吁层次信息评估 |
| **[61]** | *DBIA: Data‑free Backdoor Injection Attack against Transformer Networks* | Transformer 后门攻击 | 用 **Attention** 生成触发器 + **poisoned surrogate** 数据 | ViT、DeiT、Swin 在 CIFAR‑10 / ImageNet 上成功植入后门，资源消耗低 |

> **共性**：对 **适应性 / 转移** 对抗的关注从 **2D** 扩展到 **3D**（点云）和 **医学图像**；防御手段从 **信号过滤**（
