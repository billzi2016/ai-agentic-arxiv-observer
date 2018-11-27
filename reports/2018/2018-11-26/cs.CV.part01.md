# 2018-11-26 · cs.CV · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2018‑11‑26 计算机视觉（cs.CV）研究动态报告**  
*基于 arXiv 当日 61 篇论文的标题与摘要，全面梳理核心贡献、方法要点、实验任务与应用方向，并从整体上提炼热点、代表性工作、创新技术以及未来值得关注的趋势。报告全程使用中文，保留所有专有名词、模型与数据集名称。*

---

## 1️⃣ 当日热点研究方向概览

| 序号 | 热点方向 | 包含的论文（例） | 研究动机与核心问题 |
|------|----------|-------------------|-------------------|
| 📌 **A. 多模态·跨域学习** | 4、9、20、36、37、45、61 | *Self‑similarity Grouping (SSG)*、*Cross‑domain Deep Feature Combination*、*Matchable Image Retrieval*、*Higher‑order Projected Power Iterations*、*Similarity‑Preserving GAN (SPGAN/eSPGAN)*、*Image‑quality & trust in P2P marketplaces*、*GANtruth* | ① 在缺少标注的目标域中提升识别/检索性能 ② 融合视觉+音频、跨视角、跨域特征 ③ 用生成模型或优化约束保持身份/结构不变 |
| 📌 **B. 3D 感知与重建** | 1、3、11、16、28、33、54、55、57 | *Foreground Clustering*、*FilterReg*、*3D‑LaneNet*、*MonoGRNet*、*Scan2Mesh*、*Unsupervised 3D Shape Learning*、*Learning View Priors*、*IGNOR*、*Joint Monocular 3D Vehicle Detection & Tracking* | ① 在单目或稀疏点云条件下估计 3D 位置、形状、纹理 ② 提升对姿态、尺度、视角变化的鲁棒性 ③ 将几何约束与深度学习结合形成端到端系统 |
| 📌 **C. 视频/时序建模** | 6、7、14、41、44、51、52 | *Temporal CNN for Satellite Image Time Series*、*Event‑based Double Integral (EDI)*、*Attentioned Conv‑LSTM Inpainting*、*Stacked‑STGCN*、*Evolving Space‑Time Architectures*、*LSTA*、*Time‑Aware & View‑Aware Video Rendering* | ① 把时间维度纳入卷积或图卷积，提升分类、去模糊、异常检测、行为分割等任务 ② 引入进化搜索或注意力机制让模型适配长时序和多视角 |
| 📌 **D. 生成对抗网络（GAN）及可解释性** | 5、21、32、43、47、48、61 | *Spatially Controllable Image Synthesis*、*EFANet*、*Deep Network Interpolation*、*GAN Dissection*、*Art2Real*、*GANsfer Learning*、*GANtruth* | ① 通过特征调控、风格迁移或图像‑图像翻译实现高质量合成 ② 对 GAN 内部单元、语义进行可视化、解释或迁移 ③ 将 GAN 用于数据增强、跨域适配、艺术作品现实化 |
| 📌 **E. 轻量化、硬件实现与模型压缩** | 2、30、38、56、59 | *Artificial Retina with Hybrid NN*、*ExpandNets*、*Leveraging Filter Correlations*、*MIST*、*Kolmogorov Complexity in CNN* | ① 通过数字/模拟混合、线性过参数化、过滤相关性等手段降低计算/存储需求 ② 为嵌入式、移动或医学终端提供可部署方案 |
| 📌 **F. 医疗影像与生物信息** | 23、25、26、34、48、58、60 | *FAZ Segmentation in OCT‑A*、*DBS Efficacy Maps*、*Deep Laplacian Pyramid for Text SR*、*Language Recovery Prediction*、*GANsfer Learning*、*Deep Features for Tissue Microarray*、*Deep Bayesian Self‑Training* | ① 解决低剂量 CT 降噪、血管/视盘分割、语言功能预测等临床关键任务 ② 引入不确定性、半监督、自监督等学习策略降低标注成本 |
| 📌 **G. 自动驾驶与道路理解** | 10、12、11、57 | *IDD*、*City‑Scale Road Audit*、*3D‑LaneNet*、*Joint Monocular 3D Vehicle Detection & Tracking* | ① 针对非结构化道路、缺陷检测、车道三维建模、单目 3D 车辆跟踪，填补传统城市驾驶数据集的盲点 |
| 📌 **H. 人体行为、身份识别** | 4、14、18、29、37、45 | *Self‑similarity Grouping*、*Attentioned Conv‑LSTM Inpainting*、*MHIT Tracker*、*DiGGAN*、*SPGAN/eSPGAN*、*Image Quality & Trust* | ① 在跨摄像头、跨视角、遮挡、噪声等恶劣条件下提升 Re‑ID、跟踪和异常检测的鲁棒性 |
| 📌 **I. 其他新颖方法** | 15、17、22、24、31、40、46、50、53、56、59 | *Brain‑inspired Push‑Pull Filter*、*RETRaIN*、*Sparse Space‑and‑Time Autoencoders*、*Blind‑Aid Live Object Recognition*、*2D‑to‑3D Tracing*、*CNNs Deceived by Visual Illusions*、*Show‑Control‑Tell*、*Attentive Relational Networks*、*Bilateral Adversarial Training*、*MIST*、*Kolmogorov Complexity* | 包括神经科学启发的滤波、表情特征、稀疏自编码器、盲人辅助、无需 3D 标注的体素重建、对视觉幻觉的研究、可控图像字幕、图关系推理、快速鲁棒对抗训练等细分创新。 |

> **总体趋势**：多模态融合、跨域自监督、端到端 3D 推理、时序卷积/图卷积、生成模型可解释与可控、轻量化硬件实现以及在医学／自动驾驶等高价值垂直场景的落地，已成为 2018 年底计算机视觉的核心布局。

---

## 2️⃣ 代表性工作详解（按热点方向分组）

### 2.1 多模态·跨域学习

| 论文编号 | 题目 | 方法要点 | 数据集与实验结果 | 亮点 / 与同类区别 |
|----------|------|----------|-------------------|-------------------|
| **[4]** | *Self‑similarity Grouping (SSG)* | 使用目标域内部的“自相似”特征（全局/局部）构建多视图聚类，生成伪标签并交替进行聚类‑训练迭代。 | 在 **DukeMTMC → Market1501** 与 **Market1501 → DukeMTMC** 两个 Re‑ID 跨域任务上，mAP 提升 **>4.6% / 4.4%**。 | 完全无监督，仅依赖目标域内部相似性；后续提出 **SSG++**（半监督一次标注）使 mAP 再提升 **10.7% / 6.9%**。 |
| **[9]** | *Cross‑domain Deep Feature Combination for Bird Species Classification* | 三种融合策略（early, middle, late）在 **CNN** 中同时处理 **图像+音频（spectrogram）** 两种模态特征。 | 在 **CUB‑200‑2011** + 自采音频数据上，融合模型显著优于单模态基线；迁移学习进一步提升准确率。 | 首次系统性评估视觉‑听觉跨域特征在细粒度鸟类识别中的效果。 |
| **[20]** | *Matchable Image Retrieval by Learning from Surface Reconstruction* | 利用大规模 **3D 重建**（mesh reprojection）产生细粒度匹配对，提出 **批次三元组损失 + mesh reprojection** 来学习可匹配的 CNN 表征。 | 在 3D 重建流水线中检索速度提升 10×，精度超越 **BoW** 与 **CNN** 既有方法。 | 将 3D 几何信息直接注入训练管线，弥补传统 BoW 在重叠图像检索中的优势。 |
| **[37]** | *Similarity‑preserving GAN (SPGAN) / eSPGAN* | **SPGAN** 通过 **自相似** 与 **域不相似** 两个约束保持身份信息；**eSPGAN** 将图像翻译与 Re‑ID 联合端到端优化，翻译过程受 Re‑ID 监督引导。 | 在两个大规模 Re‑ID 数据集上（Market1501、DukeMTMC）实现 **state‑of‑the‑art** 跨域性能。 | 与传统 “翻译‑再学习” 流程分离不同，eSPGAN 直接让 GAN 生成身份‑保留图像，实现更高效的域适配。 |
| **[45]** | *Understanding Image Quality and Trust in Peer‑to‑Peer Marketplaces* | 构建 75k 商品图像数据集，标注质量分数；训练 **CNN** 预测质量（87% 准确率），并关联 **销售率** 与 **信任感**。 | 实证表明高质量图像提升成交几率，且在用户感知信任上优于库存图片。 | 将视觉质量评估与商业行为直接关联，为电商系统提供可操作的质量改进建议。 |
| **[61]** | *GANtruth – Unpaired Image‑to‑Image Translation for Driving Scenarios* | 在已知 **synthetic source (SYNTHIA)** 的前提下，引入 **ground‑truth 保留约束**（语义、视差、实例分割）约束 GAN 输出；对比 **UNIT** 在 **Cityscapes** 上的翻译效果。 | 生成图像在 **人类感知** 与 **语义分割** 迁移任务上均优于基线。 | 通过保留标签信息缓解无监督图像翻译的 “模式崩溃” 与 “信息丢失”。 |

> **共性**：这些工作均把 **“如何在缺少标注的目标域保持或利用已有结构信息”** 作为核心挑战，采用 **自监督聚类、跨模态特征融合、几何约束、对抗学习 + 任务导向约束** 等手段，实现跨域或跨模态的性能提升。

---

### 2.2 3D 感知与重建

| 论文编号 | 题目 | 方法特征 | 实验/数据 | 创新点 |
|----------|------|----------|-----------|--------|
| **[1]** | *Foreground Clustering for Joint Segmentation and Localization* | 将 **segmentation** 与 **object localization** 融为单一弱监督优化；引入 **前景模型**（最小化跨帧直方图差）与 **超像素‑bbox 线性约束**。 | 在 **YouTube‑Object**, **Internet Object Discovery**, **Pascal VOC 2007** 上均取得显著提升。 | 首次在弱监督下通过 **前景直方图一致性** 改进视频中背景相似导致的定位困难。 |
| **[3]** | *FilterReg: Robust Probabilistic Point‑Set Registration* | 采用 **EM** 最大似然框架，将 **E‑step** 视为高效 **Gaussian filtering**（自定义 permutohedral filter），并引入 **twist 参数化** 使复杂度几乎与 **DOFs** 无关。 | 在多种噪声、遮挡、刚性/柔性配准任务上优于 **ICP** 及多种基准。 | 将 **概率配准** 与 **高速滤波** 结合，实现兼顾 **鲁棒性** 与 **实时性** 的点云配准。 |
| **[11]** | *3D‑LaneNet* | **Intra‑network IPM** 将图像视图与俯视图双向
