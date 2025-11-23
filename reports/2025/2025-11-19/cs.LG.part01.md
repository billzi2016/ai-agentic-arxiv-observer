# 2025-11-19 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑19  cs.LG（机器学习）每日研究动态报告**  
*共 63 篇论文（第 1/1 部分）*  

---

## 1️⃣ 本日热点方向概览  

| 序号 | 方向 | 涉及论文（标题编号） | 关键技术/模型 |
|------|------|----------------------|--------------|
| 🔹 | **时序建模·预测·异常检测** | 1、6、13、28、32、35、36、47、55、58、62 | GraphCast、Fourier‑KAN‑Mamba、Diffusion、Stacking、Transformer‑Attention、Dual‑Path VAE、Multi‑layer Stacking、Attention‑based OCP、RectiCast、Trapezoidal Fusion |
| 🔹 | **图神经网络·图注意力·量子化** | 14、17、25、26、38、41 | Q‑GAT、QGNN、KrawtchoukNet、LaguerreNet、On‑Demand Sampling、Continual RL for CPS |
| 🔹 | **大语言模型（LLM）自检·强化学习·多任务** | 10、16、18、21、22、31、44、51、54、55、57、61 | GRPO‑Verif、ATPO、EntroPIC、GRPO‑RM、SNAP、PIECE、CD‑DPO、Convex OT‑Speculative Sampling、DiffuMamba、RectiCast、LLM‑bootstrapped RL、M2KT |
| 🔹 | **医学影像·病理/生理预测·解释性** | 4、5、32、48、56、57、59 | Temporal‑Fusion‑Attention, 多实例学习 (TDAM‑CRC), EVA‑Net, Clinical Transformer, AF‑SMOTE |
| 🔹 | **生成模型·扩散·神经场·分子/药物设计** | 52、54、55、60、62、63 | FuncBind (Neural Fields), DiffuMamba, RectiCast (also time‑series), PocketLLM, TTF, VoxCap |
| 🔹 | **低位量化·硬件感知部署** | 8、23、43、49、50 | Bayesian Online Learning, Quant‑Trim, Quant‑aware RL, Gaussian‑Mixture Quantization, GLOBE (PDE surrogate) |
| 🔹 | **强化学习与控制‑物理系统** | 19、40、42、45、46、48、53 | PVTD3 (dual‑delay DDPG), CODE, Walrus, TopoReformer, Model‑Margin‑Noise theory, Clinical Transformer, AccelOpt |
| 🔹 | **跨模态/多视角学习·主动学习·联邦学习** | 11、30、34、37、38、41、58、65（未出现） | Cross‑Modal Consistency‑AL, Counterfactual Importance Distribution (CID), Tabular ICL layer analysis, NTK‑Guided Implicit Neural Teaching, Sample‑Adaptivity Tradeoff, FairEnergy, Enhanced Federated Deep Multi‑View Clustering |

> **趋势提示**：本日论文呈现出三大宏观趋势  
1. **全谱时序方法的融合**——从纯Transformer、Mamba到Fourier‑KAN混合、双路径VAE，研究者在“捕捉慢漂移+快突发”上投入大量创新。  
2. **图‑量子‑高效计算**——量子电路与图注意力结合（Q‑GAT、QGNN）以及稀疏矩阵加速（自组织映射）显示出在大规模网络优化、无线功率分配等场景的突破潜力。  
3. **LLM‑自验证与RL闭环**——GRPO‑Verif、ATPO、EntroPIC 等工作把**自我校验、熵调控、步级梯度重分配**引入LLM推理与强化学习，标志着从“生成‑优化”向“生成‑校验‑迭代”转型。

下面按方向展开，分别阐述 **共性要点** 与 **每篇论文的独特贡献**。

---

## 2️⃣ 时序建模·预测·异常检测  

### 2.1 方向共性与新兴趋势  

| 共性 | 说明 |
|------|------|
| **多尺度特征抽取**：多数工作使用 **频域/时域混合**（Fourier、KAN、Mamba、双路径VAE）或 **层级堆叠**（Stacking、Multi‑layer Stack）来同时捕捉慢速趋势与快速异常。 |
| **物理/业务驱动的辅助信息**：IonCast 融合物理驱动因子，Semiconductor‑Trend 通过情感分析加入事件干预，RectiCast 用 Flow‑Matching 矫正分布漂移。 |
| **少样本/异常合成**：FaultDiffusion 用 **diffusion+正负差适配器** 生成少数故障序列；AF‑SMOTE 用 **对抗过滤** 合成极度不平衡的医学标签。 |
| **评估基准**：MSL/SMAP/SWaT、MIT‑DB、AFDB、SMD、MSL、SMAP、SWaT、Douyin LTV、MIMIC‑IV 等多元化数据集，显示研究关注 **工业监测、金融/广告、医疗、气象** 多领域。 |
| **可解释/可部署性**：STREAM‑VAE、EVA‑Net、SNAP、ATPO 均提供 **推理时可解释的置信度/异常分数**，并兼顾 **实时性**（如 SNAP 仅使用 1% 数据）。 |

### 2.2 论文逐篇亮点  

| 编号 | 题目 | 主要贡献 / 方法 | 任务 / 数据 |
|------|------|------------------|--------------|
| **[1] IonCast** | 基于 **GraphCast** 的离子层电电子含量（TEC）全球预测模型 | - 利用 **图‑时空学习** 融合多源观测（卫星、地面站等）<br>- 在风暴/安静期均优于持久化基线 | 全球 TEC 数据集（含风暴时段） |
| **[6] Fourier‑KAN‑Mamba** | 将 **Fourier 层 + Kolmogorov‑Arnold Networks (KAN) + Mamba** 融合用于 **时间序列异常检测** | - 多尺度频率特征 + 强非线性表示 + 状态空间门控<br>- 在 **MSL、SMAP、SWaT** 上显著领先 | 工业异常检测三大基准 |
| **[13] FaultDiffusion** | **Few‑shot 故障时间序列生成**：正负差适配器 + 多样性 loss | - 预训练正常序列 → 差分建模故障域<br>- 通过 **inter‑sample difference** 防止模式崩塌 | 少样本工控故障数据集（对比传统 GAN/Diffusion） |
| **[28] Multi‑layer Stack Ensembles** | 对 **时间序列预测** 进行 **33 种集成** 实验，提出 **多层堆叠框架** | - 证明 **stacking** 在大多数场景提升精度<br>- 多层堆叠能够融合不同 stacker 的优势 | 50 真实业务数据集（金融、能源、零售） |
| **[32] EVA‑Net** | **可解释的脑龄异常检测**：稀疏注意力 Transformer + 变分信息瓶颈 + 连续原型网络 | - 从 **1297 例健康 EEG** 学习健康老化流形<br>- 在 **27 例 MCI/AD** 上检测显著异常 | EEG 脑龄预测（健康 vs 病理） |
| **[35] TSFM In‑Context Classification** | 使用 **时间序列基础模型（TSFM）** 进行 **轴承健康状态分类**，**无需微调** | - 通过 **prompt** 将频域参考信号转为伪时序；模型直接输出类概率<br>- 展示 **模型即服务（MaaS）** 潜力 | 轴承振动数据（伪时序转化） |
| **[36] FairEnergy** | **公平‑能效联合优化** 的联邦学习框架 | - 引入 **贡献分数（更新幅度 + 压缩率）** 进入设备选择、带宽分配、压缩层级的混合整数规划<br>- 通过 Lagrangian 分解实现 **79% 能耗削减** | 非IID 医疗/金融模拟数据 |
| **[47] Attention‑based Feature OCP** | **特征空间+注意力权重** 的 **在线共形预测**（AFOCP） | - 在特征层构造非共形分数，显著压缩预测区间<br>- 注意力模块自适应加权历史样本，以应对非平稳 | 合成 & 真实时序数据集（金融、气象） |
| **[55] RectiCast** | **双阶段** 的 **降水 Nowcasting**：先校正均值漂移再生成局部噪声 | - 使用 **Flow‑Matching** 学习分布漂移（Rectifier）<br>- 相比同类**双层**模型提升 **多指标 5‑10%** | 两套雷达降水数据（中国/美国） |
| **[58] Enhanced Federated Deep Multi‑View Clustering** | 解决 **视图不完整+聚合不确定** 的 **联邦多视图聚类** | - 层次对比融合缓解视图冲突<br>- 自适应漂移模块通过全局‑局部原型对齐抑制聚合噪声 | 多视图医学/遥感聚类基准 |
| **[62] TTF** | 为 **抖音 LTV 预测** 设计的 **梯形时序融合框架** | - 梯形模块解决 **多渠道、非对齐、短输入长输出**（SILO）<br>- 多塔结构 MT‑FusionNet 提升 **点位 MAPE‑4.3%**、**整体 MAPE‑3.2%** | 抖音渠道 LTV 数据（数千万用户） |

> **小结**：本方向的核心竞争点在于 **如何在稀缺或极度不平衡的时序数据上实现高效特征抽取、少样本生成、以及分布漂移校正**。从 **物理驱动图时空**（IonCast）到 **频域‑非线性‑状态空间混合**（Fourier‑KAN‑Mamba），再到 **少样本合成‑对抗过滤**（AF‑SMOTE、FaultDiffusion），呈现出 **多模态信息、概率校正、生成式增强** 的全谱进化。

---

## 3️⃣ 图神经网络·量子化·高效计算  

### 3.1 方向共性  

* **参数压缩 vs 表达力**：Q‑GAT、QGNN 通过 **参数化量子电路（PQCs）** 替代 MLP 读出层，显著削减参数量（>50%）且保持或提升性能。  
* **稀疏矩阵算法**：Novel sparse‑matrix multiplication（[9]）使得 **整个 Medline** 数据库可用于自组织映射（SOM），突破了存储瓶颈。  
* **高阶多项式滤波**：**KrawtchoukNet** 与 **LaguerreNet** 通过**自适应有界/连续多项式** 同时解决 **异质图** 与 **过平滑** 问题，展示了 **统一滤波** 的新范式。  
* **采样效率**：On‑Demand Sampling（[38]）提出 **样本‑适配性权衡** 的理论框架，说明 **轮数** 与 **样本量** 的根本关系，对大规模分布式学习具有指导意义。  

### 3.2 论文逐篇亮点  

| 编号 | 题目 | 关键技术 | 任务/实验 |
|------|------|----------|-----------|
| **[14] Vehicle Routing via Q‑GAT** | 在 **深度强化学习** 中引入 **Quantum Graph Attention Network (Q‑GAT)**，使用 **PQC** 替换 MLP 读出 | - 参数量削减 50%+<br>- PPO + greedy 解码<br>- 在 VRP 基准上 **成本下降 ~5%**、收敛更快 | 物流车辆路径优化 |
| **[17] D2D Power Allocation via QGNN** | 完全 **量子图神经网络**（QGNN） 的 **消息传递** 使用 **PQCs**，实现 **D2D** 功率控制 | - 与经典 GNN 同等性能<br>- 参数更少、并行度更高（NISQ 兼容） | D2D 通信 SINR 最大化 |
| **[25] KrawtchoukNet** | 基于 **离散 Krawtchouk 多项式** 的 **有界递推系数**，实现 **自适应谱响应** | - 固定域 N=20，防止 **过平滑**<br>- 学习形状参数 *p* 适配 **异质图** | 异质图基准 Texas、Cornell 等 |
| **[26] LaguerreNet** | **连续 Laguerre 多项式** + **LayerNorm** 稳定化，解决 **系数无界** 的数值爆炸 | - 同样在 **异质图** 中 SOTA<br>- 在 K=10 时依然稳健 | 同上 |
| **[9] Sparse Matrix Algorithm for SOM** | 新的 **稀疏矩阵乘法** 使得 **Self‑Organizing Map** 能在整个 **Medline** 数据库上运行 | - 将映射规模从数万提升至 **完整医学文献**<br>- 支持 **增量更新** | 医学文献知识图谱 |
| **[38] Sample‑Adaptivity Tradeoff** | 给出 **On‑Demand Sampling** 的 **样本‑轮数** 理论下界，并提出 **OODS** 框架 | - 在 **agnostic** 场景下提出 **\~O((d+k)/ε²)** 样本复杂度，轮数 **\~O(√k)**<br>- 证明 **子多项式轮数** 需要新技术 | 多分布学习理论 |
| **[41] Continual RL for CPS** | 对 **持续强化学习**（CRL）在 **自动泊车** 场景的实验性分析，指出 **灾难性遗忘、超参数敏感** 等瓶颈 | - PPO 连续学习四种泊车角度<br>- 提出 **跨学科** 研究需求 | 自动驾驶停车任务 |

> **小结**：**量子化图神经网络** 与 **高阶自适应多项式滤波** 成为提升 **大规模图结构** 计算效率的两大技术路线；**稀疏矩阵算法** 为 **知识映射** 提供了突破口；**采样理论** 为 **分布式学习** 提供了底层保障。

---

## 4️⃣ 大语言模型（LLM）自检、强化学习与多任务  

### 4.1 方向共性  

| 共性要点 | 说明 |
|----------|------|
| **统一目标函数**：GRPO‑Verif 把 **解答生成 + 自检** 合并为单一 loss，展示了 **多任务统一** 的可行性。 |
| **步级梯度再分配**：ATPO 通过 **动态识别 “混乱区间”**（高不确定性步）重新分配 RL 梯度，提升推理成功率。 |
| **熵稳态控制**：EntroPIC 引入 **比例‑积分（PI）控制** 动态调节正负样本的 loss 系数，使 LLM 在 RL 训练中保持 **探索熵** 稳定。 |
| **RL 与模型微调的桥接**：GRPO‑RM 将 **组相对策略优化（GRPO）** 迁移到 **表征模型**（非生成）上，证明 **RL‑驱动微调** 能够适配不同模型任务。 |
| **低延迟 TTA**：SN
