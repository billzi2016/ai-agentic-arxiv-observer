# 2025-05-24 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑05‑24 cs.LG 研究动态报告  
**共 75 篇论文（第 1/1 部分）**  

> 本报告严格依据每篇摘要的原文信息进行梳理、归纳与比较，避免任何未出现的推断。专有名词、模型名称、数据集名称均保留英文原文。  

---

### 1️⃣ 热点方向概览  
| 方向 | 涉及篇数 | 代表性工作（编号） | 关键问题 |
|------|----------|-------------------|----------|
| **深度强化学习 / 多智能体强化学习** | 9 | 1、4、25、27、28、49、57、58、45 | ① 全局最优收敛理论（1） ② 零样本迁移与悲观估计（4） ③ 资源‑效率的 RL 预算分配（25） ④ 贝叶斯元‑RL 与拉普拉斯近似（27） ⑤ 多智能体离线模仿学习（28） ⑥ 将扩散策略引入 on‑policy RL（49） ⑦ 在线竞争性算法的 regret 分析（57） ⑧ 负梯度导致的懒惰似然偏移（58） ⑨ 对话系统的奖励驱动满意度预测（45） |
| **大模型压缩、量化与高效推理** | 11 | 5、10、42、43、48、63、68、69、71、72、61 | ① 激活感知的 Test‑time 裁剪（5） ② 联邦异构 LoRA 的无偏聚合（10） ③ 参数搜索驱动的 fine‑tuned 模型瘦身（42） ④ 量化感知的 ternary 适配（43） ⑤ 率约束量化 + OBS（48） ⑥ Kernel‑guided Zeroth‑Order 优化（63） ⑦ 测试时噪声轨迹搜索提升 Diffusion（68） ⑧ Sub‑1‑bit 二值化 + Learnable Transform（69） ⑨ 通过二分划分实现无 mask 的并行生成（61） ⑩ 解释性时间序列分类的轻量化卷积‑MLP 结构（71） ⑪ 通过残差流分析解释低位量化失效（72） |
| **LLM 公平性、偏见检测与安全对齐** | 7 | 18、20、30、37、41、64、55 | ① 噪声保护组下的 AUC 公平（18） ② 多轮对话自我去偏（20） ③ Confidence‑Weighted Selective Accuracy（30） ④ 通过概念集中 (COCA) 改进线性概念擦除（37） ⑤ 只调 bias‑only 向量即可实现推理提升（41） ⑥ 基于聚类的 Conformal Prediction 为 DTI 提供子群覆盖（64） ⑦ 通过微分不变式约束提升 PDE 发现的可解释性（55） |
| **图机器学习 + LLM 跨模态** | 6 | 7、12、39、46、33、44 | ① LLM 解决图数据四大缺陷的综述（7） ② RL‑驱动的图推理微调 (G1)（12） ③ LLM 在图持续学习中的潜力 (SimGCL)（39） ④ 非线性 LoRA (AuroRA) 在图任务上的优势（46） ⑤ 任务异质感知的多任务 LoRA (ThanoRA)（33） ⑥ 把现代 SSM 融入 Message‑Passing 形成 MP‑SSM（44） |
| **时序预测、环境/金融大模型** | 5 | 3、6、24、71、47 | ① 样本级自适应模型融合 TimeFuse（3） ② 位置编码器对 PM2.5 动态预测的影响评估（6） ③ Vision‑Language 零-shot 股票时序分析 VISTA（24） ④ 解释型时间序列分类器 CRITS（71） ⑤ 融合 CNN‑LSTM‑Transformer 的光伏电力欺诈检测（47） |
| **联邦学习 / 去中心化学习** | 4 | 10、35、59、59（重复） | ① FedHL 通过全秩全局模型消除 LoRA 截断偏差（10） ② 大模型在量子联邦学习中的蒸馏-适配 (LLM‑QFL)（35） ③ 引入移动客户端并利用分布感知移动模式提升 DFL 收敛（59） |
| **科学机器学习基准 / PDE / SPDE** | 6 | 14、34、52、55、73、75 | ① SPDEBench 为随机 PDE 提供统一基准（14） ② STFlow 用数据‑耦合 Flow Matching 学轨迹（34） ③ GAOT 结合几何感知 Transformer 学任意域 PDE（52） ④ 基于微分不变式的方程发现（55） ⑤ TRON 用稀疏传感重建全球辐射场（73） ⑥ MMET 通过 Multi‑input Multi‑scale Transformer 高效求解 PDE（75） |
| **持续学习、记忆保持** | 4 | 23、29、39、51 | ① 路径保护而非参数保护的 LwI（23） ② Inf‑SSM 通过 Grassmannian 正交约束防忘（29） ③ LLM（SimGCL）在图持续学习中克服任务泄漏（39） ④ 高秩分布式 PiSSA (HD‑PiSSA) 扩展 LoRA 维度（51） |
| **可解释性、训练数据归因** | 3 | 15、53、54 | ① AirRep 学习专用于 TDA 的表征（15） ② 软加权机器忘记框架避免 over‑unlearning（53） ③ 使用 per‑instance 隐私度量引导忘记（54） |
| **生成模型 & Diffusion 以及加速** | 4 | 11、56、61、68 | ① Partial‑mask (Prime) 在离散 Diffusion 中引入中间状态提升效率（11） ② 统一的自蒸馏框架学习 Flow Map（56） ③ Partition Generative Model 用分区取代 mask（61） ④ 通过噪声轨迹搜索实现 Diffusion 的测试时伸缩（68） |
| **优化算法 / 采样 / 约束** | 4 | 50、57、74、67 | ① 多目标 Wasserstein GD (MWGraD)（50） ② Pandora’s Box 与 Prophet Inequality 的改进 regret（57） ③ 两维 Parallel Tempering 解决硬约束 Ising 优化（74） ④ 动态衰落无线网络的因果发现（67） |
| **物理信息网络 / 结构化计算** | 3 | 22、36、55 | ① 融合 IBM 的 Eulerian‑Lagrangian PINN 处理 FSI（22） ② 自监督进化算子学习高维动力系统（36） ③ 基于差分不变式的方程发现（55） |
| **其它** | 7 | 2、8、9、13、16、17、26、38、40、41、45、47、58、60、62、70、71、72、73、74、75 等 | ① DB‑KSVD 可伸缩的字典学习用于 Transformer 嵌入解释（2） ② 知识引导 Prompt (KGP) 在合成数据上替代 ICL 示例（8） ③ 通过 LLM 合成 & 重加权提升移动端纠错数据（9） ④ 粒子系统驱动的 Hypergraph Message Passing（13） ⑤ 二元反馈的 Test‑time 适应 (BiTTA)（16） ⑥ CLaDMoP 通过 LLM‑+‑Drug‑Molecule 融合做临床试验结果预测（17） ⑦ 机械 in‑sensor 计算的可编程 Meta‑sensor（26） ⑧ 通过 ML‑多项式回归同时优化 HTL‑free 太阳能电池效率 & 稳定性（38） ⑨ MonarchAttention 用结构化矩阵实现零‑Shot 近似软注意力（40） ⑩ Bias‑only 适配的低成本推理微调 (41) ⑪ Reward‑driven 对话系统的满意度预测（45） ⑫ 负梯度导致的 Lazy Likelihood Displacement 与 NTHR 对策（58） ⑬ RefLoRA 对 LoRA 进行最优因式分解（60） ⑭ LORE 通过约束优化提升视觉编码器鲁棒性（62） ⑮ KerZOO 用核函数削减 ZO 估计偏差（63） ⑯ Meta‑Pruning via Graph Meta‑network (70) 等 |

> **总览**：本日论文聚焦在 **大模型效率提升**（压缩、量化、推理加速）、**强化学习理论与跨模态融合**、**科学计算基准化**、以及 **大模型公平性/安全性** 四大热点。几乎所有方向都呈现出 **理论保障 + 大规模实证** 双轨并进的趋势。

---

### 2️⃣ 代表性工作详解  

#### 2.1 深度强化学习与多智能体  
| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | *Finite-Time Global Optimality Convergence in Deep Neural Actor-Critic Methods for Decentralized Multi-Agent Reinforcement Learning* | 首次给出 **深度神经网络**（非线性）actor‑critic 在 **去中心化 MARL** 中的 **全局最优** 收敛证明，收敛速率 **O(1/T)**。 | 将深度网络嵌入 decentralized actor‑critic，克服了线性函数逼近只能保证 stationary 解的局限。 | 通过大规模离线实验验证理论收敛，覆盖多个 MARL 基准。 |
| **4** | *Pessimism Principle Can Be Effective: Towards a Framework for Zero-Shot Transfer Reinforcement Learning* | 引入 **悲观原则** 构造保守的目标函数，得到 **下界安全保证**，并证实在多源任务下 **单调改进**，避免负迁移。 | 两种保守估计、分布式优化算法、收敛保证。 | 在合成及真实转移任务上对比传统迁移 RL，表现更稳健。 |
| **25** | *Enhancing Efficiency and Exploration in Reinforcement Learning for LLMs* | 动态分配 **rollout 预算**（根据问题难度）提升 RL‑for‑LLM 的训练效率；提出 **自适应温度** 保持熵稳定，提升探索。 | 基于难度估计的预算调度 + 动态温度调节。 | 在数学推理等基准上取得与固定预算相同或更好表现，显著降低计算成本。 |
| **27** | *Bayesian Meta-Reinforcement Learning with Laplace Variational Recurrent Networks* | 在元‑RL 中使用 **拉普拉斯近似** 为每个任务提供完整后验分布；展示点估计方法的 **过度自信** 并在参数量上更紧凑。 | 拉普拉斯变分 + RNN 结构，可在训练后任选阶段做近似。 | 在 Meta‑World 等任务上与全变分基线持平，同时参数更少。 |
| **28** | *MisoDICE: Multi-Agent Imitation from Unlabeled Mixed-Quality Demonstrations* | 两阶段：**LLM+偏好RL** 标注专家轨迹 → **MisoDICE** 多智能体 DICE 扩展，实现 **混合质量离线模仿**。 | 价值分解 + 组合式策略优化，使目标是凸的；兼容大规模联合状态空间。 | 在 StarCraft‑II、MPE 等多智能体 benchmark 上，尤其在专家示例稀缺时显著领先。 |
| **49** | *GenPO: Generative Diffusion Models Meet On-Policy Reinforcement Learning* | 首
