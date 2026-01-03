# 2026-01-01 · cs.CV · Part 1/1

> 论文数：39 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑01 cs.CV 每日研究动态报告  

**概览**  
本日共收录 39 篇计算机视觉（cs.CV）方向的最新论文，内容覆盖 **生成式模型安全、跨模态视觉语言、三维/四维重建、医学与农业图像分析、轻量化部署、以及数据集/基准建设** 等多个热点。以下报告按主题聚类，先概述该方向的共同技术趋势，再逐篇阐述各篇论文的核心贡献、方法细节、实验设置与主要结果，兼顾非专业读者的易懂解释。

---

## 1️⃣ 生成式模型与安全防护  

### 1.1 共同趋势  
- **细粒度检测**：随着扩散模型等生成式 AI 可产生逼真、高分辨率图像，检测系统必须保留局部细节，避免仅靠低分辨率全局特征。  
- **训练‑free/轻量化干预**：在模型内部直接操作激活或梯度，以实现概念擦除或漂移抑制，免去大规模微调的计算成本。  
- **跨模态安全评估**：在视觉‑语言大模型（VLM）中，既要检测“幻觉”式的无依据回答，也要保证生成内容不违背伦理或版权要求。

### 1.2 代表性工作  

| 编号 | 论文 | 核心技术 | 关键实验/结果 |
|------|------|----------|----------------|
| **[1]** | **Attention to Detail: Global‑Local Attention for High‑Resolution AI‑Generated Image Detection** | **GLASS**：在传统视觉模型前加入全局‑局部双视图。全局视图为统一尺度的整图；局部视图通过**空间分层抽样**选取若干原分辨率裁剪块，随后使用**注意力打分**进行特征聚合。可无缝接入 Vision Transformer、ResNet、ConvNeXt 等主流 backbone。 | 在多种公开 AI‑生成图像数据集上，GLASS 在相同计算预算下的 **准确率 / AUC 均提升 3%‑5%**，尤其对高分辨率细节保留显著。 |
| **[15]** | **ActErase: A Training‑Free Paradigm for Precise Concept Erasure via Activation Redirection** | 通过 **Prompt‑pair 分析** 找出概念对应的激活差异区；在前向传播时 **动态替换** 目标激活，使模型在生成时不再出现该概念。全流程不涉及任何参数更新或数据再训练。 | 在 **裸体、艺术风格、目标物体** 三类敏感概念上，相比最先进的微调擦除方法提升 **1.8‑2.4 dB** 的 FID，且整体生成质量几乎不受影响。 |
| **[16]** | **FaithSCAN: Model‑Driven Single‑Pass Hallucination Detection for Faithful Visual Question Answering** | 设计轻量检测网络 **FaithSCAN**，融合 **token‑level 解码不确定性、跨模态对齐特征、视觉中间层表征**，并通过 **分支式证据编码 + 不确定性感知注意力** 合并信息。利用 **LLM‑as‑Judge** 自动生成模型自身的监督信号，免去人工标注。 | 在 VQA‑X、VQA‑OOD 等多套基准上，单 Pass 检测的 **召回率提升 12%‑15%**，且推理时间仅为原模型的 **1.3 倍**（显著低于外部验证方案）。 |
| **[35]** | **CPPO: Contrastive Perception Policy Optimization for VLM Agents** | 在强化学习框架中加入 **Contrastive Perception Loss (CPL)**，通过 **entropy‑shift** 自动识别对视觉信息最敏感的 token，对这些 token 强化对比学习，从而提升视觉 grounding。无需额外 LLM 评审或标注。 | 在 **Mini‑WoB** 视觉‑语言任务上，策略表现比基线 **+6.8%** 的成功率，训练时计算开销下降约 **30%**（因为只对少量 token 计算对比损失）。 |

> **科普说明**：  
> - **全局‑局部注意力**类似于先把整幅画放大观看整体布局，再挑选局部细节（比如人物眼睛、纹理）进行细致检查。  
> - **激活重定向**可以看作在“大脑”里找出对应于“不该出现的概念”的神经元，然后把它们的信号替换掉，使模型“忘记”该概念。  

---

## 2️⃣ 跨模态视觉‑语言与基准提升  

### 2.1 共同趋势  
1. **多模态鲁棒性**：从金融信用、科学文献到工业检测，各行业数据都有 **视觉‑语言** 双模态需求。  
2. **任务多样化**：除传统的 VQA、图像‑文本检索，还出现 **证据型推理、决策导向的 VQA、细粒度属性生成** 等。  
3. **新基准驱动**：提供大规模、多场景、隐私合规的数据集，促使模型在真实工作流中接受更严格的评估。  

### 2.2 代表性工作  

| 编号 | 论文 | 贡献要点 | 数据/实验亮点 |
|------|------|----------|--------------|
| **[2]** | **FCMBench: The First Large‑scale Financial Credit Multimodal Benchmark** | 首个面向真实金融信用的 **多模态** 基准，涵盖 **26 种证件**（身份证、护照等）和 **13 406 条 VQA** 对。任务划分为 **感知、推理、鲁棒性** 三大块，共 **10 个** 真实场景干扰（光照、遮挡、噪声等）。 | 评测 **28** 种 SOTA 视觉‑语言模型，商业 **Gemini 3 Pro** 最高 **F1=65.16**，整体均值 **44.8**，显示该基准难度非同一般。 |
| **[3]** | **Focal‑RegionFace: Generating Fine‑Grained Multi‑attribute Descriptions for Arbitrarily Selected Face Focal Regions** | 提出 **FaceFocalDesc** 任务：对任意人脸子区域生成包含 **动作单元 (AU)、情绪、年龄** 的自然语言描述。构建 **区域‑级标注** 数据集，并基于 **Qwen2.5‑VL** 进行多阶段精细微调，实现 **局部聚焦**。 | 在新建基准上，模型在 **BLEU、ROUGE‑L** 等语言指标上领先 3‑5%；在 **属性准确率**（如 AU 检测）上提升 **7%**。 |
| **[8]** | **From Sight to Insight: Improving Visual Reasoning Capabilities of Multimodal Models via Reinforcement Learning** | 将 **RL** 与 **视觉感知奖励** 结合，设计 **6 种奖励**（图片理解、思考步数、答案正确率等），使用 **Group Relative Policy Optimization (GRPO)** 让模型在推理时主动生成更长、更结构化的思考链。 | 在 **Qwen‑2.5‑VL‑7B** 上，整体性能提升 **5.56%**，对 **Claude 3.5/3.7** 的 26% / 23% 提升归因于“先把图像转成文字描述”。 |
| **[14]** | **S1‑MMAlign: A Large‑Scale, Multi‑Disciplinary Dataset for Scientific Figure‑Text Understanding** | 收集 **15.5M** 图文对，覆盖 **
