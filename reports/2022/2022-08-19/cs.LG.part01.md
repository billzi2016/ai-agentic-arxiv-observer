# 2022-08-19 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑08‑19 cs.LG 每日研究动态报告  

**数据来源**：当日 arXiv cs.LG 类别下的 33 篇论文（标题 + 摘要）。  
**撰写原则**：严格依据摘要内容，禁止捏造信息；保留所有专有名词、模型、数据集等英文原文；面向非专业读者进行适度科普解释；结构化呈现热点方向、代表性工作、技术新颖点及值得关注的趋势。

---  

## Ⅰ. 强化学习（Reinforcement Learning）与策略优化的最新进展  

| 论文 | 关键贡献 | 技术亮点 | 实验场景 |
|------|----------|----------|----------|
| **[1] A Risk‑Sensitive Approach to Policy Optimization** | 提出直接在**全局回报分布的累计分布函数（CDF）**上定义风险‑敏感目标的策略优化方法，能够在**连续与离散**动作空间中使用。 | - 通过抽样得到**渐近一致的策略梯度估计**，并加入方差削减与正则化；<br>- 引入“**悲观**”风险轮廓（强调最差表现），实现更好探索与安全性。 | 在 **OpenAI Safety Gym** 的 6 个安全环境中对比了多种风险轮廓，显示在无约束和有成本约束两种设置下，悲观轮廓均能降低安全成本并提升累计奖励。 |
| **[15] Entropy Augmented Reinforcement Learning** | 发现现有基于**熵奖励**的探索（如 SAC）与目标函数之间存在**不一致**，提出一种**熵增强**的改进方案，兼容 **on‑policy** 以及带 **价值评论家** 的算法。 | - 通过**软策略改进定理**的严格证明，保证改进仍然有效；<br>- 重点控制 **温度系数** 以平衡探索‑利用。 | 在 **MuJoCo** 基准任务上实现了更高的最终回报，并在若干自定义环境中验证了显著的探索提升。 |
| **[25] Unified Policy Optimization for Continuous‑action Reinforcement Learning in Non‑stationary Tasks and Games** | 针对**连续动作空间的非平稳环境**，提出基于 **FTRL**（Follow‑the‑Regularized‑Leader）/**Mirror Descent** 思路的 **PORL**（Policy Optimization with Regularized‑Leader），兼具 **零后悔** 与 **最后一次迭代收敛** 性质。 | - 在对手或环境随时间变化的情形（对抗训练、竞争游戏）中保持稳定；<br>- 与 **SAC** 在静态 MuJoCo 任务上表现持平，在非平稳任务上显著优于 SAC。 | 实验覆盖 **MuJoCo** 的运动控制、动态扰动环境、对抗训练以及竞争博弈三类场景。 |
| **[28] Spectral Decomposition Representation for Reinforcement Learning** | 设计一种 **SPEDER** 方法，从**状态‑动作转移动力学**中直接抽取光谱特征，避免了对采样策略的依赖，并在学习过程中显式平衡 **探索‑利用**。 | - 使用 **策略无关** 的转移核，解决传统谱方法的“policy‑dependent”局限；<br>- 理论上证明在 **在线** 与 **离线** 两种设置下的 **样本效率**。 | 在多个 RL 基准（包括 Atari、MuJoCo）上实验，整体性能优于现有谱方法与标准深度 RL 算法。 |
| **[29] Recurrent Neural Network‑based Anti‑jamming Framework for Defense Against Multiple Jamming Policies** | 将 **RNN** 用作 **用户‑信道** 与 **干扰‑策略** 的交互模型，实现对 **单/多干扰器** 多种策略的自适应抗干扰。 | - 通过 **序列预测** 估计未来被占用信道；<br>- 与传统 **DQL**（Deep Q‑Learning）相比，能够在 70% 频谱被干扰时仍保持 >75% 成功传输率。 | 采用仿真评估 **成功传输率（STR）** 与 **吞吐率（ER）** 两项指标。 |

**趋势解读**  
1. **风险/安全意识的强化**：从风险‑敏感目标（[1]）到熵‑强化的探索（[15]），研究者正把人类决策中的“不等价收益”显式建模，以提升安全性与样本效率。  
2. **非平稳环境的系统性方法**：传统 RL 假设环境固定；[25] 与 [28] 通过 **无后悔算法** 与 **策略无关的光谱特征**，为真实世界中随时间变化的任务提供更稳健的学习框架。  
3. **跨领域的 RL 应用**：如无线通信的抗干扰（[29]），显示 RL 正向更具工程应用价值的方向延伸。  

---  

## Ⅱ. 图神经网络（GNN）与分布外（OOD）鲁棒性  

| 论文 | 关键贡献 | 方法要点 | 数据集/实验 |
|------|----------|----------|------------|
| **[3] GraphTTA: Test Time Adaptation on Graph Neural Networks** | 首次系统化 **测试时自适应（TTA）** 在 **GNN** 上，提出 **GAPGC**（Graph Adversarial Pseudo Group Contrast）框架。 | - 利用 **对抗可学习的增强器** 与 **伪正样本分组**，在测试阶段做 **对比学习**；<br>- 从信息论视角证明可提取 **最小充分信息**。 | 在 **分子 scaffold OOD** 数据集上，取得 SOTA 性能。 |
| **[4] DAFT: Distilling Adversarially Fine‑tuned Models for Better OOD Generalization** | 将 **对抗鲁棒特征** 与 **蒸馏** 结合，构造 **教师‑学生** 框架以提升 OOD 泛化。 | - 教师模型在 **标准训练 + 对抗训练** 下学习多样化特征；<br>- 改进的对抗训练产生更易蒸馏的教师；<br>- 在 **DomainBed** 基准上实现 **最高 6%** 的提升。 | 多个跨域图像/文本任务（DomainBed）。 |
| **[6] Ginex: SSD‑enabled Billion‑scale GNN Training on a Single Machine** | 通过 **SSD+内存缓存** 的协同优化，实现 **单机** 处理 **十亿级** 图的 GNN 训练。 | - 将传统 **sample‑gather** 流程拆分，使用 **Belady’s optimal caching** 替换特征向量的 I/O 调度；<br>- 采用 **inspector‑executor** 模式降低磁盘‑内存带宽瓶颈。 | 四个十亿规模图数据集，训练吞吐率提升 **2.1×–2.7×**（相较于 PyG‑SSD 扩展版）。 |
| **[14] Graph Convolutional Networks from the Perspective of Sheaves and the Neural Tangent Kernel** | 从 **拓扑学 sheaf** 的视角重新审视 **GCN**，并推导其 **神经切向核（NTK）** 的显式形式。 | - 将 **前向扩散过程** 与 **节点激活的复合作用** 分离，解释 GCN 为何倾向 **平滑/同构** 结构；<br>- 为理论分析与架构改进提供新工具。 | 主要理论分析，无特定实验。 |
| **[16] Evaluating Explainability for Graph Neural Networks** | 搭建 **ShapeGGen** 合成图数据生成器，提供 **带真值解释** 的基准，用于系统评估 GNN 解释方法。 | - 支持多种图结构（同质/异质、不同度分布等）；<br>- 与 **GraphXAI** 库一起提供 **数据加载、可视化、评价指标**。 | 合成数据与若干真实图数据共同用于对比现有解释方法。 |

**趋势解读**  
- **测试时自适应** 正在从视觉转向 **图结构**（[3]），利用对比学习与对抗增强弥补训练‑测试分布差异。  
- **对抗蒸馏**（[4]）提供了 **特征层面的 OOD 抗扰**；结合 **大规模单机 SSD**（[6]）的系统实现，表明工业级 **十亿级图** 训练已可在成本可控的单机上完成。  
- **理论深化**（[14]）为解释 GCN 行为、指导新架构提供了 **NTK** 视角；而 **评估基准**（[16]）则在解释性研究中填补了 **缺少可靠真值** 的空白。  

---  

## Ⅲ. 联邦学习（Federated Learning）与通信/计算高效化  

| 论文 | 研究问题 | 创新点 | 实验验证 |
|------|----------|--------|----------|
| **[7] Almost Cost‑Free Communication in Federated Best Arm Identification** | 在 **联邦多臂赌博** 环境中，寻找 **本地** 与 **全局** 最佳臂，目标是最小化 **通信成本 + 拉取样本数**。 | - 算法 **FedElim** 基于 **successive elimination**，仅在 **指数时间点** 通信，证明 **总成本** ≤ 3× 每步通信版本的最优上界；<br>- 证明该上界在期望上是 **常数因子** 最优。 | 合成高斯奖励实验，展示成本几乎免费（cost‑free）。 |
| **[17] Labeling Chaos to Learning Harmony: Federated Learning with Noisy Labels** | 解决 **联邦学习** 中 **标签噪声** 的异构性，提升在噪声数据上的模型性能。 | - **FedLN** 在一次联邦轮次内估计每客户端噪声水平；<br>- 根据噪声水平 **校正或削弱** 受噪声影响的样本；<br>- 对 **视觉 & 音频** 数据集在 **60% 噪声** 下提升 **22%**，真实人标注噪声数据提升 **4.8%**。 | 多个公开数据集（CIFAR‑10、Speech Commands 等）以及真实标注噪声数据。 |
| **[21] Federated Select: A Primitive for Communication‑ and Memory‑Efficient Federated Learning** | 传统 FL 需要把完整模型广播给所有客户端；提出 **客户端感兴趣子模型选择** 的新原语 **Federated Select**。 | - 允许 **客户端按需** 拉取模型的 **子集**（如层、通道、参数块），显著降低 **上行/下行通信** 与 **设备内存**；<br>- 讨论对 **隐私** 与 **信任** 的影响。 | 通过实验展示在大模型（如 ViT）上可降低通信量至 **10%** 以内。 |
| **[27] Federated Learning of Neural ODE Models with Different Iteration Counts** | 利用 **Neural ODE** 作为可变深度模型，在联邦设置下实现 **迭代次数不同** 的客户端模型聚合。 | - 通过 **参数统一的连续时间表示**，容忍不同 **求解步数**（即不同计算资源） 的模型；<br>- 与基线 **ResNet** 在 **CIFAR‑10** 上对比，通信量降低 **92.4%**。 | CIFAR‑10 实验，验证精度不受显著影响。 |

**趋势解读**  
1. **通信成本的根本性削减**：从 **只在指数时点通信**（[7]）到 **只传输子模型**（[21]），以及 **利用连续时间表示统一不同迭代深度**（[27]），显示联邦学习正向 **“几乎免费通信”** 迈进。  
2. **噪声标签的系统化处理**：现实 FL 场景常伴随 **标签质量不均**，[17] 的 **噪声水平估计 + 校正** 为跨设备数据清洗提供了可行路径。  

---  

## Ⅳ. 公平性、因果推断与模型解释性  

| 论文 | 目标 | 方法 | 实验/结论 |
|------|------|------|-----------|
| **[5] Disentangled Representation with Causal Constraints for Counterfactual Fairness** | 通过 **因果结构** 的潜在表示实现 **反事实公平**（counterfactual fairness）。 | - 提出 **CF‑VAE**（Counterfactual Fairness Variational AutoEncoder），在
