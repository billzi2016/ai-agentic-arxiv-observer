# 2023-10-08 · cs.LG · Part 1/1

> 论文数：40 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑10‑08 cs.LG 每日研究动态报告**  
（共 40 篇 arXiv 论文，约 9 000 字）  

---

## Ⅰ. 今日热点方向概览

| 序号 | 主题 | 涉及篇数 | 关键趋势 |
|------|------|----------|----------|
| 1 | **时间序列建模 & 预训练** | 4（TEMPO、CloudOps 预训练、PromptTPP、Waveformer） | - 将 **GPT‑类大模型** 与时间序列相结合；<br>- **Prompt** 与 **分解** 机制帮助跨域零‑shot 迁移；<br>- 大规模 **CloudOps** 数据集首次达到 **十亿级**；<br>- 通过 **小波‑Transformer** 结合提升 **长时程** 预测与求解偏微分方程的鲁棒性。 |
| 2 | **多模态对比学习的鲁棒性** | 1（CLIP‐类鲁棒性分析） | 通过 **类内对比** 与 **类间特征共享** 两大机制解释 **分布转移** 下的零样本表现，首次给出 **理论框架** 并证实 **丰富描述（caption）** 对鲁棒性的贡献。 |
| 3 | **图学习‑数据中心化** | 5（Data‑centric Graph Learning Survey、GSLB、GNN 训练动力学、Simple GNN、STA） | 从 **数据层面**（拓扑、特征、标签）系统化图学习的 **清洗、增强、容错**；<br>提出 **Benchmark（GSLB）** 与 **简化非参数聚合** 方法；<br>**Kernel‑graph alignment** 与 **根子树注意力** 为解释 GNN 学习提供新视角。 |
| 4 | **公平性与属性偏差理论界限** | 1（属性偏差去除的信息论上界） | 首次给出 **非平凡信息论上界**，说明 **强偏差** 情形下现有去偏方法的 **有效性上限**，并在 **合成、图像、人口普查** 数据上实证。 |
| 5 | **主动学习与非独立采样** | 1（Leverage‑Score 主动学习） | 将 **边际 leverage score** 与 **空间覆盖** 的 **非独立抽样**（pivotal sampling）相结合，实现 **样本数 50%** 的削减，并提供 **矩阵 Chernoff** 的新证明。 |
| 6 | **强化学习与跨层/分布式系统** | 6（THz Mesh DRL、GEAR、DRL‑ORA、Reinforce 重新审视、DEFLECT、分布式 RL 经验回放） | - **跨层路由 + 资源分配**（DEFLECT）实现 **毫秒级** 延迟与 **无丢包**；<br>- **GPU‑centric 经验回放（GEAR）** 让大模型 RL 提速 **6×**；<br>- **风险自适应分布式 RL**（DRL‑ORA）统一 **认知/随机不确定性**；<br>- **Reinforce** 通过 **随机搜索梯度估计** 放宽无穷状态/动作空间的收敛假设。 |
| 7 | **大模型量化与稀疏化** | 3（Sub‑8‑bit LLM 量化、OWL 稀疏化、Robust‑GBDT） | - **Block 量化** 解决 **数值缩放偏移**，6‑bit 达到 **19×** 算术密度，4‑bit 近乎无损；<br>- **Outlier‑Weighted Layerwise Sparsity (OWL)** 将 **激活异常** 与 **层稀疏率** 对齐，70% 稀疏下提升 **61.22 perplexity**；<br>- **Robust‑GBDT** 引入 **非凸损失 + Robust Focal** 在噪声/不平衡标签下显著提升 Tabular 分类。 |
| 8 | **联邦学习与数据异构** | 3（FedFed、Asymmetrically Decentralized FL、FL Survey） | - **特征蒸馏（FedFed）** 将 **性能敏感特征** 全局共享、**鲁棒特征** 本地保留，兼顾 **隐私** 与 **异构性缓解**；<br>- **非对称拓扑 + Push‑Sum + SAM** 的 **DFedSGPSM** 在非凸问题下取得 **O(1/√T)** 收敛；<br>- 调研报告梳理 **最新算法**、 **隐私/通信/资源分配** 三大维度。 |
| 9 | **贝叶斯优化与噪声处理** | 2（校正的 Expected Improvement、Reinforce 重新审视） | - **EI** 通过 **协方差修正** 兼容 **异方差噪声**，理论给出 **子线性 regret**；<br>- **Reinforce** 采用 **扰动参数的随机搜索** 估计梯度，放宽 **连续可导** 假设。 |
| 10| **神经算子 & PDE 求解** | 2（Waveformer、PINNs Blow‑up） | - **Waveformer** 用 **小波变换** 捕获 **空间多尺度**，Transformer 捕获 **长时程**，在 **Burgers、KS、Allen‑Cahn、Navier‑Stokes** 上误差提升 **10 倍**；<br>- **PINNs** 对 **Burgers** 在 **有限时间 Blow‑up** 场景给出 **泛化界**，并验证 **误差指标** 与 **Blow‑up 距离** 高相关。 |
| 11| **黑盒优化 & LLM 交互式任务** | 1（LLM 优化能力评估） | 系统评估 **LLM** 在 **交互式提示** 下求解 **离散/连续优化**，发现 **样本规模** 与 **数值范围** 对性能影响显著。 |
| 12| **组合多臂老虎机 & 组合优化** | 2（CMAB 对抗攻击、Solution‑Sampler Policy‑Gradient） | - 给出 **CMAB** 攻击可行性 **必要充分条件**，并说明 **攻击者信息** 对攻击成功率的决定性作用；<br>- 对 **组合问题的解生成器** 提供 **多项式可表达 + 无坏驻点** 的理论保证，并通过 **正则化梯度** 改进收敛。 |

> **总体趋势**：2023‑10‑08 的论文集中体现了 **大模型向非语言领域迁移**（时间序列、图、算子）、**数据中心化思路的回归**（图学习、联邦学习）、以及 **理论严谨性的提升**（公平偏差上界、主动学习的非独立抽样、贝叶斯优化的噪声校正）。在实际系统层面，**GPU‑centric、低位量化** 与 **稀疏化** 成为推动 **大模型部署** 的关键技术。

---

## II. 代表性工作详解

### 1. **TEMPO：Prompt‑based Generative Pre‑trained Transformer for Time Series Forecasting**  
- **核心贡献**：首次把 **GPT‑style 生成式 Transformer** 迁移到 **时间序列** 预测，提出 **两大 inductive bias**：① **趋势‑季节‑残差分解**，② **Prompt 机制** 用于不同分布的适配。  
- **方法亮点**：在预训练阶段学习统一的 **时序表示**，下游任务通过 **Prompt** 自动调节。  
- **实验场景**：在 **零样本（zero‑shot）** 设置下，对 **多模态**（带外部特征）以及 **未见数据集** 均实现 **显著优于 SOTA**（如 N‑BEATS、Informer等）的指标。  
- **意义**：证明 **通用时序基础模型** 可成为 **跨领域时间序列建模** 的“Foundation Model”，为后续 **微调/Prompt‑tuning** 奠定基础。

### 2. **Pushing the Limits of Pre‑training for Time Series Forecasting in the CloudOps Domain**  
- **核心贡献**：发布 **三套规模化 CloudOps 时序数据集**，最大规模 **10⁹** 观测点，填补 **时序领域缺少大数据** 的空白。  
- **方法**：基于 **Transformer‑like 架构**（未具体命名）进行 **大规模预训练**，并在 **零样本** 场景下评估。  
- **实验结果**：在最大数据集上实现 **误差下降 27%**，并提供 **完整基准**（经典模型 vs 深度模型）供社区复现。  
- **意义**：提供 **时序预训练** 的实验平台，推动 **规模化、转移学习** 研究。

### 3. **Prompt‑augmented Temporal Point Process for Streaming Event Sequence (PromptTPP)**  
- **任务**：处理 **持续流式事件序列**（如用户行为、金融交易）中的 **概念漂移** 与 **隐私/内存限制**。  
- **创新**：将 **Continual Learning** 思路引入 **Neural TPP**，构建 **可检索 Prompt 池**（小型可学习向量），模型在每个新任务时仅通过 **Prompt** 调整而不需 **缓存历史样本**。  
- **实验**：在 **三大真实用户行为数据集** 上对比多种基准，**PromptTPP** 在 **预测准确率、记忆占用** 上均领先。  
- **解释**：Prompt 充当 **任务‑specific 记忆**，实现 **无灾难性遗忘**，兼顾 **隐私**（不存储原始事件）与 **效率**。

### 4. **Waveformer for modelling dynamical systems**  
- **任务**：学习 **时变 PDE** 的 **解算子**，尤其是 **长时程预测**（extrapolation）。  
- **技术**：采用 **离散小波变换** 捕获 **空间多尺度**，再喂入 **Transformer** 捕获 **时间演化**。  
- **实验**：在 **Burgers、KS、Allen‑Cahn、Navier‑Stokes** 四个基准上，误差 **提升至 10 倍**，在 **外推** 区域表现尤为突出。  
- **价值**：为 **神经算子** 系列提供 **时频混合** 方案，弥补传统 **Fourier‑Transformer** 在局部不连续性上的不足。

### 5. **Understanding the Robustness of Multi‑modal Contrastive Learning to Distribution Shift**  
- **背景**：CLIP 等 **MMCL** 在 **零样本分类** 与 **跨域迁移** 中表现惊人，但缺乏理论解释。  
- **发现**：两大机制——**类内对比（Intra‑class contrasting）** 与 **类间特征共享（Inter‑class feature sharing）**——共同抑制 **噪声/伪特征**，提升 **特征方差** 与 **信息共享**。  
- **理论**：给出 **特征方差的下界** 与 **caption 冗余度** 对鲁棒性的量化分析。  
- **实验**：利用 **MSCOCO/Conceptual Captions** 训练的 CLIP，在 **Shifted ImageNets** 上显著超越基线。  
- **科普解释**：把 “一张图+一句详细描述” 看作 **多视角标注**，让模型在学习时“相互校正”，从而对数据分布的变化更不敏感。

### 6. **Data‑centric Graph Learning: A Survey**  
- **贡献**：以 **数据层面** 为切入点，对 **图学习** 进行系统综述，提出 **三阶段（修改/增强/防护）** 视角的 **新 taxonomy**。  
- **核心问题**：① **何时** 改动图数据；② **哪些** 图要素（拓扑、特征、标签）需要改进；③ **如何** 防止 **噪声/攻击** 影响。  
- **价值**：为图学习者提供 **从 “模型‑中心” 向 “数据‑中心”** 转换的操作指南，促进 **图数据清洗、增强、鲁棒化** 研究。

### 7. **GSLB: The Graph Structure Learning Benchmark**  
- **动机**：图结构学习 (GSL) 方法众多，却缺少 **统一评估框架**。  
- **贡献**：构建 **20 个数据集 + 16 种 GSL 算法** 的 **全方位 Benchmark**，从 **有效性、稳健性、复杂度** 三维度评估。  
- **附带**：提供 **开箱即用的库**，可视化、训练、评估一体化。实验显示 **某些 GSL 在节点/图分类** 上提升 **5‑15%**，但在 **噪声/稀疏** 场景仍受限。  
- **意义**：为 **GSL 研究** 提供 **可复现、可比较** 的基准，推动 **方法标准化**。

### 8. **How Graph Neural Networks Learn: Lessons from Training Dynamics**  
- **发现**：在 **过参数化** 区域，梯度下降会产生 **“kernel‑graph alignment”** ——学习过程自动利用 **图邻接矩阵** 调整函数空间。  
- **理论**：基于 **NTK (Neural Tangent Kernel)** 与 **图谱特征** 推导出 **对齐现象** 的出现条件。  
- **实证**：在真实 GNN 上观察到 **对齐度** 与 **泛化性能** 高度相关，且在 **异质图（heterophilic）** 上下降明显。  
- **实用工具**：提出 **基于稀疏矩阵的无模型更新** 方法，速度 **数十倍**，效果相当于标准 GNN。  

### 9. **Simple GNNs with Low Rank Non‑parametric Aggregators**  
- **观点**：当前 SOTA GNN 可能 **“过度工程”**（深层、复杂激活等），在 **稀疏、方向性强** 的半监督节点分类上并非必要。  
- **方法**：用 **非参数回归（低秩）** 替代 **可学习聚合**，省去大量超参数调节。  
- **实验**：在 **10+ 基准** 上，非参数方案与 SOTA GNN 差距不大，且 **训练时间显著降低**。  
- **启示**：提醒社区在 **数据集本身** 与 **任务需求** 上反思模型复杂度。

### 10. **Tailoring Self‑Attention for Graph via Rooted Subtrees (STA / STAGNN)**  
- **问题**：标准 **图注意力** 要么 **局部化**（信息窄）要么 **全局化**（失层次结构）。  
- **创新**：引入 **根子树（Rooted Subtree）** 结构，将 **多跳邻居** 直接计算注意力，使用 **核化 Softmax** 把复杂度降到 **线性 O(E
