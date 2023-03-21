# 2023-03-20 · cs.CV · Part 1/1

> 论文数：98 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑03‑20 cs.CV 每日研究动态报告**  
（共 98 篇论文，约 4 400 字）  

> 本报告严格依据各篇摘要撰写，杜绝任何凭空猜测。所有模型、数据集、方法名称均保留英文原词，不作译名。为帮助非专业读者理解，报告在每个技术热点后加入概念性说明，并对同一方向的多篇工作先概括共性，再逐篇指出创新点和实验亮点。

---

## 一、热点概览

| 方向 | 论文数量 | 代表性技术 | 近期趋势 |
|------|----------|-------------|-----------|
| **少样本 / 域适应** | 7 | self‑supervised 全局模型、跨模态对齐、k‑匿名合成、跨域特征对齐 | 通过大规模无标注数据或合成数据学习 **可迁移特征**，并在 **少样本 / OOD** 场景保持高精度。 |
| **噪声标签学习** | 2 | Peer‑Agreement Sample Selection (PASS)、负样本 aware 对比学习 | 引入 **多模型共识** 或 **负样本显式建模** 以提升噪声样本辨识度。 |
| **多模态 & 跨模态对齐** | 9 | Visual Prompt、跨视野融合、CLIP‑3D、VIMI、MXM‑CLR、ContraNeRF | **Prompt‑learning** 与 **跨模态对齐损失** 成为提升多源信息利用率的主流。 |
| **隐私保护 / 合成数据** | 2 | k‑SALSA、k‑匿名合成 | 使用 **GAN 逆向 + 局部风格对齐** 生成满足 k‑匿名的合成医学图像。 |
| **Prompt‑学习** | 5 | ViPT、Explicit Visual Prompting、Visual Prompt 多模态追踪、Prompt‑调优的 CLIP‑3D、OPSNet 中的 Embedding Modulation | 将 **少量可训练参数** 注入 **大规模预训练模型**，实现 **高效迁移**。 |
| **扩散模型创新** | 11 | Latent Slot Diffusion、Leapfrog Diffusion、PADA、AnimeDiffusion、Positional Diffusion、SVDiff、Text2Tex、FullFormer、ContraNeRF、Zero‑1‑to‑3、Object‑level Diffusion | 通过 **结构化噪声、显式几何约束、参数压缩** 等方式，提升 **生成质量、效率与可控性**。 |
| **动作/轨迹预测 & 等变性** | 4 | EqMotion、Leapfrog Diffusion、Actionlet‑dependent Contrastive、SCAI | 强调 **欧几里得等变** 与 **长程多模态依赖** 的建模。 |
| **场景图生成 & 关系推理** | 4 | Decomposed Prototype Learning、Location‑Free SGG、MXM‑CLR、SGFormer | 从 **多视角/多模态** 到 **无位置信息** 的 **图结构学习** 越来越多。 |
| **三维重建 & 形状生成** | 9 | Ref‑NeuS、VIMI、NeTO、HiFace、FullFormer、Poly‑INR、Roof‑Mesh (PolyGen)、FullFormer、Zero‑1‑to‑3 | 结合 **神经隐式表征、Transformer 生成、几何先验** 实现 **细粒度、可解释** 的 3D 建模。 |
| **医学影像分割** | 6 | M²SNet、DSF‑WSI、Versatile Depth Estimator、Implicit NeRF、DehazeNeRF、Robust 3D SSC | 通过 **多尺度差分、跨模态自监督、稀疏卷积** 等方法提升 **分割细度与鲁棒性**。 |
| **持续学习 / 增量学习** | 2 | NO‑CL (DSR)、Non‑Exemplar Online Class‑incremental Learning | 在 **无缓存、单通道** 环境下引入 **双原型自增强** 与 **双层优化**。 |
| **测试时适应 (TTA) 与鲁棒性** | 5 | PASS、Feature Alignment TTA、SETA (pose transfer)、SCAI、Test‑time self‑distillation | 通过 **特征对齐 + 均匀性**、**分阶段自监督**、**序列化适应** 等手段提升 **OOD** 表现。 |
| **大模型高效训练 / 存储** | 4 | SeiT、SeiT、SeiT、SeiT (条目重复) | **Token‑level 低存储** 训练策略，使 **PB 级数据** 只需 1% 像素存储。 |
| **自监督学习** | 6 | FullMatch、Coreset Sampling (SimCore)、DSF‑WSI、MXM‑CLR、Tubelet‑Contrastive、GeoMIM | 通过 **熵意义损失、采样共识、跨视图对齐** 等提升 **未标注数据利用率**。 |
| **情感/语音驱动 & 交互编辑** | 4 | ABAW5 多模态分析、EmoTalk、ChatEdit、CHATEDIT | **Masked AutoEncoder + Transformer 融合** 与 **对话驱动的图像编辑** 成为新热点。 |
| **可靠性 / 不确定性评估** | 2 | Reliability in Semantic Segmentation、Robustness Benchmarks for 3D Detection | 对 **鲁棒性、校准、OOD 检测** 进行系统评测，提供 **基准与改进方向**。 |
| **细粒度检索 / 哈希** | 2 | MXM‑CLR、Fine‑grained hashing (cascaded hierarchical) | **多正例对比学习** 与 **层次化数据增强** 提升细粒度检索效果。 |
| **其他创新** | 多达 20+ | 包括 **Fingerprint PAD、视觉Transformer 细粒度注意、点云鲁棒分类、光流事件摄像头、住宅场景 VQA、Prompt‑调优 CLIP‑3D** 等 | 细分在**特定任务**的创新仍然活跃。  

下面逐方向展开，**每篇论文均给出核心贡献、关键技术、实验场景或数据集**，并在同方向内部先概括共性，再逐篇区别。

---

## 二、少样本学习 & 域适应

### 共同背景
少样本 (few‑shot) 与跨域 (domain‑shift) 已是 **SAR 目标识别、场景图生成、医学图像分割** 等任务的瓶颈。传统做法依赖 **大量标注** 或 **元学习**（meta‑learning），但标注成本高、跨域迁移差。当前趋势是 **利用大规模无标签数据或合成数据** 学得 **全局、可迁移特征**，再在少量支撑样本上进行 **快速微调**，并加入 **异常/分布检验** 以提升 OOD 可靠性。

### 论文列表

| 编号 | 题目 | 关键方法 | 数据集 / 实验 | 亮点 |
|------|------|----------|----------------|------|
| 1 | *A Global Model Approach to Robust Few‑Shot SAR ATR* | 两阶段：①自监督学习全局特征模型（大规模未标记 SAR）；②固定特征提取 + 少样本分类 + OOD 检测 | **MSTAR** 标准 / 扩展操作条件 | ① 只依赖无标注 SAR，**不需元学习**；② 同时提供 **异常检测**，显著提升鲁棒性。 |
| 11 | *Decomposed Prototype Learning for Few‑Shot Scene Graph Generation* | 将 **谓词原型** 分解为 **主体‑客体子原型**，并通过 **加权融合** 生成查询适应的谓词表示 | 常用 SGG 数据集（如 Visual Genome） | 解决 **谓词高内部方差**，通过 **对象上下文** 把握多样语义。 |
| 15 | *M²SNet: Multi‑scale in Multi‑scale Subtraction Network* | 通过 **差分单元 (Subtraction Unit)** 捕捉不同层级差异，配合 **LossNet** 端到端监督 | 11 种医学图像任务（Colon, US, CT, OCT） | 对 **特征冗余** 进行显式 **差分**，提升定位精度。 |
| 16 | *Leapfrog Diffusion Model for Stochastic Trajectory Prediction* | **Leapfrog initializer** 直接学习多模态未来轨迹分布，跳过大量去噪步骤 | NBA、NFL、SDD、ETH‑UCY 实时轨迹预测 | **实时**（≈20‑30×加速）同时提升 ADE/FDE，首次将 **扩散模型** 用于**轨迹**。 |
| 19 | *Feature Alignment and Uniformity for Test Time Adaptation* | 两个度量：**对齐**（局部聚类） + **均匀性**（自蒸馏），并加入 **噪声标签过滤** | 4×Domain Generalization + 4×医学分割任务 | 将 **TTA** 框架抽象为 **特征再校准**，显著提升基线。 |
| 24 | *Location‑Free Scene Graph Generation* | 提出 **LF‑SGG**，不依赖 bounding box / segmentation；使用 **分支搜索** 进行图匹配比较 | 3 大 SGG 数据集 + 2 大下游任务（检索、VQA） | 首次 **去除空间定位**，降低标注成本。 |
| 30 | *VIMI: Vehicle‑Infrastructure Multi‑view Intermediate Fusion* | **Multi‑scale Cross Attention (MCA)** 跨视角融合 + **Camera‑aware Channel Masking** 处理校准噪声 | 新 VIC3D 数据集 DAIR‑V2X‑C | 通过 **中间特征对齐** 兼顾 **传输开销**，显著提升 AP。 |
| 41 | *ContraNeRF: Generalizable Neural Radiance Fields for Synthetic‑to‑real Novel View Synthesis* | **几何感知对比学习** + **跨视图注意**，在合成→真实场景保持细节 | 多个合成/真实数据集（包括 LLFF） | 解决 **合成数据偏差**，提升 PSNR/SSIM/LPIPS。 |
| 45 | *Pluralistic Aging Diffusion Autoencoder* | **CLIP‑驱动** 多模态扩散 + **Probabilistic Aging Embedding**（年龄分布） | 大规模人脸数据（开放式） | 实现 **多样化、文本控制** 的老化生成。 |

> **共性**：均在 **少量标注** 或 **跨域** 场景使用 **自监督/对比学习 + 大规模未标注/合成** 进行特征预训练，再在目标任务上进行 **高效微调**。  
> **差异**：① SAR 关注 **异常检测**；② SGG 通过 **谓词分解** 处理高方差；③ 轨迹预测采用 **Leapfrog 初始化器** 加速扩散；④ 多视角融合 (VIMI) 引入 **摄像机先验** 缓解时空噪声；⑤ 对比学习在 **NeRF
