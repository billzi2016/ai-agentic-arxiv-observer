# 2021-08-18 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑18 计算机视觉（cs.CV）每日研究动态报告**  
（共 60 篇论文，全文基于摘要信息撰写，未进行任何捏造或推断）

---

## Ⅰ. 本日热点方向概览

| 编号 | 热点方向 | 涉及论文（标题） |
|------|----------|------------------|
| 1 | **数据稀缺与合成数据** | ① “Classification of Abnormal Hand Movement …”, ② “SynFace: Face Recognition with Synthetic Data”, ③ “DeepFake MNIST+”, ④ “STN PLAD: A Dataset for Multi‑Size Power Line Assets Detection in High‑Resolution UAV Images”, ⑤ “Scarce Data Driven Deep Learning of Drones via Generalized Data Distribution Space”, ⑥ “LOKI: Long Term and Key Intentions for Trajectory Prediction” (新数据集) |
| 2 | **跨域/领域自适应** | ⑦ “Self‑Supervised Visual Representations Learning by Contrastive Mask Prediction”, ⑧ “A New Bidirectional Unsupervised Domain Adaptation Segmentation Framework”, ⑨ “Multi‑Anchor Active Domain Adaptation for Semantic Segmentation”, ⑩ “Universal Cross‑Domain Retrieval”, ⑪ “STAR: Noisy Semi‑Supervised Transfer Learning” |
| 3 | **三维感知与重建** | ⑫ “Object Disparity”, ⑬ “Adaptive Graph Convolution for Point Cloud Analysis”, ⑭ “Deep Hybrid Self‑Prior for Full 3D Mesh Generation”, ⑮ “LIGA‑Stereo”, ⑯ “Vis2Mesh”, ⑰ “Pixel‑Perfect Structure‑from‑Motion with Feature‑metric Refinement”, ⑱ “Directional TSDF”, ⑲ “Unbiased IoU for Spherical Image Object Detection” |
| 4 | **生成与合成媒体** | ⑳ “FACIAL: Synthesizing Dynamic Talking Face”, ⑳① “Speech‑Driven Templates for Co‑Speech Gesture Synthesis”, ⑳② “Target Adaptive Context Aggregation for Video Scene Graph Generation”, ⑳③ “Stochastic Scene‑Aware Motion Prediction (SAMP)”, ⑳④ “DeepFake MNIST+” |
| 5 | **医/健康图像诊断** | ⑳⑤ “Optimising Knee Injury Detection with Spatial Attention”, ⑳⑥ “ALLNet for Acute Lymphocytic Leukemia”, ⑳⑦ “Variational Attention for Multi‑Domain Crowd Counting”, ⑳⑧ “Hand Hygiene Video Classification”, ⑳⑨ “Variational Attention for Crowd Counting (duplicate) – see 27” |
| 6 | **鲁棒性与对抗** | ⑳⑩ “Adversarial Relighting Against Face Recognition”, ⑳⑪ “Masked Face Recognition Challenge (InsightFace Track)”, ⑳⑫ “MBRS: Enhancing Robustness of DNN‑based Watermarking”, ⑳⑬ “Unbiased IoU for Spherical Image Object Detection” |
| 7 | **高效模型与部署** | ⑳⑭ “Single‑DARTS: Towards Stable Architecture Search”, ⑳⑮ “Deployment of DNNs for Object Detection on Edge AI Devices”, ⑳⑯ “Weighted Rich‑scale Inception Coder Network (WRICNet) for Multi‑Resolution Remote Sensing Change Detection”, ⑳⑰ “Binary Local Image Descriptors for Resource‑Limited Devices” |
| 8 | **多模态/跨模态框架** | ⑳⑱ “X‑modaler: A Versatile Codebase for Cross‑modal Analytics”, ⑳⑲ “Multi‑Modal Video Reasoning and Analyzing Competition (MMVRAC)”, ⑳⑳ “Social Fabric: Tubelet Compositions for Video Relation Detection” |

> **总体趋势**：本日的论文集中体现了“**从数据到模型的闭环**”。在数据稀缺的场景下，研究者通过**合成/生成**（GAN、渲染、模拟）以及**新数据集**来填补空白；在模型层面，**自监督、对比学习、可解释的注意力**与**跨域自适应**成为提升泛化能力的主要手段；**三维重建**方向继续向“**无需密集标注、直接学习几何**”演进；而**高效部署**与**鲁棒安全**（对抗光照、伪造检测、数字水印）则是推动实际落地的必然需求。

---

## Ⅱ. 代表性工作详解（按热点方向组织）

### 1. 数据稀缺与合成数据  
| 论文 | 任务/应用 | 数据 / 关键技术 | 主要贡献 |
|------|-----------|------------------|----------|
| **[1] Classification of Abnormal Hand Movement for Aiding in Autism Detection** | 通过家庭视频检测手部拍打行为，以辅佐自闭症早期筛查 | 使用 **Self‑Stimulatory Behavior Dataset (SSBD)**，提取 100 条手拍正负样本；采用 **Landmark‑driven** 方法 + **MobileNet‑V2** 预训练卷积层 | 在 5‑fold 交叉验证下取得 **F1=84% (Precision 90%, Recall 80%)**，首次展示深度学习在家庭视频中检测自闭症相关动作的可行性。 |
| **[9] SynFace: Face Recognition with Synthetic Data** | 用全合成的人脸图像训练人脸识别模型，缓解隐私与标注噪声问题 | 基于可控的 **synthetic face generator**，引入 **Identity Mix‑up (IM)** 与 **Domain Mix‑up (DM)** 两种混合策略 | 系统分析了合成 vs 真实数据的性能差距，证明 **IM+DM** 能显著缩小 intra‑class 变化与域差距，实现在不使用真实数据的情况下达到接近 SOTA 的识别率。 |
| **[6] DeepFake MNIST+** | 生成针对活体检测的面部动画，评估现有活体检测器的鲁棒性 | 采用最新 **image‑animation generator** 合成 10k 条包含十种动作的动画视频；提供基准检测模型与压缩质量分析 | 实验证明现有活体检测在此类动画攻击下几乎失效，提出的数据集为 **liveness detection** 研究提供了稀缺的负样本来源。 |
| **[5] STN PLAD** | UAV 检测高压输电线资产（塔、绝缘子、支撑等） | 公开 **2,409** 个标注对象，覆盖 **5 类**、多尺度、不同光照/俯仰 | 通过在多种主流检测器上进行基准评测，展示了该数据集的 **挑战性** 与 **提升空间**，已在 GitHub 开源。 |
| **[43] Scarce Data Driven Deep Learning of Drones via Generalized Data Distribution Space** | 解决无人机检测数据稀缺问题 | 使用 **GAN** 学习整体数据分布；结合 **拓扑数据分析 (TDA)** 揭示缺失特征；在真实+CAD 合成图像上验证 | 与随机采样相比，GAN‑TDA 引导的数据收集提升 **检测精度 4%**（从 94.67% → 99.42%），展示 **生成模型 + 拓扑分析** 在数据稀缺场景的实用价值。 |
| **[42] LOKI: Long Term and Key Intentions for Trajectory Prediction** | 同时预测轨迹 & 长期意图（行人、车辆） | 新建 **大规模多模态** 数据集，覆盖 **意图因素**（自我意愿、社交、环境、上下文）并提供基准模型 | 通过 **递归意图推理** 将轨迹误差降低 **最高 27%**，并给出 **帧级意图估计** 基线。 |

> **共性**：这些工作均围绕“**缺少标注/真实数据**”展开，采用 **合成/生成**、**数据增强**、或 **新数据集** 的方式提供训练/评估基准。**技术亮点** 包括混合采样（IM/DM）、GAN‑TDA 交叉验证、以及利用可控渲染参数进行细粒度属性控制。

---

### 2. 跨域/领域自适应  

| 论文 | 任务 | 方法要点 | 结果亮点 |
|------|------|----------|----------|
| **[7] Self‑Supervised Visual Representations Learning by Contrastive Mask Prediction** | 视觉自监督特征学习 | 引入 **Contrastive Mask Prediction (CMP)**，在 **MaskCo** 框架中对 **region‑level** 特征进行对比，配合专用 **mask‑prediction head** 消除 mask 与非‑mask 的域差异 | 在 ImageNet、COCO、Conceptual Captions 上取得与 **MoCo‑V2** 相当的表现，在 **非 ImageNet** 培训集上表现更优，证明 **ID‑假设** 并非必要。 |
| **[11] A New Bidirectional Unsupervised Domain Adaptation Segmentation Framework** | 跨模态医学图像分割（MRI↔CT） | **BiUDA** 使用 **disentangled表示** + **统一 domain‑aware pattern encoder**（domain controller 控制），并加入 **content‑pattern consistency loss** 与 **label consistency**（重组目标域样式 + 源标签） | 在两套公开医学分割数据上超越所有单向 UDA 方法，实现 **双向同等性能**，为实际临床部署提供了更灵活的适配方案。 |
| **[13] Multi‑Anchor Active Domain Adaptation for Semantic Segmentation** | 语义分割跨域 | 引入 **多锚点 (multi‑anchor) 主动学习**：用多中心表示源域多模态分布；选取少量目标样本进行人工标注，随后通过 **soft alignment loss** 强化目标特征向多锚点聚拢 | 在公开合成→真实数据集上提升 **显著**（超过传统单锚点方法），且标注工作量极小。 |
| **[51] Universal Cross‑Domain Retrieval** | 跨域检索（类别/域均未知） | **SnMpNet**：① **Semantic Neighborhood loss** 让未知类别的嵌入保持语义邻近性；② **Mixture Prediction loss** 基于 **mix‑up** 在图像层面与语义层面生成混合监督 | 在 **Sketchy‑Extended** 与 **DomainNet** 上均取得 SOTA 检索精度，验证了“**类‑域通用**”的可行性。 |
| **[52] STAR: Noisy Semi‑Supervised Transfer Learning** | 小规模 SSL 场景 | 将 **Transfer Learning** 与 **Noisy Student** 统一为 **噪声半监督转移学习**，只需 **千级** 无标签图像；在 **运动类别** 与 **瑜伽姿势** 任务上实现 **6×** 计算节省、 **5×** 内存降低，且提升多分类精度。 | 证明在 **中等规模无标签** 场景中，**转移 + 自训练** 同样能获得鲁棒提升。 |

> **共性**：这些方法均突破了 **单向、单模态** 的传统 UDA 设定，加入 **主动标注、双向对齐或多锚点分布建模**，在 **医学、语义分割、检索** 等实际任务上实现了 **更强的泛化** 与 **更低的标注成本**。

---

### 3. 三维感知与重建  

| 论文 | 任务 | 关键技术 | 实验/结果 |
|------|------|----------|-----------|
| **[4] Object Disparity** | 直接预测 **对象层级视差**（无需 dense pixel disparity） | 基于 **SqueezeNet‑Object Disparity‑SSD (OD‑SSD)**，在不同相机基线、FOV、畸变下仍保持鲁棒性 | 在 KITTI 像素视差真值上误差与传统像素‑级方法相当，展示对 **相机参数无依赖** 的优势。 |
| **[18] Adaptive Graph Convolution (AdaptConv)** | 点云卷积 | **自适应卷积核** 由点的动态特征生成，避免固定核的同质化 | 在多基准点云分类/分割任务上超越 SOTA，证明 **特征驱动的卷积** 能捕捉更细粒度的局部关系。 |
| **[14] Deep Hybrid Self‑Prior for Full 3D Mesh Generation** | 从彩色点云恢复 **完整三维网格 + 纹理** | **3D‑CNN 生成初始网格 → 2D UV‑atlas 上的 2D‑CNN 自然先验**，两阶段分别利用 **3D 与 2D 自先验** 细化几何与纹理 | 在无额外训练数据的情况下，几何误差与纹理质量均领先现有方法。 |
| **[44] LIGA‑Stereo** | 立体视觉 3D 检测 | **LiDAR‑Geometry‑Aware** 模块为立体网络提供高层次几何特征；**2D 检测头** 为语义提供直接监督 | 在 KITTI 3D 检测上提升 **car 10.44%**, **ped 5.69%**, **cyclist 5.97%** mAP，显著缩小立体 vs LiDAR 检测差距。 |
| **[56] Vis2Mesh** | 大规模点云 → 网格 | **三步网络**：① 深度补全 → 可视性预测（点在虚拟视图中是否可见） ② 多视图可视性聚合 ③ **图割** 通过 **自适应可视性加权** 生成网格 | 对 **大规模室内/室外** 场景保持高效、可迁移，且仅在 2D 二分类上学习，大
