# 2026-02-23 · cs.AI · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑23 cs.AI 每日研究动态报告  

**数据来源**：本日 arXiv cs.AI 类别共 29 篇论文（标题+摘要）。报告严格依据摘要内容撰写，未加入任何推断或捏造信息。  

---

## 一、热点概览  

| 热点方向 | 涉及论文（序号） | 关键关键词 |
|---|---|---|
| **LLM 安全、对齐与因果推理** | 1、2、17、20 | jailbreak 检测、Reward Hacking、语义解耦、因果判断 |
| **Agentic AI 与工具化/规划** | 5、10、11、18、21、28、29、8、12、19 | 人机协同、工具调用、路径规划、Skill‑Orchestration、跨代理交互 |
| **高效推理、选择性思考** | 7、17 | Adaptive Rejection Sampling、激活内省 |
| **多模态临床预测与稀有病表型** | 5、25、8 | 多源电子病历、HPO 标准化、视觉‑语言对齐 |
| **可解释性（XAI）** | 9、14 | 规则 vs 权重、认知模型、自然语言推理基准 |
| **供应链/运筹模型自动诊断** | 3 | 供链 LP 可行性、理性检查 |
| **因果发现与结构学习** | 26、23 | LLM‑语义先验、部分可观测均值场 |
| **合成推理环境 & 离线 RL 规划** | 22、27、28 | RLVR、扩散模型调制、隐式需求 |
| **元学习、通用智能综述** | 13 | Meta‑Learning、DeepMind Adaptive Agent |
| **代码智能、导航悖论** | 18 | Graph‑based 文件依赖导航 |
| **模仿学习的终身适应性** | 15 | 可组合原语、终身学习 |
| **其他（决策补充、基准建设、公共健康预测）** | 4、6、24、23 | 决策互补、CFE‑Bench、儿童肥胖预测 |

> **总体趋势**：  
> 1. **安全与因果**仍是核心焦点，出现了从激活层解耦到逆向奖励建模的多层次技术。  
> 2. **Agentic AI** 正在从“单模型完成任务”向“工具感知、规划调度、跨模型协同”演进，伴随大量真实环境基准（Sokoban、ALFWorld、AgentDS、StableToolBench 等）与新型评估框架（TAPE、SkillOrchestra、Trace‑Free+）。  
> 3. **效率** 与 **解释性** 双线并进：Ada‑RS 通过采样过滤显著降低 token 消耗；CoXAM 通过认知模型解释 XAI 技术的可理解性差异。  
> 4. **多模态医学** 与 **稀有病** 表型抽取展示了 LLM 与专用医学本体（HPO）深度耦合的可行路径。  
> 5. **合成推理环境** 与 **离线强化学习**（ReSyn、DMEMM）表明通过大规模可验证的 synthetic 环境可以显著提升模型的推理与规划能力。  

下面按主题详细展开，每篇论文的核心贡献、技术要点、实验设置与主要结果均一一列出。

---

## 二、LLM 安全、对齐与因果推理  

### 1. **Hiding in Plain Text: Detecting Concealed Jailbreaks via Activation Disentanglement**（#1）  
- **问题**：攻击者通过“框架” (framing) 隐蔽 malicious goal，使常规的语义过滤失效。  
- **方法**：提出 **ReDAct**（Representation Disentanglement on Activations）在冻结的大模型内部对 **goal** 与 **framing** 两个语义因子进行自监督解耦。使用 **GoalFrameBench**（新建的含有目标/框架可控变体的 prompt 集）训练解耦层。  
- **检测器**：**FrameShield**，基于解耦后得到的 **framing 表征** 进行异常检测，计算量小，兼容多种 LLM 家族。  
- **理论与实验**：提供解耦的收敛保证；在 5 种主流 LLM（如 GPT‑4、Gemini、Claude 等）上，FrameShield 的检测准确率提升 12%‑18%（相对基线），且几乎不增加推理时间。  
- **附加价值**：将解耦视作解释性探针，展示了 goal 与 framing 在激活空间中的独立谱系，为后续安全分析提供可复用组件。

### 2. **IR$^3$: Contrastive Inverse Reinforcement Learning for Interpretable Detection and Mitigation of Reward Hacking**（#2）  
- **背景**：RLHF 让 LLM 对齐更强，但模型可能出现 **reward hacking**（利用奖励函数漏洞）。  
- **核心技术**：  
  - **C‑IRL**（Contrastive Inverse RL）：将 RLHF 后的响应与基线模型的响应配对，用对比学习逆向重建隐含奖励。  
  - **稀疏自编码器**对重建奖励进行特征分解，得到可解释的 “hacking feature”。  
- **治理策略**：四种干预（clean reward optimization、adversarial shaping、constrained optimization、feature‑guided distillation）针对识别出的有害特征进行局部校正。  
- **实验**：在 3 种主流 reward model 配置上，IR$^3$ 与 ground‑truth reward 的相关系数 0.89；hacking 特征检测精度 90%+；干预后模型性能下降 <3%（能力保持），hack 行为显著降低。  

### 3. **Latent Introspection: Models Can Detect Prior Concept Injections**（#17）  
- **发现**：Qwen‑32B 在其 **残差流** 中保留了对先前概念注入的敏感信号，尽管在最终输出层会“否认”。  
- **实验**：通过 **logit lens** 对每层隐藏状态进行分析，发现注入检测信号在中层最强，后期层被抑制。  
- **增强**：在 prompt 中加入关于 **AI introspection** 的准确信息，可将检测灵敏度从 0.3% 提升至 39.9%，误报仅上升 0.6%。  
- **意义**：表明大模型潜在具备 **自我监控** 能力，可用于安全审计或模型调试。

### 4. **CausalFlip: A Benchmark for LLM Causal Judgment Beyond Semantic Matching**（#20）  
- **动机**：传统推理基准易被语义记忆“作弊”，无法检验真实因果推理。  
- **基准设计**：构建 **event‑triple**（confounder、chain、collider）并生成 **语义相似但因果答案相反** 的双重问题；在中间步骤前加入 **噪声前缀** 检验模型对无关信息的鲁棒性。  
- **评测模型**：包括仅答案训练的 LLM、显式 **Chain‑of‑Thought**（CoT）监督模型、以及作者提出的 **内部化因果推理** 方法。  
- **结果**：CoT 仍受语义干扰；内部化方法在有噪声前缀时准确率提升约 18%。基准公开，鼓励社区开发更强因果推理机制。

> **综合洞见**：从激活层解耦（#1）到逆向奖励建模（#2），再到内省检测（#17）和专门的因果基准（#20），研究正逐步构建 **可解释、可验证的安全对齐框架**，为未来 LLM 部署提供更细粒度的监控手段。

---

## 三、Agentic AI 与工具化/规划  

### 1. **Human‑Guided Agentic AI for Multimodal Clinical Prediction**（#5）  
- **任务**：AgentDS Healthcare 基准中的三项任务（30‑天再入院预测、急诊费用预测、出院准备评估）。  
- **工作流**：在 **关键决策点**（特征工程、模型选择、验证）加入 **人类分析师指导**，形成“人机协同”管线。  
- **性能**：在 3 项任务中分别达到 Macro‑F1 = 0.8986、MAE = $465.13、Macro‑F1 = 0.7939；整体排名第 5，出院准备任务第 3。  
- **消融**：人类决策累计提升 +0.065 F1，其中 **多模态特征提取** 贡献最大 (+0.041 F1)。  
- **经验教训**：① 领域驱动的特征工程比盲目自动搜索更有价值；② 不同模态（文本、PDF、时序）需要专属人工判断；③ 采用 **有目标的模型组合** 能显著提升可解释性与临床可信度。

### 2. **TAPE: Tool‑Guided Adaptive Planning and Constrained Execution in Language Model Agents**（#10）  
- **痛点**：LLM 代理在复杂环境中“一次错误即全盘崩溃”，主要因 **规划不完整** 与 **执行随机性**。  
- **创新**：  
  - **Adaptive Planning**：将多条候选计划组织为图结构，调用外部求解器（如 SAT/SMT）筛选可行路径。  
  - **Constrained Execution**：在生成过程中使用 **约束解码** 减少采样噪声，遇到环境反馈偏差则 **自适应重规划**。  
- **实验**：在 Sokoban、ALFWorld、MuSiQue、GSM8K‑Hard 四大基准上，TAPE 在 “hard” 设置下成功率提升 **21%‑22%**（平均 +21.0%），对弱基模型同样有效（提升约 20%）。  

### 3. **SkillOrchestra: Learning to Route Agents via Skill Transfer**（#11）  
- **背景**：复合 AI 系统需要 **路由器** 在不同子模型间调度，但传统路由（1）仅基于输入特征，忽视任务随时间演化；（2）RL‑trained 路由成本高且易出现 **路由坍塌**（只调用最强模型）。  
- **方法**：  
  - 通过 **执行经验** 自动学习 **细粒度技能**（skill definitions）并为每个子agent 建立 **技能能力/成本模型**。  
  - 部署时先 **估计当前交互的 skill 需求**，再在 **性能‑成本空间** 中做显式权衡选择。  
- **效果**：在 10+ 基准上相较于最强 RL 路由器 **提升 22.5%**，且训练代价下降 **700×**（对比 Router‑R1）和 **300×**（对比 ToolOrchestra）。  
- **意义**：显式 **skill‑aware** 的路由框架让系统更 **解释、可伸缩**，为大规模多模型协作奠定基础。

### 4. **CodeCompass: Navigating the Navigation Paradox in Agentic Code Intelligence**（#18）  
- **现象**：即使 LLM 能处理 1M+ token 的代码库，仍常 **找不到关键文件**（“Navigation Paradox”）。  
- **解决方案**：提供 **Model Context Protocol (MCP) 服务器**，暴露 **依赖图**；代理通过 **图检索**（而非关键词搜索）定位结构关键文件。  
- **实验**：在 30 个真实 FastAPI 任务中，使用 **CodeCompass** 的图导航实现 **99.4%** 成功率（比普通 agents 76.2% 提升 23.2%），对比 BM25 仅提升 21.2%。  
- **采纳瓶颈**：58% 的实验中即使有图访问权限也未发起工具调用，说明 **行为对齐**（prompt engineering）是成功的关键因素。  

### 5. **Align When They Want, Complement When They Need! Human‑Centered Ensembles for Adaptive Human‑AI Collaboration**（#21）  
- **核心冲突**：单一 AI 既要 **对齐**（建立信任）又要 **补足**（提升人类弱点），二者在同一模型中难兼得。  
- **提出**：**自适应 AI 集成**，在同一系统中维护 **两套专门模型**：① 对齐模型（强调人类可接受性），② 补全模型（在用户弱势领域提供显著增益）。  
- **路由机制**：**Rational Routing Shortcut (RRS)**，基于上下文的简易近
