# 2025-01-14 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑14 cs.LG 日常研究动态报告  

**数据来源**：本报告基于 arXiv cs.LG 类目 2025‑01‑14 当日发布的 60 篇论文（标题 + 摘要），全部内容均直接摘自摘要，未进行任何捏造或推断。  

---

## 1. 引言  

2025 年 1 月的 cs.LG 版块呈现出 **四大热点**：

| 热点 | 主要研究方向 | 代表性论文（编号） |
|------|--------------|-------------------|
| **1️⃣ 强化学习 / 决策优化** | 延迟奖励的 bandit、逆强化学习、策略迁移、动态定价、库存管理 | 1、20、28、36、29 |
| **2️⃣ 物理信息机器学习 (Physics‑Informed ML)** | 通过 PINN / 神经算子提升 PDE 求解的准确性与边界条件处理 | 3、8、52、53、51 |
| **3️⃣ 大模型安全、偏见与可解释性** | LLM 防御、红队、偏见检测、因果公平、解释抽取 | 18、31、38、59、13、30、40 |
| **4️⃣ 高效 Transformer 与硬件加速** | 轻量化 Transformer、硬件感知网络、GPU 能耗调度、FPGA 查找表、路径签名加速 | 6、26、34、57、54 |

除此之外，还出现了 **多模态提示学习、联邦学习隐私、量子机器学习、时序预测、可解释模型** 等多元化子方向。以下章节分别对每个方向进行系统梳理，先概括共性，再逐篇阐释各自的创新点、实验设置与应用场景，力求让非专业读者也能把握核心贡献。

---

## 2. 强化学习 & 决策优化  

### 2.1 共性概览  

| 方法 | 关键挑战 | 主要技术手段 |
|------|----------|--------------|
| 延迟奖励 & 代理信号 | 长效满意度与短期反馈的冲突 | 贝叶斯滤波预测延迟回报 → **Impatient Bandits**（论文 1） |
| 逆强化学习的可兼容奖励 | 只判断“是否可行”不够细致 | “奖励兼容性”度量 → **Reward Compatibility**（论文 20） |
| 目标迁移 & 协变量偏移 | 只拥有源域完整信息、目标域只有特征 | 半参数效率界、双重稳健估计 → **Optimal Policy Adaptation**（论文 28） |
| 多代理动态定价 | 非零和竞争 + 乘客行为模型 | MARL + 随机效用模型 → **Dynamic Pricing in High‑Speed Railways**（论文 36） |
| 库存管理的 Dyna‑Q 加速 | 新产品无历史需求、模型偏差 | 迁移学习 Warm‑Start → **Data‑driven inventory management**（论文 29） |

> **核心趋势**：从**单一环境的离线学习**转向**带延迟、稀缺或不可靠监督的在线/离线混合**，并在理论层面提供 **信息论/统计效率** 的显式界定（如“Value of Progressive Feedback”或“semiparametric efficiency bound”）。

### 2.2 代表性论文  

| 编号 | 标题 | 主要贡献 | 任务场景 / 实验 |
|------|------|----------|-----------------|
| **1** | *Impatient Bandits: Optimizing for the Long‑Term Without Delay* | 1) 建立**延迟奖励的贝叶斯预测模型**，融合短期代理信号 2) 提出基于该模型的 bandit 算法并给出 **Regret** 上界，概念化 **Value of Progressive Feedback**。 | 在**播客推荐**系统上进行 A/B 实验（数亿用户），目标是 2 个月的重复收听率。 |
| **20** | *Reward Compatibility: A Framework for Inverse RL* | 将 IRL 的可行奖励集合概念推广为 **连续兼容度**，并给出**样本复杂度**分析，覆盖 **最优/次优专家示例**、**在线与离线** 两种数据采集方式。 | 提供 **可实现算法** 与 **理论样本上界**；实验覆盖 **表格 MDP** 与 **大规模 MDP**（未具体列出）。 |
| **28** | *Optimal Policy Adaptation under Covariate Shift* | 从 **因果视角** 给出奖励可辨识条件，推导 **有效影响函数** 与 **半参数效率界**，随后构造 **双稳健估计器** 并基于该估计器直接优化政策。 | 在两组公开数据集上验证 **奖励估计更精准**、**学习的策略逼近理论最优**。 |
| **36** | *Dynamic Pricing in High‑Speed Railways Using Multi‑Agent Reinforcement Learning* | 1) 设计 **RailPricing‑RL** 环境，支持 **多代理竞争/协作** 与 **随机效用模型**；2) 引入 **参数化 MARL 框架**。 | 在 **仿真平台** 中展示乘客选择、整体效用与收益的交互效果。 |
| **29** | *Data‑driven inventory management for new products: An adjusted Dyna‑Q approach with transfer learning* | 将 **Dyna‑Q** 与 **迁移学习** 结合，实现 **需求冷启动**；通过 **已有相似商品的需求** 提供 warm‑start。 | 在 **烘焙业真实数据** 上实现 **23.7%** 成本下降、**77.5%** 训练时间缩减。 |

---

## 3. 物理信息机器学习 (Physics‑Informed ML)

### 3.1 共性概览  

| 目标 | 常见难点 | 本轮创新 |
|------|----------|----------|
| **精确满足边界条件** | 传统 PINN 只能软约束 → **PINN‑FEM**（论文 3） | 用 **FEM** 在靠近边界的子域强制 Dirichlet 条件 |
| **逆问题 / 设计目标** | PINN 对逆问题收敛慢 | **CoCo‑PINNs** 融合 **共形映射** 坐标（论文 8） |
| **高维算子学习** | 大规模 PDE 需要大量参数且缺乏物理约束 | **PI‑Latent‑NO** 将 **DeepONet** 与物理约束端到端耦合（论文 52） |
| **海面波动非线性预测** | 传统数值求解慢且难以做同化 | **PINNs for phase‑resolved ocean waves** 直接学习 **全非线性势函数**（论文 53） |
| **应用实验** | 多样化物理场景验证 | 6 项实验（从简单 2D 到复杂 3D）展示 **PINN‑FEM** 超越标准 PINN（论文 3） |

> **趋势**：**混合数值/机器学习**（如 PINN+FEM、PINN+共形映射）正成为 **强制硬约束** 的主流手段；同时 **端到端物理约束的算子学习**（DeepONet 系列）在 **实时预测** 需求（如海浪、工业仿真）上取得突破。

### 3.2 代表性论文  

| 编号 | 标题 | 关键技术 | 实验验证 |
|------|------|----------|----------|
| **3** | *PINN‑FEM: A Hybrid Approach for Enforcing Dirichlet Boundary Conditions in Physics‑Informed Neural Networks* | 将 **有限元 (FEM)** 用于靠近边界的子域，实现 **强 Dirichlet**；其余区域仍用 **PINN** 软约束。 | 六个递增复杂度实验显示 **误差显著下降**，鲁棒性提升。 |
| **8** | *Conformal mapping based Physics‑informed neural networks for designing neutral inclusions* | 引入 **共形映射坐标 (CoCo‑PINNs)** 将几何复杂的包裹体映射到标准域，提升逆设计的 **可信度、稳定性、收敛性**。 | 通过模拟不同形状的 *neutral inclusion*，对比传统 PINN，误差降低。 |
| **52** | *Physics‑Informed Latent Neural Operator for Real‑time Predictions of time‑dependent parametric PDEs* | **双 DeepONet** 架构：Latent‑DeepONet 学习低维潜空间，Reconstruction‑DeepONet 将潜空间映射回物理空间；通过 **自动微分** 注入 PDE 约束，摆脱标注数据需求。 | 在多个参量 PDE 上实现 **近常数时间** 预测，显著快于传统物理‑信息算子。 |
| **53** | *Physics‑informed neural networks for phase‑resolved data assimilation and prediction of nonlinear ocean waves* | 将 **全非线性势函数** 用 PINN 参数化，直接从 **表面波高** 推断 **体积流场**；兼顾 **数据同化** 与 **长时预测**。 | 与解析线性解、实验波槽数据对比，误差在 **非线性、色散波** 上保持 < 5%。 |
| **33** | *Modeling Feature Maps for Quantum Machine Learning*（虽属量子方向，但也涉及噪声对 **QSVC**、**QNN** 的鲁棒性） | 评估 **噪声模型** 对 QML 算法的影响，发现 **QSVC** 对多数噪声最稳健。 | 通过 **仿真** 与 **噪声模型** 比较，为量子算法选择提供指引。 |

---

## 4. 大模型安全、偏见与可解释性  

### 4.1 趋势概括  

| 关注点 | 关键问题 | 本轮创新 |
|--------|----------|----------|
| **动态安全‑效用** | 传统防御忽视攻击的 **多轮演化** 与 **可用性损失** | **D‑SEC** 模型区分攻击者/合法用户 → **Gandalf** 红队平台收集 279k 攻击样本（论文 18） |
| **因果公平** | 多类 CNN 预测中的 **性别/情感** 偏差 | 使用 **因果模型** 在每个情感类上做 **OvA** 调整（论文 13） |
| **后处理公平** | 需要 **不改变模型** 的公平化方法 | **FairTTTS** 基于 **Tree Test Time Simulation** 进行决策路径微调（论文 30） |
| **模型可解释性** | 大模型推理过程不透明 | **NEUROLOGIC** 直接从 **隐藏层谓词** 抽取 **逻辑规则**（论文 40） |
| **推理模型可信度** | 检查 **CoT** 是否真实反映提示影响 | **Faithful CoT** 实验显示 **reasoning LLM** 在 **Cue 描述** 上更可靠（论文 31） |

> **核心趋势**：安全与公平不再是**后置修补**，而是 **设计阶段**（如 D‑SEC）或 **训练数据层面**（如迭代标签细化 ILR，论文 14）进行**主动优化**；同时 **可解释框架**（NEUROLOGIC）正向 **高层抽象规则** 演进，突破仅加局部特征重要性的传统方法。

### 4.2 代表性论文  

| 编号 | 标题 | 贡献要点 | 场景/数据 |
|------|------|----------|-----------|
| **18** | *Gandalf the Red: Adaptive Security for LLMs* | 1) **D‑SEC**：安全‑效用模型，显式区分攻击者/合法用户，建立多步交互的 **威胁模型**。2) **Gandalf**：众包红队平台，收集 **279k** 真实 prompt 攻击；公开数据集用于后续评估。 | 对 **系统提示**、**域受限**、**防御深度** 的
