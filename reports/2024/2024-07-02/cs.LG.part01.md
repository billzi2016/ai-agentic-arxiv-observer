# 2024-07-02 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑02 cs.LG 每日研究动态报告**  
（共 53 篇论文，全文基于摘要撰写，未经任何推断或增补）

---

## Ⅰ 热点方向概览

| 主流研究主题 | 涉及篇数 | 关键技术/关键词 |
|------------|----------|----------------|
| **大规模语言模型（LLM）在新任务中的零‑shot 与定制化** | 7（1、3、4、14、18、52、31） | 生成式文本评分、In‑Context RL、文本‑条件扩散奖励、天气预报、成本‑有效的奖励模型、特征选择 |
| **图神经网络（GNN）可解释性、适应性与异常检测** | 9（2、6、8、9、10、19、39、40、45） | Core Knowledge Learning、全局交互模式、Diff‑GRAF、稀疏几何 MPNN、双超球面对比学习、反事实数据增强、图缩减对后门鲁棒性、线性子模带臂Bandit |
| **扩散模型在生成、插补与强化学习中的跨模态应用** | 5（4、12、44、50、14） | 文本‑感知扩散奖励、潜在扩散气候模拟、表格数据扩散、独立条件指导（ICG）/时间步指导（TSG） |
| **强化学习（RL）与模型‑基方法的高效训练** | 5（3、4、23、36、42） | Dueling Bandits LLM、文本‑感知奖励、物理‑感知模型、两步 Q‑Learning、跨任务世界模型（PWM） |
| **隐私、联邦学习与资源受限训练** | 5（13、22、46、33、41） | 贡献动量、攻击感知噪声标定、8‑bit FP8 联邦学习、量化最小化同步训练（QSync）、模型排列+最小二乘合并（PLeaS） |
| **数据‑中心评估、特征工程与自动化建模** | 3（17、30、38） | 数据‑中心评价、工业数字孪生、任务模式语言 |
| **其他新颖方法** | 13（5、7、11、15、20、24、25、27、28、32、34、35、43、48） | 硬件‑友好 Verilog 数据集、几何中点生成、终止可微树专家、Gray Labeling、等分布分段训练、MALT 攻击、参数选择式持续测试适配、自由 CG 变换、对比药‑病交互、SGD‑SDE 分析、校准‑驱动主动学习、协商式级联推理、稀疏多输出 GP、层级稀疏需求预测 |

> **总体趋势**：  
> 1. **LLM 正向跨域迁移**：从文本评分到强化学习决策、特征选择，再到天气预报，展示了通用语言模型的零‑shot 能力与对提示（prompt）敏感性的系统性研究。  
> 2. **GNN 从局部解释走向全局可解释**：通过核心子图、全局交互模式、图‑自适应激活函数等手段，提升了对图级任务的可解释性与跨域适应性。  
> 3. **扩散模型成为多模态生成的统一框架**：在图像、表格、气候、强化学习奖励等领域均采用扩散过程，实现了“零样本”或“一键式”生成。  
> 4. **资源受限与隐私需求推动高效训练**：FP8 联邦学习、量化混合精度同步、主动学习构建低成本奖励模型等工作凸显了在算力/隐私受限环境下的算法创新。  
> 5. **数据‑中心思路重新审视模型评估**：对 Tabular 数据的深度特征工程、工业数字孪生的学习范式、任务模式语言等尝试，呼吁从“模型”转向“任务/数据”本身。

---

## Ⅱ 代表性工作细分解读

### 1️⃣ 大语言模型（LLM）系列

| 编号 | 题目 | 核心贡献 | 方法亮点 | 适用场景 |
|------|------|----------|----------|----------|
| **1** | Automated Text Scoring in the Age of Generative AI for the GPU‑poor | 在消费级硬件上 finetune 小规模开源 GLM，完成自动作文评分并探索**模型生成反馈**的可行性 | 对 GPU‑poor 环境的 **性能‑效率评估**，使用**提示生成解释**（feedback） | 教育评测、低算力部署 |
| **3** | Beyond Numeric Rewards: In‑Context Dueling Bandits with LLM Agents | 首次系统评估 LLM 零‑shot 在 **Dueling Bandits**（无状态偏好 RL）中的**弱/强 regret**表现 | 提出 **LEAD** 框架：LLM + 经典 DB 算法的细粒度交互 | RL 决策辅助、跨域偏好学习 |
| **4** | Text‑Aware Diffusion for Policy Learning (TADPoLe) | 将 **冻结的文本‑条件扩散模型** 用作 **零样本奖励**，直接在 Humanoid、Dog、Meta‑World等环境学习自然语言指定行为 | 通过扩散模型捕获“自然度”先验，**无需演示或手工奖励** | 机器人、游戏行为学习 |
| **14** | GPTCast: a weather language model for precipitation nowcasting | 用 **GPT** 读取 **量化 VAE** 编码的雷达图像 token，生成 **不依赖随机性** 的降水集合预报 | 新颖的 **重建损失** 解决降雨分布偏斜，输出 **可靠不确定性** | 气象短时预报、灾害响应 |
| **18** | Cost‑Effective Proxy Reward Model Construction with On‑Policy and Active Learning | 用 **on‑policy 查询** + **主动学习** 仅用极少标注生成 **奖励模型**，随后放大 9 倍的偏好标注，用于 **RLHF** | 首次把 **主动选择** 与 **在线采样** 结合，实现 **1.7k** 查询即可提升 1%+ 评测 | 大语言模型微调、RLHF 低成本化 |
| **52** | LLM‑Select: Feature Selection with Large Language Models | 仅凭特征名称和任务描述，LLM（尤其是 GPT‑4）即可输出 **特征重要性分数**，效果媲美国标 LASSO 等 | **零样本**、**跨模型**、**跨领域**（如医疗）特征挑选 | 数据收集规划、特征预筛选 |
| **31** | How to Boost Any Loss Function | 理论上证明 **任何** 损失函数（包括非凸、非连续）均可使用 **Boosting** 仅需 **0 阶信息**；提供基于 **量子微积分** 的构造 | 把 **Boosting** 与 **梯度信息** 完全解耦，开启新型 **零阶优化** 视角 | 损失函数不易求导的任务（如黑箱模型） |

> **综述**：这些工作共同展示了 LLM **零-shot** 能力的边界与提升路径：从 **提示工程**、**外部算法融合**（LEAD、主动学习）到 **专用数据集/任务描述**（特征选择），并在 **资源受限**（GPU‑poor、少标注）下保持实用性。

### 2️⃣ 图神经网络（GNN）与可解释/异常方向

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|----------|
| **2** | Core Knowledge Learning Framework for Graph Adaptation and Scalability Learning | 引入 **Core Knowledge Learning（CKL）**：学习 **核心子图** 并通过 **域适配** 与 **少样本学习** 提升图分类的 **可扩展性/鲁棒性** | 三大模块：**核心子图子模块**、**域适配**、**Few‑shot** | 在社交、推荐、生物信息等多域数据上显著超越 SOTA |
| **6** | Unveiling Global Interactive Patterns across Graphs: Towards Interpretable GNNs | 提出 **Global Interactive Pattern（GIP）**：先聚类节点形成全局交互实例，再匹配 **自解释图原型**，实现 **图级** 可解释性 | 通过 **约束图聚类 + 原型匹配**，可视化全局决策依据 | 合成与真实基准均显示解释性显著提升，性能竞争 |
| **8** | DiGRAF: Diffeomorphic Graph‑Adaptive Activation Function | 基于 **CPAB 转换** 加 **GNN** 学习 **图自适应可微分激活函数**，兼具 **可微、界内、效率** | 端到端学习激活函数的 **图形变形** 特性 | 多任务、多个数据集均优于传统激活 |
| **9** | On the Expressive Power of Sparse Geometric MPNNs | 证明 **稀疏邻居（近邻）** 条件下，带 **旋转等变** 特征的 MPNN 仍可区分 **通用非同构几何图**；提出 **EGENNET** 满足理论保证 | 将 **全连接** 条件放宽至 **连通图/全局刚性图** | 合成与化学基准实验均验证优势 |
| **10** | HC‑GLAD: Dual Hyperbolic Contrastive Learning for Unsupervised Graph‑Level Anomaly Detection | 首次在 **UGAD** 中结合 **超图卷积** 与 **双超球面对比学习**，捕获高阶节点群与层级结构 | **金色 motif** 构造超图，**超球面嵌入** 同时学习图/超图 | 13 个真实图数据集表现领先 |
| **19** | Counterfactual Data Augmentation with Denoising Diffusion for Graph Anomaly Detection | 用 **异质指针网络** 检测潜在异常，再通过 **图‑特定扩散模型** 将正常邻居翻译为异常，形成 **反事实邻居**，提升异常表示可分性 | **扩散‑生成** + **反事实增强** | 四个基准提升 2–3% 多项指标 |
| **39** | On the Robustness of Graph Reduction Against GNN Backdoor | 系统评估 **6 种图压缩** 与 **6 种图稀疏** 方法在 **3 类后门攻击/3 种 GNN** 上的鲁棒性 | 发现某些压缩方式 **削弱**，而有的甚至 **放大** 攻击成功率 | 为安全‑高效 GNN 训练提供防御指引 |
| **40** | Beyond Full Poisoning: Effective Availability Attacks with Partial Perturbation | 提出 **Parameter Matching Attack (PMA)**，在只能扰动 **部分数据** 的条件下仍能导致 **30%+** 性能下降 | 优化扰动使混合数据训练得到 **“差模型”** | 四个数据集实验验证攻击强度 |
| **45** | Linear Submodular Maximization with Bandit Feedback | 解决 **线性组合子模函数** 在 **Bandit** 反馈下的近似最大化，提出 **自适应分配** 算法，利用线性结构显著提升样本效率 | 将 **线性带臂** 技术迁移至 **子模** 优化 | 在移动推荐实验中显著降低查询数 |

> **综述**：这些工作从 **结构核心学习**、**全局交互模式**、**图自适应激活**、**稀疏几何表达能力**到 **高阶、超图、超球面** 的异常检测，展示了 **GNN 正在突破局部邻域解释的瓶颈**，并且 **安全性、鲁棒性** 成为不可回避的研究点。

### 3️⃣ 扩散模型的跨域突破

| 编号 | 题目 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **4**（同上） | Text‑Aware Diffusion for Policy Learning | 用 **文本‑条件扩散** 生成 **零样本奖励** |
| **12** | Latent Diffusion Model for Generating Ensembles of Climate Simulations | **VAE + Denoising Diffusion** 产生高分辨率气候模拟集合，实现 **低内存、快速生成** |
| **44** | Diffusion Models for Tabular Data Imputation and Synthetic Data Generation | 引入 **条件注意力**、**Transformer 编码‑解码器** 与 **动态掩码**，统一实现 **缺失填补** 与 **合成数据** |
| **50** | No Training, No Problem: Rethinking Classifier‑Free Guidance for Diffusion Models | 提出 **独立条件指导（ICG）** 与 **时间步指导（TSG）**，无需额外无条件模型即可实现 **CFG** 效果 |
| **14**（同上） | GPTCast | 将 **GPT** 与 **量化 VAE** 对齐，实现 **雷达降水集合预报** |

> **共性**：这些工作均把 **扩散模型的潜在分布学习** 与 **外部条件（文本、时间步、气候变量）** 结合，实现 **零样本/少样本** 的生成或奖励，验证了扩散框架的 **多模态兼容性**。

### 4️⃣ 强化学习与模型‑基方法的高效化

| 编号 | 题目 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **3**（同上） | Beyond Numeric Rewards… | LLM + DB 算法的 **LEAD** 框架 |
| **4**（同上） | Text‑Aware Diffusion… | **扩散奖励** 替代人工奖励 |
| **23** | Physics‑Informed Model and Hybrid Planning… | 通过 **物理感知模型** 生成 **想象轨迹**，并 **混合规划** 提升样本与时间效率 |
| **36** | Two‑Step Q‑Learning | 提出 **两步 Q‑Learning**（无重要性抽样），收敛性和 **平滑版**（log‑sum‑exp） 的理论保证 |
| **42** | PWM: Policy Learning with Multi‑Task World Models | **多任务世界模型** + **一阶优化**，在 152 维动作空间下 80 任务实现 27% 以上提升 |

> **亮点**：将 **大模型（LLM、扩散）** 与 **传统 RL 算法** 结合，或通过 **物理先验** 与 **模型‑基规划** 形成 **混合学习**，显著降低对环境交互的样本需求。

### 5️⃣ 隐私、联邦学习与资源受限训练

| 编号 | 题目 | 核心贡献 | 方法亮点 |
|------|------|----------|----------|
| **13** | Contribution Evaluation of Heterogeneous Participants in Federated Learning via Prototypical Representations | 通过 **类贡献动量（class contribution momentum）** 在 **无辅助测试集** 场景下评估异构参与者贡献 |
| **22** | Attack‑Aware Noise Calibration for Differential Privacy | 直接将 **噪声尺度** 标定到 **攻击风险**（而非 ε），实现更高效的 DP 训练 |
| **33** | QSync: Quantization‑Minimized Synchronous Distributed Training Across Hybrid Devices | 在 **异构 GPU** 环境下利用 **层级混合精度预测器** 与 **邻域感知成本映射** 实现 **量化最小化同步** |
| **46** | Towards Federated Learning with On‑device Training and Communication in 8‑bit Floating Point | 将 **FP8** 训练用于 **联邦学习**，在保持 FP32 全局模型的前提下实现 **≥ 2.9×** 通信压缩 |
|
