# 2025-03-24 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑03‑24 cs.LG 每日研究动态报告  
**篇幅说明**：本报告共计61篇论文，按照研究主题进行归类，先概括该方向的总体趋势与共性，再逐篇列出核心贡献、技术要点、实验场景与实现细节。所有专有名词、模型、数据集均保持原文英文形式，未出现内容不做推断。  

---

### 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表性问题 | 本日主要创新 |
|------|----------------|------------|--------------|
| **图结构分析与图编辑距离** | Diffusion‑based graph matching、算法‑学习混合、鲁棒 GNN 结构 | 计算 **Graph Edit Distance (GED)**、图神经网络的对抗防御、图标签隐私 | DiffGED 用生成式 **diffusion model** 并行生成匹配矩阵；PGNNCert 提供 **任意（边/点/特征）扰动** 的确定性鲁棒证书；GLO‑MIA 在仅有标签的情况下实现高精度成员推断；理论证明 GNN 在 **最短路** 上实现 Bellman‑Ford 对齐。 |
| **大模型稀疏化、剪枝与高效部署** | Maximum Redundancy Pruning (MRP)、层级稀疏度分配、RF‑JSD 评估 | LLM 参数规模导致的部署瓶颈 | MRP 依据 **层间冗余度** 实现非均匀层稀疏；LoTUS 通过 **信息不确定度** 的平滑实现机器学习去学习（Machine Unlearning）且在 ImageNet‑1k 上验证可行；FFN Fusion 将连续 FFN 层并行化，实现 1.71× 推理加速。 |
| **隐私、机器去学习与安全** | 机器去学习 (Machine Unlearning)、差分隐私 (DP) 的非凸‑强凹极小化、对抗样本生成 | 删除已学信息、DP 保证、对抗鲁棒性 | LoTUS 用 Jensen‑Shannon Divergence (RF‑JSD) 量化去学习效果；Improved Rates of DP Nonconvex‑Strongly‑Concave Minimax 提出梯度噪声方差更小的 **DP‑SGDA**；Adventurer 利用 BiGAN 估计状态新颖度提升探索效率。 |
| **大型语言模型（LLM）对齐、个性化与训练效率** | Preference Latent Embeddings (PLE)、RLHF、Zero‑RL、Low‑Rank Adaptation (LoRA) 个性化、Trajectory Balance with Asynchrony (TBA) | 人类偏好对齐、训练成本、跨模型迁移 | PLE 在 **扩散规划器** 中捕获用户偏好并通过偏好逆向优化实现比 RLHF/LoRA 更快的对齐；Zero‑RL 在 10 种基模型上系统评估 **“零强化学习”**；TBA 通过异步 off‑policy 轨迹平衡提升 LLM 后训练的速度与鲁棒性。 |
| **自监督、对比学习与异常检测** | Robust Contrastive One‑class AD (RoCA)、SimCLR‑based 无监督欺诈检测、Anchor‑Stabilized CGAN (Anch‑SCGAN) | 处理噪声/污染数据、少样本、异常检测 | RoCA 结合 **一类分类 + 对比学习** 并在训练期间动态识别潜在异常；SimCLR 在电商交易数据上不依赖标签实现显著提升；Anch‑SCGAN 通过 **锚点-对比‑对抗** 生成少数类样本。 |
| **多模态学习与信息平衡** | InfoReg、ALWNN、MALWNN、Galaxy‑Walker | 多源信息不均衡、算力受限、天文尺度视觉‑语言 | InfoReg 在 **“首学习窗口”** 限制信息丰富模态的学习速率，实现跨模态信息均衡；ALWNN+MALWNN 用 **轻量化小波网络 + few‑shot** 完成调制分类；Galaxy‑Walker 通过 **几何提示 + Mixture‑of‑Experts** 适配球面/双曲空间，实现天文图像‑文本的统一表征。 |
| **强化学习新范式** | SNS‑MDP、EPO、Evo‑Policy、Cooperative RL 生成 CAD 序列、Option Discovery via LLM‑guided HRL | 非平稳、可扩展、层级结构、少样本 | SNS‑MDP 将 **Markov 切换** 引入 MDP，保证 TD 与 Q‑Learning 收敛；EPO 把 **进化搜索** 与 **策略梯度** 融合提升样本效率；RLCAD 用 **强化学习 gym** 自动生成包含 **revolution** 的 CAD 命令序列；LDSC 用 LLM 生成子目标并实现 **选项重复利用**。 |
| **生成模型、扩散与稳定仿真** | Thermalizer、PALATE、HingeRLC‑GAN、Diffusion‑Planner PLE、Diffusion‑based Graph Matching | 长时滚动失稳、评估指标、模式崩溃 | Thermalizer 用 **score‑based diffusion** 在 Autoregressive 仿真中实时去噪，提升混沌系统的滚动时长 10 倍；PALATE 在 **特征‑Likelihood‑Divergence** 基础上通过全期望法提升 DGMs 的 **完整性、计算效率**；HingeRLC‑GAN 将 **hinge loss + RLC 正则** 缓解模式崩溃，实现 FID=18。 |
| **分布式学习、联邦学习与数据流** | Distributionally Robust FL (DRFL)、Streaming FL with Markovian Data、Byzantine‑Resilient MTRL、ADMM‑based DR‑FL | 数据异构、时序依赖、恶意客户端 | DRFL 在 **ADMM** 框架下加入 **分布式鲁棒优化**；Streaming FL 证实在 **Markov 流** 场景下 Minibatch/Local SGD 的样本复杂度仍保持 1/客户端规模的下降；BR‑MTRL 用 **几何中值/Krum** 抵御拜占庭攻击并实现多任务表征学习。 |
| **理论分析与算法收敛** | Finite‑time Two‑time‑scale SA, Global Convergence of Continual Learning, Analytic DAG Constraints, Near‑optimal Active Reconstruction | 非平稳噪声、马尔可夫噪声、结构约束、主动视角规划 | 对 **两时间尺度 SA** 给出 **任意范数收敛** 与 **Markov 噪声** 分析；Continual Learning 在 **非 IID** 条件下证明几乎必然收敛并给出遗忘/后悔率；Analytic DAG 通过 **解析函数族** 生成可微 DAG 约束并提供更快的梯度；Near‑optimal Active Reconstruction 给出 **次线性累计后悔** 上界。 |

> **总体趋势**：  
> 1. **生成式模型（Diffusion）** 正从图匹配、路径规划、仿真稳定化等任务中渗透，成为提升多样性与鲁棒性的核心工具。  
> 2. **大模型稀疏化与高效推理** 继续细化层级稀疏度分配原则，围绕 **冗余度、度量依赖、层间均衡** 展开系统化研究。  
> 3. **隐私/去学习** 与 **差分隐私** 在大规模模型（Transformer、ResNet18）上实现了 **不再全量再训练** 的实际可行性。  
> 4. **LLM 对齐** 正从 **RLHF** 向 **低维偏好嵌入、零强化学习、异步 TB** 迁移，关注 **训练效率、数据约束、跨模型可迁移**。  
> 5. **强化学习** 逐步与 **进化、层级、LLM 引导** 融合，解决 **探索效率、非平稳环境、选项复用** 等长期难题。  
> 6. **联邦学习** 与 **异常检测** 在 **数据异构、时间序列、拜占庭攻击** 场景下的理论与系统实现步入成熟阶段。  

---

### 二、方向详细拆解与论文逐篇概述  

#### 1. 图结构分析、图编辑距离与图神经网络鲁棒性  

| # | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **[1] DiffGED** | 将 **扩散模型** 用于 **GED** 求解，生成并行的 **节点匹配矩阵**，每个矩阵直接映射为编辑路径，避免了 A* 的指数爆炸和传统深度回归的路径不可回溯问题。实验在多个真实数据集上显示 **准确率接近最优**，且运行时间优于大多数 **Hybrid** 方法。 |
| **[16] PGNNCert** | 第一次在 **任意（边、节点、特征）扰动** 下提供 **确定性鲁棒证书** 的 GNN 防御。构建 **PGNNCert** 通过求解 **最坏扰动范围** 的可验证边界，实现对节点/图分类任务的 **全局鲁棒保证**。与仅针对单类扰动的现有证书相比，防御幅度更宽、效果更好。 |
| **[49] GLO‑MIA** | 在仅能获取 **预测标签**（不含概率）的情况下，利用 **扰动图集合的稳健性** 推断训练样本 membership。通过对有效特征的微小噪声扰动生成一组图，统计标签变化的 **Robustness Score**。在 3 数据集、4 种 GNN 上达到 **0.825** 的攻击精度，逼近概率基攻击。 |
| **[55] GNN‑Shortest‑Path** | 证明在 **稀疏正则化** 损失驱动下训练的 GNN **等价实现 Bellman‑Ford**，从而在 OOD（更大图）上仍可精确求解最短路。提供误差上界 **O(ε)**，并在真实大图上验证理论预期。 |
| **[15] Rule‑oriented Regression for Training Data** | 提出 **基于规则的回归**（先定义 Boolean 规则再回归）用于检测训练集是否含 **隐藏错误模式/中毒**，兼容小数据集，代码开源。 |

#### 2. 大模型稀疏化、剪枝与高效推理  

| # | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **[9] Maximum Redundancy Pruning (MRP)** | 揭示 LLM **层间剪枝敏感度** 非均匀、依赖剪枝度量、冗余度均衡三大规律。提出 **迭代式在冗余最高层** 剪枝的 **MRP**，在 LLaMA‑2、OPT 多基准上显著优于传统 **均匀/重要性** 剪枝。 |
| **[5] LoTUS** | 通过 **信息‑不确定度平滑**（上界信息论）降低模型对已删除样本的过度置信，在 **Transformer / ResNet18** 上对比 8 种基线。首次在 **ImageNet‑1k**（不可全量再训练）上展示去学习的 **效率&效果双优**。引入 **RF‑JSD** 作为无标签去学习质量评估。 |
| **[44] FFN Fusion** | 发现 **连续 FFN 层** 常可 **并行化**，提出 **FFN 融合** 将其压缩为单一步骤并行计算。对 Llama‑3.1‑405B‑Instruct 生成 **Ultra‑253B‑Base**，实现 **1.71×** 推理加速、**35×** 每 token 成本下降，且在多个基准上保持性能。 |
| **[61] Efficient Joint Prediction of Multiple Future Tokens** | 通过 **teacher‑forcing 多个后续 token** 与 **瓶颈表示** 方法，提升隐藏状态的 **短期信念表征**，在星图导航任务上明显优于其它多 token 预测方式，为后续 LLM 长期预测提供轻量化思路。 |
| **[41] Bootstrapped Model Predictive Control (BMPC)** | 将 **MPC** 生成的专家轨迹用于 **policy imitation**，并返回强化学习更新，提升高维连续控制任务的 **样本效率** 与 **终端性能**，在机器人的高维步态任务上显著领先。 |

#### 3. 隐私保护、机器去学习与差分隐私  

| # | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **[5] LoTUS** | 如上，提供 **大规模去学习** 的 **信息理论平滑** 与 **RF‑JSD** 评估。 |
| **[6] Improved Rates of DP Nonconvex‑Strongly‑Concave Minimax** | 针对 **非凸‑强凹** 的 **minimax**（如 Deep AUC、GAN），提出 **DP‑SGDA** 与改进噪声方差的 **DP‑Accelerated** 方法，实现 **梯度上界** 从 $\tilde{O}(d^{1/4}/\sqrt{n\epsilon})$ 改进至 $\tilde{O}(d^{1/3}/(n\epsilon)^{2/3})$，匹配最优 DP‑ERM 结果。实验覆盖 **AUC、GAN、TD‑learning**。 |
| **[28] Adaptive Machine Learning for Resource‑Constrained Environments** | 使用 **在线/持续学习** 预测 IoT 网关 CPU 利用率，对比 **Lag‑Llama** 等基线，证明 **集成/在线方法** 在资源受限环境下既准确又轻量。 |
| **[36] Streaming Federated Learning with Markovian Data** | 在 **Markov 数据流**（非 i.i.d.）情境下分析 **Minibatch SGD、Local SGD、Momentum‑Local SGD**，给出 **样本复杂度** 与 **通信复杂度** 辅助因子，证明与 i.i.d. 场景同阶，仅**常数项略大**。 |
| **[13] Distributionally Robust Federated Learning (DRFL)** | 将 **分布鲁棒优化** 融入联邦学习，用 **ADMM** 直接求解分布不确定性，实验显示在高度 **异构** 场景下显著超过传统 FL。 |
| **[58] Byzantine Resilient Federated Multi‑Task Representation Learning (BR‑MTRL)** | 采用 **几何中值 / Krum** 抗拜占庭聚合共享表征层，同时保留 **客户端专有输出层**，在 CIFAR‑10、FEMNIST 上展示抗攻击且迁移到新客户端。 |

#### 4. 大语言模型（LLM）对齐、个性化与训练效率  

| # | 论文 | 核心贡献 | 方法要点 | 任务/实验 |
|---|------|----------|----------|-----------|
| **[7] Latent Embedding Adaptation for Human Preference Alignment in Diffusion Planners** | 引入 **Preference Latent Embedding (PLE)**，在 **条件扩散模型** 上进行 **偏好逆向**（直接优化 PLE），取得比 **RLHF** 与 **LoRA** 更佳对齐效果。使用真实用户偏好数据评估。 |
| **[45] Trajectory Balance with Asynchrony (TBA)** | 将 **TB（离线 RL）** 与 **异步 off‑policy 采样** 结合，支持 **LLM 后训练**，在数学、偏好微调、红队任务上对比 **Online DPO、Dr‑GRPO** 实现 **4×+** 加速且保持高准确率。 |
| **[43] SimpleRL‑
