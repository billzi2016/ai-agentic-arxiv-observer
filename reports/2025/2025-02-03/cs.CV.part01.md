# 2025-02-03 · cs.CV · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑03 cs.CV 研究动态报告  

**数据来源**：当日 arXiv cs.CV 类别的 73 篇论文（标题+摘要）。  
**撰写原则**  

- **严格基于摘要**，不添补、推断未出现的信息。  
- **专有名词、模型、数据集名称均保持原英文**，不翻译。  
- **信息密度高**，每篇论文的核心贡献、方法要点、实验场景均有说明。  
- **结构化呈现**，先归纳热点方向，再在每一方向内部对共性进行概括，随后逐篇阐述差异与亮点。  
- **兼顾科普**，在技术细节后提供通俗解释，使非专业读者也能把握核心意义。  

---  

## Ⅰ 热点方向概览  

| 热点方向 | 涉及篇数 | 主要技术趋势 | 代表性工作 |
|---|---|---|---|
| **1. 多模态基础模型的规模化与高效训练** | 10+ | MoE/稀疏化、混合条件、参数‑高效适配、鲁棒视觉特征 | CLIP‑UP、OmniHuman‑1、AquaticCLIP、Robust‑LLaVA、Survey (LLM‑Vision Integration) |
| **2. Diffusion / Transformer‑驱动的生成模型进化** | 15+ | 视频/3D 生成、跨模态控制、低资源加速、噪声感知奖励、教学‑式控制 | WonderHuman、VidSketch、Sparse VideoGen、FourieRF、SliderSpace、Latent Reward Model、MakeAnything |
| **3. 少样本 / 域自适应在医疗/工业中的落地** | 8+ | 主动辅助数据选择、条件化元学习、概念‑层次特征匹配、跨模型迁移 | ASAP、CRLNet、One‑to‑Normal、FDS benchmark (VFMs),  ConceptVAE,  AD‑personalization |
| **4. 稳健性、幻觉抑制与对抗防御** | 7+ | 内部对比解码、无监督噪声抑制、对抗预训练、噪声‑感知奖励 | IFCD、Robust‑LLaVA、MoireDB、Internal Fact‑based Contrastive Decoding,  LPO,  FSPGD（攻击强化）|
| **5. 可解释性、概念学习与因果推断** | 6+ | 归因分析、概念抽取、因果校正、稳健概念嵌入 | Sparks of Explainability (EVA, CRAFT, MACO), RECEM, CleanPose, ConceptVAE, Causal learning in pose,  Explanation‑driven training |
| **6. 专用视觉任务的新数据集与方法** | 10+ | SAR‑光学配准、遥感缺失恢复、LiDAR‑camera 融合、医用 QSM、3D‑细胞分割等 | MultiResSAR, SatFlow, DAGNet, ReliFusion, Vessel‑segmentation for χ‑separation, 3D Cell Oversegmentation |
| **7. 评价基准与测评框架** | 5+ | 多模态推理基准、视频偏好基准、硬件‑感知量化、图形‑结构化评估 | PuzzleVQA/AlgoPuzzleVQA benchmark (Reasoning Curve), MJ‑BENCH‑VIDEO / MJ‑VIDEO reward model, Double‑Rounding quantization benchmark,   CLIP‑DQA,   FourieRF curriculum.|

> **科普提示**：  
> - **基础模型**（Foundation Model）指在海量数据上预训练、可迁移到多任务的通用网络，例如 CLIP、BiomedCLIP。  
> - **Mixture‑of‑Experts（MoE）** 是把网络拆成若干专家子网，只激活一小部分以降低推理成本。  
> - **Diffusion Model** 通过逐步加入噪声再逆向去噪来生成图像/视频，近年来已成为生成式 AI 的主流框架。  

---  

## Ⅱ 详细分主题报告  

### 1️⃣ 多模态基础模型的规模化与高效训练  

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/实验 | 亮点 |
|---|---|---|---|---|---|
| **[1] CLIP‑UP** | 将已有的 dense CLIP（B/16）**上采（upcycling）**为稀疏 MoE 架构，仅用 30% 推理 FLOPs 即超越更大 CLIP L/14 在 COCO/Flickr30k 的 Recall@1（+7.2% / +6.6%）。 | 1）**上采**：在已有模型上插入稀疏 MoE 而不是从零训练；2）**辅助损失**（如对齐、正则化）降低训练复杂度。 | 通过混合专家（expert）路由与稀疏激活，实现 **训练成本显著下降**；在不同尺度（B/16、L/14）均验证可行性。 | 零-shot 图像‑文本检索 (COCO、Flickr30k) | “稀疏上采”可在不重新收集数据的前提下快速提升 CLIP 系列的效能，展示了 **模型迁移 + 结构重用** 的新范式。 |
| **[13] OmniHuman‑1** | 首个 **一阶段**（single‑stage）**条件化人类动画**大模型，规模达 **5 B 参数**，支持 **音频‑驱动、视频‑驱动、混合驱动**，以及全身‑半身‑特写等多种姿态与风格。 | 两大训练原则：① **混合运动条件**（音频、动作、风格）在同一批次出现；② **解耦解码**（解码阶段根据驱动信号选择分支）。采用 **Diffusion Transformer** 架构。 | 通过 **跨模态条件混合**，模型学习到统一的运动生成空间，显著提升 **姿态一致性** 与 **细节真实性**。 | 人像视频生成（说话、歌唱、人与物体交互） | 将 **大模型规模化** 与 **多驱动兼容** 相结合，为真实感动画提供了“一站式”解决方案。 |
| **[64] AquaticCLIP** | 首个 **水下场景** 的对比语言‑图像预训练模型。使用 **200 万** 水下图‑文对（YouTube、Netflix、NatGeo）进行 **无标签** 对齐，构建 **prompt‑guided 视觉编码器** 与 **视觉引导语言编码器**。 | 1）**分层 Prompt‑guided Vision Encoder**：可学习地聚合 patch 特征；2）**Vision‑guided Language Encoder**：语言端接收视觉上下文。 | 零-shot **分割、分类、检测、计数** 均显著优于现有水下模型，且 **鲁棒性、可解释性** 均提升。 | 水下图像任务（分割/检测等） | 打通 **水域专属** 大模型的路径，展示了 **跨域数据收集 + 对齐** 的可行性。 |
| **[56] Robust‑LLaVA** | 直接采用 **大规模对抗预训练** 的视觉分类模型（非专门微调）作为视觉编码器，显著提升 **多模态大语言模型**（MLLM）的抗对抗能力与 jailbreak 抗性。 | 两点：① 对抗预训练的 **规模与多样性** 带来更强的鲁棒性；② **端到端** 语言层可自适应对齐鲁棒视觉特征。 | 在 **VQA、图像描述、jailbreak** 三类任务上分别提升 **2× / 1.5×** 的鲁棒分数，且 **干净性能** 基本不降。 | MLLM（LLaVA 系列） | 揭示 **“大模型 + 预训练对抗”** 可在不额外对抗微调的情况下显著提升安全性。 |
| **[50] Survey (LLM‑Vision Integration)** | 对 34 种 **视觉‑语言大模型**（VLLM）从 **单阶段调优、双阶段调优、直接适配** 三种训练范式进行系统性归类，重点评估 **参数效率** 与 **适配成本**。 | ① **架构回顾**（LLM、视觉编码器、模态融合器）；② **参数‑高效学习**（LoRA、Adapter、Prompt‑tuning）；③ **基准评测**（VQAv2、ImageNet‑R）。 | 对比实验显示 **Direct Adaptation** 在 **参数占用** 与 **推理速度** 上优势明显；提供 **实用指南** 给研发者。 | VLLM 研发与选型 | 为 **视觉‑语言融合的训练范式演进** 绘制清晰路线图，指明 **效率‑驱动** 将是下一代 VLLM 的主流。 |
| **[51] In‑context inductive biases** | 系统分析 **Vision‑Language Model（VLM）** 在 **形状 vs 颜色**、**形容词顺序** 等方面的 **归纳偏置**，并通过 **三类实验范式**（形状/颜色分类、属性排序、例子呈现）对比 GPT‑系列、o‑系列模型。
