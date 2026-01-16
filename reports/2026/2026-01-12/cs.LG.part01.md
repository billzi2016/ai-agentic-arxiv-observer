# 2026-01-12 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑12 cs.LG 每日研究动态报告**  
（共 65 篇论文，全文基于标题与摘要，严禁杜撰、推断）

---

## Ⅰ. 当日热点研究方向概览  

| 序号 | 方向 | 涉及篇数（含子主题） | 代表性工作 |
|------|------|----------------------|------------|
| 1 | **强化学习的鲁棒性、元学习与训练稳定性** | 1、4、5、6、20、36、58 | *Reward‑Preserving Attacks*、*Veto*、*FLORA*、*PRPO*、*Segmental Advantage Estimation* |
| 2 | **大语言模型（LLM）对齐、可靠性与安全** | 4、6、9、10、23、25、32、40、46、50、51、52、53、54、56 | *Veto*、*PRPO*、*Forward vs Backward DPO*、*SOT*、*SCALPEL*、*ARCQuant*、*d3LLM*、*RiskEval*、*KVzap*、*Sherry*、*Attention Floating* |
| 3 | **医学/生命科学×深度学习** | 2、8、11、16、19、38、41、47、65 | *LASAN*、*FASC*、*CalPro*、*O²DENet*、*BEAT‑Net*、*CoDAC*、*PSR*、*DT‑ICU* |
| 4 | **生成式化学、光学分子与材料创新** | 3、21、27、55、60 | *SyntheFluor‑RL*、*CompNO*、*PLANET v2.0*、*功能基团替换的Transformer*、*DataScribe* |
| 5 | **模型压缩、量化与硬件‑友好加速** | 8、32、34、45、50、51、64 | *FASC*、*ARCQuant*、*Free‑RBF‑KAN*、*KVzap*、*Sherry*、*LUT‑Compiled KAN* |
| 6 | **解释性、可验证性与 reproducibility** | 7、18、33、44、46、48 | *Post‑Publication Code Verification*、*MUCE*、*LabGraph*、*Adaptive‑Temperature Contrastive Learning*、*RiskEval*、*Optimal Learning‑Rate Schedule* |
| 7 | **图神经网络、图结构蒸馏与多视图特征选择** | 17、33、62、64 | *KAFUSE*、*LabGraph*、*InfGraND*、*LUT‑Compiled KAN* |
| 8 | **时间序列预测与多任务学习** | 13、38、39、54、59、61 | *DDT*、*CoDAC*、*TFEC*、*LVICL*、*Hybrid SARIMA‑LSTM*、*多任务Transformer for ETA* |
| 9 | **科学计算、偏微分方程与数值模拟的 foundation model** | 21、28、57 | *CompNO*、*VAE‑+‑Normalizing‑Flow for X‑ray*、*DiffCoder* |
|10| **理论创新：信息容量、最优控制、几何分析等** | 14、36、48、63 | *Innovation Capacity*、*Stagewise RL Geometry*、*Optimal Learning‑Rate*、*Riemannian Zeroth‑Order* |

> **总趋势**：  
> - **对齐安全**与**细粒度控制**成为 LLM 研究的核心，出现了从**梯度裁剪（Veto）**到**分布对齐（SOT）**再到**置信/风险评估（RiskEval）**的层层递进。  
> - **强化学习**从**对抗鲁棒性**扩展到 **元学习的任务推断（FLORA）**、**优势估计的局部化（SAE）**，并在 **离线 + 多任务** 场景下展现出更强的适应性。  
> - **医学/生物信息**的模型开始融合 **空间/时间先验**（如 **LASAN、BEAT‑Net、CoDAC、DT‑ICU**），并引入 **不确定性校准（CalPro）** 与 **特征不变学习（O²DENet）**。  
> - **生成式化学**通过 **强化学习约束合成可行性（SyntheFluor‑RL）**、**模块化算子（CompNO）**以及 **混合密度网络（PLANET v2.0）**，实现了从 **“结构‑到‑功能”** 的高效闭环。  
> - **压缩/量化**研究从 **统计‑梯度对齐（FASC）** 迁移到 **硬件‑友好的混合精度（ARCQuant、Sherry）**，并伴随 **KV‑Cache 剪枝（KVzap）** 与 **查表式 KAN（LUT‑Compiled）** 的实际部署验证。  
> - **可解释性**与 **可复制性** 正在形成体系：**MUCE** 提供多变量局部解释，**LabGraph** 将 ICD 编码转为图生成任务，**标准化代码验证** 为学术期刊提供可落地的流程。

---

## Ⅱ. 方向细分与代表性工作详评  

### 1. 强化学习：鲁棒性、元学习与训练稳态  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Reward‑Preserving Attacks** | 提出 **α‑保留奖励攻击**：在每个状态自适应调节扰动强度，使得 **α** × （名义回报 – 最坏回报）仍可实现。 | 动态扰动大小 **η** 通过学习的 critic `Q((s,a),η)` 估计；在深度 RL 中实现 **自适应对抗训练**。 | 在多种深度 RL 基准上，覆盖更广的扰动区间，且保留名义性能，优于固定半径攻击。 |
| **[4] Stable On‑Policy Distillation – Veto** | 解决 **on‑policy KD** 中学生‑教师分布差距导致的梯度异常。 | 在 **logit 空间** 构造几何桥梁，生成 **可调 β** 的中间目标分布；实现 **Adaptive Gradient Veto** 与 **Decisiveness Knob** 双功能。 | 在推理与推理任务上系统性超越监督微调及现有 on‑policy 基线。 |
| **[5] Offline Meta‑RL – FLORA** | 解决 **特征过度泛化** 引起的 OOD 偏差；通过 **流式任务推断** 与 **特征不确定性建模** 实现自适应校正。 | 使用 **可逆变换链** 对任务分布建模；引入 **return‑feedback** 调整特征组件；通过 **特征分布不确定性** 检测 OOD 样本。 | 在多个离线元任务基准上实现更快适应和更高的 meta‑policy 性能。 |
| **[6] PRPO** | 在 **critic‑free** 环境下，将 **过程奖励** 与 **结果奖励** 对齐，提供细粒度信用分配。 | 将推理序列依据语义线索分段，归一化过程奖励为 **token‑level advantage**，并通过 **位置‑参数平移** 与结果优势匹配。 | MATH500 上仅 8 条 roll‑out，准确率从 61.2%→64.4%，显著提升。 |
| **[20] Segmental Advantage Estimation (SAE)** | 通过 **段级优势估计** 缓解稀疏奖励下的 **GAE** 偏差。 | 基于低概率 token 边界划分子段；只在信息丰富的段转移处计算 **n‑step** 优势，降低噪声。 | 在多模型规模上提升 PPO 稳定性、样本效率，并在近似真实优势的相关性实验中表现更好。 |
| **[36] Stagewise RL & Regret Geometry** | 将 **奇异学习理论** 拓展至 RL，定义 **局部学习系数 (LLC)** 解释策略从 **高 Regret → 低 Regret** 的阶段性跃迁。 | 通过 **几何分析** 证明学习过程受 **Regret 曲面** 的拓扑结构支配；实验展示 “对立阶梯” 现象。 | 在网格世界环境中观察到阶段性政策发展，验证理论预言。 |
| **[58] RL for Neighborhood Selection in Local Search** | 将 RL 用于 **局部搜索的邻域选择**（TSP、PDPTW、车序列问题）。 | 对比 **多臂赌博** 与 **深度 PPO/DQN**，发现 **ε‑greedy** 在大多数问题上更稳健；深度方法虽强但计算成本高。 | 大规模实验提供不同问题的性能曲线与奖励函数设计经验。 |
| **[15] Simulated‑Annealing Batch Acquisition** | 将 **模拟退火** 应用于 **q‑EHVI** 等多目标 BO 批量采集函数的候选优化。 | 与梯度法 **SLSQP** 对比，在 **DTLZ2、Latent‑Aware** 等高维多目标上实现更大 **hypervolume** 增益。 | 通过直方图分析展示更广的 Pareto 前沿覆盖。 |

> **共性**：所有工作均围绕 **“如何在有限或噪声环境下提供更可靠的学习信号”** 进行方法创新——要么在 **扰动/对抗层面**（[1]），要么在 **目标/梯度层面**（[4],[6],[20]），要么在 **任务/特征层面**（[5],[58]），或在 **全局搜索层面**（[15]）。  
> **差异化亮点**：  
> - **[1]** 引入 **奖励保留比例 α** 以保持性能与鲁棒性的平衡；  
> - **[4]** 通过 **几何桥** 直接抑制低置信度 token 的有害梯度；  
> - **[5]** 将 **流形变换** 与 **特征不确定性** 结合，首次在 OMRL 中系统化 **特征过度泛化** 现象；  
> - **[20]** 将 **优势估计** 从 token 级提升到 **段级**，显著降低 GAE 的噪声累积；  
> - **[36]** 用 **学习系数** 解释 RL 的阶段性学习，是少有的理论 → 实验闭环。

---

### 2. 大语言模型（LLM）对齐、安全与效率  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[4] Veto** | **On‑policy KD** 稳定化：在 logit 空间构造中间目标，抑制梯度异常。 | **β** 参数作为 **Adaptive Gradient Veto** 与 **Decisiveness Knob**；兼容前向/反向 KL。 | 各推理/生成任务上 **显著超越** 监督微调与现有 on‑policy 基线。 |
| **[6] PRPO** | 将 **过程奖励模型（PRM）** 与 **结果奖励** 融合，实现 **critic‑free** 精细奖励分配。 | 基于 **语义分段** 的 token‑level advantage 正规化；**位置‑参数平移** 对齐两类优势。 | MATH500 上仅 8 次 roll‑out，准确率提升 3.2% 点。 |
| **[9] Forward vs Backward DPO** | 对比 **正向链式思考** 与 **反向校验** 两种偏好优化目标。 | 前向提升 **解题能力**，后向显著降低 **误报率**；均使用 **Low‑Rank Adaptation** 实现高效训练。 | GSM8K 上前
