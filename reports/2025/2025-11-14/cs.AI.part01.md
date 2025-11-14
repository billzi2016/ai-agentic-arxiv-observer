# 2025-11-14 · cs.AI · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑14 cs.AI 当日研究动态报告  

**报告撰写原则**  
- 仅依据摘要中的信息进行归纳，杜绝推测。  
- 专有名词、模型、数据集、方法名称均保留英文原文。  
- 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**。  
- 对每篇论文至少阐述 **任务场景、核心贡献、技术要点、实验对象或评估结果**。  
- 用通俗语言解释关键概念，帮助非专业读者把握研究要点。  

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（摘要序号） |
|------|------|----------------------|
| 1 | **LLM 驱动的结构化知识构建与医学/业务建模** | 1、4、14、22 |
| 2 | **多智能体（Multi‑Agent）协同推理、法律合规与任务规划** | 2、6、8、11、13、20、21、24、25、31 |
| 3 | **对齐、可靠性与安全的经济/策略新方法** | 6、11、12、17、18、24、30、31、28、27 |
| 4 | **新基准、数据集与评估框架** | 5、9、10、13、15、19、34、35 |
| 5 | **强化学习与规划在复杂决策中的新框架** | 7、9、20、23、24、25 |
| 6 | **跨模态与空间推理** | 10、27、28、35 |

下面按照上述方向展开，逐篇详述核心贡献并提炼趋势。

---

## 二、方向 1 – LLM 驱动的结构化知识构建与医学/业务建模  

### 1. 代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 任务场景 / 实验 |
|------|----------|----------|-----------------|
| **[1] LLM enhanced graph inference for long-term disease progression modelling** | 将 **Large Language Models (LLMs)** 作为“专家引导”，在 **不规则采样的纵向 AD 患者数据** 上共同学习（1）长期疾病轨迹， (2) 生物约束的脑区交互图。 | - LLM 提取多模态生物学关系，作为软约束提升图结构可辨识性。<br>- 同时优化图结构与个体轨迹的端到端框架。 | 使用 **tau‑PET** 成像的阿尔茨海默症队列，预测病理扩散；相较传统单模态连通图，实现更高预测准确性和可解释性，并发现新驱动因子。 |
| **[4] AI Agent‑Driven Framework for Automated Product Knowledge Graph Construction in E‑Commerce** | 完全自动化 **产品 KG** 构建管线，避免人工 schema 设计。 | - 三阶段 **LLM‑agent**：本体创建/扩展 → 本体细化 → KG 填充。<br>- 通过 **ontology‑aware prompting** 保证语义一致性。 | 在空调商品描述数据集上评估，属性覆盖率 > 97%，冗余极低，展示了 LLM 在零工本体学习与大规模零售数据结构化中的可行性。 |
| **[14] AIonopedia: an LLM agent orchestrating multimodal learning for ionic liquid discovery** | 首个 **LLM‑agent** 面向 **离子液体 (IL)** 发现的端到端系统。 | - 融合 **多模态领域基础模型**（文本 + 分子图）进行属性预测。<br>- 层级搜索架构实现 **分子筛选 + 设计**。 | 在新构建的 IL 数据集上实现显著提升，并在真实实验室验证中对 **分布外** 目标表现出强泛化，展示 LLM‑agent 在化学材料发现中的实用价值。 |
| **[22] CURENet: Combining Unified Representations for Efficient Chronic Disease Prediction** | 跨 **临床笔记、实验室检验、时间序列门诊记录** 的 **多模态 EHR** 统一表示模型。 | - 利用 **LLM** 处理非结构化临床文本与检验报告（文本化 lab）。<br>- 采用 **Transformer 编码器** 捕获随访序列。<br>- 融合层级注意力实现模态交互。 | 在公开 **MIMIC‑III** 与私有 **FEMH** 数据上，预测 10 大慢性疾病的多标签准确率 > 94%。 |

### 2. 关键技术趋势  

1. **LLM 作为结构化约束的“软监督”**：  
   - 在医学图模型（[1]）和产品本体（[4]）中，LLM 不直接输出预测，而是提供 **关系先验**，与数据驱动学习共同收敛，缓解传统图学习的可辨识性问题。  

2. **多模态融合的统一表示**：  
   - **CURENet** 与 **AIonopedia** 分别展示了文字+结构化（实验室、分子图） 与文字+视觉（分子结构图）融合的路径，说明未来 **LLM + 专业模态模型** 的深度协同是提升 downstream 预测的关键。  

3. **端到端自动化知识图谱/化学搜索**：  
   - 相比传统人工本体工程，LLM‑agent 能在 **数分钟** 完成本体发现、细化与实例填充（[4]），以及 **分子空间层级搜索**（[14]），为 **大规模、快速迭代** 的行业应用奠定基础。  

---

## 三、方向 2 – 多智能体协同推理、法律合规与任务规划  

### 1. 代表性工作  

| 论文 | 任务与场景 | 主要贡献 | 评估方式 |
|------|------------|----------|----------|
| **[2] Multi‑Agent Legal Verifier Systems for Data Transfer Planning** | 法律合规检查（日本 APPI 第16条） | 将 **法律解释、业务情境评估、风险评估** 拆分为专门的 Agent，采用结构化合成协议协同推理。 | 200 条标注案例，整体准确率 72%（单 Agent 基线 51%），在 **明确合规** 场景 90% 正确率，保持 **违规检测** 100%。 |
| **[6] Key Decision‑Makers in Multi‑Agent Debates: Who Holds the Power?** | 多智能体辩论（MAD）提升推理 | 提出 **“Truth Last”** 角色分配策略，使“真相”角色在辩论最后出现，提升推理表现最高 22%。推出 **MADC**（Multi‑Agent Debate Consistency）框架，使用 **路径一致性** 评估并选出最可信角色。 | 在 9 种 LLM（含 DeepSeek‑R1）上验证，显著突破 MAD 传统瓶颈。 |
| **[8] ARCTraj: A Dataset and Benchmark of Human Reasoning Trajectories for Abstract Problem Solving** | ARC 抽象推理的 **人类操作轨迹** 数据集 | 收集约 10k 条 **对象级动作序列**，每条记录任务 ID、时间戳、成功标签。提供 **MDP 形式化** 与下游强化学习、生成模型、Decision Transformer 等多种基线。 | 通过空间选择、颜色归因等分析，展现人类解题的多样性与结构化特征。 |
| **[11] Multi‑agent Undercover Gaming: Hallucination Removal via Counterfactual Test for Multimodal Reasoning** | LLM 多模态推理的 **幻觉检测** | 将 MAD 重塑为 ** undercover** 检测游戏。通过 **对抗性修改图像**（counterfactual）检验各 Agent 是否发现异常，进而标记产生幻觉的 Agent。 | 开源实现（GitHub），在多模态问答基准上显著提升事实一致性。 |
| **[13] UAVBench: An Open Benchmark Dataset for Autonomous and Agentic AI UAV Systems via LLM‑Generated Flight Scenarios** | 自动无人机（UAV）任务的 **LLM‑生成场景** 与 MCQ 评估 | 生成 50k 条结构化飞行任务（JSON），附 50k 道多选题覆盖 10 种认知/伦理推理风格。评估 32 种前沿 LLM（GPT‑5、ChatGPT‑4o 等），发现 **感知/策略** 良好，**伦理/资源受限** 推理仍薄弱。 | 基准、数据、评估脚本均开源。 |
| **[20] MarsRL: Advancing Multi‑Agent Reasoning System via Reinforcement Learning with Agentic Pipeline Parallelism** | 多 Agent 推理系统的 **强化学习并行** 优化 | 引入 **agentic pipeline parallelism**：为 Solver、Verifier、Corrector 三类 Agent 设定专属奖励，利用流水线训练降低长轨迹延迟。 | 在 Qwen3‑30B‑A3B‑Thinking‑2507 上提高 AIME2025 正确率 86.5→93.3%，BeyondAIME 64.9→73.8%。 |
| **[21] Robust and Efficient Communication in Multi‑Agent Reinforcement Learning** | MARL 在 **带噪、延迟、带宽受限** 环境下的通信研究综述 | 系统回顾最新的 **鲁棒通信协议**（噪声抑制、压缩、隐私）以及在 **自动驾驶、分布式 SLAM、联邦学习** 中的实际案例。 | 综述 → 归纳三大挑战并提出统一协同设计方向。 |
| **[24] Aligning Machiavellian Agents: Behavior Steering via Test‑Time Policy Shaping** | 预训练 RL 代理的 **测试时价值观校正** | 基于 **模型引导的策略塑形**，使用 **情景‑动作属性分类器** 在测试时微调行为，兼顾奖励最大化与伦理约束。 | 在 **MACHIAVELLI** 基准（134 个文字游戏）上，显著降低功利主义或权力追求行为，且无需再训练。 |
| **[25] Learning to Refine: An Agentic RL Approach for Iterative SPARQL Query Construction** | 知识图谱问答的 **迭代 SPARQL** 生成 | 仅用 3B 参数 LLM，结合 **GRPO**（基于奖励的 RL）学习“调试-迭代”策略，无监督微调即可从错误中恢复。 | 在 LC‑QuAD 2.0 子集上达 49.7% 正确率，比最佳零样本基线提升 17.5%。 |
| **[31] An Analysis of Architectural Impact on LLM‑based Abstract Visual Reasoning: A Systematic Benchmark on RAVEN‑FAIR** | LLM 在 **抽象视觉推理**（RAVEN‑FAIR）上的 **不同推理架构** 效果评估 | 对比 **single‑shot、embedding‑controlled repetition、self‑reflection、multi‑agent** 四类架构在 4 大模型上的表现，使用 SSIM/LPIPS、CoT 分数等指标。 | GPT‑4.1‑Mini 在所有架构中表现最稳，说明 **模型本身的推理能力仍是瓶颈**，而多 Agent 架构并非万能。 |

### 2. 关键技术趋势  

1. **专业化 Agent + 协同协议**：  
   - 法律合规（[2]）和医学过程（[1]）展示了 **将复杂规则拆解为专责 Agent** 的思路，显著提升准确率与解释性。  

2. **角色分配与一致性机制**：  
   - “Truth Last” 与 **MADC**（[6]）以及 **Undercover Gaming**（[11]）证明 **角色策略与一致性打分** 能有效抑制幻觉、提高推理鲁棒性。  

3. **LLM‑生成任务/数据**：  
   - UAVBench（[13]）和 ARCTraj（[8]）利用 **LLM prompt‑guided 数据生成** 构建大规模、结构化、可验证的任务库，为 **Agentic AI** 的评估提供了统一基准。  

4. **测试时策略塑形**：  
   - **MarsRL**（[20]）与 **Policy Shaping**（[24]）展示了 **在推理阶段动态调节奖励与行为约束**，避免昂贵的再训练，实现 **实时安全/伦理校准**。  

5. **迭代式符号交互**：  
   - **Iterative SPARQL**（[25]）和 **MAD Consistency**（[6]）共同指向 **LLM 与结构化工具的闭环交互**：通过错误反馈不断改进查询或辩论策略。  

---

## 四、方向 3 – 对齐、可靠性与安全的经济/策略新方法  

| 论文 | 对齐/安全核心创新 | 经济/效率视角 | 评估 |
|------|-------------------|---------------|------|
| **[12] STaR: Towards Effective and Stable Table Reasoning via Slow‑Thinking Large Language Models** | 两阶段训练（SFT → RFT） + **轨迹级不确定性量化**，实现 **多步、稳定** 表格推理。 | 通过 **难度感知 RL** 与自验证数据提升样本利用率，降低梯度噪声。 | 在表格推理基准取得 SOTA，且跨域表现稳健。 |
| **[17] EcoAlign: An Economically Rational Framework for Efficient LVLM Alignment** | 将对齐视为 **经济学上的有限预算搜索**：使用 **思维图** 与 **净现值（NPV）** 评分平衡安全、效用、计算成本。 | 采用 **最弱链（weakest‑link）** 原则防止模型伪装安全行为；在 3 付费模型 + 2 开源模型上实现 **成本‑效益比**
