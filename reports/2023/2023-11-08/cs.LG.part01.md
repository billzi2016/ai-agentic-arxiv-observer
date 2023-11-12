# 2023-11-08 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑08 cs.LG 每日研究动态报告  

**总览**：本日共收录 46 篇 cs.LG（机器学习）论文，涵盖 **不确定性与鲁棒推断、 大规模 Transformer 与图神经网络、 联邦/分布式学习、 序列与递归模型、 对抗安全、 自动化模型搜索与压缩、 以及面向医疗、金融、环境等实际场景的应用** 等七大热点方向。以下按主题归类，先概括共性趋势，再逐篇阐释核心贡献、方法要点和实验验证，力求让非专业读者也能把握每项技术的核心价值。

---

## Ⅰ. 不确定性量化 & 鲁棒推断  

### 共同趋势  
- **“可信”机器学习** 正成为序列决策、科学仿真以及金融风险控制的必备需求。  
- 多篇工作采用 **贝叶斯/概率推断、几何正则化或信息论界限** 来提供 **模型‑内部** 或 **后验** 的不确定性评估，且多数在 **高维/非参数** 环境下仍保持可计算性。  
- 实验均围绕 **PDE 求解、带噪观测、强化学习或药物合成** 等真实任务，展示了不确定性估计对 **模型可靠性** 的提升。

### 代表性论文  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Likelihood Ratio Confidence Sets for Sequential Decision Making** | 提出 **任意时刻有效的置信序列**，只依赖似然比，无需针对每个问题定制浓度不等式。 | - 通过 **估计器序列** 形成 likelihood ratio；<br>- 与 **Follow‑the‑Regularized‑Leader** 建立理论联系；<br>- 引入 **重加权** 方案可用于 **RKHS** 等非参数空间。 | 在 **广义线性模型、广义线性 bandit、存活分析** 上验证，证明了覆盖率与样本效率。 |
| **[5] Evaluating Uncertainty Quantification approaches for Neural PDEs** | 系统评估 **HMC、Monte‑Carlo Dropout、Deep Ensembles** 在 **正向/逆向** PDE 任务中的不确定性表现。 | - 通过 **Burger** 与 **Navier‑Stokes** 两大基准；<br>- 发现 **贝叶斯方法** 往往过于自信（低估不确定性），而 **Deep Ensembles** 更保守。 | 对比 **预测误差、置信区间宽度**，提供了实际应用的选型指南。 |
| **[6] Solving High Frequency and Multi‑Scale PDEs with Gaussian Processes** | 使用 **Gaussian Process**（GP）克服 **PINN** 的频谱偏置，精准捕获高频/多尺度 PDE 解。 | - 通过 **Student‑t / Gaussian mixture** 建模解的功率谱；<br>- 采用 **Kronecker‑结构** 在网格上实现 **O(N)** 计算；<br>- 采用 **Jeffreys 先验（对数域权重）** 自动稀疏化频率。 | 在合成高频 PDE 与真实流体仿真上展示 **误差下降 1‑2 量级**，且可扩展至 **百万 collocation points**。 |
| **[8] Solution of FPK Equation for Stochastic Dynamics ... via Deep Learning** | 提出 **FPK‑DP Net**：基于 **Physics‑Informed Neural Networks**（PINN）求解 **Fokker‑Planck** 方程的 **无网格、降维** 方法。 | - 直接在 **概率密度** 上建模；<br>- 通过 **维度约简**（投影）处理 **高维** 问题。 | 在 **5 个基准高维随机系统** 上实现 **误差 ≤ 5 %**，并提供 **后验密度** 预测。 |
| **[44] Geometry‑Calibrated DRO** | 为 **Distributionally Robust Optimization**（DRO）引入 **几何校准** 项，抑制对噪声样本的过度保守。 | - 将校准项解释为 **Helmholtz 自由能**；<br>- 在 **Wasserstein 梯度流** 中实现 **近似极小‑极大** 求解；<br>- 有 **误差比例上界** 的理论保障。 | 在 **回归基准**（UCI、synthetic）上对比传统 DRO，显著提升 **预测置信度** 与 **泛化**。 |
| **[12] Regression with Cost‑based Rejection** | 将 **拒绝学习**（learn‑to‑reject）推广到 **回归** 场景，并给出 **贝叶斯最优** 判据。 | - 通过 **方差 > 成本** 决策规则导出最优拒绝策略；<br>- 提出 **二分类 surrogate loss** 并证明 **一致性**。 | 在 **合成回归** 与 **实际预测** 数据上验证，显示 **推断风险** 可显著降低。 |

**趋势解读**：不确定性评估正从 **贝叶斯采样** 向 **几何/频谱驱动的显式建模** 转移；同时，**可扩展性**（Kronecker 结构、网格化 collocation）成为实现大规模科学计算的关键技术。

---

## Ⅱ. 大规模 Transformer 与图神经网络创新  

### 共同趋势  
- **数据稠密度和空间不规则性** 成为设计新型注意力机制的核心挑战。  
- 多篇工作通过 **层次结构、几何代数、局部‑全局混合注意力** 等手段，兼顾 **长程依赖** 与 **局部细节**，并在 **数百万点/高维图** 上实现 **GPU 单卡可训练**。  
- **可解释/不确定性分支** 开始伴随主干网络，一并输出预测置信度。

### 代表性论文  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[2] A Hierarchical Spatial Transformer for Massive Point Samples** | 首个针对 **百万级连续空间点** 的 Transformer，解决 **非均匀采样、长程依赖** 与 **计算成本** 三大痛点。 | - **四叉树层次表示** 兼顾多尺度；<br>- **粗近似空间注意力** 降低 O(N²) 计算；<br>- **不确定性分支** 估计点稀疏导致的置信度下降。 | 在 **环境传感、天体模拟、POI 轨迹** 数据上显著提升 **MAE**（≈30%）并实现 **1M 点** 单卡训练。 |
| **[19] Object‑Centric Learning with Slot Mixture Module** | 将 **Gaussian Mixture Model** 引入 **Slot Attention**，让每个 slot 同时捕获 **中心** 与 **距离信息**。 | - 通过 **可学习的 GMM** 生成 **更丰富的嵌入**；<br>- 在 **set property prediction** 上实现 **SOTA**。 |
| **[20] Hybrid Focal and Full‑Range Attention Based Graph Transformers** | 设计 **Compound Attention**：全局 **Full‑Range** 与 **K‑hop Focal** 双重注意力，实现 **局部子结构感知**。 | - 纯注意力结构，无需额外 MPNN；<br>- 在 **Long‑Range Graph Benchmark (LRGB)** 上与 SOTA 相媲美。 |
| **[24] Euclidean, Projective, Conformal: Choosing a Geometric Algebra for Equivariant Transformers** | 将 **几何代数（Geometric Algebra）** 体系化为 **Equivariant Transformer** 的构建蓝图，比较 **欧几里得、射影、共形** 三大代数的表达能力。 | - 通过 **Clifford algebra** 实现 **3D 旋转、平移、尺度** 不变性；<br>- **共形代数** 在实验中表现最强。 |
| **[4] Recursion in Recursion: Two‑Level Nested Recursion for Length Generalization** | 引入 **两层递归**（外层 k‑叉树、内层 Beam Tree RvNN），在 **Log‑scale** 深度下兼顾 **算力效率** 与 **结构敏感任务**（ListOps、LRA）。 | - **Beam alignment** 调整内部递归；<br>- 在 **ListOps 长度泛化** 上首超 **90%**，并在 **LRA** 中与 **Structured State Space Models**（SSM）竞争。 |
| **[32] Real‑Time Recurrent Reinforcement Learning** | 将 **Meta‑RL** 与 **生物学可解释的 TD‑learning** 结合，提供 **实时、递归** 的强化学习框架，用于 **POMDP**。 | - 基于 **Basal Ganglia** 结构的元学习；<br>- **在线自动微分** 支持高效梯度。 | 在 **多任务 POMDP** 基准上展示 **快速收敛** 与 **稳健性**。 |

**趋势解读**：**层次/局部‑全局混合** 的注意力设计正在取代传统全局自注意力，尤其在 **百万级点云** 与 **高维图** 场景中展现出 **O(N log N)** 的计算优势；同时 **几何代数** 为 **3D、点云** 等空间结构提供了统一的等变表征框架。

---

## Ⅲ. 联邦学习、分布式鲁棒与隐私  

### 共同趋势  
- **跨域、异构数据** 与 **网络约束** 成为联邦学习的主要瓶颈。  
- 多篇工作通过 **随机特征、对等网络、分层压缩** 等手段，实现 **通信‑独立**、**鲁棒** 的模型同步。  
- **个性化与在线学习** 需求日益突出，针对 **边缘设备** 的 **实时** 与 **隐私** 兼顾方案逐渐成熟。

### 代表性论文  

| 编号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[21] Robust and Communication‑Efficient Federated Domain Adaptation via Random Features** | 将 **随机特征** 引入 **Transfer Component Analysis**，实现 **通信代价与样本规模无关** 的跨域联邦学习。 | - **FedRF‑TCA** 在 **FedAvg** 环境下保持或超越 SOTA；<br>- 对 **网络波动** 高度鲁棒。 |
| **[29] Decentralized Personalized
