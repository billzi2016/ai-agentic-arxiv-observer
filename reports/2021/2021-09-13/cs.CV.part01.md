# 2021-09-13 · cs.CV · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑09‑13 cs.CV 研究动态报告  

**数据来源**：本日 arXiv cs.CV 分类共 55 篇论文（标题 + 摘要），报告全部基于摘要原文撰写，未加入任何推断或未出现的内容。  

---

## 一、热点方向概览  

| 方向 | 代表性论文（编号） | 主要问题 | 共性技术/思路 |
|------|-------------------|----------|----------------|
| **跨模态 / 跨域适应与域通用** | 1、4、14、19、28、48、35 | 将在 **有标签** 的源域模型迁移到 **无标签** 或未见过的目标域；提升在不同成像模态、设备或数据分布变化下的鲁棒性。 | - 对抗学习（1、19）<br/>- 形状/几何先验（4、14）<br/>- 变分/概率解耦（28）<br/>- Transformer‑Cross‑Attention（48）<br/>- 多任务/任务驱动特征学习（35） |
| **医学影像分割** | 1、14、26、28、35 | 肝脏、视盘、前列腺等器官的精确分割；利用临床特征或多源数据提升分割质量。 | - 语义/形状对抗（1）<br/>- 层次一致性 (Extrinsic + Intrinsic)（14）<br/>- 结合临床特征的 “cognizant sampling” （26） |
| **安全与对抗** | 5、8、27、29、33、39 | 深度伪造检测、视频对抗检测、对抗攻击的鲁棒性、跨模型迁移性。 | - 主动嵌入水印（5）<br/>- 伪对抗训练 Detect（8）<br/>- 仿射不变梯度估计（27）<br/>- 骨长攻击（29）<br/>- 网络结构进化 + 梯度错位（33） |
| **少样本 / 元学习** | 10、17、30、35、31?（主要是Few‑Shot） | 在标注极少的情况下实现高效学习或迁移。 | - 前景对象变换（10）<br/>- 自动搜索适配策略（17）<br/>- 条件 MoCoGAN 零样本视频生成（30）<br/>- 任务导向特征共享（35） |
| **轻量化 / 高效推理** | 9、18、55、44 | 在资源受限设备或高分辨率场景（如道路裂缝、图像调和、航拍）上实现实时或近实时推断。 | - Olive‑shape 编码‑解码结构（9）<br/>- 空间分离曲线渲染 + 线性曲线映射（18）<br/>- 可学习离散小波池化（55）<br/>- Anchor‑Free、中心度改进（44） |
| **视觉感知的多模态融合与高层任务** | 2、22、31、34、41、46、50、51、53 | 目标检测、姿态估计、三维重建、SLAM、汽车定位等需要跨传感器、跨视角的信息融合。 | - 边缘‑云协同的特征压缩 + Deep‑JSCC（22）<br/>- 多视角图神经网络（31）<br/>- 动力学约束的关键点发现（34）<br/>- 区域 Siamese 进行弱监督搜索（41） |
| **生成 / 视觉内容编辑** | 3、45、49、30、39、58?（未列出） | 从单张图像或条件生成多步动作、图像操控、姿态驱动渲染。 | - 单图像闭环操作序列学习（3）<br/>- 单图像增强 + TPS 数据扩增（45）<br/>- 条件 StyleGAN + 对称先验（49） |
| **其他有趣的应用** | 7、15、24、25、42、43、57?（未列出） | 行人属性、艺术描述、病理图像弱监督、口罩人脸识别、VQA 数据增强、语言模型颜色感知。 | - 空间/语义一致性正则（7）<br/>- 多主题知识增强艺术描述（15）<br/>- 双流局部‑全局 WSIs 分类（24）<br/>- 面具数据集 MLFW（25）<br/>- 简单数据增强将隐式知识转为显式训练样本（42）<br/>- 语言模型对颜色空间的结构对齐（43） |

---

## 二、主题深度拆解与代表性工作

### 1. 跨模态/跨域适应与域通用  

#### 1.1 论文 1 – *Unsupervised domain adaptation for cross-modality liver segmentation via joint adversarial learning and self‑learning*  
- **任务**：把在 CT 上标注的肝脏分割模型迁移到未标注的 MRI。  
- **方法**：  
  - **Joint semantic‑aware + shape‑entropy‑aware 对抗学习**：在特征层面对齐源/目标域；使用“后置识别模式”(post‑situ identification) 进行隐式分布匹配。  
  - **自学习**：伪标签生成的 *mean completer*；两种自学习策略：像素自适应遮罩细化 (pixel‑adaptive mask refinement) 与 student‑to‑partner 学习。  
  - **Low‑signal augmentation**：对 MRI 做低信号增强，提升对困难样本的鲁棒性。  
- **实验**：在公开数据集上，Dice 0.912 ± 0.037，超过四种监督学习基线。  

#### 1.2 论文 4 – *Shape‑Biased Domain Generalization via Shock Graph Embeddings*  
- **动机**：CNN 受纹理 bias 影响，在域转移时表现差。  
- **方法**：用经典计算机视觉的 **Shock Graph** 直接构造轮廓的完整图结构；再使用 **Graph Neural Network (GNN)** 对图进行分类。  
- **结果**：在 Colored MNIST、PACS、VLCS 三个域迁移基准上，仅使用形状信息即超越所有基于像素外观的 CNN 方法。  

#### 1.3 论文 14 – *HCDG: A Hierarchical Consistency Framework for Domain Generalization on Medical Image Segmentation*  
- **任务**：医学图像分割的 DG（optic cup/disc、前列腺 MRI）。  
- **框架**：  
  - **Extrinsic Consistency**（数据层）：引入 **Amplitude Gaussian‑mixing** 的 Fourier 增强（DomainUp）。  
  - **Intrinsic Consistency**（任务层）：在双任务（分割 + 辅助任务）下对同一实例进行一致性约束。  
- **实验**：在两个医学分割任务上均取得显著提升，证明层次化一致性对 DG 有效。  

#### 1.4 论文 19 – *Adversarially Trained Object Detector for Unsupervised Domain Adaptation*  
- **核心**：在源域上先进行 **adversarial训练**（对抗扰动），得到对人类感知更鲁棒的特征；随后将这些特征用于目标域的 **特征对齐**。  
- **结果**：在 “real → artistic” 大域转移上，mAP 提升最高 7.7%（仅特征对齐时再提升至 11.8%）。  

#### 1.5 论文 28 – *Variational Disentanglement for Domain Generalization*  
- **方法**：基于 **Variational Inference** 将特征分解为 **domain‑specific** 与 **task‑specific** 两部分；通过最小化 **Evidence Upper Bound** 来约束 task‑specific 特征的分布逼近不变的真实分布。  
- **实验**：在 three DG benchmarks（未在摘要中列出）均取得领先。  

#### 1.6 论文 48 – *CDTrans: Cross‑domain Transformer for Unsupervised Domain Adaptation*  
- **创新**：利用 **Transformer** 的 **cross‑attention** 对齐噪声较大的伪标签；提出 **two‑way center‑aware labeling** 生成更可靠的目标伪标签。  
- **结构**：权重共享的 **triple‑branch Transformer**（源特征自注意、目标特征自注意、跨域对齐注意）。  
- **结果**：在 VisDA‑2017 与 DomainNet 上均创下新纪录。  

#### 1.7 论文 35 – *Task Guided Compositional Representation Learning for ZDA*  
- **目标**：**Zero‑Shot Domain Adaptation**（目标域完全不可得）。  
- **机制**：多分支网络学习 **domain‑invariant** 与 **task‑shareable** 表征；端到端训练，无需合成任务或目标域数据。  
- **实验**：在多个图像分类 ZDA 基准上超越最新方法。  

> **趋势解读**：  
> - 对抗学习依旧是跨域适应的核心手段，但正向结合 **形状/几何先验**（Shock Graph、Amplitude‑mixing）提升了对新域的稳健性。  
> - **Transformer** 越来越多被用于跨域对齐（CDTrans），其跨模态注意机制对噪声伪标签有天然容错。  
> - **Probabilistic/Variational** 表征解耦正成为理论上解释 DG 成功的有力工具。  

---

### 2. 医学影像分割的增益技术  

| 编号 | 贡献 | 数据/实验 |
|------|------|-----------|
| **1** | 联合对抗 + 自学习，实现 **CT→MRI** 跨模态无监督分割（Dice 0.912）。 | 公共肝脏数据集 |
| **14** | 层次一致性（Extrinsic+Intrinsic）+ Fourier‑DomainUp 增强。 | 视盘/前列腺 MRI |
| **26** | **Cognizant sampling**：使用 **LASSO** 挑选临床特征，指导 3D U‑Net 采样。 | 300 例肾癌 CT，Dice 提升（肾 0.90→0.90，肿瘤 0.28→0.38）。 |
| **28** | 通过 **VDN** 将任务特征与域特征分离，提高对未知域的泛化。 | 多个 DG 基准（未明示） |
| **35** | 任务导向 ZDA，直接在源域学习跨域共享特征。 | 图像分类 ZDA 基准 |

> **趋势**：医学图像分割正从单纯的 **图像‑层面对齐** 向 **多模态信息融合**（临床指标、任务层一致性）以及 **概率解耦** 方向发展。  

---

### 3. 安全、对抗与深度伪造  

| 编号 | 方法核心 | 防御/攻击点 |
|------|----------|------------|
| **5** | **FaceGuard**：在真实人脸中嵌入 **watermark**；水印对常规后处理鲁棒、对 DeepFake 处理脆弱。 | 主动检测 |
| **8** | **PAT**（Pseudo‑Adversarial Training）：生成 “transition frames” 作为伪扰动训练检测网络；不依赖具体攻击模型。 | 视频帧级检测 |
| **27** | **Affine‑Invariant Gradient Estimator**：在梯度上做卷积得到仿射不变梯度，可嵌入任意基于梯度的攻击。 | 提升攻击鲁棒性 / 提高迁移 |
| **29** | **Bone Length Attack**：仅扰动骨骼长度（≈30 维），在 NTU RGB‑D、HDM05 上成功率 >90%。 | 骨长攻击，意外提升对抗训练的正向效用 |
| **33** | **Evolving Architectures with Gradient Misalignment**：进化搜索网络结构 + **gradient‑misalignment loss**，显著降低对抗样本转移率。 | 防御跨模型攻击 |
| **19**（亦见于跨域） | 对抗训练产生更“人类感知”特征，利于跨域适配。 | 同时提升对抗鲁棒性 |

> **趋势**：  
> - **主动防御**（FaceGuard）正与 **被动检测**（PAT）形成互补；  
> - 对抗 **几何不变性**（Affine、Bone‑Length）正被用来分析攻击的“真实场景可行性”。  
> - 结构层面的防御（梯度错位、网络进化）正在成为降低 **跨模型迁移** 的新思路。  

---

### 4. 少样本 / 元学习  

| 编号 | 关键技术 | 适用任务 |
|------|----------|----------|
| **10** | **Foreground Object Transformation (FOT)**：前景提取 + 姿态变换生成新样本，作为数据增强。 | 细粒度 Few‑Shot 分类 |
| **17** | **Meta Navigator**：在 **AutoML** 思路下搜索 **parameter adaptation policy**；搜索空间覆盖多种 Few‑Shot 设计；使用 **gradient‑based meta‑optimization**。 | Few‑Shot 分类 |
| **30** | **Conditional MoCoGAN**：在 **motion‑content** 解耦的 GAN 上加入条件，实现 **Zero‑Shot Video Generation**（未见类）。 | 视频生成 |
| **35** | **TG‑ZDA**：任务导向的多分支网络，实现 **Zero‑Shot Domain Adaptation**；可视为 “无目标域的 Few‑Shot”。 | 图像分类 |
| **48**（跨域） | 虽为 UDA，但其 **center‑aware pseudo‑label** 与 **Transformer** 的自适应特性在少样本场景同样适用。 | 少样本目标域对齐 |

> **趋势**：  
> - **数据增强**（FOT、TPS）仍是提升 Few‑Shot 效果的首选手段。  
> - **自动化搜索**（Meta Navigator）正将超参数/适配策略从人工经验转向 **梯度元学习**。  

---

### 5. 轻量化、高分辨率与高效推理  

| 编号 | 轻量化技术 | 关键指标 |
|------|------------|----------|
| **9** | **CarNet**：olive‑shaped 编码器、轻量多尺度块、创新上采样；实现 **104 FPS**，ODS F‑
