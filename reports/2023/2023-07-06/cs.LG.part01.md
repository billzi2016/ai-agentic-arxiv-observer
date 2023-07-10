# 2023-07-06 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑06  cs.LG（机器学习）每日研究动态报告**  
（共 44 篇论文，全文基于摘要，未做任何猜测或补充）

---

## 一、当日热点研究方向概览

| 方向 | 涉及论文编号 | 主要焦点 |
|------|--------------|----------|
| **生成模型与结构对称性** | 1、19、14 | 物质/图像生成过程中的对称约束、混合精度量化、隐空间走访 |
| **对比学习与自监督** | 2、9、10、24、28、33 | 多相似度对比损失、动态图预训练、策略对比模仿、梯度解释、测试时自适应、非线性标量化 |
| **主动学习与不确定性** | 3、7、5、16 | 等价损失视角、置信度级联、任务级评估、回归拒绝学习 |
| **强化学习（RL）及其安全/离线/层次化** | 4、6、11、12、20、29、30、31、43 | 能动性（empowerment）层次化、数据不平衡离线RL、迭代CVaR风险RL、人类反馈、部分可观测学习、工业资源分配基准、教师引导RL、聚类参数选取、动态图系统建模 |
| **公平性、偏差与隐私** | 13、36、35、38、44 | 通过潜变量估计实现公平、噪声保护属性、归因方法的脆弱性、治疗效应 disentangled 表示、社交媒体饮食失调检测 |
| **模型压缩：剪枝 vs 量化** | 14、17、18、22、34、40 | 混合精度量化、剪枝/量化对比、音频 COVID-19 检测、检索增强LLM的数据重要性、异构嵌入调度、天线阵列自监督 |
| **元学习 / Few‑Shot / 迁移学习** | 5、18、22、28、41 | 任务层评估、音频迁移学习、检索增强LLM、测试时适配基准、药物推荐 |
| **图/网络结构学习** | 9、26、31、37、41 | 动态图对比预训练、无社会假设的符号图、时空图模型、球面调和分析、药物推荐的图注意力 |
| **可信度、解释性与安全** | 24、35、32、30、45（无） | 迁移解释、归因脆弱性、对抗模型不确定性、DENCLUE 参数选取、（暂无） |
| **领域应用** | 15、21、23、39、42、43、45（无） | 传感器放置、人工专家–人类混合、OD 旅行时估计、智能电网攻击检测、钢材表面粗糙度、轻量时间序列模型、（暂无） |

> **总体观察**  
1. **对称性与生成模型**在材料科学、医学隐私等场景受关注，尤其通过 **score‑based diffusion** 与 **对称约束概率模型** 来保证生成结果的物理合法性。  
2. **对比学习**继续扩展到多相似度、动态图、策略空间等更复杂的相似度定义，说明对 “相似” 的认知正从单一度量走向多维度、任务感知的方向。  
3. **强化学习**呈现出 **安全/风险**（Iterated CVaR、Human‑in‑the‑Loop） 与 **离线/数据偏斜**（Imbalanced Datasets） 两大细分，且出现 **层次化** 与 **教师引导** 的新框架，显示 RL 正在从理论可证明走向工业落地。  
4. **模型压缩**方向出现了系统性的 **剪枝 vs 量化** 对比实验，结论倾向于 **量化更具优势**，但在极端压缩比下仍有剪枝的空间。  
5. **公平性与隐私** 研究从 **潜在解释变量估计**、**噪声属性处理** 到 **生成模型的隐私走访**，体现了机器学习向社会、伦理层面的深化。  

---

## 二、代表性工作细分与核心贡献

### 1. 生成模型与对称约束

| 编号 | 题目 | 方法核心 | 任务/实验 | 亮点 |
|------|------|----------|-----------|------|
| 1 | **Towards Symmetry‑Aware Generation of Periodic Materials** | - 采用 VAE 生成原子类型、晶格长度与角度  <br> - 使用 **score‑based diffusion** 生成原子坐标，加入 **symmetry‑aware probabilistic model** 使扩散过程保持材料对称性 | 随机材料生成、属性优化 | 理论上对所有材料对称变换保持不变，代码已开源（AIRS） |
| 19 | **A Privacy‑Preserving Walk in the Latent Space of Generative Models for Medical Applications** | - 通过 **auxiliary identity classifier** 引导演化的非线性潜空间路径 <br> - 相比线性插值，碰撞真实样本的风险更低 | 医疗图像（结核、糖尿病视网膜）生成用于训练 | 在保持隐私的同时，生成样本仍可支撑下游模型的性能 |

### 2. 对比学习与自监督

| 编号 | 题目 | 方法核心 | 任务/实验 | 亮点 |
|------|------|----------|-----------|------|
| 2 | **Multi‑Similarity Contrastive Learning** | - **MSCon** 损失：同时利用多个相似度度量 <br> - 自动学习每个相似度的权重（基于不确定性） | 图像分类、跨域任务 | 对不确定相似度降权，提升 **in‑domain / out‑of‑domain** 表现 |
| 9 | **CPDG: A Contrastive Pre‑Training Method for Dynamic Graph Neural Networks** | - **结构‑时间子图采样器** <br> - **结构‑时间对比预训练** 方案 | 大规模动态图预训练（科研+工业） | 在三种迁移设置下均优于已有方法 |
| 10 | **Policy Contrastive Imitation Learning** | - 对 **policy** 进行对比学习，构造 **余弦相似度奖励** <br> - 形式上是 AIL 目标的加强版 | DeepMind Control 套件 | 通过更平滑的奖励提升模仿学习性能 |
| 24 | **Generalizing Backpropagation for Gradient‑Based Interpretability** | - 将反向传播视为 **semiring** 运算的特例 <br> - 推导更广义的梯度图统计（最高权重路径、熵等） | 合成数据、BERT SVA 任务 | 验证梯度流量能度量组件重要性，揭示自注意力关键路径 |
| 28 | **Benchmarking Test‑Time Adaptation against Distribution Shifts in Image Classification** | - 统一 **PyTorch** 框架，系统评估 13 种 TTA 方法 <br> - 覆盖 **online/offline、instance/batch/domain** 适配 | CIFAR‑10‑C / CIFAR‑100‑C / ImageNet‑C / DomainNet / Office‑Home | 为 TTA 提供公平、可复现的基准 |
| 33 | **Optimal Scalarizations for Sublinear Hypervolume Regret** | - 使用 **随机权重的非线性标量化** 达到 **$O(T^{-1/k})$** 超体积后悔上界 <br> - 在 **多目标随机线性老虎机** 中给出新分析 | 多目标优化实验 | 理论证明非线性标量化在探索凹形 Pareto 区域时优势明显 |

### 3. 主动学习与不确定性

| 编号 | 题目 | 方法核心 | 任务/实验 | 亮点 |
|------|------|----------|-----------|------|
| 3 | **Understanding Uncertainty Sampling via Equivalent Loss** | - 引入 **等价损失** 概念，解释不确定抽样对应的目标函数 <br> - 在二分类下证明 **凸性** 与 **样本复杂度** | 二分类主动学习 | 理论统一了各种不确定度度量，给出被动学习的上界 |
| 7 | **When Does Confidence‑Based Cascade Deferral Suffice?** | - 给出 **最优延迟规则** 的理论刻画 <br> - 分析置信度基准在 **下游模型为专家、标签噪声、分布漂移** 时的失效情形 | 级联分类器 | 提出后置延迟机制，可在上述三类场景显著提升性能 |
| 5 | **Evaluating the Evaluators: Are Current Few‑Shot Learning Benchmarks Fit for Purpose?** | - 首次对 **任务层面** 进行评估，比较 **交叉验证、Bootstrap** 在 **模型选择 / 性能估计** 中的表现 | 多个 Few‑Shot 基准 | 结论：低折交叉验证估计最可靠，现有基准不适合任务级评估 |
| 16 | **When No‑Rejection Learning is Consistent for Regression with Rejection** | - 研究 **回归任务的拒绝学习**，给出 **弱实现条件** 下的 **一致性** 证明 <br> - 在无弱实现时提供误差上界 | 回归 + 拒绝 | 实证表明“全数据学习”在多数情况下更有优势 |

### 4. 强化学习（RL）与安全/离线/层次化

| 编号 | 题目 | 方法核心 | 任务/实验 | 亮点 |
|------|------|----------|-----------|------|
| 4 | **Hierarchical Empowerment** | - 新的 **变分下界** 计算短时 **empowerment** <br> - **层次结构** 将 empowerment 延伸至指数级时间尺度 | 机器人任务（ant navigation） | 四层代理覆盖面积比前作扩大两阶 |
| 6 | **Offline Reinforcement Learning with Imbalanced Datasets** | - 将 **CQL** 与 **检索过程** 结合，回溯相似经验 | 多项 D4RL 变体的 **不平衡** 数据集 | 在强偏斜数据上显著优于基线 |
| 11 | **Provably Efficient Iterated CVaR Reinforcement Learning with Function Approximation and Human Feedback** | - **Iterated CVaR** 风险目标 <br> - 引入 **人类反馈** 作为约束 <br> - 提供 **样本复杂度上界** 与 **匹配下界**（线性情形） | 安全 RL 场景 | 首次给出在人机混合系统中的风险 RL 理论保证 |
| 12 | **Sample‑Efficient Learning of POMDPs with Multiple Observations In Hindsight** | - **多观测回溯** 反馈模型 <br> - 定义 **可揭示** 与 **可区分** 子类，使样本效率提升 | 部分可观测马尔可夫过程 | 放宽了传统 **显式可揭示** 的线性独立假设 |
| 20 | **ContainerGym** | - 基于真实工业 **资源分配** 场景的 RL 基准 <br> - 支持可配置难度、维度 | 对比 **PPO, TRPO, DQN** | 揭示这些算法在实际资源调度中的局限 |
| 29 | **TGRL: An Algorithm for Teacher Guided Reinforcement Learning** | - **动态权衡** 教师指导 vs 奖励 <br> - 通过 “如果没有教师会怎样” 的 **对照** 来调节 | 多任务 domain 实验 | 省去手工调参，显著超越强基线 |
| 30 | **Optimal Bandwidth Selection for DENCLUE Algorithm** | - 提出 **最优参数** 计算方法，填补 DENCLUE 参数选取空白 | 密度聚类实验 | 为老旧但仍有价值的聚类算法提供实用改进 |
| 31 | **Sparse Graphical Linear Dynamical Systems** | - **Dynamic Graphical Lasso (DGLASSO)** 将 **静态图** 与 **因果时序** 融合 <br> - 采用 **块交替 MM** 求解 | 合成时间序列 | 同时捕获静态关联与动态因果，收敛性有理论保障 |
| 43 | **FITS: Modeling Time Series with $10k$ Parameters** | - 在 **复频域** 进行插值、截断高频，仅保留关键频谱 <br> - 参数量约 **10k**，实现 **预测 / 异常检测** | 多个时间序列基准 | 轻量化到可在边缘设备直接部署 |

### 5. 公平性、偏差与隐私

| 编号 | 题目 | 方法核心 | 任务/实验 | 亮点 |
|------|------|----------|-----------|------|
| 13 | **BaBE: Enhancing Fairness via Estimation of Latent Explaining Variables** | - **贝叶斯推断 + EM** 估计潜在解释变量 **E** <br> - 决策基于 **E** 而非受偏的 **Z** | 合成与真实数据集 | 在保证公平的同时保持高准确率 |
| 36 | **When Fair Classification Meets Noisy Protected Attributes** | - 系统比较 **属性依赖 / 噪声容忍 / 属性盲** 三类公平算法 | 四个真实数据 + 合成噪声 | 表明 **属性盲/噪声容忍** 可在噪声属性下匹配属性依赖的表现 |
| 35 | **A Vulnerability of Attribution Methods Using Pre‑Softmax Scores** | - 揭示 **模型微调**（不改变输出）即可破坏基于 **pre‑softmax** 的归因解释 | 说明性实验 | 警示解释方法的安全性，提示需更稳健的归因技术 |
| 38 | **Assisting Clinical Decisions for Scarce Treatment via Disentangled Latent Representation** | - **Treatment VAE (TVAE)** 将治疗决策、潜在表征、反事实结果统一建模 <br> - 采用 **解耦、分布匹配、标签平衡** 生成 | COVID‑19 ECMO 数据（国际/机构） | 在倾向评分、事实/反事实预测上均显著优于 SOTA |
| 44 | **A Novel Site‑Agnostic Multimodal Deep Learning Model to Identify Pro‑Eating Disorder Content on Social Media** | - **RoBERTa + MaxViT** 融合文字与图像 <br> - 多平台（Twitter、Tumblr、Reddit）部署 | 分类准确率 95.9%；对历年 hashtag 进行时间序列分析 | 证明多模态深度模型可捕获长期社区情绪趋势 |

### 6. 模型压缩：剪枝 vs 量化 & 相关硬件加速

| 编号 | 题目 | 方法核心 | 实验/评估 | 结论 |
|------|------|----------|-----------|------|
| 14 | **Free Bits: Latency Optimization of Mixed‑Precision Quantized Neural Networks on the Edge** | - **硬件无关可微搜索** + **硬件感知启发式** <br> - 在 RISC‑V 多核 MCU 上部署 | MobileNetV1/V2 在 ImageNet 上 | 与全 8‑bit模型相比，延迟降低最高 28.6%，精度几乎无损 |
| 17 | **Pruning vs Quantization: Which is Better?** | - 解析 **误差上界** 与 **下界** <br> - 大规模实验（8 个模型 × 3 任务） | 实证显示在多数压缩比下 **量化** 更优；极端高压缩比时 **剪枝** 仍有优势 |
| 18 | **Transfer Learning for the Efficient Detection of COVID‑19 from Smartphone Audio Data** | - 探索 **VGGish, YAMNET, L³‑Net** 的 **特征提取 / 微调** <br> - 4 数据集共 13,447 条音频 | L³‑Net 在 PR‑AUC 上领先 12.3
