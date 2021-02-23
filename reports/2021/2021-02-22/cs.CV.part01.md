# 2021-02-22 · cs.CV · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑02‑22 计算机视觉（cs.CV）当日研究动态报告**  
（基于 arXiv 当日 35 篇论文的标题与摘要，严格忠实原文，保留所有英文专有名词）

---

## 一、总体热点概览

| 方向 | 涉及篇数 | 关键技术/关键词 |
|------|----------|-----------------|
| 3D 点云与几何配准 | 1、6、14、15、22、25、33 | 3DUID、Attention‑Point‑Cloud、Filter Method、3D‑ReG、Phase‑Space Reconstruction、Adversarial Shape Learning、单姿态投影仪标定 |
| 元学习 / 少样本学习 | 2、16 | MetaDelta、Multiple Meta‑Learners、Class‑Prototype、Self‑Prototype Guidance |
| 医学影像与临床预测 | 3、18、31、34 | 后置（post‑hoc）生存时间预测、层次化实体图（HACT）、轻量化犬类放射影像排序、低维流形用于组织微阵列（TMA）评分 |
| 多模态 / 统一 Transformer | 4、11、20 | UniT、Conditional Positional Encoding (CPE)、Convolutional Vision Transformer (CNN+ViT) |
| 人体检索 & 人体搜索 | 7、8 | Decoupled‑Memory‑Reinforced Net (DMRNet)、Pose‑Estimation+DTW、开放世界鲁棒特征 |
| 自动标注与数据增益 | 9、24、27、28、30、32 | SALT 半自动 RGB‑D 标注、深层堆叠 LSTM+数据增强、Aug‑Corruption 关联分析、Shadow‑Image‑Enlargement、Sandwich BN、360°无参考质量评估 |
| 目标分割与形状约束 | 10、13、25、19 | Contour Loss、Dilation Approximation、Adversarial Shape Learning、直接外观模型估计 |
| 可解释性 & 鲁棒性 | 17、21、35 | 感知距离的代理解释器、CNN 与外部知识库对齐、Hierarchical Perturbation |
| 图像合成 & 生成模型 | 23、26、29 | Generator Surgery、StylePoseGAN、FaCells 线稿可视化 |
| 其他细分应用 | 5、12、22、33、31 | PCB 缺件检测、分类视角的场景文字识别、车辆车道入侵动作识别、单姿态投影仪标定、轻量化兽医放射图排序 |

> **核心趋势**：  
> 1. **跨模态统一模型**（UniT、CPE）正尝试用单一 Transformer 框架覆盖视觉、文本、点云等多任务。  
> 2. **少样本/元学习**向系统化、可扩展的框架演进（MetaDelta 多控制器、Class‑Prototype 结构化）。  
> 3. **后置/弱监督**思路在医学影像与分割中获得突破（无需分割标签的 OS 预测、直接外观模型估计）。  
> 4. **几何约束与形状先验**在点云、建筑提取、场景分割中被重新包装为可微分模块（注意力、对抗学习、卷积逼近膨胀）。  
> 5. **解释与鲁棒**从感知层面（感知距离、层次扰动）到知识图谱对齐，凸显对 “黑箱” 的系统性审视。  

下面对每一重要方向进行**代表性工作**的深入解读，并逐篇列出核心贡献、方法要点、实验设置与主要结果。

---

## 二、重点方向与代表性工作

### 2.1 3D 点云、几何配准与鲁棒估计
| # | 论文 | 核心贡献 | 方法特点 | 实验/数据 |
|---|------|----------|----------|------------|
| **[1]** | *Three dimensional unique identifier based automated georeferencing and coregistration of point clouds in underground environment* | 提出 **3DUID**（三维唯一标识符）和 **3DReG** 流程，实现地下/隧道激光扫描的全自动配准、定位与道路断面提取。 | - 自动在点云中植入唯一可辨识的 3DUID。<br>- 采用基于 3DUID 的匹配+全局配准算法。<br>- 还能自动提取隧道横截面。 | 在真实地下隧道现场实验，报告配准精度、效率均优于传统手工参考点方法。 |
| **[6]** | *Attention Models for Point Clouds in Deep Learning: A Survey* | 系统综述 75+ 近三年 **Attention** 在点云任务（目标检测、语义分割、姿态估计、点云补全）中的应用。 | - 分类角色：注意力机制在点云特征抽取中的位置。<br>- 关注多任务可复用性、发展趋势。 | 归纳 3D 目标检测、语义分割等七大任务的 Representative 方法。 |
| **[14]** | *Escaping Poor Local Minima in Large Scale Robust Estimation* | 两种新型鲁棒参数估计算法：① 基于 **Filter Method** 的自适应核尺度策略；② 结合 **Generalized Majorization Minimization (GeMM)** 与 **Half‑Quadratic Lifting** 的求解器。 | - FM 提供对约束优化的灵活框架，能够自动调节核尺度；<br>- GeMM+HQ 形成简洁高效的迭代求解。 | 在 SfM 等大型 3D 重建基准上，对比 SOTA 鲁棒估计器，展示更少陷入局部极小、收敛更快的优势。 |
| **[15]** | *Deep Learning for Robust Motion Segmentation with Non‑Static Cameras* (MOSNET) | 提出基于 **3D 卷积** 的端到端 **MOSNET**，专注非静态摄像头下的视频运动分割。 | - 采用预训练 VGG‑16 作为特征提取器，约 21k 参数的轻量网络。<br>- 新的 **特征图融合** 机制，自动调节抽象层级、感受野大小。<br>- 可选的特征对齐前处理提升鲁棒性。 | 在 CDNet2014 数据集上 F‑measure 0.803（无预处理），加入对齐后在 LASIESTA (重标注) 上 0.685。 |
| **[22]** | *Phase Space Reconstruction Network for Lane Intrusion Action Recognition* | 将行人/自行车的 **轨迹** 视作 **相空间**（phase space）中的状态向量，利用 **Lyapunov‑like 分类器** 进行 150 m 前车道入侵动作预测。 | - 采用 **对象级** 动作时间序列 → 潜在相空间重建。<br>- 归一化车道宽度的跟踪‑检测模块；<br>- 可学习的指数发散度分类器。 | 在新收集的 THU‑IntrudBehavior 数据集上，准确率 98.0%，显著优于已有动作识别方法（提升 >30%）。 |
| **[25]** | *Adversarial Shape Learning for Building Extraction in VHR Remote Sensing Images* | 引入 **对抗形状学习**（ASLNet）以强制网络学习建筑物的几何形状约束。 | - 对抗学习网络生成“形状判别器”。<br>- CNN Shape Regularizer 用于强化形状特征嵌入。<br>- 额外的 **对象级** 质量评估指标（像素级 + 对象级）。 | 在两套公开 VHR 建筑提取基准上，像素精度与对象质量均大幅提升。 |
| **[33]** | *Procam Calibration from a Single Pose of a Planar Target* | 只需单次摆放棋盘格，即可完成 **投影仪‑相机系统（ProCam）** 的内外参、畸变校准。 | - 利用 **Gray Code** 投影序列获取相机‑投影‑棋盘格对应关系。<br>- 非线性优化把投影仪主点映射到棋盘格平面。 | 与传统多姿态方法相比，误差相比相当；对棋盘格姿态的敏感性通过仿真系统性分析。 |

**共性与创新点**  
- **自动化/弱监督**：3DUID、单姿态 ProCam 标定、MOSNET 的轻量化设计均体现了对人工干预的进一步削减。  
- **几何先验的可微分化**：ASLNet、滤波法自适应核、相空间重建以及对抗形状学习，都把传统几何约束转化为可通过梯度下降优化的模块。  
- **跨领域融合**：从地下隧道激光扫描，到遥感建筑提取，再到自动驾驶车道入侵预测，显示了 **点云/几何技术在不同场景的通用价值**。

---

### 2.2 元学习与少样本视觉任务
| # | 论文 | 核心贡献 | 方法结构 | 实验/成绩 |
|---|------|----------|----------|-----------|
| **[2]** | *MetaDelta: A Meta-Learning System for Few-shot Image Classification* | **MetaDelta** 在 AAAI 2021 MetaDL 挑战决赛 **排名第一**，突出 **时效性、资源效率、跨数据集泛化**。 | - 多个 **Meta‑Learner** 受 **中央控制器** 调度，提升并行学习效率。<br>- 每个 Learner = **预训练编码器 + 批训练微调 + 参数无关解码器**。<br>- **Meta‑Ensemble** 融合多 Learner 推理，提升泛化。 | 在 MetaDL 挑战官方测试集上获得最高分；代码已开源。 |
| **[16]** | *Semantically Meaningful Class Prototype Learning for One-Shot Image Semantic Segmentation* | 将 **多类标签信息** 融入 **episodic training**，提升一次性语义分割的语义一致性。 | - **目标类原型** + **自‑原型引导分支**（压缩特征、生成可靠原型）。<br>- **金字塔特征融合** 促进查询特征与目标原型的融合。<br>- 推理阶段 **融合原型**（伪原型 + 初始原型）提升分割质量。 | 在公开少样本分割基准上显著优于仅使用二元 mask 的方法；详见实验章节。 |

**共性与创新点**  
- **系统层面 vs. 结构层面**：MetaDelta 强调 **系统调度（多 Learner + 控制器）**，而 [16] 则在 **模型内部（原型学习）** 加入语义约束。二者分别从 **宏观资源管理** 与 **微观特征表达** 两个层面提升少样本学习。  
- **对任务分布的适应性**：MetaDelta 通过 **Meta‑Ensemble** 对未知数据集实现更好泛化；[16] 通过 **多类别原型** 在单类/多类切换中保持稳定性能。

---

### 2.3 医学影像与临床预测
| # | 论文 | 核心贡献 | 方法要点 | 数据/结果 |
|---|------|----------|----------|-----------|
| **[3]** | *Post-hoc Overall Survival Time Prediction from Brain MRI* | 首次提出 **后置（post‑hoc）** 只使用 **整体生存时间 (OS)** 标签进行胶质瘤生存预测，**无需分割标签**。 | - 输入：MRI 图像 + 患者年龄。<br>- 通过 **色度图 (saliency map)** 解释模型定位肿瘤。<br>- 训练信号仅为 OS 时间。 | 在 BraTS‑2019 数据集上取得与传统 **先验分割‑后预测** 方法相近的预测精度，且免去昂贵分割标注。 |
| **[18]** | *Hierarchical Graph Representations in Digital Pathology* | 构建 **层次化实体图 (HACT)**，把细胞、组织区域等多层次组织结构映射为 **多级图网络**（HACT‑Net）。 | - **细胞‑到‑组织** 的层次实体图；<br>- **图神经网络** 对层次图进行分类。<br>- 同时推出 **BRACS**（乳腺癌亚型）大规模数据集。 | 在 BRACS 上的分类准确率显著高于现有方法及病理专家的人工评审。 |
| **[31]** | *Lightweight Combinational Machine Learning Algorithm for Sorting Canine Torso Radiographs* | 设计 **轻量化卷积网络**（融合 AlexNet、Inception、SqueezeNet 思路），用于**犬类胸腔 X‑光片**的视图/解剖部位自动分拣。 | - 参数量低于 SqueezeNet，且在 **
