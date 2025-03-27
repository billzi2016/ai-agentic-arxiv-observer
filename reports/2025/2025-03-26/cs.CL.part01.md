# 2025-03-26 · cs.CL · Part 1/1

> 论文数：50 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑26 cs.CL 日研动态报告**  
（共 50 篇论文，按研究主题聚类，详细梳理每篇的核心贡献、方法要点、实验设置与主要结果）

---

## 一、热点主题概览

| 主题 | 关键趋势 | 代表性工作 |
|------|----------|------------|
| **多模态/跨模态大模型** | - 流式、多模态输入‑输出统一框架<br>- 位置嵌入与时序同步的新方案<br>- 端到端训练降低跨模态误差 | Qwen2.5‑Omni、Dolphin、ScreenLLM、MCTS‑RAG、CSS‑GR、ENCORE、GRPO、MirrorAPI、UniEDU、GatedxLSTM、SARGes |
| **参数高效微调 & 少样本学习** | - 原型网络 + LoRA 的混合微调提升极端不平衡数据表现<br>- 对抗式策略学习 Prompt（GAPO）<br>- 模型合并实现 “长思‑短答” 高效推理<br>- 并行解码树形注意力提升推理速度 | ProtoBERT‑LoRA、GAPO、Long‑to‑Short Model Merging、Parallel Decoding |
| **LLM 安全、对齐 & 攻击** | - 通过迭代 Prompt、对抗生成提升 jailbreak 成功率<br>- 基于熵的多头 reward 组合降低高熵规则干扰<br>- 轻量化多目标 RL (GRPO) 优化安全‑帮助性等多维度 | SUDO、Iterative Prompting、ENCORE、GRPO |
| **医学/生物信息抽取与临床支持** | - 大规模医学实体链接、药物安全自动标注、情感/抑郁检测的多模态融合<br>- 低资源语言（罗马尼亚、东亚方言）数据集构建与评估<br>- 基于 LLM 的自动临床抽取已接近人工水平 | PVLens、Explainable ICD Coding、QuestMF、E3C‑3.0、Medical Procedure Matching (Romanian)、PE Registry Abstraction、Clean & Clear、Patients Speak |
| **跨语言公平性 & 社会层面评估** | - 多语言情感/性别指代防护（mis‑gendering）<br>- 兼容中英双语的心理特征测评工具（CSI）<br>- 对韩语依存句法加入形态学特征提升解析准确率 | Mis‑gendering Guardrails、CSI、UniDive (Korean)、Mobile‑MMLU |
| **数据/基准资源 & 评估方法** | - 开放式大规模多模态医学图文数据 (Biomedica)<br>- 面向移动端的 LLM 基准 (Mobile‑MMLU)<br>- 结构化情感、手稿影响预测等任务的全新数据集 | Biomedica、Mobile‑MMLU、Comprehensive Manuscript Assessment、Named Entity Recognition in Context |
| **语言学、句法与认知科学** | - 原型网络对低资源医学文献分类的成功案例<br>- 对 LLM 产生人类行为的模拟精度评估（购物行为）<br>- 语义偏好来源的直接／间接证据分析 | ProtoBERT‑LoRA、Can LLM Agents Simulate Multi‑Turn Human Behavior、Both Direct and Indirect Evidence Contribute… |
| **生成式内容质量检测** | - 通过解码概率归一化失真 (TempTest) 检测机器生成文本<br>- RPG 生成文本的口语/书面特征对比分析 | TempTest、Collaborative Storytelling and LLM |

---

## 二、主题细分与代表性工作详解

### 1. 多模态/跨模态大模型

| 编号 | 论文 | 核心贡献 | 方法亮点 | 数据/实验 | 主要结果 |
|------|------|----------|----------|-----------|----------|
| **6** | **Qwen2.5‑Omni Technical Report** | 首个端到端流式多模态模型，兼容文本、图像、音频、视频，且能同步生成文字与自然语音。 | - 音视频块式（block‑wise）编码，实现流式输入；<br>- **TMRoPE**（Time‑aligned Multimodal RoPE）对齐音视频时间戳；<br>- **Thinker‑Talker**：Thinker 为 LLM 文本生成，Talker 为双轨自回归音频解码；<br>- 滑动窗口 DiT 限制音频解码感受野，降低首包延迟。 | 在 **Omni‑Bench**、**MMLU**、**GSM8K** 等多模态基准上评测，比较对象包括同尺寸 **Qwen2.5‑VL** 与 **Qwen2‑Audio**。 | 在所有基准上与同规模 Qwen2.5‑VL 持平，且在 **Omni‑Bench** 达到 SOTA；流式 Talker 在鲁棒性与自然度上优于多数流式/非流式模型。 |
| **5** | **Dolphin: A Large‑Scale Automatic Speech Recognition Model for Eastern Languages** | 将 **Whisper** 架构扩展至 40 种东亚/南亚/中东语言及 22 种中文方言，填补低资源语言 ASR 的空白。 | - 融合自研专属语料 + 开源数据进行大规模持续训练；<br>- 采用层次式语言‑方言适配器，提升方言辨识度。 | 在公开的内部评测集及数个语言的公开 benchmark（如 **CommonVoice**、**MLS**）上对比最新开源模型。 | 在 40 语言中相较于现有最强开源模型平均 WER 提升约 12%，中文方言 WER 降低至 6% 以下。模型、代码全部开源。 |
| **39** | **ScreenLLM: Stateful Screen Schema for Efficient Action Understanding and Prediction** | 提出 **stateful screen schema**，一种高效的 GUI 交互表征，捕获用户动作的时序与意图；在此基础上构建 **ScreenLLM**（多模态 LLM），实现精准 UI 行为预测。 | - 将 GUI 屏幕抽象为层次化状态图；<br>- 融合视觉（截图）与文本（指令）进行跨模态编码；<br>- 采用 Transformer‑style 交叉注意力预测下一步操作。 | 在公开的 **WebArena**、公司内部 1M+ GUI 交互日志以及真实桌面环境实验中评测。 | 与基线 **AppAgent**、**GIT** 比较，Top‑1 动作准确率提升 8%~15%，且推理延迟降低 30%。 |
| **29** | **MCTS‑RAG: Enhancing Retrieval‑Augmented Generation with Monte Carlo Tree Search** | 将 **Monte Carlo Tree Search** 与 **RAG** 融合，为小模型提供主动检索‑推理循环，显著提升知识密集任务的事实准确性。 | - 在每一次生成步骤中，用 MCTS 决策是否检索、检索哪些文档；<br>- 采用**置信度‑导向的树扩展**，在搜索树中动态加入外部证据。 | 在 **ComplexWebQA**, **GPQA**, **FoolMeTwice** 三大知识密集数据集上，与 **GPT‑4o**、**RAG‑Fusion**、**CoT‑RAG** 对比。 | 小模型（2.7B）在 GPQA 上的正确率从 41% 提升至 68%，接近 70B LLM 的水平；整体得分超过所有已公开的 RAG 方法。 |
| **41** | **Cross‑Modal State‑Space Graph Reasoning (CSS‑GR)** | 引入 **state‑space + 图‑消息传递** 的跨模态摘要框架，兼顾全局时序建模与跨模态关联。 | - 使用 **SSM**（State‑Space Model）处理长序列的高效建模；<br>- 构造 **跨模态图**（节点=文本/视觉片段），基于图卷积进行信息聚合；<br>- 端到端可训练，显式可视化跨模态边权。 | 在 **How2**、**TVSum**、**AVS‑Bench** 等多模态摘要基准上评测。 | 与纯 Transformer 基线相比，ROUGE‑L 提升 3.2%~5.1%，且显存占用下降约 35%。 |
| **34** | **GatedxLSTM: A Multimodal Affective Computing Approach for Emotion Recognition in Conversations** | 首个显式捕捉 **说话者‑听众 双向** 语音‑文本交互并解释情绪转变的模型。 | - 融合 **CLAP**（Contrastive Language‑Audio Pretraining）对齐声‑文；<br>- **门控机制**挑选对情绪转变影响最大的 utterance；<br>- **Dialogical Emotion Decoder (DED)** 通过图网络捕捉对话上下文。 | 在 **IEMOCAP** 四分类情绪任务上，与 **MELD‑BERT**, **MM‑FER**, **EmoBERT** 对比。 | 获得 **72.3%** 的整体准确率，刷新公开代码实现的 SOTA（71.1%），并提供每轮情绪贡献可视化。 |
| **24** | **UniEDU: A Unified Language and Vision Assistant for Education Applications** | 将教育领域的 **知识推荐、知识追踪、时长预测、答案预测** 融为单一模型，兼顾多任务性能与部署效率。 | - 多任务共享的 **双流 Transformer**（语言 + 视觉）+ **Adapter**；<br>- 通过 **任务标签嵌入** 实现零样本任务切换；<br>- 采用 **稀疏激活** 与 **低位量化** 达到约 300% 推理加速。 | 在 K‑12 教育平台的真实交互日志（数十万条）上综合评估四项任务。 | 与独立微调的四个基线模型相比，整体 **Macro‑F1** 下降不到 1% 的代价下，实现 **3×** 推理速度提升。 |
| **15** | **StableToolBench‑MirrorAPI: Modeling Tool Environments as Mirrors of 7,000+ Real‑World APIs** | 通过 **镜像 API** 的方式，让 LLM 在训练阶段直接模拟真实 API 响应，极大提升工具学习的稳定性与可扩展性。 | - 收集 7,000+ API 的请求‑响应对，构建 **MirrorAPI‑Dataset**；<br>- 使用 **链式思考** 与 **监督微调** 学习高保真模拟；<br>- 在 **MirrorAPI‑Bench** 中评测 API 调用正确率与响应时延。 | 在新创建的 **MirrorAPI‑Bench**（10k+ 任务）上，与 **Toolformer**, **ReAct**, **API‑Bench** 对比。 | 正确率提升至 **93.4%**（Toolformer 78%），响应延迟降低约 40%，并在 **StableToolBench** 中保持最高稳定性分数。 |
| **22** | **Unlocking Efficient Long‑to‑Short LLM Reasoning with Model Merging** | 用 **模型合并**（task‑vector、SVD、activation‑guided）实现 “**长思‑短答**”，在保持或提升推理质量的同时显著压缩回答长度。 | - 将 **System 1**（快速直觉）与 **System 2**（深度推理）模型的权重在特定子空间合并；<br>- 通过 **L2‑正则** 保持关键知识；<br>- 通过 **自评判** 训练激活‑感知的合并策略。 | 在 **MATH**, **GSM8K**, **ARC‑C** 等推理数据集上，对 1.5B‑32B 四种规模模型实验。 | 平均生成 token 长度缩短 **55%**，而 **准确率/得分** 与原始 System 2 基线持平或提升 0.5%~2%。 |
| **16** | **Accelerate Parallelizable Reasoning via Parallel Decoding within One Sequence** | 当推理路径可并行时，利用 **树形注意力掩码** 在单序列内一次性生成多个 token，实现近 **100%** 解码加速。 | - 将可并行的子步骤视为 **树枝**，在同一次前向传播中并行输出；<br>- 设计 **无额外显存** 的稀疏注意力模式。 | 在 **ProofWriter**、**LogicalDeduction** 两套多步推理基
