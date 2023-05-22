# 2023-05-18 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑18 cs.LG 研究动态报告（共 67 篇）**  
（以下全部基于摘要信息编写，未出现的内容原则上不予推断）

---

## Ⅰ. 评估、度量与理论框架的统一进展  

| 论文 | 核心贡献 | 关键方法/指标 | 任务/实验 |
|------|----------|--------------|-----------|
| **1. Evaluation Metrics for DNNs Compression** | 系统回顾现有压缩评价指标，搭建 **NetZIP** 标准化框架，并推出两项新指标 **CHATS**（Compression and Hardware‑Agnostic Theoretical Speed） 与 **OCS**（Overall Compression Success）。在 PC 与 Raspberry Pi 4 上分别针对 **object classification** 与 **object detection** 进行案例验证。 | 新指标、统一评估框架 | 两类硬件平台、两种视觉任务 |
| **11. Unbiased Gradient Boosting Decision Tree with Unbiased Feature Importance** | 深入剖析 GBDT 中的 **split‑finding bias**（特征可划分次数多的偏好），提出 **unbiased gain**（基于 out‑of‑bag 样本估计）并实现 **UnbiasedGBM**，在 60 个公开数据集上显著超越 LightGBM、XGBoost、CatBoost。 | 无偏增益、数据外采样 | 大规模回归/分类基准 |
| **31. Minimum‑Risk Recalibration of Classifiers** | 在 **MSE** 分解框架下定义 **minimum‑risk recalibration**，对 **Uniform‑Mass Binning (UMB)** 给出有限样本风险上界 $\tilde O(B/n+1/B^2)$，推导最优分箱数 $B\asymp n^{1/3}$，并提出在 **label‑shift** 场景下的两阶段迁移校准方案。 | 统计风险上界、分箱校准 | 合成与真实数据的标定实验 |
| **45. A unified framework for information‑theoretic generalization bounds** | 引入 **probabilistic decorrelation lemma**（基于测度变换 + Orlicz 空间 Young 不等式），配合 **symmetrization、coupling、chaining**，统一推导 **mutual‑information、conditional‑MI、PAC‑Bayes、stochastic chaining** 等多类上界。 | 信息论装配、装饰引理 | 理论证明，复现已有上界 |
| **3. Smoothing the Landscape Boosts the Signal for SGD** | 通过对 **single‑index model** 的损失函数做 **平滑**，证明 **online SGD** 只需 $n\gtrsim d^{k^\star/2}$ 样本即可达到信息指数 $k^\star$ 的下界，闭合了此前的上/下界差距。 | 平滑损失、信息指数、Hermite 系数 | 高斯 isotropic 数据、理论样本复杂度分析 |
| **20. Physics Inspired Approaches To Understanding Gaussian Processes** | 用 **物理学中的 catastrophe theory** 与 **ν‑continuity** 分析 **Matern kernel** 的损失景观，发现常用 ν 取值并非最优，并提供 **GP ensemble** 的先验评估方法。 | 失效景观、超参数 ν | 合成与真实数据的 GP 实验 |
| **32. Estimation Beyond Data Reweighting: Kernel Method of Moments** | 将 **empirical likelihood** 从 $\varphi$‑divergence（仅重加权）推广到 **Maximum Mean Discrepancy (MMD)**，得到 **Kernel Method of Moments (KMM)**，并给出条件时刻限制的 **一阶最优** 性质。 | KMM、核 MMD、条件矩约束 | 因果推断、强化学习等矩约束任务的实验 |
| **42. Massively Parallel Reweighted Wake‑Sleep** | 通过对 **$K^n$** 组合的隐变量进行并行推理，利用生成模型的 **条件独立性** 把指数级计算降至多项式，实现 **大规模 RWS** 的显著加速。 | 并行采样、组合推理 | 对比标准 RWS 的收敛与效率 |
| **46. Difference of Submodular Minimization via DC Programming** | 将 **DS（difference of submodular）** 问题映射到 **DC（difference of convex）** 程序，提出 **CDCA**（Complete DCA）并给出更强的局部极小性保证，在 **语音语料选择** 与 **特征选择** 上跑出最佳表现。 | DC‑algorithm、完整形式 CDCA | 两个实际子模优化任务 |

### 亮点与趋势  
1. **度量标准化**：从网络压缩（NetZIP）到 GBDT 分裂、分类校准，再到信息论通用上界，呈现“从任务特定到理论统一”的发展路径。  
2. **平滑与结构化**：多篇工作（如 **3、20、42）** 表明，通过对损失/概率景观的结构化分析（平滑、物理视角、并行组合），可以显著提升样本效率或计算可扩展性。  
3. **从重加权到核方法**：**KMM** 打破了传统 **GMM/EL** 的“只能调权”限制，为矩约束提供更丰富的分布族。  

---

## Ⅱ. 稳定性、鲁棒性与公平性的多维攻防  

| 论文 | 问题定位 | 主要方法 | 实验/效果 |
|------|----------|----------|----------|
| **2. Measuring and Mitigating Local Instability in Deep Neural Networks** | 同一数据、相同训练过程的 **随机初始化** 可导致 **预测不稳定**（尤其 NLU），提出 **label entropy** 等局部不稳定度量，并开发 **数据特定的局部缓解策略**，在 90% 稳定度上接近 **ensemble** 的效果，且计算成本大幅降低。 | 样本标签熵、基于局部估计的数据中心化 | NLU 任务多个查询的实验 |
| **9. Black‑Box Targeted Reward Poisoning Attack Against Online Deep Reinforcement Learning** | 在 **online DRL** 训练阶段对 **奖励** 进行 **黑盒定向投毒**，只需有限预算即可把智能体引导至 **目标策略**，在多种 DRL 环境与最新学习算法上实现最优攻击。 | 奖励篡改、通用框架、预算约束 | 多环境、多学习器的实验验证 |
| **33. RobustFair: Adversarial Evaluation through Fairness Confusion Directed Gradient Search** | 同时评估 **鲁棒性** 与 **个体公平性**，引入 **Fairness Confusion Matrix**（真公平/真偏/伪公平/伪偏）驱动对抗扰动生成，进而用 **数据增强** 改进模型。 | 误差混淆矩阵、梯度搜索、增强 | 基准数据集的对抗实验显示双向提升 |
| **65. In the Name of Fairness: Assessing the Bias in Clinical Record De‑identification** | 针对 **医学记录去标识化** 系统，构造 16 组跨 **性别、种族、流行度、年代** 的姓名样本，发现多数商业/开源系统在某些人口子群上出现显著性能差异。提出 **多样化姓名微调** 的简单且模型无关的减偏方案。 | 大规模姓名插入、跨模型评估、微调 | 9 种系统在 4 种人口维度上均表现出显著偏差 |
| **57. Efficient Vertical Federated Learning with Secure Aggregation** | 在 **垂直联邦学习** 场景下，通过 **安全聚合** 大幅提升效率（9.1e2~3.8e4 倍），兼顾隐私。 | 同态加密对比、Secure Aggregation | 金融、医疗等横向特征分散场景的实验 |
| **41. Deep Metric Tensor Regularized Policy Gradient** | 将 **Hessian trace** 视为 **policy gradient divergence**，在 **Riemannian 流形** 上引入 **metric tensor** 正则化，实现对 **policy 梯度场** 的平滑约束，显著提升 RL 采样效率。 | Metric‑tensor DNN、Riemannian 正则 | 多个基准 RL 环境的对比实验 |
| **43. Optimistic Natural Policy Gradient** | 将 **自然梯度** 与 **乐观评估** 结合，实现 **在线 RL** 中的 **线性 MDP** 样本复杂度 $\tilde O(d^2/\varepsilon^3)$，首次达到 **维度最优** 的计算高效性。 | 乐观评估、自然梯度 | 线性 MDP 与一般函数逼近实验 |

### 亮点与趋势  
- **局部不稳定度量** 与 **数据驱动缓解**（论文 2）表明，对模型训练过程的细粒度监控可以在不增加显著计算开销的前提下提升可靠性。  
- **对抗攻击的多元化**（奖励投毒、鲁棒/公平对抗）凸显 **安全与公平** 已成为 RL 与监督学习的交叉热点。  
- **隐私保护与安全聚合** 在 **垂直联邦学习** 中已实现 **数量级加速**（57），预示未来分布式学习将在计算与合规之间取得更好的平衡。

---

## Ⅲ. 迁移学习、预训练与大模型的实践评估  

| 论文 | 方向 | 创新点 | 实验/数据 |
|------|------|--------|-----------|
| **14. A Survey on Time‑Series Pre‑Trained Models** | 对 **TS‑PTM** 的 **监督 / 无监督 / 自监督** 三类预训练技术进行系统综述，实验覆盖 **27 种方法、434 数据集、679** 种迁移场景，分析 **Transformer** 与 **迁移策略** 的优劣。 | 大规模评测、分类预训练技术 | 全面实验报告 |
| **26. Ahead‑of‑Time P‑Tuning** | 在每个 **Transformer** 层前加入 **输入依赖偏置**，在 **GLUE / SuperGLUE** 上使用 **RoBERTa、DeBERTa** 实现 **比 BitFit 更好**、且推理开销 **可忽略**，支持 **多任务共享**。 | 参数高效微调、前置偏置 | GLUE/SuperGLUE 效果 |
| **48. Universal Domain Adaptation from Foundation Models: A Baseline Study** | 系统评估 **CLIP、DINOv2** 在 **UniDA** 场景的表现，发现 **冻结 backbone** 落后于 **从头训练**，提出 **CLIP distillation**（自校准温度）在 **H‑score、UCR** 上显著超越传统方法。 | 参数‑free 蒸馏、温度自校准 | 多任务 UniDA 基准 |
| **50. Exploring the Carbon Footprint of Hugging Face's ML Models** | 对 **1,417** 个模型/数据集在 **HF Hub** 上的 **碳排放测量** 进行仓库挖掘，提出 **碳排放报告分类** 与 **碳效率分类**，指出 **模型规模、数据规模、任务领域** 与碳排放正相关。 | 大规模元数据分析、报告标准 | 2 年趋势、NLP 主导 |
| **56. Information‑Ordered Bottlenecks for Adaptive Semantic Compression** | 引入 **IOB** 层，可按 **信息重要性顺序** 动态裁剪 latent 维度；在 **CNN / Transformer / Diffusion** 体系上实现接近 **最优压缩**，并提供 **全局固有维度估计** 方法。
