# 2023-10-30 · cs.LG · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑30 cs.LG 研究动态报告  
（共 90 篇论文，约 7 000 字）  

---

## Ⅰ. 本日热点概览  

| 热点方向 | 涉及篇数 | 关键技术/概念 | 研究趋势 |
|---|---|---|---|
| **差分隐私与安全学习** | 5（[1],[6],[58],[81],[45]） | DP‑SGD 梯度裁剪、DP 合成数据、DP 奖励估计、稀疏 DP‑LASSO、Protein‑LM 量化 | 将 **内存‑精度‑隐私三者权衡** 形式化为理论‐实验框架；大模型上 DP‑SGD 越来越可行；合成数据与后处理量化技术同步成熟。 |
| **联邦学习、隐私攻击与防御** | 7（[2],[4],[15],[37],[77],[23],[50]） | 联邦消除、梯度重建、区块链可信、原始‑对偶学习、剪枝隐私、标签级模型反演、输入‑重构不确定性 | 攻防竞争进入 **细粒度批量 / 参数改造** 阶段；**区块链+稀疏化** 成为提升可审计性的手段；从“防泄漏”向“隐私可证”转向。 |
| **公平性、因果与鲁棒** | 5（[18],[25],[52],[24],[34]） | CLEAM、因果公平度量、鲁棒对抗训练、风险感知 RL | **公平度量校正**（CLEAM）首次考虑分类器误差；因果图结构被系统化用于统一公平概念；鲁棒性与公平的交叉研究逐步形成。 |
| **图神经网络 (GNN) 理论、解释与表示** | 9（[9],[14],[20],[22],[71],[90],[41],[7],[53]） | 元数据‑驱动、随机游走‑简约复形、Diffusion‑解释器、时序 Motif、原型‑信息瓶、子图选择、物理‑算子、流‑式 DRO | 解释性从 **梯度重建** 向 **子图 / Motif / 原型** 多层次迁移；基于 **流、算子、状态空间** 的 GNN 正在与传统 PDE 求解深度融合。 |
| **大模型训练、内存/能效优化** | 5（[17],[45],[81],[63],[83]） | 计算图‑顺序与布局、后训练量化、稀疏 DP‑LASSO、DiffEnc、硬件‑能耗优化 | **算子级优化 + 低比特量化** 成为提升大模型可部署性的双引擎；从 **显存占用** 到 **能耗** 全链路监控。 |
| **强化学习新范式** | 7（[8],[19],[26],[27],[47],[68],[85]） | 目标‑导向 curriculum、回报‑条件监督学习、变分 curriculum、Diffusion‑plan 修正、Dormant‑ratio、连续‑时间模型、离线规划 | **从探索‑奖励到结构化 curriculum**；**diffusion 生成规划** 与 **连续时间建模** 解决了长期稀疏奖励的可解释性与安全性。 |
| **理论/算法突破** | 7（[32],[54],[24],[34],[62],[44],[57]） | Grokking‑lottery ticket、Prompt/Prefix 表达性、鲁棒过拟合、风险感知 RL、swap‑regret 归约、Feynman‑Kac 训练、噪声‑Rashomon | 对 **深度网络学习动力学** 与 **游戏‑理论 regret** 的解析正在深化；尤其是 **结构 / 参数稀疏** 与 **噪声** 对模型可解释性与可靠性的影响得到量化。 |
| **科学计算与物理驱动学习** | 6（[7],[41],[40],[53],[61],[86]） | Flow‑DRO、算子‑增强 PINN、Gauge‑equivariant 消息传递、Conv‑SSM、Auto‑regressive PDE、Riemannian Diffusion | **算子学习 + 物理约束** 成为高维 PDE 与几何流体模拟的主流；从 **欧氏** 向 **流形/对称空间** 跨越。 |
| **数据生成、聚类与工具** | 3（[29],[38],[45]） | MMM/MMMsynth、DataZoo、Protein‑LM 量化工具 | **统一的聚类‑生成流水线** 与 **标准化数据平台** 正在构建，促进跨领域复现。 |
| **行业/应用驱动** | 10+（[60],[80],[65],[66],[67],[70],[72],[84],[86],[89]） | 疫情预报、炎症性关节炎早筛、司机安全气候、金融营销、垃圾短信、旅游推荐、GPCR‑BERT、天文异常特征、QCD 采样、因果发现、子图 GNN） | AI 在 **医疗、金融、交通、化学、天文** 等领域的落地演示继续增加，尤其是 **多模态融合** 与 **因果/公平** 的业务需求推动新模型对应。 |

> **整体趋势**：2023‑10‑30 当天的论文显示，**隐私/公平/鲁棒** 成为跨模型共通的评估维度；**大模型训练的资源瓶颈** 正在通过 **算子排序、低比特量化、区块链审计** 等硬件/系统层面手段突破；**图神经网络** 与 **算子学习** 正在向 **可解释、可验证** 方向融合；**强化学习** 正从传统离线/在线转向 **结构化 curriculum、diffusion 规划** 与 **连续‑时间建模** 。

---

## Ⅱ. 差分隐私与安全学习

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 实验/数据 |
|---|---|---|---|---|
| **[1]** | **On the accuracy and efficiency of group‑wise clipping in differentially private optimization** | 系统化比较 **全层剪裁（all‑layer）** 与 **分组剪裁（group‑wise）** 的时间复杂度、记忆占用与精度；证明在 **大模型** 上两者收敛速度相同，且 **分组剪裁** 能显著降低显存，精度损失可忽略。 | 1）提出 **层级‑粒度剪裁（layer‑wise）** 与 **组‑粒度剪裁（group‑wise）** 的理论收敛分析；2）通过 **DP‑SGD** 在 Vision‑Transformer、GPT‑2‑XL 等大模型上验证。 | 在 ImageNet‑C、OpenWebText 等 10⁸ 参数模型上实现 **≤2%** 精度差、显存下降 **30%+**。 |
| **[6]** | **Assessment of Differentially Private Synthetic Data for Utility and Fairness in End‑to‑End ML Pipelines for Tabular Data** | 首次系统评估 **DP 合成数据** 在 **下游分类** 与 **公平性** 两个维度的表现，提出 **无需真实测试集** 的评估框架。 | 对比 **Marginal‑based (MWEM‑PGM)** 与 **GAN‑based (CTGAN, PATE‑GAN)** 两大类；使用 **Kolmogorov‑Smirnov**、**DP‑DP** 等指标；实验包括 **5 种公平度量**（Demographic Parity、Equalized Odds 等）。 | 在 **UCI、Credit、Adult** 等 8 套表格数据上，**MWEM‑PGM** 在 90%+ 的任务中实现 **与真实数据相当** 的 AUC，且公平度量误差 < 0.02。 |
| **[58]** | **Differentially Private Reward Estimation with Preference Feedback** | 为 **人类偏好反馈的奖励模型** 提供 **标签‑DP** 机制；在 **Bradley‑Terry‑Luce**（BTL）模型下给出 **上/下界**。 | 在 **局部 DP** 与 **中心 DP** 两种隐私模型下推导 **误差上界**：局部模型误差随 **e^ε−1** 逆比例；中心模型误差随 **1/(ε·n)**。 | 合成数据实验验证误差随 **ε**、**d**、**n** 的理论缩放；对比 **非 DP** 基线误差下降约 **30%–70%**。 |
| **[81]** | **Scaling Up Differentially Private LASSO Regularized Logistic Regression via Faster Frank‑Wolfe Iterations** | 将 **Frank‑Wolfe** 适配稀疏输入，实现 **DP‑LASSO** 的 **显著加速**（最高 2,200 ×），同时保持强隐私保证。 | 通过 **稀疏感知的梯度投影** 与 **加速的线搜索** 降低迭代复杂度；理论上 **O(N·S + T·√D·log D + T·S²)**。 | 在 **KDD‑Cup、Census** 等超大稀疏表格数据上验证，ε=1 时 AUC 与非 DP 基线相差 < 1%。 |
| **[45]** | **Exploring Post‑Training Quantization of Protein Language Models** | 首次对 **ProteinLM（ESMFold, ESM‑2）** 进行 **全权重量 & 激活量化**；提出 **分段线性量化** 解决 **LayerNorm 前激活非对称** 的难题。 | - 发现 **8‑bit均匀量化** 在 **ESMFold** 上导致 TM‑Score 大幅下降；- 用 **Piecewise‑Linear** 近似非对称分布；- 在 **Contact‑prediction** 与 **结构预测** 两任务上均保持 **<1%** 精度损失。 | 在 **CASP14、AlphaFold DB** 结构预测基准上，量化后模型推理速度提升 **3‑4×**，显存降至原来的 **30%**。 |

**趋势
