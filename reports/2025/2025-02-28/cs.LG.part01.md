# 2025-02-28 · cs.LG · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑28  cs.LG（机器学习）每日研究动态报告**  

> **报告撰写原则**  
> - 完全基于论文摘要，未经原文不自行推断。  
> - 专有名词、模型、数据集、方法名称均保留原英文写法。  
> - 结构化展示：热点方向 → 代表性工作 → 关键创新 → 关注趋势 → 逐篇核心贡献（包括任务、方法要点、实验对象/数据集、主要实验结论）。  

---

## Ⅰ. 热点方向概览（本日 78 篇论文的主要研究脉络）

| 方向 | 涉及篇数 | 关键技术/概念 |
|------|----------|--------------|
| **大语言模型（LLM）与基础模型** | 12 | LLM 生成/推理 → 软最大温度 scaling、稀疏预填充（FlexPrefill）、对抗训练、激活稀疏 steering、数字玩家（Digital Player）、LLM‑驱动 DevOps（LADs）、多模态 fMRI 预测（FMM\_{TC}）、LLM‑辅助图提示（LLM‑HetGDT） |
| **联邦学习 & 隐私保护** | 5 | 异构子模型压缩（FedConv）、可逆联邦忘记（FUSED）、量子联邦对抗学习（QFAL）、梯度稀疏/低内存 CTTA（FoCTTA） |
| **自监督 / 对比学习** | 5 | 全局假负发现（GloFND）、子图对比学习（FOSSIL）、自监督 ECG（CuPID、PLITA）、自监督时间序列（TimesBERT） |
| **图神经网络与结构化学习** | 4 | 融合 Gromov‑Wasserstein 子图对比（FOSSIL）、基于图的异常检测（UDA‑AD），神经符号 Galois 群分类，图对比学习的可解释性 |
| **强化学习、Curriculum & 多目标** | 7 | 课程式直接策略引导（Truck dispatching）、奖励维度压缩（Reward Dim‑Reduction）、多反馈 reward 学习、Markov‑Violation 检测、自动课程设计（Relative‑Entropy Curriculum） |
| **生成模型 / 数据合成** | 9 | 电子健康记录合成（HiSGT）、稀有事件流式正则化流（CalNF）、高保真肺结节模拟（SYN‑LUNGS）、表格 GAN（Selectivity‑GAN）、RNA 设计（BAnG） |
| **模型压缩、稀疏/轻量化** | 6 | UltraSTF 超紧凑时空预测、MXFP4 低精度训练（TetraJet）、CoSMoEs 紧凑 MoE、PaCA 部分连接微调、Sparse‑Attention 预填充（FlexPrefill）、低内存 CTTA（FoCTTA） |
| **优化器、训练技术 & 可靠性** | 8 | 信息论视角优化器（Entropy‑Gap）、梯度不平衡的 DPO（Balanced‑DPO）、Armijo‑Line‑Search 加速 GD、MXFP4 振荡抑制（Q‑EMA、Q‑Ramping）、Fast‑LS‑l0 稀疏对抗训练、梯度下降实现多步 GD（CoT‑Transformer） |
| **可解释性 & 机制解释** | 4 | 机制可解释性唯一性（Identifiable MI）、激活稀疏 steering（SAS）、模型去偏最小可解释更新（COMMOD） |
| **跨学科应用（健康、硬件、能源、金融等）** | 13 | 硬件断言生成（AssertionLLM）、IMU 手写识别、ECG 运动解码（ALVI）、电网仿真加速（GP surrogate）、能源建筑预测（S4ConvD）、药物轨迹检测（LLM‑HetGDT）等 |

> **总体趋势**  
> 1️⃣ **LLM 生态快速扩展**：从基础模型的训练技巧（温度 scaling、稀疏注意）到面向特定行业的垂直应用（硬件断言、DevOps、fMRI、药物追踪），显示 LLM 已从“通用语言”向“可定制、可嵌入”方向迁移。  
> 2️⃣ **低资源、边缘与隐私**：FedConv、FoCTTA、CoSMoEs、PaCA 等工作聚焦“模型压缩+异构计算”，表明在边缘设备、IoT 场景中，**计算/内存友好**方案仍是热点。  
> 3️⃣ **自监督与对比学习的结构化提升**：GloFND、CuPID、PLITA、TimesBERT 等通过加入 **层次、语义、频率** 信息，显著提升在医学、传感器、时间序列领域的表征质量。  
> 4️⃣ **可靠性与安全性**：温度 scaling 对抗鲁棒性、Fast‑LS‑l0 对稀疏攻击、FUSED 可逆联邦忘记、QFAL 量子对抗训练等，表明 **模型安全、可逆性** 正成为实验评估的标配。  
> 5️⃣ **可解释性与因果思维**：从机制可解释性唯一性到因果平衡公平、去偏最小化更新，**因果和可解释模型** 正在被系统化为评估指标。  

---

## Ⅱ. 代表性工作与细分创新

下面按 **热点方向** 逐一展开，先概述该方向的共同点，再列出每篇论文的独特贡献与实验亮点。

### 1️⃣ 大语言模型（LLM）与基础模型

| 共同点 | 多数工作致力于 **提升 LLM 在特定场景的性能或效率**，包括：① 调整 softmax 温度提高鲁棒性；② 通过稀疏注意降低长序列推理成本；③ 将 LLM 融入 DevOps、硬件验证、游戏代理等垂直任务。 |
|---|---|

| # | 论文 | 关键创新 | 任务/场景 | 实验/结论 |
|---|------|----------|-----------|------------|
| 2 | **Exploring the Impact of Temperature Scaling in Softmax for Classification and Adversarial Robustness** | 系统性理论+实证分析温度 scaling 对分类、对抗鲁棒性的正向影响；首次发现 **高温度提升对常见噪声、自然扰动以及非目标 PGD 攻击的稳健性**。 | 图像分类（CNN、Transformer）+ 对抗训练 | 中等温度提升整体准确率；在对抗训练中，高温度比默认温度更易获得更强防御。 |
| 13 | **FlexPrefill: A Context‑Aware Sparse Attention Mechanism for Efficient Long‑Sequence Inference** | **查询感知稀疏模式**（JS 散度驱动）+ **累计注意力索引选择**，实现每个 head 动态稀疏度。 | 大语言模型长序列推理（提示填充） | 在多种基准上比固定稀疏或全注意力提升 30%+ 速度，且保持或略升精度。 |
| 14 | **Digital Player: Evaluating Large Language Models based Human‑like Agent in Games** | 构建 **Unciv**（开源文明类策略游戏）作为 LLM 代理评测平台，聚焦 **数值推理、长期规划、社交交互**。 | 游戏 AI（策略、外交、欺骗） | 通过实验展示 LLM 在长时序和多人协商中的弱点，为后续 LLM‑Agent 评价提供基准。 |
| 15 | **LADs: Leveraging LLMs for AI‑Driven DevOps** | 引入 **检索增强生成、Few‑Shot、Chain‑of‑Thought、反馈式 Prompt 链** 产生云配置；通过 **日志示例** 实现自动纠错。 | 自动化云部署、配置优化 | 实验表明在性能/成本/可扩展性三维权衡上，LADs 能显著降低人工成本并提升可靠性。 |
| 4 | **Are LLMs Ready for Practical Adoption for Assertion Generation?** | **AssertionBench** 量化商业 LLM 生成硬件断言的语法/语义错误率；提出 **AssertionLLM** 专门微调模型。 | 硬件设计验证断言生成 | 商业 LLM 产生大量错误；AssertionLLM 在语义/语法正确率上显著领先（提升约 2‑3 倍）。 |
| 62 | **Steering Large Language Model Activations in Sparse Spaces** | 利用 **稀疏自编码器（SAE）** 与对比 prompts 定义 **Sparse Activation Steering (SAS)** 向量，实现细粒度行为调制。 | LLM 行为微调（Gemma 2） | SAS 能在不破坏原始能力的前提下实现特定行为的增强/抑制，稀疏度提升后解释性更好。 |
| 65 | **Foundation‑Model‑Boosted Multimodal Learning for fMRI‑based Neuropathic Pain Drug Response Prediction** | 融合 **时间序列 + 功能连接** 两种 rs‑fMRI 表征 + 引入 **fMRI 基础模型**（外部大规模数据）进行跨数据集迁移。 | 疼痛药物响应预测（小样本） | 在内部和公开数据集上均超越单模态、无基础模型的基线，表现出 10%‑30% 以上提升。 |
| 72 | **LLM‑Empowered Class Imbalanced Graph Prompt Learning for Online Drug Trafficking Detection** | 采用 LLM 生成 **少数类合成用户节点**，配合 **异构图神经网络** 与 **软 Prompt 微调**。 | 社交平台毒品交易检测（不平衡图） | 在新建的 Twitter‑HetDrug 数据集上提升召回率 12% 以上，证明 LLM 在图结构增广中的价值。 |
| 73 | **Identifying Sensitive Weights via Post‑quantization Integral** | 提出 **PQI** 量化敏感度度量，克服梯度/ Hessian 近似的数量级误差；在此基础上构建 **ReQuant** 框架。 | LLM 量化（Llama 3.2‑1B） | 实验显示 perplexity 降低 2.66，显著优于传统量化方法。 |
| 77 | **Emergent Abilities in Large Language Models: A Survey** | 系统化 **“Emergent”** 现象的定义、出现条件（规模、任务复杂度、prompt）以及安全风险评估。 | 全面综述 | 归纳出现机制、测评框架，为后续理论解释提供指引。 |
| 78 | **EXALT: EXplainable ALgorithmic Tools for Optimization Problems** | 从 **优化算法** 本身出发提供 **可解释输出**（备选方案、鲁棒解、决策树），并兼容 **专家知识**。 | 传统优化（指派问题） | 演示了通过解释层提升算法透明度的可行路径。 |

**趋势点评**  
- **温度 scaling** 已被证实可兼顾 **性能提升与对抗鲁棒**，今后可能成为模型训练的默认超参数。  
- **稀疏注意** 与 **激活稀疏 steering** 为 LLM 长序列推理、可解释调控提供了高效手段，预计在 **边缘 LLM 部署** 中发挥更大价值。  
- **LLM 与外部数据/工具的深度融合**（检索增强、Prompt 生成、图结构增广）正成为提升特定任务表现的主流思路。  

---

### 2️⃣ 联邦学习与隐私保护

| 共同点 | 关注 **异构客户端资源差异**、**可逆忘记** 与 **量子噪声**，并强调 **压缩/解压在服务器端透明化**，以降低通信与计算开销。 |
|---|---|

| # | 论文 | 创新点 | 场景 | 关键实验 |
|---|------|--------|------|----------|
| 6 | **FedConv: A Learning‑on‑Model Paradigm for Heterogeneous Federated Clients** | **卷积压缩** 直接在服务器端训练子模型；采用 **转置卷积膨胀** 在聚合时恢复统一大小；子模型能够在资源受限端直接训练。 | 边缘设备（手机、可穿戴）联邦学习 | 在 6 大数据集上模型精度提升 >35%，计算/通信分别下降 33% / 25%。 |
| 9 | **Unlearning through Knowledge Overwriting: Reversible Federated Unlearning via Selective Sparse Adapter** | 引入 **稀疏适配器** 记录被删除知识，支持 **可逆** 联邦忘记；通过 **层敏感度分析** 只在关键层部署适配器。 | 隐私合规的联邦模型忘记 | 在 3 个数据集上忘记成本与重新训练相当，且保持相似精度。 |
| 8 | **FoCTTA: Low‑Memory Continual Test‑Time Adaptation with Focus** | 只对 **少数 drift‑sensitive 表征层** 进行适配，省去 BN 大批量需求；显著降低显存（≈3×）同时提升 CTTA 准确率。 | IoT 端在线适配 | CIFAR‑C / ImageNet‑C 上相较于 SOTA 提升 4.5%‑14.8%。 |
| 44 | **QFAL: Quantum Federated Adversarial Learning** | 首次在
