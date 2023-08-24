# 2023-08-23 · cs.CL · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑08‑23 cs.CL 日报（共 21 篇）**  
*报告人：arXiv 学术舆情分析师*  

---

## 一、热点方向概览

| 序号 | 方向 | 代表性论文（篇号） |
|------|------|-------------------|
| 1 | **多语言/低资源语言模型与跨语言适配** | ① Cabrita（葡萄牙语） ④ SPhilBERTa（古典拉丁/希腊） ⑩ MPM / VisCPM（非英语多模态） |
| 2 | **Prompt / Instruction 设计与自动化** | ② 表格序列化模块 ⑦ 长度受控生成 ⑨ PREFER（Prompt Ensemble） ⑧ Self‑guided Data Selection ⑭ Instruction Position ⑱ Diffusion‑based LLM ⑱ ⑱ |
| 3 | **参数高效微调（PEFT）与知识注入** | ⑪ IncreLoRA ⑥ PL‑Knowledge（中文生医实体规范化） ⑫ Offline Human‑Feedback 对齐 |
| 4 | **检索、重排与多候选上下文建模** | ⑤ Coarse‑to‑Fine Retriever  |
| 5 | **对模型输出可信度、可解释性、评估方法** | ⑯ Longest Supported Subsequence（LSS） ⑮ 罗马尼亚语语义演变检测 |
| 6 | **知识库问答（KBQA）少样本/零样本方法** | ⑬ FlexKBQA |
| 7 | **对话系统与知识驱动开放域聊天** | ③ Topical‑Chat |
| 8 | **新模型范式与跨模态/游戏能力探索** | ⑰ Diffusion‑Language‑Model ⑳ Poker‑能力分析 ⑩ 多语言跨模态零-shot |
| 9 | **模型集成与资源效率** | ⑲ Deep‑Ensemble BERT ⑩ Prompt2Model（部署专用模型） |

> **趋势解读**  
> - **成本与资源**仍是推动低资源语言、参数高效微调的核心驱动力；多数工作提供“低成本”或“少样本”方案。  
> - **Prompt 与指令**从人工编写走向 **自动化生成、强化学习优化、位置调度**，形成完整的闭环。  
> - **跨语言/跨模态**正从“英 文‑中心”向 **多语言、古典语言、医学语言** 扩散，且 **零‑shot迁移** 成为实用突破口。  
> - **评估指标**从单一的BLEU/Accuracy 向 **faithfulness、semantic change、hallucination 防御** 多维度演进。  

下面详细展开每个方向的共性洞见，并逐篇阐述核心贡献、技术细节、实验场景及创新点。

---

## 二、方向 1 – 多语言/低资源语言模型与跨语言适配  

### 1.1 共性洞见
- **成本瓶颈**：直接从头训练大模型费用高（数百万美元），因此**继续预训练/微调**成主流路径。  
- **Tokenizer 优化**：针对目标语言重新学习词表，可显著降低 token 数，从而节约算力与推理费用。  
- **跨语言语义对齐**：采用 **trilingual** 或 **多语言** 预训练，让模型在不同语言之间共享语义空间。  

### 1.2 具体论文

| 编号 | 题目 | 方法亮点 | 训练/评估对象 | 关键结果 |
|------|------|----------|----------------|----------|
| **①** | **Cabrita: closing the gap for foreign languages** | - 在 **OpenLLaMA 3B** 基础上，使用全葡萄牙语 **连续预训练**。<br>- 重新训练 **Tokenizer**，显著压缩文本所需 token 数。<br>- 方案可适配任意 **Transformer‑like** 架构。 | 目标语言：葡萄牙语；任务：few‑shot 推理（包括常规问答、文本分类等）。 | 3B 模型在 few‑shot 上的表现接近 7B 英文模型，且 token 使用量大幅下降，成本仅为全模型从头训练的 **约 10‑15%**。 |
| **④** | **Graecia capta ferum victorem cepit. Detecting Latin Allusions to Ancient Greek Literature** | - 开发 **SPhilBERTa**：基于 **Sentence‑RoBERTa** 的 **三语（古希腊、拉丁、英文）** 结构。<br>- 通过 **自动翻译英文本至古希腊** 生成跨语言平行数据，克服古文数据稀缺。 | 语料：古希腊、拉丁原文 + 英文翻译；任务：跨语言句子相似度、古文典故定位。 | 在案例研究中成功检测到多处未被人工标注的典故对应关系；模型和资源已 **开源**（GitHub 链接）。 |
| **⑩** | **Large Multilingual Models Pivot Zero-Shot Multimodal Learning across Languages** | - 提出 **MPM（Multilingual Pivot Model）**：利用 **强大的多语言 LLM** 作为语言桥梁，使 **仅用英文图文对** 预训练的多模态模型能够 **零‑shot迁移** 至其他语言。<br>- 实验聚焦 **中文**，构建 **VisCPM**（图文生成）。 | 预训练：英文 image‑text 对； 微调：中文图文生成任务（image‑to‑text、text‑to‑image）。 | VisCPM 在中文生成基准上 **超过** 所有已公开的中文多模态模型；证明 **多语言 LLM** 可作为 **跨语言 Zero‑Shot** 的“枢纽”。 |

### 1.3 未来关注点
- **更高效的跨语言 Tokenizer 学习方法**（如子词共享、分层词表）。  
- **跨模态/跨语言联合预训练**的统一框架，尤其在 **低资源语言**（如非洲语言、古典语言）中的可扩展性。  

---

## 三、方向 2 – Prompt / Instruction 设计、自动化与强化学习  

### 2.1 共性洞见
- **Prompt 仍为提升 LLM 能力的关键入口**，但手工编写成本高且不稳定； **自动生成、反馈迭代、RL 调优** 成为新趋势。  
- **任务指令位置** 影响模型对 instruction 的记忆，尤其在 **长输入** 场景下。  
- **结构化数据（表格）**需要序列化；专门的 **序列化模块** 与 **错误校正** 能提升表格问答表现。  

### 2.2 具体论文

| 编号 | 题目 | 方法核心 | 关键创新点 | 实验/结果 |
|------|------|----------|------------|-----------|
| **②** | **Bridging the Gap: Deciphering Tabular Data Using Large Language Model** | - 设计 **表格序列化模块**：把表格结构/内容转化为 LLM 可接受的线性文本。<br>- 引入 **纠错机制** 修正 LLM 对表格的误解。 | 首次将 **大型语言模型**（如 ChatGPT）用于 **表格问答**，并在特定数据集上 **超越 SOTA 1.2%**。 | 与最先进方法相比整体下降 11.7%（仍具有潜力），但在 **特定表格子集** 中取得领先。 |
| **⑦** | **Prompt-Based Length Controlled Generation with Reinforcement Learning** | - 使用 **RL**（奖励来自可训练或规则式模型）来 **精细控制生成长度**。<br>- 引入 **标准 Prompt 提取器**，自动抽取用户的长度指令。 | 将 **RL** 与 **Prompt** 结合，实现 **高精度** 的长度控制；显著降低 **LLM 推理时间**（因生成更短）。 | 在 **CNNDM、NYT** 摘要任务上，长度误差下降 > 30%；对未见模板仍具 **强鲁棒性**。 |
| **⑧** | **From Quantity to Quality: Boosting LLM Performance with Self‑Guided Data Selection for Instruction Tuning** | - 提出 **Instruction‑Following Difficulty (IFD)** 评估指标，用以衡量指令难度与模型生成差距。<br>- 基于 IFD **自行挑选** 约 **10%** 的“好样本”进行微调。 | 通过 **自监督挑样** 大幅降低标注成本；证实 **少量高质量数据** 能超过全量低质数据。 | 在 **Alpaca、WizardLM** 数据上，使用 10% 数据即可 **提升** 微调后模型的各项指标（BLEU、ROUGE 等）。 |
| **⑨** | **PREFER: Prompt Ensemble Learning via Feedback‑Reflect‑Refine** | - **三阶段闭环**：Feedback（发现弱点） → Reflect（思考改进） → Refine（生成新 Prompt）。<br>- 引入 **Prompt Bagging**（正向+逆向思考）取代传统多数投票。 | 完全 **自动化** 的 **Prompt Ensemble**，无需预置 Prompt 集合，可针对每个 **弱学习器** 动态生成。 | 在多种任务（文本分类、抽取、生成）上均达 **SOTA**，提升幅度在 **3‑12%** 之间。 |
| **⑭** | **Instruction Position Matters in Sequence Generation with Large Language Models** | - 把 **任务指令** 移至 **输入句子后**，利用自注意力的局部性提升指令记忆。 | 简单的 **位置调换** 即可显著提高 **长输入** 场景下的 **指令遵循** 能力。 | 在 **1B/7B/13B** 模型上，zero‑shot 翻译提升最高 **9.7 BLEU**；摘要任务同样出现 **显著增益**。 |
| **⑱** | **Diffusion Language Models Can Perform Many Tasks with Scaling and Instruction‑Finetuning** | - 将 **扩散模型**（本质为 **mask‑based**）规模化，随后 **diffusive adaptation** 转化为 **语言生成**。<br>- 通过 **Instruction‑Finetuning** 获得 **zero‑shot/ few‑shot** 能力。 | 首次系统性证明 **扩散‑LLM** 在 **通用语言任务** 上可与 **自回归** 模型竞争；探索 **推理框架** 的新方向。 | 随模型规模、数据量增长，任务成绩单调提升；在 **推理/推理** 任务上表现接近 **GPT‑3** 大小模型的水平。 |
| **⑳** | **Are ChatGPT and GPT‑4 Good Poker Players? -- A Pre‑Flop Analysis** | - 通过 **提示工程** 让 ChatGPT、GPT‑4 进行 **扑克牌前注** 决策。<br>- 分析 **Prompt 设计、模型参数** 对策略的影响。 | 揭示 LLM 在 **不确定决策** 场景下的 **行为特征**（ChatGPT 保守、GPT‑4 激进），并指出 **非 GTO** 的局限。 | 定量实验显示两者均未达 **Game Theory Optimal**，但 GPT‑4 在盈利期望上略优。 |

### 2.3 未来关注点
- **Prompt‑to‑Model 转化**（如 Prompt2Model）将逐步实现 **从交互式 Prompt** 到 **可部署轻量模型** 的闭环。  
- **RL‑驱动的 Prompt 优化** 可能与 **知识注入** 结合，形成 **自适应指令生成** 的新范式。  
- **指令位置** 与 **上下文窗口** 交互的理论分析仍待深入，以指导超长文本任务的 Prompt 设计。

---

## 四、方向 3 – 参数高效微调（PEFT）与知识注入  

### 3.1 共性洞见
- **模型规模膨胀** 使全参数微调成本飙升；**LoRA** 系列是主流 PEFT 方法。  
- 传统 **LoRA** 采用 **统一低秩**，忽略模块重要性；**IncreLoRA** 与 **知识注入 Prompt** 通过 **重要度自适应** 或 **外部知识融合** 来提升 **效能/性能比**。  

### 3.2 具体论文

| 编号 | 题目 | 方法概述 | 创新点 | 实验发现 |
|------|------|----------|--------|----------|
| **⑪** | **IncreLoRA: Incremental Parameter Allocation Method for Parameter‑Efficient Fine‑tuning** | - 在训练过程中 **增量分配** LoRA 参数，根据 **模块重要度分数** 动态添加新矩阵。<br>- 采用 **缓存策略学习**，防止显存溢出。 | 与 **剪枝** 不同，**不受初始参数规模限制**，每个模块的 **秩上限** 随训练进展提升。 | 在 **GLUE** 基准的 **低资源** 设置下，相比传统 LoRA **提升 2‑5%**，并显著降低存储需求。 |
| **⑥** | **Knowledge‑injected Prompt Learning for Chinese Biomedical Entity Normalization** | - 五阶段流水线：**候选匹配 → 知识抽取 → 编码 → 注入 → 预测**。<br>- 通过 **知识注入模板** 把医学知识图谱信息显式写入 Prompt。 | 首次在 **中文生医实体规范化** 场景下将 **外部知识** 与 **Prompt Learning** 深度融合，专为 **few‑shot** 设计。 | 在 **few‑shot** 场景下 **+12.96%** 准确率提升；在全量数据上亦略超基线 **+0.94%**。 |
| **⑫** | **Aligning Language Models with Offline Learning from Human Feedback** | - 探索 **离线对齐**（FA、RWR、Conditional Alignment）取代 **PPO** 在线 RL。<br>- 使用 **类似监督微调的损失**，实现更稳定训练。 | 通过 **离线数据过滤 + 加权回归**，显著降低 **计算成本（≈ 9%）**，且 **稳定性** 优于 PPO。 | 在 **OpenAI ChatGPT** 风格的对齐任务上，**Conditional Alignment** 与 PPO **相当**，但训练更快、更易复现。 |

### 3.3 未来关注点
- **自适应 PEFT**（增量、重要度驱动）有望成为 **
