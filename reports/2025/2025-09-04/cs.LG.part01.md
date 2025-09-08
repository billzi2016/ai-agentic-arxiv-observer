# 2025-09-04 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑04 cs.LG 每日研究动态报告  

## Ⅰ 总体概览  
本日（2025‑09‑04）在 **机器学习（cs.LG）** 版块共收录 **70 篇** 论文，围绕 **六大热点方向** 形成了显著的研究聚集：  

| 热点方向 | 主要论文数量 | 关键技术关键词 |
|---|---|---|
| 稀疏奖励强化学习 & 结构化奖励学习 | 4（[1],[7],[29],[70]） | **Policy‑Aware Matrix Completion (PAMC)**、**Mean‑Field Games (MFG)**、**RL’s Razor**、**Wavelet Fourier Diffuser** |
| 时序预测、时间序列基金会模型 & 隐私风险 | 9（[2],[9],[21],[24],[45],[54],[55],[58],[70]） | **MillGNN**、**ADAPT‑Z**、**ZooCast**、**ChronoGraph**、**Split Conformal Prediction**、**DP‑SCO** |
| 联邦学习、差分隐私与数据异构 | 7（[15],[27],[30],[58],[62],[63],[66]） | **FedQuad**、**Layer‑wise Gaussian Mechanism**、**Interactive DP Trade‑off**、**VGM²**、**Graph‑RL‑based Pruning** |
| 大语言模型（LLM）后训练、推理加速与可解释性 | 8（[23],[36],[38],[40],[43],[69],[70],[19]） | **Set Block Decoding**、**PagedEviction**、**IPA**、**Hybrid Post‑Training (HPT)**、**Delta Activations**、**MEUV**、**Robust Filter Attention** |
| 多模态感知、无线/通信环境感知 | 3（[3],[6],[20]） | **LiDAR‑driven RF surface classification**、**Vehicle‑to‑Infrastructure collaboration via MLLM**、**Speech‑to‑Bioacoustic transfer** |
| 公平性、可解释性与安全/可信AI | 5（[14],[17],[31],[44],[46]） | **临床经验对齐**、**社会负担视角的算法回溯**、**无公平午餐**、**认知‑忠实决策模型**、**Q‑SafeML** |
| 其 他（蛋白质拓扑学习、合成数据、医疗诊断等） | 6（[11],[28],[10],[41],[52],[57]） | **Topotein**、**Synthetic HF data**、**PEP‑MLP for CHD**、**Echo‑State‑Networks as SSM**、**Quantum‑enhanced MTL**、**灵活的动物学习规则推断** |

下面按热点方向展开 **共性分析 → 单篇亮点**，并在 **新颖方法**、**值得关注的趋势** 两个维度进行深入阐述，力求让非专业读者也能把握每项技术的核心贡献与可能的产业影响。

---

## Ⅱ 热点方向详述  

### 1️⃣ 稀疏奖励强化学习 & 结构化奖励学习  
**共性**：稀疏奖励（reward‑sparse）导致的样本复杂度难题依然是 RL 中的瓶颈。四篇论文分别从 **结构化奖励矩阵**、**平均场游戏 (Mean‑Field Games) 的逆向强化学习**、**RL 与监督微调的遗忘差异**、以及 **在频域加入扩散过程的离线 RL** 四个角度提供了解决思路。  

| 论文 | 核心贡献 | 方法特点 | 实验场景 |
|---|---|---|---|
| **[1] What Fundamental Structure in Reward Functions Enables Efficient Sparse‑Reward Learning?** | 首次提出 **Policy‑Aware Matrix Completion (PAMC)**，将奖励函数矩阵视为 **低秩+稀疏** 结构，并利用 **MNAR（Missing Not At Random）** 的策略偏采样进行恢复。提供 **访视加权的误差→后悔界** 以及 **逆倾向权重** 的理论保证。 | - 低秩+稀疏分解 <br> - 逆倾向加权 (IPS) <br> - 置信区间用于安全回退 | Atari‑26、DM‑Control、MetaWorld MT50、D4RL 离线 RL、偏好学习基准。显著优于 DrQ‑v2、DreamerV3、Agent57、T‑REX/D‑REX、PrefPPO。 |
| **[7] Meta‑Inverse Reinforcement Learning for Mean Field Games via Probabilistic Context Variables** | 在 **Mean‑Field Games** 框架下提出 **深度潜变量 MFG** 与对应的 IRL 方法，能够从 **异构、多任务演示** 中自动学习奖励，而无需预先指定上下文变量。 | - 任务上下文用 **概率潜变量** 捕获 <br> - 端到端的 **奖励推断** <br> - 同时适用于 **模拟场景** 与 **真实出租车定价** | 模拟 MFG 场景 + 实际城市出租车定价实验，超越现有 MFG‑IRL 基准。 |
| **[29] RL’s Razor: Why Online Reinforcement Learning Forgets Less** | 发现 **在线 RL** 在解决新任务时倾向于 **KL‑最小化**（与基准策略的 KL 距离最小），从而在保留旧知识方面天然拥有优势；对比 **监督微调 (SFT)** 的“任意远离”特性。 | - 分布漂移度量：KL‑散度 <br> - 理论证明 on‑policy RL 的 **KL‑最小解** 偏好 <br> - 大语言模型 & 机器人基础模型实验验证 | LLM 与机器人基础模型的任务迁移实验，RL 产生的忘记率显著低于 SFT。 |
| **[70] Wavelet Fourier Diffuser: Frequency‑Aware Diffusion Model for Reinforcement Learning** | 关注 **离线 RL** 中的 **频域信息缺失**。利用 **离散小波变换 (DWT)** 将轨迹拆分为低/高频分量，再通过 **短时傅里叶变换 + 交叉注意力** 对各频段建模，显著抑制 **频移** 并提升轨迹平稳性。 | - DWT + STFT 双频谱特征提取 <br> - **跨频交叉注意力** <br> - 与标准时间域 Diffusion 对比 | D4RL 基准，整体性能优于所有现有离线 RL Diffusion 方法。 |

**值得关注的趋势**  
- **结构化奖励视角**：从单纯的稀疏奖励转向“奖励矩阵本身可能具备的低秩＋稀疏结构”，为 **奖励学习** 开辟了可解释的统计框架。  
- **跨任务/跨域奖励逆推**：引入 **潜在上下文变量**（[7]）和 **KL‑最小化原则**（[29]），暗示未来的 RL 研究将更多围绕 **元学习** 与 **任务相似度度量**展开。  
- **频域建模**：离线 RL 往往只关注时间序列的时域特征，**频域信息**（[70]）的首次系统化表明未来的 RL 可能会融合 **信号处理** 与 **扩散生成** 的更深层次交叉。  

---

### 2️⃣ 时序预测、时间序列基金会模型 & 隐私风险  
**共性**：从 **在线分布漂移适应**（[2]）到 **多尺度时序图神经网络**（[9]），再到 **模型库 (Model Zoo) 的自动调度**（[24]），以及 **隐私/不确定性**（[21],[54],[55],[58]）的理论与实践，形成了完整的 **时序学习生态**。  

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|---|---|---|
| **[2] Online time series prediction using feature adjustment** | 提出 **ADAPT‑Z**：在延迟反馈的多步预测场景下，**在特征空间** 而非参数空间进行自适应更新，显著缓解分布漂移。 | - 适配器模块 + **持久追踪 Z‑空间** <br> - 利用 **历史梯度** 进行稳健更新 | 多个公开时序数据集，对比基线 **Drift‑aware** 方法，ADAPT‑Z 在 5%–12% 之间提升精度。 |
| **[9] MillGNN: Learning Multi‑Scale Lead‑Lag Dependencies for Multi‑Variate Time Series Forecasting** | 首次从 **多尺度 lead‑lag 图** 角度捕获 **变量间的层次化领先‑滞后关系**，并通过 **分层消息传递** 融合不同尺度信息。 | - **Scale‑specific lead‑lag graph learning**（交叉相关 + 动态衰减）<br> - **Hierarchical lead‑lag message passing** | 11 个公开 MTS 数据集，超越 16 种 SOTA（包括 Transformer、GNN、TCN）在短/长预测上均有显著提升。 |
| **[21] Privacy Risks in Time Series Forecasting: User- and Record-Level Membership Inference** | 将 **Membership Inference Attack (MIA)** 从分类迁移到 **时间序列预测**，提出 **Multivariate LiRA** 与 **Deep Time Series (DTS) Attack** 两种新攻击，实现 **用户级** 完全成功率。 | - 改编 **LiRA** 到多变量时间序列 <br> - **端到端深度攻击模型** | 在 **TUH‑EEG** 与 **ELD** 两大预测模型（LSTM、N‑HiTS）上评估，攻击成功率随 **预测步长** 与 **训练样本规模** 显著上升。 |
| **[24] One‑Embedding‑Fits‑All: Efficient Zero‑Shot Time Series Forecasting by a Model Zoo** | 提出 **ZooCast**：为每个时间序列任务自动选择 **最佳基金会模型**（TSFM）并用 **单一嵌入** 统一表示所有模型，实现 **模型库的高效检索**。 | - **One‑Embedding‑Fits‑All** 统一特征空间 <br> - 动态 **相似度匹配** 选模型 | 在 **GIFT‑Eval** 零样本基准上，ZooCast 逼近 **单模型最优** 并保持 **单模型推理成本**。 |
| **[45] ChronoGraph: A Real‑World Graph‑Based Multivariate Time Series Dataset** | 发布 **ChronoGraph**：微服务系统的 **图结构 MTS** 数据集，提供 **服务间依赖图** 与 **异常标注**，填补了工业级 **结构化时序** 基准的空白。 | - **节点 = 服务**，每节点多维指标 <br> - **有向依赖图 + 事故窗口标签** | 基线模型（Transformer、Graph‑based TSFM）在 **预测误差** 与 **异常检测** 上均展示了图结构优势。 |
| **[54] Split Conformal Prediction in the Function Space with Neural Operators** | 将 **分割式置信预测 (Split‑CP)** 从有限维扩展到 **函数空间**，通过 **离散化映射** 与 **渐近校正** 实现 **全样本覆盖** 的函数输出置信区间。 | - 两步保证：离散空间 → 函数空间 <br> - **误差分解**（离散化、校准、模型失配） <br> - **诊断指标**（Ensemble Score、Internal Agreement） | 在 **神经算子**（PDE 预测）任务上实现更紧凑的区间且稳健。 |
| **[55] Fundamental bounds on efficiency‑confidence trade‑off for transductive conformal prediction** | 从信息论视角给出 **转导式 CP** 中 **置信度 vs. 区间大小** 的 **硬性下界**，证明在高不确定性数据上区间不可避免呈指数增长。 | - **有限样本** 与 **条件熵** 关联的上界 <br> - 给出 **理想化情形** 的可达性证明 | 为所有 **转导式 CP** 方法（包括 [54]）提供理论基准。 |
| **[58] Beyond Ordinary Lipschitz Constraints: Differentially Private Stochastic Optimization with Tsybakov Noise Condition** | 在 **DP‑SCO** 中放宽 **Lipschitz** 假设，引入 **Tsybakov 噪声条件** 与 **高阶梯度矩**，得到 **不依赖 Lipschitz 常数** 的上界并给出匹配下界。 | - **(ε,δ)-DP** 与 **(ρ)-zCDP** 双重分析 <br> - **梯度矩控制** 替代传统范数约束 | 适用于 **高噪声、非平稳** 的时序/机器学习任务，提供了 **隐私-效能权衡** 的新视角。 |

**值得关注的趋势**  
1. **“特征空间自适应”** 正在取代传统的梯度或参数层更新（[2]），尤其在 **延迟反馈** 场景（如金融、医学）中表现突出。  
2. **多尺度/多层次图建模**（[9]）显著提升对 **复杂交叉时序依赖** 的捕获能力，将 **图神经网络** 与 **时间序列** 深度融合。  
3. **模型库 (Model Zoo) 与统一Embedding**（[24]）展示了 **基金会模型组合** 的实际价值，预示未来 **自动化模型调度** 将成为零样
