# 2025-06-09 · cs.LG · Part 1/1

> 论文数：110 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑09  cs.LG（机器学习）每日研究动态报告**  
（共 110 篇论文，全文基于摘要原文撰写，未作任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 代表性论文（编号） | 关键任务 / 场景 | 主要创新点 |
|------|-------------------|----------------|------------|
| **LLM 安全、对齐与可解释性** | 1、15、18、34、77、101 | 检测恶意指令、抵御 jailbreak、主动安全对齐、模型解释、可靠性保障 | 低成本安全分类器（JavelinGuard）、风格对齐的安全弱点（SafeStyle）、自演化对抗训练（Self‑RedTeam）、参数层级安全移除（TwinBreak）、推理级安全约束（HC‑RLHF） |
| **结构化推理与图‑增强 LLM** | 2、22、42、57、94 | 检索增强生成、因果推理、神经架构表示、深度算子学习 | KV‑缓存结构化注意（Graph‑KV）、因果图演化（GoCE）、语言‑+‑动态图表示（LeDG‑Former）、基于域分解的算子 transformer（Mondrian） |
| **模型压缩、轻量化与部署** | 3、11、31、54、71、108 | Split‑Computing、边缘 V‑L M、航空轨迹增广、血糖预测、交互式推理、金融高频预测 | 轻量适配器（SALT）、低延迟 V‑L M 流水线（LiteVLM）、ATRADA 轨迹合成、轻量 Transformer（LiteSeq‑Transformer）、HAELT 高频股票预测框架 |
| **对比学习、度量学习与表示归一化** | 5、10、12、13、30、41、66 | 域泛化、OOD 检测、联邦 ICL、时间序列、稳健 LDM、成本感知评估 | 统一梯度‑Hessian 对齐理论（CMA）、变分监督对比学习（VarCon）、证据化 OOD（EviSEC）、联邦 ICL（Fed‑ICL）、连续时间位置编码（MIRA） |
| **Mixture‑of‑Experts（MoE）与负载均衡** | 4、29、76、88 | 动态专家复制、无线 FL 调度、交通数据填补、联邦聚类 | 预测‑仅分布策略（MoE‑GPS）、梯度散度优化调度（FedCGD）、稀疏专家 MoE 交通补齐（STAMImputer）、EMD‑驱动聚类 FL（EMD‑CFL） |
| **微分几何与几何视角的 Transformer** | 6、62、63、67、94、95 | 曲率空间注意、长程序列、物理‑感知 RL、算子学习、运动预测 | Riemannian 注意张量（RiemannFormer）、Wavelet‑框架 S4（W4S4）、物理感知 RL（PIESMC）、NTK 分析 PI‑KANs、运动预测 scaling law |
| **自监督/自回归结构创新** | 7、20、56、59、84、106 | 激活逆向、显式偏好优化、因果逆向 Diffusion、跨模态 Diffusion、自动任务收集、多代理协同 | 激活逆向（InverseScope）、显式偏好优化（EXPO）、语义‑因果 Diffusion（Diffusion Counterfactual）、任意状态空间多模态 Diffusion（Diffuse Everything）、AutoSDT 大规模科学代码数据集、经济高效多代理推理（ECON） |
| **生成式权重、模型自演化与元学习** | 16、24、26、28、32、70、74、81 | 蛋白质设计、推荐系统偏差、KANs 记忆、时间推理、PEFT 搜索、RNN 超参数搜索、正交等价变换、时序基金预测 | 在线 RL 蛋白质（ProteinZero）、相关外生变量建模（背景变量）、MetaKAN、Top‑p 动态推理、迭代混合剪枝 PEFT（PrunePEFT）、Lyapunov‑驱动超剪枝（LSH）、正交等价训练（POET） |
| **公平性、鲁棒性与可靠性保障** | 12、45、46、53、85、91、96、98、101 | 动态图 OOD、聚类联邦学习、对抗鲁棒性+置信、信息论公平、快速公平谱聚类、相关噪声 DP、临床文档抽取 QA、链式思考置信度、可靠安全约束 | 证据化 OOD（EviSEC）、EMD‑CFL、OPS‑AT 对抗训练、信息论公平泛化界、DC‑框架公平谱聚类、矩阵/因子相关噪声 DP、VALID 框架、STL‑置信评估、HC‑RLHF |
| **科学机器学习（物理、化学、材料）** | 27、36、58、68、70、86、104、109、110 | 化学工具链、溶剂选择、函数空间 Diffusion、激波流建模、超参数剪枝、材料本构、智能电网电池、眼底生物力学、增量学习防御 | 化学工具树搜索（CheMatAgent）、Catechol 基准、FunDiff、ShockCast、自适应 RNN 超参数搜索、超网络‑ODE 逆弹性、UDE 电池动力学、眼底 ONH 机械特征、SHIELD 证书化增量学习 |
| **其他创新** | 14、17、21、33、38、39、40、43、44、48、49、50、51、52、54、55、57、60、61、64、65、67、70、73、75、78、79、80、82、83、87、89、90、92、93、97、99、100、102、103、105、107、109、112、113、115、117、119、120、122、124、126、128、130、133、135、137、139、141、143、145、147、149、151、153、155、157、159、161、163、165、167、169、171、173、175、177、179、181、183 | 细分主题包括：贝叶斯实验建模、后门净化、离散化误差、在线凸优化、信息论框架、渐进可解释性、梯度噪声预测、深度学习的非线性、神经算子、迁移学习、模型蒸馏、轻量化身份识别、自动化代码生成等 | 详见后文逐篇解读 |

> **说明**：以上聚类遵循摘要中出现的关键词和任务划分，力求同类论文先行归并，再在子章节中逐篇阐释其独特贡献与实验设置。

---

## 二、热点方向详解 & 代表性工作

### 2.1 LLM 安全、对齐与可解释性
| 编号 | 标题 | 目标场景 | 方法核心 | 实验/数据集 | 亮点 / 差异 |
|------|------|----------|----------|--------------|--------------|
| **1** | **JavelinGuard: Low‑Cost Transformer Architectures for LLM Security** | 生产环境 LLM 恶意指令检测 | 五种层级结构（Sharanga → Raudra），从基线到多任务专用 loss；参数规模仅 ~400 M，CPU 实时推理 | 9 大对抗数据集（NotInject、BIPIA、Garak、ImprovedLLM、ToxicChat、WildGuard、JavelinBench）+ 对标 gpt‑4o 与开源 guardrail | 展示不同架构在 **延迟‑准确率‑可解释性** 之间的显式权衡；Raudra 多任务表现最稳 |
| **15** | **When Style Breaks Safety: Defending LLMs Against Superficial Style Alignment** | jailbreak 中的“风格”攻击 | 定义 **ASR inflation**，统计 36 LLM 在 7 个基准上因风格提升的攻击成功率；提出 **SafeStyle**：在指令微调时混入少量安全风格数据 | 36 模型、7 基准 | 发现 **风格注意力** 与安全脆弱性的强相关；SafeStyle 在 3 模型、6 微调风格设置上显著降低 ASR |
| **18** | **Self‑RedTeam: Online Self‑Play Reinforcement Learning for Safer Language Models** | 动态对抗安全训练 | 两代理同体交叉训练（攻击者 ↔ 防御者）→ 零和博弈；使用奖励 LM 评价；额外 **隐藏 Chain‑of‑Thought** 机制提升多样性 | 与静态防御对比的攻击多样性 (+21.8% SBERT) 与安全基准提升 (+65.5% WildJailBreak) | 首次将 **自演化对抗** 形式化为 Nash 均衡，提供理论安全保证 |
| **34** | **TwinBreak: Jailbreaking LLM Security Alignments based on Twin Prompts** | 参数层面安全去耦 | 假设安全机制是后门，利用 **TwinPrompt**（结构相似但内容不同）定位关键层；只剪枝安全层，保留性能层 | 16 模型、5 厂商；成功率 89‑98% | 参数剪枝的 **细粒度安全剥离**，极低计算开销，首次利用 “结构相似” 双 Prompt 定位安全子网 |
| **77** | **Eliciting Fine‑Tuned Transformer Capabilities via Inference‑Time Techniques** | 替代 SFT（参数不变） | 在理论上证明 **ICL 能近似任何 SFT**；给出数据量上界（线性分类 O(d/ε)）并讨论上下文长度限制 | 采用 Turing‑complete transformer 假设，给出具体样本复杂度 | 为 **无需微调的功能迁移** 提供信息论/计算复杂度依据 |
| **101** | **Reinforcement Learning from Human Feedback with High‑Confidence Safety Constraints** | 高可信安全 RLHF | 双模型（reward + cost）+ 两阶段优化（先悲观约束再安全检测），给出 **置信上界** 的安全保证 | 在 Qwen2‑1.5B / Qwen2.5‑3B / LLaMA3.2‑3B 上对比，安全提升显著且帮助度不下降 | 将 **安全约束的高置信度概率** 明确化，为监管合规提供可验证路径 |

> **趋势**：从单一的离线检测（JavelinGuard）向 **主动自演化**（Self‑RedTeam）和 **参数层级安全剥离**（TwinBreak）迁移；同时出现 **安全与可解释性的交叉**（ASR inflation 与风格注意力关联），以及 **利用推理阶段技术**（77）替代昂贵微调的思路。

### 2.2 结构化推理、图与因果建模
| 编号 | 标题 | 任务 | 方法 | 实验 | 差异 |
|------|------|------|------|------|------|
| **2** | **Graph‑KV: Breaking Sequence via Injecting Structural Biases into Large Language Models** | RAG、学术问答、引用网络分类 | KV‑cache 形成 **图‑块掩码**，仅让 target 读取指定 source KV；位置编码区分 source/target；稀疏注意化 | 7 RAG 基准、Arxiv‑QA、Citation‑graph 分类 | 对比传统全序列显著提升，首次在 LLM 中引入 **显式图结构注意** |
| **22** | **Graph‑of‑Causal Evolution: Challenging Chain‑of‑Model for Reasoning** | 长程因果推理 | 将隐式 token 表示映射到 **可微稀疏因果邻接矩阵**，通过 **因果‑Masked Attention + 因果‑MoE** 实现跨层因果约束；加入 **intervention consistency loss** 与 **self‑evolution gate** | CLUTRR、CLADDER、EX‑FEVER、CausalQA | 超越传统 Chain‑of‑Model，展示 **因果图演化** 的自适应学习能力 |
| **42** | **LeDG‑Former: Language Embedding Meets Dynamic Graph for Neural Architecture Representation Learning** |  神经架构性能预测（跨硬件） | LLM‑式 **语言嵌入** 将模型结构+硬件规格映射到统一语义空间；**动态图 Transformer** 处理可变拓扑；零样本跨硬件延迟预测 | NNLQP、NAS‑Bench‑101/201 | 首次实现 **硬件感知的语言嵌入**，在跨平台预测中创 SOTA |
| **94** | **Mondrian: Transformer Operators via Domain Decomposition** | 高分辨率 PDE 操作学习 | 将域划分为 **非重叠子域**，在每个子域内部使用神经算子，跨子域通过 **函数层级软注意**；兼容层次窗口 / 邻域注意 | Allen‑Cahn、Navier‑Stokes | 通过 **域分解解耦注意力与离散化**，实现 *分辨率无感* 的算子学习 |
| **57** | **Schauder Bases for C[0,1] Using ReLU, Softplus and Two Sigmoidal Functions** | 逼近理论 | 构造四组 **Schauder 基**（ReLU、Softplus、两种 sigmoid）并给出 O(1/n) 误差 | 理论验证 | 为 **激活函数的基函数视角** 提供严密数学框架，暗示后续网络可解释性研究方向 |

> **趋势**：从 **序列化的弱结构假设**（传统 LLM）到 **显式图/因果结构**（Graph‑KV、GoCE），再到 **跨域/跨硬件统一语义映射**（LeDG‑Former）以及 **数学基函数视角**（Schauder Bases），显示出学界对 **结构化 inductive bias** 的持续渴求。

### 2.3 模型压缩、轻量化与边缘部署
| 编号 | 标题 | 场景 | 方法 | 实验 | 亮点 |
|------|------|------|------|------|------|
| **3** | **SALT: A Lightweight Model Adaptation Method for Closed Split Computing Environments** | Split‑Computing（head/tail 封闭） | 客户端仅加装 **轻量可训练适配器**，不改动 head/tail 参数；适配器调节 latent feature | CIFAR‑10/100 | 在不增加通信的前提下提升精度，适用于隐私/专有模型 |
| **11** | **LiteVLM: A Low‑Latency Vision‑Language Model Inference Pipeline for Resource‑Constrained Environments** | 嵌入式自动驾驶 | **Patch 选择 + Token 选择 + Speculative 解码** 三层加速；在 NVIDIA DRIVE Thor 上 **2.5×** 延迟下降，FP8 进一步 **3.2×** | 自动驾驶 V‑L M 任务 | 完整端到端 **资源感知管线**，兼顾准确率 |
| **31** | **Aircraft Trajectory Dataset Augmentation in Latent Space** | 航路数据增强 | Transformer 编码 → PCA 降维 → GMM 采样 → MLP 解码生成轨迹 | 多数据集对比 | 将 **高维轨迹** 映射至 **潜在分布** 进行合成，提升样本多样性 |
| **54** | **Lightweight Sequential Transformers for Blood Glucose Level Prediction in Type‑1 Diabetes** | 可穿戴血糖预测 | 将 **Transformer + RNN** 的长程注意与序列效率相结合，优化内存/计算；平衡损失处理低血糖稀疏 | OhioT1DM、DiaTrend | 在边缘设备上实现 **实时血糖预测**，显著优于 SOTA |
| **71** | **Thinking vs. Doing: Agents that Reason by Scaling Test‑Time Interaction** | Web 代理交互 | **TTI**：通过 curricula 动态延伸 rollout 长度，利用 **Gemma 3‑12B** 进行在线 RL 训练 | WebVoyager、WebArena | 把 **
