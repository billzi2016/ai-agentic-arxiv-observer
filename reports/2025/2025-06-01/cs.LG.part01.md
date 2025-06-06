# 2025-06-01 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑01 cs.LG（机器学习）日度研究动态报告**  
**共计 60 篇论文（第 1/1 部分）**  

---

## 1. 本日热点方向概览  

| 序号 | 主题聚类 | 论文数量 | 主要研究问题 |
|------|----------|----------|--------------|
| 🔹结构学习 & 图模型 | 1、2、7、8、9、14、28、31、32、42、51 | 11 篇 | 如何在 **图/网络结构** 上实现更高效、可解释或更安全的学习（结构自学习、稀疏微调、隐私反演、稳定性、约束解码） |
| 🔹生成式模型·扩散 / 流 / 物理 | 12、15、16、20、30、40、44、45、59 | 9 篇 | **扩散模型** 与 **流模型** 的理论极限、频谱偏差消除、规划/安全约束、训练加速、时间序列建模 |
| 🔹大模型微调 & 参数高效方法 | 4、8、31、34、47、48、56 | 7 篇 | **Sparse / Low‑rank / LoRA** 系列的改进（Principal Weights、Uni‑LoRA、Boxed Abstraction Monitor、SGG、Doubly‑Robust RLHF、FedRPCA、SafeSteer） |
| 🔹强化学习（RL）新视角 | 5、6、18、21、27、33、38、41、52、55 | 10 篇 | **目标‑条件、协同、轨迹拼接、随机时间、乐观 critic、元‑uncertainty、慢特征、层次化、弹性权重** 等多维度提升 RL 的稳健性与样本效率 |
| 🔹理论分析与可解释性 | 1、11、12、14、35、36、37、58、59、60 | 10 篇 | **学习的无穷宽极限、信息‑理论泛化、TD 收敛、验证可声音、特征归因基准、通用性‑辨识极限、可解释注意力、神经元设计** |
| 🔹多模态 / 结构化任务 | 3、13、17、22、24、25、46、50、57 | 9 篇 | **3D 分子潜空间、语音去学习、分子关系学习、长度外推、代谢稳健性、预算分配、量子‑经典药物生成、时序模式、森林火险** |
| 🔹系统与平台层面优化 | 23、26、29、30、49、53 | 6 篇 | **联邦学习稀疏、去中心化 SGD、数据异质性综述、Wasserstein 量化、动态图多分辨率检测、集成聚类理论** |

> **总体趋势**：① **结构自学习** 与 **稀疏微调** 交叉渗透，几篇工作显示通过学习图/注意力拓扑或低秩投影即可兼顾预测、解释和计算效率。② **扩散/流模型的理论深化**（无限宽注意力、频谱偏差、误差上下界）为后续安全、物理约束生成奠定基础。③ **RL 的轨迹拼接 / 随机停时** 让离线 RL 在长时序和未知终止条件下更具实用性。④ **大模型安全与不确定性**（LoRA‑BAM、SafeSteer、LLM 不确定性）成为热点，伴随 **可解释性基准**（XAI‑Units）与 **验证可声**（No Soundness）等严谨评估工具的出现。

---

## 2. 代表性工作详解  

### 2.1 结构学习与图模型（11 篇）

| 编号 | 核心贡献 | 方法要点 | 任务/数据集 | 亮点 |
|------|----------|-----------|---------------|------|
| **[1] Learning Juntas under Markov Random Fields** | 首次将 **无监督结构学习** 与 **监督奇偶子集（junta）学习** 结合，针对 **MRF** 在平滑分析框架下实现 $O(\log n)$ 规模的 junta 学习。 | 两阶段：① 结构学习（估计依赖图），② 基于贪婪监督的变量选择。 | 交叉验证的合成 MRF 与真实图像像素 MRF。 | 首例结构学习直接驱动监督学习的理论证明。 |
| **[2] Beyond Attention: Learning Spatio‑Temporal Dynamics with Emergent Interpretable Topologies**（InterGAT‑GRU） | 用 **可学习对称交互矩阵** 替代 GAT 中的遮罩注意力，实现 **结构自学习 + 计算加速**。 | - 完全可学习的 $N \times N$ 对称矩阵；<br>- 结合 GRU 时间解码。 | SZ‑Taxi（城市交通）和 Los‑Loop（道路流）| 预测误差下降 21%（SZ‑Taxi）/6%（Los‑Loop），训练时长缩短 60‑70%，且稀疏拓扑与社区结构高度吻合。 |
| **[7] A Dynamic Stiefel Graph Neural Network for Efficient Spatio‑Temporal Time Series Forecasting**（DST‑SGNN） | 引入 **Stiefel 流形约束** 的图频谱卷积 (SGSC) 与 **线性动态图优化** (LDGOSM)，显著降低动态图学习的计算复杂度。 | SGFT 矩阵在 Stiefel 流形上保持正交，适配动态图；多层 SGSC 捕获高阶时空相关。 | 7 大公开 STTS 数据集（交通、气象等） | 在保持或提升精度的前提下，计算成本比 SOTA 下降 30%+。 |
| **[8] Uni‑LoRA: One Vector is All You Need** | 将所有 LoRA 变体统一为 **高维向量投影** 框架；提出 **等距投影矩阵** 实现 **全局参数共享**，仅需 **一个可训练向量** 即可重构全部 LoRA 参数。 | 核心是 $P \in \mathbb{R}^{D \times d}$（$d \ll D$），通过 $P$ 将微调向量映射回全部 LoRA 参数。 | GLUE、数学推理、指令微调基准 | 参数效率创历史新高（相对 LoRA 参数 0.1%），性能不降甚至提升。 |
| **[9] Unlearning Inversion Attacks for Graph Neural Networks** | 首次展示 **图模型“去学习”后的逆向推断攻击**，并提出 **TrendAttack** 利用 “confidence pitfall” 重建已删除边。 | 1) 基于节点置信度下降的理论模型；2) 自适应相似度阈值区分已删除/保留边。 | 4 大真实 GNN 数据集（Cora、Citeseer 等） | 攻击成功率显著高于现有成员推断基线，揭示现有图去学习的隐私风险。 |
| **[28] Pilot Contamination‑Aware Graph Attention Network for Power Control in CFmMIMO** | 设计 **自监督 GAT** 能在 **pilot 污染** 环境下处理 **可变 UE 数量** 的下行功率控制任务。 | - 用图注意力捕获 UE‑UE 干扰图；<br>- 通过自监督目标（如功率误差）避免昂贵标签获取。 | CF‑mMIMO 大规模仿真（5G‑NR） | 与最优加速投影梯度法匹配，且在 UE 数量变化时仍保持鲁棒。 |
| **[31] LoRA‑BAM: Input Filtering for Fine‑tuned LLMs via Boxed Abstraction Monitors** | 在 LoRA 微调层加入 **盒子抽象监视器** 实现 **OOD 检测**，并通过 **同义改写正则化** 提升边界鲁棒性。 | 将微调数据的特征向量聚类后围盒化；超出盒子即判为 OOD。 | 多模型（LLaMA‑7B、Vicuna‑13B） + 多任务测试 | 与现有检测器相比 F1 提升约 12%，几乎无额外推理开销。 |
| **[32] Understanding Model Reprogramming for CLIP via Decoupling Visual Prompts** | 将 CLIP 的 **单一视觉提示** 拆分为 **多模态提示**（基于描述因子或无监督聚类），并利用 **概率重加权矩阵 (PRM)** 融合。 | DVP‑cse / DVP‑cls + PRM | 11 downstream 分类任务 | 误差下降 4‑6%，并提供每类提示贡献的可解释概率解释。 |
| **[42] ZapFormat: Earley‑Driven Dynamic Pruning for Efficient Structured Decoding** | 基于 **Earley 解析** 动态剪枝（ZapFormat）大幅削减构造合法 token mask 的计算，结合 **Formatron 引擎** 实现 **2×** 推理加速。 | - 动态维护 Earley 状态集；<br>- 缓存状态复用；<br>- 支持 JSON、DSL、语义解析等。 | 多种结构化生成基准（JSON, Schema, Semantic Parsing） | 精度保持 > 99% 的同时，推理速度相较最先进实现提升 2‑fold。 |
| **[51] On the Stability of Graph Convolutional Neural Networks: A Probabilistic Perspective** | 将 **图结构扰动** 从最坏情况分析转为 **分布感知** 的 **概率模型**，给出 **输出扰动上界** 与输入数据统计的显式关系。 | 通过随机扰动的 **期望‑方差** 分析；提供 **稳健性指标** 与 **对抗鲁棒性** 的统一度量。 | 多种 GCN 实验（Cora, OGB, 社区检测） | 在实际噪声下比传统最坏情况更贴合实验，指导防御设计。 |
| **[53] Generalization Performance of Ensemble Clustering: From Theory to Algorithm** | 给出 **集成聚类** 的 **泛化误差、超额风险** 上界 $\mathcal{O}(\sqrt{\frac{\log n}{m}}+\frac{1}{\sqrt{n}})$，并通过 **加权‑多样性** 设计新算法 GPEC，显著提升 NMI/ARI/Purity。 | 理论证明“一致性”与**多样性‑偏差权衡**，并转化为 **最小‑最大** 优化。 | 10 公共聚类基准 | 与 SOTA 方法对比提升 6‑7%（相对）。 |

**共性**：这些工作均聚焦 **结构自学习、参数稀疏或低秩、以及可解释/可验证性**。它们共同的技术路线是：**先学习/约束模型内部拓扑（图、注意力、投影），再在此拓扑上进行任务优化**，从而实现 **更高效、更安全、更易解释** 的系统。

**差异亮点**  
- **[1]** 通过 MRF 结构学习实现监督学习的理论加速，是 **理论 → 实践** 的完整闭环。  
- **[2] & [7]** 分别在 **时空图** 与 **Stiefel 流形** 上突破了计算瓶颈。  
- **[8]** 把 **LoRA** 统一到 **单向量** 投影，展示了 **极致参数共享** 的可能。  
- **[9]** 逆向攻击提醒 **图去学习** 的 **隐私泄露** 风险。  
- **[31] & [56]** 系列工作则从 **LLM 安全** 的角度出发，用 **特征空间盒子** 或 **激活向量 steering** 实现 **可控输出**。  
- **[42]** 用 **Earley 动态剪枝** 把 **约束解码** 的复杂度降至 **线性**，为大模型结构化生成打开新门。

### 2.2 扩散 / 流模型的理论与实践（9 篇）

| 编号 | 核心贡献 | 方法要点 | 实验/数据 | 重点突破 |
|------|----------|-----------|-----------|----------|
| **[12] Infinite‑Width Limit of a Single Attention Layer** | 首次在 **标准 $1/\sqrt{n}$ 缩放**、**有限头数** 条件下，用 **Tensor Programs** 推导注意力层的 **非高斯极限分布**。 | 条件高斯 → 复合层级结构；给出精确极限律。 | 与 BERT/ViT 多层注意力对比验证 | 为 **Transformer 无限宽理论** 提供第一块非高斯基石。 |
| **[14] Generalization in VAE and Diffusion Models
