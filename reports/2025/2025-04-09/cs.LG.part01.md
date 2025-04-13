# 2025-04-09 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑09  cs.LG（机器学习）每日研究动态报告**  
（共 63 篇论文，全文标题和摘要已全文收录，以下分析严格基于原文信息，未进行任何捏造或推断）

---

## Ⅰ. 当日热点概览

| 热点方向 | 关键技术 | 代表性论文（编号） |
|----------|----------|-------------------|
| **LLM 与大模型的跨模态、推理与可忘记化** | Encoder‑Adapter‑LLM 解码器、记忆删除难度（MRD）、Preference‑Unlearning 双层优化、零样本/少样本时间序列预测、全参微调的子空间约束 | 1、11、12、40、60、36 |
| **图神经网络（GNN）在异构/异质图、时序图与图编辑距离中的突破** | 多粒度与隐式信息聚合、全局导向一次对齐、可学习的邻居采样、图‑Enhanced DeepONet | 4、10、52、59、34 |
| **鲁棒性、可靠性与安全性** | 资源受限 DNN 的容错集成、噪声鲁棒的时空预测、标签噪声稳健目标、模型解释的危害警示、交叉属性安全审计 | 6、13、23、22、58、44 |
| **高效/可扩展 Transformer 与新型注意力机制** | 圆卷积注意力（CAT）、忘记门剪枝（ACP）、自适应计算剪枝、Free Random Projection、Low‑Rank Meta‑Prompting（FM‑LoRA）| 16、29、30、46、62 |
| **自动实验、贝叶斯优化与在线分布漂移** | 多目标贝叶斯优化（MOBO）+ Pareto 前沿、黑盒在线适配、HPO 可解释 SHAP、半带宽 FTPL 进阶 | 2、14、47、50 |
| **可解释/生成模型的结构化创新** | Kolmogorov‑Arnold 网络（KAN）、塑性张量网络、模糊加性模型（FAME）、Bregman‑Hausdorff 距离、深层 Sturm‑Liouville 正则化 | 5、18、33、51、41 |
| **领域应用驱动的模型创新** | 电信用户行为建模、风向瞬时预报、航空/列车故障诊断、医药早筛、多模态交通流估计、材料发现、植物病害、代谢综合征预测等 | 1、3、42、59、55、53、31、63 |

> **总体趋势**：  
> 1. **LLM 正在向多模态、可编辑（unlearning）以及高效推理方向快速渗透**，尤其是将 LLM 作为“通用骨干”用于时间序列、图数据和因果推理；  
> 2. **图学习从单一同质图向 heterophily、时序与图编辑距离的统一建模演进**，出现了“多粒度‑隐式”聚合和“一步全局对齐”两类高效框架；  
> 3. **安全与可信 AI 的交叉审视**（如 22、44、58）从警示性立场到系统性交互分析，凸显了“单向改进会牺牲其他维度”的现实风险；  
> 4. **硬件‑友好与低功耗的神经网络（SNN、量化）正逐步落地**（19、20、46），并与 Neuromorphic 中间表示、SpiNNaker2 等平台深度耦合；  
> 5. **自动实验与在线学习的理论与系统实现加速**（2、47、50），显示了在实验室乃至工业现场“闭环优化”已日趋成熟。

下面按主题对每篇论文进行 **核心贡献、方法特点、任务场景与实验对象** 的细致阐释，并在同一方向内先给出共性概括，再分别指出差异亮点。

---

## Ⅱ. 代表性工作分主题

### 2.1 LLM 与大模型的跨模态、推理与可忘记化

| 编号 | 论文标题 | 核心贡献 / 方法亮点 | 任务场景 / 数据 |
|------|----------|------------------|----------------|
| **1** | **GTS‑LUM: Reshaping User Behavior Modeling with LLMs in Telecommunications Industry** | - 首次提出 **Encoder‑Adapter‑LLM Decoder** 架构，专为 **多时间粒度、异构标签** 的用户行为序列设计。<br>- 引入 **高级时间戳处理**、**行为共现图输入** 与 **Q‑former 语义对齐**。<br>- 前置 **Target‑Aware** 机制强化历史行为与当前营销目标的相关性。 | 电信运营商用户行为建模；在 **工业级用户行为数据** 上全链路端到端训练，显著超越 LLM4Rec。 |
| **11** | **A Neuro‑inspired Interpretation of Unlearning in Large Language Models through Sample‑level Unlearning Difficulty** | - 提出 **Memory Removal Difficulty (MRD)** 度量，从神经记忆角度量化每条样本的“难忘度”。<br>- 基于 MRD 的 **加权抽样** 改进已有 LLM Unlearning 方法，提升效率与效果。<br>- 用公开基准验证 MRD 与样本特征（长度、罕见词比例）关联性。 | 大规模 LLM（如 GPT‑3 系列）在 **隐私‑合规** 场景下被要求删除指定训练样本。 |
| **12** | **Bridging the Gap Between Preference Alignment and Machine Unlearning** | - 将 **Preference Alignment (PA)** 与 **LLM Unlearning** 用 **双层优化** 框架统一建模。<br>- 通过 **U2A (Unlearning to Align)** 自动挑选负例并分配权重，实现 PA 性能提升。<br>- 在多个公开 RLHF‑style 数据上展示 **负例解耦** 的边际效应。 | 大语言模型的 **人类偏好对齐**；尤其在 **低资源数据** 环境下的高效对齐。 |
| **40** | **Sculpting Subspaces: Constrained Full Fine‑Tuning in LLMs for Continual Learning** | - 动态 **SVD‑驱动子空间约束**：在 **全参数微调** 时保持先前任务的关键方向正交。<br>- 无额外参数、无梯度存储，显著降低 **Catastrophic Forgetting**（误差下降至 0.3%）。<br>- 在 **T5‑Large** 与 **LLaMA‑2‑7B** 上多任务（分类、生成、推理）实现 **+7%** 的平均精度提升。 | LLM 在 **连续任务** 场景（知识库迭代、企业内部微调）下的长期保持性能。 |
| **60** | **From Tokenizer Bias to Backbone Capability: A Controlled Study of LLMs for Time Series Forecasting** | - 通过三种 **先验‑训练策略** 消除 **Tokenizer‑Detokenizer** 的过拟合偏差。<br>- 对比 **zero‑shot / few‑shot** 与传统深度时序模型，发现 LLM 背骨本身 **未必优于专用时序网络**。<br>- 开源代码促进后续 **公平基准** 建设。 | 大模型作为 **时间序列预测** 背骨（金融、传感器、气象），重点评估 **跨域泛化** 能力。 |
| **36** | **To Backtrack or Not to Backtrack: When Sequential Search Limits Model Reasoning** | - 系统比较 **Sequential Search+Backtracking** 与 **Parallel Sampling** 在 **CountDown** 与 **Sudoku** 两大推理任务中的效能差异。<br>- 揭示 **训练中固定搜索轨迹** 可能导致 **搜索策略锁定**，并且 **显式 CoT 监督** 反而抑制隐式推理。<br>- 通过 **RL‑微调** 恢复 Backtracking 模型在复杂任务（Sudoku）上的优势。 | LLM **链式思考（CoT）** 与 **搜索回溯** 的交互影响，针对 **高阶推理** 场景。 |
| **46** | **Resource‑efficient Inference with Foundation Model Programs** | - 将 **任务分解为程序**，对每个子任务挑选 **不同规模的基础模型**（小模型处理简单子任务，大模型处理复杂子任务）。<br>- 使用 **RL‑based 资源调度策略** 实现 **98%** 的推理资源节省，且准确率几乎无损。 | 多模态 **流式视觉问答**（连续图片 → 文字回答），强调 **边缘/云端协同推理**。 |
| **30** | **Free Random Projection for In‑Context Reinforcement Learning** | - 基于 **自由概率**（Free Probability）生成随机正交矩阵，使 **层级结构** 隐式植入输入空间。<br>- 与传统随机映射相比，在多环境 **in‑context RL** 中显著提升 **泛化**。<br>- 通过 **线性可解马尔可夫决策过程** 的谱分析解释性能提升原理。 | RL 任务的 **元学习** 与 **跨环境泛化**，尤其在 **层级状态空间**（机器人分层控制）中。 |

**共性概括**  
- **跨模态/跨任务适配**：1、12、46、30 均通过 **结构化的输入变换**（Encoder‑Adapter、随机投影、程序化调度）实现 **大模型的任务定制化**，而不是仅靠微调。  
- **可解释/可控制的训练机制**：11、12、40 强调 **对模型内部记忆/参数空间的可控性**（MRD、双层优化、子空间约束），为 **合规、持续学习** 提供理论与实现手段。  
- **推理效率与搜索策略**：16、29、36、46 探索 **注意力/搜索计算的削减**（圆卷积、忘记门剪枝、并行采样），说明 **LLM 推理成本** 仍是热点瓶颈。  

**创新点对比**  
- **GTS‑LUM** (1) 将 **时间序列/图结构** 与 **LLM 语义层** 融合，首次在电信业务场景提供 **统一端到端** 方案；  
- **MRD** (11) 通过 **记忆删除难度** 为 **样本级别** 的 **LLM 失忘** 提供可解释度；  
- **U2A** (12) 将 **负例选择** 形式化为 **双层优化**，直接链接 **偏好对齐** 与 **消极样本卸载**；  
- **Sculpting Subspaces** (40) 在 **全参微调** 中实现 **子空间约束**，摆脱传统 LoRA/Prompt 的 **参数膨胀**；  
- **Zero‑Shot LLM 预测** (60) 提醒社区 **不应盲目套用** LLM 于时序任务，需控制 **Tokenizer‑Detokenizer** 偏置。  

---

### 2.2 图神经网络（GNN）与图结构学习

| 编号 | 论文标题 | 核心贡献 / 方法亮点 | 任务 / 数据 |
|------|----------|------------------|-------------|
