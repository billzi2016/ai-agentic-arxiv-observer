# 2023-07-24 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑24 cs.LG 每日研究动态报告**  
（共 45 篇论文，全文基于摘要，未作任何捏造）

---

## Ⅰ. 关键热点概览

| 序号 | 研究方向 | 代表性主题 |
|------|----------|------------|
| 1‑5  | **浅层网络的理论与算法** | ReLU 浅层网络的逼近率、学习复杂度、训练动力学以及更快的学习算法 |
| 6‑12 | **图神经网络（GNN）及其鲁棒性/表达能力** | Vertex‑GNN 与 Edge‑GNN 表达力、图对比学习的鲁棒性、图池化（MIS）、OOD‑通用性、Temporal‑Graph 基准评估 |
| 13‑16| **生成模型与扩散/Transformer 结构** | 基于 Diffusion 的无限制对抗样本、长序列时间序列生成、Transformer 复原 ODE、概念可视化 |
| 17‑22| **因果推断、公平性与反事实学习** | 连续治疗的去混淆表征、基于排名的因果公平学习、缺失人口统计信息下的公平训练 |
| 23‑28| **强化学习、离线 RL 与偏好学习** | 一步 vs. Critic 正则化、并行 Q‑Learning、基于偏好的 Contextual Bandits 与 Imitation Learning |
| 29‑33| **模型可解释性、鲁棒性评估与优化器** | 神经网络的敏感度估计、对抗训练的 Jittering、IsoAdam 优化器、基于 Bradley‑Terry 的属性评估 |
| 34‑38| **特定领域应用** | 3D 分子表征、滑坡位移预测、供应链量子‑经典混合、帕金森步态功能网络、UAV 多速率控制 |
| 39‑45| **其他新方法与框架** | 连续同伦优化路径学习、Schur 多项式学习浅层网络、对比学习 OOD 改进、自动化 AI 监控等 |

> **总体趋势**：① 对 **浅层 ReLU 网络** 的理论极限与可实现算法进行细化；② **GNN** 正在从表达能力的基本分析（Vertex‑/Edge‑GNN）转向 **鲁棒性、OOD 与高效池化**；③ **Diffusion‑Transformer** 组合成为生成长序列、对抗样本及时间序列的主流手段；④ **因果公平**、**连续治疗的去混淆** 等因果推断方法从 “参数化” 向 “非参数/对抗” 方向升级；⑤ **离线强化学习** 与 **偏好式学习** 在理论保证和大规模并行实现上取得突破。

---

## Ⅱ. 细分主题与代表性工作

### 1. 浅层 ReLU 网络的理论与学习算法  

| 论文 | 核心贡献 | 方法亮点 | 实验/理论要点 |
|------|----------|----------|--------------|
| **[1] Rates of Approximation by ReLU Shallow Neural Networks** | 给出 **单隐藏层 ReLU 网络** 对 Hӧlder 空间 $W_\infty^r([-1,1]^d)$ 的 **统一逼近速率**：$O\!\big((\log m)^{\frac12+d} m^{-\frac{r}{d}\frac{d+2}{d+4}}\big)$（$r<d/2+2$）。 | 通过构造分段线性函数并利用对数因子控制近似误差。 | 当维度 $d$ 很大时，指数 $\frac{d+2}{d+4}\approx 1$，逼近率接近理论最优 $O(m^{-r/d})$。|
| **[4] A faster and simpler algorithm for learning shallow networks** | 将 Chen 等人 (2023) 的 **多阶段学习** 简化为 **单阶段**，并把运行时间从 $(d/\varepsilon)^{\mathrm{quasipoly}(k)}$ 降到 $(d/\varepsilon)^{O(k^2)}$。 | 关键在于直接对 “隐藏层线性组合的梯度” 进行一次性求解，省去递归细化。 | 适用于 $k=O(1)$、高维高精度 ($\varepsilon$ 小) 场景。|
| **[24] Efficiently Learning One-Hidden-Layer ReLU Networks via Schur Polynomials** | 设计 **基于张量分解 + Schur 多项式** 的 PAC 学习算法，样本/计算复杂度 $(dk/\varepsilon)^{O(k)}$，接近 **Correlational SQ** 下的下界。 | 利用 $O(k)$‑阶矩张量的低秩结构，证明低阶矩足以压制高阶误差。 | 对 $k$ 为常数的情形提供理论上近乎最优的学习方案。|
| **[25] Early Neuron Alignment in Two‑layer ReLU Networks with Small Initialization** | 分析 **小初始化梯度流** 下的 **早期对齐阶段**：神经元会倾向于与同标签数据方向对齐，收敛时间上界 $\mathcal O(\frac{\log n}{\sqrt{\mu}})$。 | 基于 **梯度流的方向动力学** 证明，随后 loss 按 $O(1/t)$ 收敛，权重矩阵近似低秩。 | 在 MNIST 上的实验验证理论预测的对齐与收敛行为。|

**共性总结**  
这些工作统一聚焦 **单隐藏层 ReLU 网络** 的 **近似极限** 与 **可学习性**，分别从 **逼近误差**、**算法时间复杂度**、**高阶矩分析**、以及 **训练动力学** 四个层面展开。均表明：在 $k$ 为常数、维度高的实际任务中，**浅层网络仍有可观的理论保证**，且 **实现成本可以进一步降低**。

**区别与亮点**  
- **[1]** 提供 **逼近速率**（函数表达能力），侧重 **误差界**。  
- **[4], [24]** 关注 **学习算法的时空复杂度**，分别提出 **单阶段简化** 与 **Schur‑多项式工具**。  
- **[25]** 探索 **训练过程的几何动力学**，解释 “为何浅层 ReLU 在小初始化时快速对齐”。  

---

### 2. 图神经网络（GNN）——表达力、鲁棒性与高效池化  

| 论文 | 研究重点 | 关键结论 | 实验/方法 |
|------|----------|----------|-----------|
| **[2] Learning Resource Allocation Policy: Vertex‑GNN or Edge‑GNN?** | 对 **Vertex‑GNN** 与 **Edge‑GNN** 在 **无线资源分配**（链路调度、功率控制、预编码）任务中的 **表达能力** 进行理论分析。 | 当处理器为线性时，Vertex‑GNN **信息丢失**（无法区分所有信道矩阵），而 Edge‑GNN 能完全保留；对预编码任务即使使用非线性处理器，Vertex‑GNN 仍受维度压缩限制。 | 提供**必要条件**，实验表明 Edge‑GNN 在相同精度下训练/推理时间更低。 |
| **[11] Robust Graph Contrastive Learning with Information Restoration** | 探讨 **结构攻击** 对 **GCL**（图对比学习） 的破坏机理，提出 **可学习的卫生视图**（sanitation view）以 **恢复被削弱的互信息**。 | 结构攻击不仅连接不相似节点，还 **降低图—表征的互信息**；恢复互信息可显著提升鲁棒性。 | 设计 **全无监督调参** 策略，使防御者在不访问标签的情况下仍能调优。 |
| **[18] Addressing the Impact of Localized Training Data in Graph Neural Networks** | 将 **局部训练数据** 视作 **OOD** 问题，引入 **分布对齐正则化**，缓解 GNN 在仅标记子图上训练导致的全图推理偏差。 | 正则化显著提升在 **引用网络（Cora、Citeseer、Pubmed）** 上的半监督节点分类结果。 | 实验验证在 **标签稀缺**、**标注偏差** 场景下的有效性。 |
| **[35] Maximal Independent Sets for Pooling in Graph Neural Networks** | 提出 **基于最大独立集 (MIS)** 的 **图池化** 方法，兼顾 **连通性保持、去耦合、较高的抽取比**。 | 与传统池化（DiffPool、Top‑K）相比，MIS‑池化 **避免图断连或过连**，并在多个图分类基准上提升性能。 |
| **[36] MARIO: Model‑Agnostic Recipe for Improving OOD Generalization of Graph Contrastive Learning** | 首次系统化 **GCL 的 OOD 泛化**，结合 **信息瓶颈（IB）** 与 **不变性（adversarial data augmentation）** 两大原则。 | 在 **节点分类 OOD 测试集** 上取得 **SOTA**，且在 **ID** 数据上保持竞争。 |
| **[6] An Empirical Evaluation of Temporal Graph Benchmark** | 将 **Temporal Graph Benchmark (TGB)** 与 **DyGLib** 扩展实现，加入 **11 种动态图学习方法**，提供更全的基准对比。 | 发现 **部分基线** 在 DyGLib 上 **表现显著提升**，对后续研究提供可靠参照。 |
| **[30] A Connection between One‑Step Regularization and Critic Regularization in Reinforcement Learning**（虽属 RL，但对 GNN 生成的策略评估也有启示） | 证明 **一阶策略正则化** 等价于 **Critic 正则化系数为 1** 的多步方法。 | 为 **离线 RL** 中的 **正则化选择** 提供理论依据。 |  

**共性总结**  
- **表达能力**：Vertex‑GNN 与 Edge‑GNN 在 **信息保持** 机制上截然不同，Edge‑GNN 在 **边特征** 直接保留上更具优势。  
- **鲁棒性**：结构攻击削弱 **互信息**，通过 **视图卫生** 恢复可提升 GCL 的防御能力。  
- **OOD 与局部训练**：通过 **分布对齐正则化** 或 **信息瓶颈+对抗增强**，显著改善 GNN 在 **数据分布漂移** 或 **标注稀缺** 条件下的泛化。  
- **图池化**：MIS‑池化提供 **理论上完备的连通保留**，为大规模 GNN 的层次化建模奠定基础。  

**区别与亮点**  
- **[2]** 聚焦 **无线网络** 场景，提供 **线性/非线性处理器** 的数学必要条件。  
- **[11]** 从 **信息论** 视角解释攻击，首次提出 **可学习的卫生视图**。  
- **[35]** 提出 **图结构层面的抽样理论**（MIS），填补 **图池化缺乏结构保证** 的空白。  
- **[36]** 将 **IB** 与 **对抗不变性** 结合，为 **GCL OOD** 提供可复制的 **模型无关配方**。  

---

### 3. 生成模型、Diffusion 与 Transformer 的前沿进展  

| 论文 | 任务 | 创新方法 | 实验表现 |
|------|------|----------|----------|
| **[5] AdvDiff: Generating Unrestricted Adversarial Examples using Diffusion Models** | **无限制对抗样本** 生成 | 在 **Diffusion 逆过程** 中加入 **两种对抗引导**（梯度引导 + 样本约束），保持样本真实感。 | 在 **MNIST、ImageNet** 上超越最先进的 **PGD‑based** 与 **GAN‑based** 攻击，生成质量更高、攻击成功率更强。 |
| **[16] TransFusion: Generating Long, High Fidelity Time Series using Diffusion Models with Transformers** | **长序列时间序列** 合成（长度 384） | 将 **Transformer 编码器** 与 **Diffusion 解码器** 串联，克服 GAN 训练不稳与模式坍塌。 | 在多种金融、气象、医疗基准上 **显著优于** 现有 GAN/Flow 方法；提出 **两项新度量**（合成质量、预测能力）验证。 |
| **[14] Predicting Ordinary Differential Equations with Transformers** | 从 **离散、噪声轨迹** 逆推 **ODE 符号** | **Seq2Seq Transformer** 预训练于大规模 ODE 数据库，随后少量前向传播即可恢复 governing law。 | 与已有符号回归方法相比在 **噪声、非均匀采样** 场景下保持 **同等或更佳** 的恢复精度；推断仅需 **几次前向**。 |
| **[13] Concept backpropagation** | **可解释性**——可视化网络内部概念 | 在 **已训练的概念探针** 指导下，对输入进行 **概念最大化的梯度扰动**，直接在原始输入空间呈现概念。 | 在图像、文本、音频等多模态上展示可视化结果，验证 **概念与网络内部表示的耦合度**。 |
| **[33] An Isometric Stochastic Optimizer** | **优化器** 设计 | 基于 **Adam** 的“每个参数步长独立于其他参数范数”原则，推出 **Iso** 与 **IsoAdam**，使更新在任何线性变换下保持 **等度量**。 | 在 **小型 Transformer** 训练上比 Adam 获得 **~20% 加速**，且超参数可直接迁移。 |
| **[34] Parallel Q‑Learning** | **大规模并行离线 RL**（GPU‑simulation） | 在单机 GPU 上 **并行收集、策略学习、价值学习**，实现 **万级并行环境**，比 PPO 更快收敛且保持样本效率。 | 在 MuJoCo、DeepMind Control 等任务上 **显著降低 Wall‑time**，代码已开源。 |
| **[28] Contextual Bandits and Imitation Learning via Preference‑Based Active Queries** | **偏好式查询** 在 **上下文 bandit / 模仿学习** 中的理论‑算法框架 | 使用 **在线回归 oracle** 进行动作选择与
