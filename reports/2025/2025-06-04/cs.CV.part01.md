# 2025-06-04 · cs.CV · Part 1/1

> 论文数：103 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑04 cs.CV 每日研究动态报告  

> **报告编写说明**  
> - 依据所有 103 篇标题‑摘要，严格摘录核心贡献、方法、实验对象与数据集，未出现的内容一律不增添。  
> - 为方便非专业读者，加入简要科普解释。  
> - 结构为：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势，兼顾细节与信息密度。  

---

## Ⅰ. 本日热点方向概览  

| 方向 | 关键关键词 (模型/数据集/任务) | 代表性论文数量 |
|------|------------------------------|----------------|
| **多模态视觉语言 & 检索** | Text‑Video Retrieval, Partially Relevant Video Retrieval, Bias Mitigation, Preference Optimization, Chain‑of‑Thought, VLM安全 | 9 |
| **姿态/动作理解 & 交互** | 异构骨架、6DoF 轨迹、连续手语、中文字符分解、机器人动作生成 | 6 |
| **扩散模型与生成** | 时间序列 Diffusion、Video Diffusion、Dense‑DPO、ControlThinker、FullDiT2、UNIC、Voyager、DiffCAP、EMPO、SFO、EmoArt | 20 |
| **高效视觉模型结构** | Mamba、YOLO‑系列、DiagNet、MambaNeXt‑YOLO、Dynamic Token Encoder (DOVE)、ComRoPE、BiXFormer、WIFE‑Fusion、SemiOccam、Pruning Everything | 21 |
| **跨模态/域适应** | Universal Domain Adaptation (UniDA), Task‑Aware MoE, Multiple Stochastic Prompt Tuning, LIFT, Vision‑Remember, TASC, UTAMoE | 9 |
| **新数据集 / 基准** | NWPU‑Refer, Isharah, FingerVeinSyn‑5M, EmoArt, ReXVQA, RAID, AetherVision‑Bench, GlobalBuildingAtlas, MMR‑V, WorldPrediction 等 | 13 |
| **3D 重建 & 神经渲染** | 3D Gaussian Splatting, PlückeRF, JointSplat, FlexGS, AsymGS, Photorealistic Egocentric Reconstruction | 7 |
| **医学/安全 & 可靠性** | 病灶检测 (CT), 视觉‑语言模型安全 (visual stitching), 图像‑生成检测 (RAID), 深度伪造检测 (AuthGuard), 交叉视角安全 (PRJ) | 7 |

> **总体趋势**  
> 1. **跨模态推理** 正在从“单纯匹配”迈向“思考链 (Chain‑of‑Thought) + 任务专属专家”。  
> 2. **时序/视频扩散** 与 **高效 Token 结构** 同步进化，强调 **长时序建模** 与 **计算线性/准线性** 的平衡。  
> 3. **大规模精细数据集**（从遥感、指纹、建筑到手语、艺术情感）持续增多，为细粒度任务提供了训练与评测的硬核支撑。  
> 4. **安全/偏差** 成为 VLM 与生成模型的关键评估维度，出现了 **视觉拼接 (visual stitching)**、**PRJ**、**BiMa**、**DiffCAP** 等专门针对安全的技术。  

---

## Ⅱ. 代表性工作细分（按方向组织）

### 1. 多模态视觉语言与检索  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务场景 | 实验/数据 |
|------|------|----------|----------|----------|-----------|
| 1 | **MamFusion: Multi‑Mamba with Temporal Fusion for Partially Relevant Video Retrieval** | 首次将 **Mamba（线性状态空间模型）** 引入 **PRVR**（检索部分相关的长片段视频）并构建 **Temporal T‑to‑V / V‑to‑T Fusion** 捕捉文本‑视频细粒度关联。 | 多 Mamba 模块 + 时间融合层；线性可扩展到万级帧序列。 | 长时序视频检索，尤其是未剪辑的**部分相关**视频。 | 大规模 PRVR 数据集（未公开），实现 SOTA 检索效果。 |
| 13 | **BiMa: Towards Biases Mitigation for Text‑Video Retrieval via Scene Element Guidance** | 通过 **Scene Elements**（显式抽取实体、活动）分别 **去偏** 视频和文本表征；文本去偏采用 **内容/偏差分离**。 | 场景元素引入显著细节；双向去偏（视觉 & 语言）。 | 5 大 TVR 基准 (MSR‑VTT, MSVD, LSMDC, ActivityNet, DiDeMo)。 | 在所有基准上显著提升 OOD 检索鲁棒性。 |
| 5 | **DenseDPO: Fine‑Grained Temporal Preference Optimization for Video Diffusion Models** | 重新构造 DPO 训练对 **帧‑级对齐**，使用 **同一ground‑truth视频的噪声版** 生成对比对；实现 **段级偏好标注**，并首次利用 **VLM（GPT）自动标注**。 | 1/3 标注量即可提升运动细节；可用 LLM 自动标注。 | Text‑to‑video diffusion、偏好微调。 | 在公开视频扩散基准上超越原 DPO，保持文本对齐、视觉质量。 |
| 6 | **Target Semantics Clustering via Text Representations for Robust Universal Domain Adaptation** | 使用 **冻结的 VLM 文本编码器** 在 **离散文本空间** 搜索目标语义中心，随后在图像编码器上做 **信息最大化 + 两阶段梯度优化**；提出 **UniMS** 检测开放类。 | 通过文本空间消除域偏差，并利用离散语义实现更稳健聚类。 | UniDA（有未知类别的跨域迁移）。 | 四大 UniDA 基准，取得 SOTA。 |
| 14 | **Resolving Task Objective Conflicts in Unified Model via Task‑Aware Mixture‑of‑Experts** | 在 **自回归 (AR) Transformer** 内部插入 **Task‑Aware MoE 层** 为理解/生成任务创建专属子路径；配合 **Two‑Stage Training**。 | 直接在同一 AR 主干中解决 “抽象–细节” 冲突。 | 多模态大语言模型 (MLLM) 的统一理解 & 生成。 | 多模态基准均实现 SOTA。 |
| 15 | **ControlThinker: Unveiling Latent Semantics for Controllable Image Generation through Visual Reasoning** | **先理解‑后生成**：在 MLLM 中强化 **视觉推理**，抽取控制图像的潜在语义并融合到文本提示；利用 **输出奖励模型 (ORM)** 选取最佳推理路径。 | 通过推理桥接 **稀疏文本** 与 **细粒度视觉**，不需额外网络改动。 | 控制信号驱动的图像生成（布局、姿态等）。 | 多平台基准显示显著提升视觉质量与语义一致性。 |
| 19 | **VLMs Can Aggregate Scattered Training Patches** | 揭示 VLM 在 **visual stitching**（跨样本拼接）能力，可被用于 **对抗性数据毒化**。 | 实验将同一图像切成若干 Patch 重新训练，模型仍能正确恢复 ID。 | VLM 安全性评估、对抗样本生成。 | 三类合成数据集实验，证明可跨 Patch 重建语义。 |
| 34 | **PRJ: Perception‑Retrieval‑Judgement for Generated Images** | 将 **安全检测** 结构化为 “感知 → 检索 → 判断” 三段流程，使用 **语言化表征** + **外部知识检索**；引入 **风险矩阵评分**。 | 兼顾显式语义解释与可扩展性，突破传统二元过滤。 | AI‑生成图像安全审查（色情、暴力、版权等）。 | 在内部安全基准上优于现有检测器并提供类别粒度解释。 |
| 57 | **RAID: A Dataset for Testing the Adversarial Robustness of AI‑Generated Image Detectors** | 构建 **72 k** 对抗样本库，针对 **7 种 SOTA 检测器** 与 **4 种文本‑到‑图像模型**；提供 **攻击迁移** 基准。 | 为检测模型的 **对抗鲁棒性** 提供统一评估平台。 | AI‑生成图像检测 | 实验证明当前检测器极易被对抗样本击破。 |
| 77 | **Struct2D: A Perception‑Guided Framework for Spatial Reasoning in MLLMs** | 使用 **鸟瞰图 + 对象标记** 等 **结构化 2D** 输入，引导 MLLM 完成 3D 空间推理；构建 **Struct2D‑Set**（200 k QA）并微调 **Qwen2.5‑VL**。 | 将 2D 感知映射至 3D 推理，无须显式 3D 输入。 | MLLM 空间推理（路径规划、相对方向） | 在多项空间基准上显著提升。 |

> **科普解释**：  
> - **Mamba** 是一种 **线性时序状态空间模型**，能够在 **O(N)** 复杂度下捕获长期依赖。  
> - **DPO**（Direct Preference Optimization）是一种 **后训练** 方法，用对比对 (pairwise) 的喜好来微调生成模型。  
> - **VLM**（Vision‑Language Model）如 CLIP，将图像映射到语义空间，用文本描述进行对齐。  

### 2. 动作与姿态理解  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务 | 关键数据 |
|------|------|----------|----------|------|----------|
| 2 | **Heterogeneous Skeleton‑Based Action Representation Learning** | 针对 **关节维度/拓扑结构不一致** 的异构骨架，提出 **2D→3D 转换 + 骨架 Prompt**；并构建 **语义运动编码**。 | 两阶段：异构骨架统一化 + 共享骨干网络学习统一表征。 | 多机器人 (不同 humanoid) 的动作识别 | NTU‑60/120、PKU‑MMD II；跨骨架结构 SOTA。 |
| 16 | **Generating 6DoF Object Manipulation Trajectories from Action Description in Egocentric Vision** | 用 **Exo‑Ego4D** 大规模 ego/exo‑视角视频抽取多样化操作轨迹，训练 **视觉 + 点云语言模型** 生成 **6DoF** 操作轨迹。 | 充分利用 **跨视角大数据**，首次在 **HOT3D** 数据集上验证。 | 机器人抓取 / 交互轨迹生成 | Exo‑Ego4D、HOT3D 基准。 |
| 20 | **Isharah: A Large‑Scale Multi‑Scene Dataset for Continuous Sign Language Recognition** | 首个 **30 k** 手语视频、**多场景、手机拍摄** 数据集，提供 **Gloss‑level** 注释；设定 **Signer‑independent / Unseen‑sentence** 基准。 | 真实世界多变拍摄条件，推动 **CSLR** 向实用化跨场景迁移。 | 连续手语识别 (CSLR) 与手语翻译 (SLT) | 30 k 视频，18 位签字者。 |
| 45 | **CoLa: Chinese Character Decomposition with Compositional Latent Components** | **无监督** 学习 **字符潜在组成块**，实现 **零样本** 中文字符识别；不依赖手工 radical / stroke 划分。 | 采用 **深度潜变量模型** 自动发现结构化组件；在 **oracle bone** 上也能迁移。 | 中文字符零样本识别 | 历史文献训练，跨数据集 56% 以上提升。 |
| 58 | **Vocabulary‑free Few‑Shot Learning for Vision‑Language Models** | 在 **类名缺失** 情境下，只使用 **通用 prompts**（文本/视觉）进行 **相似度映射**，实现“一秒级”少样本分类。 | 只依赖 **CLIP** 零样本特性，省去手工 class name。 | VLM
