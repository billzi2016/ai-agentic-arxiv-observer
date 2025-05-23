# 2025-05-18 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑18 cs.LG 研究动态报告  

**总览**：本日共收录 61 篇论文，主题分布极为广泛，涵盖大语言模型（LLM）安全与对齐、强化学习（RL）与鲁棒性、联邦与持续学习、图神经网络与结构学习、医学诊断、物理感知数值模拟、能耗与可持续 AI、以及若干基础理论与方法创新。以下报告按**热点方向**进行归类，先概括共性趋势，再逐篇阐述核心贡献、技术细节、实验场景与数据集。报告力求信息密度高、结构清晰，帮助非专业读者快速把握当日前沿动态。

---  

## Ⅰ. 大语言模型（LLM）安全、对齐与高效微调  

### 1.1 共同趋势  
- **从防御到自毁**：传统对齐方法仅在训练阶段加入安全约束，面对“有害微调攻击”（fine‑tuning attacks）仍显脆弱。2025‑05‑18 出现 **Self‑Destructive Language Model (SEAM)**（Paper 1），通过在损失函数中耦合良性与有害数据的优化轨迹，实现模型在被有害微调时自动“自毁”，即在保持合法任务能力的同时对有害任务的性能出现灾难性下降。  
- **内部信号驱动奖励**：Best‑of‑N 采样长期依赖大规模文本奖励模型（如 **EurusRM‑7B**），计算成本极高。**SWIFT**（Paper 7）直接从 LLM 隐层状态学习轻量线性奖励函数，仅用 0.005% 参数量即可在 MATH 基准上提升 12.7% 准确率，展示了 **隐状态即“内在奖励”** 的可行性。  
- **强化学习对齐的迭代改进**：  
  - **SGDPO**（Paper 35）在 Direct Preference Optimization 基础上加入 **pilot term** 引导梯度流，实现对“选中”与“拒绝”奖励的细粒度控制，实验显示在多个基准上提升最高 9.19%。  
  - **DisCO**（Paper 24）针对“大模型推理”中的 **GRPO** 难点，引入 **判别式约束优化**（Discriminative Constrained Optimization），摆脱问题难度偏置并使用非 clipping 目标，显著提升 1.5B‑scale 模型在数学推理基准上的表现（相对 GRPO +6%).  
- **训练‑无依赖的高效解读**：  
  - **DCLA**（Paper 17）利用层间一致性聚合（inter‑layer consistency aggregation）在解码阶段即时校正偏离图像语义的生成，省去重新训练或外部知识库，显著降低 LVLM（Large Vision‑Language Model）幻觉。  
  - **Proxy‑LLM解释器**（Paper 47）通过轻量代理模型近似 LLM 决策边界，仅耗 11% 的计算成本即可实现 >90% 的解释忠实度，并在 **prompt compression** 与 **数据投毒清洗** 中展示可操作性。  
- **跨模态对齐**：  
  - **Inter‑modal桥接**（Paper 14）提出 **conditional flow matching**，在半监督设置下解决文本 ↔ 图像、乃至生物‑人工神经活动之间的潜空间对齐，仅需 <20% 标注数据即可在 ImageNet、MNIST、Majaj 等任务上匹配端到端训练的效果。  

### 1.2 关键技术细节  

| 论文 | 创新点 | 关键方法 | 任务/数据集 | 主要实验结果 |
|------|--------|----------|-------------|--------------|
| **1** Self‑Destructive LM | 通过 **耦合 benign/ harmful 优化轨迹** + **对抗梯度上升**，实现对有害微调的自毁 | 新的损失函数 + Hessian‑free 梯度估计（有误差界） | 多种 LLM（大小未指明） & 多数据集 | 对低强度攻击实现 SOTA 鲁棒，对高强度攻击出现 **Catastrophic performance collapse** |
| **7** SWIFT | 从 **LLM 隐层** 学习 token‑level 线性奖励，无需文本奖励模型 | 简单线性层 + 细粒度 token embedding 区分 | MATH、其他标准 LLM 基准 | 12.7% 准确率提升；参数量 <0.005% 传统模型 |
| **35** SGDPO | 在 **Direct Preference Optimization** 中加入 **pilot term** 引导梯度，控制选/拒奖励比例 | 额外的梯度引导项 + 理论收敛分析 | 多模型（未指明）+ 多基准 | 最佳提升 9.19% |
| **24** DisCO | 用 **判别式目标** 替代 GRPO 的 group‑relative 目标；使用 **非 clipping** RL 代理 + KL 约束 | 判别式 scoring function + 简单 KL 约束 | 1.5B 数学推理模型（SFT‑finetuned） | 对 6 项基准平均提升 7%（相对 GRPO） |
| **17** DCLA | **层间一致性聚合**：基于历史层表征构造动态语义参考，纠正后续层偏差 | 逐层特征聚合 + 解码阶段校正 | 多 LVLM（LLaVA、BLIP 等） & MME、POPE 幻觉基准 | 幻觉显著下降，生成可靠性提升 |
| **47** Proxy‑LLM解释器 | 使用 **轻量代理模型** 近似 LLM 决策边界，提供 **可验证的局部对齐** | 屏幕‑apply 机制 + 高保真度代理 | GPT‑4、Llama‑2 等商用 LLM | 解释忠实度 >90%，成本仅 11% |
| **14** Inter‑modal桥接 | **Conditional flow matching** 解决跨模态潜空间对齐，支持 **OT（optimal transport）** 与 **示例记忆‑efficient** 两种设置 | Conditional flow + OT 桥接成本 | MNIST、ImageNet、Majaj 数据 | 在标注 <20% 情况下匹配端到端模型表现 |
| **54** Universal Embedding Translation | **无配对、无编码器** 的跨模型嵌入翻译，映射到 **Universal latent**（Platonic Representation） | 基于几何对齐的无监督映射 | 多种文本嵌入（不同模型、参数规模） | 余弦相似度高；展示对向量库安全的潜在威胁 |

### 1.3 研究前沿建议  
1. **自毁式防御**已证明在 **极端有害微调** 场景下有效，后续可探索 **多模态自毁**（如图‑文、音频）以及 **可解释的自毁触发机制**。  
2. **隐状态奖励**（SWIFT）开启了“模型内部资源即奖励”的新视角，建议进一步在 **多任务**（代码生成、对话）上验证其通用性，并结合 **RLHF**（human‑feedback）形成端到端的对齐闭环。  
3. **梯度‑自由持续忘记**（ACU）与 **代理解释**（Proxy‑LLM）共同指向 **低成本、隐私友好** 的模型管理；两者可在 **模型生命周期**（部署–更新–撤回）中形成闭环。  

---  

## Ⅱ. 强化学习（RL）理论、鲁棒性与新算法  

### 2.1 共同趋势  
- **分布式鲁棒 RL**：从 **S‑rectangular**（Paper 3）到 **平均奖励鲁棒 RL**（Paper 40），研究者在 **样本复杂度** 与 **稳健性** 之间寻找最优平衡。  
- **自然生物行为的引入**：Paper 4 将 **风险规避** 机制（如捕食者规避）注入 RL，显著提升 agent 的自保能力。  
- **离线 RL 与乐观限制**：Paper 5 提出 **Imagination‑Limited Q‑learning (ILQ)**，利用模型想象 OOD 动作价值并对齐至行为值上限，兼顾乐观与保守。  
- **策略组合与安全包装**：Paper 19 与 Paper 21 分别提出 **Multi‑CALF**（策略组合）和 **Universal Policy Wrapper**（安全切换），在保证 **收敛/目标达成** 的前提下提升性能。  
- **RL 在特定领域的落地**：Paper 41 针对 **市场做市（Market Making）** 引入 **延迟感知** 环境与 **动态规划** 辅助探索；Paper 25 通过 **图‑匹配奖励** (Graph‑Reward‑SQL) 为 **Text‑to‑SQL** RL 提供高效、无执行的奖励。  

### 2.2 关键技术细节  

| 论文 | 创新点 | 方法概览 | 任务/实验 |
|------|--------|----------|----------|
| **3** Near‑Optimal Sample Complexity for Divergence‑based S‑rectangular DR‑RL | 首次给出 **S‑rectangular**（更真实的分布不确定性）模型的 **近最优样本复杂度** $\tilde O(|S||A|(1-γ)^{-4} ε^{-2})$ | 基于 **经验值迭代** 与 **KL / φ‑divergence** 齐次对抗 | 可信库存控制实验 + 理论最坏例子 |
| **4** Of Mice and Machines | 通过 **风险评估机制** 让 RL agent 学会 **自保**（不轻易“自杀”） | 两种新机制：① 将 **死亡风险** 纳入奖励；② 引入 **环境评估** 生成的 **安全子策略** | 捕食者规避迷宫（模拟鼠类） |
| **5** Imagination‑Limited Q‑learning (ILQ) | **想象 OOD 动作价值** 并以 **行为最大值** 进行剪裁，保持适度乐观 | 动态模型生成 OOD 值 → Clip to max behavior value | D4RL 基准（52 种任务） |
| **19** Multi‑CALF | **策略组合**：在 RL 训练中动态挑选 **基准 RL** 与 **理论保证的替代策略** | 基于 **相对价值提升** 的自适应切换 + 稳定性证明 | 控制任务实验（CartPole 等） |
| **21** Universal Policy Wrapper | **基于基策略的价值函数** 决定何时切换至 **回退策略**（有收敛保证） | 价值函数监督切换 → 保留高性能同时获得安全保证 | 多种 RL 环境（未指明） |
| **40** Robust Halpern Iteration (RHI) | 针对 **平均奖励鲁棒 MDP** 设计 **弱假设**（仅需 communicating） + **无先验** | **Robust Halpern Iteration**，样本复杂度 $\tilde O(SA \mathcal H^{2} / ε^{2})$ | 理论分析 + 实验验证（未细述） |
| **41** Relaver | 通过 **状态‑动作空间的持有时间** 与 **批量撮合** 模拟真实交易延迟 | 增强状态‑动作空间 + DP 引导探索 + 市场趋势预测器 | 4 个真实市场数据集 |
| **25** Graph‑Reward‑SQL | 用 **SQL 图表示** 计算奖励（GMNScore），避免大量 **执行** 与 **LLM‑based** 奖励开销；加入 **StepRTM** 为 CTE 子查询提供分步奖励 | **图匹配奖励** + **stepwise** 监督 | Spider、BIRD 基准 |
| **42** Joint Embedding vs Reconstruction | 理论上比较 **Joint Embedding** 与 **Reconstruction** SSL 两大范式，给出 **对齐约束** 与 **无关特征** 的显式条件 | 通过闭式解分析两类 SSL 特征学习的 **最小对齐需求** | 解释实验证明在 “无关特征幅度大” 时 **Joint Embedding** 更优 |
| **48** Scalable Strategies for Continual Learning with Replay | 通过 **低秩适配 + Consolidation + Sequential Merging** 把 Replay 的成本降低至 45% 以下 | **低秩适配** 在 CL 中的应用 + **Consolidation**（阶段性 replay）+ **Task Arithmetic** | 多任务序列学习实验 |
| **43** γ‑FedHT | **步长感知硬阈值压缩** 结合 **Error‑Feedback**，实现 **非 IID** FL 场景下不降低收敛速度 | 依据学习率动态调整阈值 → 采样显著稀疏 | 多个非 IID 图像数据集，精度提升至 Top‑k +7.42% |
| **48**（再次出现） – 已在上表说明 | | | |

### 2.3 前沿展望  
- **分布式鲁棒 RL** 正在从 **SA‑rectangular**（易实现）向 **S‑rectangular**（更真实）转移，未来可结合 **高维大模型**（LLM‑RL）进行 **大规模鲁棒对话**。  
- **风险感知 RL**（Paper 4、41）提示 **时延、库存、金融** 等真实系统需要 **显式时延建模** 与 **安全子策略**，建议在 **工业 RL** 场景进一步验证。  
- **策略包装**（Paper 21）提供了 **即插即用** 的安全层，适用于 **机器人、自动驾驶** 等对 **安全可验证** 有硬性要求的领域。  

---  

## Ⅲ. 联邦学习、持续学习与无梯度解法  

### 3.1 共性趋势  
- **梯度‑自由** 方案在 **持续忘记**（ACU）与 **联邦持续学习**（AFCL）中崭露头角，摆脱了 **历史数据不可访问** 的限制。  
- **解析解**（closed‑form）结合 **最小二乘** 或 **特征冻结**，在 **高效、隐私保**（不需要再访问旧数据）方面表现突出。  
- **参数高效微调** 与 **低秩适配** 通过 **任务无关的单一模块**（Fed‑TaLoRA）缓解 **任务漂移** 与 **通信成本**。  

### 3.2 关键技术细节  

| 论文 | 创新点 | 方法 | 实
