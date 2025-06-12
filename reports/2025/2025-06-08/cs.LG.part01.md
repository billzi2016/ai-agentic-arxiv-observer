# 2025-06-08 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑08 cs.LG 每日研究动态报告  

**总览**  
本日共收录 53 篇 cs.LG （机器学习） 最新论文，覆盖 **安全/鲁棒强化学习、Large Language Model（LLM）对齐与安全、医疗/多模态数据融合、可解释/可验证模型、数据缺失与隐私保护、训练加速与优化、图生成与结构化学习、以及新兴的交叉方法** 等八大热点方向。以下报告先对每个热点方向的共性趋势作概括，再逐篇列出核心贡献、技术亮点及实验设置，帮助读者快速把握本日学术前沿。

---

## 1️⃣ 安全与鲁棒强化学习（Safety & Robust RL）  

### 1.1 方向共性  
- **风险感知**：多篇工作在 **Conditional Value‑at‑Risk (CVaR)**、**State‑entropy**、**Robust average‑reward MDP** 等风险度量上加入正则化，以在高方差或受扰环境中实现安全策略。  
- **理论收敛保证**：多数论文提供 **分布式贝尔曼算子**、**半范数收缩** 或 **Wasserstein 收敛** 的严谨证明，填补了过去近似算法缺乏收敛保证的空白。  
- **算法轻量化**：在保证安全的同时，作者尝试 **无需额外网络结构**（如 CVaR‑regularized量化迭代）或 **与传统算法同等复杂度**（如改进 K‑means）来降低实际部署成本。  

### 1.2 代表性论文  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 实验任务 |
|------|------|----------|----------|----------|
| **[1]** | Safety‑Aware Reinforcement Learning for Control via Risk‑Sensitive Action‑Value Iteration and Quantile Regression | 将 **CVaR** 融入 **Quantile‑based Action‑Value Iteration**，实现安全约束的无额外网络开销 | - 提供 **Risk‑sensitive distributional Bellman operator** 在 **Wasserstein 空间** 的收缩性证明<br>- 只用 **风险正则化** 而非手工权衡 | 移动机器人 **reach‑avoid** 任务：提高成功率、降低碰撞 |
| **[13]** | Efficient Q‑Learning and Actor‑Critic Methods for Robust Average Reward Reinforcement Learning | 对 **robust average‑reward MDP** 在 **TV、Wasserstein、contamination** 不确定集下给出 **非渐近收敛速率** | - 证明 **Robust Q‑operator** 为 **严格收缩**（半范数）<br>- 设计 **$\tilde O(\varepsilon^{-2})$** 样本复杂度的 **robust Q** 与 **actor‑critic** | 合成 MDP + 真实航线仿真，对比鲁棒性能 |
| **[17]** | State Entropy Regularization for Robust Reinforcement Learning | 首次系统化 **state‑entropy** 对 **结构化、空间相关扰动** 的鲁棒性分析 | - 对比 **policy‑entropy**，给出 **reward/transition 不确定性** 下的 **显式鲁棒性界**<br>- 说明 **采样次数** 对鲁棒性提升的敏感性 | 多种扰动环境的 CartPole、Pendulum 实验 |
| **[23]** | Monotone and Conservative Policy Iteration Beyond the Tabular Case | 在函数逼近情形下恢复 **Policy Iteration**、**Conservative PI** 的 **单调递增 & 下界** 性质 | - **Reliable Policy Iteration (RPI)**：贝尔曼约束优化，价值估计单调且 **lower‑bound**<br>- **Conservative RPI (CRPI)**：显式考虑近似误差的 **performance‑difference 下界** | 连续控制任务（MuJoCo）以及离散 GridWorld 对比 PI、TRPO、PPO |
| **[15]** | Policy Gradient with Tree Search: Avoiding Local Optimas through Lookahead | 将 **m‑step look‑ahead tree搜索** 融入 **Policy Gradient**，理论证明搜索深度 **单调削减** 不良平稳点 | - 对 **仅在当前策略访问状态** 的情形仍能得到收敛改进<br>- 经验上在 **Ladder、Tightrope、Gridworld** 逃脱局部最优 | 经典离散 MDP 基准 |

### 1.3 值得关注的趋势  
- **风险正则化与分布式RL的融合**（如 CVaR‑Quantile）正逐步取代传统的后处理或手工权衡方式。  
- **鲁棒性分析从局部扰动扩展到结构化空间相关扰动**，为真实机器人系统提供更可靠的理论保障。  
- **对传统算法的局部最优性改进**（Policy‑Gradient+TreeSearch、RPI/CRPI）显示出 **在函数逼近时代恢复理论单调性** 的可行路径。

---

## 2️⃣ 大语言模型安全、对齐与高效推理  

### 2.1 方向共性  
- **安全拒绝/红队**：大量工作围绕 **防止 jailbreak、提升拒绝能力** 以及 **自动生成多样化攻击**（红队）展开。  
- **对齐效率**：通过 **多目标偏好优化、样本调度、强化学习奖励** 等方式提升对齐效果，同时降低对 **奖励模型/参考模型** 的依赖。  
- **推理加速与质量控制**：关注 **链式思考长度控制、早期退出置信度评估、长上下文注意力** 等，使大模型在推理阶段更快且更可靠。  

### 2.2 代表性论文  

| 编号 | 标题 | 关键创新 | 方法细节 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[11]** | AlphaSteer: Learning Refusal Steering with Principled Null‑Space Constraint | 将 **激活 steering** 视为 **可学习过程**，用 **null‑space 约束** 保持对 benign 数据的零向量 | - **线性回归** 学习 malicious 数据的拒绝方向<br>- **两目标学习**（实用性保留 + 安全增强） | 多种 jailbreak 攻击 + 常规 NLP 基准，安全提升显著 |
| **[22]** | Quality‑Diversity Red‑Teaming | 引入 **行为条件训练 + replay buffer**，并训练 **多个专门攻击者** 生成多样且高质量的攻击 | - **Goal‑driven多样性** 超越词频/句向量相似度<br>- 自动化评估针对 GPT‑2、Llama‑3、Gemma‑2、Qwen2.5 | 攻击成功率、覆盖面均提升 |
| **[24]** | AMoPO: Adaptive Multi‑objective Preference Optimization | **无需奖励/参考模型**，直接以 **维度感知生成指标** 进行 **多目标优化** | - 将生成空间视作 **高斯分布**，自适应权重分配<br>- 在 7B/14B/32B LLM 上实现 **28.5%** 效能提升 | 多维偏好基准，显著优于 SOTA |
| **[30]** | Perception‑R1: Advancing Multimodal Reasoning Capabilities of MLLMs via Visual Perception Reward | 首次在 **RLVR** 框架中加入 **视觉感知奖励**，通过 **CoT 轨迹的文字注释** 评估视觉一致性 | - 判别 LLM 判断视觉注释与模型回答的一致性<br>- 仅 1,442 条训练数据即达 **SOTA** | 多模态推理基准（MM‑Bench、VCR） |
| **[32]** | Overclocking LLM Reasoning: Monitoring and Controlling Thinking Path Lengths in LLMs | **显式进度条可视化** 与 **内部进度编码操控**，实现 **“过思考”** 的检测与抑制 | - 通过“思考长度”控制生成路径，降低推理时间<br>- 兼容多种 LLM 架构 | 多任务推理准确率提升，推理延迟下降 |
| **[36]** | Tailored Behavior‑Change Messaging for Physical Activity | 将 **上下文多臂老虎机 (cMAB)** 与 **LLM** 结合，实现 **个性化健康激励信息** | - cMAB 负责干预类型选择，LLM 负责内容个性化<br>- 实验 30 天、每日步数目标 | 动机评分、信息有用性均显著提升 |
| **[37]** | Tokenized Bandit for LLM Decoding and Alignment | 把 **LLM 解码** 与 **序列线性/随机多臂赌博** 形式化，引入 **DDMC** 假设，提供 **$\tilde O(L\sqrt T)$** 级别 regret | - 验证 **贪心解码** 在 DDMC 下几乎最优<br>- 应用于 **对齐时的奖励函数表征** | 合成与真实语言数据实验 |
| **[41]** | Paged Attention Meets FlexAttention: Unlocking Long‑Context Efficiency in Deployed Inference | 将 **PagedAttention** 与 **FlexAttention** 融合，优化 **KV 缓存碎片化**，实现线性递增的推理延迟 | - 在 IBM FMS 上实现，显著降低长序列（128‑2048）延迟 | NVIDIA L4 测试，内存占用几乎不增 |
| **[47]** | Improving Prediction Certainty Estimation for Reliable Early Exiting via Null Space Projection | 通过 **NSP（Null‑Space Projection）得分** 结合 logits，改进 **早退出置信度** 估计 | - 抑制类无关特征对置信度的干扰<br>- 在 GLUE 上 2.19× 加速，性能下降 < 1% | 与 ConsistentEE 对比 |
| **[49]** | Training‑free LLM Verification via Recycling Few‑shot Examples | **ReFeri** 复用 few‑shot 示例做 **后置验证**，不需额外模型训练 | - 两种 Bayes‑启发评分结合，少量额外推理即可完成验证 | 3 LLM × 7 任务，整体准确率提升 4.8% |
| **[50]** | Adaptive Batch‑Wise Sample Scheduling for Direct Preference Optimization | 为 **DPO** 引入 **Sample Scheduling**，依据 batch‑wise 学习反馈动态选样 | - 不改变 DPO 主体，仅在采样层面提升 3‑5% 性能<br>- 计算开销极小 | 与原始 DPO 对比，跨多个偏好数据集 |
| **[52]** | Near‑Optimal Online Deployment and Routing for Streaming LLMs | 将 **模型部署/路由** 视作 **分层带约束的 bandit**，提出 **StageRoute** | - 采用 **UCB / LCB** 选择每阶段模型<br>- 路由时满足 **并发上限 + 成本预算** | 模拟真实云服务负载， regret $\tilde O(T^{2/3})$ |
| **[53]** | UltraSketchLLM: Saliency‑Driven Sketching for Ultra‑Low Bit LLM Compression | 使用 **流式数据 sketch** 实现 **0.5‑bit/权重** 级别压缩，兼顾 **重要权重** 的误差控制 | - **AbsMaxMin** 草图 + **重要度感知空间分配**<br>- 采用 **直通估计器** 进行压缩感知微调 | Llama‑3.2‑1B：压缩 0.5‑bit，困惑度仅轻微下降 |

### 2.3 趋势洞察  
1. **安全拒绝与激活 steering 正式化**：AlphaSteer 将安全 steering 转化为 **可学习的 null‑space 约束**，为以后“安全向量”设计提供了理论框架。  
2. **多样化红队生成**：Quality‑Diversity Red‑Teaming 通过 **行为‑条件训练 + 多攻击者**，突破了单一攻击模型的覆盖局限，预示红队自动化将向 **行为空间覆盖** 发展。  
3. **对齐去除奖励模型依赖**：AMoPO、DPO‑SamS 等直接利用 **生成指标** 或 **动态样本调度**，显著降低对 **奖励/参考模型** 的需求，降低对齐成本。  
4. **推理阶段的资源‑安全双重优化**：从 **思考长度控制（Overclocking）**、**长上下文注意力（Paged+Flex）** 到 **早退出置信度改进**，显现出 **推理效能+安全可靠性** 的并行进化趋势。  

---

## 3️⃣ 医疗、临床与多模态数据融合  

### 3.1 方向共性  
- **医学本体驱动的域泛化**：利用 **ontology/层级结构**（如 UdonCare）帮助模型在缺失域标签的情况下实现稳健迁移。  
- **多组学跨模态融合**：跨 **基因组、表观基因组、转录组** 的特征通过 **跨注意力 + 模态权重** 高效融合（MoXGATE），提升癌症亚型分类。  
- **可解释与隐私兼顾**：使用 **Hyperblocks、aWOE、Beta‑embedding** 等结构保留透明度，同时满足 **隐私/公平** 需求。  

### 3.2 代表性论文  

| 编号 | 标题 | 核心贡献 | 方法亮点 | 数据 / 任务 |
|------|------|----------|----------|-------------|
| **[2]** | Discovering Hierarchy‑Grounded Domains with Adaptive Granularity for Clinical Domain Generalization | 用 **UdonCare** 通过 **层级剪枝** 自动发现潜在患者子域，提供 **domain‑invariant label 信息** | - 动态粒度划分<br>- 不需显式域标签 | 两个公开临床预测数据集（四任务） |
| **[4]** | MoXGATE: Modality‑aware cross‑attention for multi‑omic gastrointestinal cancer sub‑type classification | **跨模态注意力 + 可学习模态权重**，实现 95%
