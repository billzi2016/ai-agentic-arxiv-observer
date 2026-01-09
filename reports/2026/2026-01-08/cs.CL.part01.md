# 2026-01-08 · cs.CL · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑08 cs.CL 研究动态报告**  
（共 73 篇论文，约 12 000 字）  

> **报告撰写原则**  
> 1. 仅依据摘要内容，不作任何假设或推断。  
> 2. 所有模型、数据集、方法等专有名词均保留原英文。  
> 3. 结构分为：热点方向概览 → 代表性工作 → 细分方向与新颖方法 → 值得关注的趋势 → 论文清单速览（按方向归类）。  

---

## Ⅰ. 当日热点方向概览

| 序号 | 方向 | 关注点 | 主要涉及的论文（标题） |
|------|------|--------|------------------------|
| 1 | **用户偏好与行为建模** | 通过行为数据而非自述来驱动系统设计；对模型内部神经元进行功能性解读；概念‑Token 控制行为。 | 1、3、9、19、34 |
| 2 | **记忆、长期交互与个性化** | 主动记忆抽取、记忆树结构、长期对话中的记忆压缩与检索。 | 2、64、44、27（多模态检索） |
| 3 | **多模态/工具增强与安全** | 文字‑视觉生成、外部工具的形式化调用与验证、对抗式安全、跨模态鲁棒性。 | 11、20、21、47、29、30、31、42、57 |
| 4 | **低资源/语言/文化多样性** | Bangla、Thai、Vietnamese、Korean、Vietnamese、Bangla、Hinglish 等低资源语言的模型、数据集、评估。 | 4、8、12、13、25、58、68 |
| 5 | **对齐、奖励与强化学习** | 无标签对齐、GRACE、GRPO / GDPO、RL‑Text2Vis、AM³Safety、PRISM、GDPO、GA 等。 | 7、11、23、29、53、54、56、67 |
| 6 | **安全检测、幻觉与可信度** | 机器生成文本检测、幻觉检测、误信息跨度细粒度、文本‑视觉 “文本偏差” 等。 | 17、25、38、41、47、48、72 |
| 7 **高效微调/优化** | 零阶优化、参数高效微调、压缩上下文、投射自回归、蒸馏等 | 24、40、55、62、69、70 |
| 8 | **专用评估基准** | 各语言否定、法律推理、文本‑视觉质量、知识编辑、情感标签、新闻偏见、金融误信息等 | 5、22、32、33、34、36、44、45、46、50、63、71 |
| 9 | **可解释与可控生成** | Concept Tokens、Steering Tokens、Fine‑grained provenance、Disagreement‑aware summarisation、Persuaficial、Agent‑as‑Judge 等 | 3、56、49、46、48、60 |

> **整体趋势**：  
> - **从“模型‑大”向“模型‑行为‑对齐”转变**：大量工作强调使用行为数据（而非自述）或内部神经元解释来驱动系统优化（如 1、3、9、19）。  
> - **记忆与长期交互成为关键瓶颈**：ProMem、Inside Out、PersonaTree 等方案尝试把记忆抽取、压缩和结构化作为可持续交互的核心。  
> - **多模态安全与工具化进入标准流程**：ToolGate、AM³Safety、StealthGraph、V‑FAT 等方法将形式化合约、图‑驱动生成或对抗式水印视为必备安全层。  
> - **低资源语言与文化多样性得到系统化支撑**：BanglaLorica、CuCu、CuMA、THaLLE 等展示了从数据、模型合并到适配器的完整生态。  
> - **强化学习、无标签对齐与奖励设计日趋成熟**：GRACE、PRISM、GDPO、GRPO‑基准等表明 RL 与多奖励机制正向“可验证对齐”迈进。  
> - **评估基准细分化、任务化**：从通用的 MGT 检测到法律、金融、媒体偏见、文本‑视觉冲突的细粒度基准层出不穷，推动模型评估向“场景‑细节”移动。

---

## Ⅱ. 代表性工作深度剖析

### 1. 用户偏好与行为建模  
- **[1] Users Mispredict Their Own Preferences for AI Writing Assistance**  
  - 通过 50 名参与者 750 对比实验发现，**实际行为**（组合工作量）远强于自我报告的“紧迫感”。  
  - 基于行为模式的系统实现 **61.3 %** 准确率，显著优于仅依据用户自述的 **57.7 %**。  
  - **意义**：提醒研发者不要直接以用户自述来设定主动写作触发阈值，必须加入行为特征的建模。  

- **[3] Concept Tokens**  
  - 在冻结的大语言模型中，仅学习 **概念专用 token** 的嵌入（通过多定义学习），实现对模型行为的**紧凑控制信号**。  
  - 在 HotpotQA 上的幻觉实验显示，嵌入的“否定幻觉 token”能显著提升模型的 **拒答率**；相反“肯定幻觉 token”会增加幻觉。  
  - **意义**：提供了一种**低成本、可解释**的模型行为调节方式，适用于任何冻结的 LLM。  

- **[9] Identifying Good and Bad Neurons for Task‑Level Controllable LLMs**  
  - 引入 **功能对立（functional antagonism）** 思想，利用对比学习分别抽取 **good** 与 **bad** 神经元。  
  - 通过 **增强式问题集** 抑制“偶然正确”现象，实现在四项任务上的显著提升。  
  - **意义**：首次在 **任务层面** 系统性捕获抑制神经元，为后续的“神经元层面控​制”奠定基础。  

- **[19] CRANE**  
  - 将语言特异性重新定义为 **功能必要性（functional necessity）**，通过 **神经元干预**（mask）评估语言‑特异神经元的因果作用。  
  - 在英、汉、越三语上展示了 **非对称退化**：遮蔽目标语言神经元仅削弱该语言性能，对其它语言影响有限。  
  - **意义**：提供比激活统计更可靠的 **语言‑神经元映射** 方法，对多语言模型的语言专属模块化具有重要指导价值。  

- **[34] Revisiting Judge Decoding from First Principles via Training‑Free Distributional Divergence**  
  - 证明 “criticality” 分数可以通过 **KL 散度** 直接算得，无需昂贵的监督数据。  
  - 在推理与代码生成基准上实现 **与 AutoJudge 相当** 或更优的验证效果。  
  - **意义**：为 **Speculative Decoding** 与 **Judge Decoding** 提供 **训练‑免费** 的理论依据，降低部署成本。  

### 2. 长期记忆、个性化与结构化对话  
- **[2] Beyond Static Summarization: Proactive Memory Extraction for LLM Agents**  
  - 引入 **迭代自问** 循环，实现 **记忆抽取的反馈校正**，显著提升记忆完整度与问答准确率，同时降低 token 消耗。  
  - 对比传统“一次性摘要”，在多轮对话中能够 **纠正遗漏** 与 **恢复错漏**。  

- **[64] Inside Out: Evolving User‑Centric Core Memory Trees for Long‑Term Personalized Dialogue Systems**  
  - 开发 **PersonaTree**（核心记忆树），通过 **MemListener** 在 RL 环境下生成 {ADD, UPDATE, DELETE, NO_OP} 操作，保持 **记忆压缩** 与 **角色一致性**。  
  - 与全文本拼接相比，在噪声抑制和 persona 稳定性上均有显著提升。  

- **[44] Mind2Report**  
  - 通过 **动态记忆** 与 **两阶段对话**（意图探测 → 文献检索 → 迭代合成）实现商业报告的 **专家级** 生成。  
  - 在 200 条真实商业任务上，显著超越 OpenAI、Gemini 等主流深度研究代理。  

- **[27] Qwen3‑VL‑Embedding & Qwen3‑VL‑Reranker**  
  - 统一 **多模态检索** 与 **重排**，支持 **Matryoshka 表示学习** 与 **32k token** 长度输入，跨 30+ 语言均表现领先。  
  - 对于长文档、视频检索等多模态场景提供 **高维统一向量**，与记忆树等结构化记忆体系能够直接对接。  

### 3. 多模态与工具增强的安全/可信框架  
- **[20] ToolGate**  
  - 将每一次 **工具调用** 形式化为 **Hoare‑style 合约**（前置条件 + 后置条件），并在 **符号状态空间** 中跟踪更新，确保只有 **经验证的** 结果可以写入全局状态。  
  - 实验证明在复杂多步推理任务上 **显著提升可靠性**，且不牺牲答案质量。  

- **[11] Aligning Text, Code, and Vision: A Multi‑Objective RL Framework for Text‑to‑Visualization**  
  - 使用 **GRPO** 与 **多目标奖励**（文本准确性、代码可执行性、可视化质量）对 **Qwen2.5** 系列进行强化学习。  
  - 在 Text2Vis 基准上相对 GPT‑4o 提升 **22 %** 的图表质量，代码执行成功率从 **78 %** 提升至 **97 %**。  

- **[29] AM³Safety**  
  - 通过 **拒答阶段 + GRPO** 的双目标奖励，在多模态多轮对话安全基准上 **降低 10 %** 攻击成功率，同时提升 **有益度** 与 **无害度**。  

- **[30] StealthGraph**  
  - 利用 **知识图谱引导** 的隐式有害 Prompt 生成，加上两阶段的 **显式/语境增强改写**，生成高质量、隐蔽的领域特定有害 Prompt。  

- **[31] Tool‑MAD**  
  - 为 **Fact‑Verification** 引入 **多代理 + 异构工具**（搜索 API、RAG），并通过 **自适应检索** 与 **Faithfulness/Answer‑Relevance** 评分来实现更可靠的辩论式验证。  

- **[47] V‑FAT**  
  - 通过三层冲突（内部语料偏差、外部指令偏差、协同偏差）建立 **Visual Robustness Score (VRS)**，诊断 12 大 MLLM 在 **文本偏差** 场景下的视觉崩溃。  

- **[38] When AI Settles Down**  
  - 发现 **Late‑Stage Volatility Decay**：AI 生成文本在后半段的 log‑prob 波动显著下降，可通过 **Derivative Dispersion** 与 **Local Volatility** 两个特征实现 **零样本检测**，在 EvoBench、MAGE 上取得 SOTA。  

### 4. 低资源语言、文化多样性与跨语言对齐  
- **[4] SampoNLP**  
  - 引入 **MDL‑启发的 Self‑Referential Atomicity Scoring**，在无标注语料下为芬兰、匈牙利、爱沙尼亚生成高纯度形态词典，提供 **Integrated Performance Score** 以选取 BPE 词表大小的 “拐点”。  

- **[8] BanglaLorica**  
  - 首次系统评估 KGW、EXP、Waterfall 在 **Bangla** 上的鲁棒性，发现 **RTT（回译）** 攻击将检测准确率降至 **9‑13 %**。提出 **分层水印**（嵌入时+生成后）提升 RTT 后检测至 **40‑50 %**。  

- **[12] THaLLE‑ThaiLLM**（技术报告）  
  - 通过 **模型合并**（Qwen‑8B 与 ThaiLLM‑8B、THaLLE‑CFA‑8B）在 **泰语** 与 **金融** 双域实现显著升级，展示 **模型合并** 在小模型上实现多能力的成本效益。  

- **[13] On the Limitations of Rank‑One Model Editing in Answering Multi‑hop Questions**  
  - 虽不直接是语言资源，但针对 **多跳知识编辑（ROME）** 的局限性提供 **Redundant Editing** 策略，提升 2‑hop 问题准确率 **15.5 %**，暗示在低资源语言中对 **知识编辑** 的细粒度控制尤为关键。  

- **[25] DSC2025 – ViHallu Challenge**  
  - 首个 **越南语** 幻觉检测共享任务，提供 **21‑类** 语义幻觉标注，111 支队的结果显示 **macro‑F1 84.8 %**（远超 32.8 % 基线），验证了 **指令调优 + 结构化 Prompt** 对低资源幻觉检测的有效性。  

- **[58] Code‑Mix Sentiment Analysis on Hinglish Tweets**  
  - 使用 **mBERT** + Subword tokenization 对 **Hinglish** 推文进行情感分类，展示了 **跨语言、代码混合** 环境下的**实际部署方案**。  

- **[45] CuMA**  
  - 引入 **稀疏文化值（Sparse Cultural Values）** 与 **Demographic‑aware Mixture
