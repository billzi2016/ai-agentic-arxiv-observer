# 2025-06-24 · cs.LG · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑24  cs.LG（机器学习）当日研究动态报告  

**总览**：本日共收录 92 篇稿件，涉及 **隐私保护与联邦学习、物理感知神经网络、核方法与非欧氏几何、异常检测与安全、强化学习与元学习、图神经网络与动态图、模型压缩与量化、可解释性与因果发现、大模型对齐与奖励注入、符号回归与自动推理、时序预测与多任务学习、生成模型与扩散、量子/加密学习、跨模态与医学/工业应用** 等多个前沿方向。以下报告按主题聚类，先给出该方向的共性要点与研究热点，再逐篇概述核心贡献、方法要点、实验对象与评估结果，最后归纳新颖趋势与值得关注的后续研究点。

---

## 1. 隐私保护、联邦学习与模型去学习（Privacy, Federated Learning & Unlearning）

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|-----------|
| **[1] Private Model Personalization Revisited** | 在用户级差分隐私 (DP) 下，首次给出统一的共享嵌入恢复与低维本地表示的理论保证。 | 在 **FedRep** 基础上加入 DP 噪声，利用 Johnson‑Lindenstrauss 降维实现维度独立的 margin‑loss 风险界。 | 统计异构子高斯/次高斯分布，二分类实验展示误差可比 **JRS+21** 改善 $\widetilde{O}(dk)$。 |
| **[4] Behavioral Anomaly Detection … Federated Contrastive Learning** | 将 **对比学习** 与 **联邦学习** 融合，用于分布式系统的行为异常检测，兼顾隐私与节点异构。 | 本地编码器 + 正负样本对构造 + 联邦聚合；多任务损失 (contrastive + 分类)。 | 在多种攻击场景与实时流模拟中取得显著的检测精度提升。 |
| **[11] Adversarial Attacks on Deep Learning‑Based False Data Injection Detection** | 揭示 **差分继电器 (LCDR)** 中基于深度学习的 FDIA 检测模型对 **FGSM** 攻击的极端脆弱性 (成功率 > 99.7%)，并提供对抗训练防御。 | 系统评估多种网络结构（MLP, CNN, LSTM, ResNet）。 | 实验基于 IEEE 标准电网仿真数据。 |
| **[24] Recalling The Forgotten Class Memberships** | 首次在 **机器去学习 (MU)** 场景下，仅凭“未学习模型”进行 **成员信息恢复**（Membership Recall Attack, MRA），无需原始模型。 | 教师‑学生蒸馏 + 噪声标签 → 将 MU 模型视为噪声标注器；转化为 **Learning with Noisy Labels**。 | 在多个公开数据集上均实现高恢复率，设立 MU 安全基准。 |
| **[25] COLUR** | 受 **神经科学“遗忘机制”** 启发，提出 **Confidence‑Oriented Learning–Unlearning–Relearning** 框架，对噪声标签导致的模型退化进行快速恢复。 | 通过 co‑training 实现 **噪声标签的软抑制 + 置信度再学习**。 | 四个真实数据集均显著超越 SOTA。 |
| **[41] Leveraging Lightweight Generators for Memory Efficient Continual Learning** | 使用 **SVD‑based 轻量生成器** 替代真实样本，实现记忆基连续学习的 **极低存储占用** 与 **无额外训练成本**。 | 只需一次线性时间拟合，即可在 A‑GEM、Experience Replay 中提升平均精度。 | 在多数图像/序列基准上取得显著提升。 |
| **[43] Outlier‑Safe Pre‑Training (OSP)** | 从根源上抑制 LLM 训练过程中的 **激活异常**，提出 **Muon 优化器 + Single‑Scale RMSNorm + 可学习嵌入投影**。 | 大规模 1.4B 参数模型在 4‑bit 量化后，基准分数从 26.5 → 35.7，激活峰度接近 0。 | 对比 Adam 训练的传统模型。 |
| **[44] Learning‑aided Bigraph Matching … Multi‑Crew Restoration** | 将 **图强化学习 (GRL)** 与 **二部匹配** 融合，解决 **电网‑道路耦合恢复** 的大规模资源分配。 | 两阶段学习：GNN‑PPO/Neuroevolution 生成激励函数 → 加权最大匹配。 | 在 IEEE 8500‑bus + 21km 路网实验中，算力提升数量级，恢复率 3×。 |
| **[63] Orthogonal Soft Pruning for Efficient Class Unlearning** | 在 **联邦** 环境下，提出 **FedOrtho**：正交卷积核 + **一键软剪枝**，实现类级、客户端级、样本级的快速忘记。 | 正交化降低特征耦合，剪枝保留 97% 记忆精度并实现 2‑3 量级通信/计算缩减。 | CIFAR‑10/100、TinyImageNet 实验。 |
| **[79] Verifiable Unlearning on Edge** | 将 **零知识证明 (zk‑SNARK)** 用于边缘设备的 **可验证去学习**，兼顾隐私、低开销与模型性能保持。 | 设计可高效生成 zk‑SNARK 的去学习算法；验证边缘模型的 “已忘记”。 | 实验显示几乎无性能回退。 |
| **[86] Progressive Size‑Adaptive Federated Learning (SAFL)** | 首次系统性研究 **数据规模分布** 对联邦学习的影响，提出 **大小自适应** 训练调度。 | 发现 1000‑1500 样本区间是最优；结构化数据（时序、传感）远好于非结构化（文本、跨模态）。 | 覆盖 13 种数据集（7 种模态），整体精度 87.68%。 |
| **[94] Position: Machine Learning Conferences Should Establish a “Refutations and Critiques” Track** | 论证 **ML 会议需要专门的批判/重现轨道**，提出评审、投稿与冲突防护机制示例。 | 强调社区自纠的重要性，对近期 ICLR 2025 Oral 进行案例分析。 | 为后续学术治理提供制度建议。 |

**共性与热点**  
- **DP 与联邦协同**：在模型个性化、异常检测、资源调度等任务中，**对比学习、正则化和共享嵌入**成为提升隐私保护下性能的关键。  
- **去学习安全**：从 **攻击面（[11]）** 到 **恢复面（[24],[25]）**，再到 **可验证的去学习（[79]）**，形成完整的 **攻击‑防御‑审计生态**。  
- **模型压缩与激活控制**：**OSP**、**轻量生成器**、**正交剪枝** 等手段证明 **训练前的结构设计** 可大幅度降低后期 **量化、存储** 成本。  
- **数据规模调度**：**SAFL** 揭示 **数据量** 本身是影响联邦学习效率的关键因素，提示后续工作要在 **数据切分与采样** 上做更细粒度控制。

---

## 2. 物理感知神经网络、偏微分方程求解与科学机器学习（Physics‑informed NN & Scientific ML）

| 论文 | 贡献 | 方法要点 | 实验 |
|------|------|----------|------|
| **[2] High precision PINNs in unbounded domains** | 在 **无界域** 中实现 **超高精度 PINNs**，并将其用于 **奇点形成** 研究。 | 模块化网络结构 + 拉丁抽样 + 高效优化；配合 **计算机辅助证明**。 | 1D Burgers 误差突破，2D Boussinesq 趋势优于 Wang2023，训练步数更少。 |
| **[53] Convolution‑weighting method for PINNs** | 提出 **区域加权** 方案，将离散点的损失扩展到其连续邻域，实现 **L2 误差显著下降**。 | 动态卷积核对点的空间邻域加权；primal‑dual 优化视角。 | 多个 PDE 基准均验证误差下降。 |
| **[55] Curating art exhibitions using machine learning** | 用四种小模型学习 **艺术展览策展** 规则，展示 **非大模型也能高效模仿** 专业策展。 | 特征工程 + 轻量模型；对比 GPT‑style 大模型。 | 在史料匹配任务上明显超随机。 |
| **[62] Causal‑Aware Intelligent QoE Optimization for VR Interaction** | 将 **因果强化学习** 与 **自适应关键帧抽取** 结合，优化 VR 多用户 QoE。 | 关键帧比例 + 带宽/CPU 资源联合 MIP；PS‑CDDPG 融入 **因果影响检测**。 | CMU Motion Capture 实验显著提升 QoE 与公平性。 |
| **[71] TRACED: Transition‑aware Regret Approximation …** | 在 **无监督环境设计 (UED)** 中引入 **转移预测误差** 与 **Co‑Learnability**，提升 curriculum 的 **零样本泛化**。 | 采用值函数误差 + 任务间转移误差；轻量 Co‑Learnability 指标。 | 多基准显著超强基线。 |
| **[76] Elucidated Rolling Diffusion Models (ERDM)** | 将 **Elucidated Diffusion** 与 **滚动预测** 框架结合，捕获 **随时间增长的不确定性**。 | 噪声调度、网络预处理、混合序列结构；中期加权损失。 | Navier‑Stokes、ERA5 天气实验均优于基线。 |
| **[78] Automated Generation of Diverse Courses of Actions** | 用 **二元优化 + GNN** 生成 **多智能体任务编排**（COA），兼顾 **多样性** 与 **兼容性**。 | 图抽象任务空间 → 遗传算法多目标分配 → GNN 负责单代理序列。 | 5 代理/100 任务模拟显示 50 min 完成 20 条 COA，显著优于随机。 |
| **[84] Learning Instruction‑Following Policies … LLMs** | 使用 **LLM** 对已有轨迹进行 **开放式指令再标注**，提升强化学习在 **Craftax** 环境的指令覆盖与样本效率。 | LLM 自动提取子任务 → 多任务统一策略。 | 相比 SOTA 在样本效率与指令多样性上均有提升。 |
| **[87] Controllable diffusion‑based generation for multi‑channel biological data** | 为 **空间多通道生物数据** 设计 **层次化特征注入 + 通道注意力** 的扩散模型，实现任意子集条件生成。 | 随机遮挡训练 → 支持跨通道缺失恢复。 | IMC 蛋白质预测、单细胞基因‑蛋白映射等均达 SOTA。 |

**共性与热点**  
- **高精度 PINNs** 正在突破 **无界域、奇点、噪声标签** 的技术壁垒，**模块化网络 + 采样策略** 成为提升精度与可解释性的关键。  
- **因果‑强化学习、转移感知** 正在为 **多任务/多智能体** 环境提供 **更高效的 curriculum**，尤其在 **VR、UED、机器人任务** 中表现突出。  
- **扩散模型的时序/多通道扩展**（如 **ERDM、可控生成**）逐步弥补传统扩散在 **不确定性传播与跨模态条件** 的不足。  
- **跨领域的机器学习辅助**（艺术策展、艺术品生成、VR QoE）展示了 **模型小而专** 的价值。

---

## 3. 核方法、非欧氏几何与图神经网络进阶（Kernels, Riemannian Geometry & GNN）

| 论文 | 重点 | 方法创新 | 实验 |
|------|------|----------|------|
| **[3] Universal kernels via harmonic analysis on Riemannian symmetric spaces** | 在 **黎曼对称空间** 上构建 **通用核**，提供 **非欧氏域** 的 RKHS 理论保证。 | Harmonic analysis + 正定核构造；证明多篇近期核的泛化性。 | 理论验证与公开数据实验（manifold‑valued）一致。 |
| **[14] Discrepancy‑Aware Graph Mask Auto‑Encoder (DGMAE)** | 通过 **重建邻居差异**（而非相似性）提升 **异构图 / 异质图** 表示。 | 在 Masked Graph AE 中加入 **Discrepancy Reconstruction**；对 17 个基准进行对比。 | 在 node/graph 分类、聚类上显著超过 SOTA。 |
| **[15] In‑Context Occam’s Razor** | 揭示 **Transformer** 在 **in‑context learning** 中自带 **贝叶斯 Occam’s Razor**，倾向最简假设。 | 受控 Markov/线性回归任务 → 复杂度层级实验 + 贝叶斯解释。 | 在 GPT‑4 上验证，说明该偏置是模型训练分布的固有属性。 |
| **[23] Fast and Distributed Equivariant GNNs by Virtual Node Learning** | 引入 **虚节点集合** 逼近大规模 **几何图**，并通过 **DistEGNN** 实现跨设备分布式训练。 | 不同虚节点的专属消息传递 + MMD 对齐；支持 113k 节点规模。 | 在 N‑body、蛋白质、流体基准上实现 **显著效率提升**。 |
| **[28] Discover
