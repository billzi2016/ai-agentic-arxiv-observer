# 2025-12-09 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑09 cs.LG 研究动态报告  
（共 73 篇论文，约 12 k 字，包含核心贡献、方法要点、实验场景与趋势解读，力求覆盖每篇工作）

---

## 1. 当日热点方向概览  

| 方向 | 代表性主题 | 涉及论文（编号） |
|------|------------|-------------------|
| **加密货币&资本市场** | 长期持有的跨资产排名预测、新闻+图网络的多模态预测、长序列 LSTM 的赛季建模 | 1、28、29 |
| **安全、后门与生物危害** | 后门检测灵敏度提升、去中心化机器抹除、人工智能生物威胁基准 (BBG) 三阶段 | 2、3、21、22、23、32、41、43 |
| **AI 鲁棒性 & 开放世界** | 开放式环境的多代理训练、跨域语言检测、对抗提示搜索、图神经网络的结构编码、Transformer 失效机制 | 4、5、40、57、58、59、66、68、70 |
| **强化学习 / 对齐** | 采用树结构的 RL 后处理 Diffusion、离线 RL 数据中毒、全局预算分配攻击、量子灵感 Decision Transformer | 6、26、30、39、72 |
| **联邦学习 & 隐私** | 自组织分层联邦、激活范数正则化、去噪/差分隐私合成、移动端 LLM 微调、跨环境 LLM 代理 | 16、19、30、41、42、44、45、48、63 |
| **图神经网络 & 结构学习** | 伪黎曼胶囊网络、gHAWK 结构预编码、质量多样性寻找漏洞、可微图 Prompt、图 -> 表格转化、GNN 对血流模拟 | 10、17、34、36、49、57、71 |
| **生成模型 & 物理** | Diffusion 模型对齐、IMU 动作合成、波函数加速 Quantum PINN、时间序列卷积 (ROCKET) 扩展、物理信息量子网络 | 6、13、40、51、52、55、58 |
| **多模态医学 & 表征学习** | 拓扑‑流形脑表征、几何‑随机 SUDEP/中风模型、fMRI+元数据 Transformer、3D 分子几何、神经网络 OOD 与 HRTEM、可解释异常检测 | 11、14、24、31、45、49、62、64 |
| **模型压缩 & 训练加速** | LayerPipe2 的梯度延迟理论、Decoupled Weight Decay 重新标定、NTK‑ECRN 理论框架、GS‑KAN 参数高效、树形 GRPO、强化学习后训练 | 7、9、15、55、56、66 |
| **时间序列与预测** | SPROCKET 原型卷积、波浪‑加速 PINN、长序列 LSTM、动态图卷积、SEED 依赖评估、Diffusion 预报、天气对抗攻击 | 12、13、29、31、38、51、67 |
| **数据合成 & 隐私** | ContextGAN、自动规则抽取 Synthea、字符串记忆攻击、差分隐私合成、合成数据的评价框架 | 41、43、69,  [...] |

> **总体趋势**：  
> 1. **安全/生物威胁** 继续升温，BBG 框架 (3‑23) 为 LLM 生物风险提供系统化基准。  
> 2. **去中心化/隐私** 方案从机器抹除 (21) 走向移动端自行微调 (8)、联邦自组织 (16) 与差分隐私合成 (41)。  
> 3. **跨模态 & 多任务** 成为提升模型鲁棒性的主要手段：语言‑图‑音频‑医学多模态统一建模频繁出现。  
> 4. **结构化强化学习**：从单轨道后训练 (6) 到全局预算分配攻击 (26) 再到量子‑灵感的 Decision Transformer (72)，展示 RL 与生成模型的深度融合。  
> 5. **理论↔实践闭环**：NTK‑ECRN (15)、自然几何鲁棒归因 (56)、层级延迟梯度 (7) 等提供严谨数学支撑，促使新算法获得可解释性与可验证性。

---

## 2. 代表性工作细览  

### 2.1 加密货币与金融市场  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **1** | **Long‑only cryptocurrency portfolio management by ranking the assets** | 首次将**跨资产排序**引入加密组合管理；在每一步预测资产**未来收益排名**再分配权重。 | 使用 **神经网络预测收益排名**（非单资产回报），并将排序信息转化为权重；兼容交易费用。 | 在 2020‑2023 日线数据上 **Sharpe=1.01**、**年化收益 64.26%**，显著优于基线；对手续费鲁棒。 |
| **28** | **Hybrid Model for Stock Market Forecasting** | 将 **新闻情感** 与 **历史价格** 融合进 **GraphSAGE** 异构图，实现方向预测。 | LSTM 编码时间序列，语言模型编码标题，构建公司‑新闻‑行业三层图。 | 在 US equities 与 Bloomberg 数据上 **方向准确率 53%**（比 LSTM 基线提升），对新闻密集公司表现尤佳。 |
| **29** | **Long‑Sequence LSTM Modeling for NBA Game Outcome Prediction** | 构建 **9,840 场**（8 赛季）长序列数据集，验证 **超长 LSTM** 能捕获跨赛季概念漂移。 | 采用单层 LSTM 处理 9,840 场比赛的时间序列，直接输出二分类结果。 | **准确率 72.35%**、**AUC‑ROC 0.7613**，在所有基线（LogReg、RF、CNN）中最佳。 |

### 2.2 安全 / 后门检测 / 生物威胁  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **2** | **Improving the Sensitivity of Backdoor Detectors via Class Subspace Orthogonalization** | 提出 **Class Subspace Orthogonalization (CSO)**，在保持目标类触发贡献的同时抑制非目标类的内在特征，提升异常统计的区分度。 | 将 **约束优化 + 小批干净样本** 用于 **检测统计** 的正交化；插件式、可直接嵌入现有检测器。 | 在混合标签与自适应攻击上显著降低 **误报率**，提升 **检测灵敏度**。 |
| **21** | **Fully Decentralized Certified Unlearning** | 针对 **去中心化网络**（固定拓扑）提出 **RR‑DU**：随机游走的投影梯度上升 / 下降 + 子采样高斯噪声，实现 **(ε,δ)** 认证的删数据。 | 通过 **几何 RDP** 与 **网络混合度** 分析删除误差；提供 **删除容量** 的闭式上界。 | 在 MNIST / CIFAR‑10 上实现 **≈10%** 的忘记准确率（即随机猜），且整体准确率高于去中心化 DP 基线。 |
| **3‑23**（三篇）| **Biothreat Benchmark Generation (BBG) Framework)** | 系列论文完整阐述 **BBG**：从 **任务‑查询架构**（Bacterial Biothreat Schema）到 **Benchmark Generation Process**（7 k 备选 → 1 010 通过质量控制）再到 **Pilot 实施**（在前沿 LLM 上评估）。 | 融合 **actor capability、操作风险**，提供 **层级生物威胁任务**，兼顾 **技术 + 操作** 两大维度；实现 **可重复、可扩展** 的生物风险基准。 | 通过人类评审与模型风险分析，证明 B3 能捕获 LLM 对细菌生物威胁的“提升”效应，提供政策制定者实用评估工具。 |
| **32** | **Exposing Hidden Biases in Text‑to‑Image Models via Automated Prompt Search** | 自动化 **Bias‑Guided Prompt Search (BGPS)**，借助 LLM 生成属性‑中性提示并使用属性分类器引导搜索，揭露 **未记录的偏差**。 | 两阶段：LLM 生成候选 Prompt → 内部特征分类器评分 → 迭代梯度搜索。 | 在 Stable Diffusion 1.5 与最新去偏模型上发现 **新型细粒度偏差**，并通过 **perplexity** 指标证明 Prompt 可被真实用户使用。 |
| **43** | **When Tables Leak: Attacking String Memorization in LLM‑Based Tabular Data Generation** | 设计 **LevAtt**：仅凭生成的表格数据进行 **No‑box Membership Inference**，定位 LLM 对数字串的记忆泄露。 | 攻击目标是 **numeric digit strings**，无需模型内部信息；提供两种防御：**采样扰动** 与 **正则化**。 | 对多型号 GPT‑2/3、LLaMA‑2 等实现 **近 100%** 成员判别，防御后仅有轻微效能下降。 |

### 2.3 AI 鲁棒性 & 开放世界  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **4** | **Robust Agents in Open‑Ended Worlds** | 构建 **MiniHack**（基于 NetHack 的程序化内容生成）并提出 **Maestro**（对抗式课程）以及 **质量多样性** 检测 RL 代理在 **多玩家零和游戏、足球** 以及 **LLM 对抗 Prompt** 中的弱点。 | 1）Procedural task generation；2）Adversarial curriculum；3）Evolutionary搜索产生高效攻击 Prompt。 | 在多任务评测中展示 **显著鲁棒性提升**，并且在 LLM 对抗 Prompt 任务上发现 **可解释的漏洞**。 |
| **5** | **PolyLingua: Margin‑based Inter‑class Transformer for Robust Cross‑domain Language Detection** | 设计 **两层对比学习**（实例分离 + 类对齐）并加入 **自适应 margin**，在 **语言检测** 中实现 **几乎完美的 F1**，且参数仅为 Sonnet 3.5 的 1/10。 | 对 **相似语言、code‑switch** 场景尤为有效；使用 **对比损失 + margin** 让嵌入在紧邻语言之间保持足够距离。 | 在 Amazon Massive 与 Song 数据集上分别达 **99.25% / 98.15%** F1。 |
| **40** | **Refining Diffusion Models for Motion Synthesis with an Acceleration Loss** | 将 **二阶加速度 L_acc** 融入 **文本‑到‑IMU** 生成框架，强制生成的运动序列在离散加速度上保持真实感。 | 将 **加速度一致性** 作为 **二阶正则** 融入扩散模型的损失；在 **高动态活动**（跑、跳）上提升显著。 | 对 **Human Activity Recognition**，使用合成数据提升 **8.7%** 分类准确率；在高动态场景误差下降 **12.7%**。 |
| **57** | **Learning Unmasking Policies for Diffusion Language Models** | 用 **强化学习** 学习 **掩码解开策略**（何时解开哪些 token），替代经验性阈值；在 **半自回归** 与 **全 diffusion** 两种生成模式下均表现出色。 | 将 **Masked Diffusion** 建模为 **MDP**，策略网络为 **单层 Transformer**，输入为模型置信度。 | 在多个基准上匹配或超过手工阈值的质量/吞吐比。 |
| **59** | **Understanding the Failure Modes of Transformers through the Lens of Graph Neural Networks** | 将 **信息传播瓶颈** 理论从 **GNN** 迁移至 **Transformer**，解释 **因果遮蔽**、**层级深度** 与 **对称性破坏** 等失效模式，并用 GNN 解决方案统一解释。 | 系统性对比 **信息混合** 与 **传播距离**；提出 **几何视角** 的改进（例如改进层归一化位置）。 | 通过实验验证多种已知 failure case（如长序列记忆衰减）均可归因于 **传播瓶颈**。 |
| **66** | **Is GPT‑OSS All You Need? Benchmarking Large Language Models for Financial Intelligence** | 对 **GPT‑OSS**（20B/120B）在 **10 大金融 NLP 任务** 进行细粒度 **效率‑精度** 对标，提出 **Token Efficiency Score**。 | 通过 **多任务、统一评估** 证明 **小模型** 在 **资源受限** 场景下可匹配更大模型的性能。 | 在 **金融数据集**（Financial PhraseBank、FiQA‑SA、FLARE FINERORD）上实现 **65.1%** 准确率，**Token/s = 159.8**，显著优于 Qwen‑3‑235B 等大模型。 |

### 2.4 强化学习、离线 RL 与对齐  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **6** | **TreeGRPO: Tree‑Advantage GRPO for Online RL Post‑Training of Diffusion Models** | 将 **去噪过程 → 搜索树**，实现 **高效样本利用**、**细粒度信用分配**、**多子分支** 的 **GRPO** 变体。 | 树结构 **共享前缀噪声**，每个分支对应多条轨迹；优势函数在树上回传。 | 与标准 GRPO 对比 **2.4×** 训练加速，
