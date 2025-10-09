# 2025-10-08 · cs.CL · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑08 cs.CL 每日研究动态报告  
**文献总量：109 篇**（全部标题已给出）  
**报告原则**：  
- **忠实摘录**：所有阐述均严格基于摘要，未自行推断。  
- **专有名词保留**：模型、数据集、方法名称均保留英文原形。  
- **结构化呈现**：先概述热点方向，再按主题归类、列出每篇论文的核心贡献、技术要点、实验场景及主要发现。  

---

## 一、热点方向概览  

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1️⃣ 多阶段/中间预训练与规模饱和** | 预训练重复利用的收益递减、训练成本最小化 | 1、26 |
| **2️⃣ 对齐与自我合成数据** | 完全自合成的对齐数据、低成本高效的指令/偏好集合 | 7、9、29、39、41、55 |
| **3️⃣ 多模态/工具增强与记忆** | 动态工具选择、工具能力记忆、工具使用的长上下文管理 | 8、13、25、38、40、45 |
| **4️⃣ 安全、审查与对抗（jailbreak / rank manipulation）** | 层级行为分析、攻击面曝光、鲁棒防御思路 | 5、15、30、31、68、70 |
| **5️⃣ 表征流动、层级分析与模型指纹** | SSM 与 Transformer 信息流差异、层内表示特征、模型指纹化 | 6、12、16、41、46、61 |
| **6️⃣ 动态评估基准与数据生成** | 动态 paraphrasing、评估噪声、生成式数据集、可重复检测 | 14、18、24、28、34、57、67 |
| **7️⃣ 多代理协作、自动研究与自研框架** | 研究助理平台、MAS 设计与自适应 Prompt、Debate 改进 | 4、22、28、84、86、101 |
| **8️⃣ 语言/跨语言资源扩展** | 泰语、印地语、卢森堡语、非洲语言、中文社群偏见 | 29、39、46、60、62、63、84 |
| **9️⃣ 任务特化模型与应用** | 医疗、法律、教育、数学、代码、表格 QA、需求工程 | 56、58、36、30、50、102、103 |
| **🔟 方法创新与学习策略** | 自监督层级权重、RLHF/GRPO 改进、Sparse 解码、Hybrid Attention | 31、47、48、49、53、79、85、90 |

> **总体趋势**：  
1. **成本与效率**仍是核心驱动——从“模型复用饱和”(1) 到“全自合成对齐”(7) 再到“子网络预训练”(63)。  
2. **多模态/工具链**获得系统化的记忆与调度方案，如 ToolMem、Summary‑augmented Context、Hybrid Attention 等。  
3. **安全/审计**的研究从“jailbreak 检测”(5) 扩展到“排序操控”(15) 与“红队带宽自适应”(68)。  
4. **评估基准**开始向**动态、生成式**转变，以抵御模型记忆效应与时间漂移 (14、67)。  
5. **跨语言与公平性**的关注持续深化——从泰语、印度语言到非洲、卢森堡语，出现了专属数据集与指令调优。

下面按主题逐篇展开，确保每篇论文的核心信息完整呈现。

---

## 二、详细论文归类与要点

### 1️⃣ 多阶段/中间预训练与规模饱和  

| 编号 | 标题 | 核心贡献 | 方法特点 | 实验/结论 |
|------|------|----------|----------|-----------|
| **1** | *Reusing Overtrained Language Models Saturates Scaling* | 系统实验揭示二阶段预训练的**缩放效率随第一阶段 token 数呈对数递减**；提出统一的**双阶段缩放律**。 | 通过大量基模型与二阶段训练组合实验，拟合 scaling law。 | 发现已“过度训练”的基模型几乎不再从二阶段训练中获益，为实际训练提供**成本-收益**决策依据。 |
| **26** | *Mid-Training of Large Language Models: A Survey* | 首次对**mid‑training**阶段进行系统化梳理，划分 **数据分布、学习率调度、长上下文延伸** 三大维度。 | 提出梯度噪声尺度、信息瓶颈、课程学习三条理论解释。 | 汇总众多公开模型的中间训练细节，提供 **benchmark 与实践指引**，并指出未来研究空白。 |

> **洞察**：逐步预训练虽能提升资源使用率，但 **饱和效应** 明显，需要在 **token 预算** 与 **模型容量** 之间做精细平衡。

---

### 2️⃣ 对齐、指令调优与全自合成数据  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **7** | *Aligning Large Language Models via Fully Self‑Synthetic Data* | **SAO**（Self‑Alignment Optimization）实现 **全自合成** 的指令、响应、偏好对。 | 通过模型自扮演 persona 生成 prompts，再自评生成 *preference pairs*。 | 在 AlpacaEval 2.0 等基准上提升对话质量，且下游 QA、数学推理保持性能。 |
| **9** | *PIKA: Expert‑Level Synthetic Datasets for Post‑Training Alignment from Scratch* | **PiKa‑SFT** 只用 **30k** 高难度指令‑响应对，超越 10M 私有数据的 Llama‑3‑Instruct。 | 通过难度筛选提升信息密度；同时提供 30k 偏好对用于 **RL‑style** 优化。 | 在 Llama‑3‑8B‑Base 与 Qwen2.5 系列上均实现 **显著超越** 官方指令模型。 |
| **29** | *OpenJAI‑v1.0: An Open Thai Large Language Model* | 开源 **Thai‑English 双语模型**，专注 **instruction、长上下文、工具使用** 三大场景。 | 迁移自 Qwen3‑14B，结合 **多任务微调** 与 **数据去残缺**。 | 在泰语基准上优于同类开源模型，保持 **无灾难性遗忘**。 |
| **39** | *Pragyaan: Designing and Curating High‑Quality Cultural Post‑Training Datasets for Indian Languages* | 采用 **人‑机协同 pipeline** 生成 10 种印度语言的指令（22.5k）与对齐数据（100k）。 | 强调 **任务多样性、对话多轮、文化保真**。 | 数据公开后可直接用于 **多语言 LLM 对齐**。 |
| **41** | *Mining the Mind: What 100M Beliefs Reveal About Frontier LLM Knowledge* | 对 **GPT‑4.1** 的 1.0 × 10⁸ 条事实信念进行系统检验。 | 通过 **GPTKB** 递归抽取，评估 **终止性、可复现性、鲁棒性**。 | 发现模型知识与公开知识库差异大，**准确率低于呈现的 benchmark**，提示需更细致对齐。 |
| **55** | *More Data or Better Data? A Critical Analysis of Data Selection and Synthesis for Mathematical Reasoning* | 综合评估 **开放式数学推理数据** 与 **合成方法**，对比「数据量」与「质量」的效能。 | 通过统一训练管线模拟工业场景。 | 结果显示 **结构化/可解释数据** 与 **强模型抽取** 的收益 **高于单纯规模扩张**。 |

> **趋势**：**高质量、难度导向的数据** 正在取代「大规模低质」的传统做法，配合 **自我生成** 技术可实现 **完全闭环对齐**。

---

### 3️⃣ 多模态/工具增强、长上下文管理  

| 编号 | 标题 | 核心贡献 | 方法细节 | 实验/收益 |
|------|------|----------|----------|-----------|
| **8** | *ToolMem: Enhancing Multimodal Agents with Learnable Tool Capability Memory* | 为每个 **神经工具** 建立记忆库，记录 **优势/弱点**，并在推理时检索。 | 记忆以结构化摘要形式存储；检索后用于 **工具选择**。 | 在文本生成 & 文本‑‑图像生成任务上，工具选择准确率提升 **14.8% / 28.7%**，整体性能提升 **21% / 24%**。 |
| **13** | *Scaling LLM Multi‑turn RL with End‑to‑end Summarization‑based Context Management* | 引入 **Summarization‑augmented Policy Optimization (SUPO)**，在 RL 训练中 **周期性压缩对话历史**。 | 通过 LLM‑生成摘要保持关键信息；理论上将 **policy gradient** 与摘要策略统一。 | 在多轮工具调用与搜索任务上实现 **成功率显著提升**，且 **上下文长度不增**。 |
| **25** | *Adaptive Tool Generation with Models as Tools and Reinforcement Learning* | **MTR** 框架实现 **工具生成 + ReAct 推理** 的完全 **离线模拟**，无需 live‑API。 | 两阶段：SFT 学习完整推理 trace；GRPO 优化 **trace reward**（答案正确＋内部一致性）。 | 在 HotpotQA、MuSiQue 等多跳 QA 上 **接近或超越** live‑API 系统。 |
| **38** | *Towards Reliable Retrieval in RAG Systems for Large Legal Datasets* | 发现并量化 **Document‑Level Retrieval Mismatch (DRM)**，提出 **Summary‑Augmented Chunking (SAC)** 为每段添加合成摘要。 | 只需轻量化摘要生成，无需额外检索模型。 | 在多项法律检索任务中 **显著降低 DRM**，检索精度/召回提升。 |
| **40** | *Native Hybrid Attention for Efficient Sequence Modeling* | **NHA** 同时使用 **线性 RNN‑式记忆** 与 **全局软注意力**，可在同一层中混合。 | 仅通过 **滑动窗口大小** 超参数在全局/局部之间平滑切换。 | 在长上下文、常识推理基准上 **超越** 传统 Transformer 与其他 hybrid 方案，且 **可直接 hybridize** 现有 LLM。 |
| **45** | *GAMBIT+: A Challenge Set for Evaluating Gender Bias in Machine Translation Quality Estimation Metrics* | 构建 **33 对语言对** 的性别敏感 QE 评测集，控制仅 **性别变化**。 | 每条源文本对应 **男性/女性翻译**，期望 QE 给出相同分数。 | 为 **QE 公平性** 提供首个大规模、跨语言基准。 |
| **46** | *LuxInstruct: A Cross‑Lingual Instruction Tuning Dataset For Luxembourgish* | 通过 **对齐英‑法‑德** 三语数据直接构建 **卢森堡语** 指令集，避免机器翻译误差。 | 强调 **文化保真**、多轮对话、任务多样性。 | 实验证明 **跨语言指令调优** 能显著提升卢森堡语生成质量。 |
| **60** | *Sunflower: A New Approach To Expanding Coverage of African Languages in Large Language Models* | 以 **乌干达** 为区域案例，推出 **Sunflower‑14B /‑32B**，覆盖多数乌干达本土语言。 | 基于 Qwen 3 迁移，加入 **语言‑特定语料** 与 **多语言混合微调**。 | 开源模型在 **语言覆盖** 与 **实际任务**（如问答、翻译）上显著领先同类模型。 |
| **62** | *How much speech data is necessary for ASR in African languages?* | 对 **Kinyarwanda** 与 **Kikuyu** 进行 **数据规模** 与 **错误来源** 分析。 | 1‑1400h 训练曲线 + 噪声分析。 | **50h** 即可达到 **WER < 13%**，数据质量比数量更关键。 |
| **63** | *Where to Begin: Efficient Pretraining via Subnetwork Selection and Distillation* | 通过 **进化搜索** 找到 **稀疏子网** 初始化，再经 **蒸馏** 加速预训练。 | 子网在同等 FLOPs 下 **匹配** 大模型的困惑度，且 **5×‑1.3×** 省算。 | 代码公开，提供 **小模型高效预训练** 的新范式。 |
| **77** | *Artificial Hippocampus Networks for Efficient Long‑Context Modeling* | 将 **Transformer KV** 窗口与 **可学习压缩模块**（AHN）组合，实现 **长‑短期记忆** 双通道。 | AHN 使用 Mamba2、DeltaNet 等 **RNN‑like** 结构，训练时 **冻结主模型**。 | 在 LV‑Eval、InfiniteBench 上 **降低 40%+ FLOPs**，且 **性能接近/超越** 完全注意力模型。 |
| **90** | *OWL: Overcoming Window Length‑Dependence in Speculative Decoding for Long‑Context Inputs* | 新的 **长‑上下文 speculative decoding** 基准 **LongSpecBench**，提出 **LSTM‑drafter** 与 **[SPEC] token**。 | 只依据最近状态生成草稿，显著提升 **接受长度**（5×）而不失速。 | 代码、数据已公开，为 **高速长序列生成** 提供新方向。 |

> **洞察**：**工具记忆**、**摘要压缩** 与 **混合注意力** 正在共同解决 **长上下文**、**工具选择** 与 **资源效率** 三大瓶颈。

---

### 4️⃣ 安全、审查、对抗与可解释性  

| 编号 | 标题 | 核心贡献 | 技术要点 | 主要发现 |
|------|------|----------|----------|-----------|
| **5** | *Do Internal Layers of LLMs Reveal Patterns for Jailbreak Detection?* | 首次从 **内部表征层** 观察 jailbreak 与 benign Prompt 的差异（GPT‑J、Mamba2）。 | 层‑wise 行为可用于 **检测特征**，提供防御方向。 | 初步实验显示 **层次特征区分度** 明显，提示后续可构建 **基于内部状态的防御**。 |
| **15** | *Are LLMs Reliable Rankers? Rank Manipulation via Two‑Stage Token Optimization* | 提出 **RAF**（Rank Anything First），通过 **Greedy Coordinate Gradient** 与 **熵加权** 两阶段生成排名干扰 token。 |
