# 2024-07-02 · cs.CL · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑07‑02 cs.CL 日度研究动态报告  

**总览**  
本日共收录 80 篇 arXiv 预印本文献，涵盖了 **视觉‑语言模型 (VLM)、大语言模型 (LLM) 评估与对齐、模型压缩与高效推理、跨模态/任务专用应用、数据集与基准建设、以及提示/指令微调** 等六大热点。以下按照主题组织，先给出整体趋势概述，再分别解读每一类中具代表性的工作，最后指出值得关注的趋势与潜在研究空白。

---

## 1. 视觉‑语言模型 & 多模态理解  

| 编号 | 论文题目 | 关键贡献 / 方法 | 任务 / 场景 | 实验亮点 |
|------|----------|----------------|------------|----------|
| **[1] VSP** | *Assessing the dual challenges of perception and reasoning in spatial planning tasks for VLMs* | 首次提出 **VSP** 基准，将视觉空间规划拆解为 **感知子任务** 与 **推理子任务**，并提供细粒度分析脚本。 | 评估 VLM 在“在图像中理解对象布局并生成行动计划” 的能力 | 公开  GitHub，实验显示开源与商业 VLM 在简单空间规划上均表现不佳，感知失误与推理瓶颈并存。 |
| **[23] M‑DRUM** | *Fake News Detection and Manipulation Reasoning via Large Vision‑Language Models* | 构建 **HFFN** 多媒体假新闻基准（包含四个真实领域），提出 **两阶段训练**：①跨模态特征融合（Cross‑Attention），②基于 LVLM（如 GPT‑4、LLaVA）的**事实推理**层。 | 假新闻二分类 + **操纵推理**（解释改动背后原因） | 在所有基线（包括 SOTA LVLM）上取得显著优势，证实 LVLM 可兼顾检测与可解释推理。 |
| **[27] BiasDora** | *Exploring Hidden Biased Associations in Vision‑Language Models* | 系统化挖掘 VLM 隐式偏见，覆盖 **9 维度**（性别、种族、年龄等），提供 **Dora** 数据集并量化偏见强度、毒性、极端性。 | 评估 VLM 的社会偏见 | 揭示了许多未被传统方法捕获的细粒度偏见，为后续去偏提供标注资源。 |
| **[50] 多语言偏差** | *Why do LLaVA Vision‑Language Models Reply to Images in English?* | 发现 LLaVA 系列 VLM 在图像输入下更倾向 **英文回复**，通过 **语言模型后端** 与 **内部注意力** 机制分析定位根因；实验表明换用 **双语语言模型** 能显著缓解该现象。 | 多语言 VLM 的语言一致性 | 为构建真正多语言 VLM 指明了模型结构改进方向（语言 backbone 与视觉特征对齐）。 |
| **[55] Pelican** | *Correcting Hallucination in Vision‑LLMs via Claim Decomposition and Program of Thought Verification* | **声称分解 + 程序化思考**（PoT）框架：①将视觉输出拆成子声称 → 生成对应 Python 检索/工具代码 → **一致性/置信度** 评估 → 纠正整体输出。 | 减少 LVLM 幻觉率 | 在 MMHal‑Bench 上平均降低 8%‑32% 幻觉，且可与已有校正方法叠加。 |
| **[55] (续) ** | 通过 **中间变量** 与 **共享计算图** 示意，显著提升子声称的可追溯性与纠错效率。 |
| **[40] BrainGPT** | *Towards a Holistic Framework for Multimodal Large Language Models in Three‑dimensional Brain CT Report Generation* | 收集 **18 885 条 3D‑CT + 报告** 数据，进行 **Clinical Visual Instruction Tuning (CVIT)**，并提出 **FORTE** 评价指标（兼顾特征、解剖标记、诊断要点）。 | 3D 脑 CT 报告自动生成 | BLEU‑4=20.38、FORTE‑F1=0.71，Turing 测试 74% 与医生报告难以区分。 |
| **[41] RIO** | *Robust Zero‑Shot Text‑to‑Speech Synthesis with Reverse Inference Optimization* | **逆向推断**：生成语音后使用同模型再次 **以该语音为 Prompt** 生成文本，依据生成一致性挑选 RLHF 样本；免去人工奖励模型。 | 零样本 TTS 稳健性提升 | MOS、WER、Speaker Similarity 全面提升，坏输出率≈0%。 |

**趋势解读**  
1. **从检测向推理迁移**：如 M‑DRUM、Pelican 已不满足“是否为假新闻/幻觉” 的二元判断，而是尝试 **解释因果**（操纵推理、声称验证）。  
2. **细粒度偏见与多语言兼容**：BiasDora 与 LLaVA 多语言偏差研究表明 **视觉‑语言模型的语言/文化跨模态一致性** 正成为评估新标尺。  
3. **高维医学影像**：BrainGPT 的 3D‑CT 报告生成显示，**大规模多模态指令微调 + 专业评估（FORTE）** 已开始进入医学实际应用。  

---

## 2. 大语言模型评估、对齐与安全  

| 编号 | 论文题目 | 核心创新 | 评估/对齐对象 | 关键实验 |
|------|----------|----------|----------------|----------|
| **[2] Separability** | *Compare without Despair: Reliable Preference Evaluation with Generation Separability* | 引入 **separability** 量化实例在 **配对偏好评估** 中的可区分度；并将其与 **ELO** 排名结合。 | 人类/自动评估者对 LLM 生成文本的偏好 | 高 separability 实例显著提升评价一致性；提供基准选择新视角。 |
| **[18] Choices‑Only** | *Is Your LLM Knowledgeable or a Choices‑Only Cheater?* | 采用 **图挖掘** 自动生成 **对比集**（820 题）检验 LLM 是否仅凭选项做答；证明大多数 LLM 不依赖此捷径。 | 多选题 (UnifiedQA) | 12 种模型在全题/对比集上表现相近，否定“仅靠选项”解释。 |
| **[20] In‑Context Learning Failure** | *Why does in‑context learning fail sometimes?* | 构造 **高难度/新颖科学问答** 基准，比较 **贴近主题** 与 **不相关** 上下文的影响；发现 **高相关度上下文** 反而对 **开放式** 高难度问题帮助有限。 | 开放式 & 关闭式问答 | 暴露了检索增强生成 (RAG) 中 **上下文选择** 的核心难点。 |
| **[21] Contact Hypothesis** | *Breaking Bias, Building Bridges* | 将 **社会接触假说** 迁移至 LLM，通过 **108 k** Prompt 实验测量 **三类模型**（LLaMA‑2、Tulu、NousHermes）在 13 维偏见上的表现；提出 **Social Contact Debiasing (SCD)** 只需 **1 epoch** 即可削减 40% 偏见。 | 社会偏见 | SCD 通过 **无偏回答微调** 显著降低偏见。 |
| **[22] Prompt Stability Score** | *Prompt Stability Scoring for Text Annotation with LLMs* | 将 **Coder‑Reliability** 思路移植至 Prompt，定义 **PSS**；提供 **Python 包 promptstability**，在 6 数据集、12 任务上验证可诊断低稳定性 Prompt。 | 文本标注任务 | 可量化 Prompt 变动对输出一致性的影响，给出实用最佳实践。 |
| **[25] Fine‑Grained Self‑Consistency (FSC)** | *Integrate the Essence and Eliminate the Dross* | 在 **多样本自洽** 基础上进行 **段级共识抽取** 与 **样本过滤 / 合并**，显著提升自由文本、代码生成、数学推理等任务（GPT‑3.5‑turbo, GPT‑4）。 | 开放式生成 & 推理 | 相比 UCS/USC，FSC 在多任务上提升 1‑3% 绝对分数，同时降低 token 花费。 |
| **[37] Generative Monoculture** | *Generative Monoculture in Large Language Models* | 揭示 LLM 在 **输出多样性** 上出现 “单一化”——如只生成正面书评；分析 **对齐过程** 对多样性抑制的根因。 | 书评生成、代码生成 | 传统采样、提示策略不足以缓解，需要在 **对齐阶段保留多样性**。 |
| **[60] Predict‑vs‑Act Trade‑off** | *Predicting vs. Acting: A Trade‑off Between World Modeling & Agent Modeling* | 通过实验表明 **RLHF 对齐** 会降低 **世界模型（next‑token 预测）** 能力，模型倾向于 **锚点生成**；提出 “蓝图” 解释。 | RLHF 对齐模型 | 阐明 RLHF 与 **生成多样性** 的根本冲突。 |
| **[68] Multilingual RLHF** | *RLHF Can Speak Many Languages* | 构建 **23 语言** 的大规模 **多语言偏好数据集**，实现 **跨语言偏好对齐**；新模型在 19 种 LLM 上 **胜率 54‑70%** 超越 SOTA。 | 多语言对齐 | 显示 **跨语言迁移** 与 **数据规模** 同样重要。 |
| **[72] Contextual Non‑Compliance** | *The Art of Saying No* | 给出 **非顺从（Non‑compliance）** 完整分类（不完整、不可支持、模糊等），并提供 **1000 条评测**；实验显示 GPT‑4 在 30% 场景下错误 “同意”。 | 对话式 LLM 安全性 | 参数高效适配（LoRA）可在不牺牲能力的前提下提升非顺从表现。 |
| **[75] AurA** | *Whispering Experts: Neural Interventions for Toxicity Mitigation* | 基于 **AUROC** 评估每个 neuron 对毒性的辨别能力，以 **比例削减** 激活；无需额外超参数。 | 毒性抑制 | 在 1.5‑40B 参数模型上实现最高 **2.2×** 毒性下降，困惑度仅小幅上升。 |
| **[79] GradSim for Knowledge Editing** | *Why Does New Knowledge Create Messy Ripple Effects in LLMs?* | 引入 **GradSim**（梯度相似度）量化知识编辑后 **涟漪效应**；实验表明 **低 GradSim** 对应编辑失败（否定、跨语言）。 | 知识编辑 & Ripple | 为编辑方法提供可解释诊断指标。 |

**趋势解读**  
- **评估方法细化**：从 **整体偏好**（Separability）到 **Prompt 稳定性**（PSS）再到 **细粒度共识**（FSC），评估正在从粗粒度向细粒度、可解释性方向演进。  
- **安全与公平并重**：Social Contact Debiasing、Non‑Compliance、Toxicity Intervention（AurA）等工作表明 **对齐** 与 **安全/公平** 已成为不可分割的研究主线。  
- **多语言与跨文化**：两篇工作（Multilingual RLHF、Contact Hypothesis）展示 **语言多样性** 正成为对齐评估与数据构建的热点。  
- **对齐 vs 多样性冲突**：Generative Monoculture 与 Predict‑vs‑Act 研究提醒，**对齐过程** 可能牺牲 **输出多样性**，未来需要 **多目标对齐**（保留多样性+安全性）。

---

## 3. 模型压缩、稀疏/高效推理与部署  

| 编号 | 论文 | 方法亮点 | 目标场景 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[3] KD Survey** | *Survey on Knowledge Distillation for LLMs* | 对 **白盒/黑盒 KD** 进行系统梳理，提出 **评估任务三维**（方法、评估、应用）。 | LLM 压缩 | 为后续 KD 研究提供完整路线图。 |
| **[7] ESFT** | *Expert‑Specialized Fine‑Tuning for Sparse Architectural LLMs* | 只微调 **最相关的 MoE Expert**（冻结其余），利用 **任务路由集中度**；在多任务上匹配或超越全参数微调。 | Mixture‑of‑Experts (MoE) | 代码已公开，显著提升微调效率。 |
| **[14] S2D** | *Sorted Speculative Decoding for More Efficient Deployment of Nested LLMs* | 在 **多目标草稿模型** 场景下，提出 **排序草稿选择** 与 **批量验证**，在 Vicuna‑7B/13B、LLaMA‑Chat‑70B 上提升推理吞吐。 | 部署多模型服务 | 超过 2× 速度提升，保持生成质量。 |
| **[49] ADORE** | *Efficient Sparse Attention needs Adaptive Token Release* | 通过 **轻量控制器** 动态保留 top‑K 注意力／**重建被丢弃 token**，实现 **221.8%** 吞吐提升。 | 长文本生成 | 与全注意力几乎持平，显著加速。 |
| **[65] Neurocache** | *Efficient Vector Retrieval for Long‑range Language Modeling* | 使用 **压缩状态的向量缓存** 并在每个 token 上做一次 **k‑NN 检索**，支持 **Llama2‑7
