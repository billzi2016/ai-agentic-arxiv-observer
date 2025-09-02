# 2025-08-29 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑29  cs.LG  研究动态报告  

**统计**：本日共收录 58 篇 cs.LG 论文，覆盖 **模型适应性、持续学习/遗忘、时序生成与异常检测、优化与收敛理论、LLM 相关安全与公平、硬件高效推理、物理感知神经网络、跨模态生成与医学/工业应用** 等多个前沿方向。下面按照研究热点划分，并在每个热点下先概括共性趋势，再逐篇阐述核心贡献、方法要点、实验设置与主要发现，最后给出值得关注的趋势与科普解释。

---

## Ⅰ. 热点方向概览  

| 热点方向 | 关键问题 | 代表性技术关键词 |
|----------|----------|-------------------|
| **1️⃣ 冷启动适应性与在线学习评估** | 传统只看最终精度，忽略模型在“学习之初”产生的错误成本。 | **Guess‑and‑Learn (G&L)、在线/批量更新、误差轨迹、oracle reference band** |
| **2️⃣ 持续学习 / 记忆‑生成‑忘却** | 在任务序列中防止灾难性遗忘、兼顾隐私与存储。 | **MyGO、VILA、LoRA‑based Unlearning、QR‑LoRA、MELU** |
| **3️⃣ 时序数据生成、异常检测与概念漂移** | 长序列依赖、分布漂移、实时监测。 | **CALM、Stage‑Diff、DLGAN、Quantum‑enhanced GAN、OASIS、PowerGrow** |
| **4️⃣ 优化算法与收敛理论** | 解释训练动态、提升泛化、降低噪声。 | **Adaptive Heavy‑Tailed SGD (AHTSGD)、RASQL、PINN SGD convergence、Principled Approximation, AHTSGD** |
| **5️⃣ LLM 安全、隐私、可公平性、微调** | 迁移、忘记、序列化表格、少量样本微调。 | **VILA、QR‑LoRA、Accept or Deny、Standard vs Modular Sampling、InsightTab** |
| **6️⃣ 高效推理、边缘部署、硬件协同** | 资源受限场景下的低延迟、低功耗推理。 | **FastTTS、TConstFormer、Learn‑to‑Shard、SNL/Auto‑SNL、FastTTS, TConstFormer** |
| **7️⃣ 物理感知神经网络 (PINN) 与混合仿真** | 融合物理定律、提高稀缺数据情境下的预测。 | **PINN convergence, PhISM, Neptune, PINN‑based smart‑grid surrogate** |
| **8️⃣ 可解释性、OOD 检测、几何视角** | 通过激活子空间、图 Ricci 曲率解释模型局限。 | **Activation Subspaces (ActSub)、Graph Ricci Curvature for SAT, Priors Matter** |
| **9️⃣ 跨模态生成与医疗/工业** | 同时处理结构、序列、文本等多源信息。 | **CByG (药物设计)、MoE‑Health、KGCM (交通需求)、Speech‑Foundation models** |
| **🔟 其他创新** | 多标签排序、张量稀疏编码、参数高效微调、RL 长期绩效度量等。 | **UniMLR、ReLATE、Geometric‑Mean RL, QR‑LoRA, PMODE** |

> **整体趋势**：  
> - **从“终点”指标转向“过程”指标**（cold‑start 错误累计、学习曲线可视化）。  
> - **生成式记忆与离线巩固** 成为持续学习的核心（MyGO、G‑Mem）。  
> - **大模型微调与忘记** 趋向 **参数高效、无全模型访问**（VILA、QR‑LoRA、MELU）。  
> - **时序数据的“阶段化”或“层次化”生成**（Stage‑Diff、DLGAN）显著提升长程依赖捕获。  
> - **硬件‑软件协同**（常量‑KV‑Cache、FPGA‑SNL、RL‑调度）是边缘 AI 的必然方向。  
> - **几何/拓扑视角**（图 Ricci 曲率、Riemannian NML）帮助解释深度模型在特定任务上失效的根本原因。  

下面进入 **代表性工作细分**，对每篇论文给出 **核心贡献、方法特点、实验任务、主要结论**（均严格依据摘要，未出现的内容不作推断）。

---

## Ⅱ. 代表性工作细分

### 1️⃣ 冷启动适应性与在线学习评估  

| 论文 | 核心贡献 | 方法要点 | 实验任务/数据 | 关键发现 |
|------|----------|----------|----------------|-----------|
| **[1] Guess‑and‑Learn (G&L)** | 首次提出衡量 **累计错误成本**（cold‑start adaptability）的统一协议，定义四条轨道（Scratch/Pretrained × Online/Batch）。 | 逐步标注未标数据、即时预测 → 获得真实标签 → 在线或批量更新；提供 “oracle reference band” 作为可行性基准。 | MNIST、AG News；模型覆盖感知机、k‑NN、CNN、ResNet‑50、ViT‑B/16、BERT‑base。 | 小模型在早期错误更少；预训练的收益在不同领域差异显著；所有模型仍远高于 oracle，表明适应性不足。 |
| **[2] CALM** | 建立 **LLM‑mediated、闭环细调** 的实时异常检测框架，针对概念漂移。 | 基于 Apache Beam 实时流处理，使用 TimesFm 进行预测；加入 LLM‑as‑Judge 为异常提供语义判断并生成高质量训练样本。 | TSB‑UAD 基准（多链时序流）。 | 连续微调显著提升 ROC‑AUC；LLM‑Judge 能有效区分噪声与真实概念漂移。 |
| **[3] Detecting Domain Shifts in Myoelectric Activations** | 研究 **EMG 信号的非平稳域切换** 检测，使用流学习技术。 | 对 DB6（Ninapro）采用 KPCA（余弦核）预处理；比较 CUSUM、Page‑Hinckley、ADWIN 等漂移检测器。 | EMG 时序数据（跨主体、跨会话）。 | 现有漂移检测器在实时检测上表现有限，提示需要更鲁棒的流学习方法。 |
| **[15] Quantum enhanced ensemble GANs for anomaly detection in continuous biomanufacturing** | 将 **混合量子‑经典 GAN** 用于连续生物制药的异常检测。 | 构建 GAN‑ensemble；在模拟与真实光子量子处理器上对比。 | 设计的连续小分子生产过程数据集（正常 vs 异常）。 | 量子‑混合模型在检测突发原料波动时表现更好，展示了量子‑经典融合的潜力。 |

### 2️⃣ 持续学习 / 记忆‑生成‑忘却  

| 论文 | 核心贡献 | 方法要点 | 实验对象 | 主要结果 |
|------|----------|----------|----------|----------|
| **[4] MyGO** | 引入 **“wake‑sleep”** 两阶段框架：**生成记忆 (G‑mem)** 捕获新任务分布，离线阶段通过 **知识蒸馏** 合并全部任务。 | 仅保存紧凑的生成模型，不存原始数据；使用经验回放式蒸馏。 | Split‑MNIST（视觉）和 Split‑AG News（文本）。 | 与顺序微调基线相比显著降低灾难性遗忘，平均精度保持在高水平。 |
| **[5] VILA** | 改进 **LoRA‑based LLM Unlearning**：显式考虑 Fisher 信息的假设，**无需遍历全模型** 即定位忘记参数。 | 重新估计 Fisher 信息、采用启发式 “oracle reference”。 | TOFU、WMDP、MUSE 等忘记基准。 | 参数效率提升至 1/100，训练速度提升 40×，在所有基准上刷新 SOTA。 |
| **[39] QR‑LoRA** | 将 **QR 分解（列主元）** 作为 LoRA 基础，将 LoRA 参数压缩为 **标量系数**，实现极致参数效率。 | QR 提取正交基 → 只学习系数 → 参数数降至 601（比 LoRA 低 77×）。 | GLUE 任务。 | 在 GLUE 上匹配或超越全参微调、标准 LoRA、SVD‑LoRA。 |
| **[51] Standard vs. Modular Sampling** | 系统评估 LLM Unlearning 中 **邻域集合采样** 与 **采样策略**，提出 **Modular Entity‑Level Unlearning (MELU)**。 | 多邻域集合、非 1:1 采样、模块化学习。 | 多个 LLM Forget/Retain 基准。 | MELU 在忘记效能与保留性能之间提供更稳定的折中。 |
| **[18] CByG** | 将 **Bayesian Flow Network** 与 **梯度集成** 结合，用于 **结构化药物生成**，在 **亲合力、可合成性、选择性** 三维度上同步优化。 | 引入梯度指导的条件生成，提供统一评估基准。 | 多个药物‑目标对。 | 在全部三项指标上显著优于基线扩散模型。 |
| **[27] InsightTab** | 为 LLM 做 **Few‑shot Tabular Classification** 提供 **数据洞察蒸馏**（规则摘要 + 示例 + 反思），提升 LLM 对结构化数据的适配。 | “divide‑and‑conquer / easy‑first / reflective” 三大原则，结合 LLM 与传统模型。 | 9 个表格数据集。 | 在所有数据集上持续超越最先进方法；消融实验验证每一步的贡献。 |
| **[30] PhISM** | **Physics‑informed** 对高光谱图像进行 **光谱分解**，实现无监督的连续基函数学习。 | 通过物理先验约束实现解释性潜在空间。 | 多个高光谱分类/回归基准。 | 超越已有方法，且仅需少量标注。 |

### 3️⃣ 时序生成、异常检测与概念漂移  

| 论文 | 目标任务 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| **[8] Stage‑Diff** | 长期时序生成（跨数月、跨多变量）。 | **阶段式扩散**：跨阶段信息转移 + **逐阶段多尺度分解**（通道独立 + 跨通道融合）。 | 多真实长序列数据集，验证长期依赖与分布漂移捕获。 |
| **[9] DLGAN** | 合成时间序列，保持 **时序依赖**。 | 双层 GAN：**特征抽取+序列重构** 形成自编码器，GAN 负责生成特征向量。 | 4 个公开数据集，多个评估指标均优。 |
| **[15] Quantum‑enhanced GANs** | 连续生物制造过程异常检测。 | **混合量子‑经典 GAN**，在模拟电路与真实光子处理器上对比。 | 生产小分子过程的基准数据集。 |
| **[28] OASIS** | **海洋盐度稀疏插值**（drifter 轨迹）。 | **Diffusion‑Adversarial** 框架，专为稀疏、噪声重的海洋数据设计。 | 通过对比传统插值、机器学习方法展示优势（摘要未给出定量结果）。 |
| **[57] PowerGrow** | **电网拓扑+动态负荷联合生成**（生成可运行的电网案例）。 | **依赖分解 + 分层图 Beta‑Diffusion + 时间序列 auto‑encoder**。 | 多基准显示 98.9% 电流潮流收敛率、良好 N‑1 可靠性。 |

### 4️⃣ 优化算法、收敛理论与高效近似  

| 论文 | 研究焦点 | 方法/理论 | 实验/验证 |
|------|----------|-----------|-----------|
| **[10] Adaptive Heavy‑Tailed SGD (AHTSGD)** | 将 **噪声分布形状** 与 **Loss Sharpness (Edge of Stability)** 动态耦合。 | 早期注入重尾噪声，后期逐渐轻尾；自适应噪声尺度。 | MNIST、CIFAR‑10、SVHN；在收敛速度、泛化上均优于 SGD、其他噪声方法。 |
| **[6] Convergence of regularized agent‑state‑based Q‑learning (RASQL)** | 解析 **Q‑学习** 中使用 **非信念状态** 与 **策略正则化** 的收敛性。 | 将递归 Q‑表视为对 **正则化 MDP** 的固定点迭代。 | 数值示例验证理论收敛。 |
| **[29] Convergence of Stochastic Gradient Methods for Wide Two‑Layer PINNs** | 证明 **随机梯度** 在 **宽层 PINN** 上的线性收敛（高概率）。 | 关键在于 **Gram 矩阵正定性** 与 **激活函数通用性**。 | 与 GD 结果对比，展示 SG 方法的收敛保证。 |
| **[41] Principled Approximation Methods** | **模型压缩、架构搜索、优化** 的统一近似框架。 | 连续化离散约束（剪枝、量化）、共享层搜索、改进自适应优化器。 | 在图像分类
