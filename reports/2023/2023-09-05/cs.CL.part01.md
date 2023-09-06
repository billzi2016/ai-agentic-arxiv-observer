# 2023-09-05 · cs.CL · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑05 cs.CL（计算语言学）研究动态报告**  
（共 21 篇论文，全文基于摘要信息撰写，未进行任何推断或虚构）

---

## 一、报告概览

本日的 cs.CL 论文聚焦在 **大语言模型（LLM）能力评估与提升、对话系统、语音/噪声鲁棒性、情感与情绪分析、专用翻译以及模型高效训练** 等多个子方向。  
总体来看，**LLM 的推理、编程、医学问答以及多模态评测** 再次成为热点；与此同时，**通过结构化的 super‑net、轻量化框架以及噪声前端** 来降低部署成本的工作也得到大量关注。以下按照研究主题进行归类、共性总结并逐篇给出核心贡献。

---

## 二、热点主题与代表性工作

### 1. 大语言模型能力探索与系统化评估  

| 方向 | 代表论文 | 核心贡献 |
|------|----------|----------|
| **规划与推理能力** | 【1】On the Planning, Search, and Memorization Capabilities of Large Language Models | 系统评测 GPT‑4 在 **规划域抽取、图搜索路径规划、对抗性规划** 三大子任务的表现，明确其优势与局限，并提出 **面向特定领域的微调 + Chain‑of‑Thought（CoT）强化** 方法。 |
| | 【10】Making Large Language Models Better Reasoners with Alignment | 发现传统 CoT 微调存在 **Assessment Misalignment**（模型对低质量 CoT 仍打高分），提出 **Alignment Fine‑Tuning（AFT）**：①CoT 预训练 ②多样化 CoT 生成并标记正/负样本 ③**Constraint‑Alignment Loss** 同时保证正样本得分更高、负样本得分受限。四个推理基准均实现显著提升。 |
| **编程能力评估** | 【2】CodeApex: A Bilingual Programming Evaluation Benchmark for Large Language Models | 构建 **双语（中英）代码评测基准**，覆盖 **编程理解（多选题）·代码生成（C++ 完形）·代码纠错** 三项任务。实验 12 种 LLM，GPT‑4 在三任务分别达 **69%、54%、66%** 的准确率，仍显著落后于人类水平，突显提升空间。 |
| **提示工程（Prompt）提升特定任务** | 【5】Enhance Multi‑domain Sentiment Analysis of Review Texts through Prompting Strategies | 提出 **Role‑Playing（RP）Prompt**、**Chain‑of‑Thought（CoT）Prompt** 与其组合 **RP‑CoT**。在三大域（电商、电影、金融）情感分析数据集上，RP‑CoT 达到最高准确率，尤其对 **隐式情感** 的捕获有明显增益。 |
| **医学对话与知识增强** | 【6】An Automatic Evaluation Framework for Multi‑turn Medical Consultations Capabilities of Large Language Models | 设计 **多轮医学问诊基准**：从 USMLE 多项选择题转化为“询问‑诊断”对话，衡量模型是否会主动 **承认未知、主动追问、给出诊断**。加入专门的医学问诊训练集后，可显著降低 **hallucination** 并提升基准得分。 | 【15】Augmenting Black‑box LLMs with Medical Textbooks for Biomedical Question Answering | 构建 **LLM‑AMT** 系统，利用 **Query Augmenter、Hybrid Textbook Retriever、Knowledge Self‑Refiner、LLM Reader** 四个 plug‑and‑play 模块，将权威医学教材作为检索知识库。实验在三项医学 QA 任务上提升 **11.6%–16.6%**，在 GPT‑4‑Turbo 基础上甚至超越更大模型 **Med‑PaLM 2**。 |
| **通用多模态评测** | 【21】AGIBench: A Multi‑granularity, Multimodal, Human‑referenced, Auto‑scoring Benchmark for Large Language Models | 提出 **四元组 <能力分支, 知识, 难度, 模态>** 标注体系，覆盖 **文本+图像** 输入，提供 **5 级难度（基于人类平均准确率）** 与 **零样本自动评分**，并定义 **整体/最差/最佳/多数投票** 四类评价指标，适用于 LLM 的全方位能力测评。 |
| **行为测试在机器翻译** | 【20】Automating Behavioral Testing in Machine Translation | 将 LLM 用作 **测试用例生成器**：自动产生多样化源句并生成对应的期望译文集合，再通过匹配验证 MT 系统行为。实验显示，尽管整体通过率与传统 BLEU 相吻合，但可发现 **细粒度行为错误与潜在 Bug**，提供补充评估手段。 |

> **共性与趋势**  
> - **系统化评估**：从编程、规划、医学问诊到多模态能力，研究者倾向于构建 **可重复、可对标人类的基准**。  
> - **微调/对齐策略**：CoT、AFT、RP‑CoT 等方法被用于 **强化模型的推理或情感捕获**，并通过 **正负样本对齐** 或 **角色扮演** 来降低误判。  
> - **外部知识注入**：医学教材、检索库、字典等结构化资源被包装成插件，显著提升 **专业领域问答** 的准确性。  

---

### 2. 对话系统与策略学习  

| 论文 | 任务与创新点 |
|------|--------------|
| 【4】Bilevel Scheduled Sampling for Dialogue Generation | 传统 **Scheduled Sampling** 只依据 **词级质量** 进行阈值截取，忽视句子整体信息。本文提出 **双层（bilevel）调度**：在 **句子层‑词层** 双重评估后，用 **平滑映射函数** 将综合得分映射到采样概率，取代硬阈值。实验在 **DailyDialog** 与 **PersonaChat** 上显著降低曝光偏差，超越所有已有调度方法。 |
| 【16】Dialog Action‑Aware Transformer for Dialog Policy Learning | 通过 **Masked Last Action Task** 让预训练语言模型学习 **对话动作的上下文依赖**，得到 **Dialog Action‑Aware Transformer（DaTrans）**。随后在 **强化学习（RL）** 环境中进一步微调，使策略学习所需的交互次数大幅下降，模拟器与真人评估均显示 **更快收敛、对话质量提升**。 |
| 【17】Weigh Your Own Words: Improving Hate Speech Counter Narrative Generation via Attention Regularization | 针对 **对抗性文本生成**（反击仇恨言论）的过拟合问题，提出 **两种 Attention 正则化**（基于权重分布的约束），抑制模型对训练集特有词汇的依赖。实验表明在 **未见目标仇恨词** 场景下，生成的 **反讽叙事** 更具多样性与说服力，自动指标与人工评估均优于现有最优模型。 |

> **共性与趋势**  
> - **从词到句的全局视角**：Bilevel Scheduled Sampling 强调句子层面的质量；DaTrans 通过动作掩码提升对话策略的全局一致性。  
> - **对抗与安全生成**：针对仇恨言论的 Counter‑Narrative，采用 **Attention 正则化** 防止模型过度记忆训练语料，提升 **跨域泛化**。  

---

### 3. 语音/噪声鲁棒性与模型压缩  

| 论文 | 关键技术 |
|------|----------|
| 【3】TODM: Train Once Deploy Many Efficient Supernet‑Based RNN‑T Compression For On‑device ASR Models | 基于 **Supernet** 共享权重的 **RNN‑T**（Recurrent Neural Network Transducer）架构；提出 **自适应 Dropout、Alpha‑Divergence 知识蒸馏、ScaledAdam** 三大改进，使 **一次训练即可得到多种硬件适配子网**。在 LibriSpeech 上，TODM 超越手工调参模型 **WER 提升最高 3% 相对**，且训练成本仅等同单一模型。 |
| 【11】Bring the Noise: Introducing Noise Robustness to Pretrained Automatic Speech Recognition | 设计 **Cleancoder** 前端：从 **Conformer** 编码器抽取隐层激活，送入解码器生成 **去噪光谱**。在 **Noisy Speech Database (NSD)** 上预训练后，可作为 **预
