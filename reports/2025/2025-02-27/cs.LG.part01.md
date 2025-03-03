# 2025-02-27 · cs.LG · Part 1/1

> 论文数：109 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑27 cs.LG 日度研究动态报告**  
（共 109 篇论文，覆盖 缺失数据、表示学习、LLM 控制、图神经网络、强化学习、因果推断、时序/多模态预测、系统/硬件加速、可解释性、隐私安全等前沿方向）

---

## 一、热点概览

| 热点方向 | 关键技术/方法 | 代表性论文（编号） |
|----------|----------------|--------------------|
| **1️⃣ 鲁棒性与安全** | 鲁棒强化学习基准、分布外检测、对抗防御、隐私防泄漏 | 5 Robust‑Gymnasium、16 HALO、8 DA‑GNN、11 Tokens‑for‑MI, 44 SeisMoLLM（跨域鲁棒）、56 FlexiDiT（算力安全）、62 SDM 验证、84 Web‑AI 安全分析、77 Weight‑Space 对抗 | 
| **2️⃣ 大模型训练与系统** | 数据混合层 Mixtera、分层异构训练 AutoHete、低位宽训练 MXFP4、随机舍入 Stochastic Rounding、低秩压缩 LiteASR、分布式并行 TianJi、边缘微调 MobiLLM、Prompt‑tuning Fed‑Prompt、FedTextGrad、SkipPipe、WaveGAS | 20 Mixtera、104 AutoHete、100 MXFP4、96 Stochastic Rounding、99 LiteASR、64 TianJi、87 MobiLLM、15 Probabilistic Federated Prompt‑Tuning、40 FedTextGrad、29 SkipPipe、42 WaveGAS |
| **3️⃣ 多模态/图‑时序学习** | 动态文本属性图 DyTAG、跨模态对齐 MoMent、消息不变‑Mini‑Batch TOP、图稀疏 GSNet、MoE‑增强 GNN/Transformer、Temporal‑Shift‑Invariant 变换、混合检索 MoR、结构‑文本检索、动态图‑MV‑因果、图‑Instance‑Selection GAIS | 4 MoMent、10 TOP、24 GSNet、63 MoE‑Activity‑Detect、31 Shift‑Invariant (Diffeomorphism)、78 MoR、73 GAIS、54 Multi‑View Causal Discovery、59 Contrastive‑Alignment‑OT、41 FIA‑Net、57 DL‑TOPSIS Down‑scaling |
| **4️⃣ 因果与表示工程** | LLM Representation Engineering, Causal Effect Estimation on Networks, Multi‑View Causal Discovery, 因果表示学习检验, 结构化因果推断 | 3 RepE Survey、12 Causal‑Effect Network, 54 Multi‑View Causal Discovery、52 CRL Sanity‑Check、45 Market‑Inducing Classifiers、46 CARAML（可持续 AI） |
| **5️⃣ 自动化模型设计** | 零‑Shot NAS 排序变异、强化学习逆优化、离线 RL、约束‑生成模型、自动化因果/实验设计、AutoML 元学习、Open‑World Continual Learning、增量学习‑重复、Class‑Incremental Order‑Robust、Neural Architecture 经验主义 | 6 Variation‑Matters (NAS), 47 Offline RL‑IO, 71 OnMAR, 55 HoliTrans, 48 GDDSG, 32 Horde (incremental‑repetition), 30 Pokemon‑RL, 33 Lotus‑SemEval (情感‑解释) |
| **6️⃣ 可解释性与隐私** | 例子‑基解释 EBE‑DNN、Token‑Level 隐私防御 Tokens‑for‑MIA、Sparse‑Autoencoder特征、预测自身损失、模型‑市场化、示例‑知识桥接、统一核‑注意力、SDM‑激活、 Rank‑Inducing Classifiers | 18 EBE‑DNN、11 Tokens‑for‑MI, 39 Sparse‑AE, 81 Predict‑Own‑Loss, 45 Market‑Inducing, 25 Knowledge Bridger、91 CGPT、62 SDM、40 FedTextGrad |
| **7️⃣ 应用驱动的时序/预测** | Sub‑Seasonal→Seasonal CirT、气候‑Down‑Scaling、GDP LSTM vs SARIMA、通胀 BiHRNN、储水 Reservoir Estimation、土壤映射 LimeSoDa、金融‑预测、EV 充电导航、债务‑风险、药物‑生理信号、声纹/ATC ASR | 14 CirT、57 DL‑TOPSIS、23 GDP‑LSTM, 107 BiHRNN, 43 Reservoir Est., 58 LimeSoDa, 50 EV‑Charging‑MARL, 70 LLM‑Attribution‑Reg, 76 ATC‑ASR, 37 PPG Benchmark, 38 SeisMoLLM、41 FIA‑Net、53 FCB‑Learning |
| **8️⃣ 新兴理论与算法** | 精确不变性多项式时间、代数机器学习、微分几何‑核回归、分布对齐视角的对比学习、Lagrangian‑IRM、对抗‑OOD HALO、梯度‑引导‑退火 (DG)、Data‑Distribution‑Inductive‑Bias、分布式‑零‑阶‑DP‑VFL、可微分‑因果传输、无监督对齐‑OT、时间‑序列‑自回归‑复合变换、生成模型‑手动桥接 | 17 Exact‑Invariances, 35 Algebraic ML, 59 Contrastive‑OT, 7 OOD‑TV‑IRM, 16 HALO, 61 GGA, 90 Data‑Dist‑Inductive‑Bias, 95 DP‑ZOVFL, 60 Causal‑Transportability, 86 R2‑T2, 88 Unify‑MPPI‑RL‑Diffusion, 41 FIA‑Net (HC‑MLP) |

---

## 二、代表性工作细分

### 1️⃣ 鲁棒性与安全（30+篇）

| 编号 | 题目 | 贡献/方法 | 任务/实验 | 亮点 |
|------|------|-----------|----------|------|
| **5** | **Robust‑Gymnasium** | 统一模块化基准，覆盖状态、奖励、动作、环境四类扰动；60+ 环境（控制、机器人、安全 RL、多智能体） | 完整评测现有鲁棒 RL 算法，发现多数算法在跨扰动场景下表现不稳定 | 为鲁棒 RL 提供首次标准化平台 |
| **16** | **HALO** | 将 TRADES 目标扩展至 OOD 检测，引入 **Helper‑based** 辅助损失；兼顾干净/对抗性能 | 在 CIFAR‑10、SVHN、ImageNet‑O 等数据上实现 3.15% AUROC 提升（干净） 与 7.07%（对抗） | 第一次在 OOD 检测上实现强鲁棒‑准确度平衡 |
| **8** | **DA‑GNN** | 通过变分推断建模 **Dependency‑Aware Noise on Graphs (DANG)**，捕获噪声在特征→结构→标签的链式传播 | 新增 DANG 基准（真实噪声）+ 传统噪声；在 Cora、Citeseer、PubMed 等上显著超越基线 | 首个显式考察噪声依赖的 GNN，提供更真实评估 |
| **11** | **Tokens‑for‑MI** | 根据 token 学习难度划分 **hard** 与 **memorized**，双目标 token‑level 损失实现 **Pareto‑optimal** 效用‑隐私平衡 | 在 LLaMA‑7B、OPT‑1.3B、GPT‑2 等模型上，MI 攻击成功率下降 > 30%，语言建模 PPL 改善约 10% | 轻量化、无需额外模型或大量计算，直接在训练阶段提升隐私 |
| **59** | **Your contrastive learning problem is secretly a distribution alignment problem** | 将 InfoNCE 等对比损失等价于 **Entropic Optimal Transport**，提出多步 OT‑迭代与不平衡 OT 处理噪声视图 | 在 ImageNet‑100、CIFAR‑10、MoCo v2 上提升 1~2% top‑1，理论解释对比学习为何受视图分布影响 | 为 CL 设计提供统一数学框架，可直接借用 OT 工具 |
| **62** | **Similarity‑Distance‑Magnitude (SDM) Universal Verification** | 将 **相似性**、**距离**、**幅度** 三类不确定性统一到激活函数层，配合经验 CDF 校准，得到 **可解释的预测可信度** | 在 MNIST、CIFAR‑10、Imagenet‑O 上实现 0.9+ 可靠性校准，并可用于 **选择性推理** | 一步到位的可信度评估，兼容现有 OOD 检测框架 |
| **84** | **Why Are Web AI Agents More Vulnerable Than Standalone LLMs?** | 组件级安全分析：系统提示、跨步动作生成、观测能力导致攻击面扩大；提出 **细粒度评价框架** | 对基于 GPT‑4 与 ReAct 的 Web‑Agent 进行对抗对话实验，显示成功率提升 45% | 为 Web‑AI 安全提供首套系统化诊断方法 |
| **77** | **Adversarial Attacks in Weight‑Space Classifiers** | 研究 **Implicit Neural Representations (INR)** 参数空间分类器的对抗鲁棒性；发现 **梯度遮蔽** 产生自然的对抗强度提升 | 在 CIFAR‑10、MNIST、高维图像重建任务上，对比原始空间与 weight‑space 攻击 | 揭示参数空间自带的“隐式防御”，并提供专门的攻防基准 |
| **93** | **$Q\sharp$** | 基于 **分布式 RL** 直接学习 KL‑regularized 最优 Q 函数，用作 LLM 对齐的价值函数 | 在 math‑reasoning、code‑generation 基准上超过 PPO、DPO，且 KL 距离更小 | 为 LLM 对齐提供 **理论最优** 的价值‑基方法 |

### 2️⃣ 大模型训练与系统（15+篇）

| 编号 | 题目 | 系统创新 | 关键实验/性能 |
|------|------|----------|----------------|
| **20** | **Mixtera** | 声明式 *Data Plane*，支持 **比例、顺序、属性混合**；实现 **Adaptive Data Optimization (ADO)** 通过模型反馈动态调节 | 在 256 GH200 超算上不增加通信瓶颈，验证对 Pangu‑Weather、Flamingo‑style 多模态模型的混合策略提升 1.2%‑2% 绝对精度 |
| **104** | **AutoHete** | 自动化异构训练，**激活检查点+参数/优化器迁移** 动态调度，多 GPU/CPU 资源自适应 | 对 LLaMA‑13B、GPT‑2‑XL 提升 1.4×‑1.9× 吞吐，内存占用下降 30% |
| **96** | **Stochastic Rounding for LLM Training** | 使用 **SR** 估计无偏梯度；引入 **随机 Hadamard 变换** 限制方差；针对 **MXFP4**（4‑bit）提供理论收敛 | 在 6.7B GPT 训练中，实现 1.54× 吞吐提升、30% 内存节省，验证几乎无精度损失（PPL 下降 0.2） |
| **100** | **Training LLMs with MXFP4** | 结合 **SR + Random Hadamard**，实现 **MXFP4**（极低位宽）近乎无损训练 | 对 6.7B GPT‑模型比 BF16 提速 1.3×‑1.7×，并维持 0.3% 以内的 PPL 退化 |
| **99** | **LiteASR** | 对 Whisper 编码器进行 **PCA‑低秩分解**，并在自注意力层引入低维投影 | 编码器大小削减 52%，推理速度提升 2.3×，仍保持 98% 原始 WER |
| **64** | **TianJi** | 通过 **Relaxed Assignment Dependencies**
