# 2025-01-25 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑25 cs.LG 研究动态报告  
（共 48 篇论文，全文基于摘要，未加入任何推断）

---

## Ⅰ. 当日热点方向概览  

| 热点方向 | 关联论文 (编号) | 关键技术关键词 |
|----------|----------------|----------------|
| **层次化/分层强化学习（Hierarchical RL）** | 1、8、35、26 | hierarchical controller、Bregman divergence、policy augmentation、feedback‑control Lagrangian |
| **边缘 AI 与模型压缩/加速** | 2、5、29、30、38、45、46、31 | NAS、Pareto front、硬件感知压缩、结构化剪枝、KV‑Cache 量化、反馈量化、Teleportation |
| **联邦学习（Federated Learning）及其安全/公平** | 4、10、48、42 | 去中心化攻击、差分隐私、故障容忍、后处理公平 |
| **图神经网络（GNN）及图结构学习** | 6、9、20、44、39、24、32 | GAT、Transformer‑encoder、Graph Prompt、增量缓存、自动图构造、最优传输伪标签 |
| **因果结构学习 / DAG 发现** | 3 | Bayesian Optimization、Dropout 网络 |
| **大语言模型（LLM）压缩、稀疏化、MoE 转换** | 38、41、45、46、30、17、14 | 结构化剪枝、动态结构稀疏、Mixture‑of‑Experts、Task Arithmetic、Trust‑Region |
| **时序预测与解释 / Shapley** | 15、19、70‑?（实际篇目 19） | Shapley‑pretraining、频域分解 MoE |
| **异常检测（Anomaly / Novelty Detection）** | 9、10、24、32、33、36 | 动态图异常、短文本聚类、GH‑kernel、自动编码器、鲁棒 k‑NN |
| **对齐/偏好学习、RL‑控制 LLM** | 18、26、35 | 参考模型引导采样、预测拉格朗日、语言驱动 RL |
| **安全/攻击（Hallucination 攻击）** | 34 | 注意力沉降、视觉对抗 |
| **不确定性量化 / 可靠性证书** | 12、21、22 | 物理‑感知 loss、误差上界、控制 Barrier 函数 |
| **新型激活函数 / 解释性网络** | 27、28 | Lehmer 变换、Riemannian 元学习子空间适配 |
| **系统级/高维数据可视化** | 37 | 空间空洞搜索、GapMiner |
| **其他** | 13、14、16、17、23、40、43、44、45、47 | EEG‑疲劳、任务向量冲突、Tree‑RAG 加速、SMoRA、浮动归一化、医学影像、烟雾/火识别、DGNN 增量、KV‑Cache 量化、肾功能动态预测 |

> **总体趋势**：  
> 1. **自适应层次化**：强化学习、约束 RL 与控制理论的结合（1、8、26、35）表明学界正尝试把“长期奖励+短期反馈”显式分层，以提升在复杂、延迟奖励场景下的鲁棒性。  
> 2. **边缘智能全链路自动化**：从 NAS 搜索（2、5）到硬件感知压缩（29、30）再到运行时 KV‑Cache 量化（45）以及分布式激活的“Teleportation”（31），形成从模型生成到部署再到推理的闭环。  
> 3. **去中心化安全**：分布式后门（4）与差分隐私+容错客户端选择（10、48）表明去中心化联邦学习的安全/可靠性仍是热点。  
> 4. **图结构的自动化与可解释**：自动图构造（39）与图 Prompt（20）以及对微服务调用图的 GAT 预测（6）展示了“从表格到图再到任务”的完整流水线。  
> 5. **大模型可裁剪、可混合**：Mixture‑of‑Experts 细粒度分区（17、41）以及基于信任域的任务向量合并（14）提供了在多任务环境下保持性能的可解释路径。  

---

## Ⅱ. 代表性工作详解  

### 1. 层次化强化学习与安全RL  
| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验场景 |
|------|------|----------|----------|----------|
| **1** | **Extensive Exploration in Complex Traffic Scenarios using Hierarchical Reinforcement Learning** | 首次在自动驾驶中采用两阶段层次框架：高层负责长时延奖励的探索，低层负责即时纵向/横向控制。 | 两步独立训练（先高层后低层）；高层使用长时延奖励，低层使用瞬时奖励；分层解耦提升可解释性。 | 复杂高速公路模拟，显著优于单一 DRL 控制器。 |
| **8** | **Divergence-Augmented Policy Optimization** | 引入基于状态分布的 Bregman divergence，缓解 off‑policy 数据复用导致的策略不稳定。 | Divergence 计算在**状态分布**而非仅动作概率上；对离线数据友好。 | Atari 数据稀缺情形，提升了稳健性。 |
| **26** | **Predictive Lagrangian Optimization for Constrained Reinforcement Learning** | 将约束 RL 与经典反馈控制系统等价化，提出 **Predictive Lagrangian Optimization (PLO)**，使用模型预测控制 (MPC) 代替传统 PID 拉格朗日。 | ① 将 Lagrange 乘子视为控制输入；② 设计 **Multiplier‑Guided Policy Learning (MGPL)**；③ 用 MPC 产生更大可行域 (↑7.2%)。 | 多种约束 RL 基准，PLO 超越 PID‑Lagrangian。 |
| **35** | **Inductive Biases for Zero-shot Systematic Generalization in Language‑informed Reinforcement Learning** | 在 BabyAI 环境中加入 **Neural Production Systems (NPS)** 与记忆中心，实现语言驱动的系统化零样本泛化。 | 结构化模块化 + 稀疏激活；记忆模块提供全局信息并指引 NPS 注意力。 | 大幅提升样本效率与系统化泛化。 |

> **共同点**：都在**决策过程的分层或约束**上做了显式建模，既提升了对长期奖励的探索，又保证了策略更新的安全性。  
> **差异**：1 侧重 **行为层次**（高层/低层），8 关注 **离线数据稳定**，26 将 **约束视为控制回路**，35 把 **语言信息作为系统输入**。

### 2. 边缘 AI、模型压缩与加速  
| 编号 | 题目 | 关键创新 | 实验/评估 |
|------|------|----------|-----------|
| **2** | **GreenAuto** | 自动化 NAS 与 **Pareto 前沿** 搜索；使用 **kernel‑level 能耗预测器** 在搜索空间中直接推动能效最优模型。 | 在端侧搜索数千模型，获得能耗‑性能最优解，无需人工干预。 |
| **5** | **On Accelerating Edge AI: Optimizing Resource‑Constrained Environments** | 系统性综述：模型压缩（剪枝、量化、知识蒸馏）、NAS、编译框架（TVM、TensorRT、OpenVINO）三大支柱。 | 归纳现有工作、提出 **层次 NAS**、神经符号等前沿。 |
| **29** | **Hardware‑Aware DNN Compression for Homogeneous Edge Devices** | **HDAP**：先对同型号设备进行聚类，再用 **代理模型** 进行硬件感知剪枝，保证所有设备的平均延迟最优。 | ResNet‑50、MobileNetV1 在 ImageNet 上实测 2.86× 加速。 |
| **30** | **Lightweight and Post‑Training Structured Pruning for On‑Device Large Language Models** | **COMP**：先粗粒度层级剪枝，再细粒度神经元剪枝，使用 **矩阵条件数** 评价重要性，**mask‑tuning** 替代全量微调。 | LLaMA‑2‑7B 20% 剪枝后提升 6.13% 准确率，内存占用降 80%。 |
| **38** | **PIP: Perturbation‑based Iterative Pruning for Large Language Models** | 双视图结构化剪枝：比较 **未扰动** 与 **扰动** 前向的梯度差异，迭代去除不敏感参数。 | 参数削减约 20%，保留 >85% 原始精度，优于 SOTA。 |
| **45** | **RotateKV: Accurate and Robust 2‑Bit KV Cache Quantization for LLMs via Outlier‑Aware Adaptive Rotations** | 通过 **Outlier‑Aware Rotation** + **Pre‑RoPE Grouped‑Head Rotation** + **Attention‑Sink‑Aware Quantization** 实现 2‑bit KV 缓存；仅 <0.3 PPL 损失。 | LLaMA‑2‑13B 在 WikiText‑2 上，内存压缩 3.97×，推理加速 2.32×。 |
| **46** | **FBQuant: FeedBack Quantization for Large Language Models** | 引入负反馈控制思想，**量化后权重保持有界**；配合自研 CUDA 内核降低 60% 推理时间。 | 3‑bit Llama2‑7B 零样本精度提升 1.2%。 |
| **31** | **Scalable Decentralized Learning with Teleportation** | **Teleportation**：仅激活子集节点，使用历史激活节点参数进行同步，显著抑制大规模去中心化 SGD 的收敛速率衰退。 | 在多节点实验中实现更高精度、更稳定的训练。 |

> **共性**：从 **搜索-压缩-部署-加速** 的全链路视角出发，既强调 **能耗/硬件感知**（2、29），也提供 **后训练结构化剪枝**（30、38），并推出 **运行时缓存压缩**（45、46）与 **通信激活策略**（31）。  
> **亮点**：GreenAuto 的 **kernel‑level 能耗预测**、COMP 的 **矩阵条件数** 指标、RotateKV 的 **Outlier‑Aware Rotation**、Teleportation 的 **激活节点选择** 均为首次在对应子领域出现的技术点。

### 3. 联邦学习的安全、效率与公平  
| 编号 | 题目 | 关键贡献 | 实验验证 |
|------|------|----------|----------|
| **4** | **DBA‑DFL: Towards Distributed Backdoor Attacks with Network Detection in Decentralized Federated Learning** | ① 通过 **预测攻击者间距离** 检测网络结构；② 按距离聚类攻击者；③ 动态嵌入局部模式，实现位置无关的高成功率分布式后门。 | 在多种去中心化 FL 框架上超越集中式攻击和 Naïve DBA。 |
| **10** | **Adaptive Client Selection in Federated Learning: A Network Anomaly Detection Use Case** | 动态调节选取客户端数量；结合 **差分隐私噪声** 与 **容错机制**；在 **UNSW‑NB15 / ROAD** 数据集上提升 7% 精度、降低 25% 训练时间。 | 对比 FedL2P，统计显著 (p < 0.05)。 |
| **48** | **Efficient Client Selection in Federated Learning** | 与 10 基本相同的 **自适应客户端数 + 差分隐私 + 故障容错** 框架，突出 **实现简单且可直接在现有 FL 流程中嵌入**。 | 同样在网络异常检测上验证。 |
| **42** | **A Post‑Processing‑Based Fair Federated Learning Framework** | 两阶段：① 标准 FL 训练；② **本地后处理**（输出后处理或最后层微调）实现 **组公平**；支持不同客户端的公平需求。 | 在 4 种数据集（表格、信号、图像）上实现显著公平提升，且准确率无损或略升。 |

> **趋势**：去中心化 FL 正从 **攻击防御**→**自适应资源调度**→**公平后处理** 三步迈进，研究重点逐渐转向 **实用性与可部署性**（如 10、48、42）而非仅理论安全。

### 4. 图神经网络与自动图构建  
| 编号 | 题目 | 创新要点 | 实验数据 |
|------|------|----------|----------|
| **6** | **Utilizing Graph Neural Networks for Effective Link Prediction in Microservice Architectures** | 使用 **Graph Attention Network (GAT)**，并引入 **时间分段、负样本采样**，针对高频微服务调用图进行链接预测。 | 真实微服务调用数据，AUC、Precision、Recall、F1 均显著提升。 |
| **9** | **Semi‑supervised Anomaly Detection with Extremely Limited Labels in Dynamic Graphs** (EL²‑DGAD) | **Transformer‑based 图编码器** + **ego‑context 超球面分类 loss** + **ego‑context 对比模块**，专门解决 **标签极少 + 动态图** 的异常检测。 | 四个数据集、三种标注比例，超过现有 GAD 方法。 |
| **20** | **DAGPrompT: Pushing the Limits of Graph Prompting with a Distribution‑aware Graph Prompt Tuning Approach** | 引入 **GLoRA**（低秩适配）优化 GNN 投影；**hop‑specific prompts** 处理不同跳数的分布差异；提升异构/同质图的任务表现。 | 10 数据集、14 基线，准确率提升至 4.79%。 |
| **39** | **AutoG: Towards automatic graph construction from tabular data** | 正式化 **图构建** 问题；提供 **图构建基准数据集**；利用 **LLM** 自动生成高质量 **graph schema**，可与人类水平竞争。 | 实验表明下游任务性能高度依赖图质量，AutoG 与人工图相近。 |
| **24** | **Reliable Pseudo‑labeling via Optimal Transport with Attention for Short Text Clustering** (POTA) | **实例级注意力** + **最优传输（OT）** 生成可靠伪标签；后续 **对比学习** 做聚类表征。 | 在多类不平衡短文本数据上领先 SOTA。 |
| **32** | **Kernel‑Based Anomaly Detection Using Generalized Hyperbolic Processes** | 将 **Generalized Hyperbolic (GH) 分布** 作为核函数，嵌入 **KDE / OCSVM** 中，提高对 **重尾/偏斜** 数据的异常检测能力。 | 合成与真实数据集均显示优势。 |

> **共性**：在 **动态/时序图**（6、9）和 **图结构学习的前置步骤**（39）上都有突破；**分布感知 Prompt**（20）以及 **注意力‑OT 伪标签**（24）展示了 **自监督+结构化** 的新趋势。

### 5. 大语言模型
