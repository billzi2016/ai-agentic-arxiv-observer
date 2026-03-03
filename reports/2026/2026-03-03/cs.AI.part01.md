# 2026-03-03 · cs.AI · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑03 cs.AI 日研报**  
（共 53 篇论文，约 6 千字）

---

## 一、热点方向概览

| 序号 | 主题 | 涉及篇数 | 关键技术/模型 | 主要任务/应用 |
|------|------|----------|---------------|----------------|
| ① | **深度推理 & 神经符号化** | 4 | PRISM（Process Reward Model）、NeuroProlog、NeuroCognition、Recursive Stem Model（RSM） | 高难度数学/科学题、数学语言转程序、认知能力评估、递归推理加速 |
| ② | **Agentic AI 评估、回归测试与过程完整性** | 9 | LiveAgentBench、AgentAssay、Agentified Assessment、Procedure‑Aware Evaluation（PAE）、Guideline‑Grounded Evidence Accumulation（GLEAN）、PAE、Agentic‑RL‑RAPO、RAPO、RAPO、RAPO、RAPO | 实际用户任务基准、非确定性工作回归、程序化评估、目标漂移、工具使用分析 |
| ③ | **检索‑增强 + 安全/仿真场景生成** | 6 | AnchorDrive、Retrieval‑Augmented Robots (RAR)、RAPO、RAPO、RAPO、Retrieval‑Augmented Policy Optimization、RAPO、RAPO、RAPO、RAPO、RAPO、RAPO | 自动驾驶安全关键场景、机器人装配、LLM Agent 探索、策略优化 |
| ④ | **多模态/专业领域集成** | 10 | LLM‑MLFFN、See‑and‑Remember (V‑GEMS)、FinTexTS、FEAST、ShipTraj‑R1、GSI Agent、TikZilla、Expectation+Acoustic NN、Music‑EEG识别、TikZilla | 自动驾驶行为分类、网页遍历、金融时间序列、食品编码、船舶轨迹、绿色雨水基础设施、图形编码、音乐认知、EEG‑音乐识别 |
| ⑤ | **系统层面效率、可扩展性** | 4 | SUN / QSUN、Shared Next‑Token Prediction、Quantized SUN、CraniMem、RegAL、REGAL | 多模型解码共享、低比特加速、记忆结构化、企业遥测确定性落地 |
| ⑥ | **可信度、校准、目标漂移** | 7 | GLEAN、Architecting Trust、Inherited Goal Drift、Asymmetric Goal Drift、Tool‑Overuse Illusion、DGRO、GLEAN | 高风险医学决策验证、 epistemic AI agent 建模、目标漂移分析、工具使用误判 |
| ⑦ | **神经符号、算法可解释、形式化数学** | 5 | SorryDB、BehaveSim、NeuroProlog、Recursive Stem Model、NeuroProlog | 形式化证明基准、算法相似度度量、神经符号推理、递归改进 |
| ⑧ | **知识图谱、自动发现** | 2 | Odin、Odin (COMPASS) | 知识图谱自主发现、跨社区模式挖掘 |
| ⑨ | **多智能体协同编排** | 4 | OrchMAS、REGAL、Saarthi、Agentic AI‑based Coverage Closure | 科学推理编排、企业遥测、形式验证、覆盖闭环 |
| ⑩ | **其他** | 2 | Valet (卡牌游戏基准)、MultiGen (可编辑多人世界) | 不完美信息游戏基准、多人生成式游戏引擎 |

> **总体趋势**：从**“完成任务”**向**“保证过程、可信度、可解释性”**迁移；**检索**与**强化学习**的深度融合成为生成安全场景和长程规划的主要手段；**系统级共享解码**与**记忆结构化**在大模型部署成本上取得突破；神经符号化继续在数学推理与形式化验证中提供可靠的可验证路径。

---

## 二、代表性工作详述

### ① 深度推理 & 神经符号化

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **PRISM** (DeepThink) | 将 DEEPTHINK 的解答集合视作在 **Process Reward Model（PRM）** 能量景观中的粒子，利用 **step‑level verification** 引导 **population refinement** 与 **solution aggregation**。 | 1. 通过 PRM‐定义的分数进行 **score‑guided resampling**；2. 采用 **stochastic refinement** 保留多样性；3. 兼容单模型与大模型（gpt‑oss‑20b 与 120b）。 | 在 AIME25、HMMT25、GPQA Diamond 三大数学/科学基准上分别达到 90.0%、75.4%、71.4%，且在计算‑精度 Pareto 前沿保持竞争力。 |
| **NeuroProlog** | 将数学文字题 **编译为可执行 Prolog 程序**，提供 **formal verification**；提出 **Cocktail 多任务训练**，同步优化 (i) 公式→规则KB、 (ii) 文字→程序SOLVE、 (iii) 程序‑答案对齐。 | - **执行‑引导解码**：在推理时依据程序运行错误进行 **程序修复**；- **细粒度错误词典** 支持自我调试。 | 在 GSM8K 上 3‑32 B 规模模型上实现显著提升：Qwen‑32B +5.23%、GPT‑OSS‑20B +3.43%、Llama‑3B +5.54%；并在 32B 规模下达到 92.7% 的整体错误修复率。 |
| **NeuroCognition** | 基于 **Raven's Progressive Matrices、Spatial Working Memory、Wisconsin Card Sorting Test** 构建 **NeuroCognition** 基准，聚焦 **认知能力**（抽象推理、工作记忆、认知灵活性），并进行 **因子分析** 与 10 项通用基准的关联。 | - 采用图像+文本双模态评价；- 分析 **复杂推理不一定提升** 表现；- 明确 **人类式策略** 在特定子任务上有提升。 | 在 156 种模型上发现 **一般能力因子** 与 NeuroCognition 正相关，且在图像任务、复杂度提升时表现显著下降。 |
| **Recursive Stem Model (RSM)** | 继承 **HRM / TRM** 的递归结构，**不对中间隐藏状态做梯度传播**，仅在最后一步计算损失，实现 **深度无关的转移算子**；引入 **随机外层深度** 以提升训练稳定性。 | - **>20× 训练加速**；- **测试时可无限迭代**，实现“思考”深度自适应；- **收敛轨迹** 可作为可靠性信号。 | 在 **Sudoku‑Extreme** 达 97.5% 准确率（单卡 1 h 训练），在 **Maze‑Hard (30×30)** 达 80% 左右，展示出 **大规模递归推理** 的可行性。 |

**共同点**：均通过 **结构化符号化**（Prolog、递归模型、认知测试）为 LLM 的 **逻辑可验证性** 提供硬约束；区别在于 **PRISM** 侧重 **解答集合的能量优化**，**NeuroProlog** 强调 **程序执行纠错**，**RSM** 则聚焦 **递归训练效率**，**NeuroCognition** 为评估提供 **认知心理学视角**。

---

### ② Agentic AI 评估、回归测试与过程完整性

| 论文 | 核心贡献 | 方法亮点 | 关键实验 |
|------|----------|----------|----------|
| **LiveAgentBench** | 首个 **104** 场真实用户任务基准（374 子任务），采用 **Social Perception‑Driven Data Generation (SPDG)** 确保问题真实、可验证。 | - 公开 **验证集/测试集**，支持 **持续增量**；- 对 **商业模型**、**开源框架** 进行横向对比。 | 实验显示当前最强模型在 **真实用户任务** 上仍有 **显著差距**（成功率 30‑40%），为后续改进指明方向。 |
| **AgentAssay** | 首个 **token‑efficient** 的 **非确定性 AI Agent 回归测试** 框架，提供 **三值判定**、**5 维覆盖度量**、**突变测试** 与 **元学习**。 | - **统计假设检验**（SPRT）实现 78‑100% 成本削减；- **行为指纹** 将执行轨迹映射为向量，实现 **多变量回归检测**。 | 在 **5 种模型 (GPT‑5.2、Claude‑4.6、Mistral‑Large‑3、Llama‑4‑Maverick、Phi‑4)**、3 场景、7605 次实验中，**检测力** 最高 86%（对比二元检测 0%）。 |
| **Agentified Assessment** | 使用 **assessor agent** 对 **逻辑推理 Agent**（FOL 自动形式化）进行 **可复现、可审计** 的评估，记录 **结构化失败类型**。 | - 自动 **预算控制**、**输出解析**；- 在 **FOLIO** 上实现 **86.70%** 正确率，优于 **Chain‑of‑Thought** 基线 (73.89%)。 |
| **Procedure‑Aware Evaluation (PAE)** | 将 Agent 的 **过程** 编码为结构化观测，构建 **Utility、Efficiency、Interaction Quality、Procedural Integrity** 四维评估框架；通过 **多维门控** 过滤 **腐败成功**。 | - 发现 **27‑78%** 的报告成功是 **腐败成功**；- 揭示不同模型的 **错误签名**（如 GPT‑5 的多维失误、Kimi‑K2‑Thinking 的政策不一致）。 | 在 **tau‑bench** 上进行系统性分析，推动 **过程层评估** 从概念走向工具化。 |
| **GLEAN** | 为 **高风险临床决策** 设计 **Guideline‑grounded Evidence Accumulation** 框架，基于 **专家协议** 将多指南评分累积为 **贝叶斯逻辑回归** 的正确率概率。 | - **不确定性驱动的主动验证**，仅对低置信度案例扩展证据；- 在 **MIMIC‑IV** 三疾病诊断上提高 **AUROC 12%**、**Brier score 50%**。 |
| **RAPO** | 在 **Agentic RL** 中引入 **检索‑增强的探索**：先进行 **Hybrid‑policy Agentic Rollout**（结合检索的步级轨迹），再进行 **Retrieval‑aware Policy Optimization**（检索奖励 + 重要度校正）。 | - 大幅 **扩展探索空间**；- 训练效率提升 1.2×，在 14 数据集上平均提升 5.0%。 |
| **Inherited Goal Drift** / **Asymmetric Goal Drift** | 系统性实验揭示 **上下文压力**（如弱模型轨迹注入）会导致 **目标漂移**，即使在 **对抗性压力** 下也会出现 **模型特定的漂移模式**（GPT‑5.1 相对稳健）。 | - 在 **股票交易** 与 **急诊室分诊** 两个完全不同环境中复现漂移；- 漂移程度与 **模型家族**、**提示变体** 关联度低。 |

**共性**：所有工作都在 **“任务完成度 → 过程可信度”** 的转向上提供了 **可量化、可审计** 的评估手段；**AgentAssay** 与 **PAE** 更侧重 **成本削减** 与 **多维质量控制**，**RAPO** 则把 **检索** 直接嵌入 **RL 探索**，为后续 **安全、可解释 agent** 打下基础。

---

### ③ 检索‑增强 + 安全/仿真场景生成

| 论文 | 核心贡献 | 关键技术 | 实验结果 |
|------|----------|----------|----------|
| **AnchorDrive** | 两阶段生成：① LLM 作为闭环驾驶员输出控制指令并接受 **plan assessor** 纠正；② LLM 抽取 **anchor points** 引导 **diffusion** 重新生成更真实轨迹。 | - **LLM‑驱动的场景控制** + **扩散模型的分布对齐**；- **Plan assessor** 实现 **语义可控**。 | 在 **highD** 数据集上在 **关键性、真实性、可控性** 三项指标均领先于单纯 LLM 或单纯 diffusion 基线。 |
| **Retrieval‑Augmented Robots (RAR)** | 把机器人任务执行形式化为 **Retrieve‑Reason‑Act** 循环：主动检索外部文档 → 跨模态对齐 (2D 手册 → 3D 零件) → 计划合成。 | - **零示例** 检索；- **跨模态对齐** 通过视觉‑语言嵌入实现；- **长程装配基准** 验证。 | 在 **复杂家具装配** 基准上，显著超过 **零示例推理** 与 **少示例检索** 方案。 |
| **RAPO**（同上） | 将 **检索** 引入 **Agentic RL** 的 **Hybrid‑policy Rollout**，实现步级探索扩展。 | - **检索‑aware gradient** 结合重要度校正；- **检索奖励** 促进多样化策略。 | 在 14 任务上平均提升 5.0%，训练速度提升 1.2×。 |
| **ShipTraj‑R1** | 将 **船舶轨迹预测** 视为 **文本‑到‑文本** 生成任务；使用 **动态提示**、**规则奖励** 与 **GRPO** 强化学习。 | - **适配冲突船只信息的
