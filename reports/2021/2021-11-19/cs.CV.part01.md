# 2021-11-19 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑11‑19 cs.CV 研究动态报告  

**数据来源**：当天 arXiv cs.CV 类别共 34 篇论文（标题 + 摘要）。  

**报告原则**  
- 仅依据摘要内容撰写，严禁捏造信息。  
- 专有名词、模型、数据集、方法名全部保留英文原词。  
- 结构化、信息密度高，兼顾科研人群与非专业读者的可读性。  

---

## 1. 当日研究热点概览

| 热点方向 | 代表性论文 (序号) | 关键技术趋势 |
|----------|-------------------|--------------|
| **视频恢复 / 生成** | 1、18、27、31、32、33、34 | 多任务联合（去模糊 + 插帧）、高分辨率视频‑语言预训练、可控多目标视频生成、确定性体渲染、对抗补丁的物理实现 |
| **视觉‑语言多模态** | 7、27、2 | 单一 Transformer 统一图像、文本、3D 表征；大规模高分辨率视频‑文本对齐；仅单视角即可学习 NeRF |
| **对抗攻击与防御** | 3、10、32 | 自然主义通用补丁（TnT）；输入去噪＋特征恢复（IDFR）；基于 exhaustive testing 的 PatchCensor 认证 |
| **网络结构搜索 & 参数压缩** | 4、6、24、26 | 多任务一次搜索（FBNetV5）；tiny‑ViT Q/K/V 嵌入改进；跨层共享的 Additive Quantization；点云双尺度高频融合 |
| **弱/无监督分割 & 目标重识别** | 8、13、15、21、29、20 | “小数据大任务”Meta‑Clustering；基于 Bradley‑Tyler 的美感预测；弱监督实例级显著目标检测；纹理丰富 ClevrTex 基准；全局/局部对齐的图像‑图像翻译 |
| **Domain Adaptation / Generalization** | 12、14、18、28、30 | 跨域裂纹检测、跨域语言‑视觉、双向混合夜间语义分割、半监督域泛化、真实世界 3D 配准的最佳实践 |
| **专属应用 / 医疗** | 9、22、23、25、35 | 医疗 VQA 全景综述、3D‑2D 超光谱分类、Huber‑分布回归、跨对比度脑 MRI 标注、精细化牛只健康判别 |

> **总体趋势**：  
> 1）**多任务 / 多模态统一框架** 越来越受青睐，尤其是把去噪、插帧、姿态估计等任务放进同一网络；  
> 2）**单视角学习 3D 表征**（LOLNeRF）展示了 “少采样即能生成可渲染 3D” 的潜力；  
> 3）**对抗安全** 正从“噪声式”转向“自然主义、可物理实现且通用的补丁”，并出现 **不依赖鲁棒训练的认证方法**（PatchCensor）；  
> 4）**NAS 向多任务“一键搜索”**（FBNetV5）以及 **跨层参数共享压缩**（Compact Parameter Representations）凸显工业化部署的迫切需求；  
> 5）**大规模、纹理丰富数据集**（ClevrTex、HD‑VILA）推动无监督/弱监督分割、视频‑语言预训练的上限。

下面对每一篇论文进行细致拆解，并对同一方向的工作进行横向比较。

---

## 2. 代表性工作及核心贡献

### 2.1 视频处理与生成（7 篇）

| 编号 | 题目 | 任务 | 方法亮点 | 实验/性能 |
|------|------|------|----------|-----------|
| **1** | **DeMFI: Deep Joint Deblurring and Multi‑Frame Interpolation** | 同时去模糊 + 多帧插值（从低帧率模糊视频生成高帧率锐视频） | - **FAC‑FB**：流引导的注意力相关特征增强，在特征层聚合散布的模糊像素信息。<br>- **Recursive Boosting (RB)**：基于 GRU 的递归提升，提高像素流的精度。<br>- 两个版本：特征流 + 像素流 | 在多个公开数据集上分别在去模糊与插帧上均取得 **SOTA**，提升幅度显著。代码已开源。 |
| **18** | **Bi‑Mix: Bidirectional Mixing for Domain Adaptive Nighttime Semantic Segmentation** | 夜间语义分割的域自适应 | - **双向混合**：在图像翻译阶段利用夜‑昼对齐对夜间图像进行重光照；在分割适应阶段直接混合昼夜样本，缩小分布差距。<br>- 无额外超参数，仅通过样本混合实现 | 在 **Dark Zurich** 与 **Nighttime Driving** 上实现 **SOTA**，显著提升夜间 mIoU。 |
| **27** | **DVCFlow: Modeling Information Flow Towards Human‑like Video Captioning** | 稠密视频字幕（多句描述） | - 引入 **信息流** 概念，用 **Cross‑modal Information Flow Alignment** 捕捉视觉‑语言随时间的渐进变化。<br>- **Global‑local Visual Encoder** + 预训练 Caption Generator | 在 **ActivityNet Captions**、**YouCookII** 上显著超越基线，主观评测更趋人类水平。 |
| **34** | **Xp‑GAN: Unsupervised Multi‑object Controllable Video Generation** | 用户可控的多目标视频生成 | - 两个 **AutoEncoder** 分别抽取 **运动** 与 **内容** 信息，实现对每个对象的 **bounding‑box‑driven轨迹** 控制。 | 与最新 SOTA 视频生成方法相比，生成质量相当且具可编辑性。 |
| **31** | **DIVeR: Real‑time and Accurate Neural Radiance Fields with Deterministic Integration for Volume Rendering** | 高速、轻量的 NeRF 渲染 | - 采用 **体素‑基特征场** + **确定性体渲染积分**（非随机采样），保证薄层半透明结构不被遗漏。<br>- 语义可编辑：在体素空间平移特征即得到自然编辑。 | 与最新 NeRF 变体相比，渲染质量 **≥SOTA**，模型体积小、实时渲染。 |
| **2** | **LOLNeRF: Learn from One Look** | 仅单视角学习 NeRF（无深度/几何标签） | - 将大量 **单视角图像** 对齐到近似 **canonical pose**，使用共享潜在空间的单网络学习 **radiance field**。<br>- 同时实现 **新视角合成** 与 **单目深度预测**。 | 在仅单视角数据集上获得 **SOTA** 新视角合成与单目深度结果。 |
| **27** (再次出现) | **Advancing High‑Resolution Video‑Language Representation with Large‑Scale Video Transcriptions** | 视频‑语言预训练（高分辨率 + 多样语义） | - 收集 **371.5k 小时 720p 视频**（首个高分辨率大规模数据）以及覆盖 **15 类 YouTube** 场景的文本。<br>- **Hybrid Transformer** 学习时空特征，**Multimodal Transformer** 跨模态交互。 | 在 10 项 VL 任务上刷新记录，Zero‑shot MSR‑VTT 检索提升 **+40.4% R@1**，高分辨率 LSMDC 提升 **+55.4%**。 |

**共性与差异**  
- **共性**：所有工作都在 **利用注意力/Transformer** 或 **显式流动建模** 来提升跨时间或跨视角的表示能力；大多数都提供 **公开代码/数据**，推动可复现研究。  
- **差异**：DeMFI 强调 **低层特征流 + 递归提升**，适用于 **去模糊+插帧**；Bi‑Mix 侧重 **跨域图像翻译 + 分割**；DVCFlow 与 Xp‑GAN 都把 **信息流/可控轨迹** 融入生成，前者关注语言描述，后者侧重运动控制；LOLNeRF 与 DIVeR 均是 **少视角学习 3D**，前者靠多对象共享潜在空间，后者通过 **确定性积分** 改进渲染精度。

**对非专业读者的科普**：  
这些论文的核心是让机器“看”得更清晰、更连贯。比如在摄像头拍摄的模糊、低帧率视频里，DeMFI 能把它们“修复”成清晰、流畅的高帧率视频；而 DIVeR 则让只拍了几张照片的物体，能够在三维空间里“旋转”并实时渲染出来。

---

### 2.2 视觉‑语言多模态（3 篇）

| 编号 | 题目 | 任务 | 创新点 | 关键实验 |
|------|------|------|--------|----------|
| **7** | **UFO: A UniFied TransfOrmer for Vision‑Language Representation Learning** | 统一处理 **单模态**（图像、文本）与 **多模态**（图像‑文本）任务 | - 单一 Transformer 同时作为 **图像编码器**、**文本编码器** 与 **融合网络**。<br>- 多任务预训练：**Image‑Text Contrastive**, **Image‑Text Matching**, **Masked Language Modeling**（双向 & seq2seq mask）。 | 在 **VQA**, **COCO Caption**, **nocaps** 上刷新 SOTA；在 **Image‑Text Retrieval** 中也保持竞争力。 |
| **27** | **HD‑VILA**（同上，已在视频处理章节出现） | 大规模 **视频‑文本** 预训练 | - 首个 **高分辨率**（720p）+ **多样化** 视频‑文本对齐数据集。<br>- **Hybrid Transformer** + **Multimodal Transformer** 双层结构。 | 同上，在 10 项 VL 任务取得新纪录。 |
| **2** | **LOLNeRF**（同上） | 单视角学习 3D **辐射场**，对 **新视角合成** 与 **单目深度** 皆有效 | - 通过 **canonical pose 对齐 + 共享潜在空间**，在仅单视角数据上学习 **radiance field**。 | 同上，SOTA 新视角合成与单目深度。 |

**趋势**：  
- **“一站式 Transformer”** 正成为主流（UFO），不再为不同模态设计独立网络；  
- **数据规模与质量提升**（HD‑VILA 的 720p 大数据）直接带来跨模态理解的质的飞跃；  
- **少视角/少标注学习**（LOLNeRF）展示了“用更少的数据做同样事”的潜力，对资源受限的实际部署尤为重要。

---

### 2.3 对抗攻击与防御（3 篇）

| 编号 | 题目 | 任务 | 关键技术 | 实验结论 |
|------|------|------|----------|----------|
| **3** | **TnT Attacks! Universal Naturalistic Adversarial Patches** | 生成 **自然主义、通用** 的对抗补丁（可实体化） | - 在 GAN 的 **自然输入空间** 与 **空间受限对抗空间** 的并集中搜索；<br>- 产生 **自然外观**、**位置无关**、**高成功率** 的补丁。 | 在 **ImageNet** 全验证集上达到极高攻击成功率；对 **CIFAR‑10、GTSRB、PubFig** 以及 **WideResNet‑50、Inception‑V3、VGG‑16** 同样有效，超越现有 SOTA。 |
| **10** | **Enhanced countering adversarial attacks via input denoising and feature restoring (IDFR)** | 防御：在输入层去噪 + 在特征层恢复信息 | - **输入去噪 (ID)**：强化去噪网络。<br>- **特征恢复 (FR)**：基于 **凸包优化** 的隐式特征修复模块。 | 在多种 **黑盒 / 白盒** 攻击下，IDFR 在保持原模型精度的前提下，显著提升了鲁棒性，超过所有公开 SOTA 防御。 |
| **32** | **PatchCensor: Patch Robustness Certification for Transformers via Exhaustive Testing** | 通过 **测试覆盖** 为 ViT 提供 **可证明的补丁鲁棒性** | - 对每张输入进行 **多次注意力掩码变体** 推理并投票；保证至少一次推理不受攻击补丁影响。<br>- 属于 **后验认证**（不改变模型权重）。 | 在 ImageNet 上对 **2% 像素大小** 的补丁实现 **67.1% 认证准确率**，且干净样本保留 **81.8%**，显著优于现有认证方法。 |

**共性与差异**  
- **共性**：三篇都围绕 **“物理可实现的对抗威胁”** 进行，强调在真实世界的安全风险。  
- **差异**：TnT 属于 **攻击端**，追求自然外观与通用性；IDFR 与 PatchCensor 属于 **防御端**，前者是 **前置清洗**（输入层+特征层），后者是 **后验证书**（不改模型）。防御方法的出现说明社区已经开始关注 **对抗安全的
