# 2025-04-30 · cs.CV · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑30 **cs.CV** 研究动态报告  
（共 78 篇论文，全部基于标题 + 摘要的实证信息撰写，未做任何捏造）

---

## 1️⃣ 总体概览  

本日的 **Computer Vision** 论文在 **三个大方向** 上表现尤为活跃：

| 方向 | 关键技术关键词 | 代表性子主题 | 代表论文（编号） |
|------|----------------|--------------|-------------------|
| **（A）跨域/无监督新颖性检测 & 多模态异常检测** | domain‑shift, mutual information, multi‑view, anomaly amplification | 1、7、8、9 | ① Subject Information Extraction for Novelty Detection with Domain Shifts；7 Learning Multi‑view Multi‑class Anomaly Detection |
| **（B）大模型（Foundation / Vision‑Language）在医学/通用视觉中的落地** | UniBiomed, CLIP‑fine‑tune, LLM‑guidance, AGHI‑QA, AGHI‑Assessor, Visual‑Layer‑Selection | 14、16、10、25、59、63、75 | 14 UniBiomed；16 Vision‑Language Model‑Based Semantic‑Guided Imaging Biomarker；25 Multimodal Language Models See Better When They Look Shallower |
| **（C）Diffusion/生成模型的效率、物理约束与评估** | diffusion‑fusion, physics‑guided, latent diffusion, ΔConvFusion, DGSolver, ReVision | 4、6、19、24、31、32、43、61、67 | 4 CoCoDiff；6 Can We Achieve Efficient Diffusion without Self‑Attention?；19 Physics‑Guided Image Dehazing Diffusion；67 Direct Motion Models for Assessing Generated Videos |

除上述热点外，**多模态传递学习、视觉‑In‑Context Learning、点云/3‑D 重建、对抗安全、Prompt/Token 设计** 等细分议题也遍布全文，形成了一个 **“多模态 + 大模型 + 生成/评估 + 跨域鲁棒”** 的创新闭环。

下面逐一按照 **热点主题** 把每篇论文的核心贡献、方法特点、实验场景和创新点进行归类、比较和点评。

---

## 2️⃣ 热点主题细分与代表性工作

### 2.1 **无监督新颖性检测 & 领域迁移**  *(编号 1、7、8、9)*  

| 编号 | 任务 | 方法核心 | 关键创新 | 实验/数据 |
|------|------|----------|----------|-----------|
| **1** | **Unsupervised Novelty Detection (UND) under domain shift** | 将 **subject 信息** 与 **background 变异** 分离；最小化两者的互信息；背景用 **Deep Gaussian Mixture Model** 建模；仅在 subject 表示上做新颖检测 | 通过 **信息互斥** 让模型对不同域的背景保持不敏感；首次在 **domain‑shift** 场景下显著提升检测准确率 | 多种跨域医学、工业数据集；在强域迁移下取得 **显著优势** |
| **7** | **Multi‑view Multi‑class Anomaly Detection (MCAD)** | **半冻结编码器** + **前置增强** → 稳定跨视图特征；**Anomaly Amplification Module (AAM)** 抑制正常区域、放大异常信号；**Cross‑Feature Loss** 对齐浅层-深层特征 | 解决 **多视角** 信息融合难题，首次在 **Real‑IAD** 数据集上实现 **91%/88%/82%** 的图像级指标 | 多视角异常检测基准 Real‑IAD |
| **8** | **Stereo Matching Domain Adaptation** | **CMD**：对 **Soft‑argmin** 与 **Smooth‑L1** 的多模态分布进行约束；引入 **uncertainty‑regularized minimization** 与 **anisotropic soft‑argmin** 强制目标分布单峰 | 针对 **无监督域适配** 中的 **多峰 disparity** 现象，提升了从 **synthetic → real** 的鲁棒性 | 多个 SOTA 立体匹配网络、synthetic → real 迁移实验 |
| **9** | **Diffusion Model Unlearning – 攻击 & 防御** | 学习 **正交可解释攻击 token**，可分解成人类可读的文本片段；在多个 Prompt/噪声/模型上可迁移；基于该分析提出 **防御方案** | 首次提供 **可解释的 jailbreak 攻击**，并以此为依据构造 **防御机制** | 大规模 diffusion 生成模型实验，展示攻击/防御效果 |

> **趋势**：从“仅建模正常分布”向“显式建模背景/噪声/跨域差异”演进；同时出现 **可解释攻击 → 防御** 的闭环安全思路。

---

### 2.2 **多模态特征融合、跨模态传递学习**  *(编号 2、3、5、10、11、12、13、20、21、23、24、25、29、30、33、34、36、37、38、44、45、46、48、52、56、58、60、71、73、74等)*  

| 编号 | 任务 | 方法要点 | 亮点 |
|------|------|----------|------|
| **2** | 动态面部表情识别（DFEW） | **ResNet + OpenPose + OmniVec** 预训练特征 + **Transformer** 分类 | 多模态跨时间特征 modestly 提升准确率 |
| **3** | **Visual In‑Context Learning (VICL)** Prompt 选择 | **Condenser** 插件压缩多个 Prompt 中细粒度上下文，端到端与主干联合优化 | 超越单一 Prompt，提升 **计算效率** 与 **上下文压缩** |
| **5** | 3D 多模态肿瘤分割 | **Mamba 编码器** 捕获长距离特征；**双层协同融合块** 用 **modality‑attention+channel‑attention** 动态融合 | 对 **PET/CT、MRI 多序列** 直接对比 CNN/Transformer，取得竞争性能 |
| **10** | **AGHI‑QA**：AI‑生成人体图像质量评估 | 4 000 张 AGHIs + 多维主观标注；提出 **AGHI‑Assessor** 融合 **LMM** 与 **人体结构特征** | 在结构失真检测上超越通用 IQA、LMM 基准 |
| **11** | Zero‑shot 面部表情识别 → VQA 方式 | 直接在 **本地 VLM** 上做 **Visual Question Answering**，避免任务专用知识缺失 | 部分 VLM 在 **AffectNet、FERPlus、RAF‑DB** 零样本表现优秀 |
| **12** | Korean Font 生成（Diffusion） | 基于 **DG FONT** 风格编码，**phonetic 文本编码** 生成单字符；使用 **perceptual loss** 保持全局风格 | 单字符 2 000+ 文字，显著优于 GAN/ VAE 基线 |
| **13** | Sora‑生成视频视觉缺陷检测 | 4 类缺陷标签 → **ResNet‑50/EfficientNet‑B3/B4/ViT‑Base** 多模型 2D CNN 训练；最高 **94.14%** 多标签精度 | 为 **VidLLM** 视频质量评估提供标注与基准 |
| **20** | 文化遗产图像任务的 CNN 与 Transformer 对比 | VGG/ResNet/DenseNet 与 ViT/Swin/PoolFormer 在 **ImageNet → 文化遗产** 迁移上的 **效率‑计算比** 比较 | **DenseNet** 在 **效率‑计算比** 上领先 |
| **21** | 视频问答的查询自适应 Token 选择 | **Explore‑then‑Select** 两阶段：先探索关键帧/δ帧配置，再用 **query‑aware attention** 选取最优组合 | 在多数据集上提升 **5.8%** 表现 |
| **23** | **Diff‑Prompt**：用扩散生成细粒度 Prompt | **Mask‑VAE** → 语义掩码 → **DiT** 训练 Prompt 生成 → 对 **Refer Expression Comprehension** 任务提升 **R@1 +8.87**、**R@5 +14.05** | 首次将 **扩散模型** 用于 **Prompt 生成** |
| **24** | **SeriesBench**：叙事剧集理解基准 | 105 部剧集 + 28 任务；提出 **PC‑DCoT** 叙事推理框架 | 揭示现有 MLLM 在 **长跨度叙事** 上仍不足 |
| **25** | MLLM 视觉层选择研究 | 对 **ViT** 不同层进行相似度聚类（浅‑中‑深）；浅层在 **计数/定位/对象检测** 中优于深层 | 提出 **轻量层融合** 提升多任务性能 |
| **29** | **RONMF**：鲁棒正交 NMF + 标签传播 | **Graph Laplacian + Label Propagation** 正则化；非凸重构误差 + 正交约束 | 在 8 公共图像数据集上显著优于 SOTA NMF |
| **30** | **GarmentDiffusion**：3D 成衣缝线图生成 | 将缝线参数编码为 **edge token**（序列长度 10× 短），使用 **Diffusion Transformer** 同时去噪 | 生成速度 **100×** 提升，SOTA 成衣数据集 |
| **33** | **ClassWise‑CRF**：遥感语义分割类别特化融合 | 通过 **贪心** 选择 **expert 网络** → **CRF** 级别加权融合每类置信度 | 在 **LoveDA / Vaihingen** 提升 **≈1% mIoU** |
| **34** | 短视频平台 **Fake Video** 检测 | **CMCL** 生成跨模态一致性伪标签 → **Cross‑modal Consistency Diagnosis** 计算余弦损失 | 在 **FakeSV/FakeTT** 基准上表现领先 |
| **36** | **SAM4EM**：3D 电子显微镜分割（Prompt‑free） | 两阶段 **mask‑decode** 自动生成 Prompt；使用 **LoRA** 双阶段微调；**3D Memory Attention** 保持跨切片一致性 | 在 **astrocytic / synapse** 基准上显著超越 SOTA |
| **37** | **BBVPE**：黑盒视觉 Prompt 工程 | 通过 **Router** 自动挑选最优 **视觉 Prompt（VP）**（框、圆等），不需要模型内部信息 | 在 **POPE / CHAIR** 基准上显著降低 **object hallucination** |
| **38** | **SPORT**：多模态智能体无需标注的工具使用探索 | 四阶段 **task synthesis → step sampling → step verification → preference tuning** 循环；利用 **LLM** 合成任务 | 在 **GTA / GAIA** 上分别提升 **6.41% / 3.64%** |
| **44** | **Visual Text Processing** 综述 + **VTPBench** + **VTPScore** | 总结 **文本特征** 在检测、识别、重建中的作用；提供 **20+** 数据集基准 | 为 **文本图像** 研究提供统一评估 |
| **45** | **DMP**：自监督细粒度视频目标追踪 | **Reference Frame Memory Engine** 动态挑帧；**Bidirectional Target Prediction** 融合多参考帧 | 在细粒度 **目标分割 / 关键点追踪** 上优于 SOTA |
| **46** | **REHEARSE‑3D**：雨天点云去雨数据集 | 256‑线 LiDAR + 4D Radar + 雨滴标注，昼夜全覆盖；提供 **点级雨滴信息** | 为 **LiDAR‑de‑rain** 研究提供首个大规模基准 |
| **48** | **VividListener**：可控多模态听者头部动态 | 新建 **ListenerX** 1.4 M 帧对话数据；设计 **Responsive Interaction Module (RIM)** 与 **Emotional Intensity Tags (EIT)** | 在多模态互动生成中实现 **细粒度、情感可控** |
| **52** | **adU‑Net**：异常驱动前列腺癌 MRI 分割 | 用 **Fixed‑Point GAN** 重建得到 **异常图**（异常映射） → 引导 U‑Net | 在外部测试集上 **AUROC/AUPRC** 均略超 nnU‑Net |
| **56** | **3D Stylization via Large Reconstruction Model** | 将 **大型重建网络** 某注意块视作 **风格特征**，直接注入参考图像风格，无需训练或优化 | 在 **多视角一致性** 与 **渲染效率** 上表现优 |
| **58** | **AV‑DAR**：多视图视觉先验的可微分房间声学渲染 | 结合 **多视图图像** 与 **声束追踪**，物理‑基准渲染 | 在 **Real Acoustic Field** 数据集上 10‑倍数据效率取得 SOTA |
| **60** | **Interactive Generative Video (IGV) Survey** | 系统化 **生成 + 交互** 框架：Generation, Control, Memory, Dynamics, Intelligence | 指出 **实时生成、长期一致、物理真实** 为未来关键挑战 |
| **71** | **Fast2comm**：基于先验知识的协同感知 | **GT‑Box**
