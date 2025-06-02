# 2025-05-29 · cs.LG · Part 1/1

> 论文数：175 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑29  cs.LG 领域日度研究动态报告**  
（共 175 篇论文，全文基于标题 + 摘要，未进行任何捏造或推断）

---

## Ⅰ. 本日热点方向概览  

| 方向 | 涉及论文数 | 研究聚焦点 |
|------|------------|------------|
| **图结构学习 / 图神经网络** | 22 | DAG 编码、图语法、超图自监督、谱 GNN、有效感受野、图自编码、特征‑标签对齐、图谱学习、图正则化等 |
| **扩散模型与逆问题** | 9 | diffusion 逆向推理、等变正则化、约束解码、扩散加速、扩散 Fisher、扩散用于 RL、扩散在化学逆向合成等 |
| **大语言模型（LLM）与多模态对齐** | 28 | 安全约束工作流生成、LLM 代理谈判、LLM 推理多样性、LLM 服务 SLO、LLM 量化、LoRA 改进、模型合并、调优不忘记、对齐公平、RLHF 加速、LLM 代码生成鲁棒性等 |
| **强化学习 & 可靠/鲁棒 RL** | 15 | 离线/跨域鲁棒 RL、分层/混合流匹配、模型合并在 RL、奖励公平、RLHF 变体、策略改进+diffusion、分布式 RL 框架、RLHF 方差提升等 |
| **联邦学习 & 去中心化学习** | 13 | 公平 K‑means、联邦 Prompt 学习、去中心化模型共享、低秩分解通讯、加速梯度估计、分层联邦 LoRA、FL 软硬件协同、联邦稀疏化、贡献评估、跨域模型合并等 |
| **时间序列 & 预测模型** | 12 | 基于 Koopman‑Kalman VAE、PatchEchoClassifier、结构化剪枝TSFM、CrossLinear、后处理修正 PIR、时序自回归视角、Transformer‑LSTM 视角、时序表示自监督、时序生成的 Top‑K 评估等 |
| **公平/伦理/可解释** | 10 | K‑means 公平、子群偏移鲁棒、LLM 对话公平、模型解耦、数据归因、验证代码生成、模型校准、对抗惩罚、偏差源识别、风险评估等 |
| **模型压缩 / 量化 / 稀疏** | 9 | Adaptive rounding (YAQA)、DenoiseRotator（剪枝鲁棒性）、LoRA 初始化、LoRA 旋转 (RadarGate)、低秩矩阵分解、转置稀疏、结构化剪枝、混合 LoRA、模型合并的 SVD 对齐等 |
| **新型优化 / 训练技巧** | 9 | 复杂度控制、模型空间拓扑、Adam 与 SGD 隐式偏置、学习率自由方法、梯度度量、动态光谱反向传播、激活梯度度量、参数空间二阶加速、分布式 ADMM 训练等 |
| **跨模态 / 视觉‑语言** | 11 | CLIP 替代 QLIP、视觉‑语言‑动作模型、视觉大模型偏见、跨域自监督、对齐概率、提示增强、视觉‑语言‑动作的知识隔离、双模姿态对齐等 |
| **系统/硬件层面** | 6 | LUMION（光纤容错）、AllReduce Stragglers、可编程光纤、GPU 故障快速恢复、异构资源调度、系统级的安全容错、代码生成的验证基准等 |
| **其他新兴方向** | 13 | 生成式 PDE、监督训练的模型免疫、贝叶斯神经尺度定律、离散扩散化学合成、脑‑EEG 大模型微调、图推理的统一视角、稳健路径损失、GPU 编码、分布式 Bayesian Optimization、神经微分方程、图结构多分辨率、模型不确定性、态度调控等 |

> **核心趋势**：① **图结构化与图语法** 正在从单纯的 GNN 向 **可压缩的图语法、可验证的工作流** 迁移；② **扩散模型** 正在被 **等变正则化、约束解码** 与 **RL** 深度融合；③ **LLM 对齐与安全** 正从 **RLHF → 多样性/公平/奖励公平** 拓展；④ **联邦学习** 与 **低秩/低通信** 结合，出现 **去中心化、预测式贡献评估**；⑤ **模型压缩** 趋向 **端到端误差界** 与 **结构化稀疏** 的可解释性；⑥ **系统层面**（光纤、AllReduce、调度）逐步紧跟 **大模型服务** 的现实需求。

---

## Ⅱ. 代表性工作及细分对比  

下面对每个热点方向先给出 **共性技术/挑战**，随后列出 **各论文的独特贡献**，并对比差异亮点。

### 1️⃣ 图结构学习 & 图神经网络  

| 论文 | 主要技术 | 任务/数据 | 亮点 |
|------|----------|------------|------|
| **[1] Directed Graph Grammars for Sequence‑based Learning** | 将 DAG 视为 **无歧义文法产生式**，实现 **无损压缩** 与 **序列等价表示** | 图生成、属性预测、贝叶斯优化 | 第一次将 DAG 编码为唯一的产生式序列，提供 **可逆**、**紧凑** 的序列化；代码开源。 |
| **[14] Hyperbolic‑PDE GNN** | 把消息传递视为 **双曲 PDE 系统**，连通 **谱 GNN** 与 **时域微分方程** | 节点分类、图回归 | 用 **超曲线方程** 解释 **信息传播**，并通过 **多项式近似** 改进谱 GNN 表达力。 |
| **[46] Improving the Effective Receptive Field of MPNNs** | **多尺度层次聚合**（IM‑MPNN），理论解释 **ERF 受限** 与 **over‑squashing** | 长程图基准 (LRGB) 等 | 与传统 MPNN 对比，显著提升长距离依赖捕获能力，保持计算效率。 |
| **[63] Graph Positional Autoencoders** | 双路径：**特征 + 位置** 重建，利用 **特征路径的位置信号** 与 **位置路径的特征** | 同质/异质节点分类、图属性预测、迁移学习 | 通过 **节点特征位置双重自监督**，捕获高频/低频信息，实测超越多数自监督基线。 |
| **[90] Subgraph Gaussian Embedding Contrast** | 把子图映射到 **高斯空间**，使用 **Wasserstein/Gromov‑Wasserstein** 距离做对比 | 多图任务 (分子属性、社交网络) | 将 **分布式子图嵌入** 与 **最优传输距离** 结合，显著提升 SSL 表现。 |
| **[52] Graph Random Walk with Feature‑Label Space Alignment** | **随机游走‑图** 融合特征‑特征、标签‑标签、特征‑标签三类关联；低秩分解 + 空间对齐 | 多标签特征选择 | 兼顾 **非线性关联** 与 **特征‑标签对齐**，在 7 个基准上表现最佳。 |
| **[71] Bidirectional Predictive Coding** | 将 **生成与判别** 双向预测融合，实现 **生物可实现** 的电路 | 多模态学习、缺失信息推断 | 同时支持 **生成式** 与 **判别式** 推理，实验显示超越单向模型。 |
| **[111] Global optimization of graph acquisition functions for NAS** | 将 **图结构搜索空间** 用 **可达性、最短路** 编码，形成 **离散 BO acquisition** 优化 | 神经体系结构搜索 (NAS) | 首次给出 **图 BO** 的显式离散优化框架，实验证明搜索效率提升。 |
| **[106] Generalized Skew Spectrum of Graphs** | 基于 **群表示** 与 **调和分析** 推广 **Skew Spectrum**，支持属性图、超图 | 图同构判别 | 在保持 **多项式时间** 的前提下，提高图不变式的表达能力。 |
| **[58] Land‑Use Change over Oman**（虽然属于遥感）| 使用 **多光谱 Sentinel‑2** 与 **监督学习** 监测 LULC 变化 | 土地利用分析 | 展示了 **多光谱+ML** 在实际遥感任务中的有效性。 |

**共性挑战**：  
- **长程依赖/过度压缩**（Over‑squashing）在传统 MPNN 中仍然突出。  
- **图的可解释性** 与 **自监督目标** 的对齐仍缺系统化方法。  
- **图结构的离散搜索** 与 **BO** 之间的桥接尚处于探索阶段。

**创新点对比**：  
- **[1]** 用 **文法** 而非基于邻接矩阵的编码，提供 **无歧义序列**；  
- **[14]** 把 **PDE** 与 **谱 GNN** 结合，提供 **连续动力学视角**；  
- **[46]** 用 **层次共聚** 拓宽 **Effective Receptive Field**；  
- **[63]** 引入 **位置路径** 双路自编码，解决 **频谱偏置**；  
- **[90]** 将 **子图的分布** 纳入对比，使 SSL 更稳健。

---

### 2️⃣ 扩散模型、逆问题与约束解码  

| 论文 | 关键方法 | 任务 | 结果 |
|------|----------|------|------|
| **[3] EquiReg: Equivariance Regularized Diffusion** | 为 diffusion 加入 **等变误差正则**，引导采样回到 **数据流形** | 图像恢复、PDE 求解 | 在 **采样步数不足** 时仍保持高质量，提升收敛速度。 |
| **[24] DINGO: Constrained Inference for Diffusion LLMs** | **动态规划** 实现 **正则表达式约束**，保持 **分布不变** | 符合结构化 JSON、符号数学 | 在标准基准上提升 **68%** 的约束满意率。 |
| **[56] Efficiently Access Diffusion Fisher** | 证明 **Diffusion Fisher** 位于 **score·data 外积空间**，提供 **trace 与 mat‑vec** 快速近似 | 似然评估、对偶优化 | 计算显著加速且误差有理论上界。 |
| **[59] Score‑based Generative Modeling for Conditional Independence Testing** | 用 **切片条件分数匹配** + Langevin 采样，实现 **精确类型Ⅰ误差控制** | 条件独立检验 | 超越 GAN‑based、Flow‑based 方法。 |
| **[73] DACERv2** | 在扩散步骤中加入 **Q‑gradient 辅助监督**，加 **时间权重** | 在线 RL（Gym） | 只用 **5 步** 扩散即接近完整扩散性能。 |
| **[80] Diffusion Guidance Is a Controllable Policy Improvement Operator** | 将 **diffusion guidance** 视为 **策略改进算子**，无需学习 value function | 离线 RL | 示范 **指导系数** 与 **性能提升** 成正比。 |
| **[125] DiffER** | **类别化扩散** 用于 **化学逆合成**，一次性生成完整 SMILES 序列 | 化学 retrosynthesis | Top‑1 准确率 **SOTA**，并提供 **长度不确定性** 估计。 |
| **[77] Rethinking Regularization Methods for KGC** | **稀疏正则 (SPR)** 融入 **rank‑based selective sparsity** | 知识图谱补全 | 超越传统 L2、Dropout 等正则，打开性能上限。 |
| **[108] Learning Interpretable Differentiable Logic Networks for Tabular Regression** | 将 **逻辑网络** 拓展至 **回归**，单阶段可微学习 | Tabular 回归 | 与深度模型相当但保持可解释性。 |
| **[114] How do Transformers Learn Implicit Reasoning?** | 通过 **语义 patch** 与 **余弦聚类** 解释 **隐式多跳推理** | 结构化推理 | 揭示三阶段学习曲线（记忆 → 泛化 → 跨域）并给出诊断工具。 |

**共性**：  
- 扩散模型的 **采样成本** 与 **约束可控性** 是两大瓶颈。  
- 通过 **等变正则**、**梯度引导**、**离散化概率** 等方式，可在 **更少步数**、**满足结构约束** 的情况下保持性能。  

**创新亮点**：  
- **[3] EquiReg** 利用 **等变误差** 把 **流形** 信息嵌入采样；  
- **[24] DINGO** 用 **DP** 兼容 **正则表达式**，实现 **分布保持**；  
- **[56]** 通过 **外积空间** 直接访问 **Diffusion Fisher**，省去自动微分；  
- **[73] DACERv2** 把 **Q‑gradient** 注入每一步，显著加速。

---

### 3️⃣ 大语言模型、对齐、推理与安全  

| 论文 | 主题 | 关键技术 | 实验/数据 |
|------|------|----------|-----------|
| **[2] MermaidFlow** | **Agentic Workflow Generation** 的安全约束进化 | **Mermaid** 中间表示 + 进化算子 (交叉、变异、插入、删除) | 在 **Agent Reasoning Benchmark** 中提升成功率、收敛速度。 |
| **[9] LLM Agents for Bargaining** | **谈判** 任务 → **BargainArena** 数据集 + **utility‑based 反馈** | 人类对齐的 **经济学奖励**，支持 **Opponent‑Aware Reasoning** | 结构化反馈显著提升 LLM 谈判深度。 |
| **[13] Scalable Complexity Control** | **模型复杂度控制**（初始化幅度 & 权重衰减） | 通过 **常数初始化率** 改善 **Scaling Law** | 2.4B 模型在 1T tokens 上表现更好。 |
| **[16] SCORPIO** | **LLM 推理服务** 中的 **SLO** 优化 | **TTFT Guard**（最早截止时间） + **TPOT Guard**（基于 VBS）+ 预测模块 | 系统 goodput 提升 14.4×，SLO 达成率提升 46.5%。 |
| **[19] Bayesian Neural Scaling Law Extrapolation** | **神经尺度律** 的 **贝叶斯** 推断（PFN） | 基于 **PFN** 元学习合成 **无限函数** | 在小数据场景表现优于点估计方法。 |
| **[21
