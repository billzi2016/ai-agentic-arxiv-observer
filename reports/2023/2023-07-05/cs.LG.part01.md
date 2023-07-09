# 2023-07-05 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑07‑05 cs.LG 论文每日研究动态报告  

**文献总数**：61篇（第 1/1 部分）  
**报告原则**  
- 仅依据摘要内容阐述，不进行任何猜测或补充。  
- 专有名词、模型、数据集、方法名称均保留英文原词。  
- 结构分为 *热点方向*、*代表性工作*、*新颖方法* 与 *值得关注的趋势*，每一部分均给出详细解释，力求让非专业读者也能把握核心贡献。  

---

## 1. 热点方向概览  

| 方向 | 涉及论文数 | 关键关键词 |
|------|-----------|------------|
| **强化学习 & 元学习** | 9 | world model (RNN / Transformer / S4), exploration‑exploitation, Decision Transformer, Q‑learning stability, logistic‑likelihood Q‑learning, observation‑cost‑sensitive RL |
| **大模型的参数高效适配 & 迁移学习** | 6 | OpenDelta, RanPAC, RanPAC (continual learning with frozen random projection), Prompt‑Pooling‑TF, Delta‑tuning, parameter‑efficient fine‑tuning |
| **联邦学习 & 隐私‑感知学习** | 5 | VertiBench, Personalized FL (FedABML), FLuID (Invariant Dropout), Graph Structure Learning (robust GSL), Federated straggler mitigation |
| **自动机器学习 & 神经结构搜索** | 3 | Zero‑Shot NAS Survey, Dynamical‑Isometry‑based Fair NAS, Neural Architecture Search (NAS) “fairness” |
| **可解释性、鲁棒性与安全** | 7 | DARE (domain‑adaptive explanation robustness), GIT (gradient‑invariance detector), ChiENN (chirality‑aware GNN), Robust GSL, Ranking with Abstention, LLM jailbreak analysis, Explainable AML therapy model |
| **时序 / 多模态预测** | 7 | Multivariate Time‑Series Classification (FCN/LSTM/RAE), STS‑CCL (traffic forecasting), TransformerG2G (temporal graph embedding), Multimodal Demand Forecasting, Sumformer (universal approximation), Adaptive Token Length for ViT, Dynamic Feature‑based DRL for flow control |
| **理论学习率、统计学习 & 泛化** | 4 | Universal Rates for Multiclass Learning, Linear Regression on Manifolds, Relative Flatness‑Aware Minimization (FAM), Performance Scaling via Optimal Transport |
| **医疗 / 电子健康记录 (EHR) 基础模型** | 3 | EHRSHOT benchmark & CLMBR‑T‑base, Evaluation under uncertain ground truth (dermatology), Explainable AML therapy decision support |
| **系统建模与生成模型** | 4 | Generative models for storage‑system performance, Wasserstein Auto‑Encoder for merge trees, Generative AI for floor‑plan design, Conditional KLE regression for high‑dimensional surrogate modeling |
| **其他新颖方向** | 6 | Ranking with Abstention, Additive Decoders for latent identification, Deep Contract Design (DeLU), Hub‑model for RNNs, In‑Context Learning for attention regression, Scaling‑laws critique |

> **总体趋势**：2023‑07‑05 的 cs.LG 论文集中体现了两大宏观动向：① **把深度学习推向更可靠、更可解释的工业化阶段**（大量工作关注鲁棒解释、噪声图结构学习、医学评价的不确定性以及 LLM 安全）；② **在大模型时代探索“少调参、少算力、少数据”**的高效适配途径（Zero‑Shot NAS、参数高效微调库 OpenDelta、无需记忆的随机投影 CL‑CL、Few‑Shot EHR 基础模型），并在此基础上展开 **联邦/垂直联邦学习、持续学习** 等分布式/隐私场景的系统设计。  

---

## 2. 代表性工作（按方向细分）

### 2.1 强化学习与元学习  
| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验与应用 |
|------|----------|----------|----------|-----------|
| **[1]** | *Dynamic Feature‑based Deep Reinforcement Learning for Flow Control of Circular Cylinder with Sparse Surface Pressure Sensing* | 首次在 **稀疏壁压** 传感下通过 **Dynamic‑Feature DRL (DF‑DRL)** 实现闭环涡流控制，实现显著减阻。| 将原始传感信号升维为 **预测未来流场的动态特征**，无需显式流体模型；在 **Re=100‑1000** 区间均取得 25%‑46% 的阻力降低。| 目标为航空/风洞实验的 **实时主动流控**，验证了在更高 Reynolds 数下的鲁棒性。 |
| **[7]** | *Facing Off World Model Backbones: RNNs, Transformers, and S4* | 系统比较三类 **世界模型**（RNN、Transformer、S4）在 **长期记忆** 与 **计算效率** 上的差异，提出 **S4WM**。| 将 **Structured State Space (S4)** 融入 **latent imagination**，实现并行可微分的状态空间模型；在四套专门设计的记忆测试环境中表现最佳。| 为 **Dreamer** 等模型‑基 RL 系统提供更强的长程预测能力。 |
| **[28]** | *First‑Explore, then Exploit: Meta‑Learning to Solve Hard Exploration‑Exploitation Trade‑Offs* | 发现现有 **累计奖励元RL** 在 “**牺牲早期奖励以获得更佳后期回报**” 场景下会卡在局部最优，提出 **First‑Explore** 双策略框架。| 学习 **纯探索策略** 与 **纯利用策略** 两套网络，分别在不同阶段激活，实现 **显式的探索‑利用分离**。| 在 Atari 与自定义环境中显著超越传统 **Meta‑RL** 基线。 |
| **[43]** | *Elastic Decision Transformer* | 提出 **Elastic DT (EDT)**，通过 **动态历史长度** 在测试时实现 **轨迹拼接**（trajectory stitching），弥补原 DT 对不连续轨迹的弱点。| 依据当前轨迹的质量自动 **伸缩回溯长度**，实现 **长短记忆自适应**；在 **D4RL** 轨迹任务和 Atari 上接近 Q‑Learning 性能。| 将 **决策转换器** 向 **更强的连续控制** 推进。 |
| **[34]** | *LLQL: Logistic Likelihood Q‑Learning for Reinforcement Learning* | 通过对 **Bellman 误差分布** 进行 **Logistic** 拟合，引入 **LLoss** 替代传统的 **MSELoss**。| 用 **Kolmogorov‑Smirnov** 检验验证 **Logistic** 假设；在线上 / 离线 RL 基线中均提升表现。| 为 **RL 损失函数设计** 提供了 **分布视角** 的新思路。 |
| **[53]** | *Dynamic Observation Policies in Observation Cost‑Sensitive Reinforcement Learning* | 将 **观测成本** 纳入 RL 框架，提出 **Deep Dynamic Multi‑Step Observationless Agent (DMSOA)**。| 通过 **多步跳跃** 与 **观测决策网络** 同时学习，实现 **少观测高效控制**。| 在 OpenAI Gym 与 Atari Pong 中证明较少观测仍能保持或提升回报。 |
| **[56]** | *Stability of Q‑Learning Through Design and Optimism* | 两项新理论：① 在 **线性函数逼近** 下通过 **乐观 Gibbs 策略** 保证 **投影 Bellman 方程** 有解；② 提出 **Zap Zero** 近似 **Newton‑Raphson** 流的无矩阵求逆算法。| 兼容 **非线性逼近**；提供 **收敛性与稳定性** 的严格证明框架。| 为 **大规模 Q‑Learning** 设计更稳健的实现提供理论支撑。 |

**整体解读**：过去一年，RL 社区逐渐从“单一策略、单一模型”向 “多模型比较 + 结构化记忆 + 成本感知” 迁移。**世界模型**的 **S4** 替代 **RNN/Transformer**，**Exploration‑first** 框架与 **Elastic DT** 都在解决 **长期依赖、观测稀缺、轨迹拼接** 等实际难题。与此同时，对 **Bellman误差分布** 的深入研究显露出 **损失函数层面的改进空间**（LLQL），而 **稳定性理论**（Zap Zero）则为把 RL 推向更可靠的工业部署奠定基础。

---

### 2.2 大模型的高效适配与持续学习  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 评测/应用 |
|------|----------|----------|----------|-----------|
| **[24]** | *RanPAC: Random Projections and Pre‑trained Models for Continual Learning* | 首次利用 **冻结随机投影层** 与 **类原型累计** 实现 **预训练模型的无记忆 CL**。| 随机投影提升特征 **线性可分性**；对类原型进行 **去相关化** 降低分布差距。| 在七个 **类增量** 基准上相较于已有方法错误率下降 **20‑62%**，且 **无 rehearsal**。 |
| **[60]** | *OpenDelta: A Plug‑and‑play Library for Parameter‑efficient Adaptation of Pre‑trained Models* | 开源 **插件化** 框架，统一实现多种 **delta‑tuning**（Adapter、LoRA、Prefix 等），无需修改 PTM 源码。| **模块化、可扩展**，支持新出现的 PTM；降低 **调参/存储** 成本。| 已兼容 **BERT, GPT‑2, ViT** 等主流模型，提供实验基准。 |
| **[38]** | *Exploring Continual Learning for Code Generation Models* | 建立 **CodeTask‑CL** 基准，覆盖 **生成、翻译、摘要、精炼** 四类编程任务。提出 **Prompt Pooling‑with‑Teacher‑Forcing (PP‑TF)** 对抗 **Prompt Pooling** 失效的分布漂移。| 通过 **教师强制** 稳定 prompt 选择；显著提升 **21.54%** 的增量学习表现。| 为 **大语言模型在代码领域的 CL** 设立统一评估平台。 |
| **[30]** | *Improving Address Matching using Siamese Transformer Networks* | 用 **双塔 Siamese Transformer** + **跨塔 Cross‑Encoder** 解决 **葡萄牙地址匹配** 的高精准检索。| 在 **GPU** 上推理速度是传统 **BM25** 的 **4.5×**，准确率 **>95%**（门口级）。| 为 **物流/邮政** 行业提供实用的 **高效匹配系统**。 |
| **[11]** | *Make A Long Image Short: Adaptive Token Length for Vision Transformers* | 提出 **Token‑Length Assigner (TLA)**，在 **测试时自适应决定 ViT 输入的 token 数目**。| 训练 **Resizable‑ViT** 能接受可变 token 长度；TLA 通过 **最小足够 token** 标签进行轻量预测。| 在图像分类与动作识别上显著降低计算量，保持精度。 |
| **[31]** | *Sumformer: Universal Approximation for Efficient Transformers* | 从 **函数逼近理论** 出发证明 **Sumformer** 能 **普遍近似** 任意 **等变序列到序列** 函数；提供 **Linformer、Performer** 的 **通用逼近证明**。| 只需 **一次注意力层** 即可实现 **普遍近似**；理论上解释 **线性‑复杂度 Transformer** 的表达力。| 为 **长序列建模** 的高效 Transformer 设计提供理论支撑。 |

**整体解读**：在 **大型预训练模型** 逐渐成为基础设施的背景下，**参数高效微调（delta‑tuning）** 与 **无记忆持续学习** 正在快速成熟。**RanPAC** 与 **OpenDelta** 示范了 **“冻结+轻量投影/适配层”** 的组合可以在 **保持原模型表现** 的前提下显著降低 **灾难性遗忘** 与 **调参成本**。与此同时，**自适应 token 长度** 与 **Sumformer** 则从 **计算资源** 角度进一步压缩 **Transformer** 的推理开销，为 **边缘部署** 奠定基础。

---

### 2.3 联邦学习、隐私与噪声图结构  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|----------|-----------|
| **[6]** | *VertiBench: Advancing Feature Distribution Diversity in Vertical Federated Learning Benchmarks* | 挖掘 **特征重要性** 与 **特征相关性** 两大因素，提出 **评估指标** 与 **真实 VFL 数据集 (图‑图)**。| 新的 **特征划分方式** 与 **真实图像‑图像 VFL** 数据填补 **VFL 基准缺口**。| 对 **SOTA VFL 算法** 进行系统评估，展示不同特征分布对性能的影响。 |
| **[21]** | *Personalized Federated Learning via Amortized Bayesian Meta‑Learning* | 引入 **FedABML**：在 **层次变分推断** 框架下学习 **全局先验**，并通过少量本地更新生成 **客户端特定后验**。| 理论提供 **平均泛化误差上界**；在异构数据上表现优于多种基线。| 在 ** FEMNIST、Shakespeare** 等联邦数据集上验证。 |
| **[14]** | *Robust Graph Structure Learning with the Alignment
