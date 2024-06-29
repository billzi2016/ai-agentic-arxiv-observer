# 2024-06-27 · cs.CV · Part 1/1

> 论文数：72 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑06‑27 cs.CV 每日研究动态报告  

**报告结构**  
1. 本日热点研究方向概览  
2. 代表性工作（按方向划分）  
3. 新颖方法与关键技术点  
4. 值得关注的趋势与未来展望  
5. 论文清单（每篇核心贡献、方法要点、实验设置与应用场景）

> **编写原则**：全部基于论文摘要，严格保留模型、数据集、方法的英文原名；不进行任何超出摘要的推断；面向非专业读者，以通俗的语言解释技术要点；保证信息密度，每句话皆有实质内容。

---

## 1️⃣ 本日热点研究方向概览  

| 方向 | 关键关键词 | 关注的核心问题 |
|------|------------|----------------|
| **多源/跨域无监督适应** | UDA、多源、Domain‑Generalization、Zero‑Shot DA、ProtoGMM、DEC、RAIL、STAL3D | 如何在缺少标注的目标域（尤其是合成‑真实、跨模态或多任务场景）中保持或提升性能。 |
| **大规模视觉‑语言模型（LVLM）安全与评估** | Backdoor、MABA、Domain‑Shift、Dysca、CELLO、RAVEN、HuatuoGPT‑Vision | 评估 LVLM 的因果推理、对抗鲁棒、感知能力以及在医学等专业领域的适配。 |
| **可解释/概念瓶颈模型** | CBM、SSCBM、evi‑CEM、BackMix、Concept Alignment | 通过人类可理解的概念或不确定性建模，提高模型解释性与可靠性。 |
| **细粒度生成控制** | AnyControl、AlignIT、MABA、Mask‑Image‑Text Pairs、Text‑to‑Image Customization | 在文本到图像、图像检索、图像合成等任务中实现「概念」与「提示」的精准对齐。 |
| **轻量高效视觉模型** | Fibottention、RWKV‑SAM、VideoMambaPro、PNeRV、SimpleFusion、EFV++ | 在保持精度的前提下降低计算、内存或时序开销（稀疏注意力、线性注意力、Transformer‑轻量化）。 |
| **新型数据集与基准** | Dysca、360‑in‑the‑Wild、CORE4D、ReXTime、CELLO、BrokenChairs‑180K | 利用合成或自动生成的方式打造大规模、可扩展、跨场景的评测平台。 |
| **医学/跨模态专用模型** | HuatuoGPT‑Vision、CLIP3D‑AD、SimTxtSeg、UNest、DocKylin、PathMod | 将大模型的视觉‑语言能力迁移到医学影像、文档、三维异常检测等专业任务。 |
| **时空对齐与视频理解** | Finsta、VideoMambaPro、L3DE、PNeRV、ReXTime、Video‑LLM | 强化视频‑语言、视频‑3D 重建、跨时间推理的细粒度对齐机制。 |
| **安全/隐私与模型逆向** | Dataset Size Recovery、AI‑generated Image Detection、Recursive In‑Painting, Backdoor domain generalization | 从模型权重、生成图像等逆向信息中恢复训练数据规模或检测伪造内容。 |

---

## 2️⃣ 代表性工作（按方向划分）

### 2.1 多源/跨域无监督适应  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[1]** | **Divide, Ensemble and Conquer (DEC)** | 首个面向*多源*合成数据的 UDA 框架，采用 **divide‑and‑conquer** 将语义类别划分、分别训练子模型，再通过只在合成域上训练的 *ensemble* 融合，显著缩小合成‑真实差距。 | 1️⃣ 类别划分 2️⃣ 每类单独的 segmentation 网络 3️⃣ 合成域上学习的 ensemble 融合器。可无缝接入已有 UDA 方法。 | Cityscapes、BDD100K、Mapillary Vistas（state‑of‑the‑art）。 |
| **[37]** | **ProtoGMM** | 引入 **多原型高斯混合模型**（GMM）作为类内分布的显式建模，配合 **多原型对比学习**，克服仅靠伪标签的噪声问题。 | 1️⃣ 对 source 特征做 GMM，得到多原型 2️⃣ 通过对比损失在 source‑target 之间对齐每个原型 3️⃣ 兼顾 intra‑class 紧密、inter‑class 分离。 | 多个 UDA 语义分割基准（GTA5→Cityscapes 等）表现提升。 |
| **[20]** | **Zero‑shot Domain Adaptation (dual‑level mix & contrast)** | 解决“目标任务无标签、但有无关任务的 source‑target 双标签”情形的 **ZSDA**；通过 **双层 mixup**（任务层 & 域层）生成伪样本，结合 **双层对比学习** 与 **扩展的对抗学习** 来降低任务偏差。 | 1️⃣ 在任务维度做 mixup 2️⃣ 在域维度做 mixup 3️⃣ 任务‑域对抗 + 双层对比。 | 多个跨任务 DA 基准（实验显示显著提升）。 |
| **[38]** | **LML‑IQA** | 虽然是图像质量评估，但采用 **局部流形 + 对比学习** 的思路，对抗了传统方法对全局特征的依赖，提供了 **局部结构信息** 的利用范式，可迁移至其他无监督适应任务。 | 1️⃣ 抽取多个 patch，找最显著的正样本 2️⃣ 同图 intra‑class 负样本 3️⃣ 跨图 inter‑class 负样本 + 互学习。 | 8 大 NR‑IQA 数据集（PLCC 最高）。 |
| **[22]** | **VideoMambaPro** | 将 **Mamba**（高效状态空间模型）用于视频，针对 **历史衰减** 与 **元素矛盾** 两大缺陷，引入 **masked backward computation** 与 **element residual**，提升时序建模能力。 | 1️⃣ 在原始 VideoMamba 上添加向后掩码 2️⃣ 元素残差连接 3️⃣ 多尺度验证。 | Kinetics‑400、Something‑Something V2（top‑1 提升 1.6%‑2.8%）。 |
| **[49]** | **STAL3D** | 将 **自训练**（ST）和 **对抗学习**（AL）相结合的 3D 检测 UDA 框架，额外加入 **Background Suppression AL** 与 **Scale Filtering Module**，解决背景干扰与源域尺度偏差。 | 1️⃣ 伪标签自训练 2️⃣ 对抗特征对齐 3️⃣ BS‑AL 抑制背景 4️⃣ SFM 过滤尺度错误。 | Waymo → KITTI、Waymo → KITTI‑rain（超越 Oracle）。 |
| **[47]** | **Visual Conditioning Token (VCT)** | 在 **Transformer** 的首层 class token 中学习目标域特征，作为 **domain‑specific token** 在测试时自适应消除域差，提升 **Fully Test‑time Adaptation**。 | 1️⃣ 双层学习（全局 + 局部） 2️⃣ 将 VCT 与 patch embeddings 交叉编码。 | 多个跨域图像分类基准（提升 ≤ 1.9%）。 |

### 2.2 大模型安全、评估与因果推理  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[5]** | **MABA**（Multimodal Attribution Backdoor Attack） | 首次在 **LVLM instruction‑tuning** 阶段系统化评估 **domain‑shift** 下的后门泛化，提出 **backdoor domain generalization** 评价维度。 | 1️⃣ 触发模式独立于数据域 2️⃣ 通过 **多模态归因**（attribution）在关键区域注入 trigger，提高 0.2% poison 时 97% 成功率。 | OpenFlamingo、BLIP‑2、Otter（攻击成功率提升 36.4%）。 |
| **[7]** | **Dysca** | 动态、可扩展的 **LVLM 感知基准**，利用 **Stable Diffusion** 合成 51 种风格图片、20 子任务、4 场景（Clean/Corruption/Print/Adversarial）。 | 规则化图片‑问题‑答案生成，可随时增添新任务。 | 24 种开源 LVLM + 2 种闭源 LVLM（全面评测）。 |
| **[32]** | **CELLO** | 细粒度因果推理数据集，涵盖 **发现‑关联‑干预‑反事实** 四层次，提供 **显式因果图**，并提出 **CELLO‑CoT**（因果链式思考）提升 LVLM 因果推理。 | 14 094 条问答 + 4 级因果图。 | 多个 LVLM（性能仍差距 14.3%），CoT 提升显著。 |
| **[9]** | **RAIL** | **Regression‑based Analytic Incremental Learning**：使用 **递归岭回归** 适配器，实现 **VLM 持续学习** 时保持 **zero‑shot** 能力，无需额外参考数据。 | 1️⃣ 将特征投射到更高维空间解耦跨域关联 2️⃣ 训练‑free 融合模块。 | Cityscapes/BDD100K 持续学习基准（SOTA）。 |
| **[58]** | **Dataset Size Recovery (DSiRe)** | 从 **LoRA** 权重逆向估计微调数据集规模，利用 LoRA 参数的 **范数** 与 **谱** 信息进行回归。 | 训练一个轻量回归器 → 预测样本数（MAE 0.36）。 | LoRA‑WiSE 基准（25 k 权重快照，2000+ 模型）。 |
| **[59]** | **AIDE** | 对 AI‑generated image detection 进行 **“可行性 sanity check”**，构建 **Chameleon** 挑战集；提出 **Hybrid Features**（CLIP 语义 + 频域低/高频）提升检测鲁棒性。 | 多专家特征融合 → +3.5%/+4.6% 相较 SOTA。 | AIGCDetectBenchmark、GenImage、Chameleon（困难样本）。 |

### 2.3 可解释与概念瓶颈模型  

| 编号 | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **[19]** | **SSCBM**（Semi‑supervised Concept Bottleneck Model） | 在概念标注稀缺情况下，通过 **有标签 + 无标签** 联合训练、**伪标签 + 对齐 loss**，实现概念与任务准确率仅略逊全监督 2‑4%。 | 1️⃣ 伪概念标签 2️⃣ 概念层对齐损失 3️⃣ 同时优化概念 & 任务。 | 四个公开数据集（显著提升）。 |
| **[31]** | **evi‑CEM**（Evidential Concept Embedding Model） | 在 **CBM** 基础上加入 **证据理论** 估计概念不确定性，利用不确定性 **纠正概念错配**，并在测试时进行 **概念层干预**。 | 1️⃣ Evidential 学习 2️⃣ 基于不确定性进行概念校
