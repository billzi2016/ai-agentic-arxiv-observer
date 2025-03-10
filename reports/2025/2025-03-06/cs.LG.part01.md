# 2025-03-06 · cs.LG · Part 1/1

> 论文数：76 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑06 cs.LG 研究动态报告  
*共 76 篇论文（第 1/1 部分）*  

> 本报告遵循 **“不捏造、不推断”** 的原则，只基于摘要中的信息进行概括。专有名词、模型、数据集、方法名称均保留原英文形式。为帮助非专业读者，报告在每个方向都加入了简要的科普说明，帮助理解核心贡献与技术细节。

---

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术/方法 | 主要应用/实验场景 |
|------|-------------------|--------------|-------------------|
| 超参数调优与快速训练 | 1 | NAdamW 超参数列表、预先搜索的 “hyper‑parameter lists” | AlgoPerf 训练基准，5 次以内的调优预算 |
| 联邦学习（FL）与隐私保护 | 2, 6, 7, 21, 30, 41, 45, 61, 63 | 生成式全局合成数据 (FedLoG)、延迟梯度异步更新 (AUDG、PSURDG)、差分隐私重叠组学习 (DPOGL)、一次性聚类 (OCFL)、浏览器交互工具 (InFL‑UX)、类‑感知梯度屏蔽、跨租户 Split‑FL 激励 (PRINCE) | 图数据、异构边缘设备、跨组织医疗、时空预测、Web 代理 |
| 强化学习（RL）与模型‑基学习 | 8, 40, 64, 67 | 权重轨迹建模 (TIPL)、对比预测编码的 Transformer 世界模型 (TWISTER)、能量引导流匹配 (EFM)、自动机条件嵌入 | 连续控制、Atari 100k、离线 RL、自动机‑条件化 RL |
| 多任务学习（MTL）与持续优化 | 4, 24, 50, 53 | 对称传送 (COST)、合成经验重放 (DRAGO)、无缓冲持续学习 (NFL)、动态基准 (CLDyB) | 多任务视觉、模型‑基 RL、图像增量学习 |
| 基础模型与跨域/时间序列 | 12, 34, 51, 56, 58, 63, 66 | 通用时间序列 Transformer (TimeFound)、Biomolecular Interaction Transformer (BIT)、几何神经算子 (GNP)、层级熵量化 (EWQ)、超参数尺度法则 (Step Law)、路由器鲁棒性分析 (MoE CPT) | 多领域时间序列、药物发现、点云几何、LLM 量化、LLM 预训练、MoE 继续预训练 |
| 大语言模型 (LLM) 与游戏/安全 | 10, 31, 42, 43, 62, 65, 66 | LLM‑驱动的 Minimax (PokéChamp)、零样本因果推断、难度自适应慢思考 (DAST)、安全评估元评估 (Know Thy Judge)、大模型剪枝 (Wanda++)、MoE 路由鲁棒性 | Pokémon 对战、因果结构推断、推理成本控制、LLM 安全评估、模型压缩 |
| 结构化/带约束的 Bandits | 3 | 贪婪算法的渐进成功/失败条件、部分可辨识性 | 通用结构化 Bandits、上下文 Bandits、交互式决策 |
| 行业/工程应用的机器学习 | 5, 9, 13, 26, 36, 48, 60, 72, 73, 75, 76 | 热点温度预测、云计算能耗预测、糖尿病预测、频率跳变同步、二分类不平衡评价、三体问题 PINN、雷达异常检测、无晴空模型太阳辐射预报、能源情景生成、精神疾病/社交媒体心理健康检测 | HBM 芯片、数据中心、公共卫生、卫星通信、网络安全、天体物理、医学影像 |
| 生成模型与数据蒸馏 | 33, 55, 68, 71, 73, 74 | 通过基础模型蒸馏的 scRNA‑seq 数据蒸馏 (scDD)、条件独立扩散 (CoInD)、随机向量功能层 (R²KM)、二分图概念学习 (BicliqueEncoder)、改进的条件扩散场景生成、检索增强时间序列预测 (TS‑RAG) | 生物信息、图像分类、链路预测、能源场景、时间序列 |
| 可解释/因果模型 | 14, 28, 44, 46, 48, 59 | 混合似然 GP、离线解释模型 (Poem)、动态图解释搜索 (STX‑Search)、因果可靠概念瓶颈 (C²BMs)、物理信息网络 (PINN)、动力学正则化 | 人机交互、图像解释、动态图网络、因果推断、天体力学 |
| 理论/算法分析 | 19, 20, 29, 57, 58, 60, 69, 70, 71, 72 | MDP 几何再分析、量子‑灵感 RL、统计鲁棒 WDRO、无标签提升的 Agnostic Boosting、超参数尺度法则、能量‑引导流、神经可加模型工具箱、空间聚类 GNN 框架、双侧图链接预测、无晴空太阳辐射预测 | MDP 收敛、RL 不确定性、鲁棒优化、Boosting 理论、LLM 训练、雷达检测、可解释工具、城市空间分析等 |

> **趋势**：  
> 1. **联邦学习** 继续向 **异构、延迟、隐私** 多维度深入，出现了**合成全局数据**、**延迟梯度复用**、**多租户激励机制**等创新。  
> 2. **基础模型** 正在从单一模态拓展至 **跨域、跨结构**（如 BIT、GNP），并伴随 **大规模超参数标定（Step Law）**、**量化/剪枝** 的部署需求。  
> 3. **强化学习** 与 **生成模型** 的交叉（如 TIPL、TWISTER、EFM）展示了把 **学习动态视为可建模序列** 的新思路。  
> 4. **可解释性** 与 **因果可靠性** 成为模型可信度提升的关键，混合似然 GP、概念瓶颈、因果结构评估等方法在实际任务中逐步落地。  
> 5. **行业落地** 继续渗透：从 **高功率芯片热管理** 到 **能源消耗预测** 再到 **精神健康检测**，显示机器学习在高维、稀疏、时变数据上的适配能力在提升。

下面对每篇论文作 **核心贡献、方法特点、任务场景、实验对象** 的详细阐述，并在同一方向内首先给出共性概括，再对每篇的独到亮点进行区分。

---

## Ⅱ. 详细论文梳理  

### 1️⃣ 超参数调优与快速训练  
**[1] Training neural networks faster with minimal tuning using pre‑computed lists of hyperparameters for NAdamW**  
- **核心贡献**：基于 **AlgoPerf: Training Algorithms** 基准，在大规模工作负载上系统性搜索得到 **NAdamW** 的高质量超参数列表。列表覆盖 **学习率、weight decay、label smoothing、dropout** 等常用调节项，并兼容 **5 次或更少的调参预算**。  
- **方法特点**：不同于传统 Bayesian Optimization，仅利用 **有序超参列表**（order‑preserving）直接挑选，在 **held‑out** 工作负载上仍保持强鲁棒性，且在同等预算下超越单维学习率/weight‑decay 扫描以及离线 BO。  
- **任务场景**：深度学习模型的常规训练（图像、文本等），尤其在 **资源受限** 环境（小型实验室、嵌入式平台）下需要“一键调参”。  
- **实验对象**：AlgoPerf 基准的若干真实任务，报告在 **未用于构造列表的工作负载** 上的验证结果。

---

### 2️⃣ 联邦学习、群组学习与隐私保护  

#### 共性概括  
- **核心挑战**：**数据异构、通信延迟、隐私泄漏** 以及 **多租户/跨组织协作**。  
- **技术手段**：生成 **全局合成数据**、**延迟梯度复用**、**差分隐私噪声**、**无需元数据的聚合**、**激励机制**、**一次性聚类**，以及 **浏览器端交互**。  
- **实验评估**：大多数论文在 **公开 FL 基准**（如 FEMNIST、CIFAR‑10）或 **真实医疗/交通时空数据** 上进行对比，展示 **收敛速度、泛化性能、隐私/安全度量** 的提升。

| 编号 | 论文标题 | 创新方法 | 关键实验/数据 |
|------|----------|----------|----------------|
| **[2]** | Subgraph Federated Learning for Local Generalization (FedLoG) | 在各客户端之间 **condense reliable class‑wise representations + structural info**，生成 **global synthetic data** 用于本地模型再训练，缓解 **local overfitting** | 多客户端图数据实验，FedLoG 在设定的 “未见标签分布” 评测中优于基线 |
| **[6]** | The Impact Analysis of Delays in Asynchronous Federated Learning with Data Heterogeneity for Edge Intelligence | 提出 **AUDG**（Asynchronous Updates with Delayed Gradients） 与 **PSURDG**（Pseudo‑synchronous Updates by Reusing Delayed Gradients），理论分析 **heterogeneity × delay** 交互对收敛的影响 | 通过 **理论收敛证明 + 仿真** 验证：仅丢弃延迟梯度不一定提升性能 |
| **[7]** | Controlled privacy leakage propagation throughout overlapping grouped learning (DPOGL) | **差分隐私 + 重叠分组**；定义 **propagation delay** 与 **信息退化** 两大隐私泄露度量，在 **honest‑but‑curious** 设置下给出严格隐私保证 | 实验在 **多组交叉** 场景下比较隐私/效用 trade‑off，展示优于标准 FL |
| **[21]** | One‑Shot Clustering for Federated Learning (OCFL) | 基于 **cosine similarity of client gradients** 与 **temperature‑driven convergence detection** 自动判断 **何时进行聚类**，实现 **一次性 (one‑shot) 聚类** | 超过 **30 种任务 + 3 数据集** 的实验，表明无需手动调参即可完成 **Clustered FL** |
| **[30]** | InFL‑UX: A Toolkit for Web‑Based Interactive Federated Learning | **浏览器端** 联邦学习原型，用户可 **上传数据、定义标签**，模型在前端 **直接协同训练**。区别于后端仿真框架，突出 **交互性、易用性** | 演示在 **图像分类** 场景中多设备协同，验证了 **端到端交互** 的可行性 |
| **[41]** | Privacy Preserving and Robust Aggregation for Cross‑Silo Federated Learning in Non‑IID Settings | **class‑aware gradient masking**：仅使用梯度信息，彻底去除 **客户端样本量元数据**，提升 **隐私** 与 **抗非 IID**/**后门** 能力 | 在 **跨平台非 IID** 数据集上与 FedAvg、其他鲁棒聚合对比，显示显著提升 |
| **[45]** | Federated Dynamic Modeling and Learning for Spatiotemporal Data Forecasting | 将 **GRU → LSTM** 替换加强长期依赖，加入 **Client‑Side Validation (CSV)**：在每轮聚合前本地验证最新全局参数，只有表现更好的更新才被接受 | 在 **多模态交通需求** 与 **城市 OD 矩阵** 实验中显著提升预测精度 |
| **[61]** | Federated Inverse Probability Treatment Weighting for Individual Treatment Effect Estimation | 将 **IPTW** 迁移到 **联邦** 环境：在 **全局 & 本地** 两层强制 **协变量‑处理独立性**，解决医疗数据 **隐私** 与 **混杂偏** | 在 **eICU** 真实重症监护数据上评估机械通气对生存率的 ITE，优于 SOTA 方法 |
| **[63]** | Incentivizing Multi‑Tenant Split Federated Learning for Foundation Models at the Network Edge (PRINCE) | **价格激励机制** + **全局偏差消除聚合** + **设备贡献度收敛界**；将 **多租户 SFL** 看成 **拥塞博弈**，求 **Stackelberg 均衡** 来决定激励 | 四类 SFL 租户（ViT、BERT、Whisper、LLaMA）实验，Fine‑tuning 速度提升 **3.07×** |

#### 亮点对比  
- **FedLoG**（[2]）强调整 **结构化全局合成数据** 对抗 **本地标签分布漂移**。  
- **AUDG/PSURDG**（[6]）重点在 **延迟梯度的复用 vs 丢弃**，提供 **理论误差定义**。  
- **DPOGL**（[7]）针对 **重叠分组** 场景给出 **两层隐私传播模型**，在 **推导** 上更为严密。  
- **OCFL**（[21]）实现 **一次性自动聚类**，无需人为设定聚类时间点。  
- **InFL‑UX**（[30]）是 **前端交互** 的首次探索，降低了研究者对 FL 基础设施的门槛。  
- **PRINCE**（[63]）把 **经济激励** 与 **技术聚合** 融合，适配 **多租户 SFL** 场景，这在已有 FL 研究中尚属首次。

---

### 3️⃣ 强化学习与模型‑基学习  

| 编号 | 题目 | 方法核心 | 任务/实验 |
|------|------|----------|-----------|
| **[8]** | Can We Optimize Deep RL Policy Weights as Trajectory Modeling? | 将 **policy 网络权重轨迹** 当作 **序列数据**
