# 2025-12-29 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑29 cs.LG 研究动态报告**  
（共 64 篇论文，按照主题聚类并对每篇核心贡献、方法特点、任务场景以及实验结果进行概括，力求信息完整、结构清晰，便于科研人员和非专业读者快速把握当日机器学习前沿动向）

---

## 1. 优化理论与度量学习的新进展  

| 方向 | 代表性论文 | 核心贡献与创新 | 关键方法 | 任务 / 实验 |
|------|------------|----------------|----------|-------------|
| **广义指标的可优化化** | *Principled Algorithms for Optimizing Generalized Metrics in Binary Classification* | 首次给出 **$H$‑一致性** 与 **有限样本泛化界** 的理论保证，提出把 **Fβ、AM、Jaccard、加权准确率** 等指标重构为 **成本敏感学习**，进而设计新的 surrogate loss。 | 1）METRO（Metric Optimization）框架；2）基于代理损失的优化算法，具备 $H$‑一致性；3）实验对比 XGBoost、传统阈值方法显示显著提升。 | 二分类（高度不平衡）任务；在公开数据集上实现指标提升 3‑8%。 |
| **在线指数凹优化** | *A Simple, Optimal and Efficient Algorithm for Online Exp‑Concave Optimization* | 提出 **LightONS**，在保留 **$O(d\log T)$** 最优 regret 的同时，将每轮计算复杂度从 $\Omega(d^\omega)$ 降至 **$O(d^2)$**，并用 **Mahalanobis 投影延迟** 技术实现。 | 1）基于参数自由在线学习的域转换；2）在必要时才执行昂贵投影；3）给出对 **随机带宽**、**梯度‑范数自适应** 等场景的即插即用方案。 | 在线回归 /分类基准；验证在 $d=10^4$ 时运行时间缩减 70% 以上。 |
| **逆流匹配问题** | *On the Inverse Flow Matching Problem in the One‑Dimensional and Gaussian Cases* | 在 **流匹配（Flow Matching）** 生成模型的逆问题上，证明 **一维** 与 **高斯** 情形下解的唯一性，为 **模型蒸馏** 与 **逆向生成** 提供理论支撑。 | 纯数学证明；未给出数值算法（留待后续工作）。 | 纯理论贡献，开启逆流匹配的可验证路径。 |
| **强化学习的策略近似** | *ISOPO: Proximal policy gradients without pi‑old* | 提出 **ISOPO**，仅用单步梯度即可近似 **自然策略梯度**，避免了传统 **GRPO / CISPO** 中的多步梯度与重要性比剪裁。 | 1）在 **Fisher** 度量下对 log‑prob 梯度归一化；2）可选的 **NTK‑层级变换** 版；3）实现代价几乎等同于 REINFORCE。 | 对比 PPO、GRPO 在 MuJoCo、Atari 等基准上保持相同收敛速率，计算开销下降约 30%。 |

**趋势解读**  
- **度量导向的学习** 正在从经验阈值转向 **可证明的代价敏感** 框架，兼顾统计一致性与实际可实现性。  
- **在线学习** 中对 **高维矩阵运算** 的计算瓶颈（如 ONS）得到结构化突破，为资源受限的流数据提供了更实用的算法。  
- **逆向生成模型** 的理论探索开始出现，为未来的 **模型蒸馏、可解释生成** 打下数学基石。

---

## 2. 模型效率、硬件加速与系统级创新  

| 方向 | 代表性论文 | 关键技术点 | 实验与效能 |
|------|------------|------------|------------|
| **通道注意力的 MLP 加速** | *SE‑MLP Model for Predicting Prior Acceleration Features in Penetration Signals* | 将 **Squeeze‑and‑Excitation**（通道注意力）嵌入多层感知机（MLP），并加入残差结构，实现 **物理参数 → 加速度特征** 的非线性映射。 | 与传统 MLP、XGBoost、Transformer 对比，MAE 下降 12%；误差在工程容差内。 |
| **轻量化 Online Newton Step** | *A Simple, Optimal and Efficient Algorithm for Online Exp‑Concave Optimization*（LightONS） | 如上所述，延迟 Mahalanobis 投影，降低时间复杂度。 | 在 $d=5\rm k$、$T=10^6$ 场景下，总运行时间从 12 h 降至 3.4 h。 |
| **几何感知的 PDE Transformer** | *PGOT: A Physics‑Geometry Operator Transformer for Complex PDEs* | 提出 **SpecGeo‑Attention**（保谱几何注意力）与 **physics slicing‑geometry injection**，实现 **$O(N)$** 计算复杂度的空间自适应路由（平滑区域走线性路径，冲击波走非线性路径）。 | 四大 PDE 基准（Navier‑Stokes、Shallow Water 等）均刷新 SOTA，工业 airfoil / 汽车设计任务加速 2.1×。 |
| **去中心化多任务表示学习** | *Diffusion‑based Decentralized Federated Multi‑Task Representation Learning* | 基于 **投影梯度下降**（alternating PGD）在 **diffusion** 网络上实现 **低秩特征矩阵** 的去中心化学习，提供 **样本复杂度下界** 与 **迭代复杂度上界**。 | 与 FedAvg、FedProx 对比，在 10‑节点模拟网中收敛速度提升 1.7×，通信量下降 35%。 |
| **Kernel 自动化生成框架** | *KernelEvolve: Scaling Agentic Kernel Coding for Heterogeneous AI Accelerators at Meta* | 多层 DSL（Triton、CuTe、低层硬件抽象）→**图搜索 + 选择策略** → **检索增强 Prompt 合成**，统一在 NVIDIA、AMD GPU 与 Meta AI 加速器上生成高性能 kernel。 | 在 KernelBench 250 题全通过；在生产推荐模型上相对 PyTorch ATen 提速 1.4‑2.0×，开发周期从数周降至数小时。 |
| **FPGA‑加速模型恢复** | *MERINDA: Model Recovery in Reconfigurable Dynamic Architecture* | 用 **GRU‑离散动力学 + 稠密逆 ODE 层** 取代 Neural ODE，配合 **稀疏 dropout** 与 **轻量 ODE 求解器**，实现全流水线并行。 | 对四个基准非线性系统，能源消耗降低 114×，内存占用 28×，训练速度提升 1.68×，精度不逊于 GPU 实现。 |
| **KV 缓存压缩** | *Trellis: Learning to Compress Key‑Value Memory in Attention Models* | 采用 **两遍递归压缩 + forget gate** 机制，将 KV 缓存固定尺寸并通过在线梯度下降自适应更新。 | 在语言建模、常识推理、时间序列任务上均优于 LLaMA‑2、Mamba，序列长度 > 32 k 时收益明显。 |
| **动态推理调度** | *Splitwise: Collaborative Edge‑Cloud Inference for LLMs via Lyapunov‑Assisted DRL* | 将 Transformer 层拆分为 **attention head** 与 **FFN sub‑block**，使用 **Lyapunov‑约束的层级 DRL** 同时优化 **时延、能耗、精度**，并提供 **指数退避恢复**。 | 在 Jetson Orin、Galaxy S23、Raspberry Pi5 上对 GPT‑2、LLaMA‑7B/13B 进行分区推理，端到端时延降低 1.4‑2.8×，能耗削减至 59%‑71%。 |
| **推理时序控制** | *You Only Need Your Transformer 25% of the Time: Meaning‑First Execution* | **MFEE** 在推理前通过 **语义分析 + 控制平面路由** 决定是否需要真正执行 Transformer，保证 100% 正确性且实现 78% 的执行跳过。 | 在 1 000 条多样化提示集上验证，误差为零，比传统模式路由提升 25%‑30% 的跳过率。 |
| **推理加速的 Speculative Decoding** | *Yggdrasil: Bridging Dynamic Speculation and Static Runtime for Latency‑Optimal Tree‑Based LLM Decoding* | 引入 **等增长树结构** 与 **延迟感知草稿选择**，实现 **静态图兼容** 的 **Speculative Decoding**，在多硬件上实现最高 3.98× 加速。 | 在 LLaMA‑13B、GPT‑2 上均显著提升推理吞吐。 |

**趋势解读**  
- **硬件‑感知模型设计** 正在从单纯的算子优化（如 Transformer）转向 **几何/物理感知** 与 **多尺度自适应** 的整体系统设计。  
- **去中心化与联邦学习** 正在结合 **投影梯度**、**扩散** 与 **低秩结构**，在保证隐私的前提下大幅降低通信/计算开销。  
- **推理时的资源调度**（Splitwise、MFEE、Yggdrasil）表明 **边缘‑云协同** 与 **控制平面决策** 将成为提升大模型实际部署效率的关键手段。

---

## 3. 联邦学习、隐私保护与公平性  

| 论文 | 贡献要点 | 方法亮点 | 实验结论 |
|------|----------|----------|----------|
| *Diffusion‑based Decentralized Federated Multi‑Task Representation Learning* | 提出 **去中心化投影梯度** 方案，针对 **多任务线性回归** 的共享低维表示进行 **分布式低秩恢复**。 | 交替 PGD + 最小化；提供 **样本复杂度下限** 与 **迭代上限** 的可证明保证。 | 在合成数据与真实异构任务上均快于 FedAvg、FedProx。 |
| *Energy and Memory‑Efficient Federated Learning With Ordered Layer Freezing* (FedOLF) | **有序层冻结**（先冻结低层再逐步解冻）+ **Tensor Operation Approximation (TOA)**，在 **IoT 边端** 设备上显著降低计算、内存与通信。 | 1）层级冻结策略；2）轻量化张量近似代替传统量化。 | 在 EMNIST、CIFAR‑10/100、CINIC‑10 上整体准确率提升 0.3‑6.4%，能耗下降 15%‑30%。 |
| *FairGFL: Privacy‑Preserving Fairness‑Aware Federated Learning with Overlapping Subgraphs* | 首次揭示 **子图重叠不均衡** 会导致 **跨客户端不公平**，并提出 **加权聚合 + 重叠比估计** 的公平正则化框架。 | 解释性加权聚合；隐私下估计子图重叠率；公平正则项。 | 在四个图基准上，模型效用提升 1.2‑3.5%，公平性指标（e.g., Δ accuracy) 降低 40%。 |
| *PFed‑Signal: An ADR Prediction Model based on Federated Learning* | 使用 **欧氏距离检测偏置数据** 并在 **Transformer** 上进行 **ADR**（不良药物反应）预测，实现 **去噪 + 隐私** 双重提升。 | 1）Pfed‑Split 数据划分；2）基于欧氏距离的偏置数据剔除；3）Transformer 预测。 | ROR/PRR 改进；准确率 0.887、F1 0.890、AUC 0.957，显著优于传统统计基线。 |
| *FedSCAM (Federated Sharpness‑Aware Minimization with Clustered Aggregation and Modulation)* | 对 **SAM** 的扰动半径进行 **异构客户端感知调制**，并在聚合阶段加入 **异质性加权**，提升 FL 在 **非IID** 环境下的鲁棒性。 | 计算每客户端的异质性得分 → 调整 SAM 半径；聚合时加权。 | 在 CIFAR‑10、Fashion‑MNIST 上的 Dirichlet label skew 实验显示收敛更快、最终准确率提升 1.5%‑2.1%。 |
| *Zero‑Trust Agentic Federated Learning for Secure IIoT Defense Systems* (ZTA‑FL) | 将 **TPM 远程证明** 与 **SHAP 权重聚合** 结合，实现 **零信任** 的联邦入侵检测，抵御 **拜占庭** 与 **对抗** 攻击。 | 1）可信硬件 attestation；2）SHAP‑加权聚合检测异常；3）本地对抗训练。 | 在 Edge‑IIoTset、CIC‑IDS2017、UNSW‑NB15 上，攻击下检测率 93.2%（比 FLAME 高 3.1%），通信开销降低 34%。 |

**趋势解读**  
- **公平性** 与 **隐私** 已不再是分别的独立研究点，而是通过 **子图重叠感知**、**加权聚合**、**层级冻结** 等手段同步考虑。  
- **安全**（零信任）与 **模型鲁棒** 正在通过 **硬件 attestation** 与 **解释性聚合** 进行深度融合，为关键基础设施提供可验证的防御层。  

---

## 4. 图神经网络、结构学习与异构数据融合  

| 论文 | 任务与场景 | 创新方法 | 实验表现 |
|------|------------|----------|----------|
| *Graph Neural Networks with Transformer Fusion of Brain Connectivity Dynamics and Tabular Data for Forecasting Future Tobacco Use* (GNN‑TF) | 跨模态 **功能性 fMRI**（动态图）+ **临床/人口表格** → 预测青少年未来吸烟行为 | **时序感知 GNN** + **Transformer 融合**，对时间顺序进行统一建模；采用 **NCANDA** 长期数据。 | 在多个基线（GCN、MLP、传统 Transformer）上提升 4‑7% 的 ROC‑AUC，验证融合时序图信息的价值。 |
| *FairGFL*（已在前表） | 超大型图联邦学习 | **加权聚合 + 重叠感知正则** | 同上 |
| *Task‑driven Heterophilic Graph Structure Learning* (FgGSL) | 处理 **异质图（标签相邻不相同）** 的节点分类 | **频率导
