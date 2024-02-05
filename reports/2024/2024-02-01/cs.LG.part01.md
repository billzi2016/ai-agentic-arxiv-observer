# 2024-02-01 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑02‑01  cs.LG  当日研究动态报告**  
（共 73 篇论文，按照研究热点归类并逐篇概括核心贡献、方法特征、实验场景与应用方向，兼具科普解释，帮助非专业读者把握最新趋势）

---

## 一、热点方向概览

| 序号 | 主题 | 主要涉及论文 |
|------|------|--------------|
| 1 | **大语言模型（LLM）不确定性、决策规划与可控生成** | 1、17、22、36、40、43、44、73 |
| 2 | **符号回归、可解释学习与解释多样性** | 2、8、25、33、53 |
| 3 | **强化学习（RL）安全、延迟、技巧及资源高效** | 5、15、46、48、49、56、62、69 |
| 4 | **联邦学习（FL）通信效率与隐私防护** | 7、11 |
| 5 | **物理信息神经网络（PINN）与数值求解新技术** | 9、24、71 |
| 6 | **图机器学习的可扩展性、迁移与数据高效** | 20、41、55、66 |
| 7 **生成模型的“忘记”与去学习** | 14、37、38、52 |
| 8 **小模型、边缘部署与资源节约** | 4、22、47、71 |
| 9 **大规模应用与行业案例** | 18、29‑31、32、35、45、59、61 |
| 10 **理论方法创新（表达能力、谱偏差、时序建模等）** | 10、16、23、36、64、65、70、73、60、47 |

下面依次展开每个方向的 **共性进展** 与 **单篇亮点**。所有描述均严格基于摘要内容，未自行推断。

---

## 二、详细章节

### 1. 大语言模型（LLM）不确定性、决策规划与可控生成

#### 1.1 共性进展
- **不确定性估计**：传统 LLM 的置信度只能通过 token logits 获取，成本高且依赖白盒模型。多篇工作提出 **非参数** 或 **基于采样的** 方法，能够在一次前向传播内得到点式依赖（point‑wise dependency）或 epistemic 不确定性，适用于黑盒商业模型。
- **决策/规划可解释**：在**步骤式决策**（step‑by‑step planning）中，将不确定性量化为“信任度”，并在置信度低时向用户索要偏好，以实现 **人机交互式** 决策。
- **高效微调 / 早退出**：通过 **early‑exit** 层或 **参数高效微调**（EE‑Tuning），在保持生成质量的前提下降低训练/推理成本。
- **奖励稠密化**：RLHF 中的奖励模型内部的 attention 权重被用于 **潜在奖励密度**（potential‑based reward shaping），显著提升学习速度与稳定性。

#### 1.2 代表性论文

| 编号 | 标题 | 核心贡献 | 方法特点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **1** | Efficient Non‑Parametric Uncertainty Quantification for Black‑Box Large Language Models and Decision Planning | 首个 **非参数** 不确定性量化方案，只需一次推理且不依赖 token logits；用于步骤式决策（如 “打开浴室灯”）的信任度评估 | 点式依赖估计、决策代理的系统化设计 | 在用户提供偏好的场景下展示成本效益 |
| **17** | Efficient Exploration for LLMs | 通过 **双重 Thompson 采样** 与 **epistemic neural network** 表示不确定性，显著降低获取人类反馈的查询次数 | 探索策略 + 不确定性表示 | 在人类反馈循环中对 LLM 进行查询效率实验 |
| **22** | EE‑Tuning: An Economical yet Scalable Solution for Tuning Early‑Exit Large Language Models | 在已有 LLM 基础上 **添增 early‑exit 层**，仅调优这些层，兼容 3D 并行，训练资源比全模型微调低数倍 | 参数‑efficient 调优、跨模型兼容 | 大规模实验验证在有限预算下的性能提升 |
| **36** | Theoretical Understanding of In‑Context Learning in Shallow Transformers with Unstructured Data | 证明 **两层自注意力 + 位置编码** 能在无结构数据（自然语言）中实现 ICL，阐明 LLM 如何在 prompt 内匹配输入输出对 | 解析式理论、关注位置编码作用 | 对线性回归任务进行实验验证 |
| **40** | Dense Reward for Free in Reinforcement Learning from Human Feedback | 将奖励模型的 **attention map** 视作潜在奖励信号，对完整生成过程进行 **奖励稠密化**（不增加计算），等价于潜在奖励 shaping | 利用已有 transformer 结构的内部信息 | 在 RLHF 训练中提升收敛速率与最终表现 |
| **43** | LLMs learn governing principles of dynamical systems, revealing an in‑context neural scaling law | 零-shot 预测物理动力系统时间序列，发现 **上下文窗口长度** 与学习精度呈 **in‑context scaling law** | 零微调、直接从文本模型抽取概率密度 | 对 LLaMA‑2 在多种动力系统上的实验 |
| **44** | Formal‑LLM: Integrating Formal Language and Natural Language for Controllable LLM‑based Agents | 将 **形式语言（自动机）** 与 LLM 结合，使生成计划受约束、可验证；实验显示计划成功率提升 50% | 自动机约束 + 堆栈式生成 | 多种基准与真实任务的计划生成 |

#### 1.3 趋势解读
- **黑盒 LLM 的可信度量** 正在从依赖内部 logits 向 **外部不确定性估计** 转变，降低了对专有模型的依赖。
- **交互式规划** 与 **形式化约束** 将 LLM 从“生成”转向“可控生成”，有望在高风险领域（机器人、自动驾驶等）得到推广。
- **奖励稠密化** 与 **高效探索** 两大技术为 **RLHF** 提供了更低的样本需求，推动了更快、更安全的模型对齐。

---

### 2. 符号回归、可解释学习与多样解释

#### 2.1 共性进展
- **符号回归** 通过 **深度策略梯度**（VSR‑DPG）把搜索过程建模为 **序列决策**，显著提升对多变量代数方程和常微分方程（ODE）的发现能力。
- **多标签学习** 用 **Consistent Lebesgue Measure (CLML)** 直接对原始多标签损失进行一致性理论分析，摆脱了常见的 surrogate loss 失配问题。
- **热带卷积网络**（Tropical CNN）通过在 **热带射影环面** 中嵌入单层，实现对抗攻击的 **几何鲁棒** 性。
- **对抗解释** 通过在 **表示空间** 中进行 **最小干扰的反事实干预**（counterfactual）来解释文本分类，并可用于 **偏差缓解**。

#### 2.2 代表性论文

| 编号 | 标题 | 核心贡献 | 方法特点 | 实验/数据 |
|------|------|----------|----------|-----------|
| **2** | Vertical Symbolic Regression via Deep Policy Gradient | 将 **Vertical Symbolic Regression (VSR)** 与 **深度强化学习** 融合，使用 **policy gradient** 训练能够自动生成符合文法的方程 | 从子集变量的简化方程逐层构建，梯度通过 **策略梯度** 传递 | 在代数方程与 ODE 基准上显著优于传统 VSR 与 DRL |
| **8** | A Consistent Lebesgue Measure for Multi‑label Learning | 提出 **CLML**，在 **Bayes risk** 框架下证明 **理论一致性**，并在实际任务上达到 SOTA | 通过 **Lebesgue 测度** 直接优化原始多标签损失，无需额外标签图或扰动 | 实验显示 Lebesgue 设计是性能主因 |
| **25** | Tropical Decision Boundaries for Neural Networks Are Robust Against Adversarial Attacks | 构造 **热带卷积层**，可嵌入任何网络，实现 **对抗鲁棒** 的决策边界 | 将数据映射至 **热带射影环面**，几何上证明鲁棒性 | 在图像数据集上对抗攻击实验 |
| **33** | Explaining Text Classifiers with Counterfactual Representations | 在 **文本表示空间** 直接进行 **最小干扰** 的反事实生成，兼具 **理论严谨** 与 **实际可操作** | 与 Pearl 因果框架对应，验证合成与真实反事实的一致性 | 合成数据 + 真实数据集的解释与偏差缓解实验 |
| **53** | SymbolicAI: A framework for logic‑based approaches combining generative models and solvers | 统一 **LLM 语义解析** 与 **符号求解器**，支持 **多模态** 工作流、**可解释计算图** 评估（VERTEX 分数） | 结合 **probabilistic programming**、**差分/经典编程**，实现多任务工作流 | 基准对比不同 LLM 在复杂工作流中的表现 |

#### 2.3 趋势解读
- **深度强化学习** 正在成为 **符号搜索** 的强大驱动力，克服了传统符号回归梯度不可传递的瓶颈。
- **一致性理论** 与 **几何鲁棒性** 同时被用于提升多标签与对抗场景下的 **解释可靠性**，预示着 **解释机器学习** 将更加理论化且可部署。

---

### 3. 强化学习（RL）安全、延迟与资源高效

#### 3.1 共性进展
- **延迟环境**（delayed feedback）采用 **随机规划（stochastic planning）** 替代传统 **确定性规划**，实现对 **风险偏好** 的直接嵌入。
- **安全 RL** 的 **自适应原始‑对偶（APD）** 方法通过 **双自适应学习率** 动态调节拉格朗日乘子，实现更稳定的约束优化。
- **少量奖励**（Sparse reward）情形下，引入 **状态级行为正则化**（O‑DICE）或 **专家邻近度**（TDIL）提升学习信号密度。
- **模型‑基盾（model‑based shielding）** 在连续动作空间中加入 **概率安全保证**，配合 **策略梯度惩罚** 改善收敛。
- **离线 RL** 与 **状态仅交互** 结合 **条件扩散模型**（conditional diffusion）实现数据增强，显著提升离线策略质量。

#### 3.2 代表性论文

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验对象 |
|------|------|----------|----------|-----------|
| **5** | Control in Stochastic Environment with Delays: A Model‑based Reinforcement Learning Approach | 引入 **随机规划** 处理 **延迟反馈**，可嵌入 **风险偏好**，并在 Atari 游戏上对比前沿方法 | 与确定性规划的理论对比 | Atari 任务 |
| **15** | Adaptive Primal‑Dual Method for Safe Reinforcement Learning | **APD** 通过自适应学习率调节 Lagrangian，理论上保证 **收敛、最优性、可行性**；在 **Bullet‑Safety‑Gym** 四环境中验证 | 对比常学习率，提升稳定性 | PPO‑Lagrangian、DDPG‑Lagrangian |
| **46** | Augmenting Offline Reinforcement Learning with State‑only Interactions | 仅使用 **状态观测**（无奖励）进行交互，以 **条件扩散模型** 生成高回报轨迹并 ** Stitch** 合并至离线数据 | 适用于缺奖励的仿真/真实系统 | 多种离线 RL 基准 |
| **48** | Leveraging Approximate Model‑based Shielding for Probabilistic Safety Guarantees in Continuous Environments | 将 **近似模型‑基盾（AMBS）** 拓展至 **连续** 环境，提供 **概率安全** 保证并提出两种 **梯度惩罚** 方案 | 与 Safety‑Gym 基准对比 | 连续控制任务 |
| **49** | SLIM: Skill Learning with Multiple Critics | 在 **机器人操作** 中使用 **多
