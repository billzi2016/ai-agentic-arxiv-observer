# 2026-05-12 · cs.LG · Part 1/1

> 论文数：218 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑12 cs.LG 每日研究动态报告**  

> 本报告基于当日 218 篇 arXiv 论文的标题与摘要，严格按原文信息撰写。所有模型、数据集、方法名称均保留英文原文（如 *Diffusion Models、MuON、LoRA、GRPO* 等），不作杜撰或推断。为帮助非专业读者理解，报告在每个小节后均附简要科普说明。

---

## Ⅰ 总体概览  

本日 cs.LG 领域呈现 **四大热点**：

1. **生成模型的奖励对齐与推理优化**——包括噪声空间直接优化、奖励‑控制的理论分析、梯度‑自由框架以及一次性（One‑Step）生成的新的 OT/Flow 方法。  
2. **大模型后训练（RL/Finetune）方法的细粒度控制**——针对 **RLVR、GRPO** 等强化学习算法的熵崩溃、KL 调度、奖励稀疏性、对抗鲁棒性等提出新算法；同时出现 **参数‑高效微调（LoRA、Hybrid‑LoRA、LOFT）** 与 **多模态/工具规划（GRAFT、Trace、GPT‑Agent）** 的系统化探索。  
3. **数据、隐私与公平**——从 **因果公平的生存分析**、**数据审计（CTFusion、SATA、FERMI）**、**模型去记忆（MUONQ、MuON‑Quant、MuON‑Zero）**、**可解释性（FAMeX、AGOP、PCA‑HMM）** 以及 **公平与 OOD 主体**（如 *Causal Fairness for Survival Analysis*、*Beyond Prediction*）等多维度展开。  
4. **基础方法论与新理论**——包括 **梯度‑裁剪的谱方法**、**矩阵乘子 Born Machine 近似复杂度**、**强化学习的自适应校准**、**离散/连续流匹配的数值分析**、**层次化表示与激活几何（OUI、Over‑OUI、Deep Minds）**、**神经算子、PDE 识别（EqOD、CompNO）** 等。

下面按 **研究方向** 将全部 218 篇论文分别归类、概括核心贡献，并在同一方向内部对比不同工作。

---

## Ⅱ 生成模型的奖励对齐（Reward‑Aligned Generation）

| 编号 | 关键技术 | 主要贡献 | 适用场景 |
|------|----------|----------|----------|
| **[1] ZeNO** | **零阶噪声优化 (Zeroth‑order Noise Optimization)** | 将噪声空间搜索形式化为路径积分控制问题，使用 Ornstein‑Uhlenbeck 参考过程，实现 **不需要对生成器或奖励进行反向传播**。在蛋白质结构生成等不可微任务上表现卓越。 | 非可微生成器（如离散生物序列、分子结构） |
| **[3] Diffusion Alignment Landscape** | **原语（primitive）分析**：KL‑距离对应线性指数倾斜；Wasserstein‑距离对应近端传输（proximal transport）oracle。 | 揭示 **奖励函数的几何结构决定可实现的对齐原语**，为后续算法提供理论依据。 | 任何需要在给定距离约束下进行奖励调控的扩散/流模型 |
| **[22] Efficient Adjoint Matching (EAM)** | **线性基漂（linear base drift）重构** + **闭式邻接解** | 将原本高成本的 Adjacent Matching（需要全轨迹模拟+反向ODE）改为 **几步确定性 ODE**，显著提升 4× 训练速度。 | 文本‑图像 Diffusion/Flow 的奖励微调 |
| **[62] Monotonic Sampling Necessity** | **系统性实验**：四类非单调噪声调度在 DDPM、EDM、Flow‑Matching 上的对比。 | 实证 **单调采样是大多数模型的必要条件**，并提出 **Schedule Sensitivity Coefficient** 诊断工具。 | 采样调度的理论与实践指导 |
| **[60] W‑Flow** | **一次性生成 via Wasserstein Gradient Flow**，Sinkhorn 散度驱动的能量函数 → 训练后 **一次前向即完成采样**（ImageNet 256×256 FID=1.29，约 100× 加速）。 | 大幅降低推理成本的 **单步生成** 框架。 | 对时延极其敏感的工业级生成（如实时渲染） |
| **[61] Diffusion Prior Distillation (GDPD)** | **老师特征的扩散先验** + **后验抽样**，为 **部分序列学生** 传递长程信息。 | 解决 **短前缀分类泛化** 的教师‑学生知识迁移瓶颈。 | 时序分类、早期预测任务 |
| **[63] Entropy Polarity in RLVR** | **熵极性 (polarity) 解析**：正负极性对应扩张/收缩更新。提出 **PAPO** 通过优势重新加权平衡两类更新。 | 解释 **GRPO/GRPO‑系类的熵塌陷**，提供细粒度的熵控制手段。 | RLVR 中的策略探索与收敛 |
| **[64] ROMER** | **MoE 在模拟‑内存计算 (CIM) 环境的噪声校准** + **专家替换 + Router 校准** | 在模拟‑内存硬件噪声下 **恢复 MoE 负载平衡**，显著降低 perplexity（≈ 60%）。 | 需要在模拟‑内存芯片上部署的 MoE LLM |
| **[72] Beyond Parameter Aggregation** | **基于行为的联邦微调**：客户端只上传 **Prompt‑Response** 而非权重，服务器做 **语义共识**。 | 规模可达 400B 参数模型，通信成本下降 1000×，兼容异构模型。 | 大模型跨机构联邦微调 |
| **[75] Adaptive TD‑λ for MARL** | **基于密度比估计的自适应 λ**，无需显式统计策略分布 | 在 SMAC、Gfootball 中提升学习效率，克服多智能体大动作空间的 λ 设定困难。 | 多智能体强化学习 |
| **[84] Reach‑Avoid RL** | **RAPC 证书 + 收敛的 Bellman 形式** | 在 MuJoCo 环境下实现 **概率约束的最小成本** 学习。 | 安全／约束 RL |
| **[100] Parity Lower Bounds** | **单层 Transformer 与乘积注意力的表达能力** 证明——若无足够头数·多项式度，无法符号实现 parity。 | 为 **模型容量与表达极限** 提供硬上界。 | 理论分析 |
| **[101] Expected Batch OT** | **批量 OT 的期望耦合** 与 **Flow Matching** 误差分析 | 揭示 **小批量 OT 采样对 FM 速度/分布的影响**，提供批大小选择指南。 | 流匹配、OT‑驱动生成 |
| **[102] Conservative Linear Bandits** | **CMTRL 框架 + Safe‑AltGD** 解决 **约束下的多任务线性 bandit** | 兼顾 **样本效率** 与 **约束违例**，理论上 regret、约束违例均为 $\widetilde{O}(T^{2/3})$。 | 在线推荐、广告投放 |
| **[104] Fair Conformal Classification** | **自适应子群 Conditional Conformal**，在 **不公平子群** 上实现 **等化覆盖** | 兼顾 **预测集紧凑度** 与 **公平性**。 | 医疗、金融高风险决策 |
| **[109] Horizon Generalization in RL** | **必要充分条件** 表明 **多稳定性（multistability）是长视距 POMDP** 归纳的必要因素**；并对 **S4/State‑Space 模型** 进行实验验证。 | 解释 **并行 RNN 系列在长时序任务中失效** 的根本原因。 | 长时序 RL、机器人 |
| **[112] Task‑Alignment Benchmark (TAB)** | **任务对齐（Task Alignment）基准**：在 89 条“终端任务”中强制模型抉择“有用线索 vs 干扰”。 | 量化 **LLM 在真实环境中对指令的选择性**，发现当前模型 **对齐不足**。 |
| **[115] DECHRL** | **因果‑延迟（Causal‑Delay）强化学习** + **赋能‑探索（empowerment）** | 在 2D‑Minecraft、MiniGrid 中显著提升延迟环境下的学习效率。 |
| **[119] STRABLE** | **字符串‑表格基准**：108 张真实表格含大量字符串，比较 **端到端模型 vs 先编码后表格学习**。 | 揭示 **字符串特征在 Tabular Learning 中的关键作用**。 |
| **[124] Joint‑KL Autoregressive Theory** | **上界/下界匹配**：在 **joint‑KL** 目标下，**误差随序列长度 $H$ 线性增长**（ $\widetilde{O}(H)$），而在 Hellinger 上升至 $Ω(H)$。 | 为 **大模型自回归学习的长度 scaling** 提供理论基线。 |
| **[129] FAMeX** | **基于特征关联图的解释框架**，在 8 类基准上优于 **Permutation Feature Importance、SHAP**。 | 可解释性工具的新方向。 |
| **[146] KV‑Fold** | **KV‑Cache 视作 foldl 的累加器**，实现 **无额外训练的千亿级长上下文检索**（16K‑128K）并保持 **线性显存**。 | 长文档检索、开源 LLM 部署。 |
| **[148] MEME** | **多实体记忆评估**：包括 **Cascade、Absence、Deletion** 三类跨会话记忆任务。 | 衡量 **持续记忆能力** 的新基准。 |
| **[152] CAWI** | **Copula‑Aligned 随机权重初始化**（针对随机化神经网络） | 在 83+ 数据集上显著提升 **无梯度学习**（RandNN）表现。 |
| **[155] Decision‑AI Alignment** | **二臂上下文在线学习** 的 **下界 $\Omega(\sqrt{|H||B|T})$** 与 **上界 $O(\sqrt{|H|T\log T})$** | 证明 **人‑AI 对齐能显著降低学习复杂度**。 |
| **[166] UFO** | **Domain‑Unification‑Free 神经算子**：输入/输出可在不同离散网格上，**无统一网格** 仍保持高精度。 | 科学计算、跨尺度 PDE 预测。 |
| **[176] RE‑SD (Reflection‑Enhanced Self‑Distillation)** | **失败轨迹的反射学习** + **全局 Playbook** 让 **稀有成功** 也能提供监督。 | 在少成功样本的强化学习/对话任务中，大幅提升样本效率。 |
| **[184] 金融欺诈图神经网络** | **图结构 + 校准风险分数** + **结构正则化** | 在公开金融交易数据上实现 **高置信度的欺诈检测**。 |
| **[191] Discrete MeanFlow** | **CTMC 条件转移核的“一步采样”** 替代连续流的微分方程 | 适用于 **离散状态生成**（序列、离散符号）并提供 **概率保证**。 |
| **[203] Trajectory‑Based Data Attribution** | **AdamW‑Influence**、**一阶近似误差分析** 与 **K‑step Look‑ahead 选择策略** | 为 **数据价值评估、数据清洗** 提供 **更可信的影响估计**。 |
| **[213] SAECache** | **语义自适应 KV‑Cache 驱逐**：学习不同 token 类型的缓存价值（系统提示、Chain‑of‑Thought、工具调用等） | 在实际 LLM 推理服务中实现 **1.4–2.7×** 吞吐提升。 |

> **科普小结**：奖励对齐即在已有的扩散或流模型上加入外部目标（如人类偏好、化学属性），核心难
