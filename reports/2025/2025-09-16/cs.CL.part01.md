# 2025-09-16 · cs.CL · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CL 2025‑09‑16 当日研究动态报告**  
（共 44 篇论文，全文基于摘要，未作任何捏造）

---

## 1. 引言  

2025 年 9 月的 cs.CL 版面呈现出“**大模型的高效、可信、可控**”以及“**多模态与跨模态协同**”两大主线。  
从 **Zero‑Shot 音频描述**、**自动定理证明的经济推理**、**长上下文位置编码**、到 **LLM‑驱动的工具化代理**、**跨语言/跨文化生成**，研究者们正围绕 **成本‑效能‑安全三角** 进行系统性探索；与此同时，**评估方法、数据集构建、解释可视化** 等基础设施也在快速完善，为后续模型创新提供可靠支撑。

下面按照主题进行系统梳理，先给出热点概览，再对每个方向的共性与差异进行细致阐述，最后提炼出值得关注的趋势。

---

## 2. 热点方向概览  

| 方向 | 关键技术/方法 | 代表性任务 | 主要论文（序号） |
|------|----------------|------------|-------------------|
| **多模态生成与对齐** | Audio‑CLIP + LLM、LVLM、跨模态注意力、图像‑文本抽象对齐 | 自动音频字幕、文本检索、事件抽取、图表理解 | 1、14、28、7 |
| **LLM 推理效率与成本** | 动态 CoT、RL‑augmented 采样、Token‑aware 逆向搜索、Graph‑based confidence | 自动定理证明、数学求解、难度估计、长程规划 | 2、15、17、19、24、33 |
| **长上下文与位置编码** | TAPA、RoPE 研究、持续预训练、Continual CPT | 长文档生成、长期记忆、检索‑增强写作 | 3、9、12、30、31 |
| **语音/口语系统** | 发音感知的 LLM‑ASR、关键词驱动 Prompt、GPT‑4o 等 | 自动语音识别、情感支持对话 | 4、6 |
| **安全、偏见与可信性** | Ideological bias auditing、毒性分类电路抑制、Hallucination detection (FFT)、激活 verbalization 检验、性别中性改写、人格推断、对话安全评估 | 价值观审计、毒性防护、偏见检测、模型可信度 | 5、8、25、34、35、27、37 |
| **低资源/跨语言适配** | 阿拉伯语‑马耳他语数据增广、跨文化葡萄酒评论、Nagamese POS、FOMC 语料标注 | 小语种 NLP、文化适配、金融文本分析 | 13、20、41、36 |
| **代理/工具使用** | PLAP（技能库+规划器），WebResearcher、WebWeaver、ReSum、Agentic CPT、Environment Scaling | 长时程规划、网页检索研究、开放式深度研究、工具使用 | 24、29、32、33、30、31 |
| **评估、基准与数据集构建** | HistoryBankQA、Research Workflow Mining、SCORE、BLEU‑style 对比、难度估计、情感支持策略偏差 | 时间 QA、工作流抽取、文档解析评估 | 10、18、43、15、6 |
| **嵌入与检索** | Conan‑embedding‑v2、跨语言检索数据集、M2E2 事件抽取、图像‑文本抽象学习 | 文本向量检索、跨模态事件抽取、检索‑首生成 | 16、14、11、8 |
| **数学/推理** | REAMS（程序合成+零样本推理）、基于合成控制的因果辨识 | 高等数学求解、因果关系识别 | 39、40 |
| **应用案例** | 关键字驱动音频字幕、医学 ICU 题库、抗生素耐药预测、情绪支持对话、坐姿健康监测、情感支持策略优化、酒评文化适配 | 各行业垂直应用 | 1、42、38、6、21、20 |

> **整体趋势**：从“**大模型规模**”转向“**大模型的** **经济、可信、可控**” ；**多模态对齐** 与 **长上下文** 成为突破瓶颈的关键；**工具化代理** 与 **自监督数据生成** 为特定领域提供低成本高质量的训练信号。

---

## 3. 细分方向与代表性工作  

### 3.1 多模态生成与对齐  

1. **MAGIC‑Enhanced Keyword Prompting for Zero‑Shot Audio Captioning with CLIP Models**（1）  
   - **核心贡献**：首次把 **Audio‑CLIP**（提取音频特征）与 **LLM** 结合，实现 **Zero‑Shot** 音频字幕。通过 **MAGIC 搜索** 在关键词层面引导 LLM 生成，避免传统 greedy 解码的内容漂移。实验显示 NLG mean 分数提升 **35%**（4.7→7.3）。  
   - **关键要点**：关键词列表是性能的决定因素；单关键词最佳；无关键字时性能下降 50%。  

2. **Benchmarking and Improving LVLMs on Event Extraction from Multimedia Documents**（14）  
   - **核心贡献**：系统评测 **DeepSeek‑VL2、Qwen‑VL 系列** 在 **M2E2**（多媒体事件抽取）数据集上的表现。发现 **Few‑shot LVLM** 在视觉子任务上强，文本子任务弱；使用 **LoRA** 微调显著提升；跨模态融合效果最佳。  

3. **ChartGaze: Enhancing Chart Understanding in LVLMs with Eye‑Tracking Guided Attention Refinement**（28）  
   - **核心贡献**：创建 **ChartGaze** 人眼追踪数据集，发现 LVLM 注意力偏离人类凝视点导致错误。提出 **gaze‑guided注意力细化**，在多模型上提升 **2.56%** 的回答准确率，并提升注意力对齐度。  

4. **Chat‑Driven Text Generation and Interaction for Person Retrieval**（7）  
   - **核心贡献**：引入 **Multi‑Turn Text Generation (MTG)** 与 **Multi‑Turn Text Interaction (MTI)** 两个模块，使 **Text‑Based Person Search (TBPS)** 通过大模型对话产生高质量伪标签并在推理时交互式细化查询，显著提升检索准确率且完全免除人工标注。  

**共性**：大多数工作在“**预训练多模态模型 + 任务‑特定 Prompt/微调**”的组合上寻找 **Zero‑Shot** 或 **Few‑Shot** 效率提升；**关键字/对话** 成为对齐的高层信号。  

**差异亮点**：  
- (1) 通过 **MAGIC 搜索** 进行 token‑level 约束；  
- (14) 强调 **LoRA** 微调在 LVLM 上的有效性；  
- (28) 将 **人类注意力** 融入模型训练，实现 **可解释性提升**；  
- (7) 通过 **对话生成** 完全消除人工标注成本，提供 **交互式检索** 框架。  

---

### 3.2 LLM 推理效率、成本与可靠性  

1. **EconProver: Towards More Economical Test‑Time Scaling for Automated Theorem Proving**（2）  
   - **核心贡献**：系统比较 **反射 CoT**、**多采样** 等测试时间放大策略的成本；提出 **动态 CoT 切换** + **多样并行‑RL**（可训练前缀）两项技术，组成 **EconRL**。在 **miniF2F、ProofNet** 上实现 **12%** 计算成本下保持 SOTA 性能。  

2. **All Roads Lead to Rome: Graph‑Based Confidence Estimation for Large Language Model Reasoning**（17）  
   - **核心贡献**：对推理路径构建 **有向图**，利用 **中心度、路径收敛度、权重** 估计置信度，提升对 **推理任务** 的自评准确性。  

3. **The LLM Already Knows: Estimating LLM‑Perceived Question Difficulty via Hidden Representations**（15）  
   - **核心贡献**：将生成过程抽象为 **马尔可夫链**，基于 **初始隐藏状态** 直接估计问题难度，无需实际生成；在文本与多模态任务上均超过现有基线。  

4. **ReSum: Unlocking Long‑Horizon Search Intelligence via Context Summarization**（33）  
   - **核心贡献**：插件式 **外部摘要工具** 将长对话历史压缩。配合 **GRPO‑advantage broadcasting**（ReSum‑GRPO），在 **ReAct** 基线上提升 **4.5%**（不训练）及 **8.2%**（少量微调）。  

5. **The Few‑shot Dilemma: Over‑prompting Large Language Models**（26）  
   - **核心贡献**：系统发现 **过多 few‑shot 示例** 会导致性能下降；通过 **随机/语义/TF‑IDF 选例** 找到每个模型的最优例数，实现 **功能提升 1%**（需求分类任务）。  

**共性**：围绕 **“在保持或提升效果的前提下，显著削减 token 与采样成本”**，采用 **动态 CoT、RL、图结构置信度、上下文摘要** 等多种手段。  

**差异亮点**：  
- (2) **动态 CoT 切换** 根据任务难度自适应；  
- (15) **仅凭隐藏状态** 估计难度，为 **自适应推理** 提供轻量反馈；  
- (33) **外部摘要** 为 **工具化** 的首批实现，无需模型结构改动；  
- (26) 纠正 **“越多例子越好”** 的经验误区，提供 **示例数量调优** 的经验法则。  

---

### 3.3 长上下文与位置编码  

1. **Positional Encoding via Token‑Aware Phase Attention**（3）  
   - **核心贡献**：发现 **RoPE** 在长距离注意力上存在距离偏置；提出 **Token‑Aware Phase Attention (TAPA)**，在注意力里加入 **可学习相位函数**，实现长上下文保持、轻微持续预训练即可外推。实验证明在 **困惑度** 与 **检索** 上显著优于 RoPE。  

2. **Case‑Based Decision‑Theoretic Decoding with Quality Memories**（9）  
   - **核心贡献**：提出 **CBDT 解码**，利用 **领域案例库** 估计期望效用，既克服 **MBR** 对采样依赖，又提升跨域翻译与图像标题生成的质量。  

3. **ConvergeWriter: Data‑Driven Bottom‑Up Article Construction**（12）  
   - **核心贡献**：逆转传统 “先规划再检索” 的流程，先 **检索‑聚类** 生成 **知识簇**，再依据簇构建 **层次化大纲** 与最终文档，实现 **知识约束** 的长文生成，显著降低 **幻觉**。  

4. **Agentic Continual Pre‑training (Agentic CPT) & Scaling Agents**（30）  
   - **核心贡献**：在 **Agentic** 场景中加入 **持续预训练**，构建 **AgentFounder‑30B**，在 **BrowseComp**、**HLE** 等 benchmark 上取得 SOTA，说明 **预训练阶段加入工具使用/推理能力** 能显著提升后期代理表现。  

5. **Towards General Agentic Intelligence via Environment Scaling**（31）  
   - **核心贡献**：提出 **Environment Scaling** 框架，自动生成多样化模拟环境，实现函数调用的广度提升；采用 **两阶段微调**（基础能力 → 领域专化）提升 **ACEBench** 与 **tau‑bench** 等指标。  

**共性**：所有工作都在 **“如何让模型在更长的上下文/更广的知识范围内保持一致性”** 上发力；方法大致分为 **改进位置编码**、**案例库/记忆库**、**检索‑先行**、**持续预训练** 四类。  

**差异亮点**：  
- (3) 通过 **相位学习** 直接在注意力层解决距离偏置；  
- (9) 引入 **案例‑基** 期望效用估计，摆脱对模型内部采样的依赖；  
- (12) 完全 **Bottom‑Up** 流程，用 **聚类结构** 引导大纲生成；  
- (30、31) 将 **Agentic 能力** 视为需要在 **预训练阶段** 注入的技能，提供 **统一的持续预训练** 思路。  

---

### 3.4 语音 & 情感对话  

1. **PAC: Pronunciation‑Aware Contextualized Large Language Model‑based Automatic Speech Recognition**（4）  
   - **核心贡献**：两阶段学习：① **发音导向上下文学习**（拼写‑音素交叉建模 + 干扰词提升 phonemic cue 利用），② **发音辨别强化 RL**（扰动标签采样），显著降低 **WER**（30.2%/53.8%）以及长尾词偏差（31.8%/60.5%）在 **LibriSpeech** 与 **AISHELL‑1**。  

2. **Mitigating Strategy Preference Bias in Emotional Support Conversation via Uncertainty Estimations**（6）  
   - **核心贡献**：定位 **策略规划偏好** 的根因——模型知识边界；提出 **双重奖励 RL**（准确度 + 基于熵的置信度），在 **ESCov** 与 **ExTES** 上显著提升 ESC 策略规划效果。  

**共性**：均关注 **LLM 在口语/对话情感任务的细粒度控制**，通过 **发音/策略置信度** 两个微观信号提高整体鲁棒性。  

**差异亮点**：  
- (4) 引入 **音素‑层面干扰词** 让模型主动利用 **发音线索**；  
- (6) 将 **知识边界** 形式化为 **不确定度估计**，用 **熵奖励** 抑制策略单一化。  

---

### 3.5 安全、偏见与可靠性  

| 论文 | 任务 | 关键方法 | 主要发现 |
|------|------|----------|----------|
| **Don't Change My View**（5） | Ideological bias auditing | 统计分布漂移检测（无模型内部访问） | 可在黑盒 LLM 上实现事后审计；验证方法有效 |
| **Mitigating Strategy Preference Bias**（6） | ESC 策略倾向 | 双重奖励 RL + 知识边界 | 解决策略偏好 |
| **Towards Inclusive Toxic Content Moderation**（8） | 毒性分类对抗攻击 | 机械解释性技术定位 **脆弱电路**，
