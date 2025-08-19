# 2025-08-18 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑18 cs.CV 当日研究动态报告  
**报告撰写人：** arXiv 学术舆情分析师  
**数据来源：** 当日 cs.CV 类目下 84 篇论文的标题与摘要（已全部审阅）。  

---

## 目录
1. **总体概览**  
2. **热点方向与代表性工作**  
   - 2.1 大规模视觉‑语言模型（VLM）与多模态推理  
   - 2.2 生成扩散模型在视觉任务中的新范式  
   - 2.3 鲁棒性、域适应与在线适配  
   - 2.4 3D 感知、重建与点云/高斯体渲染  
   - 2.5 医学影像合成、增强与诊断  
   - 2.6 少样本、持续学习与记忆增强  
   - 2.7 可解释性、艺术分析与人机交互  
   - 2.8 行业落地与系统级应用（自动驾驶、安防、环境监测等）  
3. **详细论文梳理（按方向归类）**  
4. **值得关注的趋势与未来预测**  
5. **结语**  

> **注**：全文严格依据提供的摘要撰写，未进行任何外延推断；所有模型、数据集、方法名称均保留原英文形式。

---

## 1. 总体概览

- **多模态 & 视觉‑语言**：本日出现 16 篇直接围绕 VLM、LLM、Multimodal Chain‑of‑Thought 等技术的论文，涵盖从 **图像伪造检测**、**自动驾驶**、**云‑边协同推理** 到 **跨域少样本学习** 的全链路创新。  
- **生成扩散模型**：生成式模型在 **图像编辑**、**医学合成**、**视频生成**、**人体姿态/形体编辑** 等场景的落地日益成熟，且 **连续潜在推理**（MCOUT、S²‑Guidance）和 **稀疏采样**（Compact Attention、SlimComm）等加速技术同步出现。  
- **鲁棒性与适应**：**Test‑Time Adaptation（TTA）**、**Continual Test‑Time Adaptation（CTTA）**、**跨传感器适配**（CamShift、CamShift）以及 **GenAI‑driven 新闻多样性**导致的误判（DriftBench）等问题正受到系统级关注。  
- **3D 与点云**：从 **3D Gaussian Splatting** 的共适应分析、**多机 UAV‑BEV 检测**（AdaBEV、Refine‑and‑Contrast）、**动态人群 3D 重建**（DyCrowd）到 **跨模态 3D 检测融合**（CMF‑IOU）等，3D 感知的 **稀疏性、实时性、跨视角一致性** 成为技术瓶颈。  
- **医学影像**：出现 **CE‑MRI 合成**（Posterior‑Mean Rectified Flow）、**心脏 MRI 重建适配**（HierAdaptMR）、**胸片诊断+报告生成**（Eyes on the Image）等，显示生成模型和多模态监督正在向临床可用迈进。  
- **少样本/增量学习**：**Vision‑G1**、**SEDEG**、**MPS‑Tuning**、**BEE（CTTA）**、**MLKD** 等方法通过 **多任务/多视图 curriculum**、**知识蒸馏** 或 **几何约束** 提升记忆保持与快速适应能力。  
- **可解释性与艺术**：**WP‑CLIP**（Wölfflin 原则）、**Checkmate**（RSVQA 可解释）、**Creative4U**（广告创意选择）等，将 **自然语言解释** 与 **视觉属性评估** 结合，推进“机器能解释其决策”的需求。  

---

## 2. 热点方向与代表性工作  

### 2.1 大规模视觉‑语言模型（VLM）与多模态推理  

| 论文 | 关键贡献 | 任务场景 | 实验/数据集 |
|------|----------|----------|---------------|
| **REVEAL** (1) | 将图像伪造检测转化为 **prompt‑驱动的视觉推理**，利用 **Vision‑Language Models** 的语义对齐，实现 **全局场景评估** 与 **局部异常检测** 两条支路。 | Photoshop、DeepFake、AIGC 编辑图像的伪造检测与解释。 | 多域伪造数据集；对比 VLM 与传统基线。 |
| **MCOUT** (4) | **Multimodal Chain of Continuous Thought**：在 **joint latent space** 中以连续向量迭代推理，抛弃文字‐CoT 的离散化。提出 **MCOUT‑Base** 与 **MCOUT‑Multi** 两种实现。 | 多模态推理基准（MMMU、ScienceQA、MMStar）。 | 实验显示在准确率、BLEU 上最高提升 8.23% / 8.27%。 |
| **Vision‑G1** (16) | 构建 **46 种数据源、8 大任务维度** 的 **RL‑ready 视觉推理数据集**，采用 **influence‑function** 过滤高质量样本，使用 **多轮 RL + curriculum** 训练 VLM。 | 横跨信息图、数学、空间、GUI、医学、常识等多任务。 | 在众多视觉推理基准上超过同体积 VLM，甚至 GPT‑4o、Gemini‑1.5‑Flash。 |
| **edgeVLM** (10) | **云‑边协同 VLM**：将延迟的 LVLM 输出视为 **历史上下文**，通过 **Context Transfer** 为本地 SVLM 提供实时指导；加入 **context‑replacement** 与 **visual‑focus** 模块。 | 实时交互（自动驾驶、HCI） | 三类实时 V‑L 推理任务，四个数据集均优于传统分区/任务卸载方案。 |
| **ViLaD** (5) | 首个 **Large Vision‑Language Diffusion** 框架用于 **端到端自动驾驶**，使用 **masked diffusion** 进行 **并行** 决策序列生成，支持 **双向推理** 与 **easy‑first** 递进生成。 | 自动驾驶规划（nuScenes） | 在规划精度、推理时延上均超越自回归 VLM，真实车上完成交互式泊车。 |
| **Creative4U** (9) | 首个 **MLLMs‑驱动的广告创意选择** 框架，建立 **CreativePair** 8k 对比数据集，引入 **RFT（Reason‑to‑Select）**：CoT‑SFT + **GRPO** 强化学习，实现基于用户兴趣的解释性创意挑选。 | 电商广告创意评估/选取 | 离线/线上实验验证有效性；代码/数据即将公开。 |
| **Creative4U** 与 **WP‑CLIP** (15) 共同体现 **VLM 在艺术/商业解释** 的潜力。 |
| **Multi‑source Multimodal Progressive Domain Adaptation (MMPDA)** (37) | 在 **音视频欺骗检测** 任务中提出 **多源多模态渐进对齐** 框架，实现跨数据集特征/决策层对齐。 | 多模态欺骗检测（MMDD） | 在挑战赛中取得 Top‑2，F1 超过 56.99%。 |
| **CoMuCo** (38) | **Consistency‑guided Multi‑view Collaborative Optimization**：使用 **双专家模块** 抽取多视图特征，并通过 **几何共识** 与 **一致性约束** 强化 VLM 的跨域 Few‑Shot 能力。 | 跨域 Few‑Shot 图像识别 | 新建基准显示持续领先。 |

**科普解释**：视觉‑语言模型是一类同时理解图像和文字的大模型，像“会读图的 GPT”。当前研究把它们从单纯回答文字的问题，扩展到 **对图像本身的推理**（如判断是否被篡改）和 **实时决策**（自动驾驶），并通过 **prompt / context transfer** 来让模型在不同硬件、不同时间点保持响应速度。

---

### 2.2 生成扩散模型在视觉任务中的新范式  

| 论文 | 创新点 | 任务 | 数据/评价 |
|------|--------|------|-----------|
| **MCOUT** (4) | **Latent‑space连续思考**，不通过文字链式表达 | 多模态推理 | MMMU 等6个基准 |
| **S²‑Guidance** (40) | 在 **扩散采样** 期间通过 **随机子网络**（block‑dropping）纠正 **Classifier‑Free Guidance** 的偏差，显著提升文本‑图像/视频质量。 | Text‑to‑Image、Text‑to‑Video | 超越 CFG 与其他高级guidance |
| **Stable Diffusion‑Based Human De‑Occlusion** (14) | 两阶段 **Mask‑completion + RGB‑completion**；引入 **人体关节热图 + VQA‑derived文本特征** 对齐。 | 人体遮挡恢复 | 在遮挡率高的测试集上显著优于基线，可提升 2D Pose 与 3D 重建。 |
| **Dual Contrastive Denoising Score** (23) | **双对比损失** 在 **自注意力层特征** 中利用空间信息，实现 **结构保留 + 内容修改** 的单图像编辑，无需额外网络。 | 单图像编辑（真实图片） | 对比现有方法在保持结构上表现更好。 |
| **Odo** (62) | **Depth‑Guided Diffusion** + **ControlNet** 将 **SMPL depth** 作为形体约束，实现 **身份保持的体型重塑**。 | 人体形体编辑（瘦/肌肉/肥） | 误差仅 7.5 mm，显著优于 13.6 mm 基线。 |
| **Lumen** (48) | **Video‑level Diffusion** + **domain‑aware adapter**，实现 **视频光照重渲染 + 背景替换**，兼顾 **合成 & 真实** 两大域。 | 视频 relighting & background replacement | 在自建 benchmark 上保持前景细节与时序一致性。 |
| **4DNeX** (72) | **Feed‑forward 4D 生成**：通过 **预训练视频 Diffusion** + **6D 表示（RGB+XYZ）** 实现 **单图⇒动态 3D 场景**。 | 单图生成 4D 动态点云 | 超越现有 4D 生成方案的效率与质量。 |
| **Compact Attention** (53) | 通过 **结构化稀疏注意**（自适应 tiling + 变窗口）加速 **视频 Diffusion Transformer (DiT) **，实现 1.6‑2.5× 加速。 | 长序列视频生成 | 保持与全注意力相近的视觉质量。 |
| **Matrix‑Game 2.0** (58) | **Few‑step autoregressive diffusion** + **action injection**，实现 **实时交互式世界模型**（25 FPS），显著降低推理步数。 | 交互式视频生成（Unreal/GTA） | 开源数据/模型。 |
| **COUNTLOOP** (83) | **训练‑免费** 的迭代 **VLM‑Planner + VLM‑Critic** 框架，利用 **计数反馈** 逐步纠正高密度实例生成。 | 高实例图像生成 | 在 COCO‑Count 等基准上计数误差下降 57%。 |

**科普解释**：扩散模型本质上是通过逐步去噪合成图像。近期的工作不再把去噪过程看成黑盒，而是 **在潜在空间中进行推理、约束、或交互**（例如让模型“思考”每一步的结果），并通过 **稀疏注意**、**子网络纠正** 等手段降低算力，使得高质量合成可以在 **实时** 或 **资源受限** 的环境下运行。

---

### 2.3 鲁棒性、域适应与在线适配  

| 论文 | 方法核心 | 目标场景 | 关键实验 |
|------|----------|----------|----------|
| **BEE (Balance Exploration & Exploitation)** (12) | **Mean‑Teacher + Multi‑level Consistency** + **Complementary Anchor Replay**；在 CTTA 中兼顾快速探索与历史知识保留。 | CTTA（持续目标域切换） | 在多基准上显著优于 SOTA。 |
| **TTA‑DAME** (18) | **Domain Augmentation + Model Ensemble** + **Domain Discriminator / Detector**，专为
