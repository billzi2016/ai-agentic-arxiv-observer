# 2025-02-02 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑02   cs.LG 每日研究动态报告**  
（共 58 篇论文）  

---

## Ⅰ 当日研究热点概览  

1. **离线强化学习与安全对齐**——从离线 RL 数据不匹配到 RLHF 采样效率、从梯度冲突到安全深度，形成了从 **“离线数据质量” → “训练优化” → “安全可靠”** 的完整链条。  
2. **大语言模型（LLM）对齐与评估**——把对齐视作 **分布散度估计**、提出 **长度偏差消除**、**安全深度的马尔可夫链分析**，并通过 **无超参数的偏好优化** 与 **新颖的安全度量** 推进实际可部署的对齐技术。  
3. **物理信息神经网络（PINN）与科学机器学习**——从 **二阶优化** 解决梯度冲突，到 **迁移学习（Full‑Finetune / LoRA）** 再到 **传播失败的结构剖析** 与 **低秩元学习**，展现了对 **高维 PDE/波场** 求解的系统性进展。  
4. **图神经网络与图表征学习**——出现 **量化图表征（QGR）** 与 **多模态图基础模型**、**自监督图 SSL 的非对比学习**、**大规模 GNN 批处理性能剖析** 以及 **脑网络 OOD** 等多维度创新。  
5. **联邦学习与分布式资源调度**——提出 **鲁棒概率变分推断（FedGVI）**、**信息重构的 FedRIR**、**异构策略蒸馏（FedHPD）** 与 **自适应任务分配（ATA）**，解决了 **隐私、异构性、计算成本** 三大痛点。  
6. **生成模型与高效推理**——从 **时间序列基础模型 Sundial**、**Fast Direct 的黑盒引导**、**无损压缩 Huff‑LLM** 到 **特征定位的理论统一**，体现了 **生成质量、可控性与硬件友好性** 的同步提升。  
7. **可解释性、隐私与安全**——包括 **概念层次的 DRL 可解释性**、**视觉分类器逆向攻击隐私分析**、**早退出网络的专家聚合（BEEM）** 与 **音频 jailbreak**，对 **模型透明度** 与 **攻击防御** 提供了新视角。  
8. **行业应用突破**——在 **抗体活性预测**、**网页流量因果预测**、**旅行需求神经符号化**、**EEG‑AD 基金会模型 LEAD**、**电路设计图学习 DeepGate4** 等实际任务上，展示了 **大模型+领域知识** 的强大协同效应。

下面按主题展开，分别列出每篇论文的核心贡献、方法要点、实验场景以及与同方向其他工作之间的共同点与差异。

---

## Ⅱ 主题细分与代表性工作  

### 2.1 离线强化学习（Offline RL）与安全对齐  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 与同类工作的关系 |
|---|------|----------|----------|-----------|-------------------|
| **1** | *Enhancing Offline RL with Curriculum Learning‑Based Trajectory Valuation* | 解决 **源‑目标域不匹配**（大量随机/子最优轨迹 + 少量高质量轨迹） 的离线 RL 数据混合问题。 | ① **Transition Scoring (TS)**：基于与目标域相似度为每条转移打分。<br>② **Curriculum Learning‑Based Trajectory Valuation (CLTV)**：利用 TS 构造课程学习，优先学习高质量轨迹。 | 在 **MuJoCo** 多种任务上与多种离线 RL 算法组合进行实验，理论分析证实提升 **性能 & 可迁移性**。 | 与传统离线 RL 只依赖 **行为策略约束** 不同，强调 **数据质量评估** 与 **课程安排**。 |
| **8** | *Avoiding exp(Rₘₐₓ) scaling in RLHF through Preference‑based Exploration* | 为 **在线 RLHF** 给出 **多项式级** 的样本复杂度上界，突破以前的 **指数依赖**（exp(Rₘₐₓ)）瓶颈。 | 提出 **Self‑Exploring Preference‑Incentive Online Preference Optimization (SE‑POPO)**，利用主动探索与偏好激励，理论上主导现有探索算法的样本复杂度。 | 在两大 RLHF 应用场景与公开基准上验证显著的 **样本效率提升**。 | 与传统 **被动** 或 **固定** 探索方案不同，首次在 **RLHF** 中实现 **多项式复杂度**。 |
| **28** | *Fisher‑Guided Selective Forgetting: Mitigating The Primacy Bias in Deep RL* | 系统化剖析 **Primacy Bias（早期经验过度记忆）**，并基于 **Fisher 信息矩阵（FIM）** 提出 **Selective Forgetting**。 | ① 用 **FIM Trace** 捕捉记忆阶段与重新组织阶段；② **FGSF** 通过几何信息修改权重，抑制早期经验的主导效应。 | 在 **DeepMind Control Suite** 多任务上对比基线，表现出更快收敛与更高最终回报。 | 与 **经验回放**、**噪声注入** 等简单缓解手段相比，提供了 **可解释的 FIM 驱动** 方案。 |
| **38** | *Dual Alignment Maximin Optimization for Offline Model‑based RL* | 将 **模型‑环境不一致** 与 **策略不一致** 统一为 **双重对齐的极小极大** 优化框架 **DAMO**。 | 内层 **双保守价值估计** 确保 OOD 状态/动作安全；外层 **最大化** 保证策略改进与价值估计一致。 | 在多个离线模型‑基 RL 基准任务上实现 **竞争性** 表现。 | 与仅改进 **模型精度** 或 **离线策略评估** 的工作不同，聚焦 **策略‑模型对齐**。 |
| **2** | *Gradient Alignment in Physics‑informed Neural Networks: A Second‑Order Optimization Perspective* | 从 **二阶优化** 视角解释 **多任务损失冲突**（尤其在 PINN 中），并证明 **SOAP**（准‑Newton） 能自然实现 **梯度对齐**。 | ① 提出 **梯度对齐得分**（多梯度余弦相似度的推广）；② 通过 **SOAP** 近似 Hessian 预条件，实现 **10×** 以上精度提升。 | 在 10 大 PDE 基准（包括 **Re=10⁴** 的湍流）上获得 **SOTA**。 | 为后续 **PINN 优化**（如 **Propagation Failure**）提供了理论工具。 |

**共同趋势**：  
- **数据质量评估**（TS/CLTV）与 **课程学习** 正在成为离线 RL 的关键突破口。  
- **安全/稳健** 通过 **梯度对齐**、**FIM**、**双向对齐** 等二阶或几何信息来缓解 **早期偏差** 与 **模型偏差**。  
- **样本效率** 成为 RLHF 研究热点，**SE‑POPO** 通过主动探索从指数到多项式的跃迁，为大模型对齐提供了可扩展的算法框架。

---

### 2.2 大语言模型（LLM）对齐、安全与评估  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/评估 | 与同类工作的区别 |
|---|------|----------|----------|-----------|-------------------|
| **7** | *LLM Safety Alignment is Divergence Estimation in Disguise* | 将 **RLHF 与变体** 统一为 **分布散度估计**（对齐分布 vs 未对齐分布）。 | 提出 **KLDO**（基于 KL 散度的对齐），并用 **合规‑拒绝数据集** 替代普通偏好数据以获得更强的安全分离。 | 通过 **潜在空间距离** 度量展示对齐后安全/有害 Prompt 的显著分离。 | 与仅使用 **奖励模型** 的传统 RLHF 不同，强调 **散度的显式估计** 与 **度量可解释性**。 |
| **9** | *Safety Alignment Depth in LLMs: A Markov Chain Perspective* | 理论证明 **对齐深度**（即对齐的 token 数）与 **安全性** 的关系，给出 **最优对齐深度** 的界。 | 基于 **自回归模型 ≈ 马尔可夫链** 的等价性，引入 **置换数据增强** 缩紧深度上界。 | 实验展示 **更宽的 ensemble** 能在浅层对齐时补偿安全性缺失。 | 将 **对齐深度** 形式化为 **Markov 链的混合时间**，首次提供 **可量化的理论指引**。 |
| **12** | *Reformulation is All You Need: Addressing Malicious Text Features in DNNs* | 通过 **文本重构（Reformulation）** 消除对抗和后门攻击中 **隐藏特征** 的权重放大效应。 | 采用 **样本层防御**，保持语义不变的同时去除潜在恶意特征；框架统一 **对抗** 与 **后门** 防御。 | 在多种攻击场景下显著超越现有样本导向防御基线。 | 相比 **模型层防御**（如梯度正则），更轻量、对 **新攻击** 更具自适应性。 |
| **19** | *Meta‑Prompt Optimization for LLM‑Based Sequential Decision Making* | 自动化 **元提示**（task description + instructions）在 **LLM‑agent** 中的优化，解决 **非平稳奖励** 带来的难题。 | 基于 **Adversarial Bandit** 思想提出 **EXPO**（指数加权）和 **EXPO‑ES**（额外优化示例）两套算法。 | 在 **贝叶斯优化**、**多臂老虎机** 等序列决策任务上显著提升表现。 | 首次将 **元提示** 的 **在线自适应搜索** 与 **非平稳奖励** 结合。 |
| **32** | *Disentangling Length Bias In Preference Learning Via Response‑Conditioned Modeling* | 通过 **响应‑条件化（Rc‑BT）** 分离 **语义偏好** 与 **长度要求**，显式缓解 RLHF 中的 **长度偏差**。 | 引入 **Rc‑BT**、**Rc‑RM** 与 **Rc‑DPO** 三套算法，使用 **增强数据集** 训练。 | 在多模型、多数据集上展示对 **长度指令** 的显著遵守以及 **偏好评分** 的提升。 | 与传统 **奖励模型** 未区分长度因素不同，提出 **双模型分支** 的系统化解决方案。 |
| **44** | *SimPER: A Minimalist Approach to Preference Alignment without Hyperparameters* | **零超参数** 的偏好优化方法，仅通过 **逆困惑度（Inverse Perplexity）** 目标实现对齐。 | 无需 **参考模型**、无额外超参数，极大降低调参成本。 | 在 **MT‑Bench**、**AlpacaEval 2**、10 大公开 LLM 领跑基准上均优于 SOTA。 | 与多阶段的 **RLHF、DPO** 等方法相比，提供了 **极简且高效** 的实现路径。 |
| **47** | *Blink of an eye: a simple theory for feature localization in generative models* | 给出 **生成模型关键特征** 出现的 **临界窗口（critical window）** 的统一理论，适用于 **自回归** 与 **扩散** 两类模型。 | 基于 **随机定位采样（stochastic localization）**，不依赖分布假设，提供更紧的数学界。 | 实证表明 **LLM** 在数学/推理基准上 **critical window** 与错误出现高度吻合。 | 将 **all‑or‑nothing** 现象引入生成模型解释，填补了 **diffusion** 与 **autoregressive** 之间的理论空白。 |
| **48** | *Huff‑LLM: End‑to‑End Lossless Compression for Efficient LLM Inference* | 首个 **全链路无损压缩** 框架，使 LLM 权重在 **云‑盘‑内存‑芯片** 全程压缩。 | 通过 **自适应熵编码** 与 **流式解压**，实现 **显存/磁盘** 大幅节约并提升推理 **延迟/能耗**。 | 在多种规模 LLM（7B‑70B）上展示 **1.5‑2
