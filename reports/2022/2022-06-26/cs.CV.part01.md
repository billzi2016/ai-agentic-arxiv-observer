# 2022-06-26 · cs.CV · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑06‑26 cs.CV 当日研究动态报告  
（共 26 篇论文，依据题目与摘要逐条提炼核心贡献、技术要点、实验场景，兼顾科普说明）

---

### Ⅰ. 热点方向概览  

| 方向 | 代表性论文 | 主要技术趋势 |
|------|------------|--------------|
| **稀疏网络/低位宽模型** | [1] Training Your Sparse Neural Network Better with Any Mask<br>[4] CTMQ: Cyclic Training of CNNs with Multiple Quantization Steps | ① 在稀疏子网训练阶段加入 **ghost neuron、skip‑connection、标签与初始化策略**（“ToST”）提升高稀疏度下的准确率；<br>② **多步循环量化**（先逐位降低比特，再用低位模型的权重反向初始化高精度模型）显著提升 1‑bit/2‑bit 模型的 ImageNet 表现。 |
| **模型压缩‑知识蒸馏** | [3] Representative Teacher Keys for Knowledge Distillation | 引入 **注意力驱动的 Teacher‑Key 机制**，在教师‑学生特征相似性约束的基础上过滤无用信息，提升在 CIFAR‑10/100、SVHN、CINIC‑10 等数据集上的分类精度。 |
| **Transformer + 跨模态检索** | [7] RoME<br>[8] Semantic Role Aware Correlation Transformer | 将文本与视频拆解为 **空间、时间、对象（semantic role）** 三层，利用 **Mixture‑of‑Experts Transformer** 或 **Role‑aware Attention** 捕捉多模态内部结构，分别在 YouCook2、MSR‑VTT 上取得 SOTA。 |
| **自监督音‑视同步学习** | [2] Exploiting Transformation Invariance/Equivariance | 通过 **数据增强组合** 强制 **变换不变性** 与 **几何等变性**，让音‑视表示能够随视频几何变换同步，显著提升 Flickr‑SoundNet、VGG‑Sound 上的声源定位及检索效果。 |
| **医学/病理图像分析** | [5] Multiple Instance Learning with Mixed Supervision in Gleason Grading | 将 **slide‑level 大标签** 与 **instance‑level 小标签** 融合进 **Transformer‑based MIL**，并用 **随机遮蔽** 抑制不准实例标签噪声，在 SICAPv2 上实现 SOTA。 |
| **生成/增强与视觉质量提升** | [9] Image Aesthetics Assessment Using GAT<br>[10] FingerGAN<br>[13] Non‑Parametric Style Transfer<br>[16] SVBR‑NET | - 利用 **图注意力网络（GAT）** 在保持原始宽高比的特征图上捕捉全局布局，提升 AVA 审美评分；<br>- **FingerGAN** 把潜在指纹增强视作受 **FOMFE** 约束的生成任务，直接优化指纹骨架与方向场；<br>- **非参数 Style Transfer** 通过 **精确分布匹配层** 完全复制目标风格的统计分布；<br>- **SVBR‑NET** 用双编码‑解码结构并接受外部估计的空间变焦模糊图，实现非均匀失焦去模糊。 |
| **目标检测 / 视频异常 / 轨迹定位** | [11] Woodscape Fisheye Object Detection<br>[12] Video Anomaly Detection via Enhanced ST‑Memory<br>[14] Video Activity Localisation with Uncertainties<br>[18] AFT‑VO | - **Fisheye 检测** 赛题首创直接在畸变图像上训练，突破传统去畸变前置；<br>- 基于 **双向 Conv‑LSTM + 高阶记忆交换** 的预测网络，加入注意力模块提升异常帧检测；<br>- **Elastic Moment Bounding (EMB)** 通过 **Guided Attention** 动态调节活动边界，容忍标注时间不确定性；<br>- **AFT‑VO** 采用 **Mixture Density Network + 异步 Transformer** 融合多摄像头姿态分布，实现对 nuScenes、KITTI 的鲁棒 VO。 |
| **自监督/对比聚类** | [15] Vision Transformer for Contrastive Clustering (VTCC) | 将 **ViT + Convolutional Stem** 兼容的特征编码与 **实例‑层/全局‑层对比学习** 结合，直接输出聚类标签，在 8 个图像数据集上稳定超越现有自监督聚类方法。 |
| **多视角特征增强** | [17] Multi‑view Feature Augmentation with Adaptive CAM | 通过 **AdaCAM**（轻量 1×1 卷积）在特征图上自适应抽取多视角局部特征并集成，显著提升分类鲁棒性。 |
| **三维重建与单摄像头3D追踪** | [19] Nonwatertight Mesh Reconstruction<br>[20] Szloca | - 将 **非水密网格** 重建建模为 **3D 体素分割**，在点云上检测表面区域；<br>- **Szloca** 利用传统视觉几何 + 深度学习的混合方案，仅凭单目 RGB 即估计 **Z‑depth** 与姿态，实现交互艺术场景中的全局 3D 追踪。 |
| **科学计算（Cryo‑EM）聚类** | [21] Probabilistic PolarGMM | 在 **Fourier‑Bessel PCA** 基础上加入平移漂移，使用 **极坐标 Gaussian Mixture Model + EM** 实现对极度噪声投影的软聚类，相比 EMAN2、RELION 在对齐误差上有明显优势。 |
| **鲁棒/自愈网络** | [22] Self‑Healing Robust Neural Networks via Closed‑Loop Control | 将 **闭环控制**（基于 Pontryagin Maximum Principle）嵌入已训练网络；在推理时实时检测/纠正攻击导致的错误，且不需要事先了解攻击类型，在多种扰动下提升分类 margin。 |
| **增量学习（无数据）** | [25] Class Impression for Data‑free Incremental Learning | 通过 **模型驱动的合成数据（Class‑Impression）** 代替原始样本；配合 **余弦归一 CE、margin loss、intra‑domain 对比损失**，在 11 062 条心脏超声序列上显著降低灾难性遗忘。 |
| **零样本学习 + 神经符号** | [26] PROTO‑LTN | 在 **Logic Tensor Networks** 中把每类的 **isOfClass** 谓词统一为 **原型距离**，大幅压缩参数并自然支持 **few‑/zero‑shot** 场景，在 GZSL 基准上匹配或超越传统嵌入式方法。 |

---

### Ⅱ. 方向深度解读  

#### 1. 稀疏网络训练与低位宽量化  
- **核心问题**：传统稀疏/量化网络采用与 dense 网络相同的训练流程，导致高稀疏率或极低比特时性能大幅下降。  
- **ToST（[1]）**：提出 **“ghost neuron”**（在稀疏层前插入暂时完整的神经元）和 **“skip‑connection”** 以在早期阶段提供更丰富的梯度信息；同时 **修改初始化** 与 **标签扰动**（如软标签）帮助网络在稀疏结构上更快收敛。实验覆盖 CIFAR‑10/100、TinyImageNet 多种网络（ResNet、VGG、MobileNet），在 90%+ 稀疏率下仍比基线提升 2‑5%。  
- **CTMQ（[4]）**：提出 **多循环多步量化**：先用 8‑bit → 4‑bit → 2‑bit → 1‑bit 逐步降低位宽，每一步以上一层的已训练权重做初始化；随后 **逆向循环**（低位模型训练完后再用其权重初始化更高位模型）形成 “循环”。在 ImageNet 上，二值化 ResNet‑18 的 Top‑1 提升 5.80%，Top‑5 提升 6.85%。  
- **趋势**：稀疏/量化研究已从“**剪枝‑再训练**”转向 **训练策略层面的深度定制**，尤其是针对极端稀疏/低位宽的 **梯度信息恢复** 与 **阶段式知识转移**。

#### 2. 知识蒸馏的注意力过滤  
- **RTK（[3]）**：传统 KD 只匹配教师‑学生特征图的整体相似度，容易把噪声信息也搬运过去。RTK 先用 **注意力机制** 计算教师特征中的 **代表性关键（Teacher Keys）**，再只对这些关键对应的学生特征进行相似性约束，过滤冗余信息。实验在 ResNet、WideResNet 上对 CIFAR‑10/100、SVHN、CINIC‑10 均得到 0.5%‑1% 的准确率提升。  
- **趋势**：随着模型压缩需求升级，**精细化信息筛选** 已成为提升蒸馏效率的关键。

#### 3. Transformer 与跨模态检索  
- **RoME（[7]）** 与 **Semantic Role Aware (SRA) Transformer（[8]）** 共同点：把 **文本** 与 **视频** 明确拆分为 **空间、时间、对象** 三类语义角色，然后在每个角色内部以及跨角色之间使用 **Mixture‑of‑Experts** 或 **Role‑aware Attention** 进行交互。  
- **优势**：避免仅用全局向量导致的细粒度信息丢失，同时不必为每个角色单独预训练大规模模型。实验在 YouCook2、MSR‑VTT 上取得 **mAP、R@1、R@5** 的显著提升。  
- **趋势**：**角色层次化建模** 正成为检索、描述等多模态任务的主流思路，配合大规模预训练的 **Transformer** 可以在不依赖额外视觉标签的情况下捕获细粒度语义。

#### 4. 自监督音‑视同步学习  
- **方法亮点**：系统化分析 **数据增强** 对音‑视对齐的影响，提出 **两大原则**：① **变换不变性**（无论对视频做怎样的几何变换，音频对应的表示应保持不变）；② **几何等变性**（视频变换后，声源定位的预测必须随之变换）。通过 **两路网络**（音频、视觉）共享特征空间并在对比学习框架下优化，实验在 **Flickr‑SoundNet** 与 **VGG‑Sound** 上的声源定位错误率下降超过 10%。  
- **趋势**：自监督学习已从 **单模态对比** 向 **多模态协同约束** 迈进，**几何一致性** 成为提升跨模态表示的关键技巧。

#### 5. 医学/病理图像的混合监督  
- **Mixed‑supervision Transformer（[5]）**：在传统 **Multiple Instance Learning (MIL)** 框架中加入 **像素级（instance）标签**（数量少且噪声大），并使用 **随机遮蔽** 降低错误标签的负面影响。模型既能利用 slide‑level 的整体诊断信息，又能从局部细胞特征中学习，最终在 **SICAPv2** 上的 Gleason 分级准确率突破前沿。  
- **趋势**：在数据稀缺且标注成本高的医学场景，**混合监督 + Transformer** 正成为提升诊断细粒度的有效路径。

#### 6. 生成式增强与视觉质量提升  
| 任务 | 关键技术 | 实验亮点 |
|------|----------|----------|
| **审美评分** | **Graph Attention Network** + **保持原始宽高比的特征图** | 在 AVA 上的 SRCC、PLCC 均刷新纪录 |
| **指纹增强** | **GAN** + **FOMFE 方向场约束** + **Skeleton‑map 监督** | 在两大公开潜在指纹库上提高识别率 10%+ |
| **风格迁移** | **非参数分布匹配层**（精确匹配高阶统计） | 与 AdaIN、WCT 等方法比，内容保持更清晰、风格相似度更高 |
| **非均匀失焦去模糊** | 双 **Encoder‑Decoder** (图像 + 估计的 blur map) + 多级跳连 | 与多种最新 blur‑估计前端组合均显著提升 PSNR/SSIM |

- **趋势**：从 **全局卷积** 向 **图结构/统计分布匹配** 转变，使模型更好地保留原始图像几何与全局信息。

#### 7. 视频异常、活动定位与视觉里程计  
- **Video Anomaly（[12]）**：在 Conv‑LSTM 自动编码器基础上加入 **双向预测**（前向‑后向）和 **高阶记忆交互**，加强时序规律捕获；额外的 **注意力模块** 让网络聚焦关键区域。三个常用数据集均超过 2% 的 AUC 提升。  
- **Elastic Moment Bounding（[14]）**：对 **时间边界不确定** 的活动进行 **弹性框** 建模，使用 **Guided Attention** 自动寻找帧级端点，使模型在自然视频中对模糊的起止点更容忍。  
- **AFT‑VO（[18]）**：针对 **异步多摄像头** 的 VO 场景，先用 **Mixture Density Network** 给每帧估计 6‑DoF 位置的概率分布，再通过 **Transformer‑based Fusion** （配合 Discretiser 与 Source Encoding）融合不同时间戳的估计，实现在雨雪以及灯光变化下的鲁棒轨迹。  

- **趋势**：**时序不确定性** 与 **多传感器异步** 成为新挑战，**双向/高阶记忆** 与 **Transformer‑fusion** 成为主流解决方案。

#### 8. 对比学习与聚类  
- **VTCC（[15]）**：首次在 **Vision Transformer** 中加入 **卷积 Stem**（小卷积层代替大卷积）以降低对输入尺寸的敏感度；利用 **实例投影头** 与 **聚类投影头** 同时进行 **instance‑level 对比** 与 **global‑level 聚类
