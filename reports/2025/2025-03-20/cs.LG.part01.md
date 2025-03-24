# 2025-03-20 · cs.LG · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑20 cs.LG 研究动态报告  

**数据来源**：本日 arXiv cs.LG 分类下共 78 篇论文的标题与摘要（已全文审阅）。  
**编写原则**：所有表述均严格基于摘要内容；不自行推断或补充未出现的信息。专有名词、模型名称、数据集、方法名称均保留原英文。  

---

## 一、热点方向概览  

| 方向 | 涉及篇数 | 关键技术 / 研究问题 | 主要创新点 |
|------|----------|--------------------|------------|
| **大规模 Transformer 与自注意力的通信/计算加速** | 2（[1]、[68]） | 多设备并行、激活稀疏、2:4 硬件稀疏 | **ATTENTION2D** 通过 query 与 key/value 双维度分布式并行实现 5–9× 加速；**2:4 激活稀疏** 利用 Squared‑ReLU 自然稀疏实现 1.3× FFN 加速且无精度损失。|
| **联邦学习（FL）的通信效率、异构数据收敛与公平/隐私权衡** | 6（[9]、[10]、[36]、[38]、[14]、[64]） | 客户端漂移、聚合权重自适应、差分隐私/同态加密、算法公平性 | **FedCET** 只共享单变量、线性收敛；**FedAWA** 用客户端模型更新方向自适应加权；**RESFL** 与 **EMPIRICAL ANALYSIS** 探索隐私‑公平‑效用三者权衡；**FedSAF** 引入注意力消息传递与 Fisher 信息来提升非 IID 场景；**调查**（[64]）揭示研究者在缺失数据处理上的认知缺口。|
| **大语言模型（LLM）推理与偏好对齐** | 5（[5]、[15]、[35]、[52]、[53]） | 过度推理（token 过多）、分布偏移、偏好数据质量、对抗性误导 | **DNR Bench** 评估 RLM 在“避免不必要推理”上的鲁棒性；**InCo‑DPO** 动态平衡 on‑policy 与 off‑policy 偏好数据；**RL‑based 小模型推理**（[35]）展示 1.5B 参数模型在 24h 内实现显著推理提升；**MisFT** 通过误导性微调检验 LLM 是否具备抽象推理机制；**Bezier Distillation** 试图用 Bézier 曲线缓解多 teacher diffusion 知识蒸馏误差累积。|
| **生成模型（Diffusion / Flow / 视频）** | 3（[28]、[51]、[40]） | 判别器引导、噪声搜索、跨尺度 3D 生成 | **Improving Discriminator Guidance** 给出 KL‑最小化的判别器训练目标；**ScalingNoise** 在推理阶段搜索“黄金噪声”提升长视频一致性；**Uni‑3DAR** 统一跨尺度 3D 生成与理解并实现 2–5× 推理速度提升。|
| **图/网络/时空建模** | 9（[11]、[18]、[19]、[31]、[34]、[41]、[70]、[73]、[57]） | 图注意力、图 Transformer、时序对齐、图卷积、路由优化 | **DGAE** 通过 Dirichlet‑Energy 解决稀疏传感器交通状态估计；**On the Limits…** 发现 Graph Transformer 在 NeuroGraph 上优势不明显；**DeCIL** 用去噪收敛映射缓解模仿学习协变量漂移；**Manifold Learning in Metric Spaces** 将 Laplacian 方法推广到非欧几里得度量；**Neural Variable‑Order Fractional DE** 引入可学习的分数阶导数；**XGML** 解释 AD 预测的子图；**ATOM** 用 k‑core 嵌入 + RL 检测 GNN 模型提取攻击；**Ordered Topological Deep Learning** 将 RouteNet 解释为有序拓扑网络；**Efficient ANN‑Guided Distillation** 通过块级替换把 ANN 特征对齐到 SNN。|
| **不确定性与鲁棒性** | 4（[8]、[30]、[39]、[46]） | Aleatoric / Epistemic 区分、噪声适应、后验一致性、量子估计 | **CDRM** 用压缩表示 + Langevin 采样实现不确定性解耦；**Variance‑Aware Noisy Training** 引入噪声 schedule 抗模拟噪声漂移；**Posterior Agreement** 以 PA 理论提供比准确率更具判别性的鲁棒性度量；**HiQ‑Lip** 把量子求解 QUBO 用于 ReLU 网络全局 Lipschitz 常数估计。|
| **跨域/多模态 Foundation Model** | 5（[4]、[54]、[55]、[42]、[45]） | 多模态融合、长序列基因、结构化掩码、人体运动时序 | **Human Mobility Foundation Model** 融合多源时空、LLM 进行跨域迁移；**Chem42 / Gene42** 分别在目标感知配体生成和超长基因序列建模上展示密集注意力；**Structured‑Noise Masked Modeling** 用颜色噪声实现视频/音频自监督掩码；**Locomotor Control Timescales** 揭示视觉/姿态信息在步态预测中的层级时程。|
| **工业/工程特定应用** | 7（[2]、[6]、[13]、[20]、[27]、[29]、[78]） | CFD 初始化、药物‑靶点、WSN 电池管理、机器参数优化、风电出价、真实路由、电机预测维护 | **ML‑based CFD 初始化** 将混合 ML 与潜在流场降低 50% 收敛时间；**Mixture of Synergistic Experts** 处理 DTI 数据/标签稀缺；**Deep‑RL 组电池退化** 实现系统级批量更换；**Bayesian Transfer Learning** 用少量实验迭代在激光切割上找到准最优参数；**Price‑Maker Wind Bidding** 把上下文多臂老虎机转化为在线学习；**RRNCO** 用自适应节点嵌入+偏置解决真实路由的非对称距离；**电机预测维护** 对比多种特征选择+模型的诊断效果。|
| **数据合成与隐私** | 2（[23]、[48]） | Vine Copula 合成、量子 SVM 近似 | **TVineSynth** 通过截断 vine 树实现 DP‑友好合成且保持预测效用；**Probabilistic Quantum SVM** 用 Boltzmann 采样与 CIM 加速并提升二分类准确率。|
| **评估/基准、方法论** | 4（[61]、[62]、[66]、[70]） | 统计功效、RL 重建、邻接梯度、模型提取检测 | **Statistical Analysis for Per‑Instance Evaluation** 给出重复次数下界并自适应调节；**RL‑based 2D Wire‑Frame Reconstruction** 用 curriculum 学习提升几何重建；**Adjoint Backpropagation for Neural FDE** 大幅降低内存；**ATOM** 通过序列 + RL 实时检测 GNN 提取攻击。|

> **总体趋势**  
> 1. **通信/计算效率**：从 Transformer 的两维并行（ATTENTION2D）到激活稀疏、量子/近似求解，研究者正从硬件‑算法协同层面压缩大模型的训练/推理成本。  
> 2. **联邦学习向公平/隐私共赢**：最新工作不再仅关注通信压缩，而是把 **线性收敛**、**自适应聚合权重** 与 **差分隐私/同态加密** 的公平性交叉评估，形成系统化的 **privacy‑fairness‑utility** 框架（RESFL、FedAWA、FedCET、Empirical Study）。  
> 3. **大语言模型的推理与对齐**：出现 **过度推理**（DNR Bench）和 **偏好数据质量/分布偏移**（InCo‑DPO、MisFT）两大痛点，且在资源受限环境下（RL‑enhanced 小模型）仍能取得可观进步。  
> 4. **跨模态/跨域 Foundation Model** 正在突破单一任务壁垒：人类移动、药物‑靶点、基因组、时空运动等多模态数据被统一到 **LLM‑style** 编码器或密集注意力框架中，展示了 **大模型 + 领域知识** 的协同潜力。  
> 5. **不确定性与鲁棒性**：从 CDRM 的 aleatoric/epistemic 解耦，到方差感知噪声训练，再到基于后验一致性的鲁棒性度量，学界正构建更细粒度的风险评估工具。  

---

## 二、代表性工作深度拆解  

### 1. 大模型自注意力的通信‑计算加速  
#### 1.1 ATTENTION2D（[1]）  
- **核心贡献**：在 Self‑Attention 计算中同时沿 **query** 与 **key/value** 两个维度进行并行分布，形成 **二维分布式自注意力**。  
- **方法特点**：不采用近似（如稀疏、低秩），保持原始注意力完整性；通过跨 GPU 的细粒度通信调度，实现 **线性可扩展**（随设备数提升而不出现瓶颈）。  
- **实验场景**：GPT‑3‑like 规模模型（约 175B 参数）在 64 × A100（16 节点）上相较 **Ring Attention** 提升 **5×**；在 64 × H100（64 节点）提升 **9.4×**。  
- **意义**：为超大语言模型在算力受限的集群上提供了 **无近似的高效训练/推理** 路径，降低了通信成本并缓解了显存瓶颈。  

#### 1.2 2:4 激活稀疏（[68]）  
- **核心贡献**：利用 **Squared‑ReLU** 激活天然产生约 2:4（两/四）稀疏模式，将其映射到硬件支持的 **2:4 稀疏**（每 4 元素中 2 为零）进行加速。  
- **实现要点**：在前向和反向传播均使用稀疏化的 FFN，保证 **无精度下降**。  
- **性能**：FFN 计算速度提升 **1.3×**，兼容主流 LLM 训练框架。  

> **趋势解读**：两篇工作分别从 **算法层面**（双维度并行）和 **硬件层面**（激活稀疏）展开，展示了 **端到端** 的加速思路——未来可能出现 “稀疏‑并行‑低精度混合” 的统一框架。  

---

### 2. 联邦学习的通信、收敛与公平/隐私三重平衡  

#### 2.1 FedCET（[9]）  
- **创新点**：受 **NIDS** 启发，仅共享 **一个变量**（而非梯度+漂移校正），在 **异构数据** 场景仍能保证 **线性收敛**。  
- **理论保障**：证明在合适学习率下，算法收敛至全局最优解，且通信量仅为传统方法的 **约 1/3**。  

#### 2.2 FedAWA（[10]）  
- **核心思路**：引入 **客户端向量**（模型更新方向）来动态调节 **聚合权重**，不依赖样本量或额外代理数据。  
- **优势**：对齐本地模型更新与全局优化方向，提升收敛稳定性与最终模型泛化。  

#### 2.3 RESFL（[38]） & 隐私‑公平‑效用实证（[36]）  
- **RESFL**：将 **对抗性隐私去关联层** 与 **基于证据的神经网络** 结合，实现 **隐私泄露率下降 37%**、**公平性差距下降 17%**，并保持目标检测的 mAP。  
- **Empirical Study**：系统比较 **DP、HE、SMC** 在 **MNIST、Fashion‑MNIST、Alzheimer MRI、信用卡欺诈** 四类数据上的 **隐私‑公平‑效用** 权衡，指出 **HE/SMC** 在公平性上明显优于 DP，且 **fairness‑aware 优化器** 可能削弱 DP 的隐私保障。  

#### 2.4 FedSAF（[14]）  
- **技术细节**：在聚合阶段加入 **注意力‑基消息传递** 与 **Fisher 信息矩阵**，并通过 **模型切分** 减少通信/计算成本。  
- **实验**：在胃癌数据集以及 SEED、BOT、FashionMNIST、CIFAR‑10 四个公开数据集上均优于 **FedAMP、FedAvg、FedProx**。  

> **趋势解读**：从最小化通信量的 **算法层**（FedCET）到 **聚合策略自适应**（FedAWA）再到 **隐私‑公平协同设计**（RESFL、Empirical Study），联邦学习正从“降低通信”向“全面系统化”演进，尤其在 **非 IID** 场景下的收敛保证和 **公平性** 评估成为新热点。  

---

### 3. 大语言模型（LLM）推理、对齐与评估  

#### 3.1 DNR Bench（[5]）  
- **目的**：检测 **Reasoning LLM**（RLM）在 **避免不必要生成**（over‑reasoning）上的鲁棒性。  
- **数据**：150 条人类易解却对多数 RLM 具挑战性的 prompts。  
- **发现**：RLM（DeepSeek‑R1、Claude‑3.7‑sonnet 等）平均生成 **70×** 过多的 token，且在 **不需要推理** 的任务上准确度低于非‑reasoning 的 **GPT‑4o**。  

#### 3.2 InCo‑DPO（[15]）  
- **核心**：在 **Direct Preference Optimization** 中同时融合 **on‑policy**（分布一致）和 **off‑policy**（质量高）偏好样本，使用 **动态平衡系数** 抵消分布偏移。  
- **结果**：在 **Alpaca‑Eval 2.0** 与 **Arena‑Hard** 基准上取得 **SOTA win rate 60.8%**（对比 vanilla DPO）。  

#### 3.3 Reinforcement Learning for Small LLMs（[35]）  
- **实验设置**：对 **1.5B 参数 DeepSeek‑R1‑Distill‑Qwen‑1.5B** 在 4× A40 GPU、24 h 预算内使用 **GRPO** 进行 RL 微调。  
- **成果**：在 AMC23（从 63% → 80%）与 AIME24（46.7%）上超过 **o1‑preview**，总训练成本仅 **≈ $42**。  
- **局限**：训练过程出现 **优化不稳定** 与 **序列长度限制
