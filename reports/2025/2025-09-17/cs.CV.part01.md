# 2025-09-17 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑17 cs.CV 每日研究动态报告  

**摘要**  
本日共收录 **73** 篇计算机视觉（Computer Vision）论文，涵盖 **3D 感知、医学影像、跨模态大语言模型、生成模型加速与防护、自动驾驶 BEV、低算力网络、域适应与联邦学习、目标检测/跟踪/分割** 等多个前沿方向。整体来看，研究重点正从“单模态、单任务”向 **“大模型驱动的多模态、跨任务、端侧高效、隐私安全”** 演进。以下报告按主题对共性进行归纳、再逐篇阐述核心贡献、技术要点、实验设置与关键结果，最后给出值得关注的趋势与预测。

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文 (数量) | 关键问题 | 主流技术路线 |
|------|-------------------|----------|--------------|
| **医学影像与自监督/跨模态** | 13 (1,2,4,8,10,30,31,32,34,38,40,45,50,52) | 高精度解剖配准、计量深度、少样本分类、跨模态对齐 | 视觉基础模型 (SAM、MAE、ViT)、自监督对齐、分层特征一致性、轻量化 3D Head |
| **多模态大语言模型（MLLM）与推理** | 12 (6,11,12,18,20,29,36,41,44,46,57,66) | 跨模态指令、视觉推理、低算力视觉投影、视觉‑语言安全 | 视觉投影压缩 (视觉词、superpixel)、双模态分支、CoT（Chain‑of‑Thought）自适应、跨模态对齐网络 |
| **生成模型加速、控制与防护** | 13 (9,14,15,24,27,33,39,40,41,42,43,47,55) | 高分辨率/高帧率生成、连续颜色编辑、模型安全、版权保护 | 噪声级别优化(NLG)、特征缓存+自‑推测(SpecDiff)、块级缓存(BWCache)、跨层注意力、可微分颜色映射 |
| **自动驾驶 & BEV 感知** | 9 (5,7,19,21,22,25,56,57,58) | 畸变鲁棒、跨镜头几何、跨域迁移、低算力定位 | 多尺度畸变特征提取、时空自注意、几何感知教师‑学生、可变速率事件处理 |
| **低算力/高效网络构建** | 8 (5,13,14,23,28,33,60,61) | 乘法替换、查询压缩、可分离注意、统一 Tokenizer | 查表乘法 (Lookup Network)、视觉词投影、分块缓存、统一 4D Tokenizer (AToken) |
| **自监督/域适应 & 基础模型** | 10 (3,16,26,27,32,34,42,44,46,48) | 分布式学习、跨域一致、特征遮掩、软 MoE | 联邦学习 (FL)、层次特征一致损失、Masked Representation Modeling、软 Mixture‑of‑Experts、Causal Event‑Driven Temporal Modeling |
| **检测/跟踪/分割新框架** | 11 (17,18,19,20,23,34,35,36,39,49,53) | 多目标跟踪、伪标签噪声、细粒度定位、跨模态一致 | Distractor‑aware记忆、半监督 MoE、视觉语义增强、跨模态伪监督、属性‑约束的目标检测 |
| **安全、版权与防护** | 6 (9,15,39,50,52,55) | 风格盗用、恶意定制、深伪检测 | 交叉注意层敏感性、保护扰动 (StyleProtect, AntiPure)、美颜过滤对检测影响、可解释性可视化 |

> **整体趋势**  
> 1. **大模型即特征提取器**：如 Segment Anything Model (SAM)、MAE、ViT、CLIP、LLM 等，被“轻量化包装”用于特定任务（如 SAMIR、AdaThinkDrive、StyleProtect）。  
> 2. **自监督 & 视图对齐**：Consistent View Alignment、Masked Representation Modeling、Hierarchical Feature Consistency Loss 等自监督目标已经从 **单视图** 向 **多视图/多模态对齐** 迁移。  
> 3. **端侧算力压缩**：Lookup Network、AToken、BWCache、SpecDiff 等方法在保持精度的前提下，大幅降低乘法、显存或时延。  
> 4. **隐私与安全并重**：Federated Learning、Protective Perturbation、StyleProtect、AntiPure 等工作显示，**AI 生成内容的版权防护** 与 **分布式安全训练** 正同步提升。  
> 5. **跨域/跨模态迁移**：从合成‑真实、模拟‑真实、跨传感器（光学‑雷达‑事件）均出现**统一表征学习**（CSMoE、CETUS）和 **教师‑学生引导**（BEVUDA++、UM‑Depth）等机制。

下面按照 **主题** 再细化到每篇论文的贡献与亮点。

---

## Ⅱ. 主题‑细分报告  

### 1️⃣ 医学影像与自监督/跨模态  

| 编号 | 论文标题 | 任务与数据集 | 关键技术 | 实验结果 | 亮点 |
|------|----------|--------------|----------|----------|------|
| **[1]** | *A Generalization of CLAP …* | 3D 定位、图像拼接（通用） | 将 CLAP 从 2D 扩展到 3D，证明其与 **RANSAC**、**Hough Transform** 的等价性 | 在噪声强的场景下相较于 RANSAC 提升鲁棒性 | 为后续医学配准提供噪声容忍框架 |
| **[2]** | *SAMIR, an efficient registration framework via robust feature learning from SAM* | 心脏 intra‑subject 注册、腹部 CT inter‑subject | 使用 **SAM** 图像编码器提取结构感知特征 → 轻量 3D Head + **Hierarchical Feature Consistency Loss** | ACDC 提升 2.68%，腹部 CT 提升 6.44% | 首次把通用视觉 foundation model 直接用于医学配准 |
| **[4]** | *Gaussian Alignment for Relative Camera Pose Estimation* | 单视图深度 → 相对相机位姿 (Real‑Estate10K) | **Metric monocular depth** + **Gaussian Mixture Model (GMM)** 场景重建 → 可微对齐优化 | 超越 MASt3R，显著提升 RPE | 打通 **单视图感知 ↔ 多视图几何** 之桥 |
| **[8]** | *Taylor‑Series Expanded Kolmogorov‑Arnold Network for Medical Imaging Classification* | MRI、X‑ray、皮肤图 | **Spline‑based KAN**（SBTAYLOR‑KAN 等） + **Grad‑CAM** 可解释性 | 最高 98.93% 准确，参数仅 2,872 | 极度轻量、可解释的医学分类新范式 |
| **[10]** | *UM‑Depth* | 单目自监督深度 + 位姿 (KITTI, Cityscapes) | **Teacher‑Student** 架构 → 老师使用 **光流** 生成不确定度；学生在不确定区域加权学习 | 在 KITTI 上深度 RMSE 下降 ~4%，姿态 MAE 下降 ~5% | 仅使用光流，无额外标签，提升动态/低纹理区域 |
| **[30]** | *Consistent View Alignment* | 3D 医学图像自监督 (MICCAI 2025 SSL3D) | 对 **不同视图** 强制一致的对齐层；使用 **Primus ViT** / **ResEnc** 验证 | 在 10+ 数据集上排名第一/第二 | 首次证实显式视图对齐对医学 3D 表征的决定性作用 |
| **[31]** | *SpecDiff* | 扩散模型加速（Stable Diffusion 3/3.5/FLUX） | **自‑推测** + 多层特征缓存 → 兼顾历史 & 未来信息 | 分别实现 2.80×、2.74×、3.17× 加速，质量几乎无损 | 为医学影像合成提供高效推理方案 |
| **[32]** | *EDITS* | 数据蒸馏 + 隐式文本语义 | 生成外部文本（VLM） → **Global Semantic Query** + **Dual Prototype Guidance** → 通过扩散模型合成数据 | 在 CIFAR‑10/100 上蒸馏后模型误差下降 1‑2% | 将语言语义引入图像蒸馏，提升医学图像的语义保真 |
| **[34]** | *Mask‑based Representation Modeling for Domain‑Adaptive Segmentation* | GTA→Cityscapes、Cityscapes→Synthia | 在 **DeepLab/DAFormer** latent space 做 **Mask‑R** → 只在高层特征上重构，训练时加入 **Rebuilder**，推理时移除 | 在四个基线上平均提升 +2.3 mIoU / +2.8 mIoU | 简单、无推理成本的掩码-自监督提升 |
| **[45]** | *PROFUSEme* | 前列腺癌 BCR 预测 (临床、影像、病理) | **多模态交叉融合** + **Cox 回归** | C‑index 0.861（内部）/0.7107（外部） | 打通临床‑影像‑病理多源数据的统一风险估计 |
| **[51]** | *Generative AI for Misalignment‑Resistant Virtual Staining* | 多组织虚拟染色，兼容配准误差 | **级联注册** + **GAN‑style 生成** | 在内部数据集 PSNR 提升 23.8%（大误差情形） | 解决配准噪声对虚拟染色的致命影响 |
| **[52]** | *Deceptive Beauty* | 美颜滤镜对深伪/变形攻击检测影响 | 在多种深伪检测器上加装美颜；量化 **AP** 下降 | 发现美颜普遍降低检测性能 | 为安全检测提供新的对抗向量 |

> **共性结论**  
> - **视觉基础模型**（SAM、MAE、ViT）成为 **特征学习的通用前端**，随后通过任务特定头或对齐损失完成细粒度任务。  
> - **自监督对齐** 从 **像素 → 语义 → 视图** 逐层深化；尤其是 **Consistent View Alignment** 与 **Masked Representation Modeling** 证明在医学 3D 表征、跨域分割中能显著提升鲁棒性。  
> - **轻量化与可解释** 同时被追求：KAN 仅几千参数即匹配 ResNet，Lookup Network 通过查表替代乘法，Grad‑CAM 提供可视化解释。  

---

### 2️⃣ 多模态大语言模型（MLLM）与推理  

| 编号 | 论文标题 | 任务 | 关键方法 | 数据集 | 主要结果 |
|------|----------|------|----------|--------|----------|
| **[6]** | *Re‑purposing SAM into Efficient Visual Projectors for MLLM‑Based Referring Image Segmentation* | RIS → MLLM | **语义超像素** 作为 “视觉词”，**位置嵌入** + **聚合器** | RefCOCO、RefCOCO+ | Token 数削减 93%，保持 SOTA |
| **[11]** | *Triple Query Former (TQF)* | RVOS | 三类查询 (外观、帧间、空间) + **Motion‑aware聚合** | Ref‑YouTube‑VOS | 提升 4.5%@IoU |
| **[12]** | *InstanceVG* | 通用视觉定位 (GREC + GRES) | **实例 Query** + **先验点** 统一框/掩模 | RefCOCO、ADE20K | 全任务 mAP/IoU 均领先 3‑5% |
| **[18]** | *VocSegMRI* | rtMRI 发音道分割 | **视频‑音频‑语言** 跨模态注意 + 对比学习 | USC‑75、USC‑TIMIT | 召回率提升 7% |
| **[20]** | *AdaThinkDrive* | 自动驾驶决策（VLA） | **双模态思考** (Fast/Slow) + **Group Relative PPO** | NavSim | PDMS 90.3，推理时长下降 14% |
| **[29]** | *VisionWeaver* | LVLM 幻觉抑制 | **上下文路由网络** + **VHBench‑10** 细粒度评估 | 多模态 QA | 幻觉率下降 22% |
| **[36]** | *EvHand‑FPV* | 事件相机 3D 手势追踪 | **ROI‑基准** + **多任务几何Head** | 合成+真实 FPV | 参数 1.2M，2D‑AUCp 0.85 |
| **[41]** | *PairTally* | 细粒度视觉计数 | **双类对比** + **细粒度标签** | 681 张高分辨率图 | 主流模型计数误差 30%+ |
| **[44]** | *SAIL‑VL2* | 通用视觉‑语言大模型 | **Mixture‑of‑Experts** + **思考‑融合 SFT‑RL** | 106+ 数据集 | 2B/8B 参数下 SOTA，MMMU、MathVista 领先 |
| **[46]** | *Wan‑Animate* | 角色动画/置换 | **Skeleton‑guided** + **Relighting LoRA** | 多角色视频 | 动作/表情保真度提升 15% |
| **[57]** | *Dense Video Understanding (DVU) + Gated Residual Tokenization* | 高FPS 视频理解 | **运动‑补偿分块** + **场景内部合并** | 新建 DIVE 基准 | Token 数目随帧率线性下降 70% |
| **[66]** | *Multi‑Modal Explainable Learning (MMEL)* | VLM 可解释性 | **层次语义关系模块** +
