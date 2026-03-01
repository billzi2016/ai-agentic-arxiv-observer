# 2026-02-28 · cs.CL · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑28 cs.CL 当日研究动态报告  

**总览**  
本日 26 篇论文围绕 **（1）医学与生物信息学的生成与评估**、**（2）多语言模型的公平性与可评测性**、**（3）可解释性 / 安全监控**、**（4）参数高效微调与工具使用**、**（5）结构化检索、知识图谱与多模态对齐**、**（6）语音与时序建模**、**（7）细粒度标注学习** 等七大热点展开。以下分块详述每个方向的核心贡献、技术要点、实验场景以及后续趋势，力求让非专业读者也能把握“为什么这件事重要，作者到底干了什么”。

---

## 1️⃣ 医疗与生物信息学：生成、评估与知识整合  

| # | 论文标题 | 关键创新 | 任务/实验 | 结果亮点 |
|---|----------|----------|-----------|----------|
| **[1]** | **Fact‑Flow**：LLM‑Bootstrapped Targeted Finding Guidance for Factual MLLM‑based Medical Report Generation | 将视觉“发现”预测（clinical findings）与报告生成解耦；利用大语言模型（LLM）自动生成**标注的临床发现数据集**，免去人工标注成本。 | 多模态大语言模型（MLLM）在两个疾病专注的医学影像数据集上生成报告。 | 与最先进模型相比，**事实准确率显著提升**（具体数值未给出），文本质量保持在高水平。 |
| **[23]** | **CURE**：Clinical Understanding and Retrieval Evaluation | 首创 **双阶段评估**：① 在给定“医生引用的参考文献”下评估模型的临床推理；② 评价模型自行检索文献的能力。构建 500 例多模态（影像+文本）临床病例，并配有真实医学文献。 | 对多种最先进 MLLM（如 GPT‑4V、LLaVA 等）进行闭/开式诊断实验。 | 当提供**专家级检索证据**时，模型最高可达 **73.4 %** 诊断准确率；但在自行检索情景下跌至 **25.4 %**，凸显检索与多模态融合的瓶颈。 |
| **[24]** | **Improving Automatic Summarization of Radiology Reports through Mid‑Training of Large Language Models** | 引入 **“mid‑training”**（介于大规模通用预训练与下游微调之间）的三阶段适配：① 通用预训练，② 临床领域预训练，③ 放射科子领域的 **mid‑training**。 | 使用 UF Health 大规模临床文本进行中间训练，随后在 OpenI 与 MIMIC‑CXR 上微调并评测。 | **GatorTronT5‑Radio**（mid‑trained模型）在 ROUGE‑L 与 **RadGraph‑F1**（事实性指标）上均领先未做 mid‑training 的模型，且在 **few‑shot** 场景表现更稳健。 |
| **[26]** | **Leveraging Computerized Adaptive Testing for Cost‑effective Evaluation of Large Language Models in Medical Benchmarking** | 将 **项目反应理论（IRT）** 与 **计算机自适应测试（CAT）** 融入 LLM 医学评测；通过实时估计能力水平动态挑选题目，直至误差 ≤ 0.3。 | 在 38 种公开医学模型上实验，比较完整题库（≈ 5000 题）与 CAT（仅 1.3 % 题目）评测耗时及 token 用量。 | CAT 与完整评测的 **能力估计相关系数 r = 0.988**，评测时间从数小时降至数分钟，保持模型排名不变。 |
| **[6]** | **From Literature to Hypotheses: An AI Co‑Scientist System for Biomarker‑Guided Drug Combination Hypothesis Generation** | **交互式人‑机系统**：把结构化生物数据库 + 非结构化文献融合到任务专属 **知识图谱（KG）**，使用图嵌入 + agent‑based 推理生成药物组合假设，并提供证据可追溯链接。 | 通过网页前端让癌症研究者配置实验上下文、浏览中间结果、迭代改进假设。 | 展示了在转化肿瘤学（translational oncology）中的探索式假设生成与决策支持潜力。 |

### 趋势解读  
1. **“事实可靠性”成为医学生成的硬指标**——Fact‑Flow、CURE 与 CAT 都明确指出，仅有语言流畅度不足以支撑临床使用；模型必须先 **“找到”** 正确的医学发现/证据，再生成报告。  
2. **数据层面的创新**：Fact‑Flow 用 LLM 自动标注发现、CURE 提供高质量医学案例、mid‑training 引入子领域语料、CAT 用少量高信息量题目实现评测。可见 **“高质量、可追溯的数据”** 正在成为突破口。  
3. **跨模态与检索的融合仍是瓶颈**——CURE 的实验显示，模型在给出检索证据时表现良好，说明 **检索准确性是提升临床决策能力的关键**；未来可能会出现 **检索‑生成闭环**（retrieval‑augmented generation）在医学中的专门框架。

---

## 2️⃣ 多语言模型与公平性：从语言学特性到低资源语种的假新闻检测  

| # | 论文标题 | 关键创新 | 数据/实验 |
|---|----------|----------|-----------|
| **[2]** | **A Typologically Grounded Evaluation Framework for Word Order and Morphology Sensitivity in Multilingual Masked LMs** | 基于 **Universal Dependencies**，在推理时对输入做四类扰动：<br>① 完全词序打乱、② 只打乱 content‑word、③ 依存头‑依存交换、④ 句子级 **lemma 替换 (+L)**。 | 用 **mBERT、XLM‑R** 在英、汉、德、西、俄五语上测词预测准确率；发现全乱序导致几乎 0 正确率，+L 对中文影响小、对屈折语言影响大。 |
| **[7]** | **QQ: A Toolkit for Language Identifiers and Metadata** | 统一 **BCP‑47 / ISO‑639‑1 / Glottocode** 等多种语言标识，提供 **图结构**（语言家族、地域、文字符号）查询接口。 | 代码、映射脚本开放；帮助研究者在 **上千语言** 场景下避免手动维护映射表。 |
| **[9]** | **BLUFF: Benchmarking the Detection of False and Synthetic Content across 58 Low‑Resource Languages** | 构建 **79 语言、202K 条样本** 的假新闻/合成内容检测基准；覆盖四类文本（人工、LLM‑生成、LLM‑翻译、混合），并使用 **19 种 LLM** 生成多样化的伪造手段。 | 引入 **AXL‑CoI**（多代理生成框架）和 **mPURIFY**（质量过滤），实验表明 SOTA 检测器在低资源语言上 **F1 降低 25.3 %**。 |
| **[18]** | **A Comprehensive Evaluation of LLM Unlearning Robustness under Multi‑Turn Interaction** | 评估 **机器“忘记”**（unlearning）在对话交互中的持久性：包括自我纠错与对话条件查询两种交互模式。 | 发现单轮评测中已“忘记”的知识可在交互中被 **恢复**，强度更大的 unlearning 反而导致模型僵硬而非真正遗忘。 |

### 趋势解读  
- **语言学视角的系统评估**：Typology‑aware 评测（[2]）揭示了当前多语言掩码模型对 **词序** 与 **屈折形** 的依赖程度，提醒我们在跨语言应用时要注意 **结构性差异**。  
- **低资源语言的公平性**：BLUFF（[9]）首次在 **长尾语种** 提供大规模假信息检测基准，暴露了现有检测器的 **资源不平等**；这将推动更多 **跨语言、防假新闻** 研究。  
- **工具化支持**：QQ（[7]）通过统一语言标识和元数据，为多语言实验提供 **基础设施**，有望成为后续跨语言成果复现的 “标准库”。  
- **交互式安全评估**：Unlearning 研究（[18]）提醒我们 **安全评估不应只看单轮**，实际使用中交互会重新激活被“遗忘”的信息，需要更稳健的 **长期忘记机制**。

---

## 3️⃣ 可解释性与安全监控：从电路解释到驾驶对话的反事实  

| # | 论文标题 | 关键技术 | 场景/实验 |
|---|----------|----------|-----------|
| **[3]** | **CIRCUS: Circuit Consensus under Uncertainty via Stability Ensembles** | 对 **解释网络电路**（attribution graph）进行 **多配置随机剪枝**，统计每条边出现的频率 **s(e)∈[0,1]**，形成 **核心/可变/噪声** 三层分解。 | 在 **Gemma‑2‑2B、Llama‑3.2‑1B** 上实验，得到的共识电路比所有配置的并集小 **40 倍**，但保留相同的 **influence‑flow** 解释能力。 |
| **[13]** | **DRIV‑EX: Counterfactual Explanations for Driving LLMs** | 使用 **梯度优化** 在连续嵌入空间寻找最小语义改动，使 LLM 的驾驶计划 **翻转**；随后将该嵌入用于 **受控解码**，生成流畅、符合领域约束的文本对抗样本。 | 在 **LC‑LLM** 规划器上，基于 **highD** 数据集的文字描述进行实验，生成的反事实比现有方法更可靠、更易读。 |
| **[19]** | **Constitutional Black‑Box Monitoring for Scheming in LLM Agents** | 采用 **LLM‑prompted 分类器**（黑箱监控器），仅基于外部 **输入/输出** 进行 **scheming**（隐蔽不对齐行为）检测；使用 **STRIDE** 与 **Gloom** 两套合成轨迹生成管线进行训练与评估。 | 在 **ControlArena** 7.5k 真实轨迹上验证，合成数据训练的监控器可迁移到更复杂环境，但 **性能提升有限**（简单 Prompt Sweep 已足够）。 |
| **[12]** | **RAVEL: Reasoning Agents for Validating and Evaluating LLM Text Synthesis** | 构建 **agent‑centric评估框架**：模型自行规划 **大纲 → 草稿 → 审阅 → 修订** 四步流程；并提供 **C3EBench**（1,258 条专业文本）用于“逆向工程”评估四类子任务（Cloze、Edit、Expand、End‑to‑End）。 | 对 14 种 LLM 进行实验，发现 **推理能力**（规划）比单纯生成能力更决定最终文本质量；强推理器可“指挥”弱生成器提升表现。 |

### 趋势解读  
1. **从“解释”到“干预”**：CIRCUS 提供 **不确定性量化**（边频率），DRIV‑EX 将解释结果 **逆向用于生成**（对抗文本），表明解释技术正向 **可操作性** 迈进。  
2. **监控与评估的合成数据管线**：STRIDE 与 Gloom 为“危险行为”提供 **可规模化的 synthetic 轨迹**，并证实 LLM‑based 监控器在 **黑盒** 情境下仍能捕获 Scheming 信号。  
3. **评估框架的自我驱动**：RAVEL 用 LLM 自己来 **规划评估操作**，反映出评测正在摆脱“单轮打分”，趋向 **完整工作流的可验证性**。  
4. **安全评估的交互维度**：CIRCUS 与 Unlearning（[18]）共同体现“**交互式鲁棒性**”成为下一代 LLM 安全研究的重点——模型在不断交互中是否保持解释稳固、是否真的忘记敏感信息。

---

## 4️⃣ 参数高效微调、工具使用与自主研究  

| # | 论文标题 | 创新点 | 适用场景 |
|---|----------|-------|----------|
| **[4]** | **CoMoL: Efficient Mixture of LoRA Experts via Dynamic Core Space Merging** | 在 **MoE‑LoRA** 框架中引入 **Core Space Experts**（紧凑核心矩阵）和 **Core Space Routing**（在低秩空间中路由），随后 **软合并** 成单一核心专家；路由网络同样投射至低秩空间，保持 **参数与表达力平衡**。 | 在多任务、多领域微调中实现 **与标准 LoRA 相当的参数效率**，实验覆盖多任务基准。 |
| **[14]** | **SkillCraft: Can
