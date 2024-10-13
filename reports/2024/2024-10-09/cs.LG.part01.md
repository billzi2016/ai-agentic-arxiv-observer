# 2024-10-09 · cs.LG · Part 1/1

> 论文数：95 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑09  cs.LG 当日研究动态报告  

（全文基于 95 篇论文的标题与摘要撰写，未加入任何未出现的信息；所有模型、数据集、方法名称均保留原英文写法）

---

## 一、热点方向概览

| 方向 | 代表性议题 | 关键技术/方法 | 受关注的子主题 |
|------|-----------|---------------|----------------|
| **大语言模型（LLM）微调、校准与安全** | 不确定性量化、低秩适配、对齐安全、指令层级、模型自我提升 | UQ4CT、EVA、MaCP、QuAILoRA、SEAL、ISE、AlphaLLM‑CPL、MCTS  | ① 功能层面的校准（Expected Calibration Error） ② 参数高效的 LoRA / 低秩适配初始化 ③ 细粒度安全约束与攻击防御 ④ LLM 自我改进（行为蒸馏） |
| **优化器 / 训练效率** | 零阶梯度、内存友好 SGD、二阶收敛、数据流自动化、蒸馏新范式 | Addax、DP‑SGD 二阶收敛、DCP、Convex Distillation、CMKD、InAttention、Noise‑as‑All‑You‑Need | ① 通过 zeroth‑order 梯度降低显存 ② 通过噪声实现 DP‑SGD 的二阶收敛 ③ 通过代码空间搜索自动发现 HW 数据流 ④ 消除非凸性，实现“一键蒸馏” |
| **联邦学习、分布式与去学习** | 去中心化 FL、异构模型聚合、隐私去学习、群体公平攻击、鲁棒聚类 | OledFL、Addax‑式改进、FedL2G、PFAttack、TCGU、FUCRT、CS‑RCFL、DFedCata、DH‑Benchmark | ① 去中心化一致性（Opposite Lookahead） ② 模型/参数异构的协同训练 ③ “忘记”机制（机器去学习、图去学习） ④ 对公平性的攻击与防御 ⑤ 鲁棒聚类与医疗跨机构 FL |
| **图神经网络（GNN）表示学习、解释与去学习** | DGRL 基准、Higher‑order 结构（CCNN / combinatorial complex） 、图异常检测、图去学习、解释稳定性 | DGRL Benchmark、TopoTune (GCCN) 、DiffGAD、TCGU、Matcha、FGAI、DLGNet、DeSGraDA、AskGNN | ① 有向图结构学习的基准化（PE‑增强 Graph Transformer） ② 高阶拓扑（Combinatorial Complex） ③ 基于扩散的无监督异常检测 ④ 零视图图去学习（Transferable Condensation） ⑤ 解释的 **Faithful** 稳定性 |
| **安全强化学习 / 约束决策** | 机会约束的 MDP、结构信息驱动探索、Goal‑Conditioned RL、策略切换 | Flipping‑based Policy、SI2E、Q‑WSL、EventFlow（非 RL）、Safe RL 框架 | ① 把 **chance‑constraint** 转化为可实现的 flipping 策略 ② 通过结构互信息设计内在奖励 ③ 通过 DP‑style 动态规划融合监督学习 |
| **科学机器学习 / 物理驱动模型** | PINN 先验、混沌系统建模、时空微分方程、因果表示学习、气象 ODE、神经 PDE 求解器 | MaD‑Scientist、SciML‑Lorenz、WeatherODE、Neural Parametric Solver、Causal Representation Learning (CDSD)、MatMamba、MoE++、EventFlow、Dynamic Metastability | ① 用低成本 PINN 数据预训练科学基础模型 ② 将物理方程嵌入深度网络实现高效模拟（ODE、PDE） ③ 用 LLM‑驱动的 **Curriculum Preference Learning** 改进推理 ④ **动态元稳态** 揭示自注意力模型的长时行为 |
| **理论与工具** | 对齐度量、鲁棒性证书、分布估计、ε‑net、随机平滑、对抗攻击、模型可解释性基准 | Conformal Prediction Survey、Adaptive Refinement (ℓ^p‑Distribution), ACR‑Critique、Mirror Bridges、Transferable Equivariance, Implicit Net Generalization, SAGE (SAE Ground‑Truth), Quanda (TDA), POLCA Net, DCP, etc. | ① 统一的 **误差校准** 与 **不确定性估计** 框架 ② 对抗模型理论（transferability error） ③ 大模型解释的 **特征空间通用性** ④ 计算几何的在线 ε‑net ⑤ 隐私/鲁棒性的 **噪声即二阶收敛** |

> **总体趋势**：  
> 1. **LLM 微调安全化** 正在从“仅提升性能”转向“同时保证校准、隐私与对抗鲁棒”。  
> 2. **内存/计算友好优化**（Addax、InAttention、DP‑SGD 二阶收敛）在大模型训练生态中快速成熟。  
> 3. **联邦学习去中心化与去学习** 形成完整闭环：从 **高效通信**（OledFL、DFedCata）→ **异构模型融合**（FedL2G）→ **可审计忘记**（TCGU、RSU、FUCRT）。  
> 4. **图机器学习** 进入 **基准化+高阶结构** 双轮驱动阶段，出现 **解释可稳定** 的新需求。  
> 5. **科学机器学习** 通过 **低成本物理先验**（PINN、SciML）和 **LLM‑in‑the‑loop**（AlphaLLM‑CPL）打破传统 “黑箱” 框架。  

下面按照上述方向展开，**逐篇概述核心贡献、方法要点与实验情境**，并在同一方向内部先给出共性总结，再点出每篇的差异亮点。

---

## 二、方向细分与代表性工作

### 1️⃣ 大语言模型微调、校准与安全

| 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|-----------|----------|
| **Functional‑level Uncertainty Quantification for Calibrated Fine‑tuning on LLMs** (UQ4CT) | 首次在 **功能空间**（Prompt‑dependent LoRA mixture）层面对不确定性进行校准，显著降低 Expected Calibration Error (ECE)。 | 将 LoRA‑expert mixture 视为 **函数集合**，在微调期间加入 **校准损失** 对齐功能‑层置信度与预测正确性。 | 在 4 个多选题基准 + 2 个开放式 QA 上，ECE 降低 >25%，在分布迁移下保持校准与准确度。 |
| **Explained Variance Adaptation (EVA)** | 为 LoRA 初始化提供 **理论上最大化梯度信号** 的方案，兼顾自动 **rank‑自适应**。 | 在 minibatch 激活上做增量 SVD，选取解释方差最大的右奇异向量用于 LoRA 权重初始化。 | 在语言生成、图像分类、RL 等 10+ 任务上收敛更快、最终分数最高；同时可在固定参数预算下自动调低 rank。 |
| **MaCP: Minimal yet Mighty Adaptation via Hierarchical Cosine Projection** | 将低秩权重改动投影到 **离散余弦空间**，实现 “极小参数” 的高效适配。 | 先把 LoRA 增量做 DCT，划分频谱层级并保留关键频段。 | 在 NLU、NLG、图像分类、视频理解上均优于 LoRA／AdaLoRA，内存/ FLOPs 均下降 30%+。 |
| **QuAILoRA: Quantization‑Aware Initialization for LoRA** | 解决 **QLoRA** 量化误差导致的微调性能下降，提供 **量化感知初始化**。 | 通过一次前向‑后向采样估计量化噪声，并在 LoRA 初始化时抵消该噪声。 | 多型号 4‑bit QLoRA 在验证困惑度下降 75%，下游任务准确度提升 86%（相当于把 4‑bit 升到 8‑bit）。 |
| **SEAL: Safety‑enhanced Aligned LLM Fine‑tuning via Bilevel Data Selection** | 将安全/对齐视作 **双层优化** 的数据排序任务，显式提升微调安全性。 | 上层 bilevel 优化学习 **安全/高质量数据** 排名函数；下层利用排好序的数据进行 LoRA 微调。 | 在 Llama‑3‑8B‑Instruct 与 Merlinite‑7B 上安全对齐胜率提升 8.5% / 9.7%。 |
| **Instructional Segment Embedding (ISE)** | 在模型内部编码 **指令层级优先级**，显著提升对恶意 Prompt 的鲁棒性。 | 类似 BERT‑segment embedding，将系统、用户、系统指令等类别映射到独立嵌入向量并相加。 | 在 Structured Query 与 Instruction Hierarchy 基准上鲁棒准确率提升 15.75%–18.68%；AlpacaEval 的指令遵循度提升 4.1%。 |
| **AlphaLLM‑CPL** | 用 **Monte‑Carlo Tree Search**（MCTS）轨迹进行 **配对偏好学习**，实现 LLM 的自我提升。 | ① 把同父节点的子轨迹配对形成 step‑level 对比 ② Curriculum Preference Learning 按难度自适应训练顺序。 | 在数学推理基准上对比前沿 MCTS‑蒸馏方法提升 10%+ 以上。 |
| **Mamba / MatMamba** （虽是 SSM，仍属 LLM 替代） | 通过 **Matryoshka** 嵌套结构，实现单模型多尺寸弹性部署。 | 将 Mamba2 的块内部改为可嵌套维度，训练一次即可得到多层次子模型。 | 在 ImageNet、FineWeb 上与同规模 Transformer 持平或更好，且推理成本更低。 |
| **Flipping‑based Policy for Chance‑Constrained MDPs**（虽是 RL，但涉及决策安全） | 用 **硬币翻转** 机制实现 **chance‑constraint** 的可行策略，在安全约束下保持性能。 | 在每个状态下动态设定翻转概率与两个动作候选；在理论上证明最优解集合包含此类策略。 | 在 Safety‑Gym 基准上提升现有安全 RL 算法的表现（相同安全上限下更高回报）。 |
| **Q‑WSL: Optimizing Goal‑Conditioned RL with Weighted Supervised Learning via Dynamic Programming** | 将 **Goal‑Conditioned Weighted Supervised Learning** 与 DP 融合，克服普通 GC‑WSL 无 “轨迹拼接” 的缺陷。 | 通过 DP 直接算出最优 (state,goal) 动作，然后在监督学习中使用该最优动作标签。 | 在多种稀疏奖励任务上突破 GC‑WSL 基准，提升样本效率与鲁棒性。 |
| **SI2E: Effective Exploration based on Structural Information Principles** | 使用 **结构互信息** 构造层级编码树，实现对状态‑动作空间的高效
