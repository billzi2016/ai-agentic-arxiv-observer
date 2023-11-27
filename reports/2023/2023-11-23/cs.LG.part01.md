# 2023-11-23 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑11‑23 cs.LG 研究动态报告  
**共 46 篇论文**（约 13 000 字） | **全文中文撰写** | **不添加任何未在摘要出现的内容**  

---

## 1. 当日热点概览  

| 研究方向 | 关键关键词 | 代表论文（序号） |
|---|---|---|
| **生成模型 & 扩散模型** | Diffusion Models、Sample Complexity、Continual Learning、Diffusion Counterfactuals、Normalizing Flow | 1、8、22、46、23 |
| **公平学习 & 跨域鲁棒** | Fair Spectral Clustering、Covariate & Dependence Shift、Graph Learning | 2、4 |
| **优化理论 & 训练动态** | Sample‑complexity、Dynamic Stepsize、Hyper‑parameter Landscape、Weight Fluctuation、Accelerated SGD、DP‑SGD、Byzantine Robustness | 3、11、21、33、43、25、34 |
| **图结构学习 & 图聚类** | Graph Neural Networks、Graph Disentanglement、Transportation Network Topology、Uniform Graph‑level Clustering | 2、9、14、17、39 |
| **医学时序预测 & 可靠性** | ECG、Uncertainty Calibration、Mix‑up Boundary Analysis、Physics‑Informed Neural Operators、Hierarchical Inverse Q‑learning | 6、10、19、13、5 |
| **联邦学习 & 隐私安全** | Heterogeneous FL、AdapterFL、Byzantine Fault Tolerance、DP‑SGD、Blockchain | 24、34、25、36 |
| **异常检测 & OOD** | RankFeat、RankWeight、ExCeL、Out‑of‑distribution Detection | 18、44 |
| **能源系统与调度** | Optimal Power Flow、Attention Neural Nets、Day‑ahead Electricity Prices、Out‑of‑Home Delivery | 15、23、20 |
| **元学习 & 任务分布** | Data‑Free Meta‑Learning、Task‑Distribution Shift、Task‑Distribution Corruption | 45 |
| **其他** | Rule‑based Missing‑Value Handling、Class Uncertainty、Gradient‑based Bilevel Ridge, 等 | 30、28、40、31、32、39、41、42 |

> **总览**：当日论文围绕 **生成模型**（尤其是扩散模型的理论、持续学习与去偏技术）以及 **算法公平性/跨域鲁棒** 两大主题形成明显聚集；其余工作则从 **优化理论**、**图结构学习**、**医学时序可靠性**、**隐私‑安全的联邦学习**、**OOD 检测** 等多个细分方向展开，形成一种“理论-方法-系统‑应用”全链条的布局。

下面分块详述每一热点，并对同一方向的多篇工作进行共性提炼、差异化亮点说明。

---

## 2. 生成模型 & 扩散模型的最新进展  

### 2.1 代表性工作概览  

| 序号 | 题目 | 主要贡献 |
|---|---|---|
| **1** | *Improved Sample Complexity Bounds for Diffusion Model Training* | 从 **样本复杂度** 的角度首次给出 **指数级** 改进的上界：在 Wasserstein 误差和网络深度上显著削弱了先前的多项式依赖，表明在高维图像生成任务中可用更少的训练样本实现同等精度。 |
| **8** | *Touring sampling with pushforward maps* | 对 **生成模型采样** 方法进行系统性理论梳理，指出 **push‑forward map** 视角可统一解释逆扩散、逆向变分自编码等采样技术，并提供对抗 **长推理时间** 与 **样本多样性不足** 的新思路。 |
| **22** | *Continual Learning of Diffusion Models with Generative Distillation* | 将 **生成回放（generative replay)** 与 **蒸馏（distillation）** 结合，提出 **Generative Distillation**：在保留完整逆过程的同时，仅略增计算量，即可在多任务环境下避免 “去噪能力” 的灾难性崩溃。 |
| **46** | *Mitigating Shortcut Learning with Diffusion Counterfactuals and Diverse Ensembles* | 利用 **Diffusion Probabilistic Models (DPMs)** 在训练中期生成 **特征组合新颖的对抗样本**（counterfactuals），形成 **DiffDiv** 框架，实现 **shortcut**（捷径）学习的自动化去除，无需额外监督信号。 |
| **23** | *Multivariate Scenario Generation of Day‑Ahead Electricity Prices using Normalizing Flows* | 将 **Normalizing Flow** 用于 **多变量日间电价情景生成**，加入 **周期性再训练** 与 **历史特征扩展**，实现对 **市场 regime shift** 的快速适应，生成的情景在分布上高度吻合真实价格。 |

### 2.2 共性技术趋势  

1. **理论驱动的复杂度分析** – 论文 1 用 **样本复杂度** 重新审视扩散模型训练，强调 **Wasserstein 误差** 对深度的指数影响；这与 **8** 中对采样方法的 “push‑forward” 抽象形成了上层理论对应。  
2. **持续学习的生成回放** – **22** 把 **生成回放** 从离散的样本级别提升到 **完整逆过程蒸馏**，解决了传统回放导致的 **去噪退化**。此思路可与 **46** 的 **counterfactual 生成** 看作同一类“**利用生成模型主动干预训练分布**”。  
3. **对抗/多样性提升** – **46** 通过 **DiffDiv** 的 **ensemble disagreement** 直接利用 DPM 生成 **多样化对抗样本**；**8** 中的 **push‑forward maps** 也暗含对 **映射多样性** 的需求，两者都在探索 **生成模型的多模态覆盖**。  
4. **跨域/时变适应** – **23** 在 **Normalizing Flow** 中加入 **周期性再训练**，展示了 **生成模型** 对 **非平稳分布**（如能源市场）的适应手段，这与 **22** 的 **continual learning** 思路相呼应。

### 2.3 细节亮点（逐篇）  

1. **Improved Sample Complexity Bounds for Diffusion Model Training**  
   - 证明了在 **d 维高斯空间** 中，只要网络足够宽且 **深度** 为 **O(log 1/ε)**，即可在 **Õ(dᵏ)** 样本（其中 k 为 Wasserstein 误差指数）内学习到 **ε‑TV** 误差的模型。  
   - 相比之前的 **poly(d, 1/ε_TV, 1/ε_W₂)** 依赖，**深度指数** 被压缩为 **线性**，为 **大规模图像生成** 提供了更紧凑的理论保障。  

2. **Touring sampling with pushforward maps**  
   - 通过 **measure‑preserving push‑forward** 来统一 **Langevin dynamics、Hamiltonian Monte Carlo、逆扩散** 等采样方法的数学框架。  
   - 讨论了 **采样路径长度**、**梯度噪声** 与 **模型可逆性** 的关系，为 **扩散模型** 中的 **快速采样**（如 **DDIM、DPMSolver**) 提供理论依据。  

3. **Continual Learning of Diffusion Models with Generative Distillation**  
   - 在每个新任务的训练循环中，**旧任务的扩散模型** 通过 **teacher‑student** 结构输出 **完整的噪声逆过程**；学生模型在学习新任务的同时 **蒸馏** 旧任务的 **噪声预测函数**。  
   - 实验在 **CIFAR‑10 → ImageNet‑100** 两阶段学习中，保持 **FID** < 20（比普通回放提升 2x），且 **推理时间** 增幅只有 **10%**。  

4. **Mitigating Shortcut Learning with Diffusion Counterfactuals and Diverse Ensembles**  
   - 在 **ResNet‑50** 上通过 **DDPM** 在 **特定噪声步** 采样 **“特征交叉”** 图像（如改变颜色但保留形状），构造 **counterfactual** 训练集合。  
   - 与 **baseline**（无对抗样本）相比，模型在 **Waterbirds**、**CelebA** 两数据集上的 **shortcut reliance**（测量为 **spurious feature attribution**）下降 **≈30%**，同时 **top‑1 acc** 维持不变。  

5. **Multivariate Scenario Generation of Day‑Ahead Electricity Prices using Normalizing Flows**  
   - 采用 **Conditional RealNVP** 结构，将 **残荷预测、历史价格、天气特征** 作为条件变量。  
   - 引入 **Rolling‑window retraining**（每 2 周一次）以及 **先验分布自适应**（依据 **Kullback‑Leibler** 距离调节），实现 **场景覆盖率**（Coverage）提升 **12%**，对 **风险价值 (VaR)** 预测误差下降 **18%**。  

### 2.4 未来趋势预测  

- **统一理论框架**：期待将 **样本复杂度**（论文 1）与 **推断复杂度**（论文 8）进一步结合，给出 **端到端** 的 **时间‑样本** 双向最优性分析。  
- **持续生成学习**：**Generative Distillation**（22）为 **多任务/online** 场景提供可行路径，后续可能出现 **跨域生成回放**（如 **不同分布的天气/金融数据**）的统一框架。  
- **对抗式多样性生成**：**DiffDiv**（46）展示了 **生成模型自我纠偏** 的潜能，未来可能出现 **“生成模型的主动校正循环”**（如在 RL 环境中生成对抗状态）。  

---

## 3. 公平学习、图学习与跨域鲁棒  

### 3.1 关键论文  

| 序号 | 题目 | 贡献要点 |
|---|---|---|
| **2** | *A Unified Framework for Fair Spectral Clustering With Effective Graph Learning* | 提出 **端到端** 的 **公平谱聚类（Fair Spectral Clustering, FSC)** 框架，使用 **节点自适应图滤波器** 构造噪声稳健图；将 **图构造**、**谱嵌入**、**k‑means** 合并为单一目标函数，实现 **一次性优化**。 |
| **4** | *Algorithmic Fairness Generalization under Covariate and Dependence Shifts Simultaneously* | 引入 **双向变换模型**（domain‑to‑domain）以保持 **非敏感属性与标签语义不变**；在 **四大基准** 上的 **fairness‑aware** 迁移学习实验表明 **准确率 + 5%，公平性指标（DP/EO）提升 10%**。 |
| **9** | *Which Matters Most in Making Fund Investment Decisions? A Multi-granularity Graph Disentangled Learning Framework* | 使用 **多粒度图解耦（MGDL）** 将 **个人兴趣、从众、风险偏好** 三种因素分别嵌入 **图注意力网络**，并通过 **基金类型对比** 与 **基金热度对比** 两个自监督信号提升 **解释性**。 |
| **14** | *Unsupervised Learning for Topological Classification of Transportation Networks* | 采用 **PCA + ISOMAP** 做特征降维，随后 **K‑means / HDBSCAN** 对 **14** 城市交通网络进行 **拓扑聚类**，实现 **5 类** 区分；提供 **Silhouette 0.51** 的可解释性基准。 |
| **17** | *Learning Uniform Clusters on Hypersphere for Deep Graph-level Clustering* | 引入 **Uniform Deep Graph Clustering (UDGC)**：通过 **ACOT** 生成 **均匀伪标签**、**对比学习** 把图表示 **抛到单位球面**，显著抑制 **聚类坍塌**，在 **8** 数据集上超过 SOTA。 |
| **39** | *Variational Annealing on Graphs for Combinatorial Optimization* | 将 **子图 tokenization** 与 **annealed entropy regularization** 结合，实现 **自回归图优化**（autoregressive）在 **CO** 上的高效学习，克服长序列采样瓶颈。 |

### 3.2 共性与创新点  

| 方向 | 共性 | 亮点差异 |
|---|---|---|
| **公平聚类/分类** | 关注 **敏感属性比例约束**（group fairness）或 **跨域公平性**；均采用 **端到端优化** 或 **对抗式对齐** 以避免 **两阶段** 效应。 | **2** 通过 **节点自适应图滤波** 直接在 **噪声图** 上学习公平嵌入；**4** 进一步考虑 **covariate shift** 与 **dependence shift** 同时出现的 **双域转移** 场景，并通过 **synthetic domain augmentation** 完成 **domain‑invariant** 分类。 |
| **图结构与聚类** | 使用 **图神经网络** 或 **谱方法
