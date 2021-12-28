# 2021-12-27 · cs.CV · Part 1/1

> 论文数：38 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑27 cs.CV 研究动态报告**  
（共 38 篇论文，全文基于原始摘要，无任何推测或杜撰）

---

## 1️⃣ 本日热点方向概览

| 热点方向 | 关联论文（序号） | 为什么成为热点 |
|---|---|---|
| **Vision Transformer（ViT）及其高效化** | 3、11、34、20、13（多模态生成中使用 ViT） | ViT 在图像分类、分割、生成等任务上已超越传统卷积网络，但计算/内存成本仍是工业落地的主要瓶颈。本文献围绕 **局部归纳偏置、软 token 剪枝、Reservoir 计算、注意力聚合** 等手段，系统探索“在保持准确率的同时削减 FLOPs 与显存”。 |
| **域通用（Domain Generalization）与鲁棒性** | 5、8、9、12、14、27、28、32、36 | 随着模型在真实环境中面临数据分布漂移，如何在 **未见域** 下保持性能成为核心挑战。文献提出 **对比学习、元学习、简单最大熵增强、结构化全连接分解、跨数据集平衡采样、统一多域语义分割数据集** 等多元方案。 |
| **多模态生成 / 交叉感知** | 13、17、21、22、33 | 视觉、音频、深度、文本等模态的联合建模正从“单模态视觉”向“全感知交互”迁移。尤其是 **Listening‑Head 生成、视觉‑音频注视预测、跨模态图像编辑、基于单目+稀疏 RGB‑D 的自由视点人物捕获**，展示了从“生成”到“交互”完整的技术链。 |
| **轻量化 & 能耗降低** | 11、14、18、34、20 | 面向移动、嵌入式与边缘计算，**参数压缩、加法代替卷积、软剪枝、注意力聚合层** 等手段在保持精度的同时大幅削减能耗。 |
| **少样本 / 元学习** | 8、9、38、32 | **Few‑shot 分类、Few‑shot点云分割、元学习的特征评审、Bag‑of‑Words 监督** 体现了从大数据依赖向“少数据、强先验”转变。 |
| **安全与对抗鲁棒** | 5、7、12、14 | **双重对比学习、事件流对抗攻击、最大熵增强、结构化全连接的稀疏+条件数约束** 为模型在面对高级伪造与噪声时提供了新防线。 |
| **专业应用突破** | 1、4、16、23、24、25、30、35、37 | 包括 **跨视频共摘要、根系参数估计、植被层占有率、深度图场景定位、3D姿态高效标注、姿态平滑、半监督手术视频分割、GPU 加速 Mean‑Shift、加入地理位置信息的深度估计** 等，每篇都在对应行业（媒体检索、林业、农业、医学、AR/VR、自动驾驶）提供了可落地的技术。 |

---

## 2️⃣ 代表性工作详解

下面按照热点方向逐一展开，先概述共性，再对每篇论文给出 **核心贡献、技术要点、实验验证**（对非专业读者提供通俗解释）。

### 2.1 Vision Transformer 及其高效化

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|---|---|---|---|
| **[3] Vision Transformer for Small‑Size Datasets** | 通过 **Shifted Patch Tokenization (SPT)** 与 **Locality Self‑Attention (LSA)** 两个插件，显著提升 ViT 在小数据集（Tiny‑ImageNet）上的表现，摆脱对大规模预训练的依赖。 | *SPT* 在切片之前对每个 patch 做位移，使相邻像素信息更易被捕获；*LSA* 在自注意力中加入局部掩码，增强局部感受野，弥补 ViT 原生的全局偏置不足。 | 在 Tiny‑ImageNet 上整体提升 **+2.96%**，其中 Swin‑Transformer 受益最明显 **+4.08%**。 |
| **[11] ViR: the Vision Reservoir** | 用 **Reservoir Computing** 替代 ViT 的多层 Transformer，显著降低参数（仅 5%‑15%）和显存（20%‑40%），且无需大规模预训练。 | 将图像划分为固定长度 token，直接送入近似全连接的 “reservoir” 网络；通过 **Small‑World 网络特性、Lyapunov 指数、记忆容量** 解释其高效性。 | 在多项图像分类基准（CIFAR‑10/100、ImageNet‑1k 子集）上，ViR 在 **相同或更好** 的准确率下，参数与计算量均大幅下降。 |
| **[34] SPViT: Enabling Faster Vision Transformers via Soft Token Pruning** | 提出 **软 token 剪枝**：通过 **动态多头注意力选择器** 为每张图片自适应挑选信息量少的 token，并将其打包为 “package token” 继续参与后续层计算，避免硬丢弃导致信息缺失。 | 两大创新：① **Attention‑based token selector**（轻量模块）实现实例级 token 重要性评估；② **Soft‑pruning** 把低价值 token 融合进一个统一 token，兼顾计算削减与信息保留。 | 在 ImageNet 上对 DeiT‑T 进行加速，**延迟从 44 ms 降至 26 ms**（约 40% 提速），Top‑1 准确率提升 **0.25%‑4%**，并成功部署至移动端和 FPGA。 |
| **[20] Augmenting Convolutional networks with attention‑based aggregation** | 用 **单层 Transformer 结构** 替代传统全局平均池化，实现非局部信息聚合，同时保持卷积网络的高效性。 | 仅在网络尾部加入 **attention‑based aggregation layer**，输入仍保持原始 patch 分辨率；通过两参数（宽度、深度）即可调节模型规模。 | 在对象分类、分割、检测等多任务上，显著提升 **accuracy‑memory** 取舍；尤其在内存受限场景表现突出。 |

> **趋势解读**：ViT 正在从“一味堆叠自注意力”向 **“局部感知+软裁剪+轻量化”** 方向演进，核心目标是 **降低 FLOPs、显存占用** 同时 **保留全局建模能力**，这为工业落地（移动端、嵌入式）提供了可行路径。

### 2.2 域通用（Domain Generalization）与鲁棒性

| 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|---|---|---|---|
| **[5] Dual Contrastive Learning for General Face Forgery Detection** | 引入 **双层对比学习**（Inter‑Instance 与 Intra‑Instance）使模型捕捉真实‑伪造的细粒度差异，显著提升跨域泛化。 | - **Inter‑ICL**：在全局层面构造 hard 正负实例对； - **Intra‑ICL**：在同一帧内部构造局部区域对，专注于局部伪造痕迹； - **hard sample selection** 进一步强化学习信号。 | 在多种伪造数据集（DeepFakeDetection, FaceForensics++) 上，跨数据集测试性能超越所有同类方法，尤其在未见攻击手法上保持 **>90%** 的检测率。 |
| **[8] Meta‑Learned Feature Critics for Domain Generalized Semantic Segmentation** | 在 **元学习框架** 中加入 **类‑特定特征评审（Feature Critic）**，强制网络学习 **domain‑invariant** 的视觉特征。 | - **Feature Disentanglement**：特征分离网络与评审模块共同优化； - **Class‑specific critic**：对每个语义类单独评估特征的域通用性。 | 在 **Cityscapes、Mapillary Vistas、GTAV** 跨域分割基准上，平均 **mIoU 提升 3‑5%**，比最先进的 DG‑Seg 方法更稳健。 |
| **[9] Few‑Shot Classification in Unseen Domains by Episodic Meta‑Learning Across Visual Domains** | 将 **few‑shot 学习** 与 **跨域元学习** 结合，针对 **未见目标域** 的新类别进行快速适应。 | - 多源同质域的 **episodic meta‑training** 捕获 domain‑invariant 特征； - **Metric‑learning**（如原型网络）用于支持集‑查询集匹配。 | 实验显示：使用 **小规模同质源域** 训练的模型，在目标域上 **优于** 用大规模单一源域训练的模型；详细报告了不同 backbone（ResNet‑18/50、ViT）对性能的影响。 |
| **[12] PRIME: A few primitives can boost robustness to common corruptions** | 提出 **PRIME**：基于 **最大熵变换** 的简洁数据增强套件，显著提升模型在 **Common Corruptions**（噪声、模糊、光照等）下的鲁棒性。 | - 只使用 **若干基础变换**（如随机噪声、颜色抖动、混合）构成高信息量的合成； - 通过 **mixing strategy** 控制合成图像的信息熵。 | 在 ImageNet‑C 上，PRIME 超越所有已有的复杂增强方法（如 AugMix、DeepAugment），且 **计算开销极低**，可与其他增强技术无缝叠加。 |
| **[14] Learning Robust and Lightweight Model through Separable Structured Transformations** | 将 **全连接层** 拆解为 **多个小矩阵的张量积**，实现 **90% 参数压缩** 的同时，仅有 **<1.5%** 的鲁棒精度下降。 | - **结构化分解** 保留空间几何信息（不必展平特征）； - **稀疏约束 + 可微条件数** 同时提升轻量化与对抗鲁棒性。 | 在 ImageNet、CIFAR‑10/100、SVHN 上验证：模型体积 **下降 90%**，对 FGSM/PGD 攻击的 **robust accuracy** 仍保持 **>70%**，优于现有轻量化防御。 |
| **[27] Multi‑Domain Balanced Sampling Improves Out‑of‑Distribution Generalization of Chest X‑ray Pathology Prediction Models** | 通过 **多域平衡批采样**（在训练时同等抽取各源数据集的样本）显著提升 **胸片疾病预测** 在未见医院、设备上的 OOD 表现。 | - 简单 **batch‑level 采样策略**； - 对比实验显示 **无额外超参数** 即可提升。 | 在公开的 CheXpert、MIMIC‑CXR、NIH ChestX‑ray 三数据集混合训练后，在单独测试集上 **AUROC 提升 2‑4%**，证明平衡采样是实用且低成本的 OOD 改进手段。 |
| **[28] MSeg: A Composite Dataset for Multi‑domain Semantic Segmentation** | 构建 **MSeg**：统一 80 k+ 图像、220 k+ 像素标签，覆盖 **城市、道路、室内、自然等多域**，并通过 **统一标签体系** 重新标注。 | - 统一 **taxonomy** 与 **annotation 标准**； - 采用 **零样本跨域转移** 评估模型鲁棒性。 | 在 **WildDash‑v1**（未见域）上，仅使用 MSeg 训练的模型 **第一名**；在 2020 **Robust Vision Challenge** 中排名 **第二**，展示了“一站式多域训练”对通用视觉系统的价值。 |
| **[32] A Fistful of Words: Learning Transferable Visual Models from Bag‑of‑Words Supervision** | 通过 **Bag‑of‑Words (BoW) 超简文本** 替代完整句子，实现 **CLIP‑级** 零样本分类性能，且在 **3M** 对/句对上即可匹配 **15M** 句对的 CLIP。 | - 只保留出现频次最高的关键词； - **词频平衡** 防止高频词压制稀有词； - 通过 **伪 BoW** 扩充未标注图像。 | 在 ImageNet‑1k 零样本评测上 **31.5%** Top‑1 与 CLIP 的 **31.3%** 相当；证明 **语言信息的核心** 只需极少量词汇即可。 |
| **[36] Does CLIP Benefit Visual Question Answering in the Medical Domain as Much as it Does in the General Domain?** | 公开 **PubMedCLIP**（在医学文献上微调的 CLIP）并系统评估其在 **医学视觉问答（MedVQA）** 上的增益。 | - 将 **文本-图像对齐** 迁移至医学领域； - 与 **MAML**（仅视觉）对比，验证跨模态预训练的价值。 | 在 **VQA‑RAD** 与 **
