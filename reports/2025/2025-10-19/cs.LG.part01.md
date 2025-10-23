# 2025-10-19 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑19 cs.LG 每日研究动态报告  
（共 55 篇论文）

---

## 一、全局热点概览  

| 方向 | 关键技术/概念 | 代表性论文（编号） |
|------|---------------|-------------------|
| **1️⃣ 高效大模型训练与推理** | Mixed‑Precision 量化、KV‑Cache 削减、梯度正交化、长上下文注意力、自动化优化器生成、GPU 调度公平性、模型蒸馏检测 | 14、16、33、40、49、50、51、43、37、44 |
| **2️⃣ 安全与隐私** | 差分隐私噪声 SGD、DP 线性回归 + 合成数据、Secure FL + Straggler 缓解、垂直联邦学习通信压缩、分层联邦忘记 | 4、38、5、52、48 |
| **3️⃣ 多模态/图结构学习** | Graph‑Text 编码、原子级 3D 分子图、SE(3)‑Equivariant 网络、结构化图注意力、跨模态原型空间、图‑Transformer 解码 | 13、22、27、26、41、24、31 |
| **4️⃣ 主动学习、数据选择与可解释性** | 无信息先验的主动目标发现、Sharpness‑Aware Minimization (SAM) 用于 Open‑Set Active Learning、计算预算感知数据选择、Utility‑Diversity 在线批选、后置校准的实例级不确定性 | 2、11、15、25、54 |
| **5️⃣ 时序预测与科学机器学习** | RNN 与 Transformer 在临床流式数据的对比、Resolution‑Aware 检索增强零样本预测、Probabilistic KAN、TR‑PINN 边界正则化、Linear Attention Neural Operator、基于 LSTM 的 EV/电价/智能电网预测 | 3、6、34、20、19、8、28、30 |
| **6️⃣ 隐私‑安全+因果 / 强化学习** | 因果效应状态可辨识、因果 Bandit 不需图学习、好奇心驱动 RL 解符号方程、DICA 几何可辨识 | 7、17、45、47 |
| **7️⃣ 物理‑化学/工程模拟** | 蛋白质‑蛋白质界面评估、分子图自编码、 CFD 数据集、QoS 衰减生成模型、PDE 求解器、风速下采样不确定性 | 1、13、23、46、19、36 |
| **8️⃣ 大语言模型（LLM）新范式** | LLM‑驱动的优化求解、LLM 错误细粒度评估、LLM 迁移学习的多任务零样本、LLM‑MoE 结构检测、LLM‑忘记的后门、LLM‑微调的批次采样 | 32、35、26、50、37、44、25 |

> **总体趋势**  
> - **“算力‑效能‑可解释”** 并行成为主旋律：从混合精度到 KV‑Cache 再到二阶 Hessian 分析，研究者在保持模型性能的同时持续压缩算力与内存。  
> - **多模态与图结构的深度融合**：原子级 3D 信息、文本描述、结构化知识图谱（SNOMED‑CT）等多源信息被统一到同一表征空间，以提升化学、医学等高价值任务的鲁棒性。  
> - **主动与预算感知的数据利用**：在数据稀缺或采样成本高昂的场景（稀有物种、医学影像、遥感），研究强调“在有限预算下如何选对数据”，并提供理论可证明的单调改进机制。  
> - **科学机器学习的“物理感知”**：通过保留 PDE/物理边界空间（TR‑PINN）或引入线性注意力的神经算子，模型的数值稳定性和可解释性得到显著提升。  
> - **LLM 生态的安全、可审计、可控**：从隐私保护的联合学习、知识蒸馏痕迹检测，到后门‑忘记的安全审计，LLM 的全栈治理日益受到关注。  

---

## 二、代表性工作细分

### 1️⃣ 高效大模型训练与推理  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 主要实验/数据 | 结果概览 |
|------|----------|----------|----------|----------------|----------|
| **14** | **Mixed‑Precision Quantization for Language Models: Techniques and Prospects** | 首次系统性综述 **MXPLM**，比较 **权重 / 激活 / KV‑Cache** 三维混合位宽配置，给出硬件‑感知的设计原则。 | 统一框架、统一评估指标（困惑度、Zero‑Shot 任务），对比 INT8/INT4、FP16 等。 | 多种主流 LLM（GPT‑Neo、Llama、OPT）| 表明混合精度在保持 perplexity < 0.5% 下降的同时，可将显存占用降低 35%‑60%。 |
| **16** | **Improving Model Representation and Reducing KV Cache via Skip Connections with First Value Heads** | 提出 **SkipV1Former**：从第一层 Value head 直接跳连至深层，**KV‑Cache** 约减 50%，并提升 0.3‑0.5 ppl。 | 只保留 ½ Value head——其余 ½ 使用原始投影；理论上恢复被压缩的信息。 | 各规模 Transformer（1B‑6B）在 WikiText‑103、PTB| **Perplexity** 优于标准 Multi‑Head Attention 与 Group‑Query Attention，且 KV‑Cache 下降近 25%。 |
| **33** | **Closing the Curvature Gap: Full Transformer Hessians and Their Implications for Scaling Laws** | 完整推导 **Transformer**（Self‑Attention + LayerNorm + Feed‑Forward）二阶 Hessian，填补理论空白。 | 采用矩阵微分与 Kronecker 结构，给出 **Curvature Propagation** 公式；进一步基于 Taylor 展开解释 **Scaling Laws**。 | 通过实验验证在 125M‑2.7B 参数模型上，二阶信息可预测训练收敛速度。 | 为**学习率调度、正则化**提供理论依据，开启二阶优化在大模型的可能性。 |
| **40** | **MuonBP: Faster Muon via Block‑Periodic Orthogonalization** | 将 **Gradient Orthogonalization** 细粒度分块，实现 **8%** 训练吞吐提升（8B、8‑way 并行），兼顾收敛性。 | 两套步长：块内 Orthogonalization 步长 & 完全 Orthogonalization 步长；理论收敛保证。 | 对比 Adam、AdamW、原 Muon 在机器翻译 (WMT) 与语言建模 (C4) 上。 | 在保持或略提升 BLEU / PPL 的同时，显著降低通信开销。 |
| **49** | **Long‑Context Attention Benchmark** | 第一次统一 **Kernel‑level**（稀疏/线性/FFT） 与 **Context‑Parallel**（模型并行、流水线） 两大类长序列加速方法的 **评测基准**。 | 设计 **attention mask** 维度 (causal / block‑sparse / global) 与 **序列长度 2K‑256K** 多尺度实验；提供 96‑GPU 规模基准套件。 | 包括 **GPT‑NeoX、Longformer、FlashAttention、Retro‑LM** 等。 | 结果显示：在 128K 长度下 **FlashAttention‑2**+**ZeRO‑3** 组合的效率最高，而分布式 **Context Parallel** 对 256K 仍有显著加速空间。 |
| **50** | **L‑MoE: End‑to‑End Training of a Lightweight Mixture of Low‑Rank Adaptation Experts** | 将 **LoRA** 与 **Mixture‑of‑Experts** 融合，使用 **低秩适配器** 作为专家，显著降低微调参数。 | 轻量 gating 网络直接在 **token‑level** 上生成权重；端到端可微分，训练时无需冻结主干。 | 对比 LLaMA‑7B、OPT‑6.7B 在 **Alpaca、Evol-Instruct** 微调任务。 | 参数增幅仅 1.2%（相较于全模型微调），且在 **Win‑Rate** 上提升 2‑4%。 |
| **51** | **Automated Algorithm Design for Auto‑Tuning Optimizers** | 利用 **LLM** 自动生成针对特定 **auto‑tuning** 任务的优化算法（搜索策略、采样分布），并迭代改进。 | Prompt‑to‑code + 自动回归评估 → **生成式优化器**；在 4 项真实硬件任务上超越 **OpenTuner** 与 **Nevergrad**。 | 平均提升 **30.7%**（使用搜索空间信息）和 **14.6%**（仅模型提示） | 说明 LLM 能够在元学习层面“写优化器”，打开 **AI‑for‑AI** 的新局面。 |
| **43** | **Justitia: Fair and Efficient Scheduling of Task‑parallel LLM Agents** | 提出 **Memory‑Centric** 成本模型与 **Virtual‑Time Fair Queuing**，在 **vLLM** 上实现 **公平且 23% 平均延迟下降**。 | 通过轻量模型预测每个任务的显存/算力占用；排队时使用**选择性宠爱**（Selective Pampering）策略。 | 多种 LLM Agent 工作流（Chain‑of‑Thought、Tool‑Use） | 在 GPU 共享环境下，保持 **99%** 的吞吐，同时显著降低最坏延迟。 |

> **趋势解读**  
> - **混合精度 + 结构裁剪** 正成为部署大模型的两大“杠杆”。从 **量化位宽** 到 **KV‑Cache 削减** 再到 **二阶曲率** 理论指导的学习率调度，研究逐步形成完整的“效率‑安全‑可解释”闭环。  
> - **自动化设计**（LLM 生成优化器、自动调度）展示了 **AI‑for‑Systems** 的潜在商业价值，尤其在高性能计算 (HPC) 与云服务的资源分配场景。  

---

### 2️⃣ 隐私保护与安全联邦学习  

| 编号 | 标题 | 关键创新 | 适用场景 | 实验/数据 | 主要结论 |
|------|------|----------|----------|-----------|----------|
| **4** | **High‑Dimensional Privacy‑Utility Dynamics of Noisy SGD on Least Squares** | 利用 **扩散过程** 精确连续时间分析噪声 SGD 在 **高维 $\ell_2$ 正则化最小二乘** 下的 **风险‑隐私轨迹**；提出 **不依赖梯度裁剪** 的算法。 | 大规模线性回归、联邦学习中的隐私预算分配 | 合成高维数据 + 实际 **Census** 回归 | 给出 **闭式解**，证明在 $(\epsilon,\delta)$‑DP 条件下，**统计风险** 与 **维度比例** 成正比。 |
| **38** | **Differentially Private Linear Regression and Synthetic Data Generation with Statistical Guarantees** | **高斯 DP** 机制下的 **偏差校正估计器** + **置信区间**，并提供 **DP 合成数据** 生成流程，使下游回归与原始 DP 回归等价。 | 社会科学中小规模连续特征数据（<10k） | 真实经济学数据集（UCI、MIMIC‑III） | 在同等 $\epsilon$ 下，MAE 提升 **12%**，置信区间覆盖率达到 **95%**，合成数据在后续机器学习任务中保持 **90%** 的原始性能。 |
| **5** | **CLIP: Client‑Side Invariant Pruning for Mitigating Stragglers in Secure Federated Learning** | 第一次在 **Secure Aggregation** 场景下引入 **Invariant Neuron Pruning** + **Network‑aware** 剪枝，显著降低 **Straggler** 带来的训练阻塞。 | 异构移动/IoT 端安全 FL（CIFAR‑10、Sh
