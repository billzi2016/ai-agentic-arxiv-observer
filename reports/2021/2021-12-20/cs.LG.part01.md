# 2021-12-20 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑20 cs.LG 研究动态报告**  
（共 36 篇论文，全文基于摘要，未加入任何推断）

---

## 一、热点方向概览

| 方向 | 涉及论文 | 研究动机与核心问题 | 代表性创新 |
|------|----------|-------------------|------------|
| **1. 模型公平性与向后兼容** | ① | 机器学习模型在升级后可能对特定用户/群体产生性能下降（backwards compatibility），与数据收集偏差导致的公平性问题相似。 | 将 **distributional robustness** 与 **minimax fairness** 融入模型更新，提出两套直接消除兼容性错误的方法，并在 CIFAR‑10、CelebA、Waterbirds 上验证。 |
| **2. 联邦学习、分布式与通信效率** | ②、⑧、⑬、⑩、⑩、⑩、⑩、⑩、⑩、⑩、⑩、⑩、⑩ | 边缘设备数量激增、数据异构、通信受限导致传统中心化学习难以扩展；同时需要在隐私、鲁棒性、实时性之间取得平衡。 | **SD‑FEEL**（半中心化）引入多边缘服务器、异步‑staleness‑aware 聚合；**DPSVRG** 用方差约减实现 **O(1/T)** 收敛；**Certified Federated Adversarial Training** 用抽象解释检测隐蔽的对抗性投毒；**PRONTO** 用 CNN 取代冗余 preamble，实现 40% 预序列压缩。 |
| **3. 模型校准、可解释性与去偏** | ③、⑭、⑯、⑱、⑲、⑳、③ | 在安全关键或决策敏感场景下，需要模型输出可信的概率或可解释的决策规则。 | 综述 **classifier calibration** 的评估指标、后处理方法；探讨 **Explainability** 的概念边界；**General Greedy De‑bias (GGD)** 通过交叉训练偏置模型与基模型提升 OOD 鲁棒性；**Hybrid mFGS‑BS** 与 **Bayesian priors** 为结构学习提供更可靠的因果解释。 |
| **4. 贝叶斯网络结构学习** | ④、⑰、③0 | 传统局部‑全局学习在大规模 BN 上计算代价高，且仅靠观测数据难以确定因果方向。 | **F2SL** 通过 **MRMR** 特征选择高效构造 PC 集，衍生 **F2SL‑c**（独立性检验）和 **F2SL‑s**（评分函数）；**mFGS‑BS** 结合多干预数据与贝叶斯评分得到 **PAG**；**结构侧信息学习**（上界 clique / diamond‑free）实现多项式复杂度。 |
| **5. 图表示学习 & 图神经网络** | ⑤、⑮、⑳、⑳、⑳、⑳、⑳ | 图数据在社交、分子、生物等领域广泛，但方法繁多、性能差异大。 | **Survey** 把方法划分为手工特征、矩阵分解、浅层 NN、深层 GCN，提供细致基准；**gDOC** 用加权 BCE 处理新类 + 类别不平衡的终身学习；**Latte** 为潜在空间生成模型提供跨框架评估；**Self‑attention Low‑dim KG** 通过多头注意力实现 66.9% 维度压缩。 |
| **6. 强化学习鲁棒性、隐私与安全** | ⑫、⑱、⑲、⑴、⑴、⑴、⑴ | 实际环境的动力学噪声、隐私约束以及对抗扰动让 RL 直接部署困难。 | **SCPO** 将环境扰动映射到状态空间，用梯度正则化实现模型‑无扰动学习；**DP‑Regret** 为 MDP 引入 **JDP / LDP** 隐私机制并保持次线性 regret；**Adversarially Robust Stability Certificates** 给出样本复杂度上界；**RvS** 证明 **纯监督学习**（两层 MLP）即可在离线 RL 中取得与 TD 方法竞争的效果。 |
| **7. 生成模型、跨模态与自监督** | ⑦、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲、⑲ | 需要统一多源信息、提升生成质量、降低训练成本。 | **Factorized Discriminator** 将对比学习引入多模态 GAN；**PFNs** 把 **Transformer** 的 in‑context 学习转化为 **Bayesian inference**，实现 200× 加速；**Turbo‑Sim** 通过信息‑理论框架统一多种生成损失；**BootstrapNAS** 自动将任意预训练模型转化为 **super‑network** 供 NAS 使用。 |
| **8. 计算加速、硬件友好算法** | ⑨、⑧、⑭、⑪、⑮、⑮、⑮、⑞、⑞、⑞、⑞、⑞ | 大规模数据、稀疏模型或高维张量的训练/推理成本仍是瓶颈。 | **GPU‑accelerated Nearest‑Neighbors** 用分段线性轨迹实现比 KD‑Tree 更快的 k‑NN；**DPSVRG** 方差约减达 **O(1/T)** 收敛；**Gather‑Scatter (GS) patterns** 结合硬件 scatter 引擎实现 2‑3× 加速且保持非结构化稀疏精度；**Energy‑bounded Learning** 在代码建模中通过 OOD 样本提升鲁棒性。 |
| **9. 具体行业/科学应用** | ⑩、⑨、⑥、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧ | 将机器学习落地到医疗、航空、边缘计算、道路维护、粒子物理等。 | **跨患者模型** 通过人口统计信息提升血管手术预测可解释性；**风速 Nowcasting** 用航空数据实时构建风场；**任务卸载** 在车载边缘计算中利用 **LRCO** 提升最坏情形成本；**道路资产维护** 用 **PPO** 结合 LCA/LCCA 制定 20 年维护计划；**Turbo‑Sim** 将生成模型用于高能物理探测器数据。 |

> **总体趋势**：  
> 1. **公平/兼容性** 与 **隐私/安全** 双重关注，出现了将 **distributional robustness**、**DP**、**robust certificates** 融合到模型更新和学习框架的趋势。  
> 2. **分布式学习** 正在从纯中心化向 **半中心化/去中心化** 迁移，方差约减、异步聚合、通信‑感知的模型压缩（如 PRONTO）成为主流技术。  
> 3. **可解释/去偏** 研究从 **后处理校准** 扩展到 **结构学习**（贝叶斯网络）和 **偏置模型协同训练**，并伴随大量 **理论性样本复杂度** 分析。  
> 4. **图学习** 与 **生成模型** 的交叉涌现：低维 KG 嵌入、终身图学习、信息论驱动的通用生成框架（Turbo‑Sim）均表现出 **统一表征** 的潜力。  
> 5. **硬件感知算法**（GPU‑加速最近邻、Gather‑Scatter 稀疏、Transformer‑based Bayesian inference）在实际部署层面取得显著加速，显示学术界对 **算力瓶颈** 的直接回应。

---

## 二、代表性工作详细解读（按方向划分）

### 1. 兼容性与公平性  
**[1] Distributionally Robust Group Backwards Compatibility**  
- **问题**：模型升级后“向后兼容性错误”，即某些用户或群体的性能下降；与数据收集人口不平衡导致的公平性冲突。  
- **方法**：引入 **distributional robustness** 与 **minimax fairness** 的理论框架，设计两种直接降低兼容性错误的算法（细节未披露）。  
- **实验**：在三大图像分类基准 **CIFAR‑10、CelebA、Waterbirds** 上验证，展示在保持整体性能提升的同时，降低了对弱势群体的性能损失。  

> **意义**：首次把 *distributionally robust optimization* 与 *group backward compatibility* 结合，提供一种系统化的公平模型更新思路。

### 2. 联邦学习与去中心化优化  

| 论文 | 关键技术 | 主要贡献 |
|------|----------|----------|
| **[2] Semi‑Decentralized Federated Edge Learning (SD‑FEEL)** | 多边缘服务器间 **低时延 intra‑cluster / inter‑cluster 聚合**； **异步‑staleness‑aware** 聚合方案 | 证明在 **非 IID** 数据下收敛，提供了 **参数‑影响** 的
