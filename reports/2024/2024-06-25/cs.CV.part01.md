# 2024-06-25 · cs.CV · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑25 计算机视觉（cs.CV）每日研究动态报告**  
*共计 71 篇论文（第 1/1 部分）*  

---

## 1. 本日热点方向概览  

| 方向 | 关键议题 | 代表性论文（篇号） |
|------|----------|-------------------|
| **人脸隐私与公平** | 面部身份匿名、个性化编辑、性别偏差、合成图像检测 | 1、3、16、35 |
| **医药影像的协作学习** | 任务‑无关联的联邦学习、自监督特征编码、测试时生成式增强、贝叶斯 TTA | 2、40、46、37 |
| **点云 & 3D 场景** | 点云补全 / 分割 / 注册 / 全局建模、状态空间模型 (SSM)、Promptable 3D 分割 | 5、9、11、13、21、31、32、52 |
| **扩散模型的高效化** | 基于 Diffusion Transformer (DiT) 的量化、统一的掩码‑噪声自监督、视觉感知对齐、模型压缩 | 12、49、44、45、26、28、57 |
| **多模态大模型（LLM / VLM / MLLM）** | 多模态检索、视觉问答、机器人定位、视频叙事、视觉‑语言导航、指令调优 | 31、54、61、64、60、55、58 |
| **数据合成、基准与评估** | 大规模合成数据集（Implicit‑Zoo、BioTrove、UHD‑IQA、XAMI）、可复现评测平台 (NerfBaselines) | 10、20、28、34、13、24、27 |
| **视频理解与生成** | 长视频 QA、视频帧插值、视频在暗环境下的动作识别、视频遮挡检测、视频占用模型 | 5、8、15、43、70、69 |
| **嵌入式/低功耗视觉** | 事件相机 neuromorphic 推理、SNN 硬件、Mamba‑类长序列模型、轻量化姿态 & 目标检测 | 30、42、57、36、71 |
| **应用层面创新** | 城市变化监测、头发/头皮诊断、手写文档问答、牙科诊断、手术力估计、超分辨率、光学成像设计 | 4、24、14、62、50、59、65 |

> **总体趋势**：  
> 1. **自监督+联邦** 正在成为医学影像“跨机构、跨任务”训练的主流思路；  
> 2. **扩散模型** 继续向 **高效化**（量化、统一自监督）和 **可解释化**（演化嵌入）演进；  
> 3. **点云/3D 场景** 正在借助 **状态空间模型、双通道融合、Promptable 设计** 等手段突破 transformer 的二次复杂度瓶颈；  
> 4. **多模态大模型** 与 **基础视觉模型（ViT、SAM）** 的深度耦合，为 **机器人定位、视觉导航、视频叙事** 提供了“语言+视觉+几何”的统一接口；  
> 5. **大规模标注/合成数据集**（Implicit‑Zoo、BioTrove 等）正为新任务提供了足够的训练/评估资源，推动了 **跨域、跨模态** 的研究加速。

---

## 2. 代表性工作与核心贡献（按方向组织）

### 2.1 人脸隐私、身份编辑与公平

| 论文 | 核心贡献 | 方法亮点 | 评估/实验 |
|------|----------|----------|-----------|
| **[1] Facial Identity Anonymization via Intrinsic and Extrinsic Attention Distraction** | 首创 **双向注意力分散**（Intrinsic‑Identity 与 Extrinsic‑Identity）在特征空间与视觉线索层面同步匿名化。 | ① 通过 **intrinsic attention** 抑制特征层身份信息；② 通过 **extrinsic attention** 改变外观与几何结构；③ 支持用户可交互的 **个性化匿名**。 | 在 **多个公开人脸数据集**（CelebA‑HQ、FFHQ 等）上实现了比 SOTA（e.g., FaderNet、DeepPrivacy）更高的身份保护率与视觉质量（LPIPS、FID）。 |
| **[3] LIPE: Learning Personalized Identity Prior for Non‑rigid Image Editing** | 提出 **两阶段框架**：① 用少量同一主体图像学习 **个人化身份先验**；② 将该先验注入文本‑to‑image diffusion 进行 **非刚性编辑**（如姿态、表情）。 | - 通过 **个性化微调** 保证编辑前后一致性；<br>- 引入 **身份先验 token** 以约束扩散过程。 | 在 **CelebA‑HQ / FFHQ** 上对比前沿方法（e.g., DreamBooth、Textual Inversion）显示在 **定量指标（ID‑Score、FID）** 与 **定性视觉一致性** 上均有显著提升。 |
| **[16] Less can be more: representational vs. stereotypical gender bias in facial expression recognition** | 系统分析 **表情识别** 数据集（AffectNet）中两类性别偏差：*representational*（样本分布） vs. *stereotypical*（标签倾向）。 | - 通过 **构造不同偏差强度的子集**；<br>- 多模型（ResNet, ViT, Swin）实验验证 **代表性偏差** 影响有限，**刻板偏差** 对特定类别影响显著。 | 结果提示 **仅去除单一性别的样本** 并不足以消除模型偏差，需针对 **刻板标签** 进行主动纠正。 |
| **[35] Detection of Synthetic Face Images: Accuracy, Robustness, Generalization** | 建立 **FF5** 数据集（5 类最新生成模型，包括 diffusion），评估合成面孔检测的 **准确率、鲁棒性、跨模型泛化**。 | - 使用 **YOLO‑style 检测头** 同时定位局部合成区域；<br>- 通过 **数据增强** 提升对压缩、分辨率下降的鲁棒性。 | 在 **已知生成器** 上几乎 **100%** 的检测率；对 **未知生成器**（Realistic Vision）表现差，且对 **对抗攻击** 极易失效，突显 **跨生成器泛化** 的技术空白。 |

**趋势解读**  
- **身份先验+注意力分散** 为实现 **可编辑、可控制的匿名化** 打下基础，后续可能结合 **可解释隐私指标**（如信息熵）进一步量化匿名程度。  
- **偏差分析**表明对 **标签层面的刻板印象** 进行主动校准（如对抗偏差正则）比仅平衡数据分布更关键。  

---

### 2.2 医学影像的任务‑无关联联邦学习 & 生成式增强

| 论文 | 核心贡献 | 方法亮点 | 评估 |
|------|----------|----------|------|
| **[2] Task‑Agnostic Federated Learning** | 首次在 **联邦学习** 中引入 **任务无关**（即不同医院的任务不公开）与 **跨任务泛化** 的自监督框架。 | - 使用 **Vision Transformer** 作为全局特征编码器进行 **对比学习**；<br>- **无需标签**（仅 5% 训练数据）即保留 **90% F1**，显著降低数据标注成本。 | 在 **多家医院的非 IID 医学影像（CT、MRI）** 上验证，表现优于传统 FedAvg、FedProx。 |
| **[40] Test‑time Generative Augmentation for medical image segmentation (TTGA)** | 在 **推理阶段** 引入 **基于 diffusion inversion 的生成式增强**，并提供 **像素级误差估计**。 | - **Masked Null‑Text Inversion** 使得增强聚焦于目标结构；<br>- **双路径去噪** 平衡细节保留与随机性。 | 在 **9 种分割任务（9 数据集）** 中 DSC 提升 **0.1%‑2.3%**，并实现 **不确定性估计**（误差热图）。 |
| **[46] BayTTA: Uncertainty‑aware medical image classification with Bayesian Model Averaging** | 将 **贝叶斯模型平均** 融入 **Test‑time Augmentation**，对每个增强视图的后验进行加权。 | - 自动学习 **每个 TTA 变体的可信度**；<br>- 在 **皮肤癌、乳腺癌、胸片** 三大医学分类任务上提升 **准确率+鲁棒性**。 | 与传统均值 TTA 对比，提升 **0.5%‑2.1%** 的分类准确率，并显著降低对噪声的敏感度。 |
| **[37] Toward Universal Medical Image Registration via Sharpness‑Aware Meta‑Continual Learning (SAMCL)** | 通过 **Meta‑Learning + 经验回放** 在 **顺序学习** 场景下实现 **多模态（脑 MR、腹部 CT、肺 CT、MR‑CT 跨域）** 注册的统一模型。 | - **Sharpness‑Aware** 正则化提升模型在新任务上的 **稳健性**；<br>- **经验回放** 防止灾难性遗忘。 | 四个公开数据集上 **误差低于或等于** 单任务或多任务集中训练基线。 |

**趋势解读**  
- **自监督 + 联邦** 已成为 **跨机构、跨任务** 医学视觉的可行路径，未来可能结合 **差分隐私** 与 **可解释特征** 进一步提升安全性。  
- **生成式 Test‑time Augmentation** 与 **贝叶斯 TTA** 正在向 **不确定性量化** 与 **鲁棒性提升** 两个方向收敛，为临床部署提供更可靠的“安全网”。  

---

### 2.3 点云 / 3D 场景感知与建模

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[5] Disentangled Motion Modeling for Video Frame Interpolation (MoMo)** | 将 **光流** 视为低频运动分量，用 **Diffusion‑based Motion Model** 进行生成，降低对像素空间的高耗算。 | - 两阶段训练：① 先学习 **帧‑流** 生成；② 用 **U‑Net for optical flow** 的 **Motion Diffusion** 产生双向光流。 | 在 **VFI Benchmarks (UCF101, Vimeo90K)** 上的 **LPIPS、VMAF** 超越所有 SOTA GAN‑VFI 方法。 |
| **[9] DMF‑Net: Image‑Guided Point Cloud Completion** | 引入 **双通道模态融合**（图像全局形状 + 部分点云局部细节）与 **Shape‑Aware Upsampling Transformer** 完成 **从单视图图片生成完整点云**。 | - **Coarse‑to‑fine** 两阶段；<br>- 使用 **双层 Transformer** 处理局部几何与全局形状。 | 在 **ShapeNet‑ViPC** 上取得 **显著的 CD、EMD** 改进，优于最新 **PoinTr、PointAttn**。 |
| **[11] Masked Generative Extractor (Point‑MGE)** | 将 **VQ‑VAE** 与 **Masking** 融合，实现 **离散语义特征** 与 **生成式点云** 的双向提升。 | - **滑动掩码比例** 平滑过渡从表示学习到生成学习；<br>- 在 **ModelNet40 / ScanObjectNN** 分类任务上分别提升 **+1.0% / +5.5%**。 | 同时支持 **条件 / 无条件** 3D 形状生成，质量接近专业 CAD 软件。 |
| **[13] NerfBaselines** | 为 **NeRF / 3DGS** 系列提供 **统一、可复现的评估框架**，解决评测协议不统一导致的虚假 SOTA 问题。 | - 自动化 **环境安装、数据下载、基准跑分**；<br>- 开放 **Web Demo** 对比多方法。 | 在 **Blender、LLFF** 等公开基准上复现原论文指标，验证了评估一致性。 |
| **[21] Pamba: Enhancing Global Interaction in Point Clouds via State Space Model** | 将 **Mamba（SSM）** 引入点云，提出 **多路径序列化** 与 **ConvMamba** 兼顾全局长程与局部几何。 | - **线性时间复杂度**；<br>- **多尺度特征树** 解决点云无序性。 | 在 **ScanNet v2、ScanNet200、S3DIS、
