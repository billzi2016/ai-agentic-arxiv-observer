# 2022-11-02 · cs.CV · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑02 cs.CV 研究动态报告  
**信息来源**：本日 arXiv 上 57 篇 cs.CV 论文的标题与摘要（全部原文已完整阅读）。  
**撰写原则**：严格依据摘要，不增添未出现的信息；保留所有专有名词、模型、数据集名称；面向非专业读者，兼具科普与技术细节。

---

## 1. 当日热点概览

| 主题 | 论文数量 | 代表性工作 | 关键技术趋势 |
|------|----------|------------|--------------|
| **自监督 / 无监督学习** | 9 | “ST‑LSTM + GAN for Video Anomaly Detection”, “NLCL + Asymmetric Contrastive for Unsupervised Deraining”, “ReCo (Relation‑aware Contrastive SSL)”, “RegCLR (Tabular Representation Learning)”, “Joint Data & Feature Augmentation for Point Clouds”等 | • 融合时序记忆（ST‑LSTM）或对比学习（NLCL、ReCo）<br>• 多模态自监督（RegCLR 对表格/文档图像）<br>• 通过数据/特征层面的增强提升点云自监督效果 |
| **少样本 / 开放词汇学习** | 7 | “TSAA (Two‑Stage Anchor Assignment)”, “VTP‑OVD (Visual‑Text Prompt for Open‑Vocabulary Detection)”, “tSF (Transformer‑based Semantic Filter)”, “AMTNet (Adaptive Metrics)”, “Spatial Reasoning for Few‑Shot Detection” | • 引入**细粒度视觉‑文本提示**、**Transformer 语义过滤**、**自适应距离融合**来提升 few‑shot / open‑vocab 检测的鲁棒性 |
| **多模态跨域 / 隐私保护** | 6 | “Source‑free UDA for Medical Segmentation”, “Deep Virtual‑to‑Real Distillation for Pedestrian Crossing”, “WITT (Wireless Image Transmission Transformer)”, “Bias‑Aware Face Mask Detection (BAFMD)”, “My Face My Choice (Privacy‑Enhancing Deepfakes)”, “Backdoor Defense via Suppressing Model Shortcuts” | • 通过 **源数据不泄露**（optimal‑transport 匹配）实现跨域医学分割<br>• 虚实混合 **Distillation** 将合成行人数据迁移到真实数据<br>• 采用 **Transformer**、**Optical‑Channel‑State** 适配无线传输<br>• 发布 **偏置感知** 与 **隐私保护** 数据集 |
| **3D 感知与点云处理** | 8 | “OPA‑3D (Occlusion‑Aware Pixel‑Wise Aggregation)”, “DCI‑Net (Decoupled Cross‑scale Cross‑view Interaction)”, “AS‑PD (Arbitrary‑Size Downsampling)”, “WHCN (Weighted Hypergraph Conv for Weakly‑Supervised Segmentation)”, “Scale‑and‑Shear Attack (SS‑Attack)”, “Cluster‑Based Autoencoders for Volumetric Point Clouds”, “Neural Systematic Binder (SysBinder)”, “Data‑Level Lottery Ticket for ViTs” | • **单阶段**、**双流** 结构提升单目 3D 检测鲁棒性<br>• **跨尺度/跨视图交互** 改善暗光立体增强<br>• **任意尺寸下采样** 与 **超图卷积** 实现任务感知点云抽样/分割<br>• **对抗攻击** 通过几何变换提升 3D 攻击的迁移性 |
| **视频/时序理解** | 5 | “ST‑LSTM + GAN for VAD”, “DyAnNet (Scene‑Dynamicity Guided Self‑trained VAD)”, “Deep Virtual‑to‑Real Distillation for Pedestrian Crossing”, “Semi‑Supervised Temporal Action Segmentation”, “Fine‑grained Human Activity Recognition Using Virtual On‑body Acceleration” | • 学习 **长短时空规律**、**动态性** 分数来提升异常检测<br>• 通过 **虚拟‑真实蒸馏** 扩展行人穿越预测数据<br>• 融合 **顺序约束** 与 **多流蒸馏** 进行半监督动作分段 |
| **数据集与评测资源** | 6 | “CarDD (Car Damage Detection)”, “Virtual‑PedCross‑4667”, “Bias‑Aware Face Mask Detection (BAFMD)”, “DEArt (European Art)”, “Chinese CLIP”, “MuMIC (Multi‑label Image Classification)”，以及“CLIP‑Sculptor” | • 细分 **汽车损伤**、**艺术绘画**、**跨语言 CLIP**、**多标签商业图像** 场景，为模型评估提供新基准 |
| **其他创新** | 14 | “Practical Phase Retrieval Using Double Deep Image Priors”, “Alternating Phase Langevin Sampling with Implicit Denoiser Priors”, “Audio‑Lip Memory for Talking‑Face Generation”, “CAMANet for Radiology Report Generation”, “Attention‑based Neural Cellular Automata”, “Uncertainty‑aware DNN for Multi‑Modal Camera Localization”, “CircleSnake (Circle‑based Instance Segmentation)”, … | • **深度先验**（双深度图像先验、噪声去噪器）的相位恢复新思路<br>• **记忆‑驱动**音‑唇对齐提升说话人嘴形同步<br>• **图像‑语言** 跨模态对齐用于医学报告生成<br>• **结构化模型**（SysBinder）实现对象‑因素的系统化绑定<br>• **精细几何表示**（CircleSnake）在医学实例分割中显著提升 AP 与 Dice |

---

## 2. 关键技术与代表性工作

### 2.1 自监督 / 无监督学习的多模态扩展

| 论文 | 任务 | 方法亮点 | 实验 |
|------|------|----------|------|
| **Exploiting Spatial‑temporal Correlations for Video Anomaly Detection** | 无监督视频异常检测 | 长短时空 LSTM（ST‑LSTM）+ GAN 对抗学习，显式记忆外观‑运动演化规律；利用时空相关性提升判别能力 | 在 UCSD‑Ped2、CUHK‑Avenue、ShanghaiTech 上分别取得 96.7%、87.8%、73.1% 的 AUC，超过多数 SOTA |
| **DyAnNet** | 无监督 VAD（自监督） | 基于 Isolation‑Tree 的聚类产生伪异常分数；另建光流分支产生“动态性”分数；两分支通过交叉网络细化 | 在 UCF‑Crime、CCTV‑Fights、UBI‑Fights 上实现与监督方法相近的精度 |
| **Unsupervised Deraining (NLCL)** | 无监督雨滴去除 | **非局部对比学习**：同层图像块正样本、雨滴块负样本；提出 **Asymmetric Contrastive Loss**，利用雨滴与背景维度差异；同时收集大规模真实雨滴数据集 | 在合成/真实雨滴基准上显著优于传统监督方法 |
| **ReCo: Relation‑aware Contrastive SSL** | 通用视觉表征学习 | 引入 **全局分布相似度对齐** 与 **局部插值一致性**；兼顾实例间的语义关联，避免同类被错误当作负样本 | 在 ImageNet‑100、CIFAR‑10/100 上提升 1‑2% Top‑1；对下游检测/分割均有提升 |
| **RegCLR** | 表格/文档图像的自监督表征 | 将 **对比学习**（MAE）与 **正则化对比**（Barlow Twins）相结合；对 **Vision Transformer** 进行多任务数据增强 | 在 EHR‑screen、Word/LaTeX 表格等三类场景中 AP、mAP 分别提升 4.8%~12% |
| **Joint Data & Feature Augmentation for Point Clouds** | 点云自监督 | 同时在 **欧氏空间**（采样+图生成）和 **特征空间**（特征扰动）进行数据扩增；对比学习框架融合两类增强 | 在 ModelNet40 分类、ShapeNet 部分分割任务上实现 SOTA |

**趋势解读**  
- **时空记忆模块 + 对抗学习** 正在成为无监督异常检测的主流组合。  
- **非局部对比 + 维度不对称** 让网络能够利用图像内部的自相似性，特别适用于天然噪声显著的任务（如去雨）。  
- **跨模态自监督**（RegCLR）已从纯视觉扩展到文档、表格等结构化图像，显示出 Vision‑Language 预训练的广泛迁移潜力。

### 2.2 少样本 / 开放词汇学习

| 论文 | 任务 | 创新点 | 实验 |
|------|------|--------|------|
| **TSAA** | 密集场景目标检测的 anchor drift 解决 | 两阶段 anchor 赋值：使用预测框而非固定 anchor 计算 IoU，动态匹配 | 在 CrowdHuman、COCO 上提升 RetinaNet、Faster‑RCNN、YOLOv3 AP 3‑5% 无额外计算 |
| **VTP‑OVD** | Open‑Vocabulary 检测 | **细粒度视觉‑文本提示**：可学习的文本提示驱动像素级对齐；视觉提示模块提供“待预测类”先验 | 在 COCO 未见类上达 31.5% mAP，刷新 SOTA |
| **tSF** | Few‑Shot 学习通用模块 | **Transformer‑based Semantic Filter**：将基类语义过滤嵌入到 Transformer；参数仅 0.5× 标准块 | 在 mini‑ImageNet、Tiered‑ImageNet 等 5‑way 分类提升约 2% |
| **AMTNet (Adaptive Metrics Module)** | Few‑Shot 分类 | **自适应多距离融合**：分离 metric‑prediction 融合与 metric‑loss 融合；配合 **全局自适应损失** | 在 Meta‑Dataset、CUB 等基准上超 2% |
| **Spatial Reasoning for Few‑Shot Detection** | 少样本目标检测 | 构建 **RoI‑图卷积网络** 捕捉 novel‑base 区域几何关联；**空间数据增强** 随机缩放全部对象 | 在 PASCAL‑VOC、COCO‑FewShot 上显著超越前沿 |

**趋势解读**  
- **动态匹配 / 预测驱动** 的 anchor 赋值方案（TSAA）正在解决拥挤检测中的系统性偏差。  
- **视觉‑文本提示** 让大规模 VLM（如 CLIP）在检测层面实现细粒度对齐，开启了 **open‑vocab detection** 的新篇章。  
- **多距离自适应融合** 和 **Transformer 语义过滤** 为 few‑shot 学习提供了更灵活的特征度量方式，提升跨任务通用性。

### 2.3 多模态跨域迁移与隐私安全

| 论文 | 场景 | 关键技术 | 隐私/安全贡献 |
|------|------|----------|--------------|
| **Unsupervised Model Adaptation for Source‑free Segmentation of Medical Images** | 医学图像分割（跨 MRI/CT） | **源‑特征近似 + Optimal‑Transport 距离**，在不访问源数据的情况下构造共享 latent space | 保证 **患者数据不泄露**，在源‑free 条件下仍达竞争性能 |
| **Deep Virtual‑to‑Real Distillation for Pedestrian Crossing Prediction** | 行人过街预测 | **虚实蒸馏**：利用大规模合成视频（Virtual‑PedCross‑4667）迁移至真实数据集 JAAD、PIE | 通过合成数据补足真实场景稀缺，提升跨域鲁棒性 |
| **WITT (Wireless Image Transmission Transformer)** | 语义通信（无线图像传输） | **Swin‑Transformer** 为主干；**空间调制模块** 根据 CSI 调整 latent 表征 | 单模型适配不同信道，实现 **端到端** 语义传输的弹性 |
| **Bias‑Aware Face Mask Detection (BAFMD)** | 口罩检测 | 收集 **Twitter 全球图片**，保证种族、年龄均衡；对比现有数据集展示偏差消除 | 为公共安全监控提供 **公平、无偏** 的检测模型 |
| **My Face My Choice** | 社交媒体人脸匿名化 | **隐私增强 Deepfakes**：在未授权人脸上生成随机、不可辨认的深度伪像；新指标测量 “相似度下限” | 实现 **用户可控** 的隐私保护，显著降低 7 种 SOTA 人脸识别器的准确率 |
| **Backdoor Defense via Suppressing Model Shortcuts** | 通用 DNN 背门防御 | 通过 **抑制关键 skip‑connection** 输出来削弱后门触发的 Shortcut 学习；随后 fine‑tune 恢复性能 | 在 CIFAR‑10/100、GTSRB 上将 ASR 降至 < 5% |
| **Untargeted Backdoor Attack against Object Detection** | 目标检测后门 | **poison‑only、untargeted** 攻击；触发后使检测器失去对任何含触发图案的物体检测能力 | 在 COCO/ Pascal‑VOC 上展示数字与实体攻击的双重有效性 |

**趋势解读**  
- **源‑free UDA** 正在成为医疗图像跨域适配的标准做法，兼顾 **隐私合规** 与 **性能**。  
- **合成‑真实蒸馏** 为缺少标注的时空行为预测（如行人过街）提供了可行的“数据放大”路径。  
- **视觉‑语言预训练** 与 **无线感知** 的结合预示着“语义通信”将从实验室走向实际部署。  
- **后门防御** 与 **隐私增强 Deepfake** 形成了攻防两端的最新技术生态。

### 2.4 3D 感知、点云与立体图像增强

| 论文 | 任务 | 方法核心 | 实验亮点 |
|------|------|----------|----------|
| **OPA‑3D** | 单目 3D 检测 | **双流**：几何流（可见深度 + depth‑bbox 残差）+ 上下文流；**遮挡感知像素级聚合** | 在 nuScenes、ApolloScape、Argoverse 上
