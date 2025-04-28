# 2025-04-24 · cs.LG · Part 1/1

> 论文数：71 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑24 cs.LG 每日研究动态报告  
（共 71 篇论文）

> **报告撰写原则**  
> - 仅依据摘要原文描述，未出现的信息不做推断。  
> - 专有名词、模型/数据集/方法名称均保留英文原文。  
> - 兼顾技术深度与科普可读性，尽量让非专业读者也能把握核心贡献。  

---

## 1. 本日热点方向概览  

| 序号 | 热点方向 | 涉及篇数 | 典型代表 |
|------|----------|----------|----------|
| 🔹 **大模型·LLM 与生成式 AI** | ① LLM 推理与训练（EM Policy Gradient、RAGEN、Replay + LoRA） ② LLM 安全与可解释性（Statistical Runtime Verification、Leakage Poisoning） ③ LLM 与小模型协同（Position Paper “Large + Small Models”) | 7 | 61、71、52、48、58、19、42 |
| 🔹 **图神经网络 & 图结构学习** | ① 异构图与结构不平衡（HeRB） ② 隐私图学习（Local DP on Random Dot‑Product Graphs） ③ 跨层链接权重预测（MSGCN） ④ 多模态/多任务图学习（PTCL、PTCL‑FL, PTCL‑FLiD） | 7 | 11、10、51、40、41、57、31 |
| 🔹 **时序预测 & 非平稳性** | ① 目标导向/区域导向预测（Goal‑Oriented Forecasting、CANet、Goal‑Oriented Time‑Series） ② 关键基础设施时序（城市污水、QoS、能源、交通） ③ 模型鲁棒性 / 资源受限部署 | 9 | 26、57、22、62、58、56、44、45、68 |
| 🔹 **扩散/生成式模型的物理或任务约束** | ① 物理感知的生成（Synthetic Power‑Flow via DDPM） ② 药物/抗菌肽生成（OmegAMP） ③ 目标导向EHR生成（TarDiff） ④ 符号化生成任务描述（Symbolic Representation） | 5 | 3、7、37、9、8 |
| 🔹 **联邦学习 / 隐私保护** | ① 客户端异构感知（CHASe、TACO） ② 联邦主动学习（CHASe） ③ 跨域/跨模型压缩（HMI） | 5 | 20、31、21、44、45 |
| 🔹 **模型压缩、硬件感知训练** | ① 面向 FPGA 的计算压缩（Coding for Computation） ② 可组合的 Tile‑Lang 程序模型（TileLang） ③ 层级知识管理实现多租户推理（HMI） | 3 | 18、34、21 |
| 🔹 **强化学习在系统/机器人/游戏中的应用** | ① 塑性优化基准（Plasticine） ② 协作任务卸载（CTO‑TP） ③ 自动驾驶规划（CaRL） ④ 机器人 Spot 的 sim2real（High‑Performance RL on Spot） | 5 | 24、30、53、54、55 |
| 🔹 **鲁棒性与对抗攻击** | ① 文本后门隐蔽性（AttrBkd） ② 随机参数剪枝攻击（RaPA） ③ VAE 对抗训练（SRL‑VAE） ④ Hessian 谱分析（Hessian Eigenvalue Spectral Density） | 4 | 13、66、4、39 |

上述方向在本日的 71 篇论文中交叉出现，形成了 **模型鲁棒/安全 ↔ 大模型**、**图结构学习 ↔ 隐私**、**时序/非平稳预测 ↔ 基础设施**等复合热点。

---

## 2. 代表性工作（按主题细分）

### 2.1 大模型与生成式 AI  

| 论文编号 | 核心贡献 | 方法要点 | 任务场景 / 实验 |
|----------|-----------|----------|-----------------|
| **61** “Training Large Language Models to Reason via EM Policy Gradient” | 首次将 **Expectation‑Maximization** 与 **off‑policy** 强化学习结合，用 **EM Policy Gradient** 优化 LLM 推理轨迹。 | 交替进行 (i) **轨迹采样**（多样化推理路径）与 (ii) **奖励驱动微调**；省去 PPO/GRPO 中的重要性权重与裁剪。 | 在 **GSM8K** 与 **MATH(HARD)** 两大数学推理基准上达到或略超 **GRPO**，展示更简洁且可伸缩的训练流程。 |
| **71** “RAGEN: Understanding Self‑Evolution in LLM Agents via Multi‑Turn RL” | 提出 **StarPO**（State‑Thinking‑Actions‑Reward Policy Optimization）框架，系统化 **多回合** LLM 交互式 RL 训练；发现并缓解 **Echo Trap** 现象。 | 轨迹级别的过滤、加入 **critic** 与梯度平滑；对 **初始状态多样性**、**交互粒度** 进行了系统实验。 | 四个合成环境（stylized）中展示 **StarPO‑S** 能显著提升收敛速度与成功率，尤其在跨架构（CNN→Transformer）迁移时表现突出。 |
| **52** “Replay to Remember: Retaining Domain Knowledge in Streaming Language Models” | 结合 **LoRA** 与 **极小 replay buffer**（仅数百样本）实现 **流式域适应**（医疗问答、遗传学、法律）。 | 评估指标包括 **困惑度（Perplexity）**、**语义相似度**、**GPT‑based 人类‑like 评估**；对比仅 LoRA、仅 replay、两者混合。 | 实验证明即便在极端资源受限（单机 GPU）情况下，**最小 replay** 能显著抑制灾难性遗忘并提升新域性能。 |
| **48** “Statistical Runtime Verification for LLMs via Robustness Estimation” | 将 **RoMA**（Robustness‑based **Monte‑Carlo** 统计验证）改造成 **黑盒** 在线监控工具，用于评估 LLM 对 **语义扰动** 的鲁棒性。 | 统计估计 **置信分布**，对比形式化验证（SMT）仅在 **1 %** 误差范围内；显著降低验证时间（小时→分钟）。 | 在 **语义、类别、正字** 三类扰动上验证了 RoMA 可实时监控 **GPT‑4**、**Claude** 等大模型的安全性。 |
| **58** “Avoiding Leakage Poisoning: Concept Interventions Under Distribution Shifts” | 发现现有 **概念模型（CM）** 在 **OOD** 条件下“泄漏”隐藏信息导致 **概念干预** 失效，提出 **MixCEM** 通过动态利用泄漏信息提升 **OOD** 与 **概念干预** 双重表现。 | 用 **混合概念嵌入** 与 **外部信息遮掩** 机制；在有/无完整概念注释两套任务上均实现显著准确率提升。 | 实验覆盖视觉分类与文本分类任务，证实 **MixCEM** 在 **In‑distribution** 与 **Out‑of‑distribution** 场景均优于最新基线。 |
| **19** “Towards Harnessing the Collaborative Power of Large and Small Models for Domain Tasks” | 立场性综述，系统阐释 **LLM + SM** 协同的潜在 **多目标**（数据、算力、隐私、领域适配）优势与挑战，提出 **协作策略**（如知识蒸馏、层级调度）供业界参考。 | 论述 **多目标基准**、**私有数据**、**跨域微调** 等关键技术点；呼吁业界围绕 **真实私有数据** 开展对标实验。 | 通过对比公开的 **GPT‑3**、**BERT‑small** 系列实验，展示了 **协作模型** 在 **领域微调** 与 **资源受限** 环境下的潜在收益。 |
| **42** “Effortless, Simulation‑Efficient Bayesian Inference using Tabular Foundation Models” | 将 **TabPFN**（预训练的表格自回归密度估计网络）直接用于 **Simulation‑Based Inference (SBI)**，提出 **NPE‑PFN**，实现 **训练‑free**、**极少模拟** 的后验估计。 | 通过 **先验‑数据拟合** 的方式，把 **TabPFN** 视为通用**条件密度估计器**；兼容 **超大上下文**（超出 2 K）并具备 **鲁棒性**。 | 在 **IEEE 14‑bus**、**两大科学逆问题** 以及 **公开 SBI 基准** 上，取得 **与最优方法相当** 的精度，同时模拟次数降低至 **1 %** 甚至更少。 |

> **科普小结**：这些工作共同体现了“**大模型不仅要更强，还要更安全、更高效**”。从 **新颖的训练算法**（EM Policy Gradient）到 **任务‑导向的安全监控**（RoMA），再到 **小模型与大模型的协同**，研究者们正逐步把 LLM 从“黑箱”转向“可控、可解释、可部署”。  

---

### 2.2 图神经网络、结构平衡与隐私  

| 论文编号 | 核心贡献 | 方法要点 | 任务场景 / 实验 |
|----------|-----------|----------|-----------------|
| **11** “HeRB: Heterophily‑Resolved Structure Balancer for Graph Neural Networks” | 首次从 **异质性 (heterophily)** 角度出发，提出 **两段式结构平衡**：① **异质性削弱增强**（削减跨类边、增进同类边），② **同质知识转移**（从**头节点**向**尾节点**传递）。 | 组合 **图增强** 与 **知识转移模块**；在 **2** 个同质、**6** 个异质基准上明显领先。 | 实验覆盖 **Cora**, **Cornell**, **Chameleon** 等常用 GNN 数据集。 |
| **10** “Signal Recovery from Random Dot‑Product Graphs Under Local Differential Privacy” | 在 **ε‑edge 本地差分隐私** 下，分析 **随机点积图（RDPG）** 的几何失真并给出 **近似极小极值** 的恢复算法。 | 将 **几何扭曲** 计入 **最大似然估计**，证明 **准极小极值** 与 **最小化极限误差** 同阶；支持 **拓扑持久图**（persistence diagrams）恢复。 | 在 **IEEE 14‑bus**、**30‑bus** 随机图实验中实现 **>95 %** 的节点位置恢复率。 |
| **51** “MSGCN: Multiplex Spatial Graph Convolution Network for Interlayer Link Weight Prediction” | 为 **多层网络（multiplex）** 中 **链接权重预测** 任务设计 **空间卷积** 与 **跨层嵌入** 的统一框架。 | 将 **空间卷积** 拓展至 **层间**，学习 **层间几何结构**；加入 **Kronecker‑product** 层提升表达力。 | 在 **伦敦交通网络**（多层换乘数据）上准确预测 **乘客流量**，误差比基线低 **≈12 %**。 |
| **40** “PTCL: Pseudo‑Label Temporal Curriculum Learning for Label‑Limited Dynamic Graph” | 解决 **仅有最终时间戳标签** 的 **动态图节点分类**，提出 **伪标签** + **时间课程学习**：越靠近终点的伪标签权重越大。 | **时间解耦** 架构分离 **时序特征学习** 与 **最终标签解码**；提供 **FLiD** 框架支持多模型、数据集。 | 在新建的 **CoOAG** 学术合作图数据上，显著超越 **动态图 GCN**、**Temporal GAT** 等基线。 |
| **38** “Decentralized Time Series Classification with ROCKET Features” | 引入 **全去中心化** 的 **Federated Learning** 方案 **DROCKS**，利用 **ROCKET** 特征在节点间顺序传递，避免单点服务器。 | 每个节点 **本地微调** 与 **特征筛选**，再将最优 kernel 传递至下一个节点；对 **UCR** 数据库实现 **>2 %** 的整体提升。 | 对比 **FedAvg**, **FedProx** 等传统 FL，DROCKS 在 **节点故障** 与 **恶意攻击** 场景下表现更稳健。 |
| **20** “CHASe: Client Heterogeneity‑Aware Data Selection for Effective Federated Active Learning” | 在 **联邦主动学习** 中首次显式考虑 **客户端数据分布异质性**，通过 **Epistemic Variation (EV)** 选取对决策边界
