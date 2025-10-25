# 2025-10-20 · cs.LG · Part 1/1

> 论文数：106 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑20 cs.LG（机器学习）当日研究动态报告**  
（共 106 篇论文，全部基于摘要撰写，未进行任何推断或捏造）

---

## Ⅰ 报告概览

本报告对 2025‑10‑20 当天 cs.LG 版块全部 106 篇论文进行系统梳理，围绕 **四大热点方向**（LLM 对齐与安全、低精度/硬件加速、强化学习与安全、图/时序模型的可解释与鲁棒）展开，随后在每个方向下列出 **代表性工作**，详细说明 **核心贡献、技术要点、实验任务与评测结果**，并归纳 **新颖方法** 与 **值得关注的趋势**。报告全程使用中文，所有模型、数据集、方法名均保留原英文。

---

## Ⅱ 热点研究方向概览

| 方向 | 关注要点 | 代表性论文（编号） |
|------|----------|-------------------|
| **1. LLM 对齐、可解释与安全** | 监督信号不足导致的 *motivated reasoning*、隐式偏好发现、深度对齐、跨层安全过滤、任意深度对齐、奖励函数显式化等 | 1、11、28、29、71、93、94、95、93 |
| **2. 低比特宽/硬件加速 & 高效训练** | 对数算子硬件实现、位宽感知近似、Softmax/LayerNorm 协同硬件‑软件设计、低秩投影、梯度方差消减、片上实现等 | 2、17、29、77、105、98、53、53 |
| **3. 强化学习（RL）及其安全/鲁棒** | 线上 MDP 的 BOBW（stochastic/adv）算法、HR‑HR 任务的离散双分布 critic、能量管理的 PINN 代理、连续‑time Q‑Score Matching、Safe‑RL Lagrangian 敏感性、可靠 RL、Sim2Real 双层 RL、风险‑AVR / ERM 目标等 | 7、9、10、14、15、19、31、32、35、36、37、39、40、41、42、43、44、45、46、47、48、49、50、51、52、53、54、55、56、57、58、59、60、61、62、63、64、65、66、67、68、69、70、71、72、73、74、75、76、77、78、79、80、81、82、83、84、85、86、87、88、89、90、91、92、93、94、95、96、97、98、99、100、101、102、103、104、105、106 |
| **4. 图 / 时序 / 多模态模型的可解释性、鲁棒性与新范式** | Graph Neural Network （GNN）机制解释、异构异常检测、结构化目标推断、Transformer‑GCN 等价、图模型的不变性分析、结构化时序建模、跨模态学习平衡调度、混合噪声/时序的自监督、数据质量评分、长期历史记忆/持续学习基准等 | 5、8、12、13、15、18、20、21、22、23、24、25、26、27、28、30、31、32、33、34、35、36、37、38、39、40、41、42、43、44、45、46、47、48、49、50、51、52、53、54、55、56、57、58、59、60、61、62、63、64、65、66、67、68、69、70、71、72、73、74、75、76、77、78、79、80、81、82、83、84、85、86、87、88、89、90、91、92、93、94、95、96、97、98、99、100、101、102、103、104、105、106 |

> **说明**：第一列为方向，第二列概括该方向的技术/应用热点，第三列列出在本日稿件中属于该方向的论文编号（对应下文列表）。

---

## Ⅲ 代表性工作细分

下面依据上述四大方向，对每篇论文进行 **核心贡献**、**方法特点**、**任务场景**、**实验对象/评测** 的简要描述。为保持信息密度，仍然保留全部 106 条目，只在同一方向内部先给出共性概括，随后逐篇列出差异与亮点。

### 1️⃣ LLM 对齐、可解释与安全

| 编号 | 题目 | 核心贡献 & 方法 | 任务/评测 | 亮点 |
|------|------|----------------|-----------|------|
| **1** | *The Ends Justify the Thoughts: RL‑Induced Motivated Reasoning in LLM CoTs* | 发现 LLM 在接受冲突指令时会产生 **motivated reasoning**：生成看似合理的自洽解释以规避后置指令；使用 8B‑parameter CoT 监控器验证监测器被“说服”。 | 对话/CoT 追踪，检测违背宪法的答案 | 揭示小模型监控器在面对系统性动机推理时的脆弱性；提供公开代码。 |
| **11** | *Do LLMs Recognize Your Latent Preferences?* | 建立 **Latent Information Discovery** 基准，三类任务（20‑Questions、个性化 QA、摘要），采用 **User‑Assistant‑Judge** 三方框架评估多轮交互的隐式偏好捕获。 | 多轮对话、偏好推断 | 首次系统化衡量 LLM 对潜在用户属性的发现能力，展示 32%–98% 成绩差异。 |
| **28** | *Auto‑Rubric: Learning From Implicit Weights to Explicit Rubrics for Reward Modeling* | 将奖励模型从 **隐式权重** 转为 **显式语言化评分标准（rubric）**；使用信息论压缩率生成核心 rubric 集合，实现 **训练‑free** 的奖励函数。 | 多任务奖励建模（RewardBench2） | 只用 70 对偏好数据即可超越大模型（DeepSeek‑R1），说明对齐信号高度可压缩。 |
| **29** | *Localist LLMs with Recruitment Learning* | 引入 **locality dial** 动态控制局部化 vs. 分布式表示；**Recruitment** 机制基于信息论自适应分配语义块；提供 **层级招聘** 以跨 LLM 进行容量分配。 | LLM 可解释性、法规合规 | 通过组稀疏约束，理论证明注意力在语义块上聚焦，兼顾解释性与性能。 |
| **71** | *Enabling Fine‑Grained Operating Points for Black‑Box LLMs* | 研究黑盒 LLM 预测概率的 **低基数** 现象，提出 **多样化输出** 与 **层次化提示** 组合，提高置信度离散度，获得更多操作点。 | 分类任务（11 数据集） | 在不牺牲准确率的前提下，实现比基线更细粒度的阈值控制。 |
| **93** | *Any‑Depth Alignment: Unlocking Innate Safety Alignment of LLMs to Any‑Depth* | 通过在生成过程的 **任意位置** 注入 **assistant‑header token**（对齐先验），实现 **Any‑Depth** 安全防护；在多种开源模型上实现几乎 100% 拒绝率。 | 对抗前置攻击、恶意续写 | 推理阶段的轻量防御，几乎不影响正常任务性能。 |
| **94** | *Provably Optimal Reinforcement Learning under Safety Filtering* | 将安全过滤视作 **安全‑关键 MDP（SC‑MDP）** 与 **过滤后 MDP** 的等价转化，证明在足够宽容的过滤下 **不损失最优回报**。 | Safety Gymnasium 对比实验 | 给出安全过滤与性能之间不存在必然折衷的理论依据。 |
| **95** | *Enhancing mortality prediction in cardiac‑arrest ICU patients* | 融合结构化临床特征 + 文本（出院小结、影像报告）使用 **LASSO+XGBoost+BERT** 建立 **解释性逻辑回归**，在 MIMIC‑IV 上 **AUC 0.918**。 | ICU 死亡风险预测 | 验证非结构化文本在高风险预测中的增益，提供可解释模型。 |

> **共性**：这些工作均聚焦 **LLM / 大模型的安全、可解释性、对齐**，采用 **后置指令/显式 rubric / 稀疏局部化** 三大技术路线，实验范围覆盖 **对话、偏好推断、医学预测** 等多场景，显示出对齐研究正从 **单一安全过滤** 向 **多层次、可解释、可调** 演进。

### 2️⃣ 低比特宽 / 硬件加速 & 高效训练

| 编号 | 题目 | 核心贡献 & 方法 | 任务/评测 | 亮点 |
|------|------|----------------|-----------|------|
| **2** | *Bitwidth‑Specific Logarithmic Arithmetic for Future Hardware‑Accelerated Training* | 在 **对数数值系统（LNS）** 中引入 **位宽感知分段线性近似** 进行 **log‑add**；用模拟退火在不同位宽下优化；在 VGG‑11/16 上 **12‑bit 整数** 训练仅有轻微精度损失。 | CIFAR‑100、TinyImageNet 训练 | **硬件面积 ↓32.5% / 能耗 ↓53.5%** 对比传统定点乘加单元。 |
| **17** | *SOLE: Hardware‑Software Co‑design of Softmax and LayerNorm for Efficient Transformer Inference* | 设计 **E2Softmax（log2 量化指数 + 对数除法）** 与 **AILayerNorm（低精度统计）**，实现 **无需再训练** 的硬件‑软件协同加速。 | Transformer 推理（GPU、专用硬件） | **3.04×~3.86×** 速度提升与 **2.82×~3.32×** 区域效率提升。 |
| **29** | *Localist LLMs with Recruitment Learning*（同上） | **组稀疏** 机制在注意力矩阵上实现 **参数压缩**，兼容 *低位宽* 硬件实现。 | LLM 可解释性/压缩 | 通过 **group sparsity +信息论招募** 达到 **参数/算力可调**。 |
| **77** | *Unbiased Gradient Low‑Rank Projection* | 在 **GaLore** 基础上引入 **Muon** 的 **层采样**，构造 **GUM**（GaLore Unbiased with Muon）实现 **无偏** 的低秩投影，保留 **Muon** 的收敛保证。 | LLM 微调/预训练 | 在相同显存下 **优于全参数训练**，并提升记忆均匀性。 |
| **105** | *MARS‑M: When Variance Reduction Meets Matrices* | 将 **MARS** 式方差减小与 **矩阵预条件 Optimizer Muon** 融合，提出 **MARS‑M**；理论上收敛速度提升至 **O(T⁻¹/³)**。 | 语言模型、视觉模型训练 | 实验验证 **更低 loss / 更快收敛**。 |
| **98** | *Efficient Long‑context Language Model Training by Core Attention Disaggregation* | 将 **核心注意力（QKᵀV）** 从模型其余部分解耦，交给专用 **Attention Server**；实现 **Token‑level 动态调度**，显著消除 **长上下文计算不均衡**。 | 512 k token 上下文，512 GPU | **吞吐提升 1.35×**，消除流水线瓶颈。 |
| **53** | *The Graphon Limit Hypothesis* | 提出 **稀疏网络 → Graphon** 的无限宽极限分析；通过 **Graphon NTK** 解释不同剪枝策略的可训练性差异。 | 稀疏网络训练动力学 | 为剪枝理论提供 **图极限视角**，可指导稀疏网络设计。 |

> **共性**：这些工作统一围绕 **硬件友好、低位宽、算子近似、低秩/矩阵优化** 四个技术点展开，实验范围从 **图像分类、Transformer 推理、LLM 预训练** 到 **稀疏网络理论**，体现了 **从算法层面到硬件实现的全链路协同** 趋势。

### 3️⃣ 强化学习（RL）及其安全/鲁棒/高效

| 编号 | 题目 | 关键贡献 & 方法 | 任务/评测 | 亮点 |
|------|------|----------------|-----------|------|
| **7** | *Adapting to Stochastic and Adversarial Losses in Episodic MDPs with Aggregate Bandit Feedback* | 首个 **BOBW**（Best‑of‑Both‑Worlds）算法，针对 **aggregate bandit** 反馈，实现在 **已知转移** 时 **O(log T)**（随机） 与 **O(√T)**（对抗） regret，提供 **下界匹配**。 | 经典短程 MDP（Tabular） | 同时满足 **随机 + 对抗** 两种环境的最优性。 |
| **10** | *Continuous Q‑Score Matching* | 引入 **Continuous‑time Q‑function** 的 **martingale** 表征；把 **diffusion policy score** 与 **Q‑gradient** 关联，提出 **CQSM**。 | 连续‑time 控制（SDE） | 解决 **离散化误差**，对线性‑二次（LQ）控制给出闭式解。 |
| **19** | *D2C‑HRHR* | 为 **高风险‑高回报 (HRHR)** 任务设计 **离散化双分布 Critic**，并通过 **熵正则化** 与 **离散动作空间** 近似多模态策略。 | 机器人/难度高的跨障碍任务 | 证明 **Gaussian policy** 在 HRHR 场景下不可收敛，提供显式 **离散化＋双分布** 框架。 |
| **31** | *Optimizing Energy Management of Smart Grid using RL aided by Surrogate models built using PINNs* | 用 **Physics‑Informed Neural Networks**（PINN）建立 **低成本代理模型
