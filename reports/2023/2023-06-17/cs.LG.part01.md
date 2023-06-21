# 2023-06-17 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑17  cs.LG 研究动态报告  

（共计 21 篇论文，涵盖强化学习、联邦学习、图神经网络、医疗预测、时序异常检测、物理驱动机器学习、鲁棒训练等多个前沿方向）

---

## 一、热点方向概览

| 方向 | 关键议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **强化学习（RL）及其理论‑实践桥接** | ① 高效探索与样本利用 ② 高维策略学习的理论分析 ③ 结合启发式/逆向学习 | 1、3、4、18、19 |
| **联邦学习（FL）与跨域少样本** | ① 少样本（few‑shot）客户端学习 ② 联邦图神经网络安全（后门） ③ 边缘计算中无线干扰的影响 | 2、7、16、20 |
| **图结构学习 & 图神经网络（GNN）** | ① 自动学习更优图结构 ② 基准化评估 ③ 迁移与通用性 | 5、16 |
| **医疗/健康预测的生存分析** | 用 **survival‑machine‑learning** 预测阿尔茨海默症、痴呆等长期风险 | 9、10、11 |
| **时序异常检测 & 表示学习** | 对比学习+双注意力提升异常判别能力 | 15 |
| **物理驱动与可解释的微分方程学习** | Universal Differential Equations、Fokker–Planck 逆强化学习 | 12、19 |
| **可证鲁棒性训练（IBP）** | 理论解释为何 **Interval Bound Propagation** 在实际中优势显著 | 21 |
| **跨学科应用** | 可再生能源（PV）功率预测、写作支持系统、过程挖掘 | 17、8、14 |
| **自适应/噪声自适应优化** | 对噪声、梯度尺度、非光滑目标的自适应算法 | 4 |

下面对每个方向进行更细致的梳理，先概述共性，再逐篇展开核心贡献、方法细节及实验场景。

---

## 二、强化学习（RL）及其理论‑实践桥接

### 1. 共性趋势
- **样本效率提升**：多数工作通过 **专家示范/启发式** 或 **多源黑盒专家** 的信息，主动决定何时、何地采样，以降低纯探索成本。  
- **高维策略理论**：通过解析或近似 **ODE** 描述学习过程，提供学习率、难度调度的最优策略，帮助解释深度 RL 的收敛行为。  
- **对非光滑或噪声环境的适应**：提出 **噪声自适应**、**Scale‑free**、**SignSGD** 的改进，以在不依赖梯度裁剪的情况下保持收敛速度。  

### 2. 代表性工作

| 编号 | 题目 & 关键方法 | 主要贡献 |
|------|----------------|----------|
| **1** | *Vanishing Bias Heuristic‑guided Reinforcement Learning Algorithm* | 在 **LunarLander** 环境中，先用 **Q‑Learning / SARSA / MC / tiling‑coding** 等经典算法作基线，再实现 **DQN / Double DQN / Clipped DQN**。提出 **Heuristic RL**：在训练早期引入人类启发式策略，引导探索同时通过 **偏差消除**（vanishing bias）机制防止长期依赖人类偏见。实验表明该方法在 LunarLander 上获得更快收敛与更高成功率。 |
| **3** | *Active Policy Improvement from Multiple Black‑box Oracles*（MAPS / MAPS‑SE） | 设想现实中只有 **多个次优黑箱专家**（非统一最优）。提出 **MAPS**：在每一步主动挑选最有价值的专家并更新 **价值函数**；**MAPS‑SE** 进一步加入 **主动状态探索准则**，决定在哪些状态进行探索。理论上证明样本复杂度更低，实验在 **DeepMind Control Suite** 多任务上显著加速策略学习。 |
| **4** | *Adaptive Strategies in Non‑convex Optimization*（噪声自适应、Scale‑free、Generalized SignSGD） | ① 设计 **噪声自适应** 随机梯度算法，无需事前知道噪声尺度即可达到近最优收敛率；② 提出 **Scale‑free** 方法，自动适配各坐标梯度尺度，克服不使用 **BatchNorm** 时的训练不稳；③ 在 **relaxed smoothness**（无界光滑）假设下，证明 **Generalized SignSGD** 能匹配 **SGD + gradient clipping** 的最优速率，且无需显式裁剪，实验对比 **Adam**、**AdamW** 等优化器表现更好。 |
| **18** | *The RL Perceptron: Generalisation Dynamics of Policy Learning in High Dimensions* | 构建可解析的 **高维 RL 感知器模型**，把策略学习映射为一组 **常微分方程（ODE）**；基于该模型推导 **学习率** 与 **任务难度**（reward baseline） 的最优调度（类似 **curriculum learning**）。发现 **稀疏奖励** 会导致学习延迟，且 **奖励严格度** 决定 **速度‑准确度** 权衡。实验证实在 **Procgen** “Bossfight” 与 **ALE Pong** 中出现相同权衡。 |
| **19** | *FP‑IRL: Fokker–Planck Inverse Reinforcement Learning* | 将 **MDP** 与 **Fokker–Planck 方程** 建模关联，以 **变分系统辨识** 同时推断 **奖励函数** 与 **状态转移**（即使转移函数不可观测）。该方法在 **Mountain Car** 以及合成基准上实现高质量奖励恢复，且保留 **物理可解释性** 与 **计算效率**。 |

### 3. 趋势解读
- **主动选择专家/状态** 正在取代传统的“从所有专家中平均”做法，导致探索成本大幅下降。  
- **理论分析与“可解释的学习动力学”** 正快速发展，能够为大规模深度 RL 提供经验法则（如学习率调度）。  
- **噪声与梯度尺度自适应** 已成为优化器设计的关键，未来可能与 **自适应学习率**（Adam 系）深度融合，形成更稳健的训练框架。

---

## 三、联邦学习（FL）与跨域少样本 / 安全

### 1. 共性趋势
- **少样本客户端**：在真实 FL 场景下，部分设备数据稀疏；需要 **全局模型** 与 **本地少样本学习** 的协同。  
- **通信与干扰**：无线 **over‑the‑air aggregation** 带来 **干扰**（正负两面），对模型收敛与隐私产生双重影响。  
- **安全风险**：**后门攻击** 在 **FedGNN** 环境下更为隐蔽，需要系统化 **benchmark** 与因素解析。  

### 2. 代表性工作

| 编号 | 题目 & 关键方法 | 主要贡献 |
|------|----------------|----------|
| **2** | *Federated Few‑shot Learning*（F2L） | 首次系统化 **联邦少样本学习**（federated few‑shot），指出 **全局数据方差** 与 **本地数据不足** 为两大瓶颈。提出 **双模型框架**：全局模型与本地少样本适配模型分别更新，配合专门的训练策略（如 **元学习‑式梯度聚合**）。在 **新闻文本** 与 **图像** 四大数据集上显著超越基线。代码已公开。 |
| **7** | *Edge Intelligence Over the Air: Two Faces of Interference in Federated Learning* | 对 **过空气（over‑the‑air）联邦学习** 中 **干扰的正负效应** 进行系统综述：正面包括 **聚合加速、硬件成本降低、隐私增强**；负面涉及 **信号噪声、信道衰落** 对梯度估计的偏差。提出若干 **干扰感知调度** 与 **功率控制** 研究方向，指明未来需要 **干扰‑感知的学习协议**。 |
| **16** | *Bkd‑FedGNN: A Benchmark for Classification Backdoor Attacks on Federated Graph Neural Network* | 构建 **FedGNN 后门攻击基准**，将攻击分解为 **触发器生成** 与 **注入** 两步，覆盖 **节点层** 与 **图层** 两类任务。系统化评估 **13 项关键因素**（如分布差异、攻击者数量、触发器大小等）在 **13*13=169** 种配置下的影响，累计 **>8,000** 次实验，提供首个 **全景式安全评估**。 |
| **20** | *Federated Learning Based Distributed Localization of False Data Injection Attacks on Smart Grids* | 将 **FDIA（假数据注入攻击）** 检测与定位任务通过 **联邦学习** 与 **混合 GNN‑LSTM** 架构实现：GNN 捕获电网 **拓扑关联**，LSTM 捕捉 **时间序列** 特征。实验在 **IEEE 57/118/300** 节点系统与真实负荷数据上验证，展示在 **保持数据隐私** 前提下的高检测/定位精度。 |

### 3. 趋势解读
- **少样本联邦学习** 与 **元学习** 正在融合，目标是让全局模型在 **极端数据匮乏** 的客户端上仍具备可用性。  
- **无线干扰的双刃剑特性** 促使研究者寻找 **干扰利用（exploiting interference）** 与 **干扰抑制** 的平衡方案，尤其在 **模拟聚合（AirComp）** 场景。  
- **安全基准化** 如 **Bkd‑FedGNN** 为 **后门防御** 的评估提供统一实验平台，预计会推动针对 **图结构联邦学习** 的防御技术（如 **鲁棒聚合、可信评估**）快速发展。

---

## 四、图结构学习（GSL）与图神经网络（GNN）安全

### 1. 共性趋势
- **统一基准** 需求日益迫切，过去不同论文使用的 **数据处理、划分** 不一致导致 **结果不可比**。  
- **结构学习的有效性** 仍有争议：在多数数据集上，**端到端 GNN** 与 **手工图** 的性能相当，甚至 **无显著提升**。  
- **结构的可迁移性**：学习到的图结构往往能够在不同 **GNN 架构** 上保持性能，暗示 **结构本身** 具备一定 **泛化能力**。  

### 2. 代表性工作

| 编号 | 题目 & 关键方法 | 主要贡献 |
|------|----------------|----------|
| **5** | *OpenGSL: A Comprehensive Benchmark for Graph Structure Learning* | 首个 **OpenGSL** 基准库，统一 **数据预处理、划分策略**，系统评估 **12+** 主流 GSL 方法在 **Cora、Citeseer、Pubmed** 等常用图数据集上的表现。实验发现：① 现有 GSL 方法 **并未普遍超越** 原始 GNN；② **结构同质性（homophily）** 与任务表现 **不强相关**；③ 学得的结构在 **不同 GNN** 上迁移时仍保留优势，尽管计算/存储开销较大。 |
| **16**（已在联邦学习章节出现） | *Bkd‑FedGNN* | 重点在 **安全** 视角评估 GSL 与 FedGNN 的脆弱性，补足了 GSL 领域安全评估的空白。 |

### 3. 趋势解读
- **基准化** 将成为推动 GSL 前进的关键，研究者需要在 **统一实验管线** 下展示真实增益。  
- 未来研究可能聚焦 **效率提升**（如 **稀疏结构**, **低秩近似**）以及 **结构解释性**，帮助理解为何在某些任务上结构学习不升效。

---

## 五、医疗/健康预测的生存分析（Survival Machine Learning）

### 1. 共性趋势
- 传统 **分类/回归** 只能给出 “是否患病”，而 **生存分析** 能预测 **风险随时间的演变**，更符合临床需求。  
- 将 **机器学习模型**（如 **Random Forest**, **Elastic Net**） 与 **Cox** 等传统统计模型相结合，提升 **C‑Index** 与 **稳定性**。  

### 2. 代表性工作

| 编号 | 题目 & 关键方法 | 主要贡献 |
|------|----------------|----------|
| **9** | *Predicting Alzheimer’s Disease Diagnosis Risk over Time with Survival Machine Learning on the ADNI Cohort* | 采用 **生存机器学习**（具体模型未指明，但实现了 **C‑Index=0.86**）对 **ADNI** 数据预测 **认知恶化时间**，展示了时间‑风险预测的可行性。 |
| **10** | *Predicting Risk of Dementia with Survival Machine Learning and Statistical Methods: Results on the English Longitudinal Study of Ageing* | 对 **ELSA** 队列使用 **Survival Random Forest** 与 **Survival Elastic Net**。实验通过 **嵌套交叉验证** 与 **Monte‑Carlo** 验证，显著超越 **Cox** 基准，证明 **AI‑驱动生存模型** 在大规模横跨英籍老年人群的优势。 |
| **11** | *A Machine Learning Approach for Predicting Deterioration in Alzheimer’s Disease* | 将 **CART** 在 **Cognitively Normal** 子集上实现 **AUC=0.88**，在 **Mild Cognitive Impairment** 子集上使用 **Elastic Net** 达 **AUC=0.76**。采用 **nested cross‑validation** 确保模型稳健性。 |

### 3. 趋势解读
- **生存机器学习** 正快速取代仅分类的传统做法，未来可能结合 **深度生存模型**（如 **DeepSurv**, **Transformer‑based survival**) 进一步提升预测精度。  
- 对 **时间‑风险** 的可解释性（如 **风险因子随时间变化曲线**) 将成为临床落地的关键。

---

## 六、时序异常检测 & 表示学习

| 编号 | 题目 & 关键方法 | 主要贡献 |
|------|----------------|----------|
| **15** | *DCdetector: Dual Attention Contrastive Representation Learning for Time Series Anomaly Detection* | 提出 **多尺度双注意力对称结构**：① **Dual Attention**（通道/时间）生成 **Permuted 环境**，提升模型对时间位移的鲁棒性；② **Pure Contrastive Loss**（不依赖重构误差）学习 **置换不变** 表示。相较于传统 **重构‑基** 方法，显著提升 **异常检出率**，在 **多项基准数据集**（如 **UCR, NAB**）上获得 **SOTA**。代码已公开。 |

### 趋势解读
- **对比学习** 正逐步取代 **重构** 作为时序异常检测的主流方式，尤其是 **多尺度/双注意力** 设计能捕获局部与全局异常特征。  
- 未来可能进一步融合 **自监督预测任务**（如 **mask‑predict**）与 **潜在空间正则化**，提升对 **稀疏、低信噪比** 异常的感知能力。

---

## 七、物理驱动机器学习与逆向强化学习

| 编号 | 题目 & 关键方法 | 主要贡献 |
|------|----------------|----------|
| **12** | *An analysis of Universal Differential Equations for data-driven discovery of Ordinary Differential Equations* | 对 **Universal Differential Equations (UDE)** 在 **ODE 发现** 中的表现
