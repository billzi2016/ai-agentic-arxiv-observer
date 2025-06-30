# 2025-06-26 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑26 cs.LG 每日研究动态报告  

本文基于当天 arXiv（cs.LG）共 **73** 篇论文的标题与摘要，按照技术主题进行归类、提炼核心贡献，并在每个热点方向中先概括共性，再逐篇阐述差异与亮点。文中所有模型、数据集、方法名称均保留英文原文，不作改写；对非专业读者的解释尽量口语化、配以案例，以帮助快速把握研究脉络。  

---

## Ⅰ. 热点方向一：**可靠性、推断与不确定性估计**  

### 1. 共性趋势  
- **目标**：在预测模型输出时提供可验证的置信度（coverage、误差界限），或在生成模型中保持高保真度的同时降低计算成本。  
- **技术路线**：  
  - **在线或多模型 **conformal prediction**（[1]）**：利用图结构的反馈及时剔除无效模型、压缩预测集。  
  - **Sharpness‑aware 0‑order 优化**（[8]）**：在不使用梯度的前提下，先进行全局“锐化”再细粒度搜索，实现前向‑only 微调。  
  - **线性注意力的 **norm × direction** 重新设计（[25]）**：恢复 query norm 对注意力分布“尖锐度”的调节功能，提升线性注意力在视觉任务上的精度并极大降低显存。  
  - **Normalizing Flow 蒸馏**（[9]）**：通过在中间层直接传递知识，使学生流模型在保持显式密度估计优势的同时显著提采样质量。  
  - **风险厌恶的总奖励 RL**（[58]）**：在无折扣的无限时域 MDP 中，引入 **Entropic Risk Measure (ERM)** 与 **Entropic Value‑at‑Risk (EVaR)**，并证明 Q‑learning 可以收敛到全局最优。  

### 2. 单篇深度解读  

| 编号 | 论文 | 关键贡献 | 方法要点 | 实验/数据 | 结果亮点 |
|------|------|----------|----------|-----------|----------|
| **1** | *Multi‑model Online Conformal Prediction with Graph‑Structured Feedback* | **在线多模型 conformal**：在每个时间步依据 **bipartite graph** 反馈挑选子模型，兼顾计算效率与预测集大小；理论证明 **valid coverage** 与 **sub‑linear regret**。 | 1) 将候选模型视为图左侧节点，数据点视为右侧节点；2) 收集 **prediction‑set size** 与 **模型 loss** 作为边权；3) 动态子集 → 选模型 → 预测集。 | 合成数据 + 两个真实数据集（未指明）。 | 相比现有多模型在线方法，预测集平均尺寸 ↓ ≈ 20%，计算复杂度亦下降。 |
| **8** | *SharpZO: Hybrid Sharpness‑Aware Vision Language Model Prompt Tuning via Forward‑Only Passes* | **两阶段前向‑only 微调**：先用 **Sharpness‑aware Evolutionary Strategy (ES)** 探索并平滑 loss landscape，随后使用稀疏 ZO 细化；全程不需梯度。 | - Sharpness‑aware ES 为 **global warm‑up**；- 稀疏 ZO 通过 **Gaussian‑smoothed** 估计梯度；- 只依赖 **前向传播**。 | CLIP 系列模型在 **7%** 平均提升（对比最新 forward‑only 基线）。 | 兼顾 **收敛速度** 与 **最终精度**，适用于边缘/内存受限设备。 |
| **9** | *Distilling Normalizing Flows* | **显式密度模型蒸馏**：在 Normalizing Flow 中利用 **层间特征映射** 进行知识转移，使学生模型 **体积更小、采样更快**。 | - 通过 **KL** 对齐学生‑老师在 **中间层** 的分布；- 兼顾 **density estimation** 与 **sampling**；- 采用 **Compositional Normalizing Flow** 结构。 | 多个公开数据集（未列明）进行密度估计与采样质量对比。 | 学生模型参数 ↓ ≈ 75%， **log‑likelihood** 与 **FID** 均优于未蒸馏的同等规模模型。 |
| **25** | *Norm×Direction: Restoring the Missing Query Norm in Vision Linear Attention* | 解决 **Linear Attention** 失去 query norm 导致的分布平坦化问题；提出 **ND 分解**： `q = ‖q‖·direction(q)`，分别处理 norm 与方向。 | - **norm‑aware kernel** 注入 query norm；- **cosine‑based similarity** 保证非负且保留细粒度信息。 | ImageNet‑1K（Top‑1 ↑ 7.5%）、ADE20K（mIoU ↑ 4.7%）以及 Long‑Range Arena。 | 记忆占用 ↓ 92.3%（70K token 超长序列），在 **视觉+语言** 多模态任务上同样领先。 |
| **58** | *Risk‑Averse Total‑Reward Reinforcement Learning* | 为 **无限时域、无折扣** 的总奖励 MDP 引入 **风险厌恶** 目标，提出 **Q‑learning** 变体并给出 **收敛证明**。 | - 使用 **ERM** 与 **EVaR** 的 **dynamic consistency** 与 **elicitability**；- 设计 **penalized Bellman operator** 以保持单调性。 | 多个 **表格**（tabular）MDP 实验显示 100% 收敛到风险‑averse 最优值，收敛速度快于基准模型。 | 首次把 **风险度量** 与 **Q‑learning** 在总奖励设定下系统化。 |

---

## Ⅱ. 热点方向二：**强化学习（RL）新范式 & 安全**  

### 1. 统一视角  
- **离线 RL 与平均奖励**（[2]）提供 **单策略** 的样本复杂度分析，解决 **分布偏移** 与 **非均匀覆盖** 的难题。  
- **层次长程规划**（[14]）通过 **Frontier Experience Replay (FER)** 区分不可达子目标，提升 **子目标可靠性**。  
- **技能发现**（[15]）引入 **regret‑aware** 生成器，使探索集中在当前 policy 仍弱的技能上。  
- **数据选择 & 冗余评估**（[13]）将 **ε‑sample cover** 引入 **RL**，使用轻量 RL 代理学习数据抽样策略。  
- **UAV 对抗安全**（[23],[24]）分别利用 **meta‑policy 切换** 与 **curriculum‑guided antifragile** 训练，提升在 **观测空间攻击** 下的鲁棒性。  
- **风险‑厌恶总奖励**（[58]）补足了 **无折扣** 场景中对 **风险** 的考虑。  

### 2. 细分论文概览  

| 编号 | 论文 | 研究任务 | 创新点 | 实验/数据 | 关键结果 |
|------|------|----------|--------|-----------|----------|
| **2** | *Optimal Single‑Policy Sample Complexity and Transient Coverage for Average‑Reward Offline RL* | **离线平均奖励 MDP** | 1) 引入 **bias span** 与 **policy hitting radius** 两个仅关于目标策略的复杂度度量；2) **量化剪裁 (quantile clipping)** 结合 **悲观折扣价值迭代**；3) **不需要先验参数**。 | 合成 &真实 MDP（未细列） | 首个 **单策略** 样本复杂度上界，**下界** 与之匹配；在弱连通 MDP 上显著优于前沿方法。 |
| **13** | *RL‑Selector: Reinforcement Learning‑Guided Data Selection via Redundancy Assessment* | **数据子集选择** 以降低训练成本 | - 定义 **ε‑sample cover** 捕获样本冗余；- 将 **select‑policy** 训练为轻量 RL 代理，奖励基于 **cover** 动态变化。 | CIFAR‑10/100、ImageNet 子集等主流视觉基准 | 在相同模型下，训练时间 ↓ ≈ 30% 且 **精度提升** 0.5‑1%。 |
| **14** | *Strict Subgoal Execution: Reliable Long‑Horizon Planning in Hierarchical RL* | **长程目标条件任务** | - **FER** 自动识别 **不可达子目标**；- **Decoupled exploration** 与 **path refinement** 调整边权；- 图‑based 高层规划。 | 多任务长程基准（Maze, Key‑Door, Ant‑Maze） | 成功率提升 **10‑25%**，高层决策次数显著下降。 |
| **15** | *Efficient Skill Discovery via Regret‑Aware Optimization* | **无监督技能发现** | - 将 **技能生成** 与 **policy 学习** 看作 **min‑max** 对抗；- 使用 **regret** 评估技能强度并指引生成器；- **上可升级的生成器族** 防止退化。 | DeepMind Control Suite 高维环境 | 在高维任务中 **样本效率 ↑ 15%**，技能多样性（mutual information）提升。 |
| **23** | *Meta Policy Switching for Secure UAV Deconfliction in Adversarial Airspace* | **UAV 对抗 RL** | - 基于 **discounted Thompson sampling (DTS)** 把 **多政策** 选择建模为 **MAB**；- 预训练一组 **鲁棒策略**（不同扰动强度），在线通过 DTS 选取最合适的。 | 3D 障碍环境，PGD 与 GPS‑spoof 攻击 | 与单一鲁棒策略比较，冲突率 ↓ ≈ 30%，轨迹效率 ↑ ≈ 20%。 |
| **24** | *Curriculum‑Guided Antifragile Reinforcement Learning for Secure UAV Deconfliction under Observation‑Space Attacks* | **UAV 对抗 RL**（观测空间攻击） | - **模拟攻击者** 逐步加大扰动强度形成 **curriculum**；- 用 **Wasserstein 距离** 对 **critic** 进行 **专家‑guided 对齐**，保持价值函数不出现单调衰减。 | 同上（PGD、GPS‑spoof） | 在 5 %–30 % 攻击强度范围内累计奖励提升 **15%**，冲突事件下降 **30%+**。 |
| **58** | *Risk‑Averse Total‑Reward Reinforcement Learning* | **总奖励（无限）风险厌恶** | - **ERM/EVaR** 的 **动态一致性** 与 **可引导性** 使得 **Q‑learning** 可收敛；- 提供 **收敛证明** 与 **数值实验**。 | 若干 **表格 MDP** | 与风险中性基准相比，策略更保守且在高风险情形下表现更稳健。 |

### 3. 趋势解读  
- **安全/抗攻击** 成为 RL 的新标准：从 **meta‑policy 切换** 到 **curriculum‑driven antifragility**，作者们正尝试让策略在 **未知扰动** 下自适应甚至“反脆弱”。  
- **层次化与图‑based 规划**（SSE、FER）继续解决 **稀疏奖励、长距离子目标** 的根本瓶颈。  
- **离线 RL** 理论从 **折扣
