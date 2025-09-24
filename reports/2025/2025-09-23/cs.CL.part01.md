# 2025-09-23 · cs.CL · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑23  cs.CL 每日研究动态报告**  
（共 65 篇论文，全部基于摘要原文撰写，未进行任何捏造或推断）  

---

## 目录  

1. **热点方向概览**  
2. **图结构、动态图与多模态推理**  
3. **推理、计划与指令遵循的模型创新**  
4. **数据过滤、预训练与高效微调**  
5. **跨语言、跨模态安全与 AI‑生成文本检测**  
6. **领域专用数据集、评测基准与应用**  
7. **评估方法与可解释性新进展**  
8. **模型压缩、长上下文与位置编码**  
9. **值得关注的趋势与未来研究路线**  
10. **全文论文清单（标题+核心贡献）**  

---

## 1. 热点方向概览  

| 方向 | 代表论文（编号） | 关键技术/任务 | 主要贡献 |
|------|------------------|----------------|----------|
| **图结构与动态图推理** | 1、13 | LLM 与图神经网络的交叉、动态文本属性图（DyTAG） | 大规模系统评估 LLM 与图交互模式（prompt / tool / code），提出 **DyGRASP** 结合 LLM 与时间 GNN 捕获“近期‑全局”语义 |
| **推理、计划、指令遵循** | 4、8、27、33、34、56 | 推理‑增强、计划生成、角色冲突、软‑CoT、隐式奖励 | **CCQA** 用生成问题检验循环一致性；**Planorama** 证明用户偏好 ≠ 实际帮助性；**PoT** 多路径思考实现个性化 QA；**Soft Tokens** 引入连续 CoT；**iStar** 隐式步奖励；**Role‑Conflict** 揭示系统‑用户指令冲突的内部表征 |
| **数据过滤与高效微调** | 5、6、15、37、38、48 | 先验过滤、敏感度‑低秩适配、长上下文 SFT、软压缩、RL 预训练、Exact Positional Embedding | **Prior‑based Filter** 用词频统计代替 PPL，提速 1000×；**TsqLoRA** 敏感度驱动的层级低秩适配；**Long‑Context SFT** 发现长上下文微调提升短文本表现；**CompLLM** 段式压缩实现 4×加速；**RLPT** 在预训练数据上做 RL；**ExPE** 精确位置编码实现长序列外推 |
| **跨语言、跨模态安全与检测** | 3、21、22、31、35、42、46、64、65 | AI‑生成文本检测、特征融合、跨语言误导、视觉‑语言安全、填充安全 | **Trace‑Is‑In‑Sentences** 基于结构特征的轻量检测；**MHFD** 与 **DivEye** 对比多特征/“多样性”检测；**Anecdoctoring** 自动多语言、跨文化红队；**SafeCoDe** 对视觉‑语言安全的 Contrastive Decoding；**DRISHTIKON** 多模态文化基准；**Padding** 研究显示填充令模型安全性下降 |
| **领域数据集与垂直应用** | 12、29、40、41、16、17、20、53、63、39、55、28、58 | 远场泰语 ASR、Kyrgyz NER、斯洛伐克议会语料、Wolof 金融意图、金融风险抽取、AEC 基准、医学/专利/皮肤病 VLM、概念空间、数学奥赛、句子唯一性、汉字几何 | 构建 **LOTUSDIS**、**SloPal**、**WolBanking77** 为低资源语音/文本提供基准；**KyrgyzNER** 推动中亚 NER；**Financial Risk Relation** 用 10‑K 自动抽取风险图谱；**AECBench** 量化 LLM 在建筑工程的认知层级；**AutoSpec** 开源专利草稿系统；**GRPO++** 低资源皮肤病 VLM；**Prototype‑Embedding** 提取概念空间；**EEFSUVA** 拓宽数学 Olympiad 测评；**Chandassu** 与 **Chinese‑Char** 分析贡献语言学与文化保育 |
| **评估、可解释性与基准诊断** | 10、18、43、44、45、50、56、60、54、55 | 预测区间、模型差异、合并评估、框架语义、置信校准、信息增益、指令冲突、认知能力剖析、欺骗可逆性 | **Conformal‑Prediction** 为 LLM 评判提供置信区间；**Model‑Diffing** 解析 Gemma‑2 与 SimPO 的能力变化；**Ablation‑Pipeline** 连接行为与内部语言表征；**Frame‑Identification** 验证 LLM 对框架语义的隐式掌握；**Confidence‑Calibration** 在实体匹配中降低过度自信；**GuessingGame** 用信息增益衡量提问质量；**Benchmark‑Profiling** 给出认知能力分解；**Cyclic‑Ablation** 证明欺骗是高度分布式的概念 |
| **长上下文、压缩与位置编码** | 15、37、48、38、30 | 长上下文 SFT、段式压缩、Exact Positional Encoding、RL on PT、层次化聚类 | **Long‑Context SFT** 揭示知识偏好 vs 参数知识；**CompLLM** 线性压缩并可缓存；**ExPE** 位置编码在超长序列上保持低困惑度；**RLPT** 用 RL 探索更长上下文的学习轨迹；**Context‑Aware Taxonomy** 用 LLM‑引导多方面聚类做层次化文献组织 |
| **AI‑生成文本质量、可信度与风险** | 32、59, 22 | “slop” 评估、可信摘要、surprisal 多样性 | **AI‑slop** 通过维度化的标注框架量化低质量文本；**Trustworthy Summarization** 将不确定性与风险感知纳入摘要生成；**DivEye** 用“surprisal 多样性”显著提升检测效果并提供可解释解释 |

> 以上热点均在 2025‑09‑23 这一天的 65 篇论文中出现，形成了 **图‑语言‑多模态交叉**、**高效训练/推理**、**安全与检测**、**细分领域基准** 四大主流潮流。

---

## 2. 图结构、动态图与多模态推理  

### 2.1 代表性工作  

| 编号 | 题目 | 研究问题 | 方法/实验要点 | 关键发现 |
|------|------|----------|---------------|----------|
| **1** | *Actions Speak Louder than Prompts: A Large‑Scale Study of LLMs for Graph Inference* | LLM 在文本密集型图机器学习（如节点分类）中的交互方式到底有哪些优劣？ | 系统化在 5 个变项上做对比：<br>① **交互模式**（prompt、tool‑use、code‑generation）<br>② **数据域**（citation、web‑link、e‑commerce、social）<br>③ **结构特性**（同质 / 异质）<br>④ **特征长度**（短/长文本）<br>⑤ **模型规模** | 1）**代码生成**在长文本或高度节点度的图上表现最佳，克服 token 预算限制；<br>2）所有交互方式在异质图上仍保持竞争力，否定“低同质性导致崩溃”的假设；<br>3）代码生成能够自适应结构/特征/标签的相对重要性，实现灵活信息利用。 |
| **13** | *Global‑Recent Semantic Reasoning on Dynamic Text‑Attributed Graphs with Large Language Models* | 动态文本属性图（DyTAG）需要捕捉 **最近** 与 **全局** 两类时间语义，且在 LLM 推理上成本高。 | **DyGRASP**：<br>① **节点中心隐式推理 + sliding‑window** 捕获短期（最近）语义；<br>② **显式提示 + RNN‑like 链** 捕获长时全局语义；<br>③ **更新/合并层** 融合两者与动态图结构信息。 | 在 DyTAG 基准上 Hit@10 提升最高 **34%**；对不同 Temporal‑GNN 与 LLM 组合都有良好迁移性。 |
| **7** | *UniECG: Understanding and Generating ECG in One Unified Model* | 将 ECG 解读（ECG‑to‑Text）与 ECG 生成（Text‑to‑ECG）统一到单一模型中，突破现有仅单向的 ECG‑LLM 系统。 | 两阶段训练：① 先学 **证据驱动的解释**（ECG→文本）；② 通过 **潜空间对齐** 注入 **文本→ECG** 生成能力。模型可依据输入指令自动切换任务。 | 首个实现 **统一 ECG** 的模型，公开代码、检查点；在医学诊断与信号生成两端都可直接部署。 |

### 2.2 共同趋势  

1. **LLM 与结构化数据的深度融合**：从仅使用 **prompt** 的文字描述，逐步演化为 **代码生成**、**工具调用**、甚至 **双向生成**（UniECG）。  
2. **时序/动态信息的显式建模**：DyGRASP 通过滑动窗口捕获 “近期语义”，而全局链式提示则保留长期演化，标志着 **动态图** 研究正从静态 GNN 向 **LLM‑增强时序推理** 转变。  
3. **可解释性与灵活性并重**：在代码生成模式下，模型能够 **自适应** 结构‑特征‑标签的权重；UniECG 通过 **证据‑驱动的解释** 让医学用户能够追溯生成依据。  

---

## 3. 推理、计划与指令遵循的模型创新  

### 3.1 关键论文  

| 编号 | 题目 | 任务/场景 | 核心方法 | 实验结论 |
|------|------|-----------|----------|----------|
| **4** | *CCQA: Generating Question from Solution Can Improve Inference‑Time Reasoning in SLMs* | 在 **小模型（SLM）** 上提升推理准确度 | **Cycle‑Consistency**：先让模型生成 **答案路径 → 问题**，再用 **Flan‑T5** 评估生成问题与原问题相似度，取最高相似度的答案 | 在 8 种数学/常识基准上均超过 SOTA，成为 SLM 推理的实用基线。 |
| **8** | *A Good Plan is Hard to Find: Aligning Models with Preferences is Misaligned with What Helps Users* | 检验 **计划（plan）** 的用户偏好 vs 实际帮助性 | 使用 **Planorama** 平台收集 4,388 次计划执行数据，比较 **用户偏好**、**计划帮助度（QA 成功）** 与 **模型/奖励** 的对应关系 | 发现 **偏好 ≠ 实际帮助**，模型在“简短、相似度高”等表面特征上受偏好驱动，但这些特征并不预测成功；建议收集真实交互反馈而非仅靠偏好训练。 |
| **27** | *Pathways of Thoughts: Multi‑Directional Thinking for Long‑form Personalized Question Answering* | 长文本、**个性化** QA | **PoT**：在推理阶段让模型在 **推理 / 修正 / 个性化 / 澄清** 四种认知操作之间动态切换，生成多条候选答案后基于 **用户偏好推断** 重新加权 | 在 LaMP‑QA 上相对基线提升 **10.8%**（相对），人类评审偏好率 **66%**。 |
| **33** | *Soft Tokens, Hard Truths* | 用 **连续（soft）** token 表示链式思考（CoT） | 通过 **RL** 学习软 token 的分布（加入噪声的嵌入），无需离线蒸馏；在数学推理基准上 **pass@32** 超过离散 CoT，且在 **out‑of‑domain** 上保持更好保真度 | 软 CoT 在推理多样性上更具优势，且在推理阶段仍可用离散 token 进行标准推断。 |
| **34** | *Agentic Reinforcement Learning with Implicit Step Rewards* |
