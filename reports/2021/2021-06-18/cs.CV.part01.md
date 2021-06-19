# 2021-06-18 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑18 cs.CV 当日研究动态报告**  
（共 46 篇论文，按研究主题聚类并给出详细摘要解读，兼顾科普与技术深度）  

---

## Ⅰ. 热点概览

| 方向 | 关键技术词 | 代表性论文（篇号） | 研究动机 |
|------|-----------|-------------------|----------|
| **模型压缩与高效推理** | Grow‑and‑Prune、Graph Filtering、量化、Vision‑Transformer 正规化、RANSAC 加速 | 1、5、6、7、15、16、20、34、36、45 | 计算/存储资源受限的移动、嵌入式平台迫切需要在不显著牺牲精度的前提下，把大模型“瘦身”。 |
| **数据不平衡与少样本生成** | Rare‑class Sample Generator（RSG） | 2 | 现实数据集常出现长尾分布，稀有类别学习困难。 |
| **医学影像与不确定性建模** | LGE‑MRI、Alpha‑Matte、Medical Matting | 3、8 | 病灶边界模糊、标注成本高，传统二值掩码不足以表达结构信息。 |
| **对抗鲁棒性 & 物理攻击** | One‑pixel attack、光学相位调制 | 4、9 | 研究者希望了解网络在像素层面的弱点，并探索从光学层面直接制造攻击的可行性。 |
| **自监督 / 对比学习** | Contrastive Learning、Prototype Generation、Residual Contrastive Learning | 11、22、23、29 | 通过无标签或弱标签信号学习通用特征，提升异常检测、游戏表示、图像恢复等任务。 |
| **多视角/多模态聚类与表示** | Graph‑Filtering、Subspace Clustering、SMVSC | 5、6 | 原始特征往往难以直接划分子空间，图平滑为聚类提供“友好”表示。 |
| **三维感知与几何重建** | Shape‑Prior Sampling、Analytic Marching、Multi‑View Stereo (MVS)、VSAC | 17、19、46、34 | 高精度且实时的 3D 检测/重建仍是自动驾驶、AR/VR 的瓶颈。 |
| **视频理解与时空预测** | 多粒度特征、跨流原型对比、Transformer‑TAD、早期事故预测 | 12、18、25、29、32、37 | 需要捕捉长时序、跨模态信息，以实现情感预测、动作识别、事故预警等。 |
| **跨模态检索 & 语义对齐** | BERT‑视觉融合、Spatio‑Temporal Transformer | 30、22 | 将自然语言与视觉信号统一嵌入空间，实现车辆检索、游戏通用视觉编码。 |
| **用户意图驱动的检测** | Query‑Modulation、边界‑实例分割、文档定位 | 15、33、35 | 在资源受限设备上，需要把用户显式需求（查询）或文档结构信息注入检测/定位网络。 |
| **行为/姿态分析与安全驾驶** | 虚拟交通车道、基于姿态的距离估计、事故提前感知 | 10、32、39、40 | 将视频/姿态信息转化为速度、距离、风险分数，为智慧交通提供实时决策依据。 |
| **专用应用与评估** | 光污染去除、动物 ID、皮肤色度度量、焊接缺陷检测 | 21、41、43、31 | 面向特定行业或公平评估的实用系统，展示了 CV 技术在真实场景的落地路径。 |

---

## Ⅱ. 代表性工作深度解读

### 1. 模型压缩与高效推理  

| 论文 | 主要贡献 | 方法细节 | 实验/结果 | 科普说明 |
|------|----------|----------|----------|----------|
| **[1] Effective Model Sparsification by Scheduled Grow‑and‑Prune** | 首次提出 **GaP**（Grow‑and‑Prune）框架，无需先训练密集模型即可得到高稀疏度网络。 | 交替 **“生长”**（把选定层恢复为密集）+ **“剪枝”**（再恢复稀疏），循环若干 epoch。支持层级非均匀稀疏。 | 在 ImageNet 上 ResNet‑50 达 **90%** 非均匀稀疏仍保持 **77.9% top‑1**（比前 SOTA 高 1.5%），同样在目标检测、3D 分割等任务上保持或超越密集模型。 | 想象把网络的“血管”先长出密集枝叶，再剪掉无用枝桠，循环“修剪”，使网络轻量且不失功能。 |
| **[5] Towards Clustering‑friendly Representations: Subspace Clustering via Graph Filtering** | 用 **低通图滤波** 产生“平滑”特征，使原始数据在子空间上更易分离。 | 构建相似度图 → 拉普拉斯矩阵 → 低通滤波（保留低频） → 直接用于子空间聚类 (SSC、LRR 等)。 | 在图像 (CIFAR‑10/100) 与文档 (Reuters) 数据集上比最先进子空间聚类提升 2‑4%，且与深度子空间聚类性能相当。 | 把数据点看成网络节点，滤波类似“把相似邻居的颜色混合”，让同类点颜色更相近，分类更简单。 |
| **[6] Smoothed Multi‑View Subspace Clustering** | 将 **图滤波** 拓展到 **多视图**，每个视图独立平滑后再联合子空间聚类。 | 对每个视图构图 → 低通滤波 → 融合视图的平滑特征 → 传统 MSC (e.g., Co‑regularized) 求解。 | 在 UCI 多视图基准(Handwritten, Reuters) 上超越最新多视图聚类方法 1‑3% 错误率。 | 多种“摄像头”拍同一对象，先把每种视图内部的噪声抹掉，再一起进行聚类，效果更稳。 |
| **[7] Quantized Neural Networks via \{-1,+1\} Encoding Decomposition and Acceleration** | 将量化权重 **{-1,+1}** 解耦为 **多分支二值网络**，实现 **XOR / Bit‑count** 完全硬件友好。 | 每层权重分解为若干二值子网络 → 并行 XNOR 加速 → 可自由选择编码位宽 (1‑bit, 2‑bit …)。 | 在 ImageNet 上 2‑bit 版本保持 **78% top‑1**（与 8‑bit 基准相差 <1%），且在 FPGA/ASIC 上实现 5‑10×加速。 | 类似把彩色图像拆成若干黑白层，硬件只需要非常快的位运算就能恢复原来信息。 |
| **[15] Advanced Hough‑based method for on‑device document localization** | 在 **CPU/手机** 环境下，使用 **几何不变 Hough 变换 + 边/颜色特征** 实现高精度文档定位。 | 将中心投影模型不变性纳入 Hough 投票；融合 Canny 边缘 + HSV 颜色直方图。 | 在 MIDV‑500 数据集上 **最高** 精度（仅次于 U‑Net），且推理时间 < 30 ms/帧，满足实时需求。 | 把文档看成投影的平面，用“投票”方式找四条边，兼顾边缘与颜色，让手机也能快速定位。 |
| **[16] Equivariance‑bridged SO(2)‑Invariant Representation Learning using Graph Convolutional Network** | **SWN‑GCN** 通过图卷积获得 **旋转等变** 表征，再通过 **全局平均池化** 得到 **SO(2) 不变** 表征，摆脱数据增强。 | 将图像像素映射为 **自加权最近邻图** → GCN 进行特征传播 → GAP 聚合。 | 在 **Rotated MNIST** 与 **Rotated CIFAR‑10**（无任何旋转增强）上分别取得 **99.3%**、**93.5%**，刷新同类方法记录。 | 想象把图像像素连成一张网，网络在网中滚动，学会“旋转后仍是同一个”。 |
| **[20] Training or Architecture? How to Incorporate Invariance in Neural Networks** | 提出 **“归一化轨道”(orbit‑selection)** 方法，使网络在 **任意连续变换**（旋转、缩放）前先 **“逆变换”** 为标准姿态。 | 从输入空间取 **最小/最大**（或其他准则）对应的等价姿态 → 逆变换 → 送入普通网络。 | 在 3D 点云分类（ModelNet40）上实现 **0.3%** 误差提升；在旋转图像分类上高度鲁棒，几乎不受离散化噪声影响。 | 类似把所有可能的姿态统一到“正面”再识别，免去大量数据增强。 |
| **[34] VSAC: Efficient and Accurate Estimator for H and F** | 将 **RANSAC** 推进到 **1‑2 ms** CPU 额度，通过 **独立内点** 概念、一次局部优化、顺序假设验证等技巧。 | - 引入 *independent inliers* 限制 –> 更快排除错误模型<br>- 采用 **高斯消元** 快速求解基本矩阵 | 在 **EVD/HPatches/PhotoTourism/Kusvod2** 四大基准上误差与 **MAGSAC++** 持平，却快 **100×**，实现 **实时**（≈1 ms）几何估计。 | 类似在找两张照片的对应点时，用更聪明的“抽样-验证”方式，让 CPU 瞬间就给出准确匹配。 |
| **[36] How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers** | 系统性实验表明 **“增/正则 + 计算”** 能代替 **海量数据**，使 ViT 在 **ImageNet‑21k** 上匹配或超越在 **JFT‑300M** 上的效果。 | 对比 **纯数据规模**、**AugReg**（MixUp+CutMix+RandAug）与 **模型大小/算力** 三维网格。 | 12‑层 ViT‑B/16 在 **21k** 训练后达到 **85.2%**（接近在 300M 上的 85.5%），展示 **算力+正则** 可以弥补数据不足。 | 说明即使没有谷歌级别的数据，只要好好“调味”（数据增强+正则）和多算力，也能训练出强大的 Transformer。 |
| **[45] Patch‑Based Image Restoration using Expectation Propagation** | 通过 **Expectation Propagation (EP)** 近似后验，将 **高维图像恢复** 的贝叶斯推断转化为 **多变量高斯乘积**，实现可并行、可伸缩的去噪/去模糊。 | - 对每个图像块设 **高斯先验*；<br>- EP 迭代传播局部信息，约束协方差结构以降低计算。 | 在 **Gaussian/Poisson 噪声** 的去噪、inpainting、deconvolution 实验中，PSNR 提升 **0.3‑0.8 dB**，且比 MCMC 快 **≥10×**。 | 类似在每块图像上“先猜个大概”，再让各块相互“纠正”，最终得到兼顾速度和不确定性的恢复结果。 |

> **趋势**：*图‑过滤*、*低位二值化*、*自适应稀疏化* 成为压缩领域的热点；RANSAC 与 GCN 等传统几何工具在 CPU 上实现 **毫秒级** 仍是重要方向；Vision‑Transformer 的 **数据/正则** 折中方案说明 “大模型 ≠ 大数据”。  

---

### 2. 数据不平衡与少样本增广  

| 论文 | 亮点 | 方法 | 关键实验 | 科普解释 |
|------|------|------|----------|----------|
| **[2] RSG: A Simple but Effective Module for Learning Imbalanced Datasets** | **Rare‑class Sample Generator (RSG)** 在 **训练阶段** 动态合成稀有类样本；**零额外推理成本**。 | 通过 *随机噪声+条件生成*（类似 GAN 的轻量化）产生少数类图像；可插入任意 CNN 与任意损失函数。 | 在 **Imbalanced CIFAR‑100**、**Places‑LT**, **ImageNet‑LT**, **iNaturalist 2018** 上均取得 **
