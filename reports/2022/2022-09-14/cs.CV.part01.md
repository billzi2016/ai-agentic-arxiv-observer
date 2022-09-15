# 2022-09-14 · cs.CV · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑14   Computer Vision (cs.CV) 研究动态报告**  
*共计 46 篇论文，涵盖深度感知、3‑D 视觉、图像增强、模型压缩、对比学习、多模态语言‑视觉、公平性与鲁棒性、增量学习以及新数据集/基准等热点方向。下面对每篇论文的核心贡献、方法要点、实验场景进行归类整理，并对该日的整体趋势给出分析与展望。*  

---

## 1. 视觉深度与 3‑D 感知（8 篇）

| # | 论文 | 核心贡献 | 方法特点 | 任务/数据 |
|---|------|----------|----------|-----------|
| **1** | **DevNet: Self‑supervised Monocular Depth Learning via Density Volume Construction** | 首次在单目自监督深度学习中引入 **3‑D 点级几何约束**，通过在相机视锥体上划分多平面并预测每平面的 **遮挡概率密度**，再沿射线积分得到深度图。 | - 采用 **Density Volume** 代替像素直接回归 <br> - 新的正则化与损失抑制光照/遮挡歧义 <br> - 参数和推理时间几乎不增 | KITTI‑2015（户外） & NYU‑V2（室内），RMSE 下降约 4% |
| **5** | **Point Cloud Registration‑Driven Robust Feature Matching for 3D Siamese Object Tracking** | 将 **3‑D 点云配准** 融入 Siamese 目标跟踪，以空间对齐提升特征相似度；使用 **Sinkhorn 最优传输** 解决匹配鲁棒性；配合 **CenterPoint‑like 检测头** 完成定位。 | - **非局部注册模块** + **空间距离约束** <br> - **加权 SVD** 求刚体变换 <br> - **Sinkhorn** 处理噪声/遮挡 | KITTI、NuScenes、Waymo 目标跟踪 |
| **8** | **Viewer‑Centred Surface Completion for Unsupervised Domain Adaptation in 3D Object Detection** (SEE‑VCN) | 通过 **viewer‑centred表面补全网络 (VCN)** 消除不同 LiDAR 扫描模式导致的域间差异，实现 **多目标无监督域适配**，无需标注或再训练。 | - 以 **视角为中心** 完成对象表面填充 <br> - 统一几何表征，抑制扫描模式偏差 | 多源自动驾驶数据集（KITTI、nuScenes 等） |
| **17** | **FCDSN‑DC: An Accurate and Lightweight Convolutional Neural Network for Stereo Estimation with Depth Completion** | 在 **FC‑DCNN** 基础上加入 **可变形卷积** 与 **深度完成** 模块，使得立体匹配更精细且对无效像素进行填补。 | - **稠密连接层** + **Deformable Conv** 提高相似度学习 <br> - **左‑右一致性检查 + 深度完成** <br> - 参数轻量化 | Middlebury、KITTI、ETH3D 立体基准 |
| **19** | **CRAFT: Camera‑Radar 3D Object Detection with Spatio‑Contextual Fusion Transformer** | 通过 **提案层级** 的 **极坐标对齐** 与 **跨模态注意力**，实现 **相机‑雷达早期融合**，显著提升 3‑D 检测性能。 | - **极坐标系投影** 跨模态坐标对齐 <br> - **Spatio‑Contextual Fusion Transformer**（跨注意力） | nuScenes 测试集，mAP 41.1%（+8.7） |
| **20** | **INV‑Flow2PoseNet: Light‑Resistant Rigid Object Pose from Optical Flow of RGB‑D Images** | 在 **光照变化剧烈**（阴影、强光）情况下，融合 **图像、法线、顶点** 三类信息计算 **光照不变光流**，随后基于光流估计 **刚体位姿**。 | - **图像‑顶点‑法线** 三模态融合 <br> - **3‑step 关联** 法线与顶点降低伪对应 | 新建强旋转/阴影数据集 + KITTI Odometry |
| **31** | **Neural Point‑based Shape Modeling of Humans in Challenging Clothing** | 采用 **local coordinate空间** 对服装进行 **姿态独立粗形状** 表示，随后通过 **可学习的线性混合蒙皮权重** 与 **姿态依赖位移** 精细化，实现对 **裙装、长袍** 等大幅离体服装的建模。 | - **粗形状 (pose‑independent)** + **细化网络** <br> - 放宽 **Skinning 权重** 关联多个部位 | 人体扫描（含大幅服装）| 
| **36** | **End‑to‑End Multi‑View Structure‑from‑Motion with Hypercorrelation Volumes** | 将 **4‑D 相关体 (hyper‑correlation volume)** 融入两视图 SfM，提升特征匹配精度；进一步扩展至 **多视图**，在 DTU 基准上实现更高重建精度。 | - **4‑D 关联体** 替代经典相似度匹配 <br> - **端到端** 多视图训练 | DTU、KITTI、ETH3D 等 | 

### 小结
- **几何约束的自监督化**（DevNet）与 **点云配准驱动的特征匹配**（Point Cloud Registration）展示了从 **2‑D 视觉到 3‑D 空间** 的跨越趋势。  
- **早期融合**（CRAFT）和 **视角‑中心表面补全**（SEE‑VCN）表明 **跨传感器、跨域适配** 正成为提升鲁棒性的关键。  
- 轻量化 **立体+深度完成**（FCDSN‑DC）和 **全卷积可变形匹配** 体现了 **实时/嵌入式** 场景的需求。  
- **姿态独立的服装建模**（Neural Point‑based）以及 **多视图 hyper‑correlation** 推动了 **复杂几何** 与 **高精度重建** 的前沿。

---

## 2. 自监督 / 对比学习新进展（6 篇）

| # | 论文 | 核心贡献 | 方法亮点 | 场景 |
|---|------|----------|----------|------|
| **2** | **Self‑Supervised Clustering on Image‑Subtracted Data with Deep‑Embedded Self‑Organizing Map (DESOM)** | 将 **自监督的 Autoencoder + SOM** 用于天文 **real‑bogus** 分类，取得 **漏检 6.6% / 误报 1.5%** 的精准度。 | - **深度嵌入自组织映射** 实现聚类 <br> - 适配 32×32 检测缩略图 | 大视场光学巡天（图像差分） |
| **12** | **CLIP‑ViP: Adapting Pre‑trained Image‑Text Model to Video‑Language Representation Alignment** | 通过 **Omnisource Cross‑modal Learning** 与 **Video Proxy** 解决 **数据规模 & 语言域差距**，显著提升视频‑文本检索（MSR‑VTT、DiDeMo、LSMDC、ActivityNet）并设 SOTA。 | - 细粒度 **跨模态对齐** <br> - **视频代理** 机制桥接图像‑视频差异 | 大规模视频检索 |
| **13** | **Real‑world Video Anomaly Detection by Extracting Salient Features in Videos** | 抛弃 **多实例学习**，采用 **自注意力** 直接从全部片段中抽取关键特征，仅用 **1.3% 参数** 达到或超越 SOTA。 | - **全片段自注意力** <br> - 参数极度高效 | UCF‑Crime、ShanghaiTech、XD‑Violence |
| **15** | **Learning Deep Optimal Embeddings with Sinkhorn Divergences** | 引入 **Deep Class‑wise Discrepancy Loss (DCDL)** 结合 **Sinkhorn Divergence**，在有噪声标签的情况下提升度量学习的 **类间离散度**。 | - **Sinkhorn Divergence** 进行类分布对比 <br> - 对噪声标签鲁棒 | 图像分类、细粒度识别 |
| **21** | **Combining Metric Learning and Attention Heads For Accurate and Efficient Multilabel Image Classification** | 将 **Metric‑Learning 改版的 Asymmetric Loss** 与 **Transformer‑style attention heads** 结合，实现多标签分类 **SOTA**（MS‑COCO、PASCAL‑VOC 等）且推理高效。 | - **L2 正规化 + 角度最大化** <br> - **注意力头** 替代图结构 | 多标签视觉任务 |
| **37** | **Joint Debiased Representation and Image Clustering Learning with Self‑Supervision** | 在 **对比学习** 中加入 **Debiased Contrastive Loss** 与 **Divergence Clustering Loss**，缓解长尾分布导致的 **少数类欠聚类** 问题。 | - **去偏对比** + **聚类** 共同训练 <br> - 在不平衡数据上提升表征质量 | 多数据集实验 |

### 小结
- **自监督聚类**（DESOM）和 **跨模态对齐**（CLIP‑ViP）展示了 **自监督技术从单模态向多模态、从图像到视频的迁移**。  
- **Sinkhorn Divergence**、**Debiased Contrastive** 以及 **Metric‑Learning 改版** 说明 **对比学习正向更细粒度的分布约束** 移动，以应对噪声与长尾。  
- 参数极简（Real‑world Video Anomaly）与 **注意力头+度量学习**（Multilabel）暗示 **高效、可解释的自监督结构** 正在得到实用化。

---

## 3. 模型压缩与量化（2 篇）

| # | 论文 | 核心贡献 | 方法要点 |
|---|------|----------|----------|
| **4** | **Analysis of Quantization on MLP‑based Vision Models** | 系统分析 MLP‑Vision 模型在 **8‑bit/4‑bit 量化** 时的 **激活范围过大** 与 **敏感组件**，提出 **LayerNorm、bounded 激活、百分位量化、Multiple Token‑mixing MLP、线性非对称量化** 多项技术，使 **Q‑MLP** 在 8‑bit 下 79.68%（ImageNet）和 4‑bit 下 78.47% 仍保持高精度。 | - **归一化控制激活范围** <br> - **百分位量化** 处理极值 <br> - **改进 token‑mixing** 结构 |
| **30** | **PaLI: A Jointly‑Scaled Multilingual Language‑Image Model** | 通过 **4‑B 参数 ViT‑e** 与 **大规模多语言跨模态预训练**（10B 图文对，100+ 语种），展示 **视觉‑语言模型的规模同步放大** 能显著提升 **多语言图文生成、VQA、场景文字理解** 等任务。 | - **联合放大**（ViT‑e + 大语言模型） <br> - **跨语言混合预训练任务** |

### 小结
- 对 **MLP‑Vision** 的量化专研表明 **激活分布** 是阻碍低位宽的关键，提供了 **层归一化+有界激活** 的通用经验。  
- **PaLI** 进一步验证 **大规模跨模态、跨语言联合训练** 能在 **多语言+多任务** 上实现统一且高效的表现，暗示未来 **模型压缩** 必须兼顾 **多语言与多任务一致性**。

---

## 4. 图像增强、低光照与对比度提升（4 篇）

| # | 论文 | 核心贡献 | 方法要点 |
|---|------|----------|----------|
| **6** | **Reflectance‑Guided, Contrast‑Accumulated Histogram Equalization** | 基于 **边缘保留平滑得到的反射率** 估计，引入 **空间信息密度估计** 把全局/局部对比度提升统一化，尤其在 **非均匀照明** 下表现突出。 |
| **7** | **Reflectance‑Oriented Probabilistic Equalization for Image Enhancement** | 通过 **2‑D 直方图**（强度共现）并对 **局部像素差值（反射率）** 进行概率建模，实现 **全局对比提升 + 噪声抑制**，在 **500+ 张低/正常光图像** 上优于现有方法。 |
| **9** | **Considering Image Information and Self‑similarity: A Compositional Denoising Network** | 引入 **图像信息路径(IIP)** 与 **噪声估计路径(NEP)**，利用 **自相似训练** 强制同类噪声块输出相似噪声分布，兼顾 **原始图像信息** 与 **噪声分布**，在合成与真实噪声数据上达 **SOTA**。 |
| **32** | **DEANet: Decomposition Enhancement and Adjustment Network for Low‑Light Image Enhancement** | 基于 **Retinex** 框架，分别构建 **分解、增强、调节** 三子网，融合 **频域信息 + 内容信息**，在 **LOL** 数据集上显著超越前沿方法，兼顾 **去噪、对比提升、细节保留**。 |

### 小结
- 两篇 **基于反射率的直方图均衡** 在 **全局对比** 与 **局部细节** 的平衡上提供了 **基于物理先验的统计方法**，对传统直方图均衡的局限性作出补足。  
- **CDN** 与 **DEANet** 则采用 **深度神经网络** 通过 **分解/
