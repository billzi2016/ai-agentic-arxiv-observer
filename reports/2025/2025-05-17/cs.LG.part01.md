# 2025-05-17 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑17 cs.LG（机器学习）每日研究动态报告  

**数据来源**：本日 arXiv cs.LG 类别共 75 篇论文（标题+摘要）。本文全部基于作者提供的摘要撰写，未加入任何推断或捏造内容。所有模型、数据集、方法名称均保留英文原词，未作翻译。

---

## 目录
1. **热点方向概览**  
2. **代表性工作与细分主题**  
   - 2.1 神经算子（Neural Operators）与偏微分方程（PDE）求解  
   - 2.2 大语言模型（LLM）可解释性、对齐与安全  
   - 2.3 迁移学习、负迁移与特征融合  
   - 2.4 图神经网络（GNN）自监督与跨任务表示  
   - 2.5 时间序列与气象预测的深度方法  
   - 2.6 对抗攻击、鲁棒性与安全防御  
   - 2.7 联邦学习、量化与高效训练  
   - 2.8 优化算法、收敛理论与数值分析  
   - 2.9 生成模型的持续学习与记忆保持  
   - 2.10 新数据集、基准与评测平台  
   - 2.11 其它创新理论与方法（多目标RL、代数几何等）  
3. **值得关注的趋势与未来研究方向**  
4. **科普解读（面向非专业读者）**  

---

## 1️⃣ 热点方向概览  

| 主题 | 涉及论文数 | 关键技术关键词 | 主要应用场景 |
|------|------------|----------------|--------------|
| 神经算子 & PDE 求解 | 3 | **Schrödingerised Kernel Neural Operator (SKNO)**、**GeoMaNO**、**Variational RUOT (Var‑RUOT)** | 高维流体、热传导、单细胞动力学等科学计算 |
| LLM 可解释性 & 对齐 | 13 | **LAMP**、**JULI**、**Safe Delta**、**J1**、**AdaCoT**、**Llama‑Affinity**、**Mutual‑Taught**、**Internal Causal Mechanisms**、**Latent Veracity Inference**、**Turn‑level RL**、**Reinforcing Multi‑Turn Reasoning**、**LLM‑as‑Judge**、**LLM‑Introspection** | 解释模型决策、增强安全、动态推理、偏好学习、抗 jailbreak |
| 迁移学习与负迁移 | 2 | **Residual Feature Integration**、**AdaptMol** | 多模态药物发现、跨任务特征共享 |
| 图表征学习（自监督） | 3 | **Generative & Contrastive Graph Representation Learning**、**Relation‑Aware Graph Foundation Model (REEF)**、**Metric Graph Kernels via Tropical Torelli Map** | 节点分类、链接预测、跨图任务 |
| 时间序列与气象预测 | 4 | **WaveTS (WDT)**、**FlashBias**、**FABLE**、**Zero‑Shot Mortality Forecasting** | 多尺度时序、天气、人口死亡率 |
| 对抗攻击与鲁棒性 | 3 | **JULI**, **FlashBias**, **FABLE** | LLM jailbreak、注意力偏置加速、天气模型对抗 |
| 联邦学习 & 量化 | 2 | **FedHQ**, **Fast RoPE Attention** | 跨设备协同训练、长序列推理 |
| 优化理论 & 收敛 | 4 | **AdamW 收敛率**, **Bulk‑SGD**, **Variational RUOT**, **On Membership Inference in Knowledge Distillation** | 深度学习优化、隐私风险评估 |
| 生成模型持续学习 | 2 | **CCD (Continual Consistency Diffusion)**、**Q‑Policy** | 生成式任务的终身学习、量子加速 RL |
| 新基准/数据集 | 6 | **HARDMath2**, **VenusX**, **PyScrew**, **HARDMath2**, **HARDMath2**, **HARDMath2**（出现多次，但是同一基准）| 应用数学推理、蛋白质功能、工业螺丝驱动、数学大模型评测 |
| 其他创新（多目标RL、代数几何、稀疏自编码器等） | 9 | **Adaptive Resolving for RL**, **MO‑IRL**, **Polynomial Neural Networks**, **k\*-Means**, **SplInterp**, **Var‑RUOT**, **Learning on a Razor's Edge**, **Metric Graph Kernels**, **Parameter Efficient Continual Learning (PEARL)** | 多任务RL、可解释网络结构、无参数聚类、Sparse AutoEncoder 解释等 |

> **整体趋势**：在**科学计算**（神经算子）和**LLM 安全/解释**两大方向上出现了大量理论与系统实验的交叉突破；同时**自监督图表征**和**时间序列混合频域/小波技术**也在逐步聚拢为可直接迁移到实际工业、医疗场景的应用链路。  

---

## 2️⃣ 代表性工作与细分主题  

### 2.1 神经算子（Neural Operators）与 PDE 求解  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 | 亮点 |
|------|-----------|----------|-----------|------|
| **Redefining Neural Operators in $d+1$ Dimensions for Embedding Evolution** | 引入 **auxiliary dimension** 把嵌入演化显式建模，形成 $d+1$ 维 NO 框架；提出 **Schrödingerised Kernel Neural Operator (SKNO)** 使用 Fourier‑based 演化算子。 | 通过 **lifting / recovery** 设计对嵌入的提升与恢复，证明 **resolution invariance** 与 **zero‑shot temporal generalization**。 | 超过 10 项基准，从 1D 热方程到 3D Rayleigh‑Taylor 不稳定性；同比分辨率训练、超分辨率推理、未见时间段的 zero‑shot 实验。 | 明确表明 **嵌入长度增长并非唯一提升手段**，提出更具理论根基的维度扩展；在高维流体模拟上显著超越 FNO、UNO 等基线。 |
| **GeoMaNO: Geometric Mamba Neural Operator for Partial Differential Equations** | 结合 **Mamba（线性复杂度）** 与 **几何刚性** 的新型外推算子；实现 **线性时间** 的 long‑range 依赖捕获。 | 采用 **Geometric Mamba** 替代 Transformer‑based NO，保持 **grid‑invariant** 性质，显著降低二次复杂度。 | 覆盖 Darcy 流、Navier‑Stokes 等标准 PDE 基准；对比 Transformer‑based NO，整体误差下降 **最高 58.9%**。 | 在保持 **几何一致性** 的前提下实现 **近似线性** 计算，开启 NO 低复杂度新路。 |
| **Variational Regularized Unbalanced Optimal Transport: Single Network, Least Action** | 将 **RUOT** 的最优条件强制嵌入网络**参数化**与**损失**，只学习单一标量场即可求解；对 **Wasserstein‑Fisher‑Rao** 中的 **growth penalty** 给出生物学先验对齐。 | **Var‑RUOT** 以 **变分形式** 直接逼近最小作用原理；在 **单细胞** 高维快照恢复实验中展现 **更低 action** 与 **更快收敛**。 | 模拟数据 + 单细胞真实数据；对比现有 OT / Schrödinger‑bridge 方法，展示 **动作更低、收敛更稳**。 | 通过**必需的最优必要条件**将 OT 问题“压缩”为单标量学习，提供 **理论‑实践双重突破**。 |

**共性**：三篇工作均聚焦 **提升 NO 的数值效率与理论可解释性**（从维度拓展、算子结构到最优传输），并在 **高维、非线性 PDE** 上提供 **超越现有基线的实验证据**。  

**差异**：  
- **SKNO** 强调 **嵌入演化的额外维度**，适用于时变 PDE（如 Rayleigh‑Taylor）。  
- **GeoMaNO** 通过 **Mamba** 实现 **线性复杂度**，更适合 **大规模网格**。  
- **Var‑RUOT** 则从 **最优传输视角** 出发，关注 **少量快照的动力学重建**（生物学场景）。  

---

### 2.2 大语言模型（LLM）可解释性、对齐与安全  

| 编号 | 论文 | 主要贡献 | 方法/实验 | 亮点 |
|------|------|----------|-----------|------|
| 2 | **Internal Causal Mechanisms Robustly Predict Language Model Out‑of‑Distribution Behaviors** | 证明 **内部因果变量** 能预测 OOD 行为；提出 **counterfactual simulation** 与 **value probing** 两种预测机制。 | 多任务（符号操作、知识检索、指令跟随）上 AUC‑ROC 显著高于基线；尤其在 OOD 场景下表现更稳。 | 首次把 **因果分析** 直接用于 **模型行为预测**，为安全评估提供可解释度量。 |
| 4 | **LAMP: Extracting Local Decision Surfaces From Large Language Models** | 提出 **Local Attribution Mapping Probe (LAMP)**，在不访问梯度/激活的前提下，构造 **线性局部代理** 关联模型自述解释与输出。 | 在情感分析、争议话题检测、安全 Prompt 审计三个任务上验证；与人类解释一致性良好。 | 为 **黑盒 LLM** 提供 **轻量审计工具**，适用于 API‑only 模型。 |
| 9 | **JULI: Jailbreak Large Language Models by Self‑Introspection** | 设计 **BiasNet** 小插件，仅利用 **top‑5 token log‑probabilities** 即可在 **黑盒 API** 环境下 jailbreak LLM。 | 在多模型上超越现有 SOTA jailbreak 方法；不需要模型权重或生成过程。 | 揭示 **基于 token 概率的自我审视** 可突破安全对齐，提示防御需关注 **概率层级**。 |
| 22 | **J1: Exploring Simple Test‑Time Scaling for LLM‑as‑a‑Judge** | 开发 **J1‑7B**，先在 **reflection‑enhanced 数据** 上微调，再通过 **RL + verifiable rewards** 强化；引入 **Simple Test‑Time Scaling (STTS)** 在推理时提升性能。 | 在 LLM‑as‑Judge 基准上实现 **4.8%** 绝对提升，STTS 规模效应提升 **5.1%**。 | 发现 **RL 训练阶段**是 STTS 效果的主要来源，为 **推理时动态资源分配** 提供新思路。 |
| 26 | **AdaCoT: Pareto‑Optimal Adaptive Chain‑of‑Thought Triggering via Reinforcement Learning** | 将 **是否触发 CoT** 建模为 **Pareto 目标**（性能 vs 计算成本），使用 **PPO + Selective Loss Masking** 进行自适应决策。 | 在生产流量数据上 CoT 触发率降低至 **3.18%**，平均响应 token 减少 **69.06%**，性能几乎不受影响。 | 解决 **CoT 生成成本高** 的痛点，实现 **成本‑效能 Pareto 前沿**。 |
| 12 | **Reinforcing Multi‑Turn Reasoning in LLM Agents via Turn‑Level Reward Design** | 首次系统化 **多轮 RL** 中的 **turn‑level reward** 设计；在 **GRPO / PPO** 基础上实现 **turn‑level** 版。 | 在多轮检索与 reasoning‑augmented search 中对 **可验证** 与 **LLM‑as‑judge** 两类奖励进行实验，显著提升 **稳定性、收敛速度、答案正确率**。 | 为 **长程推理** 中的 **细粒度 credit assignment** 提供实用框架。 |
| 14 | **Latent Veracity Inference for Identifying Errors in Stepwise Reasoning** | 在 **CoT** 每一步加入 **latent veracity 变量**，并使用 **Veracity Search (VS)** 进行离线搜索；训练 **Amortized Veracity Inference (AVI)** 进行零样本推断。 | 在 **ProntoQA, GSM8K, CommonsenseQA** 上定位错误效果显著；AVI 零样本表现可媲美 VS。 | 为 **自纠正** 与 **错误定位** 提供 **可解释的概率框架**。 |
| 59 | **Reasoning Large Language Model Errors Arise from Hallucinating Critical Problem Features** | 实证发现 RLLM 在图着色、稳定匹配等约束题上会 **hallucinate 未出现的边/约束**。 | 对 6 大模型（o1‑mini → Grok‑3 Mini）进行错误率对比与 CoT 文本分析；发现 **输入‑特征幻觉** 是主要错误根源。 | 指出 **LLM 推理安全** 的新风险点，呼吁在 **约束检查层** 加强检测。 |
| 34 | **Exploring Criteria of Loss Reweighting to Enhance LLM Unlearning** | 区分 **Saturation** 与 **Importance** 两种 **loss reweighting** 目标，提出 **SatImp** 组合策略提升 **LLM 失忘** 效果。 | 在多基准上展示 **Saturation** 对 unlearning 效果贡献更大；SatImp 兼顾两者取得进一步提升。 | 为 **LLM 权限撤回**（unlearning）提供 **可操作的权重设计原则**。 |
| 44 | **Safe Delta: Consistently Preserving Safety when Fine‑Tuning LLMs on Diverse Datasets** | 在 **Fine‑tuning** 后对 **delta 参数** 进行 **安全补偿**，在不牺牲效用的前提下控制安全退化。 | 四类数据集（大小、任务多样）实验显示安全保持率显著提升，实用价值高。 | 把 **安全约束** 直接嵌入 **微调后参数变化**，提供轻量防护层。 |
| 48 | **Beyond Scalar Rewards: An Axiomatic Framework for Lexicographic MDPs** | 从 **效用理论** 出发，构建 **Lexicographic MDP** 框架，展示在 **2‑维及更高维奖励** 场景下的 **最优策略特性**。 | 理论证明 **多维奖励** 能保留标量 MDP 的大多数性质；对 **约束 MDP**（CMDP）给出区别。 | 为 **多目标 RL** 与 **价值对齐** 提供 **公理化理论支撑**。 |
| 68 | **Mutual‑Taught for Co‑adapting Policy and Reward Models** | 通过 **EM‑style** 双向自监督迭代，同时提升 **policy model (PM)** 与 **reward model (RM)**，无需额外标注。 | 在 **AlpacaEval‑2** 上 8B PM 获得 **54.1%** 胜率；8B RM 在 **RewardBench** 上与 **GPT‑4o** 相当。 | 解决 **RLHF
