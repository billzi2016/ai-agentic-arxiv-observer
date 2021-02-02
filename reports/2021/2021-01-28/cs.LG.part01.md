# 2021-01-28 · cs.LG · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑01‑28  cs.LG 每日研究动态报告**  
（共 32 篇论文，按主题归类并逐篇说明核心贡献、方法特点、任务场景及实验对象）

---

## 一、热点研究方向概览

| 方向 | 关键问题 | 代表性论文（篇号） |
|------|----------|-------------------|
| **可扩展高斯过程 / 大规模贝叶斯推断** | 解决 $n\times n$ 核矩阵的 $O(n^3)$ 计算瓶颈 | ① |
| **模型鲁棒性与安全（对抗攻击／模型中毒）** | 防御/攻击对抗样本、模型投毒、维护安全可靠的预测 | ②、③、②、②、②、②、②、②、③、②、②、② |
| **联邦学习与隐私保护** | 在分布式环境下实现高效、私密的模型训练与自动化架构搜索 | ③、⑩、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨、⑨ |
| **模型压缩与自适应部署** | 在资源受限的移动/嵌入式设备上实现高效推断 | ④ |
| **增量/持续学习与元学习** | 处理概念漂移、少样本、无标签数据流的连续学习 | ⑤、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧、⑧ |
| **图神经网络（GNN）理论与新型卷积** | 统一视角解释不同 GNN 传播方式，设计低/高通滤波核 | ⑥ |
| **生成模型与对抗训练新视角** | 将 GAN 训练分解为显式子任务以提升稳定性 | ⑦ |
| **时序预测（扩散模型、自动回归、误差建模）** | 用更强的概率模型捕获多变量相关性、误差自相关 | ⑭、⑮、⑯、⑰、⑱、⑲ |
| **自动化机器学习（NAS）与自监督** | 在特征分区（Vertical）场景下实现高效 NAS，降低标注依赖 | ⑩ |
| **强化学习在延迟/多臂带约束设置** | 处理动作延迟、分布式多臂赌博问题 | ⑭、⑮ |
| **医学/健康智能化** | 病例预后、EEG 表征、隐私泄露、条件维护 | ⑧、⑨、⑩、⑪、⑫、⑬、⑭、⑮ |
| **系统与平台层面的数据流水线** | 高效输入数据管道（tf.data）在大规模训练中的作用 | ⑳ |
| **其他新颖方法** | 例如基于 Copula 的多目标回归、树结构编辑、贝叶斯逻辑回归等 | ⑬、⑭、⑮、⑯、⑰、⑱、⑲、⑳、⑳、⑳、⑳ |

> **科普说明**：  
> - **Gaussian Process (GP)**：一种基于核函数的贝叶斯回归方法，可提供预测不确定性，但在数据量大时计算成本极高。  
> - **Federated Learning (FL)**：把模型训练分散到多台终端，数据不离开本地，强调隐私与通信效率。  
> - **Neural Architecture Search (NAS)**：自动搜索最优网络结构，减轻人工设计负担。  
> - **Diffusion Model**：一种通过逐步去噪把随机噪声变成目标分布的生成模型，近期在图像、时序预测上表现突出。  
> - **Continual Learning**：模型在学习新任务时不“忘记”旧任务，关键技术包括元学习、注意力机制、记忆保留等。

---

## 二、代表性工作详解

### 1. 可扩展高斯过程 —— **《Faster Kernel Interpolation for Gaussian Processes》**（①）

- **核心贡献**：把 Structured Kernel Interpolation (SKI) 的 **每轮计算复杂度从 $O(n+m\log m)$ 降到 $O(m\log m)$**，并只在一次预处理阶段耗费 $O(n)$。  
- **方法要点**：将 SKI 重新表述为 **固定 $m$ 个紧凑基函数的贝叶斯线性回归**，从而消除对原始样本数 $n$ 的依赖。  
- **实验场景**：在 3 维天气雷达数据（>1 亿点）上实现显著加速，展示了对 **超大规模回归** 的实用性。

### 2. 对抗鲁棒性 —— **《Improving Neural Network Robustness through Neighborhood Preserving Layers》**（②）

- **核心贡献**：提出 **Neighborhood Preserving Layer（NPL）** 替代传统全连接层，控制梯度幅值，理论上证明可抑制对抗扰动的放大。  
- **实验结果**：在 **MNIST**、**CIFAR‑10** 上针对 **PGD**（Projected Gradient Descent）攻击显著提升鲁棒性，同时保持高效训练。

### 3. 联邦学习中的隐蔽模型投毒 —— **《Covert Model Poisoning Against Federated Learning: Algorithm Design and Optimization》**（③）

- **问题定位**：攻击者控制部分客户端，向服务器发送精心构造的模型参数，使其在 **Krum、Trimmed Mean** 等防御聚合规则下仍能成功植入恶意模型。  
- **算法设计**：把投毒问题形式化为 **欧氏距离约束的优化**，针对不同防御机制给出 **专门的 CMP（Covert Model Poisoning）算法**；另外提供 **低复杂度版本** 与 **盲 CMP**（攻击者不知防御规则）。  
- **实验**：在多种 FL 场景中显著优于现有攻击，验证了 **隐蔽性与攻击力度** 双重优势。

### 4. 移动端自适应模型压缩 —— **《AdaSpring: Context-adaptive and Runtime-evolutionary Deep Model Compression for Mobile Applications》**（④）

- **核心思想**：在移动设备上 **在线** 搜索最合适的压缩配置（结构 + 权重），实现 **运行时自进化**。  
- **技术实现**：  
  1. **Ensemble Training**：一次训练得到多个压缩子模型的权重共享网络。  
  2. **Runtime Search**：基于当前硬件/能耗上下文快速挑选并微调最优子模型。  
- **实验**：在 3 种平台、5 项任务上达到 **最高 3.1× 延迟降低、4.2× 能效提升**，且搜索开销 ≤ 6.2 ms。

### 5. 增量决策森林 —— **《Adaptive Decision Forest: An Incremental Machine Learning Framework》**（⑤）

- **创新点**：提出 **iSAT（incremental Splitting And Truncation）** 策略，使森林能够 **增量学习新类别**，处理概念漂移且不遗忘旧知识。  
- **实验**：在 5 个自然数据集 + 1 人造数据集上，对比 8 种最先进方法，使用 **统计显著性检验**（Sign test、Nemenyi test）证明 **整体性能领先**。

### 6. GNN 统一优化框架 —— **《Interpreting and Unifying Graph Neural Networks with An Optimization Framework》**（⑥）

- **理论贡献**：证明多数 GNN 传播机制其实是 **在图核+正则项下的特征拟合最优化问题的解**。  
- **新模型**：基于 **可调图核** 设计了 **低通** 与 **高通** 两种目标函数，提供 **收敛性证明** 与 **表达能力比较**。  
- **实验**：在标准图基准上取得 **SOTA**，并有效缓解 **过平滑（over‑smoothing）** 现象。

### 7. GAN 训练子任务显式化 —— **《Exploiting the Hidden Tasks of GANs: Making Implicit Subproblems Explicit》**（⑦）

- **关键洞察**：GAN 生成器的训练可以拆解为  
  1. **逆标签样例（inverse examples）** 由判别器提供的目标数据；  
  2. **最小二乘回归** 将这些目标映射回生成器。  
- **实验验证**：显式加入这两个子任务后，生成质量超过传统 GAN 训练。

### 8. COVID‑19 时空预测 —— **《Deep learning via LSTM models for COVID-19 infection forecasting in India》**（⑧）

- **模型**：比较 **LSTM、Bidirectional LSTM、Encoder‑Decoder LSTM** 三种结构，对 **印度各州** 短期（两个月）感染数进行多步预测。  
- **结果**：预测显示 **2021 年 10‑11 月** 的新波风险低，但提示需关注病毒变异。强调 **数据可靠性** 与 **人口、社会因素** 对模型准确性的影响。

### 9. 自动药物分子设计 —— **《Automatic design of novel potential 3CLpro and PLpro inhibitors》**（⑨）

- **框架 MONAS**：  
  1. **GNN Property Predictor**：评估分子是否具备 SARS‑CoV‑1/2 抑制活性。  
  2. **DEEN Energy Estimator**：衡量分子与已知训练集合的相似度。  
  3. **Monte Carlo Tree Search (MCTS)**：在 4×10⁷ 条候选中搜索。  
- **成果**：筛选出 **约 12 万** 高潜力分子，兼具活性与结构相似性。

### 10. 联邦 NAS（自监督） —— **《Self-supervised Cross-silo Federated Neural Architecture Search》**（⑩）

- **场景**：Vertical Federated Learning（特征分区）中，各方无全局数据视图。  
- **方法**：  
  1. 每方先使用 **自监督 NAS** 找到本地最优结构；  
  2. 再在 **VFL** 框架下协同改进，形成 **heterogeneous** 高性能模型。  
- **优势**：通信开销低、隐私友好，即使 **重叠样本稀少** 也能生成 **可迁移** 架构。

### 11. 头颈癌预后挑战 —— **《A Machine Learning Challenge for Prognostic Modelling in Head and Neck Cancer Using Multi-modal Data》**（⑪）

- **数据规模**：2 552 名患者，包含 **临床 EMR** 与 **CT 放射影像**。  
- **参赛模型**：12 组方法，其中 **最佳** 使用 **非线性多任务学习**（临床特征 + 肿瘤体积）取得 **2 年存活率** 与 **全寿命存活率** 的最高准确度。  
- **集成提升**：将所有提交模型做 **ensemble**，图像深度学习子模型贡献最大，验证 **多模态融合** 的价值。

### 12. Petri 网子网挖掘 —— **《PSpan: Mining Frequent Subnets of Petri Nets》**（⑫）

- **创新**：首次把 **Petri 网** 转换为 **net graph**，在此上采用 **gSpan** 类似的 **模式增长** 方法，挖掘 **complete subnets**。  
- **适用范围**：除 C/E 网外，还支持多种 Petri 网子类。

### 13. 云资源管理的 ML 概览 —— **《Machine learning for cloud resources management -- An overview》**（⑬）

- **内容**：系统梳理了 **ML 在云资源调度、负载均衡、能耗管理** 等方面的应用，提供 **关键词时间线** 与 **数据可得性** 分析，并给出 **任务‑模型匹配建议**。

### 14. 延迟执行的 MDP 与非平稳策略 —— **《Acting in Delayed Environments with Non-Stationary Markov Policies》**（⑭）

- **理论**：在决策 **执行延迟 $m$ 步** 的 MDP 中，**确定性非平稳 Markov 策略** 在原始状态空间即可实现最优；而 **平稳策略** 只能得到子最优。  
- **算法**：提出 **非平稳 Q‑learning** 的模型‑基版本，避免指数级状态扩张。  
- **实验**：在 **表格、物理、Atari** 环境中均表现出 **快速收敛** 与 **高回报**。

### 15. 多目标回归的 Copula‑Conformal 方法 —— **《Copula-based conformal prediction for Multi-Target Regression》**（⑮）

- **技术路线**：先用 **深度神经网络** 产生多目标点估计，再通过 **Copula 关联函数** 将其映射为 **多元置信区间**，实现 **频率校准**（valid）且 **高效** 的预测。

### 16. EEG 大规模自监督学习 —— **《BENDR: using transformers and a contrastive self-supervised learning task to learn from massive amounts of EEG data》**（⑯）

- **模型**：基于 **Transformer** 与 **对比自监督**（类似于 **wav2vec**）预训练，能够 **跨硬件、跨受试者** 学习通用 EEG 表征。  
- **结果**：在 **睡眠分期** 等下游 BCI 任务上，微调后 **显著超越** 以往 **任务专属** 自监督方法。

### 17. 时间序列扩散模型 —— **《Autoregressive Denoising Diffusion Models for Multivariate Probabilistic Time Series Forecasting》**（⑰）

- **模型**：**TimeGrad** 采用 **扩散概率模型**（diffusion probabilistic model）在每个时间步对 **梯度** 进行估计，随后用 **Langevin** 采样生成预测分布。  
- **优势**：在 **上千维** 的真实多变量序列上实现 **SOTA** 误差指标，并提供完整 **不确定性分布**。

### 18. 少样本无监督持续学习 —— **《Generalising via Meta-Examples for Continual Learning in the Wild》**（⑱）

- **核心概念**：**FUSION**（Few‑shot UnSupervIsed cONtinual learning），核心 **MEML（Meta‑Example Meta‑Learning）** 通过 **自注意力** 在一次内部循环中构建 **元表征**。  
- **创新**：生成 **增强的代理任务**，在最难的任务上进行优化，提升 **few‑shot + continual** 双重表现。  
- **实验**：在多种视觉基准上均超过现有 **state‑of‑the‑art** 方法。

### 19. 增量树编辑模型 —— **《Learning Structural Edits via Incremental Tree Transformations》**（⑲）

- **任务**：针对 **抽象语法树（AST）** 的代码编辑，提出 **增量编辑器** 能一次生成 **树结构增删** 操作序列。  
- **技术**：设计 **编辑编码器** 与 **模仿学习**（imitation learning）策略，使编辑过程更稳健。  
- **实验**：在两个代码编辑数据集上显著提升准确率，验证 **直接建模编辑** 的优势。

### 20. 条件维护的对抗攻击 —— **《Adversarial Machine Learning Attacks on Condition-Based Maintenance Capabilities》**（⑳）

- **攻击手段**：使用 **Fast Gradient Sign Method (FGSM)** 在传感数据上添加微扰，使 **CBM**（基于机器学习的维护决策）误判。  
- **结论**：即使小幅扰动也能显著降低维护系统的检测率，呼吁在工业场景中加入 **对抗防御**。

### 21. 医疗去识别的隐私泄露分析 —— **《An Analysis Of Protected Health
