# 2025-07-25 · cs.LG · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑25 cs.LG 研究动态报告  
**共计 56 篇论文（第 1/1 部分）**  

> 本报告遵循 **“只说摘要里出现的内容、绝不捏造”** 的原则，完整呈现每篇论文的核心贡献、方法要点、任务场景以及实验对象。为帮助非专业读者理解，所有专业术语均保留原英文名称并附简要科普说明。报告结构如下：

1. **本日热点方向总览**  
2. **主题一：强化学习（RL）与安全/效率提升**  
3. **主题二：图神经网络（GNN）在物理/工程与安全领域的跨模态应用**  
4. **主题三：可解释、可不确定量化的医学 AI**  
5. **主题四：生成模型与数据合成（Tabular、时间序列、结构化数据）**  
6. **主题五：大模型‑系统协同、硬件感知设计**  
7. **主题六：物理先验‑混合学习（Physics‑Informed ML）**  
8. **主题七：隐私、联邦学习与安全数据发布**  
9. **主题八：模型压缩、蒸馏与可解释聚类**  
10. **值得关注的趋势与展望**  

---

## 1. 本日热点方向总览  

| 方向 | 代表性论文（标题） | 关键词 |
|------|------------------|--------|
| 强化学习在不确定/安全环境中的新范式 | 1、3、9、12、13、37、36 | **W2SG、轨迹树、内在奖励、随机延迟、分布式 RL、可变‑成本解码** |
| 图神经网络驱动的工程/安全预测 | 4、23、24、30、35、46、47、18、19、20 | **几何‑GNN、通道注意、物理‑GNN、隐私‑GNN、DeFi‑LP、CAN‑IDS** |
| 医疗 AI 的可解释性与不确定性 | 2、7、22、32、34 | **CatBoost‑SHAP、贝叶斯神经网络、咳嗽‑CNN、SPN‑VAE、预测多样性** |
| 生成模型与合成数据 | 4、11、25、28、48、49、55 | **几何扩散、依赖‑图、稀疏‑LLM、离散‑生成、向量检索** |
| 大模型‑硬件协同、系统层面优化 | 12、36、42、39、52 | **MindSpeed‑RL、Step‑3‑MFA、异构调度、事件‑LLM、交互式 CCL** |
| 物理先验混合学习 | 14、15、31、53、54、56 | **Neural‑ODE、可视化图‑RC、SINDy‑LSTM、MF‑BO、交通‑时空‑GNN** |
| 隐私‑联邦学习、差分隐私 | 19、25、41、50 | **GDP‑图结构、层次特征生成、OT‑Barycenter、OOD‑综述** |
| 蒸馏、知识迁移、可解释聚类 | 13、38、44、27、45、46 | **G2M‑Progressive、Forest‑Guided、特征质量、Markov‑Category、Salsa‑3D** |

> **总体趋势**：  
1. **交叉融合**——RL 与图神经网络、物理模型、系统调度等多场景深度结合。  
2. **安全/隐私**——在强化学习、最佳臂识别、图结构学习等任务中引入信息论安全或差分隐私约束。  
3. **可解释 & 不确定性**——SHAP、ALE、SPN‑VAE、贝叶斯神经网络、预测多样性等方法被系统化用于临床决策、工业监测。  
4. **生成式合成**——从**几何信息**（GMC‑MPNN、几何扩散）到**稀疏依赖图**（SPADA、Disjoint Generative）逐步提升合成质量与可控性。  
5. **硬件感知模型设计**——Step‑3、MindSpeed‑RL、Agentic‑AI系统展示了从 **算法层面** 到 **硬件部署** 的全栈协同。  

---

## 2. 主题一：强化学习（RL）与安全/效率提升  

| 编号 | 论文 | 核心贡献 | 方法要点 | 任务/实验 | 关键实验结果 |
|------|------|----------|----------|-----------|---------------|
| **1** | *Weak‑to‑Strong Generalization with Failure Trajectories* | 将 **Weak‑to‑Strong Generalization (W2SG)** 从二分类扩展到交互式决策环境；引入“**轨迹树**” + **Monte Carlo Tree Search (MCTS)**，把弱模型的成功与失败轨迹都用于强模型微调。 | 1) 生成弱模型的中间动作轨迹并构建层次化 **trajectory‑tree**；2) 用 MCTS 在树上搜索最优策略；3) 通过理论分析给出 **error‑exponent** 上界。 | 多种交互式决策任务（未具体列出）：推理、决策能力评估。 | 与仅使用成功轨迹的基线相比，强模型在所有任务上 **显著提升**（具体数值未给出），且理论保证收敛。 |
| **3** | *Learning Individual Intrinsic Reward in MARL via Incorporating Generalized Human Expertise* (**LIGHT**) | 在 **多智能体强化学习 (MARL)** 中自动生成 **个体内在奖励**，并融合 **人类专家偏好分布**，实现稀疏奖励环境的高效探索。 | - 通过 **action‑distribution** 与 **专家偏好分布** 的 KL 散度约束构建奖励；<br>- 采用可行动表征变换使奖励兼容 **Q‑learning**；<br>- 端到端联合优化。 | 多智能体稀疏奖励基准（未细化），包括挑战性场景。 | 在所有基线（如 COMA、MADDPG 等）上 **显著领先**，且奖励在不同任务间可复用。 |
| **9** | *Reinforcement Learning via Conservative Agent for Environments with Random Delays* | 提出 **Conservative Agent** 将随机延迟环境等价转化为 **常数延迟** 环境，从而直接复用已有的延迟补偿算法。 | - 将随机延迟的环境状态转化为等效的常数延迟模型（数学推导）；<br>- 之后使用任何 **常数延迟 RL 方法**（如 TD3‑Delay）无改动运行。 | 连续控制任务（MuJoCo 等）在随机延迟设置下。 | 与所有已有基线相比， **样本效率提升**，最终回报显著更高（具体提升幅度未给出）。 |
| **12** | *MindSpeed RL: Distributed Dataflow for Scalable and Efficient RL Training on Ascend NPU Cluster* | 设计 **分布式数据流** 架构，解决 RL 训练中的 **样本流** 与 **重分片流** 两大瓶颈，实现 384 NPU 跨机器的 **1.4‑4×** 吞吐提升。 | - **Transfer‑Dock**（控制器 + 仓库）管理 Replay Buffer；<br>- **AllGather‑Swap** 消除重分片冗余；<br>- 多种并行/加速策略统一调度。 | 大模型 RL（Qwen2.5‑Dense‑7B/32B、Qwen3‑MoE‑30B、DeepSeek‑R1‑MoE‑671B）训练。 | 对比最先进系统，吞吐 **提升 1.42‑3.97 倍**，且在 Ascend NPU 超大规模集群上保持 **高可靠性**。 |
| **13** | *ProGMLP: A Progressive Framework for GNN‑to‑MLP Knowledge Distillation* | 为 **GNN→MLP 蒸馏** 引入 **渐进式** 训练结构，使推理成本与精度可以 **按需调节**。 | - **Progressive Training Structure (PTS)**：依次训练多个 MLP 学生；<br>- **Progressive Knowledge Distillation (PKD)**：递进式传递 GNN 知识；<br>- **Progressive Mixup Augmentation (PMA)**：逐步生成更难的混合样本。 | 8 个真实图数据集（节点分类、链接预测）。 | 在保持 GNN 接近精度的前提下，MLP 推理成本可 **灵活降低**，实验显示 **稳健的准确率‑成本 trade‑off**。 |
| **37** | *Observations Meet Actions: Learning Control‑Sufficient Representations for Robust Policy Generalization* | 提出 **BCPO**（Bottlenecked Contextual Policy Optimization），使用 **信息瓶颈** 编码器分离 **观察充分性** 与 **控制充分性**，实现跨分布的策略泛化。 | - 基于 **ELBO‑style** 目标的 **变分信息瓶颈**；<br>- 编码器置于任何 **off‑policy** RL 算法前端；<br>- 解决 **context‑based RL** 中的两层推断‑控制问题。 | 连续控制基准（物理参数漂移），包括超出训练分布的极端情形。 | 与现有方法相比，**样本数更少**，且在 **远离训练域** 的环境中仍保持 **高性能**。 |
| **36** | *Step‑3 is Large yet Affordable: Model‑system Co‑design for Cost‑effective Decoding* | 为 **解码阶段** 的大模型（321 B 参数 VLM）设计 **Multi‑Matrix Factorization Attention (MFA)** 与 **Attention‑FFN Disaggregation (AFD)**，显著削减 KV‑cache 大小与计算量。 | - **MFA**：矩阵分解降低注意力计算复杂度；<br>- **AFD**：将 Attention 与 FFN 分布到专用子系统；<br>- 硬件‑感知的 **模型‑系统协同**。 | 与 DeepSeek‑V3、Qwen3‑MoE‑235B 对比；在 Hopper GPU 上 4 K‑上下文、FP8 推理。 | **解码吞吐 4 039 tokens/s/GPU**（比 DeepSeek‑V3 高 74%），且激活 **38 B 参数/ token**，实现 **成本‑效益新 Pareto 前沿**。 |
| **42** | *Efficient and Scalable Agentic AI with Heterogeneous Systems* | 提出 **异构计算协同框架**，面向 **AI Agent** 工作流（多模态检索、LLM 调用、工具链等）进行 **图优化、MLIR 编译与动态调度**。 | - 成本模型驱动的 **执行图规划**；<br>- **MLIR** 代码生成支持 CPU、GPU、加速卡等多厂商硬件；<br>- 动态调度满足 **SLA**（延迟/成本）约束。 | 通过 **混合使用旧代 GPU 与新代加速卡** 实现 **TCO**（总拥有成本）优化。 | 实验表明，部分工作负载在 **异构组合** 下可达到 **与最新同质 GPU 相当的 TCO**，为延长硬件寿命提供新思路。 |
| **52** | *The Ratchet Effect in Silico through Interaction‑Driven Cumulative Intelligence in LLMs* (**POLIS**) | 在 **大语言模型** 中实现 **交互式累积学习**：多模型相互验证、共享 “文化记忆”，并通过参数更新内化。 | - 人工种群产生解答；<br>- 同行验证后存入共享记忆；<br>- 参数微调吸收记忆。 | 数学推理基准；1 B‑4 B 参数模型的种群规模。 | 相比基线提升 **8.8‑18.9 分**，接近 70 B 单体模型水平；**同行验证** 被证实是主要增益来源。 |

**共性与亮点**  
- **安全/隐私约束**：论文 1 引入 *failure trajectory*，论文 5（Secure Best Arm Identification）提出 **coded arms** 以防信息泄露；两者均通过 **信息论** 构造安全学习机制。  
- **利用失败经验**：唯一将 **失败轨迹** 形式化用于强模型微调的工作（1）。  
- **从人类专家到自动奖励**：LIGHT（3）把 **人类知识** 直接映射为 *intrinsic reward*，而 **BCPO**（37
