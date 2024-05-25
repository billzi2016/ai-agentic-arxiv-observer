# 2024-05-21 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑05‑21 cs.LG 研究动态报告  
**数据来源**：当日 arXiv cs.LG 类别（共 57 篇论文），全部基于标题与摘要撰写。  
**报告目标**：梳理当日热点方向、归纳代表性工作、提炼新颖方法与趋势，并为非专业读者提供可读的科普解释。

---

## 一、整体概览  

| 方向 | 论文数量 | 主要技术关键词 | 典型任务/应用 |
|------|----------|----------------|---------------|
| **图神经网络 & 图结构学习** | 10 | GNN、图注意力、图卷积、图解释、图转移学习、等价变换 | 交通/城市预测、车辆路径规划、分子属性解释、物理动力学模拟 |
| **Transformer 及其变体** | 9 | Forward‑Forward、KV‑Cache、Cross‑Layer Attention、结构化矩阵、稀疏注意力、LLM 对齐 | 长序列时间序列预测、低功耗 IoT 通道估计、触觉感知、化学/蛋白质生成 |
| **物理‑感知 / PDE‑驱动学习** | 7 | Physics‑Informed Neural Nets (PINN)、Gaussian Process、有限元、拉普拉斯方程、润滑、板弯曲 | 热传导、润滑分析、结构健康监测、物理方程求解 |
| **大模型 (LLM) 与多任务** | 6 | LLM、提示工程、序列偏好优化、暗知识、模型压缩、噪声标签 | 轨迹分析、偏好对齐、知识蒸馏、压缩/量化、噪声学习 |
| **强化学习 / 规范学习** | 5 | 强化学习、策略梯度、离线/在线学习、保守世界模型、紧急调度 | 车辆路径、紧急响应站点、模仿学习、策略梯度改进 |
| **鲁棒/异常检测 & OOD** | 4 | 过置信度、Loss Entropy、异常检测、对抗后门 | OOD 检测、异常停止、后门模拟 |
| **可解释性与公平性** | 4 | 模型解释、Motif、公平数据删减、热力学约束 | 分子解释、患者路径解释、数据公平、热力学约束 |
| **其他新颖方法** | 12 | 低功耗通道估计、M‑concave 在线学习、梯度守恒、混合压缩、自动化审计、噪声标签生成、等 | IoT、在线组合优化、能耗节约、法规审计、噪声学习、噪声标签生成、能源‑效能 AI 等 |

> **总体趋势**：  
> 1. **“图‑Transformer 融合”** 越来越多——从 **Spatio‑Temporal Graph Prompting (STGP)**、**Equivariant Spatio‑Temporal Attentive Graph Networks (ESTAG)** 到 **Cross‑Layer Attention (CLA)**，研究者在探索如何把图结构的局部依赖与 Transformer 的全局注意力结合，以提升跨域、跨任务的迁移能力。  
> 2. **物理感知学习** 正在突破传统 PINN 的局限，**有限元‑驱动的 Operator Learning (FOL)**、**可训练 Fourier 特征的多尺度润滑网络**、**Physics‑Informed GP for Kirchhoff‑Love plates** 展示了 **“少数据、无监督、任意几何”** 的强大潜力。  
> 3. **大模型的高效训练与部署** 仍是热点：**Forward‑Forward Net 免反向传播**、**FAdam‑自然梯度 Adam**、**KV‑Cache 跨层共享 (CLA)**、**ReALLM‑低比特压缩** 以及 **Energy Rank Alignment (ERA)** 等方法均致力于 **降低算力/显存需求、提升推断速度**。  
> 4. **可解释性、公平性与安全审计** 成为**AI 伦理**的必然延伸：**MAGE（基于 Motif 的 GNN 解释）**、**FairDo（公平数据删减）**、**Pragmatic Auditing（ML 系统审计框架）**、**Backdoor 仿真平台** 等工作提供了 **从模型内部到系统层面的可审计工具**。

下面逐一按方向展开，先概括共性，再对每篇论文给出**核心贡献、关键技术、实验对象/评估指标**。

---

## 二、热点方向详解  

### 1. 图神经网络（GNN）与图结构学习  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[4] Prompt‑Based Spatio‑Temporal Graph Transfer Learning** | 提出 **STGP**：统一多任务（预测、克里金、外推）为同一模板，使用 **learnable prompts** 进行域/任务迁移 | 1️⃣ 任务无关网络架构 2️⃣ 两阶段 Prompt 训练（domain → task） | 城市计算三任务，提升最高 **10.7 %** |
| **[8] How Universal Polynomial Bases Enhance Spectral GNNs** | 分析 **异质性（heterophily）** 对多项式滤波器的影响，构造 **UniBasis**（异质+同质基）并实现 **UniFilter** | 基于谱特性自适应多项式基，抑制 **over‑smoothing / over‑squashing** | 多种合成/真实图，验证对异质图的鲁棒性 |
| **[9] GASE: Graph Attention Sampling with Edges Fusion** | 引入 **边融合的自适应图注意力采样**，通过多头注意挑选高度相关邻居与边，配合 **actor‑critic** 加速收敛 | 1️⃣ 采样层结合 **edge‑fusion** 2️⃣ 训练时自适应选择子图 | 车辆路径问题 (VRP) 多数据集，提升 **2.08‑6.23 %** |
| **[14] MAGE: Motif‑Based GNN Explanations** | 将 **分子子结构（motif）** 作为解释单元，采用注意力学习类特定 motif 并生成合法子图 | 1️⃣ Motif 分解 2️⃣ 类别专属 attention 3️⃣ 生成器保证结构有效 | 6 大分子数据集，显著提升解释可读性与准确性 |
| **[15] Unleash GNNs from Heavy Tuning** | **GNN‑Diff**：基于 **条件潜在扩散模型** 从轻调 checkpoint 学习生成高质量 GNN 参数 | 1️⃣ 学习轻调 checkpoint 的分布 2️⃣ 直接生成参数，无需大规模搜索 | 多图任务实验，生成的 GNN 超越完整 Grid‑Search |
| **[29] Equivariant Spatio‑Temporal Attentive Graph Networks (ESTAG)** | 结合 **等价性 (equivariance)** 与 **时空注意力**，提出 **EDFT** 提取历史周期并分别进行空间/时间消息传递 | 1️⃣ 等价离散傅里叶变换 (EDFT) 2️⃣ 空间模块 + 时间模块 (前向注意 + 等价池化) | 分子、蛋白质、宏观三大真实数据集，优于传统时空 GNN 与等价 GNN |
| **[42] FedASTA: Federated Adaptive Spatio‑Temporal Attention** | 在 **联邦学习** 框架下构建 **自适应时空图**：客户端提取趋势，服务器基于聚合趋势生成动态图 | 1️⃣ 客户端时序分解 2️⃣ 服务器端自适应图构造 3️⃣ 掩码空间注意力 | 五大交通流数据集，联邦设置下的 **SOTA** |
| **[43] Graph Neural Networks Informed Locally by Thermodynamics** | 将 **metriplectic（热力学）约束** 本地化，避免全局矩阵组装，保持 GNN 局部结构 | 局部热力学偏置 → 直接节点层级实现 | 固体/流体力学实验，展示 **数倍** 计算加速与良好推广 |
| **[24] Blind Separation of Vibration Sources using Deep Learning and Deconvolution** | 两阶段网络 + ** whitening‑based deconvolution (WBD)**，实现 **无先验** 的齿轮/轴承信号分离 | 1️⃣ Dilated CNN 提取齿轮信号 2️⃣ 对残差做对数包络估计轴承信号 3️⃣ WBD 消除传递函数影响 | 仿真+真实机械实验，早期轴承故障检测 |
| **[9] GASE**（已列） | – | – | – |

**共性解读**  
- **跨域/跨任务 Prompt** 与 **等价/自适应注意力** 成为提升 **迁移/泛化** 的关键手段。  
- **结构约束（热力学、等价性）** 与 **自监督/无监督** 训练相结合，使得 **少数据** 环境（如物理仿真、工业监测）也能获得高精度模型。  
- **解释性** 正向 **子结构 (motif)**、**热力学局部约束** 发展，满足 **科学可解释** 的需求。

### 2. Transformer 与大模型的高效训练/推断  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[3] FFCL: Forward‑Forward Net with Cortical Loops** | 将 **Forward‑Forward Learning** 与 **皮层回路（cortical loops）** 融合，实现 **无反向传播** 的训练与推断 | 1️⃣ 标签/特征分离 2️⃣ 推断阶段标签整合 3️⃣ 信息循环提升层间特征组合 | 在标准视觉/文本基准上表现优于其他 FF‑based 方法 |
| **[6] Enhancing Transformer for Long Sequence TSF via Structured Matrix** | 用 **Surrogate Attention Block (SAB)** 与 **Surrogate Feed‑Forward Block (SFB)** 替代原始 self‑attention/FFN，显著降低时空复杂度 | 证明 **等价性**，参数量降低 **61.3 %**，性能提升 **12.4 %**（10 种 Transformer 对 5 项时间序列任务） |
| **[27] FAdam: Adam as Natural Gradient Optimizer** | 通过 **对角经验 Fisher 信息矩阵** 形式化 Adam，指出原始算法的缺陷并提出 **FAdam**（改进动量、偏置、epsilon、梯度裁剪） | 理论连接 **自然梯度** 与 **Adam**，在 LLM、ASR、VQ‑VAE 上实现 **SOTA** | 广泛实验验证 |
| **[28] Wav‑KAN** | 将 **小波 (Wavelet) 基** 注入 **Kolmogorov‑Arnold 网络**，实现 **高频/低频** 捕获，提升可解释性与训练速度 | 使用 **离散/连续小波**，实现多分辨率特征表示 | 在多个基准回归/分类任务上优于 Spl‑KAN 与传统 MLP |
| **[34] Energy Rank Alignment (ERA)** | 基于 **显式奖励函数** 构造 **梯度目标**，理论上等价于 **PPO / DPO**，收敛至 **Gibbs‑Boltzmann** 分布 | 不需 RL，适用于 **分子/蛋白** 生成，少量偏好样本亦可 | 对比 DPO，保持或提升性能，证实在化学/蛋白空间中稳健搜索 |
| **[36] Cross‑Layer Attention (CLA)** | 在 **Multi‑Query/Grouped‑Query Attention** 基础上，进一步 **跨层共享 KV‑heads**，实现 KV‑缓存压缩 **2×**，几乎不损失精度 | 通过层间键/值共享，显著降低显存需求 | 训练 1B/3B 参数模型，展示更好 **memory/accuracy** 权衡 |
| **[45] ReALLM** | **<4 bit** 量化 + **低秩 + 向量量化** 混合压缩框架；仅对 **低秩部分** 微调 | 1️⃣ 每层矩阵自适应编码 2️⃣ 仅一次前向解码即可恢复完整矩阵 | 在 C4、WikiText‑2 上 3‑bit 预算实现 **最佳**，2‑bit 预算经微调获得 **SOTA** |
| **[25] Transformer in Touch: Survey** | 系统综述 **Transformer** 在 **触觉感知**（对象识别、跨模态生成、操作）中的应用，归纳 **自注意力** 与 **大规模预训练** 的关键要素 | — | 为该新兴交叉领域提供路线图 |
| **[21] Sequential Preference Optimization (SPO)** | **顺序** 对齐多个偏好维度（帮助性、无害性），无需显式奖励模型，直接在 LLM 上 **多维微调** | 提出 **闭式最优策略** 与 **梯度分析**，保证已优化维度不被破坏 | 多规模 LLM 实验，显著超越基线 |

**共性解读**  
- **结构化/近似注意力**（SAB、SFB、CLA）是 **降低显存、提升时效** 的主流技术。  
- **自然梯度视角**（FAdam）与 **低位量化**（ReALLM）显示出 **优化器/压缩** 双向提升的趋势。  
- **无反向传播的前向学习**（FFCL）与 **小波‑KAN** 代表了 **提升可解释性、加速训练** 的新方向。  
- **多
