# 2025-03-12 · cs.CV · Part 1/1

> 论文数：114 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑12 cs.CV 当日研究动态报告  

> **本文基于当日 114 篇论文的标题和摘要撰写，严格遵守原文信息，未作任何捏造或推断。**  
> 为了帮助非专业读者理解，报告在每篇论文核心贡献后提供了通俗解释。内容分为若干主题板块，并在每个板块下对同一方向的工作进行共性概括、差异对比与亮点提炼。  

---  

## Ⅰ. 跨域、鲁棒与可解释的视觉模型  

| 编号 | 论文标题 | 核心贡献 & 方法（中文解释） |
|------|----------|--------------------------------|
| **1** | **Beyond Overfitting: Doubly Adaptive Dropout for Generalizable AU Detection** | 提出 **Channel Drop Unit (CD‑Unit)** 与 **Token Drop Unit (TD‑Unit)** 两层 dropout 机制，使卷积特征图和空间 token 同时抵御域迁移噪声；加入 **auxiliary domain classifier** 进行域敏感特征的层级定位；在跨数据集的面部动作单元（AU）检测上显著提升 F1。 |
| **2** | **Decoupled Doubly Contrastive Learning for Cross Domain Facial Action Unit Detection** | 将特征分解为 **AU‑relevant** 与 **AU‑irrelevant** 两个子空间，使用 **双重对比学习**（图像层级 + 特征层级）约束合成跨域人脸图像的质量，从而实现 AU 表征的纯净对齐；在多跨域实验中 F1 提升 6‑14%。 |
| **10** | **Causal‑Ex: Causal Graph‑based Micro and Macro Expression Spotting** | 通过 **action‑unit causal graph** 替代传统的相邻 AU 关系，利用快速因果推断去除训练集中对情感类别的 **spurious bias**，仅保留真实因果 AU；在 CAS(ME)² 与 SAMM‑LongVideo 上分别得到 0.388 与 0.3701 的 F1。 |
| **30** | **Bayesian Test‑Time Adaptation for Vision‑Language Models** | 将 CLIP 零样本分类的 **likelihood‑prior** 视角形式化，提出 **BCA**：同时在线更新类嵌入 (likelihood) 与类先验 (prior)；在分布迁移场景下兼顾精度与推理效率。 |
| **31** | **DitHub: A Modular Framework for Incremental Open‑Vocabulary Object Detection** | 将 **模块化适配** 思路引入开放词汇检测，提供 **专家模块（branch）** 的版本控制（fetch‑merge），实现对稀有/细分类别的快速增量适配；在 ODinW‑13 与新建 ODinW‑O 基准上创下 SOTA。 |
| **32** | **UniCombine: Unified Multi‑Conditional Combination with Diffusion Transformer** | 设计 **Conditional MMDiT Attention** 与 LoRA 适配，实现任意 **文本 / 空间图 / 示例图** 的组合控制；首次发布 **SubjectSpatial200K** 多条件数据集。 |
| **40** | **DAVE: Diagnostic Audio‑Visual Evaluation** | 构建 **DAVE** 基准，使视觉与音频两模态在每一道子任务中都不可缺失；提供细粒度错误拆解，帮助定位模型是视觉、音频还是跨模态对齐的瓶颈。 |
| **53** | **Bidirectional Prototype‑Reward co‑Evolution for Test‑Time Adaptation of Vision‑Language Models** | 通过 **MQRM** 评估特征质量并驱动 **Prototype‑Reward Interactive Evolution (PRIE)**，实现 **双向** 的原型与奖励共同进化；在 15 个公开识别数据集上实现显著提升。 |
| **66** | **Project‑Probe‑Aggregate: Efficient Fine‑Tuning for Group Robustness** | 将 **failure‑based debiasing** 与 **null‑space projection** 结合，三步完成（投影‑探测‑聚合）实现 “不依赖显式组标签” 的鲁棒微调，参数增量仅 0.01%。 |
| **71** | **ViM‑VQ: Efficient Post‑Training Vector Quantization for Visual Mamba** | 针对 **Visual Mamba**（基于 Mamba 的视觉模型）提出 **快速凸组合优化** 与 **增量量化** 两大技术，解决 Mamba 权重的 **outlier** 与 **内存/搜索** 难题，实现 3‑bit 甚至 1‑bit 量化的 SOTA 精度。 |
| **114** | **Enhanced Continual Learning of Vision‑Language Models with Model Fusion** | 首次将 **模型融合** 用于 VLM 的持续学习（ConDU），通过 **任务专家解耦‑再统一** 与 **多专家零样本推理**，在 MTIL 基准上整体提升约 2%。 |

### 主题小结  
- **跨域 AU / 表情检测**：① 通过 **双层 dropout**（论文 1）实现特征层面的域噪声抑制；② **特征解耦 + 双重对比**（论文 2）在 AU 表征上实现纯粹化；③ **因果图**（论文 10）进一步削除数据偏置。三者共同表明，**从特征层级到结构层级的多层次噪声/偏置抑制**是当前面部行为分析的主流思路。  
- **Vision‑Language / 大模型的测试时适配**：论文 30、53、30 系列从 **贝叶斯视角**、**奖励‑原型共进化**、**双向质量评估** 多角度提升了 CLIP、BLIP 等模型在 OOD 场景下的鲁棒性。  
- **可解释性与公平性**：论文 66 通过 **group‑agnostic** 的投影‑探测‑聚合实现了对 **spurious correlation** 的高效缓解；而 **ViM‑VQ**（71）在压缩后仍保持原模型的解释性。  

---

## Ⅱ. 多模态视频理解、生成与大语言模型（LLM / VLM）  

| 编号 | 论文标题 | 核心贡献 & 方法（中文解释） |
|------|----------|--------------------------------|
| **5** | **Measure Twice, Cut Once: A Semantic‑Oriented Approach to Video Temporal Localization with Video LLMs** | 放弃 **时间戳输出**，改为 **结构化 token**（structural token）划分视频段落并进行 **query‑focused captioning**；采用对比学习实现 token‑segment 对齐，实现在多任务上超过边界时间戳方法。 |
| **8** | **Everything Can Be Described in Words: A Simple Unified Multi‑Modal Framework with Semantic and Temporal Alignment** | 将 **视觉 + 音频** 统一映射为 **结构化文本**，在 LLM 中实现 **语义对齐 + 时间同步**；长视频问答准确率提升 13.7%（普通）/16.9%（长视频）。 |
| **16** | **Generative Frame Sampler for Long Video Understanding** | **GenS** 通过 **LLM 内在的视觉‑语言能力** 进行帧相关性评估，挑选“最相关帧”，并提供 **GenS‑Video‑150K** 大规模帧相关标注数据集；显著提升 Qwen2‑VL‑7B、Aria‑25B、VILA‑40B 等模型在 LongVideoBench、MLVU 上的成绩。 |
| **17** | **Memory‑enhanced Retrieval Augmentation for Long Video Understanding** | 引入 **记忆‑检索‑增强**（MemVid）四阶段流水线：记忆整个视频、基于记忆推理需求、检索关键时刻、聚焦生成；采用 **Curriculum Learning**（监督 → 强化）提升 MLVU、VideoMME、LVBench 效果。 |
| **18** | **Reangle‑A‑Video: 4D Video Generation as Video‑to‑Video Translation** | 将 **多视角视频生成** 视作 **video‑to‑video 翻译**，利用 **image‑to‑video diffusion transformer** 学习视角不变的运动，配合 **DUSt3R** 进行跨视角起始帧对齐；在 static view transport 与 dynamic camera control 上超越现有方法。 |
| **19** | **SwapAnyone: Consistent and Realistic Video Synthesis for Swapping Any Person into Any Video** | 将 **视频体换** 定义为 **独立任务**，提出 **三大一致性**（身份 / 动作 / 环境）并设计 **端到端 inpainting** 框架；引入 **EnvHarmony** 逐步训练策略提升环境光照一致性；在人体动作数据集 **HumanAction‑32K** 上取得 SOTA。 |
| **20** | **FaVChat: Hierarchical Prompt‑Query Guided Facial Video Understanding with Data‑Efficient GRPO** | 对 **Facial Video LLM** 增加 **层级 Prompt‑Guided 特征抽取**（三层局部‑全局‑时序），并使用 **GRPO**（基于 RL 的样本效用估计）在仅 170K 数据上实现对细粒度面部细节的零样本推理。 |
| **21** | **WonderVerse: Extendable 3D Scene Generation with Video Generative Models** | 利用 **视频生成基础模型** 中的 **world‑level prior**，提出 **可控场景扩展** 与 **异常序列检测**（基于相机轨迹），兼容多种 3D 重建管线，生成几何一致、沉浸感强的可扩展 3D 场景。 |
| **24** | **Learning Appearance and Motion Cues for Panoptic Tracking** | 在 **Panoptic Tracking** 中并行学习 **语义上下文** 与 **外观‑运动特征**（多尺度可形变卷积），并通过 **两步融合**（实例匹配 + 运动增强嵌入）提升跨帧目标 ID 保持率。 |
| **27** | **Active Learning Inspired ControlNet Guidance for Augmenting Semantic Segmentation Datasets** | 将 **主动学习** 的不确定性、QBC、预期模型变化指标 **梯度近似** 融入 **ControlNet** 的逆向扩散过程，以生成对下游 **语义分割** 最有信息价值的合成样本。 |
| **31** | **DitHub** | 同上（模块化开放词汇检测） |
| **33** | **Cockatiel: Ensembling Synthetic and Human Preferenced Training for Detailed Video Caption** | 三阶段管线：① 用**自研评分器**挑选符合 **细粒度‑人类偏好** 的合成字幕；② 用挑选后数据训练 13B 模型 **Cockatiel‑13B**；③ 蒸馏至 8B。实现在 **VDCSCORE** 与人类偏好评测上双突破。 |
| **34** | **Noise2Score3D: Tweedie's Approach for Unsupervised Point Cloud Denoising** | 直接学习点云分布 **score function**，利用 **Tweedie 公式** 实现一次性去噪；引入 **Total Variation for Point Clouds** 估计噪声参数，取得无监督基准最高 Chamfer 与点‑到‑网格指标。 |
| **36** | **IQPFR: An Image Quality Prior for Blind Face Restoration and Beyond** | 将 **NR‑IQA** 评分作为 **Image Quality Prior (IQP)** 注入 BFR；在 **codebook 学习** 中设双支路结构分离 **通用结构** 与 **高质量属性**，并在 **Transformer Look‑up** 时以 IQP 进行动态条件化，使恢复质量显著提升。 |
| **38** | **NIRNet: Noise‑based Imprint Revealing Network** | 通过 **Noise‑based Imprint Simulator** 捕获不同生成模型的隐式噪声指纹，构建 **跨模型印记集合**，实现对未知生成模型的 **零样本检测**；在七大公开基准上实现 SOTA 泛化。 |
| **45** | **Fully‑Synthetic Training for Visual Quality Inspection in Automotive Production** | 采用 **domain randomization** 生成全合成检测图像并自动标注；实验显示仅用合成数据训练的检测模型在真实检测场景中超越使用真实数据训练的模型。 |
| **56** | **VLog: Video‑Language Models by Generative Retrieval of Narration Vocabulary** | 将 **视频叙事词汇** 视为 **层级化词表**，使用 **GPT‑2** 与 **生成检索** 相结合，实现对 **事件‑前因‑后果** 的精炼描述；在 EgoSchema、COIN、HiREST 上展示高效、可扩展的叙事生成。 |
| **57** | **Multi‑Agent Image Restoration** | 将图像恢复任务拆分为 **场景‑成像‑压缩** 三种退化并逆序处理；使用 **scheduler + 多专家** 多智能体系统，显著降低搜索/搜索成本，提升恢复质量
