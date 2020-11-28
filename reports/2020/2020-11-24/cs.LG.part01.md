# 2020-11-24 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑11‑24 cs.LG 研究动态报告  
*(共 46 篇论文，全文基于摘要原文，未进行任何虚构或推断)*  

---

## 1. 全局概览  

- **隐私‑安全‑公平**：围绕机器学习模型的隐私泄露、对抗攻击、鲁棒监控以及公平性展开了大量工作。包括对隐私保护方法的系统性综述、对抗样本生成的高效算法、对训练数据混合方案（InstaHide）的安全性分析以及对因果公平的结构化建模。  
- **强化学习（RL）与迁移**：在任务迁移、策略加速、最优路径学习以及不确定环境中的鲁棒控制方面提出了新方法，如 REPAINT 知识迁移、基于累计可达性的 C‑Learning、以及利用物理最小作用原理的 RL 框架。  
- **图神经网络 & 半监督学习**：出现了将标签传播与 GNN 结合的循环标签传播（CycProp）以及面向大规模异构图的可解释欺诈检测（xFraud）。  
- **时序特征学习**：针对时间序列分类和函数‑对‑函数回归，提出了 RTFN、非线性函数‑对‑函数模型等能够捕获局部与全局模式的结构。  
- **可解释性 & 解释模型**：稀疏编码字典、对网络激活模式的形式化运行时监控、以及对预测可信度的对偶约束学习等，提高了模型的可解释性与可验证性。  
- **优化方法与训练技巧**：包括 Adam⁺ 的自适应方差约减、基于粒子群的超参数优化、稀疏计数‑Sketch 的 k‑means 改进、以及针对 NAS 的高效采样策略。  
- **持续学习 & 元学习**：能量基模型（EBM）用于避免任务间干扰、广义变分持续学习（GVCL）结合 FiLM 层提升小数据下的性能、以及通过 MAML/FO‑MAML 让图神经网络在低数据药物任务中突破指纹方法的瓶颈。  
- **行业应用**：涵盖自动驾驶安全、智能道路风险诊断、药物亲脂性预测、临床结局预测、火灾风险超分辨率、以及新冠肺炎筛查等，展示了机器学习在实际场景中的落地潜力。  

---

## 2. 重点方向深度梳理  

### 2.1 隐私、对抗安全与公平  
| 论文 | 研究焦点 | 关键技术 | 主要发现/贡献 |
|------|----------|----------|----------------|
| **[3] When Machine Learning Meets Privacy: A Survey and Outlook** | 系统化综述机器学习中的隐私问题 | 将隐私划分为①私有学习 ②机器学习辅助隐私 ③机器学习攻击与防御 三类 | 归纳现有方法、指出大多数仅关注训练阶段的隐私、提出三大研究挑战与未来方向 |
| **[9] Augmented Lagrangian Adversarial Attacks** | 通用白盒对抗样本生成 | 基于 Augmented Lagrangian 框架的改进算法，兼顾罚函数通用性与距离自定义效率 | 在三数据集上对比多种攻击方法，取得相当或更低计算复杂度的竞争性能 |
| **[11] InstaHide's Sample Complexity When Mixing Two Private Images** | 分析 InstaHide 隐私保护的安全性 | 提出在两图像混合设置下的全样本恢复算法，提供可证明的样本复杂度上界 | 证明 InstaHide 在信息论层面不安全，但在计算层面仍具硬度；给出恢复所有私有图像的最优算法 |
| **[12] Counterfactual Fairness with Disentangled Causal Effect VAE** | 去除敏感属性对分类的影响，实现因果公平 | 提出 DCEVAE，利用两个潜在变量分别捕获“独立于干预”与“与干预相关但不因果”的信息 | 在保留原始信息的同时生成公平的对抗样本，理论上证明潜在协方差结构的差异 |
| **[15] On Adversarial Robustness of 3D Point Cloud Classification under Adaptive Attacks** | 3D 点云模型在自适应攻击下的鲁棒性 | 系统化安全评估、分析对称池化（MAX vs 参数化）对对抗训练的影响 | 参数化的排序池化（DeepSym）在 AT 下将鲁棒性提升至 47%（≈2.6×） |
| **[18] Provably-Robust Runtime Monitoring of Neuron Activation Patterns** | 运行时监控 DNN 输入是否越界训练分布 | 将形式化符号推理嵌入监控构建，计算最坏情况神经元取值上界 | 在保持监控精度的同时显著降低误报率，支持多比特激活模式 |
| **[35] Trust but Verify: Assigning Prediction Credibility by Counterfactual Constrained Learning** | 为任意已训练模型提供可信度估计 | 通过对抗扰动的风险‑适配权衡构建约束优化，利用对偶理论实现无数据后置评估 | 对所有主流网络（CNN、GCN、RNN）均可直接使用，实验证明在数据过滤和防攻击上有效 |
| **[43] Stochastic sparse adversarial attacks** | 稀疏（L₀）对抗攻击的快速生成 | 基于小时间展开的噪声采样，提出 Voting Folded Gaussian Attack (VFGA) | 在 ImageNet 上 L₀ 计数比 SparseFool 低至 2/5，且速度更快 |

**共性**：所有工作都围绕**“在保持模型性能的同时，提升对隐私泄露或对抗扰动的防护能力”**展开，方法上既有**理论分析（信息论、对偶约束）**也有**实证验证（大规模数据集、工业场景）**。  
**创新点**：  
- 第 3 篇提供了**完整的三类交互模型**，为后续研究提供统一框架。  
- 第 9、43 两篇通过**优化算法层面的改进**（Augmented Lagrangian、随机噪声展开）实现了兼顾**通用性与效率**的对抗攻击。  
- 第 11、12、15 则聚焦**隐私/公平的结构化建模**（离散混合、因果解耦、对称池化），在安全性上给出**可证明的界限**。  

### 2.2 强化学习、策略迁移与物理驱动学习  
| 论文 | 任务/场景 | 关键方法 | 实验亮点 |
|------|-----------|----------|-----------|
| **[5] REPAINT** | 将已有策略迁移到新任务，尤其源‑目标相似度低时 | REPresentation And INstance Transfer：①在 on‑policy 中转移表示；②基于 advantage 的离线样本筛选 | 在多种基准上训练时间显著缩短，尤其在子任务/不相似任务上超越所有基线 |
| **[8] Solving The Lunar Lander Problem under Uncertainty using RL** | OpenAI Gym LunarLander‑v2 + 额外不确定性 | 实现 Sarsa 与 Deep Q‑Learning，两者在原始环境分别取得 170+ 与 200+ 平均奖励；在加入噪声后仍保持正奖励（>100） | 对比两种 RL 技术的鲁棒性，证明 Deep Q 更优但 Sarsa 在高噪声下更稳 |
| **[13] Learning Principle of Least Action with Reinforcement Learning** | 通过 RL 学习光在不同折射率介质中的最短路径（费曼路径） | 将动作奖励设为 Lagrangian 积分 S，使用 Q‑Learning 学习最小‑时间轨迹 | 成功复现 Snell 法则，展示 RL 与物理最小作用原理的等价性 |
| **[39] C‑Learning: Horizon‑Aware Cumulative Accessibility Estimation** | 多目标达到（multi‑goal reachability） | 定义累计可达性函数 (cumulative accessibility) 依据规划视野（horizon）递推学习；支持离线学习 | 在离线离散/连续任务上成功降低样本复杂度、提升成功率与路径最优性 |
| **[14] Latent Group Structured Multi‑task Learning**（虽非 RL，仍属多任务/策略共享） | 大规模任务分组学习 | 引入基于先验信息的任务分组 latent space，交替最小化学习参数 | 在合成与真实多任务数据上优于单任务和其它 MTL 基准 |

**共性**：**知识迁移**和**目标可达性的显式建模**是本方向的两大主线。  
- REPAINT 通过**表示+实例双向迁移**显著提升学习效率。  
- C‑Learning 引入**时域视野（horizon）**概念，使得同一网络可输出多条路径策略。  
- 物理驱动的 RL（Least Action）展示了 **RL 可直接学习自然规律** 的潜力。  

### 2.3 图神经网络与大规模图学习  
| 论文 | 目标 | 方法 | 数据/实验 |
|------|------|------|-----------|
| **[10] Cyclic Label Propagation (CycProp)** | 半监督节点分类，克服 GNN 的 over‑smoothing/over‑fitting | 循环交互：GNN 产生的嵌入 → LPA 加权图 → 反馈更新 GNN 参数 | 在多个真实图数据集上显著超越 SOTA |
| **[29] xFraud: Explainable Fraud Transaction Detection** | 大规模欺诈检测 + 可解释性 | 异构图神经网络（Heterogeneous GNN） + 解释模块（图层级） | 1.1B 节点、3.7B 边，精度领先基线且具可解释性 |
| **[30] Making Graph Neural Networks Worth It for Low‑Data Molecular Machine Learning** | 小样本分子预测 | 评估 GNN 与指纹方法 → 基于 MAML/FO‑MAML 的元学习转移 | MAML/FO‑MAML 能使 GNN 超越指纹基线；ANIL 表现较差 |
| **[42] Wide‑band butterfly network (WideBNet)** | 逆散射成像（不属于传统图学习但使用多频神经网络） | 蝴蝶因子化 + FFT 结构化网络，参数量与问题复杂度匹配 | 在逆散射基准上以极少训练点实现竞争图像质量，且具超分辨能力 |

**共性**：**图结构的有效利用 + 可解释/可迁移性**。CycProp 用 **标签传播** 弥补 GNN 对特征的局限；xFraud 在 **异构大图** 上实现端到端检测并提供业务可读解释；在 **小数据** 场景（分子）中，**元学习**成为提升 GNN 效能的关键手段。  

### 2.4 时间序列与时序函数学习  
| 论文 | 任务 | 方法 | 关键实验 |
|------|------|------|-----------|
| **[6] RTFN** | 时间序列分类 | 由 **TFN（局部卷积残差）** + **LSTMaN（注意力+LSTM）** 组成的两段式网络 | 在 UCR2018 与 UEA2018 上实现监督/无监督均优于现有方法 |
| **[40] A Non‑linear Function‑on‑Function Model for Regression with Time Series Data** | 多变量时间序列回归（映射 S→T） | 非线性函数‑对‑函数模型：全连接网络实现映射，兼容已知线性函数模型 | 在两个真实业务回归任务上展示显著精度提升 |
| **[41] Invariant Representation Learning for Treatment Effect Estimation** | 因果推断中的混杂变量处理 | 使用 IRM 学习近似不变表示，以剔除 “坏控制变量” | 在合成与半合成数据上相较于全特征调整表现更好 |

**共性**：对**局部模式**（卷积）和**全局/跨位置关系**（注意力/LSTM、函数‑对‑函数映射）进行结合，弥补传统时序模型（如 Seq2Seq）对不规则采样的局限。  

### 2.5 可解释性、可验证性与模型分析  
| 论文 | 解释目标 | 方法 |
|------|----------|------|
| **[2] The Interpretable Dictionary in Sparse Coding** | 提升 ANN 可解释性 | 稀疏编码 + 严格稀疏约束 → 可视化字典，激活为选择性特征；对比卷积自编码器 |
| **[18] Provably‑Robust Runtime Monitoring** | 运行时判别输入是否越界训练分布 | 将形式符号推理注入监控构建，提供最坏情况神经元取值上界 |
| **[44] Interpretable Models in ANNs** | 从网络中提取可读方程 | 探索将网络行为转化为显式数学表达式的可能路径 |
| **[45] Analyzing the Machine Learning Conference Review Process** | 评估学术评审公平性 | 对 ICLR 2017‑2020 论文的评分、接受率、性别与机构偏差进行统计分析 | 揭示显著的机构与性别偏差，提供改进建议 |

**共性**：**从“黑盒”到“透明/可验证”**的跃迁是本方向的核心。稀疏字典提供**特征层级的可读解释**，而运行时监控与对偶约束方法则在**部署阶段**提供安全保证。  

### 2.6 优化、训练技巧与 NAS  
| 论文 | 重点 | 方法 |
|------|------|------|
