# 2025-12-03 · cs.LG · Part 1/1

> 论文数：94 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑03  cs.LG（机器学习）日度研究动态报告**  

> 本报告基于 arXiv 当日全部 94 篇 cs.LG 论文的标题与摘要，严格遵循原文信息，未进行任何捏造或推断。为帮助非专业读者理解，我们在每篇工作后添加了简要的科普解释，并在同一研究方向下先给出共性概括，再分别指出各篇的独特贡献与亮点。整体结构分为四大块：**热点方向、代表性工作、新颖方法、值得关注的趋势**。

---

## 一、热点方向概览

| 序号 | 方向 | 涉及篇数（≈） | 研究动机简述 |
|------|------|---------------|--------------|
| 1 | **大模型推理效率与压缩** | 7 | 随着 LLM 参数量突破千亿，显存与计算成本成为部署瓶颈。论文聚焦 KV‑cache 选择性保留、后训练量化+低秩、无数据剪枝、激活调度等多维度手段。 |
| 2 | **联邦学习（FL）与分布式模型融合** | 6 | 隐私与数据孤岛背景下，如何在单轮或少轮通信中实现非线性模型训练、异构客户端的自适应聚合以及模型合并成为焦点。 |
| 3 | **离线评估与因果推断** | 5 | 包括广告拍卖的 Off‑Policy Evaluation、因果方向识别、因果发现加速、以及对离线 RL 的安全评估。 |
| 4 | **安全、隐私与可撤销学习** | 6 | Diffusion 模型的逆向撤销攻击、对抗性水印、训练‑免费策略违规检测、以及模型权重剪枝的安全影响。 |
| 5 | **多模态与跨域生成** | 5 | 多模态入侵检测、金融情感的多模态交叉注意、视觉‑语言气象预报、以及大型模型用于城市交通姿态解码。 |
| 6 | **解释性、可解释推理与神经符号融合** | 5 | Modal Logical Neural Networks、Grok‑learned 失忆、以及对自回归模型的内部激活进行“漂白”。 |
| 7 | **医学/生物/健康建模** | 6 | 疾病亚型与分期推断（SuStaIn、BEBMS）、联合进展模型（JPM）、可穿戴糖尿病筛查、以及医学报告生成的因果推理。 |
| 8 | **物理驱动的机器学习与科学计算** | 5 | ATHENA 自动实验平台、基于物理约束的触觉成像、量子‑经典 PINN、以及基于哈密顿学习的城市交通结构识别。 |
| 9 | **基础模型表征收敛** | 3 | 通过跨模态基准检验不同科学 Foundation Model 是否学习到统一的物质表征。 |
|10 | **RL 后训练与决策聚焦** | 5 | DVPO、Guided Flow Policy、DDRL、混合奖励的 RL、以及针对 OneMax 的 DAC 研究。 |
|11 | **高效图/超维表示** | 3 | VS‑Graph（Hyperdimensional Computing + 图分类）、HDC 在制造业能耗、以及基于 HDC 的快速模型融合（CoGraM）。 |
|12 | **评估规范化** | 1 | Eval Factsheets 为 AI 评估过程提供结构化文档框架。 |

> **总体趋势**：从“单纯提升性能”向“可解释、可监管、可压缩”转变；跨模态、跨学科的融合研究激增；对 **单轮、低通信成本** 的 Federated Learning 以及 **离线评估**（OPE、DP‑audit）需求显著提升。

---

## 二、代表性工作细分

### 1. 大模型推理效率与压缩

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **TRIM‑KV**（Cache What Lasts） | 引入 **Retention Gate** 学习每个 token 的重要性，并在 KV‑cache 超限时动态剔除低价值 token | 轻量化门控 + 蒸馏 + 容量损失，仅微调门控，几乎不增加推理开销 | 在 GSM8K、LongBenchV2、LongMemEval 等长上下文基准上显著优于传统启发式淘汰，低显存下甚至超越完整 cache 方案 |
| **UniQL**（Unified Quantization & Low‑rank Compression） | 同时支持 **量化** 与 **低秩**（SVD）压缩，并提供 **可配置的剪枝率**（最高 35%） | 结构化权重排序 20×加速、量化感知 SVD、融合 RoPE  kernel | 在 Llama‑3、Qwen2.5、Mamba2、Nemotron‑H 等模型上实现 4‑5.7×显存压缩、2.7‑3.4×吞吐提升，误差 ≤5% |
| **Data‑Free Pruning of Self‑Attention Layers** | 提出 **Gate‑Norm** 只看 Query‑Key 关联度，无需任何校准数据或微调，秒级完成全模型剪枝 | 完全重量级（weight‑only）评价，适用于 40‑层、13B LLaMA 系列 | 剪除 8‑16 层注意力后，零样本任务准确率下降 <2%，推理速度提升最高 1.30× |
| **Dynamic Scaled Activation Steering (DSAS)** | 将 **何时** 干预与 **如何** 干预解耦，基于 token‑级置信度动态调节已有 steering 方法的强度 | 兼容所有现有 steering（如 toxicity reduction），几乎无额外算力 | 在文本‑图像 diffusion 上提升毒性抑制/实用性 Pareto 前沿 |
| **Training‑Free Policy Violation Detection** | 使用 **Activation‑Space Whitening** 将模型激活标准化，以欧氏范数衡量政策违背，免去任何微调 | 只需政策文本 + 少量示例，成本极低 | 在多个 LLM 与企业政策基准上达 86% F1，优于 fine‑tuned 基线 9%+ |

**科普说明**：大模型在生成长文本时需要保存先前每个 token 的 “键‑值对”（KV‑cache），这会随文本增长呈二次增长。TRIM‑KV 类似于“读后即忘”，而 UniQL 则是把模型内部的数字“压缩”和“重新排队”。Gate‑Norm 像是检查哪根电线真的在工作，直接拔掉不需要的那根，省去全模型的跑一次。

---

### 2. 联邦学习 & 分布式模型融合

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **SAFLe**（Single‑Round Scalable Analytic FL） | 打破 **单轮** 与 **非线性表达** 的二难局面，构造 **Bucketed Feature Head + 稀疏分组嵌入**，数学证明等价于高维线性回归 | 使得 **Analytic FL**（AFL）可直接求解非线性模型，保持单轮聚合不变 | 在视觉任务上超越传统 AFL 与多轮 DeepAFL，准确率显著提升 |
| **Adaptive Aggregation with Two Gains (A2G)** | 为 **量子‑联邦学习**（QFL）设计双增益聚合：几何增益 + QoS 增益，捕捉量子纠错、传输延迟等异质性 | 将经典聚合的欧氏假设替换为几何‑QoS 双层调节 | 在模拟异构量子网络的实验中显著缓解模型退化 |
| **VesselEdge** | 结合 **M3fed** 联邦学习与 **BWC‑DR‑A** 轨迹压缩，实现海事 AIS 覆盖的实时异常检测 | 将船只当作移动感知节点，低带宽压缩优先传输异常 | 在历史 AIS 数据上提升覆盖率，验证概念可行 |
| **CoGraM**（Context‑sensitive Granular Merging） | 多阶段、损失驱动的 **粒度对齐**（层‑神经元‑权重）合并方法，加入 **回滚机制** 防止有害更新 | 在梯度层面细粒度对齐，克服 Fisher 合并的精度损失 | 对多客户端模型融合实现显著精度提升 |
| **SHRP**（Specialized Head Routing & Pruning） | 通过 **Expert Attention** 将每个注意力头视为独立专家，使用 **Top‑1 使用率** 进行动态路由与最终裁剪 | 在 BERT/BERT‑base 上 48% 参数削减仍保 93% 原始准确率，极端 11/12 层裁剪仍 84% | 实际部署在大规模 web 服务中验证吞吐 4.2×提升 |
| **Federated Learning and Trajectory Compression for Enhanced AIS Coverage**（同 VesselEdge） | 同上，强调 **低带宽压缩** 与 **联邦学习** 的结合 | - | - |

**科普说明**：联邦学习本质上是让多个设备在不共享原始数据的前提下合作训练模型。传统方法需要多轮通信，每轮都要发送全模型梯度或参数。SAFLe 通过数学等价把这一步压缩为一次“算术”操作，省去来回的通讯。A2G 则把量子通信中的噪声、延迟转化为聚合时的两个“增益”，让模型不因不均衡的设备质量而崩溃。

---

### ️⃣ 3. 离线评估、因果推断与政策评估

| 论文 | 关键问题 | 创新点 | 结果 |
|------|----------|-------|------|
| **Breaking Determinism: Stochastic Modeling for Reliable OPE in Ad Auctions** | 广告拍卖是 **确定性**（最高出价者必胜），导致传统 OPE（Inverse Propensity Scoring）失效 | 用 **Bid Landscape Model** 近似 **Propensity Score**，把 deterministic 拍卖转化为可估计的概率模型 | 在 AuctionNet 基准与真实平台两周 A/B 测试中，实现 92% Mean Directional Accuracy，显著优于参数化基线 |
| **Guided Flow Policy (GFP)** | 离线 RL 中行为正则化会把低价值动作也模仿，导致次优策略 | 引入 **多步 Flow‑Matching** + **蒸馏式高价值 Actor**，只克隆高价值转移 | 144 项基准任务上实现 SOTA，尤其在子最优数据集上提升明显 |
| **Gaussian Event‑Based Model for Disease Subtype and Stage Inference**（BEBMS） | SuStaIn 对模型失配鲁棒性不足 | **贝叶斯** 版的事件‑基模型，使用 **容量损失** 与 **后验采样** 提升对模型 miss‑spec 的抵抗 | 在合成实验及真实阿尔茨海默病数据上优于 SuStaIn，分期/亚型准确率提升 |
| **Domain Feature Collapse** | 单域训练导致 **I(x_d;z)=0**，使 OOD 检测失效 | 信息论证明 & Fano 不等式解释现象，提出 **Domain Filtering** 通过预训练特征保留 domain 信息 | 在 Domain Bench 上恢复 OOD 检测性能，验证理论有效 |
| **Eval Factsheets** | 评估缺乏系统化文档，导致复现困难 | 提出 5 维度（Context, Scope, Structure, Method, Alignment）结构化问卷 | 在多个基准上演示可捕获多样评估信息，推动评估透明化 |

**科普说明**：离线评估（Off‑Policy Evaluation）就像在不实际投放广告的情况下，利用历史数据预测新策略的收益。因为拍卖本身是“抢先出价”，原来没有“被选中”的广告几乎没有曝光概率，导致传统估计根本没有信号。本文通过对出价分布建模，间接得到每个广告被展示的概率，从而可以使用已验证的统计估计方法。

---

### 4. 安全、隐私与可撤销学习（Unlearning）

| 论文 | 目标 | 方法 | 安全性评估 |
|------|------|------|-----------|
| **Towards Ir
