# 2021-07-11 · cs.CV · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑07‑11 cs.CV 研究动态报告**  
**（共 22 篇论文）**  

---

## 一、热点方向概览

| 方向 | 关键技术/关键词 | 代表性任务 | 主要数据集 |
|------|----------------|-----------|------------|
| 视频领域自适应（Video Domain Adaptation） | 对抗学习、像素相关性、部分标签、时序注意力 | 跨域动作识别、部分标签视频迁移 | HMDB‑ARID、UCF‑101、HMDB‑51、Kinetics 等 |
| 医学图像自监督分割 | 空间引导聚类、上下文一致性 | 脑、器官等医学图像的自动分割 | 多个公开医学分割数据集（如【未指明】） |
| 单目视觉‑BEV（Bird‑Eye‑View）感知 | 双流 RGB/光流、端到端投影、运动分割 | 自动驾驶中移动目标检测、BEV 语义映射 | 扩展 KITTI‑raw（12.9k 帧） |
| 无监督/自监督聚类与纤维分割 | 深度卷积嵌入、伪标签、解剖约束 | 白质纤维束聚类、跨视角多视图聚类 | Human Connectome Project、7 大多视图基准 |
| 零/少样本学习与知识转移 | Product‑of‑Experts、AUD 模块、通用零样本 | 泛化零样本分类、少样本学习 | 多个图像分类基准 |
| 目标检测不确定性、可解释性 | 预测表面不确定性（PURE）、可视化、模态‑特异解释 | 自动驾驶安全决策、医学图像解释 | KITTI、Stanford Cars、BDD、NEXET、Visual Genome 等 |
| 模型压缩与持续学习 | 多准则剪枝、对比学习、持续学习 R‑CNN | 移动端部署、终身学习检测器 | CIFAR‑100、ImageNet、COCO、VOC、PASCAL VOC |
| 多模态 / 多视角融合 | Radar‑Camera 融合、双流 MPI、全景分割、实例搜索 | 3D 跟踪、视图合成、全景分割、实例检索 | nuScenes、COCO、Cityscapes、Visual Genome 等 |

> **总体趋势**：① **跨域/跨模态适应** 成为视频、医学、自动驾驶等应用的核心瓶颈；② **自监督/无标签学习** 正在通过结构化约束（空间、解剖、局部关系）减小对标注的依赖；③ **不确定性与可解释性** 越来越受到安全关键系统（自动驾驶、医疗）的关注；④ **高效模型**（剪枝、轻量化）与 **持续学习** 的结合，为实际部署提供了新的思路。  

下面按方向展开，对每篇论文的核心贡献、方法细节、实验设置及创新点进行逐一阐述。

---

## 二、视频领域自适应（Video Domain Adaptation）

### 2.1 共同挑战
- 视频特征包含 **时空相关性**（长程像素依赖）和 **光流/光谱** 信息，跨域时这些相关性往往被域偏移破坏。  
- 现有大多数 DA 方法只处理 **图像** 或 **单帧特征**，缺少对 **时序相关性** 的专门对齐手段。  
- 数据集层面，跨域视频数据稀缺，难以评估方法的鲁棒性。

### 2.2 论文细分

| 编号 | 论文标题 | 方法核心 | 关键创新 | 数据集与实验 |
|------|----------|----------|----------|--------------|
| **[1]** | **Aligning Correlation Information for Domain Adaptation in Action Recognition** | **Adversarial Correlation Adaptation Network (ACAN)**，对 **像素相关性（Pixel Correlation）** 进行对抗对齐，最小化 **Pixel Correlation Discrepancy (PCD)**。 | • 首次将 **像素相关特征** 视作可对齐的分布；<br>• 引入 **HMDB‑ARID**，一个统计差异更大的跨域视频数据集，用于评估暗光视频分类。 | 在 **HMDB‑ARID** 以及已有 **UCF‑101 / HMDB‑51** DA 基准上取得 SOTA。 |
| **[5]** | **Partial Video Domain Adaptation with Partial Adversarial Temporal Attentive Network** | **Partial Adversarial Temporal Attentive Network (PATAN)**，结合 **空间+时间特征**，通过 **时序注意力** 抑制源域仅有的类别（source‑only classes）。 | • 解决 **Partial DA**（目标标签子集）在视频场景下的负迁移；<br>• 通过注意力机制聚合 **局部时序特征**，提升类过滤效果。 | 作者自行构建 **PVDA 基准**（多场景、不同标签覆盖率），在全部基准上实现最先进的准确率。 |

**对比与亮点**  
- **ACAN** 注重 **全局像素相关分布** 的对齐，适用于 **完全共享标签空间** 的常规 DA。  
- **PATAN** 进一步考虑 **标签子集**（Partial DA）并加入 **时序注意力**，在 **负迁移抑制** 上更具针对性。  
- 两篇工作均在**缺乏大规模跨域视频数据**的背景下，分别通过 **HMDB‑ARID** 与 **自建 PVDA 基准** 为社区提供了评估标准。

---

## 三、医学图像自监督分割

| 编号 | 论文标题 | 方法概述 | 关键技术 | 实验与结果 |
|------|----------|----------|----------|-----------|
| **[2]** | **A Spatial Guided Self‑supervised Clustering Network for Medical Image Segmentation** | **SGSCN**：端到端 **空间引导自监督聚类**，在单张图像上同时学习 **特征表示** 与 **像素聚类分配**。 | • 多重损失：空间连通性、特征相似性；<br>• **上下文一致性 loss** 强化聚类中心的空间紧凑性。 | 在两套公开医学分割数据库（未指明具体名称）上超越现有 **传统聚类** 与 **自监督聚类** 方法，取得最高分割精度。 |

**亮点解释（面向非专业读者）**  
- 传统医学分割依赖大量标注（比如每个像素的类别），成本极高。SGSCN 只需要 **未标注的医学图像**，通过让相邻且特征相似的像素自发形成“簇”，实现自动分割。  
- “空间引导” 意味着模型会把 **相近位置的像素** 更倾向于被划到同一类，从而得到更平滑、符合解剖结构的分割边界。

---

## 四、单目视觉‑BEV 感知（Bird’s‑Eye‑View）

| 编号 | 论文标题 | 方法框架 | 数据与实验 |
|------|----------|----------|------------|
| **[3]** | **BEV‑MODNet: Monocular Camera based Bird's Eye View Moving Object Detection for Autonomous Driving** | **双流（RGB + Optical Flow）融合网络**，直接在 **BEV** 平面输出运动分割掩码，避免传统的 **逆透视映射** 带来的深度误差。 | • 构建 **扩展 KITTI‑raw**（12.9k 帧，包含 BEV 运动掩码）<br>• 与 Image‑plane 运动分割后逆透视的基准相比，**mIoU 提升 13%**。 |
| **[21]** | **CFTrack: Center‑based Radar and Camera Fusion for 3D Multi‑Object Tracking** | **中心‑基雷达‑摄像头融合** 检测+跟踪框架；检测阶段使用 **雷达‑相机中心融合**，跟踪阶段采用 **基于深度、速度、2D 位移的贪婪关联**。 | 在 **nuScenes** 数据集上实现 **AMOTA = 20.0**，明显领先所有仅视觉的 3D 跟踪方法，且 **35 ms/帧**（实时）。 |

**共同点与差异**  
- 两篇工作都致力于 **降低对深度传感器（LiDAR）依赖**，通过 **单目相机** 或 **雷达** 的信息补足，实现 **BEV** 或 **3D** 场景感知。  
- **BEV‑MODNet** 侧重 **运动分割**（像素级 BEV 掩码），关注 **动态对象的几何投影**。  
- **CFTrack** 则在 **检测 + 跟踪** 两阶段均使用 **跨模态融合**，强调 **深度与速度信息** 在目标关联中的鲁棒性。

---

## 五、无监督/自监督聚类与纤维分割

| 编号 | 论文标题 | 方法要点 | 创新点 |
|------|----------|----------|--------|
| **[4]** | **Deep Fiber Clustering: Anatomically Informed Unsupervised Deep Learning for Fast and Effective White Matter Parcellation** | 利用 **卷积网络** 学习纤维嵌入；伪标签来源于 **对偶纤维距离**（克服纤维点序顺序歧义）；加入 **脑部解剖分割** 约束提升簇的解剖一致性。 | • 自监督学习将 **对称距离** 作为监督信号；<br>• 自动 **异常纤维剔除**（低簇分配概率）。 |
| **[14]** | **Locality Relationship Constrained Multi‑view Clustering Framework** | 多视图子空间聚类，引入 **局部几何关系** 与 **相似性约束**，并在共视相似矩阵上加 **低秩约束**。采用 **交替方向乘子法 (ADM)** 求解。 | • 同时捕获 **局部结构**、**视图间共识** 与 **互补信息**；<br>• 对 **七大标准多视图数据集** 展示显著提升。 |
| **[18]** | **LiveView: Dynamic Target‑Centered MPI for View Synthesis** | **目标‑中心 MPI** 生成流程：先将输入图像 **warp** 到目标视角，再 **逐层（depth plane）学习** MPI，支持 **运行时动态调节平面数量/间距**。 | • **实时性**（比最先进 MPI 方法快 70×）；<br>• 运行时 **可变深度平面** 为实时视频流的视图合成提供灵活性。 |

**趋势解读**  
- **自监督** 正在从 **伪标签**（如纤维距离）或 **几何约束**（局部关系）出发，减轻对真实标注的依赖。  
- 这些方法在 **医学（白质纤维）** 与 **多视图（跨模态）** 场景均有成功案例，预示着 **结构化自监督** 的通用价值。

---

## 六、零/少样本学习与知识整合

| 编号 | 论文标题 | 设定 | 方法核心 |
|------|----------|------|----------|
| **[6]** | **Learn from Anywhere: Rethinking Generalized Zero‑Shot Learning with Limited Supervision** | **Inductive GZSL**（不使用目标类未标记样本），允许使用 **外部无关类（out‑of‑data）** 的未标记图像。 | 基于 **Product‑of‑Experts** 框架，引入 **AUD（Auxiliary Unlabeled Data）模块**，将额外未标记样本转化为 **专家**，提升泛化。 |
| **[16]** | **Zero‑Shot Scene Graph Relation Prediction through Commonsense Knowledge Integration** | **Zero‑shot 关系预测**（Scene Graph Generation 中的未见三元组）。 | 构建 **COmmOnsense‑integrAted sCenegrapHrElation pRediction (COACHER)**，通过 **外部常识图谱**（如 ConceptNet）抽取实体邻域路径，嵌入至 SGG 主干网络。 |

**关键解读**  
- **[6]** 打破传统 **transductive**（需要目标类未标记样本）假设，提出 **“从任何地方学习”** 的更实用设定；通过 **AUD** 将大量易得的无关未标记图像转化为提升 **seen/unseen** 区别能力的资源。  
- **[16]** 通过 **常识推理** 为 **视觉关系** 填补语义空白，使模型在 **未见关系** 上仍能产生合理预测，展示了 **跨模态常识** 与 **视觉推理** 的融合潜力。

---

## 七、目标检测不确定性与可解释性

| 编号 | 论文标题 | 研究问题 | 方法概述 |
|------|----------|----------|----------|
| **[7]** | **Prediction Surface Uncertainty Quantification in Object Detection Models for Autonomous Driving** | 多输出回归型检测模型的 **预测可靠度** 评估。 | 提出 **PURE**（Prediction sURface uncErtainty），基于 **回归输出的预测曲面** 计算不确定度，并在 **YoLo、SSD300、SSD512** 上验证。 |
| **[13]** | **One Map Does Not Fit All: Evaluating Saliency Map Explanation on Multi‑Modal Medical Images** | 多模态医学影像中的 **解释性**（saliency map）有效性评估。 | 引入 **MSFI（Modality‑Specific Feature Importance）** 指标，量化解释方法对不同模态的重要特征定位能力；并进行 **临床医生用户研究**。 |
| **[22]** | **Contrast R‑CNN for Continual Learning in Object Detection** | **持续学习** 场景下的 **检测器知识遗忘** 与 **新类学习** 的平衡。 | 设计 **Proposal Contrast**，在 R‑CNN 框架中通过对比学习削弱旧类与新类的混淆；结合 **知识蒸馏** 实现持续学习。 |

**非专业解读**  
- **PURE** 让自动驾驶系统能够在检测到行人或车辆时，给出一个“置信区间”，帮助决策模块判断是否需要冗余的安全措施。  
- **MSFI** 告诉我们：在 **CT+MRI** 等多模态医学图像中，仅靠普通的热图（saliency map）往往只能指出“重要区域”，但无法明确 **是哪一种模态** 起关键作用，这对于医生的诊断解释至关重要。  
- **Contrast R‑CNN** 则提供了一种 **“记忆”机制**，使得检测器在不断加入新类别时，不会把旧类别的知识全部抹掉，实现 **终身学习**。

---

## 八、模型压缩、剪枝与轻量化

| 编号 | 论文标题 | 方法概述 | 创新点 |
|------|----------|----------|--------|
| **[11]** | **Blending Pruning Criteria for Convolutional Neural Networks** | 两阶段框架：① **Criteria Clustering**（按重要性排序对不同剪枝准则进行层级聚类）；② **Filters Importance Calibration** 在每个聚类内部通过 **进化算法** 寻找最佳准则混合权重。 | • 将 **多准则** 融合视作 **多目标优化**，显著提升剪枝后模型在 **CIFAR‑100 / ImageNet** 的精度。 |
| **[15]** | **A Cloud‑Edge‑Terminal Collaborative System for Temperature Measurement in COVID‑19 Prevention** | 虽不是传统的模型压缩论文，但展示了 **轻量化红外温度测量模型**（6.1 M 参数，推理 257 ms），适配 **边缘设备**。 | • 采用 **MTCNN** 多任务网络实现 **人脸对齐 + 口罩检测**，并通过 **仿射变换** 将 RGB 标记映射至热图，实现快速、低功耗的公共场所体温检测。 |

**意义**  
- **[11]** 的 **准则混合** 为 **剪枝** 提供了更系统
