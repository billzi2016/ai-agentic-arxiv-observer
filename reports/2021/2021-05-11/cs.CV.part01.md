# 2021-05-11 · cs.CV · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑11 cs.CV 研究动态报告**  
（共 41 篇论文，覆盖无监督域自适应、图像恢复、跨模态理解、视频与时序建模、三维与遥感视觉、隐私安全等多个热点）

---

## 一、整体热点概览

| 热点方向 | 涉及篇数 | 关键技术/关键词 |
|----------|----------|-------------------|
| **无监督/自适应领域迁移** | 5 篇 (1, 3, 21, 26, 31) | 双分类器伪标签、Mean‑Teaching、Attention‑GCN、对比式分布适配、雷达‑相机跨模态标注 |
| **图像/视频恢复与去噪** | 5 篇 (2, 12, 13, 25, 40) | Flow‑Based 可逆网络、金字塔自注意力、风格迁移+KPN、结构‑运动迭代融合、细粒度视频缺帧评测 |
| **跨模态与多模态学习** | 7 篇 (4, 10, 14, 18, 30, 33, 41) | 生成式数据增强、视觉胶囊、图嵌入‑自注意力、VICReg、适应式模态选择、协同组合动作、NeRF/GRAF |
| **少样本/增量学习** | 5 篇 (7, 34, 36, 39, 32) | 隐式时间对齐、贝叶斯程序学习、增量实例分割、空间‑频率特征融合、全局时间对齐+循环一致性 |
| **特定场景的高分辨率/高可信度视觉** | 6 篇 (5, 8, 20, 24, 28, 29) | SAR 统计模型、GAN‑生成陶俑表情、Megapixel 人脸换装、条件卷积车道检测、改进 Mosaic 增强、屏幕‑相机通信 |
| **安全/鲁棒性攻击与防御** | 3 篇 (9, 11, 23) | Gradient Refining、点云后门 MorphNet、实例感知遥感描述 |
| **数据集/基准建设** | 4 篇 (13, 22, 27, 37) | 足球视频可视化、房产多视图评估、手语识别挑战、视频修复诊断基准 |
| **自监督/表征学习** | 2 篇 (18, 38) | VICReg、方向对比预测编码 (CPC) |
| **3D/姿态/全身建模** | 2 篇 (35, 41) | 全身‑面部细节协同、空间神经场（NeRF/GRAF） |

> **总体趋势**：从“单一模态、单任务”向“跨模态、跨视图、跨尺度”的统一学习框架迁移；同时在 **少标注 / 少样本** 场景下，**对齐、伪标签、生成式增强** 成为提升效果的主流手段。图像/视频恢复方向则强调 **可逆模型、金字塔特征与结构-运动协同**，以在低算力或强噪声环境中保持细节。

---

## 二、方向细分及代表性工作

### 1. 无监督域自适应与开放集识别

| 编号 | 题目 | 核心贡献 | 方法亮点 | 评估数据集 |
|------|------|----------|----------|------------|
| **[1]** | *Unsupervised domain adaptation via double classifiers based on high confidence pseudo label* | 提出 **双分类器 DCP**：在 **全局‑中观‑微观** 三层分布上同时对齐类别中心（centroid）与样本‑中心分布；引入 **高置信度伪标签** 过滤链式错误。 | - 同时利用 **centroid 对齐** 与 **样本‑中心对齐**； <br> - 高置信度标记降低噪声累积。 | 数字识别（MNIST、SVHN）和目标识别（Office‑31、DomainNet）。 |
| **[3]** | *Graph Consistency Based Mean-Teaching for Unsupervised Domain Adaptive Person Re-Identification* | 将 **Mean‑Teaching** 与 **图一致性约束 (GCC)** 融合，构建 **教师‑学生多图谱**，捕获 **全体样本关系** 而非仅选取的对比样本。 | - **多教师图融合** 提供更丰富监督； <br> - 对噪声伪标签鲁棒性提升。 | Market‑1501、DukeMTMC‑reID、MSMT17。 |
| **[21]** | *Open Set Domain Recognition via Attention-Based GCN and Semantic Matching Optimization* | 首次在 **开放集域识别** 中引入 **注意力 GCN** 与 **粗‑细语义匹配** 双阶段优化，实现已知类与未知类的共同学习。 | - 注意力中心节点聚焦邻居特征； <br> - 语义匹配从粗到细逐步缩小域差距。 | 多源开放集基准（未公开，论文内部）。 |
| **[26]** | *Semantic Distribution-aware Contrastive Adaptation for Semantic Segmentation* | 通过 **像素级对比损失** 将 **语义分布** 作为对齐目标，实现 **类内聚合、类间分散**；上界推导使得 **无穷对（不相似/相似）** 采样高效。 | - 语义分布是 **全局统计**，对抗像素级噪声； <br> - 与自监督学习融合提升细粒度分割。 | GTA5 → Cityscapes、SYNTHIA、Mapillary Vistas。 |
| **[31]** | *Rethinking of Radar's Role: A Camera‑Radar Dataset and Systematic Annotator via Coordinate Alignment* | **CRUW** 数据集首次提供 **纯雷达 RF 图像** 与同步 **相机 RGB**，配套 **坐标对齐标注系统**，支撑 **雷达仅视角的 3D 目标检测**。 | - 大规模、完整标注的雷达‑相机跨模态数据； <br> - 为雷达的 **分类+定位** 任务奠定基准。 | 新建 CRUW 数据集 (多个驾驶场景)。 |

**共性**：均围绕 **伪标签质量提升**、**跨视图/跨图信息融合** 以及 **分布层级对齐**（全局/中观/微观）展开；在实现上采用 **图神经网络、注意力机制、对比学习** 来增强对噪声的鲁棒性。

### 2. 视觉恢复、去噪与超分

| 编号 | 题目 | 关键技术 | 实验验证 |
|------|------|----------|----------|
| **[2]** | *Disentangling Noise from Images: A Flow‑Based Image Denoising Neural Network* | **可逆流网络 (FDN)** 直接学习噪声‑干净图像的 **联合分布**；通过 **潜变量分离** 实现噪声移除，无需对噪声分布作假设。 | AWGN 合成噪声、遥感图像；在 **真实噪声** 上超越已有方法，参数更少、推理更快。 |
| **[12]** | *EDPN: Enhanced Deep Pyramid Network for Blurry Image Restoration* | **金字塔渐进传输 (PPT)** + **金字塔自注意力 (PSA)**，在 **多尺度** 中共享 **自/跨尺度相似性**，并使用 **空间‑时间注意力** 完成去模糊、超分和去块效应。 | NTIRE 2021 赛事实验；在 **低分辨率** 与 **JPEG 失真** 两个赛道上分别夺冠。 |
| **[25]** | *Let There be Light: Improved Traffic Surveillance via Detail Preserving Night‑to‑Day Transfer* | 使用 **StyleMix** 生成昼夜配对，再用 **Kernel Prediction Network (KPN)** 对 GAN 生成图像做细节修复，**端到端** 训练以适配目标检测任务。 | KITTI‑MOTS、MOTS‑Challenge 中夜间车辆检测，mAP 明显提升。 |
| **[24]** | *CondLaneNet: a Top‑to‑down Lane Detection Framework Based on Conditional Convolution* | 基于 **Conditional Convolution** 的 **自上而下** 检测：先检测车道实例，再对每实例逐行 **动态生成** 车道形状；配合 **循环实例模块 (RIM)** 处理密集／分叉车道。 | CULane、CULane‑Val、Tusimple；F1=78.14、220 FPS，兼具精度与实时性。 |
| **[28]** | *Research on Mosaic Image Data Enhancement for Overlapping Ship Targets* | 改进 **Mosaic** 数据增强，优化读取方式、强化局部特征学习，提升对 **船舶互遮** 场景的鲁棒性。 | 实测在原算法上 **准确率+2.5%**，检测延迟 **‑17%**，多分辨率下稳健性提升 27% 。 |

**共性**：**多尺度特征金字塔**、**可逆/生成式** 以及 **跨域/风格迁移** 成为提升细节保留的主流手段；对 **实时性** 与 **计算资源** 的考虑（如 RIM、KPN）在实际部署中尤为突出。

### 3. 跨模态生成与多模态学习

| 编号 | 题目 | 创新点 | 任务与数据 |
|------|------|--------|------------|
| **[4]** | *Cross‑Modal Generative Augmentation for Visual Question Answering* | 在 **VAE** 框架下学习 **跨模态生成器**，在已观测模态上 **条件生成** 目标模态（如图像），并使用 **生成概率** 评估增强样本置信度，实现 **端到端** 与下游 VQA 联合优化。 | VQA 数据集 (VQA‑2.0)；提升 UpDn 基线至 SOTA。 |
| **[10]** | *Found a Reason for me? Weakly‑supervised Grounded Visual Question Answering using Capsules* | **视觉胶囊** + **查询‑基于选择机制**，在仅使用 VQA 任务数据的情况下实现 **弱监督实体定位**，无需外部检测器。 | CLEVR‑Answers、GQA；显著提升 grounding 计量，保持 VQA 正确率。 |
| **[14]** | *Consistent Multiple Graph Embedding for Multi‑View Clustering* | **多图自编码器 (M‑GAE)**、**多视图互信息最大化 (MMIM)**、**图融合网络 (GFN)** 三模块协同，学习 **跨视图统一表征** 用于聚类。 | 三个公开多视图数据集 (UCI、Caltech‑101‑20、BDGP)。 |
| **[18]** | *VICReg: Variance‑Invariance‑Covariance Regularization for Self‑Supervised Learning* | 引入 **方差正则** 防止表示坍缩；结合 **协方差去相关** 与 **冗余约束**，实现 **显式防坍缩**，可直接嵌入其他自监督框架提升稳定性。 | ImageNet、CIFAR‑10/100、COCO；在多项下游任务中匹配 SOTA。 |
| **[30]** | *AdaMML: Adaptive Multi‑Modal Learning for Efficient Video Recognition* | **自适应模态策略网络** 根据每段视频内容即时决定使用哪些模态，从而在 **保持精度** 的同时 **显著降低计算**（35‑55%）。 | Kinetics‑400、Something‑Something‑V2、Charades、UCF‑101。 |
| **[33]** | *Home Action Genome: Cooperative Compositional Action Understanding* | 新建 **HOMAGE** 多视角、多模态动作数据集；提出 **Cooperative Compositional Action Understanding (CCAU)**，显式建模 **原子动作 + 结构层级**，提升 **少样本** 与 **跨模态** 识别。 | HOMAGE 数据集；在全模态上均有提升，少样本 1‑shot mAP=28.6%。 |
| **[41]** | *Vision‑based Neural Scene Representations for Spacecraft* | 对比 **NeRF** 与 **GRAF** 在**航天器渲染/三维重建**中的表现：NeRF 在高光材质下渲染更逼真，GRAF 在无姿态信息情况下仍能恢复细节。 | ESA SMOS 卫星、CubeSat 模型图像集。 |

**共性**：跨模态 **生成式增强** 与 **注意力/图结构融合** 成为提升 **弱监督定位** 与 **多模态协同** 的关键；**自监督正则**（VICReg）与 **自适应模态调度**（AdaMML）展示了在资源受限或标签稀缺环境下的“智能选择”能力。

### 4. 少样本 / 增量学习

| 编号 | 题目 | 关键创新 | 评估 |
|------|------|-----------|------|
| **[7]** | *Learning Implicit Temporal Alignment for Few‑shot Video Classification* | 通过 **隐式时间对齐**（基于匹配的相似度矩阵）实现 **视频对视频匹配**；加入 **上下文编码** 捕获空间‑通道上下文，配合 **多任务损失** 学习更通用特征。 | Something‑Something‑V2（显著提升）与 Kinetics（竞争性结果）。 |
| **[32]** | *Representation Learning via Global Temporal Alignment and Cycle‑Consistency* | 将 **DTW** 概率化，引入 **可微分对比路径** 与 **循环一致性**，实现跨视频 **全局时间对齐**，用于细粒度动作分类、Few‑shot 学习和视频同步。 | Fine‑grained action、few‑shot、video sync；在多个基准上收益显著。 |
| **[34]** | *One‑shot Compositional Data Generation for Low Resource Handwritten Text Recognition* | 基于 **Bayesian Program Learning (BPL)** 的 **一张样本生成** 框架，可合成 **类人手写体**；合成数据用于训练分割‑自由 HTR 网络，显著提升低资源识别。 | 史料密码手稿、IAM 小样本集；与传统数据增广对比提升 10‑15% 准确率。 |
| **[36]** | *Incremental Few‑Shot Instance Segmentation* | 首个 **增量 Few‑shot** 实例分割框架 **iMTFA**：学习 **实例嵌入** → **类代表向量**，存储向量而非原图；通过 **RoI‑level 余弦相似度** 支持 **无再训练** 增量添加新类。 | COCO 所有类联合评估，显著超越 SOTA，内存需求下降 80%。 |
| **[39]** | *Few‑Shot Learning by Integrating Spatial and Frequency Representation* | 将 **离散余弦变换 (DCT)** 获得的 **频域特征** 与 **空间特征** 融合，构建 **双域特征表示**，在多种 Few‑shot 基线（ProtoNet、RelationNet 等）上提升 2
