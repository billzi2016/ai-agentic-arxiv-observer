# 2021-06-18 · cs.LG · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑06‑18 cs.LG 每日研究动态报告  

**内容来源**：该日期 cs.LG 类别下的 66 篇论文的标题与摘要（全文仅限摘要信息）。本报告严格依据摘要，不进行任何捏造或推断。  

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） | 关键技术/关键词 |
|------|------|------------------|------------------|
| 1 | **图学习、动态图与图生成** | 3、6、16、29、30、31 | Transformer‑based 动态图异常检测（TADDY）、BankGCN 滤波银行、BinarizedAttack 结构性投毒、Graph Context Encoder (GCE)、Dimpled Manifold 对抗样本理论、World‑GAN 3D 世界生成 |
| 2 | **对抗鲁棒性与攻击** | 13、16、18、48、57、58 | 攻击失败指示器、结构性投毒、累积式实时数据投毒、Residual Error 鲁棒性度量、Group‑Structured Adversarial Training、端到端预测‑优化的鲁棒性分析 |
| 3 | **域适应 / 泛化** | 5、7、11、12、56 | AuxSelfTrain 渐进式自训练、Iterative Feature Matching 理论保证、负样本数量理论、Universum GAN、弱监督依赖结构误设 |
| 4 | **联邦学习与隐私** | 20、22、43、44 | 零‑shot 联邦学习（音频分类）、Cascade Vertical FL（水平标签分割）、Robustness Propagation、BitFit 偏置微调 |
| 5 | **贝叶斯优化 & 多保真** | 4、19、47 | BMBO‑DARN 批量多保真 BO、Kernel Mean Embedding 优化、伪点+状态空间混合 GP |
| 6 | **可解释性 / 解释方法** | 8、10、25、40、42、41、45、52 | Self‑Labeling + Self‑Attention GAN、Goal‑Directed RL 与 Active Inference、FLAN 结构约束网络、NoiseGrad / FusionGrad、Rational Shapley、对抗训练提升迁移、Mini‑Batch 规则学习、深浅规则网络比较 |
| 7 | **时序预测** | 28、33、47 | ScoreGrad 连续能量模型、pyWATTS 工作流自动化、GP 伪点+状态空间混合 |
| 8 | **强化学习与规划** | 10、24、54、55、60、61、62 | RL+Active Inference 双模决策、Policy Horizon Regression、MADE 探索奖励、Riemannian Convex Potential Flows、Proximal Policy Optimisation 控制潮汐槽、Scenic4RL 场景生成、带错误 Oracle 的聚类 |
| 9 | **其他新颖方法** | 1、2、14、15、17、23、26、29、32、34、35、36、37、38、39、49、50、51、53、59、63、64、65、66 | 机器工具进给预测 NN、LSEC 大规模谱集成聚类、风机概念漂移标注、被动数据采样的 RL 样本复杂度、对比解释的负样本分析、BNN‑OOD 训练、布尔矩阵 SAT/MaxSAT 分解、姓名性别预测、Grammformer 代码草图生成、FinGAT 金融图注意力、Steerable PDO、深度学习理论综述、Speaker Fusion、Ethereum 欺诈图学习、非参数 HMC、Active Offline Policy Selection、压缩式对抗特征选择、MI 估计与泛化、Sepsis OT‑Transfer、LAPS 程序抽象学习、家庭收入分类、SAR+多光谱融合、QuaPy 量化框架 |

> **总体趋势**：  
> 1. **图模型的多样化**——从动态图异常检测到图生成、图自监督、图卷积滤波器（BankGCN）以及针对图‑基异常检测的结构性投毒，显示了“图”作为通用表现学习载体的深化。  
> 2. **对抗安全的系统化**——不再局限于单一的 FGSM/PGD 攻击，而是提出攻击失败指示器、结构化投毒、累积式实时投毒、残差错误度量以及针对组结构的对抗训练（GSAT），形成从 **检测 → 评估 → 防御 → 评估指标** 的完整链路。  
> 3. **域适应/泛化理论突破**——从经验性的自训练（AuxSelfTrain）到严格的对数环境下的迭代特征匹配（Iterative Feature Matching），首次给出 **对比学习负样本** 与 **对抗/半监督** 设定的理论上界。  
> 4. **联邦学习的实用化**——零‑shot FL、水平标签的垂直 FL、鲁棒性传播以及极简参数微调（BitFit）让 **隐私保护** 与 **资源不均衡** 场景可直接落地。  
> 5. **可解释性向原生解释模型迁移**——FLAN、NoiseGrad、Rational Shapley 等把 **可解释性嵌入模型结构** 而非事后解释，提升了 **解释可信度** 与 **用户可操作性**。  
> 6. **端到端学习与优化共生**——Predict‑Then‑Optimize（58）与 BMBO‑DARN（4）展示了 **预测模型与决策模型共训练** 的新范式，预示未来的机器学习将更紧密地结合 **决策科学**。  

---

## 二、代表性工作细分  

### 1. 图学习、动态图与图生成  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/实验 |
|------|------|----------|----------|-----------|
| 3 | **Anomaly Detection in Dynamic Graphs via Transformer** | 首个基于 **Transformer** 的动态图异常检测框架 TADDY，解决节点缺乏属性与空间‑时间耦合学习难题。 | 构造 **comprehensive node encoding**（结构 + 时间角色），使用 **dynamic graph transformer** 捕获耦合模式。 | 在 6 大真实动态图数据集上显著超越 SOTA。 |
| 6 | **Message Passing in Graph Convolution Networks via Adaptive Filter Banks** | 提出 **BankGCN**：在频域上为多通道图信号构建 **滤波器库**，突破传统 MPGCN 只关注低频的限制。 | 自动学习 **信号分解 + 子空间滤波器**，几乎不增参数；每个滤波器对应特定 **message passing** 方案。 | 在多套图分类基准上取得最佳性能。 |
| 16 | **BinarizedAttack: Structural Poisoning Attacks to Graph‑based Anomaly Detection** | 首次针对图异常检测（OddBall）设计 **结构性投毒**，将攻击表述为 **双层优化** 并用 **gradient‑descent‑based二值化** 求解。 | 在离散图结构空间中高效利用梯度信息，提升针对组合优化的攻击效率。 | 实验验证在目标节点规避 GAD 与黑盒转移攻击上均表现出色。 |
| 29 | **Graph Context Encoder: Graph Feature Inpainting for Graph Generation and Self‑supervised Pretraining** | 通过 **节点/边特征遮盖** 与重建实现自监督学习，兼具 **图生成** 与 **预训练** 两大功能。 | 支持 **结构变更**（随机伪边），并能直接用于 **分子生成**。 | 在多个基准图分类任务中提升监督学习基线；展示新颖的分子生成能力。 |
| 30 | **The Dimpled Manifold Model of Adversarial Examples in Machine Learning** | 提出 **Dimpled Manifold** 解释对抗样本的形成：训练分为 **clinging** 与 **dimpling** 两阶段，说明 **决策边界在低维流形附近的凹陷** 产生微小扰动。 | 通过大量低维、自然数据实验验证模型，解释 **on‑manifold vs off‑manifold** 对抗样本差异。 | 为对抗训练的本质提供新视角。 |
| 31 | **World‑GAN: a Generative Model for Minecraft Worlds** | 首个**Minecraft** 内容生成的 **3D GAN**，引入 **block2vec** 表示消除块种类数目对模型的影响。 | 端到端 **3D‑GAN**，能够 **任意尺寸** 生成世界片段并通过 **潜在空间** 调节风格。 | 在社区创作与官方生成器上进行定性、定量评估。 |

> **共性**：这些工作均围绕 **图结构的数据**（静态/动态/生成），强调 **自监督信息编码**、**频域/时空耦合建模** 与 **对抗安全**，显示图神经网络正在向 **多模态、生成式、鲁棒式** 跨越。

### 2. 对抗鲁棒性与攻击  

| 编号 | 题目 | 主要贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| 13 | **Indicators of Attack Failure** | 系统化 **攻击失败指示器**（6 条）并给出 **自动调试协议**，首次在 15+ 模型、3 个应用域中验证可自动检测/修正攻击优化错误。 | 分类攻击失败类型、提供 **梯度/优化异常** 指标；开放代码。 | 在众多防御/攻击基准上显著提升鲁棒性评估可信度。 |
| 16 | **BinarizedAttack** | 如上，针对 GAD 的 **结构性投毒**，效果在黑盒转移攻击上同样突出。 |
| 18 | **Accumulative Poisoning Attacks on Real‑time Data** | 引入 **累积阶段** 使触发批次的毒化效果在后续一次更新中急剧放大，适用于 **在线/联邦学习** 场景。 | 只需一次触发批次，随后通过 **累积** 放大破坏，无需复杂投毒策略。 | 在 MNIST、CIFAR‑10 的在线/联邦模拟中实现显著精度下降。 |
| 48 | **Residual Error: a New Performance Measure for Adversarial Robustness** | 提出 **Residual Error** 作为单样本层面的鲁棒性度量，兼具 **检测对抗样本** 的功能。 | 通过 **混合模型** 近似残差误差，定量评估多种网络在对抗场景下的表现。 | 在图像分类基准上对比现有度量，展示更敏感的鲁棒性判别能力。 |
| 57 | **Group‑Structured Adversarial Training** | 首次对 **跨样本结构化扰动**（如 group‑sparse、核范数）进行对抗训练，提出 **GSAT** 与 **GDADMM** 优化算法。 | 将 **Optimal Transport** 与 **Group/Nuclear Norm** 结合，实现对特定结构扰动的防御。 | 在图像识别与计算生物数据上验证鲁棒提升。 |
| 58 | **The Perils of Learning Before Optimizing** | 分析 **端到端（Predict‑Then‑Optimize）** 与传统两阶段方法的性能差距，指出 **price of correlation** 对鲁棒性的根本影响。 | 给出 **理论界限** 与 **构造实例**，展示两阶段可极差或等价的条件。 | 通过模拟实验验证理论，指出许多实际优化任务可从端到端学习获益。 |

> **共性**：从 **攻击失败诊断**、**结构化投毒**、**实时累积投毒** 到 **鲁棒性度量** 与 **端到端优化的鲁棒性理论**，形成了 **攻击 ↔ 防御 ↔ 评估 ↔ 理论** 四环闭合体系，预示对抗安全研究正向系统性方法转变。

### 3. 域适应 / 泛化  

| 编号 | 题目 | 贡献要点 | 方法新意 | 实验验证 |
|------|------|----------|----------|----------|
| 5 | **Gradual Domain Adaptation via Self‑Training of Auxiliary Models** | 提出 **AuxSelfTrain**：在 **演化中间域**（逐步混合源‑目标样本）上自训练辅助模型，显式最小化 **相邻域距离**。 | 采用 **隐式集合** 进行样本选择；可扩展到 **半监督 DA**。 | 在经典 DA 基准上取得显著提升。 |
| 7 | **Iterative Feature Matching: Toward Provable Domain Generalization with Logarithmic Environments** | 在 **对数规模环境** 下通过 **迭代特征匹配** 只需 **O(log dₛ)** 环境即可实现泛化，给出第一个 **理论保证** 的分布匹配方法。 | 对比 **IRM**、**DA** 等缺乏理论保证的算法，提供 **高概率** 泛化证明。 | 通过理论分析与合成实验验证。 |
| 11 | **Investigating the Role of Negatives in Contrastive Representation Learning** | 通过 **碰撞‑覆盖权衡理论** 说明负样本数应随 **概念数量** 成正比；在 NLP 与视觉任务上实验验证理论趋势。 | 提供 **负样本数量** 与 **数据概念数量** 的定量关系。 | NLP 实验吻合理论，视觉实验表现更复杂，提出未来研究方向。 |
| 12 | **Universum GANs: Improving GANs through contradictions** | 引入 **Universum** 样本（矛盾样本）并设计
