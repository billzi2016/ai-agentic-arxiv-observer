# 2020-09-28 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑09‑28 计算机视觉（cs.CV）每日研究动态报告**  
*共收录 39 篇论文（第 1/1 部分）*  

---

## 一、热点方向概览

| 序号 | 关键词（热点） | 涉及篇数 | 典型代表 |
|------|----------------|----------|----------|
| 1 | **高效低功耗网络**（二值化、加法网络、整数训练） | 5 | Rotated Binary Neural Network、Kernel Based Progressive Distillation for Adder Neural Networks、NITI、aLRP Loss、EvolGAN（进化式 GAN） |
| 2 | **视频 / 事件感知**（帧插值、动作识别、事件相机） | 6 | AIM 2020 Challenge on Video Temporal Super‑Resolution、Event‑based Action Recognition、Learning to Stop (VLN)、PERF‑Net、Learning to Adapt Multi‑View Stereo、Learning to Detect Objects with a 1 MP Event Camera |
| 3 | **长尾/类别不平衡学习** | 4 | Long‑Tailed Classification by Keeping the Good and Removing the Bad Momentum Causal Effect、Distribution Matching for Crowd Counting、Addressing Class Imbalance in Scene Graph Parsing、RRPN++（带识别分支的文本检测） |
| 4 | **多模态／多流融合**（姿态、光流、RGB、深度） | 2 | PERF‑Net、Learning to Stop (VLN) |
| 5 | **元学习 / Few‑Shot 迁移** | 2 | RS‑MetaNet、Learning to Adapt Multi‑View Stereo (MAML) |
| 6 | **医学/安全/工业视觉** | 5 | Trainable Structure Tensors for Baggage Threat Detection、Fully Automated Left Atrium Segmentation、Driver Drowsiness Classification、Texture Memory‑Augmented Deep Patch‑Based Image Inpainting、Fast Gravitational Approach for Rigid Point Set Registration |
| 7 | **新数据集/基准** | 4 | REDS_VTSR、1 MP Event Camera Detection Dataset、CAT STREET（东京街头时尚档案）、Afro‑MNIST |
| 8 | **新颖损失/学习目标** | 4 | Distribution Matching for Crowd Counting (OT + TV)、aLRP Loss、Contrasting Cross‑Entropy + Scorer (Scene Graph)、Contrastive loss in MRFGAT (point cloud) |
| 9 | **传统/深度融合** | 2 | Texture Memory‑Augmented Image Inpainting、Segmentation and Analysis of a Sketched Truss Frame |
| 10| **可解释/细节保真** | 2 | Interpretable Detail‑Fidelity Attention Network for Single Image Super‑Resolution、Fast Gravitational Approach (物理驱动） |

> **总体趋势**：2020 年 9 月底，计算机视觉研究继续在 **“高效算力”** 与 **“跨模态/时间感知”** 两条主线并进。大量工作围绕 **低位宽 / 整数计算**（二值、加法、纯整数训练）展开，力求在边缘设备上实现几乎不失精度的实时性能；与此同时，**视频与事件相机** 技术日益成熟，帧插值、动作识别以及基于高分辨率事件流的目标检测成为热点。长尾分布与类别不平衡仍是大规模视觉学习的瓶颈，因果推断、优化传输距离等新理论被引入以解释并改进现有方法。元学习与少样本学习开始在遥感、立体视觉等任务上落地，显示出对 **跨域适应** 的强烈需求。  

---

## 二、代表性工作按方向详细解读

### 1. 高效低功耗网络  

| 蛋号 | 关键贡献 | 方法要点 | 任务/数据集 | 实验结果 |
|------|----------|----------|--------------|----------|
| **[4] Kernel Based Progressive Distillation for Adder Neural Networks** | 提出 **PKKD**，通过核空间对齐 CNN 与 ANN 的特征/权重，缓解 $\ell_1$‑norm 产生的梯度不准问题。 | 同时训练相同结构的 CNN（教师）和 ANN（学生）；采用核函数在高维空间匹配分布；逐层、逐阶段进行蒸馏。 | ImageNet (ResNet‑50 同构结构) | ANN‑50 Top‑1 76.8%，比 ResNet‑50 高 0.6%。 |
| **[6] Rotated Binary Neural Network (RBNN)** | 首次关注 **角度偏差**（angular bias）对二值化误差的影响，引入 **双旋转**（bi‑rotation）矩阵以对齐权重方向。 | 每个 epoch 开始将全精度权重旋转至二值化方向；学习两个小矩阵而非大矩阵；可实现约 50% 权重翻转以提升信息量。 | CIFAR‑10、ImageNet | 在多项基线 BNN 上显著提升（具体数值未披露），实现 SOTA。 |
| **[9] NITI: Training Integer Neural Networks Using Integer‑only Arithmetic** | 完全 **整数‑only** 的训练框架，包括 **伪随机舍入** 与 **整数交叉熵** 反向传播。 | 参数、激活、梯度均存储为整数；采用 8‑bit 整数在 GPU 上完成前向/反向；对 ImageNet 使用 16‑bit 累加。 | MNIST、CIFAR‑10、ImageNet | 与 FP32 基准几乎等效；在 MNIST/CIFAR‑10 上几乎无精度损失；ImageNet 采用 16‑bit 累加仍保持竞争力。 |
| **[34] A Ranking‑based, Balanced Loss Function (aLRP) for Object Detection** | 将 **AP‑Loss** 的 ranking 思想扩展到 **定位** 与 **分类** 双任务，形成 **aLRP**，仅需 1 个超参数。 | 依据 LRP 度量构造可微分排序损失；自然平衡正负样本；对定位与分类共同优化。 | COCO | 在 COCO 上提升约 5 AP，达到 48.9 AP，超越所有单阶段检测器。 |
| **[22] EvolGAN: Evolutionary Generative Adversarial Networks** | 引入 **质量评估器 + 演化搜索** 在 GAN 潜空间进行 **后处理**，在小规模、困难数据集上提升生成质量。 | 通过进化算法在潜空间寻找高质量样本；不改变原始生成器结构，保持多样性。 | Cats、FashionGen、Horses、Artworks、Face (baseline) | 人类偏好率分别为 83.7%、74.0%、70.4%、69.2%（相较于原 GAN），显著提升。 |

**解读**：这几篇工作共同展示了 **“从硬件到算法的协同设计”** 趋势：通过 **蒸馏、旋转对齐、整数化** 等手段，降低硬件需求（加法、二值、整数）而不显著牺牲精度。同时，引入 **排序/平衡损失** 与 **演化搜索** 为模型提供更细粒度的优化目标，提升了检测与生成任务的质量。

---

### 2. 视频 / 事件感知  

| 蛋号 | 关键贡献 | 方法要点 | 任务/数据集 | 实验结果 |
|------|----------|----------|--------------|----------|
| **[1] AIM 2020 Challenge on Video Temporal Super‑Resolution** | 第二届 **VTSR** 挑战赛，使用 **REDS_VTSR**（手持摄像机）数据集，推动 **15 fps → 30/60 fps** 插值。 | 最优方案采用 **enhanced quadratic video interpolation**（二次插值增强）实现 SOTA。 | VTSR (REDS_VTSR) | 获 5 支队伍参赛；冠军方案在 PSNR/SSIM 上领先其他基线。 |
| **[5] Event‑based Action Recognition Using Timestamp Image Encoding Network** | 将 **事件流** 编码为 **时间戳图像**（2D），使用标准 CNN 进行动作分类。 | 对每个事件生成固定时间窗口的灰度图；网络结构无需专门的事件模型。 | 实际动作数据集（未命名） | 与 RGB 基准持平；在手势识别上达到 SOTA。 |
| **[8] PERF‑Net: Pose Empowered RGB‑Flow Net** | 融合 **姿态渲染流**（将姿态绘制在 RGB 上）作为第三流，配合 **RGB + Optical Flow**，再通过 **蒸馏** 让最终模型在推理时只需 RGB+Flow。 | Pose 流在训练阶段提升特征表达；蒸馏阶段将三流知识压缩至双流。 | 多个人体动作数据集（ActivityNet, Kinetics） | 大幅提升 Top‑1/Top‑5，且推理无需显式姿态估计。 |
| **[10] Learning to Stop (L2Stop) for Urban Vision‑Language Navigation** | 为 **STOP** 动作设计专门的策略模块，使其与前进/转向动作区分开来。 | 在 Touchdown 城市导航数据上加入 STOP 分类分支并使用奖励加权。 | Touchdown (Urban VLN) | SED 提升 6.89%（绝对值），创下新 SOTA。 |
| **[18] Learning to Adapt Multi‑View Stereo by Self‑Supervision** | 将 **MAML** 与 **自监督** 结合，使 MVS 网络在新场景上快速适应。 | 先在大量源域上元学习基参数；在目标域通过自监督（视差一致性）微调。 | 多视图数据集（DTU, Tanks‑and‑Temples）| 跨域适应显著提升，尤其在光照/纹理变化大的场景。 |
| **[29] Learning to Detect Objects with a 1 Megapixel Event Camera** | 首个 **1 MP 事件相机** 大规模检测数据集（14 h 记录，25 M 框），并提出 **循环记忆网络 + 时序一致性损失**。 | 网络内部维护事件序列记忆；无需重建强度图，直接从原始事件流学习。 | 自动驾驶场景（车、行人、二轮车） | 相比 Feed‑forward 事件检测提升显著；在同等条件下接近传统帧基检测器。 |

**解读**：这一块的核心是 **“时间维度的多样化感知”**：从 **低帧率视频补帧**、**事件摄像机的高频感知**，到 **跨模态的姿态/语言/导航**，研究者通过 **新数据集**、**跨流蒸馏**、**自监督+元学习** 等手段提升时序信息的利用效率。值得注意的是，**事件相机** 的硬件分辨率、数据集规模和直接从原始事件学习的框架已进入实用阶段。

---

### 3. 长尾 / 类别不平衡学习  

| 蛋号 | 关键贡献 | 方法要点 | 任务/数据集 | 实验结果 |
|------|----------|----------|--------------|----------|
| **[2] Long‑Tailed Classification by Keeping the Good and Removing the Bad Momentum Causal Effect** | 构建 **因果推断框架**，解释 **SGD momentum** 在长尾分类中的双重作用（有益/有害），并通过 **因果干预** 与 **反事实推理** 消除“坏”因果。 | 将 momentum 视为混杂变量；训练时干预消除其负面影响，推理时使用反事实校正。 | Long‑tailed CIFAR‑10/‑100、ImageNet‑LT、LVIS | 在三大基准上均刷新 SOTA。 |
| **[7] Distribution Matching for Crowd Counting (DM‑Count)** | 抛弃高斯平滑标注，改用 **Optimal Transport (OT)** 对预测密度图与真实标注进行 **分布匹配**，并加入 **Total Variation (TV)** 正则。 | OT 直接度量归一化密度分布相似度；TV 稳定训练；理论上给出更紧的泛化误差界。 | UCF‑QNRF、NWPU、ShanghaiTech、UCF‑CC50 | MAE 下降约 16%（在 QNRF + NWPU 上超 SOTA），整体排名第一。 |
| **[23] Addressing Class Imbalance in Scene Graph Parsing** | 设计 **Contrasting Cross‑Entropy**（抑制常见关系、提升稀有关系）与 **Scorer**（基于图像+关系特征的排序模块）。 | 通过对常见关系的对比梯度削弱其影响；Scorer 在推理阶段进行关系置信度重排。 | Visual Genome (Scene Graph) | 召回率提升显著，尤其对稀有关系检测有明显改善。 |
| **[11] RRPN++: Guidance Towards More Accurate Scene Text Detection** | 在 **RRPN** 基础上加入 **Anchor‑free Pyramid Proposal Network (APPN)**、检测+识别双分支以及 **联合过滤**（识别分支帮助筛除假正例）。 | 第一阶段使用 anchor‑free 提案，降低数量并加速；第二阶段多任务学习提升定位与识别协同。 | ICDAR‑2015、ICDAR‑2013、Total‑Text 等 | F‑measure 提升约 6%（ICDAR‑2015），并显著加速推理。 |

**解读**：这几篇论文共同说明 **长尾/不均衡** 已超越单纯的 **重加权/重采样**，转向 **因果分析、分布匹配、对比损失** 等更具理论支撑的方式。尤其是 **[2]** 用因果图解释动量对 tail 类的负面影响，为以后 **优化器设计** 提供新视角；**[7]** 用 **OT** 彻底改变了密集标注的训练范式。

---

### 4. 多模态 / 多流融合  

| 蛋号 | 关键贡献 | 方法要点 | 任务 | 数据集 |
|------|----------|----------|------|--------|
| **[8] PERF‑Net** | 引入 **Pose** 渲染流，使用 **蒸馏** 将三流知识压缩至 RGB+Flow 双流，推理时无需显式姿态估计。 | Pose 渲染通过关键点绘制在 RGB 图上；蒸馏阶段使用 KL 散度使学生学习教师的特征分布。 | 人体动作识别
