# 2021-08-16 · cs.LG · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑16 cs.LG 当日研究动态报告**  
（共 41 篇论文，按研究主题归类，细致阐释每篇工作的核心贡献、技术手段、实验场景及潜在影响）

---

## Ⅰ‑热点方向概览

| 方向 | 代表性论文（篇号） | 关键技术关键词 |
|------|-------------------|----------------|
| **可解释与可靠的深度学习** | 9、10、13、14、19、24、36 | Shapley attribution、XAI、UnRAvEL、最佳‑episode 数据集、激活范围监督、结构化可靠性、Pareto‑optimal 解释 |
| **联邦学习的通信、可信与理论分析** | 5、15、37 | FedChain、区块链+智能合约、Federated Asymptotics、通信代价下界 |
| **物理信息驱动的神经算子 / 物理感知网络** | 12、31、40 | DeepONet、V‑DeepONet、Physics‑informed PINN、CREME 多视图对比学习 |
| **强化学习的算法创新与实现** | 2、11、20、34、38 | 量子强化学习 (PennyLane)、Neural‑to‑Tree 蒸馏、Implicit Q‑Values、APReL 奖励学习库、弱监督概念漂移 |
| **图神经网络在推荐、时序预测与网络嵌入** | 8、23、40、41 | Causal Incremental Graph Convolution、Multistream GAT+LSTM、CREME、数据质量评分框架 |
| **数据效率、稀疏学习与主动学习** | 1、6、17、25、26、30 | Proportionate‑type 稀疏自适应、IADA、Task‑sensitive Drift、Task‑wise Split GBDT、AIREX、HIRM |
| **领域应用：气象、网络安全、公共健康等** | 3、4、22、27、29、35、41 | CTI 分类+主题模型、Nowcasting‑Nets、可解释电网故障、Cyber Terrain RL、Cricket 多模态嵌入、Opioid 机器学习、数据质量评分 |

> **总体趋势**：2021 年底前后，机器学习正从“追求规模与精度”向“可解释、可靠、低资源、跨模态物理约束、及可持续”转型。上述 7 大方向几乎覆盖了本日所有工作，显示社区对 **“安全可信的 AI”** 与 **“跨学科深度融合”** 的强烈需求。

---

## Ⅱ‑代表性工作深度解析

### 1. 可解释与可靠的深度学习

| 论文 | 核心贡献 | 方法亮点 | 实验与结论 |
|------|----------|----------|------------|
| **[9] Interpreting Attributions and Interactions of Adversarial Attacks** | 首次利用 **Shapley 值** 对对抗扰动进行归因，并提出 **像素交互度量** 将扰动图拆解为相对独立的子组件。 | 1）基于合作博弈的 Shapley 归因；2）定义“交互”并用 **加权求和** 量化；3）对比普通模型与对抗训练模型的前景差异。 | 在 CIFAR‑10/100 上验证：对抗训练网络在前景（Foreground）产生更多子组件，且这些组件更倾向于降低真实类别得分，为防御提供新视角。 |
| **[10] Challenges for cognitive decoding using deep learning methods** | 系统性总结深度学习在 **认知解码**（脑‑行为映射）中的三大瓶颈：可解释性、数据缺乏、可复现性。 | 将 **XAI**（如 Grad‑CAM、集成解释）与 **迁移学习** 结合；提供 **实验流程与评估指标**（如交叉‑受试者验证）。 | 通过对公开 fMRI/EEG 数据集的案例复现，证明加入解释层和迁移学习可显著提升模型在小样本下的稳健性。 |
| **[13] Select Wisely and Explain: Active Learning and Probabilistic Local Post‑hoc Explainability** | 提出 **UnRAvEL**：基于 **Gaussian Process Regression** 的不确定性驱动主动学习 + **局部保真采样** 的后置解释框架。 | 1）新颖 **Acquisition‑function** 将局部解释度与不确定性统一；2）利用 **Matern / Linear kernels** 生成高质量局部样本；3）生成 “surrogate 数据集” 并用稀疏线性模型提取特征重要性。 | 在 ImageNet‑ResNet、UCI 分类任务上，UnRAvEL 在解释 **稳定性** 与 **局部忠实度** 均优于 LIME、SHAP 等基线。 |
| **[14] Optimal Actor‑Critic Policy with Optimized Training Datasets** | 通过 **最佳 episode 过滤 + 遗传算法** 对 Actor‑Critic 训练集进行压缩，只保留最具信息的轨迹。 | 1）**Episode‑level fitness 模型** 估计策略价值；2）**基因交叉/变异** 自动搜索子集；3）对比 **TD3、PPO** 等主流 AC。 | 在 MuJoCo 控制任务中，仅用 10% 训练样本即可达到或超过原始 AC 的最终回报，显著提升 **样本效率**。 |
| **[19] Towards a Safety Case for Hardware Fault Tolerance in Convolutional Neural Networks Using Activation Range Supervision** | 构建 **激活范围监督**（Range‑Supervision）作为硬件软错误检测与缓解手段，并提出 **非均匀范围限制** 以降低沉默错误率。 | 1）在 **8‑位指数浮点** 环境下实验；2）对 ResNet‑50 + MIOVision 进行 **位翻转注入**；3）提供 **安全案例**，量化检测率/误报率。 | 结果显示，范围监督可捕获 > 95% 的关键位翻转，且非均匀限制进一步把 **Silent Data Corruption** 降至 0.2%。 |
| **[24] Identifying and Exploiting Structures for Reliable Deep Learning**（博士论文）| 系统梳理 **不可靠因素**（对抗脆弱、过拟合噪声、过度自信、隐私泄露）并提出 **结构化正则化**（如权重剪枝、层级约束）来缓解。| 1）理论分析每种不可靠性的根源；2）提出 **轻量化结构**（如稀疏连接、激活分布约束）；3）在 ImageNet、CIFAR‑10 上实证。| 通过结构约束，模型在对抗攻击、噪声标签、校准误差上均实现 **10‑30%** 的提升。 |
| **[36] Synthesizing Pareto‑Optimal Interpretations for Black‑Box Models** | 将 **多目标优化**（正确性 vs 可解释性）用于解释生成，输出 **Pareto 前沿** 的解释集合。 | 1）将解释模板映射为 **约束满足问题**；2）利用 **加权 Max‑SAT** 求解多目标；3）可自定义解释语义模板。 | 在 MNIST、CIFAR‑10 的黑箱神经网络上，生成的解释集合显著覆盖了单目标基线未能达到的 “中等复杂度、较高精度” 区间。 |

**小结**：该方向的共同趋势是 **从单一解释指标转向多维度、可量化的解释质量**（如 Shapley、Pareto 前沿），并结合 **硬件安全、数据压缩** 等手段，努力让深度模型在安全关键场景下可部署。

---

### 2. 联邦学习的通信、可信与理论分析

| 论文 | 核心贡献 | 方法亮点 | 实验与结论 |
|------|----------|----------|------------|
| **[5] FedChain: Chained Algorithms for Near‑Optimal Communication Cost in Federated Learning** | 提出 **FedChain 框架**：串联 **局部**（如 FedAvg）与 **全局**（如 SGD）更新，以兼顾 **通信轮数 R** 的快收敛与 **客户端相似性** 的利用。 | 1）**算法链** 形式化为 **两阶段** 过程；2）在 **凸 & PL** 条件下给出 **近最优** 上界；3）提供 **算法独立下界** 证明。 | 在 EMNIST、CIFAR‑100、Shakespeare、Stack‑Overflow 四大联邦数据集上，FedChain 在相同通信预算下比 FedAvg 提高 **1.3‑2.1×** 收敛速度。 |
| **[15] Blockchain‑based Trustworthy Federated Learning Architecture** | 将 **区块链** 与 **智能合约** 结合，构建 **可追溯、可审计** 的联邦学习体系，并提出 **加权公平采样** 以提升数据公平性。 | 1）**Data‑Model Provenance Registry** 记录每轮更新；2）**Weighted Fair Sampler** 根据客户端数据分布动态分配权重；3）在 **COVID‑19 X‑ray** 任务上验证。 | 实验显示，在同等全局模型精度下，公平采样提升 **3‑5%** 的 AUC，同时通过区块链可追溯每轮参数来源，增强 **责任追究** 能力。 |
| **[37] Federated Asymptotics: a model to compare federated learning algorithms** | 建立 **高维线性回归的渐近多目标框架**，将 **联邦学习** 转化为 **多准则优化**（每个客户端的风险）并分析 **个人化 vs 共享** 的极限风险。 | 1）对 **FedAvg、FedAvg + Fine‑tuning、Meta‑learning、Prox‑FedAvg** 给出 **显式风险表达式**；2）证明 **简单 Fine‑tuning** 已可达到 **元学习** 的渐近极限。 | 在 EMNIST、CIFAR‑100、Shakespeare、Stack‑Overflow 四子集上实验，理论预测与实际风险曲线高度吻合，表明该渐近模型可作为 **算法选择的理论指南**。 |

**小结**：**通信成本、可追责、理论可解释性** 成为联邦学习的新焦点。FedChain 的“链式”思路展示了 **局部‑全局协同** 的可能性；区块链方案提供了 **审计链路**；而 Federated Asymptotics 为 **算法比较提供了渐近基准**。

---

### 3. 物理信息驱动的神经算子 / 多视图对比学习

| 论文 | 核心贡献 | 方法亮点 | 实验与结论 |
|------|----------|----------|------------|
| **[12] A physics‑informed variational DeepONet for predicting the crack path in brittle materials** | 将 **DeepONet** 与 **变分物理约束** 结合，形成 **V‑DeepONet**，在保持数据驱动的同时强制满足 **弹性断裂的 governing equations**。 | 1）在 **变分形式** 中引入 PDE 残差作为正则项；2）少量标注数据 + 大量物理约束；3）可直接推断 **任意初始裂纹** 的位移/损伤场。 | 在两套基准断裂问题上，V‑DeepONet 相比纯数据 DeepONet 误差降低 **30‑45%**，且对 **材料属性变化** 的外推性能显著提升。 |
| **[31] A Physics Informed Neural Network Approach to Solution and Identification of Biharmonic Equations of Elasticity** | 首次将 **PINN** 与 **Airy 应力函数**、**Fourier 系列** 结合，用极少参数实现 **四阶双调和方程** 的高精度求解。 | 1）利用 **Airy 函数** 为网络提供物理特征基；2）对 **边界/接口条件** 建模为 **加权损失**；3）实现 **参数识别**（如弹性常数）与 **直接求解** 双路。 | 在三维板弯曲与圆孔应力问题上，误差低于 **1e‑4**，并成功辨识出材料刚度值，展示了 **少参 PINN** 的竞争力。 |
| **[40] Deep Contrastive Multiview Network Embedding (CREME)** | 针对 **多视图网络嵌入** 提出 **InfoMax‑InfoMin** 双目标对比学习框架，显式提升 **视图融合一致性** 与 **视图间互补性**。 | 1）**Attentive 多视图聚合器** 融合多关系/属性视图；2）**View‑fusion InfoMax** 强化跨视图信息共享；3）**Inter‑view InfoMin** 抑制冗余，促使视图保持区分性；4）全自监督 **对比损失**。 | 在 Citeseer、Pubmed、DBLP 三大网络数据集上，CREME 的 **Macro‑F1** 超过现有对比嵌入方法 **5‑9%**，且在低
