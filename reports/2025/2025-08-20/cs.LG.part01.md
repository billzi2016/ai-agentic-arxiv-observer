# 2025-08-20 · cs.LG · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑20 cs.LG 每日研究动态报告**  
（共 79 篇论文，约 15 GB 文字信息）  

---

## 一、热点方向概览  

| 方向 | 关键子主题 | 代表性论文（编号） | 研究动机/核心问题 |
|------|------------|-------------------|-------------------|
| **图神经网络（GNN）与图生成** | ① 图压缩/凝练<br>② 图生成（结构‑特征同步）<br>③ 图学习理论 | 1、3、6、7、30、31、42、43、48、62 | 大规模图的存储/计算成本、生成高质量图、结构‑特征耦合、算法可解释性以及对学习动态的理论刻画。 |
| **大模型安全与对齐** | ① 幻觉检测 & 不确定性估计<br>② 自监督反馈与自校验<br>③ 对抗/越狱攻击防御 | 12、15、47、54、69、71 | 通过 logits‑层能量、双向学习、对抗优化等手段提升 LLM 输出可靠性，降低对人工标签的依赖。 |
| **联邦/边缘学习** | ① 客户端漂移 & 轮次漂移<br>② 高效知识蒸馏<br>③ 边缘定位与 GNSS 纠错 | 20、38、2、21 | 在数据异构、通信受限的环境中实现模型收敛、实时定位以及推理调度的资源‑效能优化。 |
| **生成模型创新** | ① Flow‑matching 与占用模型<br>② 低维/单-step 扩散<br>③ Squeezed Diffusion & 结构化噪声 | 5、10、42、49、35、42、50 | 通过在潜在空间注入先验、削减噪声维度、或直接改写源分布来提升生成质量与可控性。 |
| **强化学习与自监督** | ① 教师‑引导 RL<br>② 计算‑最优 RL 规模化<br>③ 层次技能编译 | 4、19、50、36、56 | 通过教师信号、Chebyshev 多项式基、层次目标编译等手段提升样本效率、收敛速度与任务扩展能力。 |
| **可解释性、因果与反事实** | ① 反事实数据增强（图、时间序列）<br>② Shapley & FANOVA GP 解释<br>③ 数据影响度量 | 5、11、14、30、31、43、45、52、62 | 通过构造反事实图/序列、精确计算 Shapley、度量数据贡献等方式提升模型透明度及公平性。 |
| **机器学习理论** | ① 过平滑、过拟合的谱分析<br>② 非渐近收敛界限<br>③ 异构腐败下的稳健估计 | 3、6、66、68、45、44 | 使用谱图理论、随机微分方程、极小化风险的非均匀噪声模型等方法，解释深度网络在不同噪声/结构下的表现极限。 |

> **总体趋势**：*把“结构化/多模态先验”直接嵌入模型核心（张量分解、信息瓶颈、流匹配）*；*大模型安全从后置检测转向前置自监督校正*；*边缘计算需求推动“轻量化+可解释”双轨发展*。

---

## 二、主题细分与代表性工作  

### 1️⃣ 图神经网络与图生成  

| 编号 | 标题 | 贡献要点 | 方法亮点 | 任务/数据集 |
|------|------|----------|----------|--------------|
| **1** | *Multi‑view Graph Condensation via Tensor Decomposition* (GCTD) | 首次将 **张量分解** 用于 **图凝练**，实现节点映射可解释；显著降低图规模（最高 4×↑accuracy） | 多视图张量分解 + 线性/多线性映射，避免双层优化 | 6 个公开大图（Drug‑discovery、社交媒体等） |
| **3** | *On the Interplay between Graph Structure and Learning Algorithms in GNNs* | 从 **噪声视角** 推导 **SGD 与 Ridge** 在 GNN 中的 **过剩风险**（excess risk），给出谱图‑风险关联公式 | 通过谱图理论把 **图度分布（regular vs power‑law）** 映射到学习动力学 | 经验验证在 Cora、PubMed、OGB‑Products |
| **6** | *A Non‑Asymptotic Convergent Analysis for Score‑Based Graph Generative Model* | 首次给出 **SGGM**（结构‑特征耦合 SDE） 的 **非渐近收敛上界**，解析 **拓扑属性** 对误差的影响 | 将 **系统耦合 SDE** 分解为三类生成范式；提出 **归一化技巧** 提升收敛 | 合成图模型（Erdos‑Renyi、Barabási‑Albert） |
| **7** | *SBGD: Improving Graph Diffusion Generative Model via Stochastic Block Diffusion* | 引入 **块图空间**（Stochastic Block） 大幅降低显存（最高 6×）并实现 **大小泛化** | 将 **结构先验** 融入 **块表示** + 兼容现有 GDGM | **Large‑scale** 化学分子图、社交网络 |
| **30** | *Improving Fairness in GNNs via Counterfactual Debiasing* (Fair‑ICD) | 使用 **反事实邻域扩增** 消除 “敏感信息泄露”，并通过 **对抗判别器** 调整嵌入 | 先生成多样化的 **反事实子图** 再做消息传递；在 **3 种 GNN** 上实验 | 各类基准（Credit‑defaulter, Recidivism） |
| **31** | *Addressing Graph Anomaly Detection via Causal Edge Separation and Spectrum* (CES2‑GAD) | 通过 **因果分离** 将 **同质/异质边** 分离，再用 **混合谱滤波** 检测异常 | 结合 **因果图干预** 与 **频域特征**，对 **异质异常** 有显著提升 | 4 大实际网络异常检测数据 |
| **42** | *Source‑Guided Flow Matching* (SGFM) | 直接 **修改源分布** 而不改预训练向量场，实现 **精确指导**，提供 **Wasserstein** 误差界 | 将 **采样** 与 **流匹配** 解耦，可自由选取采样算法 | 2‑D 合成、物理逆问题、医学成像 |
| **43** | *Enhancing Contrastive Link Prediction With Edge Balancing Augmentation* (CoEBA) | 提供 **节点度平衡** 的图增强（EBA），并给出 **对比学习** 的 **理论误差界** | 通过 **度平衡** 与新的 **对比损失** 同时提升鲁棒性 | 8 大链接预测基准 |
| **48** | *Graph Structure Learning with Temporal Graph Information Bottleneck* (GTGIB) | 将 **图结构学习** 与 **时间信息瓶颈** 融合，抑制噪声并提升**归纳** 能力 | 两阶段 **结构增强 + TGIB 正则化**，提供 **变分近似** 计算 | 4 大时序图链接预测 |
| **62** | *Fragment‑Wise Interpretability in GNNs via Molecule Decomposition* (SEAL) | 通过 **分子子结构分解** + **显式降低跨片消息传递**，实现 **局部贡献解释** | 采用 **子结构注意力** 与 **因果贡献学习** | 公开分子属性预测数据（QM9、ESOL） |

**比较与差异**  
- **压缩 vs 生成**：1 侧重 **压缩**（保留映射），7、6、42、43 则聚焦 **生成**（保持高质量或对比学习）。  
- **理论深度**：3、6、31、44 为 **理论驱动**（谱风险、非渐近界、因果谱分析），而 1、7、42 为 **方法创新**。  
- **公平/解释**：30、62 在 **可解释/公平** 上做专门设计，采用 **反事实/子结构** 抽象。  

---

### 2️⃣ 大模型安全、对齐与自监督  

| 编号 | 标题 | 主要贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **12** | *DuPO: Enabling Reliable LLM Self‑Verification via Dual Preference Optimization* | **双向学习** 生成 **annotation‑free 反馈**，解决 RLVR 标注成本高、任务局限 | 将 **原任务输入** 分解为已知/未知，构造 **逆任务** 重新生成未知部分；利用 **LLM 自身** 实现双任务 | 翻译 756 方向（COMET ↑2.13），数学推理（+6.4%） |
| **15** | *Semantic Energy* | 基于 **logits** 的 **能量模型** 检测 **LLM 幻觉**，克服 **语义熵** 的后验不足 | **语义聚类 + Boltzmann 能量**，直接在 **倒数第二层** 计算不确定性 | 多基准（TruthfulQA, MMLU）显著提升检测准确率 |
| **47** | *Universal and Transferable Adversarial Attack on LLMs Using Exponentiated Gradient Descent* | **指数梯度下降** 优化 **松弛 one‑hot** 触发词，实现 **通用、可迁移** 越狱 | 通过 **Bregman 投影** 保持在 **概率单纯形**，提供收敛证明 | 5 开源 LLM、4 攻击数据集，成功率最高 |
| **54** | *Linear Preference Optimization* (LPO) | 通过 **绝对差损失** 与 **梯度分离** 消除 DPO 的 **过拟合/崩溃** ，提供 **可调拒绝抑制** | 线性正则 + **offset 约束**，在 **文本、数学、TTS** 多任务上提升 | 多基准实验，整体性能超越 DPO |
| **69** | *Evaluating Sparse Autoencoders for Monosemantic Representation* | 第一次 **量化** SAE 对 **概念分离度** 的提升，用 **JS 距离** 评分 | 引入 **APP**（概念后验概率抑制）进行精准干预 | 在 Gemma‑2‑2B、DeepSeek‑R1 上验证，概念控制误差最低 |
| **71** | *Side Effects of Erasing Concepts from Diffusion Models* | 构建 **SEE** 基准，系统评估 **概念擦除** 的 **旁效** 与 **规避** 能力 | 使用 **层级/组合 Prompt** 深度测评，量化 **属性泄露** 与 **邻近概念影响** | 对 4 大开源 Diffusion 模型（Stable Diffusion 等）进行实验 |

**共性**：均尝试 **在
