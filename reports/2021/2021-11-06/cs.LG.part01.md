# 2021-11-06 · cs.LG · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑11‑06 cs.LG 每日研究动态报告**  
（共 15 篇论文，围绕强化学习、非平稳控制、物理信息学习、神经架构搜索、序列异常检测等多条热点展开）

---

## Ⅰ. 本日热点方向概览  

| 方向 | 代表论文 | 关键关键词 |
|------|----------|------------|
| **非平稳强化学习 & 动态后悔** | 【1】Dynamic Regret Minimization for Control of Non‑stationary Linear Dynamical Systems、【7】Optimal and Efficient Dynamic Regret Algorithms for Non‑Stationary Dueling Bandits、【12】Exponential Bellman Equation and Improved Regret Bounds for Risk‑Sensitive Reinforcement Learning、【10】Time Discretization‑Invariant Safe Action Repetition for Policy Gradient Methods | 动态后悔、非平稳、线性二次调节（LQR）、dueling bandits、风险敏感 RL、时间离散化、variance‑variance trade‑off |
| **离线/批量强化学习及评估工具** | 【2】d3rlpy、【9】SOPE、【13】A Deep Reinforcement Learning Approach for Composing Moving IoT Services | 离线 RL、off‑policy evaluation (OPE)、importance sampling、trajectory IS、SIS、IoT 服务编排 |
| **物理信息神经算子** | 【3】Physics‑Informed Neural Operator (PINO) | PDE、FNO、physics‑informed、zero‑shot 超分辨率 |
| **多目标、非可微神经架构搜索** | 【5】TND‑NAS | differentiable NAS、non‑differentiable objectives、multi‑objective、GPU‑days |
| **序列异常检测 & 用户行为分析** | 【4】Contextual Unsupervised Outlier Detection in Sequences | 无监督、序列排序检验、真实用户日志 |
| **农业生态预测** | 【6】On pseudo‑absence generation and machine learning for locust breeding ground prediction in Africa | presence‑only、pseudo‑absence、logistic regression、环境剖面 |
| **医学基因表达分类** | 【8】Deep Learning Based Model for Breast Cancer Subtype Classification | autoencoder、deep neural network、TCGA |
| **知识图谱链接预测** | 【11】A Probit Tensor Factorization Model For Relational Learning | probit 链接、二元张量分解 |
| **网络层级贡献解释** | 【14】Understanding Layer‑wise Contributions in Deep Neural Networks through Spectral Analysis | spectral bias、Neural Tangent Kernel、Hermite 多项式 |
| **专利文本自动标注** | 【15】Patent Sentiment Analysis to Highlight Patent Paragraphs | 多类数据集、机器学习、段落高亮 |

整体来看，**非平稳学习与动态后悔理论的深化**、**离线强化学习工具化与评估体系的完善**、以及**把物理约束注入神经网络以提升跨尺度预测能力**是本日最显著的两大趋势。

---

## Ⅱ. 代表性工作细分与核心贡献

### 1. 非平稳强化学习与动态后悔（4 篇）

| 论文 | 研究场景 | 方法核心 | 理论/实验贡献 |
|------|----------|----------|----------------|
| **[1] Dynamic Regret Minimization for Control of Non‑stationary Linear Dynamical Systems** | 对线性二次调节（LQR）系统在 **未知且随时间变化的动力学** \(\{A_t,B_t\}\) 进行控制。 | - 假设已知一串 **稳定但可能次优** 的控制器；<br>- 引入 **自适应非平稳检测**（借鉴上下文多臂赌博的思路），在检测到动力学变化时重新估计；<br>- 使用 **普通最小二乘（OLS）** 并证明在非平稳情形下偏差可控。 | - 动态后悔上界 \(\tilde O(V_T^{2/5}T^{3/5})\)，其中 \(V_T\) 为动力学总变化量；<br>- 对 **分段常数** 动力学得到 \(\tilde O(\sqrt{ST})\)（\(S\) 为切换次数），被证明是最优的；<br>- 论证 **静态遗忘（固定窗口/重启）** 在 LQR 中不达最优。 |
| **[7] Optimal and Efficient Dynamic Regret Algorithms for Non‑Stationary Dueling Bandits** | **K‑armed dueling bandits**，每轮选择两臂并只得到 “胜负” 反馈，偏好矩阵随时间变化。 | - 首先给出 **静态后悔** 的 \(O(\sqrt{KT})\) 高概率上界；<br>- 基于该框架设计 **两类动态后悔算法**：<br> 1）针对 **切换次数** \(S\) 的 \(\tilde O(\sqrt{SKT})\)；<br> 2）针对 **连续变化度** \(V_T\) 的 \(\tilde O(V_T^{1/3}K^{1/3}T^{2/3})\)。 | - 通过**匹配下界**证明上述上界是 **最优** 的；<br>- 大规模仿真验证比现有基线显著提升。 |
| **[12] Exponential Bellman Equation and Improved Regret Bounds for Risk‑Sensitive Reinforcement Learning** | **风险敏感 RL**（使用 **熵风险度量**），已有上、下界相差指数级。 | - 将风险敏感 Bellman 方程做 **指数变换**，得到 **Exponential Bellman Equation**；<br>- 基于此变换重新分析 **Bellman 备份** 的误差传播；<br>- 设计新颖 **探索机制**（利用指数形式的置信上界）。 | - 通过更细致的误差上界，将 ** regret** 上界从原先的指数级差距缩小到 **多项式级别**（具体系数见论文）；<br>- 实验表明在经典风险敏感基准上收敛更快。 |
| **[10] Time Discretization‑Invariant Safe Action Repetition for Policy Gradient Methods** | **Policy Gradient（PG）** 在连续时间离散化尺度 \(\delta\) 极小时方差爆炸。 | - 理论证明：当 \(\delta\to0\) 时，**PG 估计方差无界**（在一定随机性假设下）；<br>- 提出 **Safe Action Repetition (SAR)**：在动作重复期间实时监测状态变化，若检测到异常即提前终止重复；<br>- SAR 可无缝嵌入任意 PG 算法。 | - 在 8 个 **MuJoCo** 环境（包括确定性与随机性两套）上，SAR 同时实现 **\(\delta\)‑不变** 与 **对噪声的鲁棒**，优于已有的动作重复方法；<br>- 代码已开源。 |

**共性与趋势**  
- **动态后悔** 已从传统的静态 regret 拓展到 **非平稳** 环境，兼顾 **切换次数** 与 **连续变化度** 两类度量。  
- 方法普遍采用 **自适应检测+局部再学习**（如 OLS、窗口重置），并以 **理论最优性** 为目标。  
- 与 LQR、dueling bandits 这类 **带反馈的线性/对比分支** 场景相似，显示出 **“强化学习+在线学习”** 的交叉潜力。  

---

### 2. 离线/批量强化学习、评估与应用（3 篇）

| 论文 | 贡献 | 数据集 / 实验 |
|------|------|---------------|
| **[2] d3rlpy: An Offline Deep Reinforcement Learning Library** | - 首个 **全链路、可 plug‑and‑play** 的离线深度 RL Python 库；<br>- 实现 **D4RL**、**Atari 2600** 等基准；<br>- 提供 **完整实验脚本、结果表格**，大幅提升 **可复现性**。 | 基准包含 **D4RL** (MuJoCo、Adroit) 与 **Atari**，对比 10+ 离线算法。 |
| **[9] SOPE: Spectrum of Off‑Policy Estimators** | - 把 **Trajectory IS** 与 **State‑action IS (SIS)** 看作 **谱两端**，提出一系列 **中间估计量**；<br>- 同时构造 **双重鲁棒** 与 **加权双鲁棒** 的谱系；<br>- 实证显示在 **均方误差** 上可优于纯 IS 与 SIS。 | 在公开的 **OpenAI Gym** 轨迹数据上做方差‑偏差权衡实验。 |
| **[13] A Deep Reinforcement Learning Approach for Composing Moving IoT Services** | - 将 **移动众包服务** 抽象为 **移动区域**，使用 **深度 RL** 进行组合决策，兼顾服务质量参数；<br>- 设计 **并行鸟群 (flock) 探索算法** 作为基准，评估准确率与效率。 | 使用 **两套真实 IoT 移动服务数据**（来源未在摘要中具体说明），实现了 **实时、可扩展** 的服务编排。 |

**共性**：离线 RL 与 **off‑policy 评估** 正在形成完整生态链——从 **库实现**（d3rlpy）到 **评估理论**（SOPE）再到 **跨域应用**（IoT 服务组合），显示出 **工业落地** 的强劲动力。

---

### 3. 物理信息神经算子（1 篇）

| 论文 | 关键创新 | 实验亮点 |
|------|----------|----------|
| **[3] Physics‑Informed Neural Operator (PINO)** | - 将 **低分辨率训练数据** 与 **高分辨率 PDE 约束** 同时引入；<br>- 基于 **Fourier Neural Operator (FNO)**，保证 **连续算子** 的 **通用逼近** 与 **网格收敛**；<br>- 在无任何训练数据，仅依赖 PDE 约束的情况下仍能成功学习（对比 **Physics‑Informed Neural Network (PINN）** 在多尺度流体上失效）。 | 对 **Kolmogorov 流**、其他常见 PDE 家族进行零样本超分辨率预测，误差保持与高分辨率训练等同。 |

**趋势**：把 **物理约束** 融入 **神经算子**，突破了仅靠数据或仅靠方程的单一限制，开启 **高保真跨尺度模拟** 的新路径。

---

### 4. 多目标、非可微神经架构搜索（1 篇）

| 论文 | 方法概览 | 实验结果 |
|------|----------|----------|
| **[5] TND‑NAS** | - 在 **可微 NAS** 框架下，引入 **离散空间优化** 与 **逐层搜索空间收缩**；<br>- 通过 **architecture parameters** 在**离散** 而非连续空间优化，实现对 **非可微指标**（如 参数量、能耗） 的直接约束；<br>- 采用 **Progressive Shrinking** 使搜索过程高效。 | 在 **CIFAR‑10**、**CIFAR‑100** 上得到多组 **参数-精度** 权衡的紧凑网络（如 1.09M 参数 + 3.3% 错误率），搜索时间 **1.3 GPU‑days**（约为 **NSGA‑Net** 的 1/6）。 |

**亮点**：首次在 **可微 NAS** 中实现 **多目标、非可微** 优化，兼顾 **搜索效率** 与 **实际硬件约束**，具备 **产业化** 潜力。

---

### 5. 序列异常检测（1 篇）

| 论文 | 核心思路 | 关键发现 |
|------|----------|----------|
| **[4] Contextual Unsupervised Outlier Detection in Sequences** | - 将 **序列排序检验** 与 **用户序列模型** 结合，实现 **无监督、参数自由** 的异常检测；<br>- 通过控制 **误报率 (FPR)** 来直接输出异常集合。 | 在 **last.fm**、**msnbc.com** 的真实/模拟数据上取得 **明显优势**；在 **Pinterest** 与 **Facebook** 大规模数据中发现 **跨平台分享行为** 与 **好友关系** 的显著关联。 |

**意义**：提供了一种 **可解释、可调误报率** 的异常检测框架，适用于 **大规模用户行为监控**。

---

### 6. 农业生态预测（1 篇）

| 论文 | 问题设置 | 方法 & 结论 |
|------|----------|------------|
| **[6] On pseudo‑absence generation and machine learning for locust breeding ground prediction in Africa** | 使用 **presence‑only** 的蝗虫目击记录，需人工合成 **伪缺失** 以训练模型。 | - 比较 **随机采样** 与 **环境剖面 / 最佳背景范围** 两类伪缺失生成方式；<br>- 四种常用 ML 算法（Logistic Regression、Gradient Boosting、Random Forest、Maximum Entropy）实验表明 **Logistic Regression + 环境剖面** 在 **准确率**
