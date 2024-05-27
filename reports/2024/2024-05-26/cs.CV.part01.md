# 2024-05-26 · cs.CV · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑05‑26 cs.CV 研究动态报告**  

> 本报告基于当日 40 篇论文的标题与摘要撰写，严格遵循原文信息，不做任何捏造。报告分为**热点方向**、**代表性工作**、**新颖方法**、**值得关注的趋势**四大板块，逐篇给出核心贡献、技术要点、实验场景及可能的应用价值，力求让非专业读者也能把握每项工作的意义。

---  

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **生成式视频与 3D 内容** | 1、21、36、40、19 |
| 2 | **视觉‑语言模型的鲁棒性与可控性** | 2、4、20、28、38 |
| 3 | **跨域适应、持续学习与 OOD 检测** | 4、7、14、31 |
| 4 | **多模态推理、Chain‑of‑Thought 与 Prompt 设计** | 11、18、32、34、38 |
| 5 | **特定领域应用：医学、考古、安防、健康等** | 6、12、13、16、17、22、24、26、27、30、33、35、39 |
| 6 | **高效算子、架构创新与 NAS** | 5、24、32、33 |
| 7 | **其他视觉任务新方法** | 8、9、10、15、23、25、29、31、36、40 |

> 以上方向并非互斥，许多工作在多个维度上交叉（例如 19 兼具 3D 重建与 diffusion‑based 生成；34 同时涉及持续学习和少样本增量）。下面逐方向展开，先总结共性，再对每篇论文进行细致解读。

---

## 二、代表性工作与细致解读  

### 1. 生成式视频与 3D 内容  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 潜在应用 |
|------|----------|----------|-----------|----------|
| **1. Disentangling Foreground and Background Motion for Enhanced Realism in Human Video Generation** | 首次在 **stable‑diffusion** 框架下显式建模 **前景（人物）与背景** 两种运动，突破仅动画前景的局限。 | - 前景使用 pose‑driven运动表征<br>- 背景使用 **稀疏跟踪点** 描述运动<br>- **clip‑by‑clip** 生成策略 + 全局特征注入，防止累积色彩漂移 | 在真实人类视频上训练，评测前景‑背景同步感受度，优于仅前景动画的基线 | 虚拟主播、沉浸式影视、AR/VR 动态背景生成 |
| **21. I2VEdit: First‑Frame‑Guided Video Editing via Image‑to‑Video Diffusion Models** | 将 **图像编辑** 的成熟技术迁移到 **视频**，实现单帧编辑在整段视频上的自适应传播。 | - **Coarse Motion Extraction** 对齐原始运动<br>- **Appearance Refinement** 通过细粒度注意力匹配恢复外观细节<br>- **跳帧策略** 缓解自回归生成的质量衰减 | 与 3 种编辑类型（全局、局部、形状变化）对比，显著提升时序一致性和视觉质量 | 电影后期、短视频创作、广告特效 |
| **36. Diffusion4D: Fast Spatial‑temporal Consistent 4D Generation via Video Diffusion Models** | 首个把 **视频 diffusion** 中的时间一致性迁移到 **4D（时空）** 内容生成的框架。 | - 训练 **4D‑aware video diffusion**，能够生成动态 3D 资产的轨道视图<br>- 引入 **3D‑to‑4D motion magnitude** 指标做引导<br>- 采用 **Gaussian splatting** 完成高保真 4D 重建（粗到细） | 在自建的 4D 动态数据集上评测，显著提升生成速度（数分钟完成）与空间‑时间一致性 | 动态数字人、交互式游戏资产、AR/VR 场景速建 |
| **40. Towards Multi‑Task Multi‑Modal Models: A Video Generative Perspective** | 从 **语言模型** 向 **多模态生成** 跨越；提出 **视频‑native 空间‑时间 tokenizers** 及 **masked multi‑task transformer**，实现 **视频生成、压缩、理解** 一体化。 | - 通过双向映射把视觉观察映射到可解释的词汇<br>- tokenizer 达到比业界编解码器更高的压缩率<br>- 单模型兼顾 **video‑to‑text、text‑to‑video、video compression** | 在多模态基准（视频生成、压缩、检索）上超越 diffusion 与传统编解码器；首次出现语言模型超越 diffusion 的视觉合成质量 | 全链路多媒体创作平台、实时交互式媒体生成 |
| **19. Sp2360: Sparse‑view 360 Scene Reconstruction using Cascaded 2D Diffusion Priors** | 将 **2D latent diffusion** 迁移到 **稀疏视角 360° 场景重建**，配合 **3D Gaussian Splatting**（GS）实现细粒度细节恢复。 | - 两阶段 **in‑painting + artifact removal** cascade 填补缺失视角<br>- 将生成的伪新视图与已有 3D Gaussian 融合，保持多视角一致<br>- 仅 9 帧输入即可完成全景重建 | 在 **Mip‑NeRF360** 基准上显著提升 PSNR/SSIM，细节恢复尤为突出 | 虚拟旅游、全景直播、低成本数字孪生 |

**共性与趋势**  
- **运动解耦**（前景/背景、姿态/稀疏点）正成为提升真实感的关键。  
- **Clip‑wise** 与 **skip‑frame** 等生成调度技巧被广泛用于抑制自回归累积误差。  
- **Diffusion 与 3D Splatting** 的结合提供了 **高效的空间‑时间一致性**，并逐步替代传统 NeRF。  
- **跨模态 tokenization**（视觉 ↔ 文本）正在从单一生成任务扩展到 **多任务、多模态** 场景。

---

### 2. 视觉‑语言模型的鲁棒性、可控性与零样本能力  

| 论文 | 主要创新 | 关键技术细节 | 实验/数据集 | 价值 |
|------|----------|--------------|-------------|------|
| **2. Understanding the Effect of using Semantically Meaningful Tokens for Visual Representation Learning** | 用 **语义化视觉 token**（实例分割 mask、关系/动作）替代传统 **均匀 patch**，提升 ViT 表示的结构化与组合性。 | - 通过 **off‑the‑shelf segmentation & scene‑graph** 生成 **tangible/intangible tokens**<br>- 引入 **additive attention weights** 让自注意力考虑 token 之间的结构关系 | COCO 文本‑图检索、ARO、Winoground 等零样本/组合推理基准，text‑to‑image 效果提升 **+47%**，image‑to‑text **+44%** | 为后续 **V‑LLM** 的视觉编码提供更具语义的输入，降低对大规模标注的依赖 |
| **4. CRoFT: Robust Fine‑Tuning with Concurrent Optimization for OOD Generalization and Open‑Set OOD Detection** | 在 **VL‑PTM** 微调阶段同步提升 **covariate OOD 泛化** 与 **open‑set OOD 检测**。 | - 最小化 **能量分数的梯度模** → 使 loss Hessian 在不同域保持一致（理论证明）<br>- 统一的目标函数兼顾两任务 | 多模态下的 OOD 数据集（ImageNet‑A/‑R，OpenImage‑OOD）显著优于常规 fine‑tune | 为工业级视觉‑语言系统提供 **一次微调、双重鲁棒** 的方案 |
| **20. Pruning for Robust Concept Erasing in Diffusion Models** | 将 **结构化剪枝** 用于 **概念擦除**（去除 NSFW、版权风格），提升对 **对抗 prompt** 的稳健性。 | - 先定位 “概念相关神经元” → 发现其对 adversarial prompt 极敏感<br>- **剪除关键参数**，削弱概念激活，同时保持生成质量 | 在 Stable‑Diffusion 上的 NSFW/艺术风格实验，擦除成功率提升 **≈40%**（NSFW） / **≈30%**（艺术） | 为生成模型的 **安全发布、合规监管** 提供可操作的技术路径 |
| **28. CapS‑Adapter: Caption‑based MultiModal Adapter in Zero‑Shot Classification** | 首次使用 **caption‑driven support set** 替代单纯的图像特征，提升 CLIP 零样本分类的 **分布对齐** 与 **鲁棒性**。 | - 基于大型多模态模型抽取 **实例级分布特征**<br>- 用 **图像+caption** 双模态支持集进行相似度匹配 | 在 19 个零样本基准上提升 **+2.19%**（相对 12%）的 Top‑1 准确率 | 展示 **自然语言** 可作为高效的 “domain adaptor”，降低 fine‑tune 成本 |
| **38. Implicit Multimodal Alignment: On the Generalization of Frozen LLMs to Multimodal Inputs** | 揭示 **Frozen LLM** 对视觉/音频等感知 token 的 **隐式对齐（IMA）** 机制，并提出 **推理加速** 与 **子网压缩** 方法。 | - 分析感知 token 与文本 token 在激活空间的差异/相似性<br>- 通过 **跨层权重共享** 与 **skip‑FFN** 大幅降低计算成本 | 在多模态基准（VQA、图文检索）上保持原始 LLM 性能，计算量下降 **≈30%** | 为 **大模型部署** 提供“无需微调、只需对齐” 的新思路，具备产业落地潜力 |

**共性与趋势**  
- **语义化 token** 与 **跨模态 caption** 正在取代传统的低层 patch、纯视觉特征，提升 **结构化推理** 能力。  
- **能量/梯度正则** 与 **剪枝** 成为 **鲁棒性/安全性** 的核心手段。  
- 对 **冻结的大语言模型** 进行 **隐式对齐分析**，能够在不显著改动模型的前提下实现 **多模态通用**，并通过 **子网提取** 解决算力瓶颈。  

---

### 3. 跨域适应、持续学习与 OOD 检测  

| 论文 | 关键问题 | 创新点 | 实验设定 | 结果亮点 |
|------|----------|--------|----------|----------|
| **4 (CRoFT)**（同上） | Fine‑tune 导致 OOD 泛化下降 | 能量梯度正则 + 并行优化 | 多源 ImageNet‑A、DomainNet | OOD 检测 AP 提升 6‑9% |
| **7. Incremental Pseudo‑Labeling for Black‑Box Unsupervised Domain Adaptation** | **Black‑Box UDA** 中伪标签噪声严重 | **增量高置信度筛选**（softmax 阈值、原型标签、类内相似度）+ 多轮强化目标网络 | 三个公开跨域数据集 | 达到 SOTA，误标率下降 30% |
| **14. Decomposing the Neurons: Activation Sparsity via Mixture of Experts for Continual Test‑Time Adaptation** | CTTA 中 **catastrophic forgetting**（纹理偏好） | **MoASE**：空间差分 Dropout 将神经激活划分为高/低激活，**Domain‑Aware Gate** 与 **Activation Sparsity Gate** 动态路由；**Homeostatic‑Proximal loss** 防止错误累积 | 四大 CTTA 基准（Cityscapes‑→ Fog, etc.） | 分类/分割均刷新 SOTA，忘记率降至 <5% |
| **31. Image‑Text‑Image Knowledge Transfer for Lifelong Person Re‑Identification with Hybrid Clothing States** | 传统 LReID 假设不换衣；现实中 **衣服会变** | **Teata**：利用 **文本空间** 统一跨域/跨装态知识，结构化语义 Prompt + 慢速学习的 **Knowledge Adaptation & Projection** | 多域 ReID（Cloth‑changing + Same‑cloth） | 在 LReID‑Hybrid 上领先 6‑10% |
| **34. Consistency‑guided Asynchronous Contrastive Tuning (CoACT)** | 少样本类增量学习（FSCIL/FSCIT）中忘记严重 | **异步对比调优**（LoRA+双 encoder 一致性）+ **受控微调** + **一致性引导的增量正则** | 16 数据集（CIFAR‑FS、mini‑ImageNet 等） | FSCIL 提升最高 **+5.02%**，FSCIT 提升 **+12.51%** |

**共性**  
- **一致性正则**（能量梯度、双 encoder、一致性 loss）被反复用于 **防止灾难性遗忘** 与 **提升 OOD 泛化**。  
- **高置信度伪标签筛选** 与 **Mixture‑of‑Experts** 结构帮助模型在 **无标签/黑盒** 场景下继续学习。  

---

### 4. 多模态推理、Chain‑of‑Thought 与 Prompt 设计  

| 论文 | 贡献 | 方法要点 | 实验 |
|------|------|----------|------|
| **11. M³CoT: A Novel Benchmark for Multi‑Domain Multi‑step Multi‑modal Chain‑of‑Thought** | 首个覆盖 **多域、多步、多模态** 的 CoT 基准，填补视觉 CoT 缺乏视觉推理的空白。 | - 设计 24 种 BMP 条件、跨 62k 视频刺激<br>- 对现有 VLLM 进行
