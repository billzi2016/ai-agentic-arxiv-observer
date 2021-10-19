# 2021-10-18 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑10‑18   计算机视觉（cs.CV）每日研究动态报告**  
（共 53 �篇论文，以下内容全部基于摘要，未作任何捏造或推断）

---

## 一、整体概览

本日提交的 CV 论文呈现出 **四大热点**：

1. **少样本 / 弱监督学习**：包括少样本分割、弱监督目标检测、少样本医学分割、少样本姿态学习等。  
2. **多模态与跨域 Transformer**：Visible‑Infrared 人体再识别、跨视图 3D 位姿、跨模态 PAD、跨域情感表情、跨模态视频对抗等。  
3. **3D 生成、渲染与压缩**：NeRF 与风格生成、可微渲染、点云几何压缩、神经隐式映射、点云配准、点云骨架提取等。  
4. **自监督、对抗鲁棒与公平性**：自监督深度估计、对抗视频、对抗隐私/公平、无 RL 视觉导航、无标签微调、噪声自监督去噪等。

此外，**合成数据**（合成指纹、艺术续写、图像合成）和 **新型评估基准**（NYU‑VPR、OGMD、NYU‑VPR）也得到一定关注。

下面按主题进一步展开，概括每篇论文的核心贡献、技术要点、实验场景与数据集，并给出值得关注的趋势。

---

## 二、少样本 / 弱监督学习

| 编号 | 题目 | 任务 | 关键方法 | 主要数据集 & 结果 |
|------|------|------|----------|-------------------|
| **[1]** | *Uncertainty‑Aware Semi‑Supervised Few Shot Segmentation* | Few‑shot 语义分割 | **半监督**：在未标记图像上抽取 **prototype**，并借助 **不确定性引导的伪标签** 进行过滤；元学习网络同时预测分割与不确定性；推理时融合 support 与未标记图像的 prototype。 | PASCAL‑5ⁱ、COCO‑20ⁱ；显著提升 SOTA（未给出具体数值）。 |
| **[10]** | *Discovery‑and‑Selection: Towards Optimal Multiple Instance Learning for Weakly Supervised Object Detection* | WSOD（弱监督目标检测） | **DS‑MIL**：在 MIL 框架中通过 **注意力模块** 获得更丰富上下文；**selection module** 挑选高价值提议；假设最优解隐藏在局部极小点，采用多局部极小点搜索并选取。 | 常用 WSOD benchmark（如 PASCAL VOC），实现 SOTA。 |
| **[27]** | *A Unified Framework for Generalized Low‑Shot Medical Image Segmentation with Scarce Data* | 医学图像少样本分割（1‑/few‑shot） | **基于距离度量学习（DML）** 的统一框架；学习每类的 **多模态混合表示**，并用 **余弦距离** 做像素级预测；引入 **自适应混合系数** 强调最匹配的模式。 | 脑 MRI 与腹部 CT；在仅 1 张训练样本时 Dice 达 81%/69%（U‑Net 为 52%/31%）。 |
| **[34]** | *Learning multiplane images from single views with self‑supervision* | 单视图到多平面图（MPI）学习，用于新视角合成 | **CycleMPI**：循环自监督训练，不依赖立体对；用 **自循环一致性** 学习 MPI 表示；在 RealEstate10K、Mannequin Challenge 上实现零样本（zero‑shot）视图合成。 | 仅使用 18k 合成图像训练，达与 SOTA 竞争的水平。 |
| **[33]** | *Ortho‑Shot: Low Displacement Rank Regularization with Data Augmentation for Few‑Shot Learning* | 少样本分类 | **低位移秩（LDR）正则化**：在卷积层引入 DBT（doubly‑block toeplitz）结构，实现 **正交约束**；配合 **support / query / task 级数据增强** 缓解过拟合。 | miniImageNet、CIFAR‑FS、Stanford Cars；相较 SOTA 提升约 5%。 |
| **[31]** | *Understanding Dimensional Collapse in Contrastive Self‑supervised Learning* | 对比自监督表示学习 | 通过理论分析指出 **对比学习同样会出现维度坍缩**；提出 **DirectCLR**，直接在 **无投影头** 的空间上优化对比损失。 | ImageNet：DirectCLR 超越 SimCLR（带线性投影头）表现。 |
| **[32]** | *FAST3D: Flow‑Aware Self‑Training for 3D Object Detectors* | 3D LiDAR 检测的自监督域适应 | 利用 **scene flow** 进行时序传播，构建 **基于流的一致性多目标跟踪**，生成高质量伪标签后再训练。 | 从 KITTI 预训练模型到 Waymo Open Dataset，显著提升。（具体数值未给出） |
| **[36]** | *HRFormer: High‑Resolution Transformer for Dense Prediction* | 高分辨率密集预测（姿态、分割） | 将 **HRNet** 的并行多分辨率结构与 **局部窗口自注意力** 结合；在 FFN 中加入卷积实现跨窗口信息交互。 | COCO 人体姿态 AP 提升 1.3，参数减少 50%，FLOPs 降 30%。 |
| **[41]** | *TLDR: Twin Learning for Dimensionality Reduction* | 降维（无监督） | 把 **自监督对比学习** 框架迁移到降维任务；利用最近邻对构造样本对，使用 **冗余降低 loss** 学习编码器。 | 在 ROxford、ImageNet 上相较 PCA 取得 +4% mAP，DINO 维持或提升。 |
| **[47]** | *Unsupervised Finetuning* | “无标签”微调 | 两大策略：**稀疏源数据重放**（把少量源数据混入目标数据）和 **数据混合**（提升目标数据密度），帮助保持源模型的表征能力。 | 在多个目标数据集上均超越 naïve 无监督微调。 |

**共性与趋势**  
- **不确定性/伪标签过滤**（[1]）与 **流/时序一致性**（[32]）是提升弱标签质量的主要手段。  
- **元学习/距离度量**（[27]）和 **正交低秩约束**（[33]）在少样本情形下通过约束学习空间结构，缓解过拟合。  
- **自监督循环/对比**（[34]、[31]、[41]）成为少样本新范式，强调无需额外标注即可学习跨视图或跨域一致性。  

---

## 三、多模态 / 跨域 Transformer 与跨模态对齐

| 编号 | 题目 | 关注的模态 | 方法亮点 |
|------|------|------------|----------|
| **[5]** | *CMTR: Cross‑modality Transformer for Visible‑infrared Person Re‑identification* | 可见光 ↔ 红外 | 引入 **模态 Embedding** 与 **Token Embedding** 融合；设计 **modality‑aware enhancement loss** 减少类内距离、增大类间距离；首次在 ReID 中使用 Transformer。 |
| **[13]** | *Differentiable Rendering with Perturbed Optimizers* | 3D 场景 ↔ 2D 渲染 | 通过 **随机平滑（perturbed）优化** 将渲染过程视为噪声平滑的优化器；提出 **方差降低** 与 **自适应平滑**；在 6D 姿态估计、网格重建上优于光滑近似的 SOTA。 |
| **[14]** | *Asymmetric Modality Translation For Face Presentation Attack Detection* | RGB ↔ 深度/红外（双模态） | **不对称模态翻译**：把单模态图像翻译至另一模态后再融合；使用 **PLGF** 进行光照归一化；对抗训练通过 **discriminator** 判别真实/伪造。 |
| **[22]** | *Sub‑bit Neural Networks* | 二值网络（权重） | 观察 **二值卷积核在子集内聚集**；提出 **kernel‑aware 采样 + 精细化优化**，在 Kernel 子空间做二值化；在 ImageNet 上 ResNet‑18/34 达到 0.56‑bit 权重，且仅略有精度下降。 |
| **[23]** | *Finding Strong Gravitational Lenses Through Self‑Attention* | 天文图像（光学） | 基于 **自注意力编码器** 替代 CNN，训练 21 个自注意力模型和 5 个 CNN；在 Bologna Lens Challenge 上在 TPR₀、TPR₁₀ 上显著超过 CNN。 |
| **[24]** | *Color Image Segmentation Using Multi‑Objective Swarm Optimizer and Multi‑level Histogram Thresholding* | 彩色图像分割 | 将 **Kapur entropy + Otsu** 组合为向量目标函数；采用 **MOPSO、MOGWO、MSSA、MOALO** 多目标群智能优化；在 3D 颜色直方图上一次性得到全通道阈值。 |
| **[35]** | *Mesh Convolutional Autoencoder for Semi‑Regular Meshes of Different Sizes* | 半规则网格（几何） | 将所有网格转为 **半规则**（局部规则化）结构，统一 **空间卷积 + 层级池化**；跨不同数据集训练一次即可；重建误差比 SOTA 低 50%。 |
| **[36]** | *HRFormer*（已列） | — | — |
| **[38]** | *Don’t Judge Me by My Face: An Indirect Adversarial Approach to Remove Sensitive Information From Multimodal Neural Representation in Asynchronous Job Video Interviews* | 视频（人脸） + 敏感属性 | **间接对抗**：通过让网络 **无法定位面部** 来去除性别、种族等信息；无需收集任何敏感标签。 |
| **[42]** | *No RL, No Simulation: Learning to Navigate without Navigating* | 场景导航（图像） | **自监督** 仅利用 **被动漫游视频** 学习图像‑Goal 导航；完全不使用 RL、模拟器或地图。 |
| **[48]** | *TransFusion: Cross‑view Fusion with Transformer for 3D Human Pose Estimation* | 多视角 2D 姿态 → 3D 位姿 | **统一 Transformer** 融合当前视图与相邻视图；使用 **epipolar field** 进行 3D 位置编码；在 Human3.6M、Ski‑Pose 上 MPJPE 25.8 mm，参数仅 5 M。 |
| **[51]** | *Dynamic Feature Alignment for Semi‑supervised Domain Adaptation* | 跨域（有少量目标标签） | 将目标特征对齐至 **动态类原型** 而非 batch‑level；通过原型更新避免类不平衡带来的偏差；在 DomainNet、Office‑Home 上显著提升。 |

**共性与趋势**  
- **显式模态嵌入 + 对齐损失**：CMTR、CMTR、Dynamic Feature Alignment 等均通过在 Transformer 的 token 之前加入模态/类别嵌入，实现跨模态信息的统一表示。  
- **自注意力/Transformer 替代 CNN**：在天文引力透镜、跨视图姿态、视频对抗、防隐私等任务中，**Self‑Attention 编码器** 展现出更好的跨域泛化与对齐能力。  
- **跨模态翻译与融合**（[14]）提供了 **不对称** 的信息互补路径，适合 **跨域攻击防御** 与 **跨模态 PAD**。  

---

## 四、3D 生成、渲染、压缩与映射

| 编号 | 题目 | 任务 | 关键技术 |
|------|------|------|----------|
| **[3]** | *StyleNeRF: A Style‑based 3D‑Aware Generator for High‑resolution Image Synthesis* | 高分辨率 3D‑一致图像合成 | **NeRF + StyleGAN** 框架；低分辨率体渲染后 2D **上采样**；多项 **上采样正则化** 与 **新 loss** 保证 3D 连贯性；支持相机姿态控制、风格混合、语义编辑。 |
| **[13]** | *Differentiable Rendering with Perturbed Optimizers* | 可微渲染 | 通过 **随机扰动优化** 把渲染视为扰动的最优化问题；方差降低、自动平滑参数调节；在 6D 姿态、网格恢复任务中优于光滑近似。 |
| **[15]** | *Patch‑Based Deep Autoencoder for Point Cloud Geometry Compression* | 点云几何压缩（有损） | **分块** 方式对点云进行 **patch‑wise** 编码/解码；使用 **局部重建 loss** 逼近全局最优；在低码率下 RD 曲线领先 SOTA，且点数保持不变。 |
| **[17]** | *Deep Models with Fusion Strategies for MVP Point Cloud Registration* | 点云配准（MVP Challenge 2021） | **两模型融合**：ROPNet + PREDATOR；自定义 ensemble 策略。取得 Rot\_Error=2.965°, Trans\_Error=0.026 m、MSE=0.078 的第二名成绩。 |
| **[18]** | *SynCoLFinGer: Synthetic Contactless Fingerprint Generator* | 合成无接触指纹 | 将 **SFinGe** 生成的纹线与 **捕获、主体、环境模型** 组合，生成可调质量的无接触指纹；通过 **NFIQ 2.0** 与 SOTA 识别系统验证相似度。 |
| **[20]** | *Domain Generalisation for Apparent Emotional Facial Expression Recognition across Age‑Groups* | 跨年龄情感表情 | 对比多种 **Domain Generalisation
