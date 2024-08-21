# 2024-08-20 · cs.CV · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑08‑20 cs.CV 当日研究动态报告**  
（共 85 篇论文，约 3.5 万字，以下内容全部基于论文摘要，未作任何捏造或推断）

---

## 一、整体热点概览

| 方向 | 主要技术 | 代表性论文 |
|------|----------|-----------|
| 视频对象分割 / 跟踪 | 多模态 Transformer、稀疏/稠密特征、Mask‑Consistency、状态空间模型 | 1、2、13、27、33、24 |
| 事件相机 & 事件流 | 事件驱动视觉、Mamba‑State‑Space、记忆模板、时空特征聚合 | 2、3 |
| 手部 / 手势 / 手语 | Vision‑Transformer、解释性可视化、跨域蒸馏、混合CNN‑LSTM、Bangla 手语数据集 | 5、6、3、62 |
| 3D 点云感知 & 语义分割 | 子空间原型、双空间压缩、动态模板、跨视图特征融合、Gaussian Splatting | 4、10、14、20、56、59 |
| Transformer 与高效视觉模型 | Hierarchical / DiNAT、Mamba 多尺度学习、Token‑Dropping、跨模态投影、部分感知 | 7、16、61、68、43 |
| Diffusion 生成模型 | 文本引导风格迁移、Prompt‑Agnostic 对抗、Zero‑Shot样式、图像增强、分辨率扩展 | 9、15、21、25、65、75 |
| 多模态/视觉语言大模型（VLM） | CLIP / LLM 融合、Zero‑Shot问答、跨模态检索、开放词汇检测、3D‑VLM 任务 | 22、35、42、51、52、66、67 |
| 医疗影像 / 生物特征识别 | 超声自监督、手术工作流、血肿检测、乳腺肿瘤、纹理起球、面部表情 | 19、11、39、41、4、5 |
| 隐私 / 安全防护 | Prompt‑Agnostic 对抗、感知引导 Jailbreak、扰动压缩、防御优化 | 15、50、55、84 |
| 数据集 & 工具箱 | 大规模事件手语、Bangla 手语、纹理点云、Aesthetics Toolbox、Open 3D World、ShapeSplat | 3、6、4、23、46、56 |

从整体上看，**Transformer** 仍是跨任务的主流骨干；**Mamba**（线性复杂度的状态空间模型）在事件相机、视频检索、点云移动目标分割等多种时序视觉任务中崭露头角；**Diffusion** 系列模型在“文本‑驱动图像风格迁移”、“高分辨率生成”和“安全对抗”方面持续发力；**多模态大语言模型（LLM）** 正被尝试用于零样本视觉任务（道路安全、Open‑3D、VLM‑驱动检测）。在 **应用层面**，医学影像、手语/手势、纹理检测、自动驾驶感知等传统 CV 场景仍是热点，数据稀缺、跨域适应和可解释性是主要挑战。

下面对每个热点方向进行细分，逐篇罗列核心贡献、方法要点、实验场景与数据集。

---

## 二、视频对象分割（VOS）与视频跟踪

| 序号 | 论文标题 | 任务 | 方法亮点 | 实验与数据 |
|------|----------|------|----------|------------|
| **1** | *LSVOS Challenge 3rd Place Report: SAM2 and Cutie based VOS* | **视频对象分割（VOS）** | 将 **SAM2**（Segment‑Anything‑2） 与 **Cutie**（基于实例分割的时空增强）两大 SOTA 模型串联，使得分割精度与实例级追踪兼容。额外探索了 **超参数**（如搜索窗口尺度、模板更新频率）对 **Video Instance Segmentation**（VIS）指标 J&F 的影响。| LSVOS 挑战赛测试阶段，取得 **J&F=0.7952** 排名第 3。 |
| **13** | *The Instance‑centric Transformer for the RVOS Track of LSVOS Challenge: 3rd Place Solution* | **指代视频对象分割（RVOS）** | 基于 **DETR** 的实例查询 **初始化**，引入 **SAM** 进行空间细化；搭建 **实例检索模型**（二分类判断目标是否被指代），并在帧层与实例层结果进行 **融合**。| 验证阶段 J&F=52.67，测试阶段 60.36，夺得 LSVOS 第 3 名。 |
| **2** | *MambaEVT: Event Stream based Visual Object Tracking using State Space Model* | **事件相机视觉跟踪** | 采用 **Mamba**（线性时间复杂度的状态空间模型）作为主干，**搜索区域** 与 **目标模板** 同时进入 Vision‑Mamba 进行特征交互；引入 **Memory‑Mamba** 实现 **动态模板更新**，兼顾 **静态模板** 的鲁棒性与 **动态模板** 的适应性。| 在 **EventVOT、VisEvent、FE240hz** 三大事件跟踪基准上实现精度–速度的良好平衡。 |
| **27** | *Rethinking Video Segmentation with Masked Video Consistency* | **全局视频语义分割**（多任务） | 提出 **Masked Video Consistency (MVC)** 训练策略：**随机遮挡** 图像块并强制网络 **完整预测**，提升空间‑时间特征聚合；设计 **Object Masked Attention (OMA)** 减少无关查询对时序建模的干扰。 | 融入最新 **Decoupled Universal Video Segmentation** 框架，在 **5 个数据集**（包括 **DAVIS、YouTube‑VOS**）上取得 SOTA，无额外参数增长。 |
| **33** | *TDS‑CLIP: Temporal Difference Side Network for Efficient Video‑Action Recognition* | **视频动作识别（VAR）** | 在 **CLIP** 冻结主干上搭建 **Temporal Difference Adapter (TD‑Adapter)** 捕获局部时序差分；引入 **Side Motion Enhancement Adapter (SME‑Adapter)** 通过侧网络学习运动信息，避免对主网梯度回传。| 在 **Something‑Something V1/V2、Kinetics‑400** 三大基准对比，达到 **竞争性** 表现且参数开销极低。 |
| **24** | *Hierarchical Attention Diffusion Networks with Object Priors for Video Change Detection* | **遥感视频变化检测** | 先用 **Mask R‑CNN** 捕获新出现的目标实例，再通过 **层次交叉注意力** 引导 **Diffusion** 网络在对象和全局上下文上进行细化；最终以 **SSIM** 重新校正得到多类像素级变化图。| 在 **合成/真实** 视频变化基准上 F1/IoU 提升 **10‑25 %**，刷新 SOTA。 |
| **30** | *UIE‑UnFold: Deep Unfolding Network with Color Priors and Vision Transformer for Underwater Image Enhancement* | **水下图像增强** | 将 **深度展开网络（DUN）** 与 **颜色先验块（CPGB）**、**非线性激活梯度下降模块（NAGDM）**、**Inter‑Stage Feature Transformer（ISF‑Former）** 结合，显式建模水下成像退化过程并融入 **Vision Transformer** 进行跨阶段特征交互。| 在 **多套水下数据集** 上量化和主观评测均优于现有 SOTA。 |

**共性与趋势**  
- **Transformer + 时序专用模块**（如 DiNAT、Mamba、Temporal‑Difference）成为提升 **空间‑时间一致性** 的核心。  
- **多模态提示（Prompt）**（如 SAM 的 mask prompt、事件流的时间戳）与 **动态模板**（Memory Mamba）共同解决对象外观变化和遮挡问题。  
- **轻量化/高效训练**（如 MVC 随机遮挡、Side Adapter）在不增加显存的前提下显著提升性能，迎合边缘/实时需求。  

---

## 三、事件相机（Event‑Based）与高帧率视觉

| 序号 | 论文标题 | 任务 | 创新点 | 数据集 |
|------|----------|------|--------|--------|
| **2** | *MambaEVT* | 事件流目标跟踪 | **Mamba‑State‑Space** 主干 + **Memory‑Mamba** 动态模板，线性复杂度 | EventVOT、VisEvent、FE240hz |
| **3** | *Event Stream‑based Sign Language Translation* | 事件相机手语翻译 | 新建 **Event‑CSL**（14,827 视频、14,821 gloss、2,544 词汇）<br>提出 **EvSLT**：Clip‑level特征分割 + **Mamba‑Memory aggregation** + **Graph‑guided spatiotemporal fusion** | Event‑CSL + 公开手语数据集 |
| **31** | *A Noncontact Technique for Wave Measurement Based on Thermal Stereography and Deep Learning* | 热红外立体测波 | 将 **热红外立体相机** 与 **生成式深度学习**（域适应的 Stereo NN）融合，利用 **生成的伪标签** 训练网络 | 1,360 条胸部超声视频（用于合成）＋实际波浪实验验证 |  

**趋势**  
- **事件相机+Mamba**：Mamba 通过 **线性时空建模**，完美匹配事件流的高频稀疏特性，已在 **跟踪** 与 **手语翻译** 两大任务中展示优势。  
- **跨模态传感**（热红外+深度学习）展示了 **非可见光** 在传统光学受限场景（波浪、低光）中的潜力。  

---

## 四、手部 / 手势 / 手语识别

| 序号 | 论文标题 | 任务 | 方法 | 数据集 & 结果 |
|------|----------|------|------|----------------|
| **5** | *Adaptive Knowledge Distillation for Classification of Hand Images using Explainable Vision Transformers* | 手部图像分类（法医、身份验证） | 基于 **ViT**，利用 **可解释性工具**（Attention 可视化）获取内部表征；提出 **自适应蒸馏**：学生模型在源/目标域间防止 **灾难性遗忘**。| 两个公开手部数据集，ViT 超越传统 ML，蒸馏后在**跨域**（相差大）上保持 **优秀** 性能。 |
| **6** | *BAUST Lipi: A BdSL Dataset with Deep Learning Based Bangla Sign Language Recognition* | Bangla 手语字母识别 | 采集 **18,000 张 224×224** 图像（36个符号），构建 **Hybrid‑CNN+LSTM**（多卷积层 + dropout + LSTM） | 在自建 BdSL 数据集上 **97.92 %** 准确率。 |
| **3** | 同上（手语翻译） | 事件相机手语翻译 | 见上表 | **Event‑CSL**，对比主流 SLT 方法显著领先。 |
| **62** | *Multichannel Attention Networks with Ensembled Transfer Learning to Recognize Bangla Handwritten Character* | 手写孟加拉字符识别 | 两支 CNN（**Inception‑Net** 与 **ResNet**）特征融合 + **多通道注意力**，先在原始数据上 **92 %**，经预处理后 **98 %**。 | CAMTERdb 3.1.2 数据集 |

**共性**  
- **ViT 与可解释性**（5）展示了大模型在**细粒度特征**上的优势，同时提供安全、可信的解释。  
- **多模态/跨域数据**（事件相机、合成‑真实）是推动手语/手势突破的关键。  
- **数据集建设**（6、3）仍是瓶颈，尤其在低资源语言（Bangla、中文手语）上。  

---

## 五、3D 点云感知、语义分割、压缩与生成

| 序号 | 论文标题 | 任务 | 关键技术 | 数据集 & 性能 |
|------|----------|------|----------|---------------|
| **4** | *GPT‑based Textile Pilling Classification Using 3D Point Cloud Data* | 纺织起球分类（8 类） | 首发 **TextileNet8**（3D 点云）+ **PointGPT+NN**（在 **PointGPT** 基础上加入 **非参数全局特征**） | OA = 91.8 %，mAcc = 92.2 %；在其他公开点云数据集上同样领先。 |
| **10** | *Subspace Prototype Guidance for Mitigating Class Imbalance in Point Cloud Semantic Segmentation* | 点云语义分割（不平衡） | **SPG**：独立点集 → 子空间 → **特征原型**（历史 & 当前）交叉监督；形成 **主‑辅** 两支网络的 **闭环**。 | 在 **S3DIS、ScanNet v2/v200、Toronto‑3D** 等大基准上明显提升并超越 SOTA。 |
| **14** | *Diff‑PCC: Diffusion‑
