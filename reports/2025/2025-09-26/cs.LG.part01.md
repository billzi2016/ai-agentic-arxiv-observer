# 2025-09-26 · cs.LG · Part 1/1

> 论文数：176 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑26 cs.LG 每日研究动态报告**  
（共 176 篇论文，全部基于摘要信息，未进行任何推断）

---

## Ⅰ．整体概览  

| 方向 | 论文数量 | 主要议题 |
|------|----------|----------|
| **并行化/加速序列模型** | 3 | 线性动力系统视角的统一框架、信息论贝叶斯优化的双层问题、神经场重新参数化的 4D‑VAR |
| **图神经网络在医学与脑科学中的应用** | 6 | Alzheimer 进展预测、药物 Lead 优化、脑病图学习、脑电/功能成像多模态分析、fNIRS‑MS 生物标记、结构化脑图学习 |
| **大模型（LLM）与强化学习的交叉** | 10 | GRPO/GRPO‑Speculative 加速、Sparse‑Reward 多智能体 RL、Preference‑Guided 多轮分子优化、RL‑VR 评价标准、层次化探索、目标引导探索、RL‑VR 稳定化、RL‑VR‑Entropy、RL‑VR‑Quantile、RL‑VR‑Dual‑Layer |
| **数据高效学习（样本、参数、计算）** | 12 | HyperCore / SubZeroCore 核心集选择、Coreset 自适应阈值、Dynamic Dual‑Level Down‑Sampling、Partial Parameter Updates、DYNAWEIGHT 去中心化聚合、SHAKE‑GNN 大规模 GNN、Partial‑Parameter‑Updates、激活稀疏 (N:M) 与硬件、Sparsity‑aware激活、无监督 Coreset（Zero‑Training）等 |
| **生成模型、扩散与流‑匹配** | 12 | ChaosNexus（混沌 ODE 基础模型）、Fast‑GRPO（并行推理加速）、Discretized Flow Matching Guidance、CFG 阶段性分析、Diffusion‑Based 4D‑VAR、Discrete Guidance Matching、层次化 Diffusion 在 RL、离散扩散 AATU、Diffusion‑Router（多域翻译）、FFT‑Wasserstein、Overclocking Electrostatic 生成模型、IPFM 归约 |
| **可解释性、结构稳定性与符号回归** | 4 | 有效信息准则 (EIC) 对 Symbolic Regression、Multiplicative‑Additive Constrained Models (MACM)、Concept‑SAE 语义因果探测、Ortho‑SAE 消除特征吸收 |
| **安全、对齐与可靠性** | 8 | SAM 幻影最小点、激活 Steering 攻击、RL‑VR 隐私度量、RL‑VR‑Entropy 抑制、RL‑VR‑Quantile 归一化、RL‑VR‑Baseline 评估、对齐的梯度噪声、Robust Unlearning（Ssiuu） |
| **理论分析与新工具箱** | 10 | 吸收‑Diffusion 推理复杂度、Sketched Bilinear Forms 统一界、随机Ricci 流视角的特征几何、Kernel Regression via Tensor Trains、Koopman‑RKH​S 高秩网络泛化、Shapley‑解释在 MS、离散迭代收敛分析 (Absorbing‑Aware Truncated Uniformization)、噪声下的 Coreset（Youden J）、层次化信息‑Guided 区域 (SIHD) |
| **跨模态/多任务/多域模型** | 12 | SpecMol（光谱‑基金模型）、Graph of Agents（长上下文多代理协作）、RAG‑Distraction‑Aware 检索、ILP‑CoT 融合逻辑编程、Multi‑Stage MoE 时间序列、VITAL（EHR 大模型）、Multimodal Neural Operators（TBI）、Aurora（通用多模态时序模型）、Universal Graph Prompt (UniPrompt)、Zero‑Training Coreset (SubZeroCore)、面向医学的多模态预训练 (C‑FREE) |
| **其他热点** | 49 | ① 物理/材料预测的 Scaling Law、② 结构化鲁棒性（Zubov‑Net）与 Neural ODE、③ 高秩网络的代数泛化、④ 迁移学习中的参数 Transfer 理论、⑤ 复杂系统（混沌、动力学）建模、⑥ 计量经济学/公平 RL、⑦ 机器学习在工业诊断（轴承、光伏、故障）中的评估、⑧ 计算机视觉、生成模型与对抗安全、⑨ 小模型蒸馏与量化、⑩ 数据/梯度隐私、⑪ 科学计算（Lattice‑Boltzmann、Reversible GNS）、⑫ 自监督分子/化学表示、⑬ 图神经网络可扩展性、⑭ 统计学习与不确定性、⑮ 多模态大模型（音频、脑电、文本）等。  

> **总体趋势**：  
> 1. **“大模型+RL”正从“后置微调”向“前置强化学习目标”迁移**（RLP、EPO、Quantile Advantage 等），强调探索与信息增益在训练早期的作用。  
> 2. **可解释/结构化机器学习需求激增**——从 Symbolic Regression 的结构稳定性（EIC）到概念‑SAE、MACM、Zubov‑Net 等，研究者希望在保持性能的同时提供理性、可验证的解释。  
> 3. **数据效率成为主流突破口**：Coreset（HyperCore、SubZeroCore、Zero‑Training）、高效大模型加载（Progressive Weight Loading、Partial Parameter Updates）以及自监督多模态预训练（C‑FREE、SpecMol）等方案层出不穷。  
> 4. **跨学科图神经网络与时序建模继续向医学、材料、能源、脑科学渗透**，同时出现了针对数据稀疏/不规则采样的专门技术（Brain‑PathoGraph、VITAL、BrainPro、GC‑RAM、MCGM、BRainPoG）。  
> 5. **安全与可靠性评估方法正体系化**——从对 SAM 幻影最小点的理论剖析，到 RL‑VR‑Entropy/Quantile 的基准测量，再到激活 Steering 的“隐蔽成本”审计，显示社区对“对齐‑安全‑可测度”三位一体的关注在加深。  

---

## Ⅱ．重点方向详细梳理  

### 1️⃣ 并行化/加速序列模型与科学计算  
| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/数据集 |
|------|----------|----------|----------|--------------|
| **[1]** | *A Unifying Framework for Parallelizing Sequential Models with Linear Dynamical Systems* | 将 Newton、Picard、Jacobi 等固定点迭代统一为 **线性动力系统 (LDS)** 的近似线性化；给出收敛率理论并用多个案例验证。 | 构建非线性递归的 **LDS 近似**，把迭代视作对 LDS 的线性化求解。 | 线性动力系统的数值实验，展示不同迭代在收敛速度上的差异。 |
| **[8]** | *Reparameterizing 4DVAR with neural fields* | 用 **神经场** 替代传统 4D‑VAR 的时空变量，消除时间顺序依赖，实现 **并行‑in‑time** 优化。| 将完整时空状态映射为连续函数，由小型神经网络参数化；物理约束通过 physics‑informed loss 融入。| 在 2‑D 不可压 Navier–Stokes（Kolmogorov forcing）上对比传统 4D‑VAR，获得更平稳的初始条件估计。 |
| **[11]** | *FastGRPO: Accelerating Policy Optimization via Concurrency‑aware Speculative Decoding and Online Draft Learning* | 为 **GRPO** 引入 **并发感知的推测解码** 与 **在线草稿学习**，在高并发训练下实现 **2.35×‑2.72×** 加速。| 动态调节草稿‑校验比例，根据实时并发水平自适应；通过目标模型反馈持续更新草稿模型。| 多个数学推理数据集与 LLM（Llama 3.1、Qwen3）实验验证。 |
| **[58]** | *Slicing Wasserstein Over Wasserstein Via Functional Optimal Transport* | 提出 **双层切片 Wasserstein (DSW)**，在 **元度量**（measure‑of‑measures）上实现高效距离计算，避免高阶矩不稳定。| 利用 1‑D Wasserstein 与 quantile 函数等价，将切片投影到 **Banach** 空间并用 Gaussian Process 参数化。| 在图像、形状数据上比较 DSW 与原始 WoW，展示显著计算加速且误差可控。 |
| **[17]** | *On the ε‑Free Inference Complexity of Absorbing Discrete Diffusion* | 证明 **Absorbing‑Aware Truncated Uniformization (AATU)** 在 **ε‑TV** 收敛上仅需 **O(d log d)** 步，独立于误差容忍度。| 关键在于一次只去噪一次吸收状态；结合 lazy‑update 可进一步削减到 **O(d)** 次评分。| 对离散扩散模型的理论分析，提供了高精度生成的复杂度上界。 |
| **[30]** | *Extracting Actionable Insights from Building Energy Data using Vision LLMs on Wavelet and 3D Recurrence Representations* | 将 **CWT / RP** 转换为 **3D 图像**，再用 **Vision LLM (Idefics‑7B)** 完成异常检测与能效建议。| 先对 1‑D 能耗序列做连续小波/递归图，得到三维体素；在此基础上微调 VLLM。| University of Sharjah 能耗数据，Idefics‑7B 在 CWT 上的验证误差 0.0952，优于直接时间序列微调。 |
| **[46]** | *MO‑GRPO: Mitigating Reward Hacking of Group Relative Policy Optimization on Multi‑Objective Problems* | 为 **GRPO** 引入 **奖励归一化**（依据方差），防止单目标主导的 reward‑hacking。| 证明归一化保持偏好顺序，且不需手动调标度。| 在多臂赌博、Mo‑Gymnasium、WMT 翻译、指令跟随任务上对比，显著提升多目标学习稳健性。 |
| **[62]** | *Learning Equivariant Functions via Quadratic Forms* | 通过学习 **保持二次形式不变的矩阵** 来发现隐藏群对称性（正交群），并将其嵌入网络结构。| 对于正交群，构造唯一对称矩阵 A，学习后可直接获得不变/等变网络。| 多任务包括多项式回归、Top‑Quark 标记、惯性矩阵预测，实验显示对称发现与性能一致。 |
| **[73]** | *Fine‑Grained Uncertainty Decomposition in Large Language Models: A Spectral Approach* | 使用 **von‑Neumann 熵** 将 LLM 预测不确定性拆分为 **Aleatoric** 与 **Epistemic** 两部分。| 通过特征谱分解得到细粒度语义相似度度量。| 在多模型与基准上比现有方法更准确地估计两类不确定性。 |
| **[84]** | *SurvDiff: A Diffusion Model for Generating Synthetic Data in Survival Analysis* | 为 **生存分析** 设计端到端 **Diffusion** 生成器，联合生成协变量、事件时间与右删失。| 采用专门的 **Survival‑Tailored loss**，直接优化时间‑事件结构。| 在多个医学数据集上，SurvDiff 在分布保真度与下游生存模型评估上优于 GAN、VAE 等基准。 |
| **[96]** | *Fast‑Forward Lattice Boltzmann: Learning Kinetic Behaviour with Physics‑Informed Neural Operators* | 用 **Physics‑Informed Neural Operator** 直接预测 **LBE** 在大时间步的演化，省去细粒度时间积分。| 加入动量匹配约束、全局等变性，支持 **网格‑无关** 推理与 **超分辨率**。| 在 Kolmogorov 涡流、液滴分裂、气泡黏附等复杂流场上验证，高速且保持物理一致性。 |
| **[104]** | *Physics‑informed GNN for medium‑high voltage AC power flow with edge‑aware attention and line‑search correction operator* | 将 **Kirchhoff‑Forest** 随机生成的稀疏子图用于 **AC‑PF**，加入边注意力与 **线搜索** 校正。| 通过 **Edge‑aware attention** 把线路物理直接嵌入权重，后置 **back‑tracking line‑search** 保证收敛性。| 在 4‑32‑bus 高压网数据上 RMSE 0.00033 p.u.（电压），比 PIGNN‑MLP 提升 99.5%。 |
| **[121]** | *OT‑Mean
