# 2024-02-14 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑02‑14 cs.CV 研究动态报告  
（共 47 篇论文，全文基于摘要原文撰写，未进行任何捏造或推断）

---

## Ⅰ. 本日热点研究方向概览  

| 方向 | 代表关键词 | 主要任务/应用 | 典型数据集/场景 |
|------|------------|----------------|-------------------|
| **大规模自监督视觉基础模型** | VideoMAE V2、Masked Autoencoders、Foundation Model | 人体动作识别、医学影像、视频语义 | TikTok 未标注视频、UCF101、HMDB51、Kinetics‑400、Something‑Something V2 |
| **隐式神经表征（Signed/Unsigned Distance Fields）** | UDF、Eikonal、Hyperbolic scaling | 3D 重建、开放曲面表示、渲染 | 多种 3D 重建基准 |
| **多模态/视觉‑语言大模型** | CLIP、VLM、Diffusion、Vision‑Language Model (PLURAL) | 开放词汇分割、差分 VQA、跨模态检索 | ADE‑847、PASCAL‑Context‑459、Longitudinal Chest X‑ray、COCO‑Captions |
| **弱/半监督医学图像分割** | Weakly‑supervised、Iterative Slice‑propagation、Test‑time Adaptation | 脊柱/骨质检测、心血管斑块、肺部疾病 | 私有 CT、公开 lumbar CT、TotalSegmentator、nnU‑Net |
| **视频/时序结构建模** | Temporal Dilated Video Transformer、Depth‑aware Volume Attention、Event‑based DVS | 立体匹配、视频目标检测、事件去噪、能耗感知 | Kitti、ImageNet‑VID、YouTube‑VIS、DVS 数据 |
| **模型可解释性与安全** | Membership Inference Test、Submodular Subset Selection、Privacy‑Preserving Perturbation | 隐私检测、可解释性热图、对抗防护 | Face‑Recognition 数据、Celeb‑A、VGG‑Face2 |
| **高效/轻量化推理与适配** | One‑stage Video Object Detection、STAG、Affine‑Transformation Self‑supervision | 在线自适应、单样本更新、实时检测 | ImageNet‑VID、Corrupted ImageNet、各种实时嵌入式平台 |
| **生成式模型在感知中的辅助** | Text‑to‑image 生成、GAN‑based Inpainting、Magic‑Me VCD | 视觉模态缺失补全、面部视频修复、个性化视频生成 | 多模态数据集、Meta VR‑Headset、Lytro Light‑Field |
| **行业/应用专项** | 软体废弃物遥感检测、激活污泥显微镜分析、胸部 X‑ray 病灶检测、骨折检测 | 环境监测、污水处理、临床诊断、儿童骨折辅助 | 高分辨率遥感卫星、工业 WWTP、GRAZPEDWRI‑DX、CT / X‑ray 影像 |

> **总体趋势**  
> 1. **大模型+自监督**：利用海量未标注数据（如 28‑万条 TikTok 视频、医学 CT）预训练基础模型，再通过少量标注数据微调，取得显著性能提升。  
> 2. **跨模态对齐**：从“图像‑文本‑掩码”到“无配对图‑掩码”再到“文本‑图‑视频”，研究者在减轻标注成本的同时，提升模型对概念层次的理解。  
> 3. **效率与适配并举**：关注推理时延、功耗（如 DVS‑Predictive Attention）以及测试时自适应（STAG、Affine‑Transformation），体现“边缘智能”需求。  
> 4. **医学/工业应用深化**：弱监督、单样本适配、生成式补全等技术在 CT、X‑ray、激活污泥显微镜、遥感监测等场景落地。  

---

## Ⅱ. 代表性工作与核心贡献（按方向细分）

### 1. 大规模自监督视频基础模型  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| 1 | **Advancing Human Action Recognition with Foundation Models trained on Unlabeled Public Videos** | 首次使用 283 k 条未标注 TikTok 视频（386 类标签）预训练 VideoMAE V2，展示了大规模“噪声”视频依然能提升动作识别。 | - VideoMAE V2（MAE + ViT‑giant）<br>- 通过实验验证“数据量递增收益递减”和“质量优先”两大自监督规律 | 动作识别（UCF101、HMDB51、Kinetics‑400、Something‑Something V2） |
| 17 | **Affine transformation estimation improves self-supervised learning** | 在任意自监督框架内加入预测仿射变换的额外损失，有效提升特征表征的几何一致性。 | - 与底层自监督模型解耦（插件式）<br>- 系统性消融验证不同仿射分量的贡献 | 各类图像自监督任务（实验覆盖多种主流自监督模型） |

> **新颖点**：利用大规模 “噪声”视频与仿射几何约束，两种思路分别从数据规模和任务约束提升自监督质量。

### 2. 隐式神经 3D 表征（UDF/NeRF）  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| 2 | **DUDF: Differentiable Unsigned Distance Fields with Hyperbolic Scaling** | 引入超曲率缩放把不可微的 UDF 转化为可微的 Eikonal 问题，实现了对开放曲面的高质量隐式重建。 | - 超曲率缩放 + 新边界条件<br>- 与签名距离场网络完全兼容<br>- 计算法线、曲率等拓扑属性 | 3D 重建基准（多数据集） |
| 34 | **PC‑NeRF: Parent‑Child Neural Radiance Fields Using Sparse LiDAR Frames in Autonomous Driving Environments** | 将稀疏 LiDAR 帧通过层次父‑子 NeRF 结构实现大规模 3D 场景的精准新视图合成。 | - 父子两层 NeRF（场景‑段‑点层级）<br>- 高效利用稀疏点云，快速收敛 | 自动驾驶大规模稀疏 LiDAR 场景重建 |
| 46 | **HaLo‑NeRF: Learning Geometry‑Guided Semantics for Exploring Unconstrained Photo Collections** | 将 SOTA 视觉‑语言模型与 NeRF 融合，实现大规模旅游景点的语义定位与 3D 分割。 | - 基于跨模态对齐的文本‑空间映射<br>- 使用互联网弱标注图‑文本对提升语义细化 | 大众照片集合（无约束） |

> **趋势**：从“几何逼真”向“几何 + 语义”迁移，尤其是将大语言模型的语义能力注入 3D 重建。

### 3. 多模态 / 开放词汇分割（Open‑Vocabulary Segmentation）  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| 9 | **Open‑Vocabulary Segmentation with Unpaired Mask‑Text Supervision** | 首次提出仅依赖 “无配对” 图‑掩码 与 图‑文本 两类数据的弱监督框架 Unpair‑Seg，显著缩小全监督与弱监督的性能差距。 | - 伪标签生成 + region‑text 对齐<br>- 使用大模型重写 caption 过滤噪声<br>- 多尺度匹配 | ADE‑847、PASCAL‑Context‑459 |
| 15 | **Comment‑aided Video‑Language Alignment via Contrastive Pre‑training for Short‑form Video Humor Detection** | 引入评论文本作为额外语言信号，在对比预训练阶段对齐视频‑语言，实现短视频幽默检测的显著提升。 | - 双分支层次结构 + 对比学习<br>- 跨模态对齐尺度从帧到整段 | DY11k、UR‑FUNNY |
| 10 | **Pretraining Vision‑Language Model for Difference Visual Question Answering in Longitudinal Chest X‑rays** | 针对医疗领域的 diff‑VQA 任务构建 PLURAL，先在自然图‑文本上预训练，再在纵向胸片对上微调，显著提升差分问答与普通 VQA 表现。 | - 两阶段预训练（自然 + 纵向 X‑ray）<br>- 融合放射科报告文本 | 长期胸片对（Diff‑VQA） |
| 8 | **Predictive Temporal Attention on Event‑based Video Stream for Energy‑efficient Situation Awareness** | 受预测编码启发，在 DVS 事件流上加入时间注意力，仅在事件难以预测时传输，降低 46.7% 通信和 43.8% 计算。 | - 预测注意力模块 + 事件预测模型 | 动态视觉传感器（DVS） |

> **新颖点**：通过 **弱监督**、**跨模态对齐** 与 **能耗感知** 三维度，突破传统需要大量 mask‑text 三元标注的瓶颈。

### 4. 医学图像弱监督与自适应  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| 4 | **Weakly Supervised Segmentation of Vertebral Bodies with Iterative Slice‑propagation** | 只用单张矢状面四个角点弱标签，即可完成三维椎体自动分割。 | - 迭代自训练 + 切片传播 | 脊柱 CT（私有 & 公共 lumbar） |
| 5 | **Learning‑based Bone Quality Classification Method for Spinal Metastasis** | 结合多任务学习（blastic / lytic 二元子任务）与自适应学习，提高 CT 上骨质分类的灵敏度。 | - MTL + 自节奏学习<br>- 多层感知机融合二子任务 | 脊柱转移 CT（专有） |
| 12 | **STAG: Structural Test‑time Alignment of Gradients for Online Adaptation** | 在测试时利用分类器权重的结构锚点，对梯度进行闭式对齐，实现几乎无额外开销的在线适配。 | - 类别结构锚点 + 余弦相似度损失<br>- 适用于 CNN/Transformer、各种归一化 | corrupted ImageNet、continual segmentation |
| 42 | **Medical Image Segmentation with InTEnt: Integrated Entropy Weighting for Single Image Test‑Time Adaptation** | 仅凭单张未标记测试图像，通过对多种 BN 统计的熵加权集成，实现更稳健的单图 TTA。 | - 预测分布熵加权融合<br>- 在 24 组跨域实验中提升 2.9% Dice | 3 大医学分割数据集 |
| 41 | **DeepATLAS: One‑Shot Localization for Biomedical Data** | 训练 51k+ 未标记 3D CT，得到能“一次标注即定位”多解剖结构的通用嵌入。 | - 自监督解剖一致嵌入 + 单/少样本分割 | 超过 50 类解剖结构（4 外部测试集） |
| 40 | **Automated Plaque Detection and Agatston Score Estimation on Non‑Contrast CT Scans** | 将 3D 多类 nnU‑Net 用于冠状动脉斑块分割并通过线性校正估算 Agatston 分数，R² 达 0.97。 | - 使用 TotalSegmentator 预分割心脏、主动脉、肺部<br>- 多中心 801 例 CT 数据 | 冠状动脉钙化评分（非门控 CT） |
| 36 | **Evaluation of Activated Sludge Settling Characteristics from Microscopy Images with Deep CNNs and Transfer Learning** | 基于多种 CNN（Inception‑v3、ResNet152、ConvNeXt）对显微镜图像预测污泥体积指数，实现实时、低人工成本评估。 | - 迁移学习 + 多样数据增强<br>- 两年 2 × 每周采样的大规模工业 WWTP 数据 | 污水处理微观图像 |
| 47 | **Learning Low‑Rank Feature for Thorax Disease Classification** | 提出 Low‑Rank Feature Learning (LRFL)，在 MAE‑预训练的 ViT/CNN 上压制噪声与非病灶信息，提升多类 AUC 与准确率。 | - 基于低频特性理论的特征低秩约束<br>- 适用于所有网络结构 | 胸部 X‑ray 疾病分类（公开/私有数据） |

> **趋势**：  
> 1. **弱标注**（仅角点、仅文本）与 **自监督** 结合，使医学分割/分类成本大幅下降。  
> 2. **在线/单图 Test‑time Adaptation** 解决跨域医疗数据分布漂移问题。  
> 3. **跨任务多任务学习**（骨质分类、胸片差分 VQA）通过共享语义提升鲁棒性。

### 5. 视频 & 时序建模的效率提升  
| 编号 | 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|------|----------|----------|-----------|
| 3 | **Moving Object Proposals with Deep Learned Optical Flow for Video Object Segmentation** | 将无监督光流网络 UnFlow 与 SegNet 融合，生成高质量移动对象提案 (MOP)。 | - 先预训练 UnFlow 再在 DAVIS 上微调<br>- 完全基于 TensorFlow 在 AWS EC2 上实现 | 视频目标分割（DAVIS） |
| 7 | **Depth‑aware Volume Attention for Texture‑less Stereo Matching** | 引入 depth‑aware attention 与 target‑aware disparity attention，显著提升无纹理立体匹配。 | - 深度体监督捕获纹理层级<br>- 层级过滤 + 新评估指标（depth‑wise relative error） | Stereo 匹配基准（Kitti、Middlebury） |
| 26 | **Efficient One‑stage Video Object Detection by Exploiting Temporal Consistency** | 针对一阶段检测器的瓶颈，提出位置‑先验网络 + 大小‑先验网络，削减冗余计算，实现高效 VOD。 | - 通过帧间一致性跳过背景/低分辨率特征<br>- 与多种一阶段检测器兼容 | ImageNet‑VID |
| 28 | **TDViT: Temporal Dilated Video Transformer for Dense Video Tasks** | 使用时间膨胀 Transformer Block（TDTB）扩展时间感受野，兼顾效率与长程关联，适用于 video‑object‑detection 与 video‑instance‑segmentation。 | - 层级 TDTB 实现指数级时间感受野<br>- 对冗余帧更鲁棒 | ImageNet‑VID、YouTube‑VIS |
| 30 | **Fast Window‑Based Event Denoising with Spatiotemporal Correlation Enhancement** | 采用窗口级处理与时空相关性理论（MAP + 稀疏编码）实现实时事件去噪。 | - Temporal Window (TW) & Soft Spatial Feature Embedding (SSFE) 模块<br>- 兼顾解释性与速度 | DVS 事件流 |
| 31 | **Comparing supervised learning dynamics: Deep neural networks match human data efficiency but show a generalisation lag** | 系统性对比人类与 DNN 在同等学习条件下的学习曲线，揭示 DNN 在数据效率上可匹敌人类，但在早期出现“泛化滞后”。 | - 受控实验（同起点、同数据）<br>- 通过学习动力学洞察模型差异 | ImageNet‑子集、人类行为实验 |
| 32 | **Few‑Shot Object Detection with Sparse Context Transformers** | 引入 Sparse Context Transformer（SCT），在源域知识与目标域稀疏上下文之间桥接，提高少样本检测辨识度。 | - 自动学习稀疏上下文<br>- 与 transfer‑learning 结合 | Few‑Shot 检
