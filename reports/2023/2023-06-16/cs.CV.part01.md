# 2023-06-16 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑06‑16 计算机视觉（cs.CV）每日研究动态报告**  
（共 52 篇论文，归类后共 10 大热点方向）

---

## Ⅰ. 医疗图像大模型适配与鲁棒学习  

| 序号 | 论文 | 任务场景 | 方法亮点 | 实验/数据 |
|------|------|----------|----------|-----------|
| 1 | **MedFMC: A Real‑world Dataset and Benchmark For Foundation Model Adaptation in Medical Image Classification** | 5 大临床图像分类任务（胸片、病理切片、内镜、黄疸、糖尿病视网膜） | 首次提供 **真实临床数据**（22 349 张）与 **大模型适配基准**，评估 **few‑shot / in‑context learning** 在医学影像上的可行性 | 多种基线模型在 **准确率** 与 **计算成本** 两端对比 |
| 15 | **Label‑noise‑tolerant medical image classification via self‑attention and self‑supervised learning** | 医学图像分类（标签噪声） | 将 **对比学习** 与 **组内注意力 Mixup** 融合进常规监督流程，生成 **噪声抑制的混合样本**；自注意力驱动的权重混合提升鲁棒性 | 在合成噪声与真实噪声数据集上对多种噪声水平进行系统实验，显著优于 SOTA |
| 13 | **Echocardiography Segmentation Using Neural ODE‑based Diffeomorphic Registration Field** | 心脏超声视频分割（全序列） | 将 **Neural ODE** 用作跨帧 **光滑的微分配准场**，实现 **拓扑保持的时序分割**；无需显式时间一致性正则 | 在公开超声数据集上提升 **Hausdorff 距离**、**时间一致性** 与 **左心室射血分数 (LVEF) MAE**，整体超越前沿方法 |
| 21 | **Prototype Learning for Explainable Brain Age Prediction** | 脑龄回归（MRI 与胎儿超声） | **原型‑基** 回归框架，利用 **patch‑层级最优传输匹配** 获得 **可视化解释**；兼顾 **全局加权平均** 与 **局部相似度** | 在两个真实数据集上达到 SOTA 预测误差并提供实例级解释 |

**共性与趋势**  
- **大模型 / 自监督** 正在向医学领域迁移，**少样本适配** 与 **标签噪声容忍** 成为关键挑战。  
- **可解释性**（原型、Neural ODE）受到重视，以满足临床监管需求。  
- 数据规模仍是瓶颈，**MedFMC** 等真实临床基准的推出将极大促进方法公平比较。

---

## Ⅱ. 自动驾驶感知与拓扑推理  

| 序号 | 论文 | 任务 | 方法 |
|------|------|------|------|
| 2 | **The 1st‑place Solution for CVPR 2023 OpenLane Topology in Autonomous Driving Challenge** | 中心线 + 交通要素拓扑预测 | 两阶段框架：**PETRv2** 检测中心线，**YOLOv8** 检测交通元素；**MLP‑head** 直接预测拓扑图，OLS=55%（领先第二名 8 分） |
| 14 | **End‑to‑End Vectorized HD‑map Construction with Piecewise Bezier Curve** | 高精度向量化地图生成 | **BeMapNet**：Transformer‑加权 **IPM‑PE Align** 注入 3D 几何先验，**Piecewise Bezier Head** 直接输出控制点与段数，配套 **Point‑Curve‑Region Loss**；mAP 提升 ≥18% |
| 38 | **PanoOcc: Unified Occupancy Representation for Camera‑based 3D Panoptic Segmentation** | 摄像头 3D 全景分割（语义 + 实例） | **Voxel‑query** 跨帧/视图聚合，**粗‑细两阶段** 统一占用体表示；在 nuScenes 上刷新相机‑侧语义/全景分割 SOTA |
| 28 | **Vehicle Occurrence‑based Parking Space Detection** | 自动泊车位检测 | 基于 **实例分割检测车辆**，统计车辆出现热图生成泊位坐标；在 PKLot / CNRPark‑EXT 上 AP25=95.6%、AP50=79.9% |
| 30 | **Continual Adaptation of Vision Transformers for Federated Learning** | 联邦持续学习（视觉 Transformer） | **Prompt‑based** 参数高效适配，仅传输 **prompt + classifier**；服务器侧 **轻量蒸馏** 合并客户端模型，降低通信与计算开销，CIFAR‑100 / ImageNet‑R / DomainNet 上忘记率下降 ≤7% |

**共性与趋势**  
- **端到端向量化** 与 **统一占用表示** 成为下一代地图/感知框架的核心设计（BeMapNet、PanoOcc）。  
- **跨任务拓扑推理**（中心线+交通要素）通过 **多模态检测 + 轻量 MLP** 可显著提升整体拓扑质量。  
- **联邦学习** 与 **跨域适配**（UTOPIA、AUDA、Continual Fed）被视为提升实车部署鲁棒性的关键技术。

---

## Ⅲ. 稀疏/少样本学习与统一基准  

| 序号 | 论文 | 任务 | 关键贡献 |
|------|------|------|----------|
| 4 | **FewSAR: A Few‑shot SAR Image Classification Benchmark** | SAR 目标少样本分类 | 首个 **开源 Python 基准**（15 种经典方法），统一 **评估协议**；实验显示 **度量学习** 优于 **元学习 / 微调**，受数据偏差影响显著 |
| 5 | **FETNet: Feature Erasing and Transferring Network for Scene Text Removal** | 场景文字去除 | **Feature Erasing Module (FEM)** 消除文字特征，**Feature Transferring Module (FTM)** 基于注意力在多层间迁移特征；新数据集 **Flickr‑ST**（多类别标注）支持文字去除 + 分割 |
| 6 | **UTOPIA: Unconstrained Tracking Objects without Preliminary Examination via Cross‑Domain Adaptation** | 多目标跟踪跨域适配 | **自监督跨域适配**：不依赖任何人工先验，能从目标域反馈自行学习；在 MOTSynth→MOT17、MOT17→MOT20/VisDrone/DanceTrack 四个设置上 **MOTA / IDF1** 超越全监督、无监督与自监督 SOTA |
| 7 | **EVOPOSE: A Recursive Transformer For 3D Human Pose Estimation With Kinematic Structure Priors** | 3D 人体姿态提升 | **Structural Priors Representation (SPR)** 将人体运动学结构编码为特征；**Recursive Refinement (RR)** 递归利用估计结果进行二次优化；在 Human3.6M 与 MPI‑INF‑3DHP 上创 SOTA |
| 11 | **OCTScenes: A Versatile Real‑World Dataset of Tabletop Scenes for Object‑Centric Learning** | 真实场景对象中心学习 | 5000 场桌面场景、15 类对象、360° 多视角（每场 60 帧），兼容 **单图 / 视频 / 多视角** 评估；实验表明现有对象中心模型在真实数据上仍表现不足，提供提升方向 |
| 31 | **Investigating Prompting Techniques for Zero‑ and Few‑Shot Visual Question Answering** | VQA 零/少样本 | 系统研究 **question template**、**图像字幕增强**、**链式思考 (CoT) / Self‑consistency**；提出 **LLM‑导向后处理** 缓解自由文本评价偏差 |

**共性与趋势**  
- **统一基准**（FewSAR、OCTScenes）正逐步填补不同子域（SAR、真实对象中心）的评估空缺，促进方法可比性。  
- **特征擦除/转移**（FETNet）与 **结构先验递归**（EVOPOSE）展示了 **显式使用先验信息**（文字、运动学）可显著提升少样本/稀疏数据场景下的性能。  
- 在 **提示工程**（VQA）与 **跨模态自监督** 方向，**模板设计** 与 **多模态补充** 已被证实对少样本迁移至关重要。

---

## Ⅳ. 场景文字去除与图像复原  

| 序号 | 论文 | 核心任务 | 创新点 |
|------|------|----------|--------|
| 5 | **FETNet**（见上） | 场景文字去除（隐私保护） | 通过 **特征擦除 + 转移** 机制消除文字信息，提升背景重建质量，提出 **Flickr‑ST** 数据集 |
| 26 | **CANDID: Correspondence Alignment for Deep‑burst Image Denoising** | 多帧图像去噪 | **光流‑驱动的对应对齐** + **可变滤波核** 对每帧进行空间‑可变卷积，随后融合，取得 SOTA 去噪效果 |
| 10 | **A New Low‑Rank Learning Robust Quaternion Tensor Completion Method for Color Video Inpainting Problem and Fast Algorithms** | 彩色视频修复 | **Quaternion Tensor** 同时建模颜色耦合与时间演化；在低秩假设不足时通过 **Patch‑Learning‑Rearrange** 形成更小张量；提供 **全局收敛** 快速算法，PSNR/SSIM 超越现有方法 |

**共性与趋势**  
- **跨帧/跨视图对齐**（CANDID）和 **高阶张量表示**（Quaternion）正成为视频/多帧图像复原的主流技术。  
- **特征层级的显式控制**（FETNet 的 Feature Erasing）提供了更细粒度的噪声/文本抑制手段，为隐私保护与高质量复原提供新思路。

---

## Ⅴ. 模型效率：参数、内存、时间的统一优化  

| 序号 | 论文 | 目标任务 | 关键技术 |
|------|------|----------|----------|
| 16 | **Parameter‑efficient is not sufficient: Exploring Parameter, Memory, and Time Efficient Adapter Tuning for Dense Predictions** | 密集预测（COCO, ADE20K, Pascal VOC） | **E³VA**：低秩适配器的 **梯度回传高速路**，跳过冻结主干的反向传播；显著降低显存/训练时间，训练 Swin‑Large‑Cascade‑Mask‑RCNN 只需 GTX1080Ti、<1.5% 参数量 |
| 32 | **SLACK: Stable Learning of Augmentations with Cold‑start and KL regularization** | 自动数据增强搜索 | **Cold‑start** + **KL 正则** 直接从空搜索空间学习增强策略，放宽对先验增强的依赖；在多种基准上实现竞争性能 |
| 27 | **Towards Better Orthogonality Regularization with Disentangled Norm in Training Deep CNNs** | 正交化正则化 | **Disentangled 正交残差**（将对角线与相关项分离）+ **Relaxed Orthogonality** 适配大模型深度；在 CIFAR‑10/100 上提升 ResNet/WideResNet 性能并提升鲁棒性 |
| 33 | **Group Orthogonalization Regularization For Vision Models Adaptation and Robustness** | 过滤冗余、提升适应性 | **Group‑Ortho** 正则在同层过滤组间强制正交；在 Diffusion、ViT 适配及对抗训练中提升精度与稳健性 |
| 44 | **Systematic Architectural Design of Scale Transformed Attention Condenser DNNs via Multi‑Scale Class Representational Response Similarity Analysis** | 高效自注意力网络设计 | **ClassRepSim** 分析工具 → **STAC (Spatial Transformed Attention Condenser)** 模块；在 ImageNet64x64 上提升 Top‑1 Accuracy + 轻度 FLOPs/参数增长 |

**共性与趋势**  
- **适配器梯度高速路**（E³VA）与 **组正交化** 正在突破 “参数高效 ≠ 计算高效” 的壁垒，真正实现 **显存/时延** 双降低。  
- **自动增强** 与 **正交正则化** 为提升模型泛化提供了 **自监督/无额外标签** 的路径。  
- **系统性分析工具**（ClassRepSim）正逐步转向 **可解释的网络结构搜索**，帮助研究者快速定位效率‑效果折中点。

---

## Ⅵ. 多模态与视觉语言模型的突破  

| 序号 | 论文 | 应用场景 | 方法要点 |
|------|------|----------|----------|
| 12 | **Scaling Open‑Vocabulary Object Detection** | 开放词汇目标检测 | 使用 **OWL‑ST** 自训练伪框生成的 **Web‑Scale** 数据（≥1B 样本），解决标签空间与效率瓶颈；在 LVIS 稀有类上 AP 从 31.2% 提升至 44.6% |
| 24 | **Energy‑Based Cross Attention for Bayesian Context Update in Text‑to‑Image Diffusion Models** | 文本‑图像生成语义对齐 | 在每层 **Cross‑Attention** 引入 **能量模型 (EBM)**，梯度更新上下文向量，支持 **零样本组合生成** 与 **图像编辑** |
| 36 | **CLIP2Protect: Protecting Facial Privacy using Text‑Guided Makeup via Adversarial Latent Search** | 人脸隐私保护 | 两步：① **潜空间反向映射 + 模型微调** 重建原始人脸；② 使用 **Makeup 文本提示 + 身份保持正则** 搜索对抗潜码，实现 12% 绝对提升的黑盒转移成功率 |
| 47 | **Vision‑Language Models can Identify Distracted Driver Behavior from Naturalistic Videos** | 驾驶分心检测 | **CLIP** 零样本视觉特征 + **微调**，实现帧级与视频级分心行为分类，在两公开数据集上达 SOTA 零样本与微调表现 |
| 48 | **Meta‑Personalizing Vision‑Language Models to Find Named Instances in Video** | 视频中个体检索（“我的狗 Biscuit”） | **Meta‑personalization**：在 VLM 词表中加入 **实例特定嵌入**（共享+类别特征）；使用 **自动转录 + 视觉‑语言相似度** 进行
