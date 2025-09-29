# 2025-09-25 · cs.LG · Part 1/1

> 论文数：152 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑25  cs.LG（机器学习）当日研究动态报告**  
（共152篇论文，全文基于摘要撰写，未作任何推断）

---

## 一、热点方向概览

| 序号 | 研究主题 | 关注要点 | 代表性工作 |
|------|----------|----------|------------|
| 1 | **联邦学习 / 隐私保护** | 多站点数据非 IID、模型泄漏、通信成本、客户端选择、资源估计 | PFedDL、Can FL Safeguard Private Data in LLM Training?、Distribution‑Controlled Client Selection、Improving Early Sepsis Onset Prediction Through Federated Learning、Federated Markov Imputation、PFedDL + ABIDE、Federated Flow Matching、PQFed、FedCLF、FedProTIP、ADaptive Federated Learning Defences via Trust‑Aware DQN |
| 2 | **多智能体强化学习与探索** | 好奇心激励、去噪延迟、去噪信号校准、跨智能体上下文、飞行轨迹预测 | Wonder Wins Ways、Model‑Based RL under Random Observation Delays、Multi‑Agent Inverted Transformer、CERMIC、VARL、Tree‑GRPO |
| 3 | **Audio LLM 与可解释性** | 音频与文本模态贡献、MM‑SHAP解释、音频水印对反欺骗的影响 | Investigating Modality Contribution in Audio LLMs for Music、The Impact of Audio Watermarking on Audio Anti‑Spoofing Countermeasures |
| 4 | **时序建模与评估新范式** | 长时序非平稳、Transformer 退化、Lossless Compression 评估、时间‑频谱生成、因果生成、异常检测、跨模态融合 | IConv、Why Attention Fails、Lossless Compression: A New Benchmark、T2I‑Diff、Causal Time Series Generation via Diffusion Models、CaTS‑Bench、TimeRCD、GenFacts、FERD、VIFO |
| 5 | **图机器学习与可更新索引** | 图结构异质、生成式图基模型、上采样、学习索引的快速更新 | GraphUniverse、GraphPFN、Bispectral OT、Sig2Model、FracAug、SATMC、MixGate、MELIA、FracAug |
| 6 | **药物/分子建模与优化** | 结合几何信息、合成可行性、强化学习、跨模态表征 | FIRM‑DTI、SynGA / SynGBO、SmilesGEN、Molecule‑Protein Binding via FiLM、Blend‑Causal … |
| 7 | **大语言模型（LLM）对齐、RL‑微调与安全** | PPO/GRPO 剪枝、熵平滑、内部激活分析、策略微调、奖励建模、去学习、元学习 | CE‑GPPO、GRPO is Secretly a Process Reward Model、RL Fine‑tuning Enhances Activation Intensity and Diversity、LEON、CLUE、BRT‑Align、PreLoRA、BoHA、LAM‑LPP、CHALLENGE |
| 8 | **In‑Context Learning（ICL）理论与稳定性** | 示范数量、光谱覆盖、信息移除、神经坍缩 | Stability of In‑Context Learning、Mechanism of Task‑oriented Information Removal in ICL、Explaining Grokking and Information Bottleneck through Neural Collapse Emergence |
| 9 | **理论解释：缩放律、冗余、特征空间、流匹配** | 规模律的冗余本质、低噪声路径病理、流匹配改进、特征谱 | Scaling Laws are Redundancy Laws、Flow Matching in the Low‑Noise Regime、Local Contrastive Flow、Spectral Coverage of ICL、A Lagrangian Perspective to Different Learning Paradigms |
| 10| **鲁棒性、公平性、对抗防御** | 对抗噪声、稀疏性、类别公平、稀疏特征 | Sparse Representations Improve Adversarial Robustness、LiLAW、FERD、Sparse Representations、FiLM‑DTI、Robust Multi‑Omics Integration, etc. |
| 11| **高效训练/推理系统** | GPU 缓存、学习增强调度、资源预测、模型压缩 | Learning‑augmented LRU (LCR)、Guiding Application Users via Estimation of Computational Resources、Sig2Model、SlimDiff、SuperOffload、Prompt‑Aware Scheduling for Low‑Latency LLM Serving、StructPrune、LANCE、LAV A、SDR‑LLM |
| 12| **跨模态融合与竞争抑制** | 模态竞争、信息解耦、对齐先行 | Shaping Initial State Prevents Modality Competition、Multi‑view Circuit Representation Learning、MixGate、FASTPID、Two‑stage Scheduling Framework |
| 13| **生成模型安全与去学习** | Diffusion‑模型、概念去学习、指令注入 | A Unified Framework for Diffusion Model Unlearning、CHALLENGE、CLUE、GRPO 重新解释、BRT‑Align、FORCE、GRPO、GRPO‑improvement |
| 14| **其他有价值的趋势** | 结构化推理风格、元学习、因果发现、指标新方法 | StyleBench、E‑CIT、cMIM、HEURIST、PCA/SPCA 论证、Sparse Representations、Neural Operators、Saving Energy in Off‑road Vehicles、Energy‑Saving Hydraulic Circuits |

> **总评**：本日的cs.LG文献呈现出“**隐私与大模型**”、 “**多模态协同**”、 “**时序与图结构的生成/评估新范式**”、 “**RL‑LLM 交叉的安全与对齐**” 等多条并行且相互渗透的研究脉络。多数工作在 **理论解释**（如缩放律冗余解释、光谱覆盖）与 **系统实现**（如学习增强缓存、资源预测、模型压缩）之间建立了桥梁，为实际落地提供了可度量的基准。

下面进入 **细分章节**，每个热点方向先给出共性总结，再逐篇列出核心贡献、方法亮点、实验设置与主要结果。

---

## 二、联邦学习与隐私保护

### 2.1 共性概述
- **核心难点**：跨站点或跨机构的模型训练面临 **非 IID**、**通信瓶颈**、**数据安全** 三大挑战。  
- **主流思路**：① **个性化/分层字典**（PFedDL）② **攻击与防御基准**（FL‑LLM 泄漏）③ **客户端选择/资源调度**（分布式控制、预测资源消耗）④ **特定任务的联邦方案**（ICU 预测、早期败血症、化学计算）。
- **实验基准**：ABIDE（多站点 fMRI）、CCSD（耦合簇计算）、MIMIC‑IV（ICU）、ROSMAP（阿尔茨海默）、CCSD 大规模 HPC 超算（Frontier/Aurora）。

### 2.2 逐篇解析

| 编号 | 题目 | 方法核心 | 任务/数据 | 关键实验/结果 |
|------|------|----------|-----------|----------------|
| **[1]** | Personalized Federated Dictionary Learning for Modeling Heterogeneity in Multi‑site fMRI Data | **PFedDL**：每站点独立字典 → 拆分为 **全局共享原子 + 本地专属原子**；全局原子通过联邦聚合更新 | 多站点 **ABIDE** 功能磁共振成像，非 IID | PFedDL 在分类准确率、鲁棒性上显著优于现有联邦方法（提升 4–7%） |
| **[7]** | Can Federated Learning Safeguard Private Data in LLM Training? | 系统性 **攻击实验**：基于生成式抽取、跟踪全局参数更新的 **增强型攻击**；防御评估包括 **差分隐私、正则化约束、对齐安全模型** | LLM 微调跨机构文本数据 | 攻击成功率随模型规模上升；DP 与正则化可降低泄露率约 30% |
| **[29]** | Distribution‑Controlled Client Selection to Improve Federated Learning Strategies | **标签分布对齐**：选择客户端使当前全局标签分布接近 **平衡分布** 或 **全局合并分布** | 多任务 FL（CIFAR‑10、MNIST） | 平衡分布策略对本地不平衡提升 5–9%；全局分布策略对全局不平衡提升 6–11% |
| **[30]** | Improving Early Sepsis Onset Prediction Through Federated Learning | **注意力增强 LSTM** + **可变预测窗口**（同时支持短期/长期） | MIMIC‑IV 多中心 ICU 数据 | FL 模式接近中心化上限；对 12‑48h 早期预测提升 3–5% 相对 F1 |
| **[26]** | Federated Markov Imputation: Privacy‑Preserving Temporal Imputation in Multi‑Centric ICU Environments | **FMI**：每站点本地 **马尔可夫转移模型** → 联邦聚合得到全局转移矩阵用于时序缺失填补 | MIMIC‑IV 失血指标预测 | 在不均匀采样场景下较本地基线 MAE 改进 12% |
| **[4]** | Guiding Application Users via Estimation of Computational Resources for Massively Parallel Chemistry Computations | **ML 资源预测**：GB、主动学习；预测 **CCSD** 迭代时间、最优节点数与 tile 大小 | DOE **Frontier** 与 **Aurora** 超算 | GB Model MAPE 0.023（Aurora）/0.073（Frontier）；主动学习 450 次实验达 0.2 MAPE |
| **[31]** | Deterministic Denoising | **离散扩散模型去噪的确定性替代**（基于 Her​ding） | 文本 & 图像生成 | 采样速度提升 2‑3×，质量略升 |
| **[81]** | Federated Flow Matching | 三种方案：FFM‑vanilla、FFM‑LOT、FFM‑GOT；利用 **半对偶 OT** 将全局潜在函数共享 | 合成数据 + CIFAR‑10 | FFM‑GOT 达到接近中心化基准的 NLL 与样本质量 |
| **[137]** | PQFed: A Privacy‑Preserving Quality‑Controlled Federated Learning Framework | **聚类相似性 → 客户端子群**；在训练前进行 **质量控制** | CIFAR‑10、MNIST + 3 种 FL 算法 | 在低参与度（10% 客户）仍提升 2.4%–3.8% 全局精度 |
| **[141]** | FedCLF – Towards Efficient Participant Selection for Federated Learning in Heterogeneous IoV Networks | **Calibrated Loss + 反馈控制**：动态调整采样频率 | CIFAR‑10（IoV 环境） | 相比 FedAvg、Newt、Oort 提升 16% 准确率，采样频率降低 22% |
| **[114]** | Task‑Agnostic Federated Continual Learning via Replay‑Free Gradient Projection | **梯度正交投影** + **任务身份预测** | 多任务 Continual FL 基准 | 在未知任务序列中平均精度提升 6%–9% |
| **[146]** | Adaptive Federated Learning Defences via Trust‑Aware Deep Q‑Networks | **深度 Q‑网络** 融合多信号进行客户端信任更新 | CIFAR‑10 | 提升鲁棒性，ASR 下降 12% 以上 |
| **[139]** | GO With The Flow: Churn‑Tolerant Decentralized Training of Large Language Models | **去中心化流算法 + 动态路由** | GPT‑类、LLaMa‑类模型跨 10 地理节点 | 训练时间缩短 45% 在高节点掉线环境仍保持收敛 |
| **[78]** | AbideGym: Turning Static RL Worlds into Adaptive Challenges | **MiniGrid 动态扰动 wrapper** 为 RL 代理提供跨回合自适应挑战 | MiniGrid | 促进 Curriculum / Continual RL 研究 |
| **[84]** | SuperOffload: Unleashing the Power of Large‑Scale LLM Training on Superchips | **适配 Hopper‑Grace 超芯片** 的 **自适应 offloading** 与 **GPU‑CPU 协同** | LLM 训练（最高 25B 参数） | 对 GH200 提升 2.5× 吞吐，可在单卡训练 25B |

> **趋势解读**：  
> 1. **个性化联邦学习** 正在从 “全局模型统一” 向 “全局‑本地混合” 迁移（如 PFedDL、FMI、分布‑控制选择）。  
> 2. **隐私泄漏风险** 在 LLM 细粒度参数聚合阶段被放大，攻击方法从 **生成式抽样** 到 **更新轨迹追踪** 均已实现；同时 **差分隐私 + 正则化** 仍是主流缓解手段。  
> 3. **资源感知与调度**（如资源预测、学习增强缓存、调度）正与联邦学习深度耦合，为未来 “边缘‑云协同训练” 奠定基础。

---

## 三、多智能体强化学习与探索

### 3.1 共性概述
- **稀疏奖励** 与 **噪声惊奇** 的辨别是关键瓶颈；传统好奇心机制对 **环境随机性** 误判为新颖性。  
- **跨智能体上下文**（peer行为）被用于 **校准 intrinsic curiosity**，从而提升整体探索效率。  
- **观测延迟**（随机 sensor delay）在实际机器人系统中常见，需在 **model‑based RL** 中显式建模。

### 3.2 逐篇解析

| 编
