# 2024-01-01 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑01 cs.CV 当日研究动态报告  

**报告撰写原则**  
- 仅依据论文摘要中的信息进行归纳，严格避免任何推断或捏造。  
- 专有名词、模型、数据集、方法名称全部保留原英文写法。  
- 兼顾专业深度与科普可读性，使非专业读者也能把握核心创新。  

---

## 1. 关键热点方向概览  

| 方向 | 关注核心 | 代表性论文（编号） |
|------|----------|-------------------|
| **NeRF 与 3D 视图合成** | 单张/模糊图像条件下的细节恢复、实时渲染、去模糊 | 1、19、21 |
| **Diffusion‑驱动图像/视频生成与增强** | 生成细节、跨模态对齐、无文本控制、去雾/去模糊 | 14、15、31 |
| **视频/图像隐写与安全** | 鲁棒隐写、生成式视频隐写、模型后门、利用网络空洞 | 4、33、34 |
| **视觉‑语言/跨模态预训练** | 对比学习与生成结合、长文本视听、提示调优 | 5、23 |
| **姿态/动作捕捉与运动估计** | 半监督目标检测、轻量动作捕获、运动模型自监督微调 | 7、22、24 |
| **医学影像与三维人脸** | 混合 CNN‑Transformer、深度图去噪、CT 重建 | 12、18、11 |
| **点云/非栅格数据的自相似性** | 连续表示统一非局部自相似、跨网格数据处理 | 9、25 |
| **文本‑到‑3D 人体模型** | 代码本驱动属性可控、伪数据扩增 | 10 |
| **多视角/多模态检索与检索增强** | 细粒度文本‑视频检索、粗细粒度特征、检索‑增强字幕生成 | 8、17 |
| **光流、光照与去雾/去雨** | 高效光流、夜间去雨、去模糊 NeRF、曝光分段 | 20、13、19、16 |
| **Wi‑Fi CSI → 行为识别** | 方向天线、跨域数据增强、长距离穿墙感知 | 29、32 |
| **图像边缘/结构感知** | 边界注意力、几何结构学习 | 28 |
| **OCR 与跨域文本识别** | 参数化残差适配器、少量微调 | 30 |
| **点云目标检测** | 多级特征融合、可变形 DETR | 27 |

> **总体趋势**：  
> 1) **跨模态融合**（Diffusion + GAN、Vision‑Language 对齐）在细节增强与数据稀缺场景中愈发重要。  
> 2) **推理时无微调**的通用化 NeRF 方法（如 GD²‑NeRF）与 **实时渲染**（3D Gaussian Splatting）正逐步突破计算瓶颈。  
> 3) **安全与隐私**议题从传统图像隐写拓展到 **生成式视频隐写**、**模型供应链后门**，并利用网络的“空洞”特性进行隐蔽信息嵌入。  
> 4) **轻量化、低成本感知**（Smartwatch + 头戴摄像头、ESP32 + 定向天线）使得动作捕获与穿墙活动识别进入消费级应用。  
> 5) **医学影像**中 **CNN‑Transformer 混合** 与 **局部坐标网络**（Glimpse）对 OOD（分布外）鲁棒性提供了新思路。  

---

## 2. 代表性工作细分与核心贡献  

### 2.1 NeRF 与 3D 视图合成  

| 编号 | 题目 | 主要贡献 |
|------|------|----------|
| **1** | **GD²‑NeRF: Generative Detail Compensation via GAN and Diffusion for One-shot Generalizable Neural Radiance Fields** | - 解决“一张图像生成新视角”时的模糊问题。<br> - **One-stage Parallel Pipeline (OPP)** 将 **GAN** 融入传统 OG‑NeRF，利用训练集分布先补足细节，提高 LPIPS/FID 与 PSNR/SSIM 的平衡。<br> - **Diff3DE** 采用预训练 **2D diffusion** 模型在细节上进行进一步补足，保持 3D 一致性。<br> - 完全 **无 fine‑tuning**，在合成和真实数据集上均显著提升细节。 |
| **19** | **Sharp‑NeRF: Grid‑based Fast Deblurring Neural Radiance Fields Using Sharpness Prior** | - 采用 **grid‑based** 结构取代 MLP，训练时间下降至 0.5 h。<br> - 引入 **sharpness prior**：为每个像素学习空间变化的模糊核，显式建模模糊程度。<br> - 在含模糊的基准上，实现色彩、细节的显著提升。 |
| **21** | **Deblurring 3D Gaussian Splatting** | - 首次针对 **3D Gaussian Splatting**（实时渲染）提出去模糊方案。<br> - 使用一个小 **MLP** 调整每个 Gaussian 的协方差，以表达训练图像的模糊程度。<br> - 保持实时渲染速度的同时，恢复细腻清晰的纹理。 |

> **科普解释**：NeRF（神经辐射场）本质上是把场景的光线信息编码进一个神经网络，能够从任意角度渲染照片。传统方法需要多张图片来学习场景细节，而这些新工作通过 GAN、Diffusion 或 sharpness prior 等“外部知识”，让 **只用一张图片** 也能生成 **清晰、细节丰富** 的新视角，并且训练/推理效率更高。

---

### 2.2 Diffusion 模型在图像/视频任务中的新应用  

| 编号 | 题目 | 创新点 |
|------|------|--------|
| **14** | **Diffusion Models, Image Super-Resolution And Everything: A Survey** | - 系统性梳理 **Diffusion** 在 **图像超分** 中的理论与实践，涵盖 **conditioning、guidance、zero‑shot** 等最新技术。 |
| **15** | **DiffMorph: Text‑less Image Morphing with Diffusion Models** | - 通过 **sketch‑to‑image** 模块把用户绘制的草图作为控制信号，实现 **无文本** 的图像混合与形态变换。<br> - 采用预训练 **text‑to‑image diffusion**，在保持原图结构的同时加入草图引导，实现艺术家的交互式创作。 |
| **31** | **DiffAugment: Diffusion based Long‑Tailed Visual Relationship Recognition** | - 先用 **WordNet** 在语言空间扩增长尾类，再用 **Diffusion** 生成对应的视觉嵌入，实现 **长尾视觉关系识别** 的显著提升。<br> - 引入 **hardness‑aware diffusion** 与 **subject/object‑based seeding**，提高生成样本的判别性。 |

> **科普**：Diffusion 模型在过去几年里成为“图像生成的新秀”。它们通过逐步“去噪”把随机噪声转化为结构化图像。本系列工作把 **Diffusion** 当作 **细节补足器**（图像/视频去模糊、长尾类扩增）或 **交互式创作工具**（草图控制），展示了从“生成”到“增强”全链路的可能性。

---

### 2.3 隐写、模型安全与后门  

| 编号 | 题目 | 核心方法 |
|------|------|----------|
| **4** | **From Covert Hiding to Visual Editing: Robust Generative Video Steganography** | - 把秘密信息藏入 **视频语义特征**（而非像素层），通过 **面部换脸** 场景展示隐藏过程。<br> - 端到端网络 **RoGVS** 在 OSN 常见的压缩、裁剪等失真下仍保持高容量与鲁棒性。 |
| **33** | **Backdoor Attack on Unpaired Medical Image‑Text Foundation Models: A Pilot Study on MedCLIP** | - 将 **错误配对标签** 当作后门触发（**BadMatch**），再加上 **BadDist**（在对比学习中人为拉开干净与投毒样本的距离），在 **MedCLIP** 中实现隐蔽的模型后门。<br> - 实验证明现有防御难以检测此类 “标签不匹配” 攻击。 |
| **34** | **Null Space Properties of Neural Networks with Applications to Image Steganography** | - 将 **线性空洞** 的概念推广到 **非线性神经网络**，发现网络对某些输入分量“视而不见”。<br> - 利用这些空洞构造 **图像隐写**：表面上是普通图像，内部却携带可被网络解释为特定类别的隐藏信息。 |

> **科普**：隐写是把信息藏进看似普通的媒体中。传统做法改像素，容易被压缩破坏；**生成式隐写**（如 4）改的是 **语义特征**，更抗失真。与此同时，**模型后门**（33）和 **网络空洞利用**（34）提醒我们，**大模型的训练数据质量**和 **对抗检测** 必须同步提升。

---

### 2.4 视觉‑语言、跨模态预训练  

| 编号 | 题目 | 创新点 |
|------|------|--------|
| **5** | **PROMPT‑IML: Image Manipulation Localization with Pre‑trained Foundation Models Through Prompt Tuning** | - 首次把 **大规模视觉基础模型**（如 CLIP）用于 **图像篡改定位**（IML），并通过 **Prompt‑tuning** 让模型关注 **语义+高频** 双视角。<br> - 引入 **Feature Alignment and Fusion** 模块，实现语义特征与高频特征的有效融合。 |
| **23** | **COSMO: COntrastive Streamlined MultimOdal Model with Interleaved Pre‑Training** | - 将 **对比损失** 融入 **自回归视觉‑语言模型**（Flamingo 系列），划分为 **单模文本** 与 **多模** 两部分，显著降低可学习参数（34%）且仅用 72% 数据即可达到 **OpenFlamingo** 的性能。<br> - 同时发布 **VideoDatasetName**（首个长文本视频数据集），提升模型在 **视频‑文本任务** 上的表现。 |

> **科普**：传统视觉‑语言模型往往是 **文本‑图像对齐**（比如 CLIP）或 **文本生成**（比如 Flamingo），但很少兼顾两者的优势。**PROMPT‑IML** 通过 “提示调优” 把大模型的 **语义理解** 带入 **伪造检测**，而 **COSMO** 则在 **大模型参数规模** 与 **数据需求** 之间做了高效折中。

---

### 2.5 目标检测、姿态捕获与运动模型  

| 编号 | 题目 | 亮点 |
|------|------|------|
| **7** | **Credible Teacher for Semi‑Supervised Object Detection in Open Scene** | - 解决 **开放场景半监督检测**（O‑SSOD）中出现的 **未知目标** 对已知目标的干扰。<br> - 引入 **交互式教学机制**：使用 **灵活标签** 过滤不可靠伪标签，逐步降低不确定性。 |
| **22** | **Mocap Everyone Everywhere: Lightweight Motion Capture With Smartwatches and a Head‑Mounted Camera** | - 只用 **两只智能手表 + 头戴摄像头** 实现 **全身 3D 动作捕捉**，相较传统 6+ IMU 系统成本低  >80%。<br> - 通过 **6D 头部姿态融合** 与 **多阶段 Transformer 回归** 解决稀疏传感的歧义。 |
| **24** | **Refining Pre‑Trained Motion Models** | - 将 **监督预训练运动模型** 与 **自监督微调** 结合，采用 **循环一致性** 过滤可靠伪标签，再进行 **稀疏‑密集** 的标签再平衡，实现在真实视频上提升 **光流** 与 **长程像素跟踪** 的精度。 |

> **科普**：在**半监督检测**中，模型会用未标记数据自行生成“伪标签”。如果场景中出现 **未知类别**，这些伪标签容易出现误导。**Credible Teacher** 用“可信老师”机制动态过滤错误标签，使检测更稳健。**Mocap Everyone Everywhere** 则把**可穿戴**硬件和 **视觉** 融合，让普通人也能在室内外捕捉完整动作，推动 AR/VR 内容生成的普及。

---

### 2.6 医学影像与 3D 人脸  

| 编号 | 题目 | 关键技术 |
|------|------|----------|
| **12** | **BRAU‑Net++: U‑Shaped Hybrid CNN‑Transformer Network for Medical Image Segmentation** | - 在 **U‑shape** 框架中引入 **Bi‑level Routing Attention**（轻量自注意力）与 **Channel‑Spatial Attention** 进行 **跨尺度特征融合**。<br> - 在 **Synapse、ISIC‑2018、CVC‑ClinicDB** 上分别取得 **DSC 82.47–92.94**，显著优于纯 CNN 或纯 Transformer。 |
| **18** | **Glimpse: Generalized Locality for Scalable and Robust CT** | - 采用 **坐标式局部网络**：仅使用与像素邻域相关的投影数据进行 **点‑wise** 预测，内存占用与分辨率基本无关（1024² 图像仅 5 GB）。<br> - 对 **OOD**（分布外）CT 数据表现更稳健，可直接嵌入其他深度学习管线。 |
| **11** | **Depth Map Denoising Network and Lightweight Fusion Network for Enhanced 3D Face Recognition** | - **DMDNet** 基于 **DIIF**（隐式图像函数）去噪深度图；<br> - **LDNFNet** 用 **多分支融合块** 将 **depth** 与 **normal** 融合，提高低质量 3D 人脸识别在 **Lock3DFace** 上的 SOTA。 |

> **科普**：医学图像分割需要同时捕捉 **局部细节**（如血管）和 **全局结构**（器官位置），**CNN** 擅长细节，**Transformer** 擅长全局，**BRAU‑Net++** 将两者优势融合；而 **Glimpse** 则突破了传统卷积网络对高分辨率 CT 的巨大显存需求，实现 **轻量且鲁棒** 的重建。

---

### 2.7 点云、非栅格数据的非局部自相似  

| 编号 | 题目 | 贡献 |
|------|------|------|
| **9** | **Revisiting Nonlocal Self‑Similarity from Continuous Representation** | - 用 **连续表示**（continuous representation）统一 **on‑grid**（图像、视频）与 **off‑grid**（点云、气候）数据的 **非局部自相似**（NSS）度量。<br> - 通过 **耦合低秩函数分解** 同时捕获 **组内** 与 **组间** 相似性，效率与效果均优于传统 NSS。 |
| **25** | **ScatterFormer: Efficient Voxel Transformer with Scattered Linear Attention** | - 首次对 **稀疏点云体素** 应用 **跨窗口散列线性注意力（SLA）**，实现 **变长序列
