# 2026-04-09 · cs.LG · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑04‑09 cs.LG 研究动态报告  
（共 90 篇论文，全文依据摘要撰写，未进行任何臆测）

---

### Ⅰ. 本日热点方向概览  

| 序号 | 热点方向 | 涉及篇数 | 关键技术关键词 |
|------|----------|----------|----------------|
| 1 | 大语言模型（LLM）训练/推理效率 | 14 | **SAGE**、**Fan Duality Model**、**Freeze‑Scan**、**Bit‑by‑Bit**、**QaRL**、**DMax**、**LOOM**、**HiFloat4**、**SOLAR**、**Alloc‑MoE**、**KV‑Cache Offloading**、**PolicyLong**、**Tree‑of‑Evidence**、**Zero‑shot Length Prediction** |
| 2 | 量化与低位精度训练 | 7 | **Bit‑by‑Bit**、**QaRL**、**Rethinking Residual Errors**、**Int8/Int4 in FL**、**HiFloat4**、**DMax**、**Quant‑aware RL** |
| 3 | 基于强化学习的 LLM 对齐 / 验证 | 5 | **RLVR 噪声容忍**、**TTVS**、**Skip‑Connected Policy Optimization**、**Prior‑Planner Guided RL**、**Experience Replay for LLM RL** |
| 4 | 多模态 / 视觉‑语言模型可解释性 | 5 | **Tree‑of‑Evidence**、**MolReAct**（药物合成约束的动作空间）、**Pearl**、**Steering‑vector mechanistic study**、**Bias‑Redistribution in Visual Unlearning** |
| 5 | 稀疏/低资源学习与数据选择 | 7 | **Pruning for Time‑Series Classification**、**Automating Aggregation Strategy Selection in FL**、**MOSAIC**（Scaling‑aware data selection）、**FED‑Geometry‑Aware Correction**、**MERS**（多嵌入 replay 选择）、**ADAPTive Input Training for Time‑Series**、**Tabular Disentanglement Framework** |
| 6 | 结构化/物理约束的模型 / 科学机器学习 | 6 | **paFEMU**、**Physics‑augmented FEA Updating**、**Shift‑&‑Stretch NMF**、**Basset‑force UDE**、**Equivariant MeanFlow**、**Physics‑informed Graph Attention for Phase Diagrams** |
| 7 | 机器学习公平性、隐私与 “忘记” 机制 | 6 | **Unlearning vs Untraining**、**Bias‑Redistribution in Visual Unlearning**、**Feature‑Classifier Misalignment in Unlearning**、**Algorithmic Recourse Personalization**、**Creator Incentives in Recommender Bandits**、**Legal‑/Privacy‑Driven Unlearning** |
| 8 | 专用领域基金模型 | 5 | **PRAGMA（银行事务序列）**、**PRISM‑CTG（胎心监护）**、**ASDAgent（自闭症干预）**、**EgoEverything（AR 长时段视频）**、**Bridge‑Importance Scoring with LLMs** |
| 9 | 生成式模型的结构化推理与记忆 | 5 | **Fan Duality Model**、**DMax**、 **Pearl**、**LOOM**、**Equivariant MeanFlow** |
| 10| 新颖理论分析（Shapley、任务亲和度、动态图学习） | 4 | **Provably Adaptive Linear Approximation for Shapley**、**Information‑Theoretic Requirements for Task‑Affinity**、**StructRL**、**Impact of Dimensionality on Node‑Embedding Stability** |

---

### Ⅱ. 代表性工作细分

#### 1. LLM 训练与推理效率（记忆、算力、解码）  

| 论文 | 主要贡献 | 方法亮点 | 实验/效果 |
|------|----------|----------|-----------|
| **SAGE: Sign‑Adaptive Gradient for Memory‑Efficient LLM Optimization** | 解决 AdamW 需要两倍模型参数的状态内存问题，特别是嵌入层的稀疏高方差梯度 | 将 Lion‑style 更新方向与仅 O(d) 自适应尺度结合，尺度上限 1.0，称为 “safe damper” | 在 1.3 B 参数 Llama 上混合 SAGE‑AdamW 结构实现 **新 SOTA perplexity** 并显著削减优化器状态内存 |
| **Fan Duality Model (FDM)** | 通过波动 (phase‑preserving Givens rotation) + 粒子 (可学习关联寻址) 实现 **O(1) 解码内存** | 引入 **Freeze‑Scan** 两阶段训练，使波动模块冻结后只训练缓存，显著提升收敛 | 8 192‑token 时内存仅 867 MB (比 Transformer 4.9×小)，PPL 64.9（44 k 步） |
| **Bit‑by‑Bit** | 超低比特（W2A2、W2A16）量化训练的 **渐进 QAT** 框架，配合 **Outlier Channel Splitting** 与 **嵌套整数量化网格** | “一次训练，多精度部署” 能力；自研 2‑bit算子实现 11× BF16 加速 | 在 Llama‑2/3 上 W2A2 下 PPL 仅比全精度差 2.25，优于 BitDistiller、EfficientQAT |
| **QaRL** | 针对 RL‑LLM 中 **量化 rollout 与全精度更新不匹配** 的问题，提出 **Rollout‑Aligned Quantization‑Aware RL** 与 **TBPO** 双‑clip 目标 | 通过对齐前向传播与量化 rollout，抑制重复/乱码 token | 在 Qwen3‑30B‑A3B 进行数学任务时提升 5.5% 以及训练稳健性 |
| **DMax** | 将扩散 LLM 的 **并行解码** 重新表述为 mask→token 的 **自我细化** 过程，配合 **On‑Policy Uniform Training** 与 **Soft Parallel Decoding** | 兼顾 mask‑to‑token 与 uniform‑to‑mask 两种生成路径，显著降低错误累积 | 在 GSM8K、MBPP 上每秒 token 产出提升 2.6‑2.7 倍，TPS 达 1 338 |
| **LOOM** | 解析度 **Analytical Neural Computer**：固定权重的循环 Transformer 能直接执行编译自 C 的指令集，状态张量大小固定 | 22 条 opcode，层数 8，参数 4.7 M，程序长短不影响计算成本 | 在 9×9 Sudoku 解题中仅 146 × 512 参数即完成全部指令执行 |
| **HiFloat4** | 对华为 Ascend NPU 上的 **FP4（HiFloat4）** 格式进行系统评估，比较 MXFP4 与 HiFloat4 在大模型与 MoE 上的 **算力‑精度权衡** | 提出专用 **稳定化技巧**，保持相对误差 <1% | 在 Pangu、LLaMA‑style 与 DeepSeek‑MoE 上实现 4× 加速且精度几乎无损 |
| **SOLAR** | 对 **LoRA/ AdaLoRA** 等 PEFT 适配器进行 **子空间重参数化**，只传输/存储 **基于基础模型奇异向量的线性组合** | 通过子空间相似性大幅压缩通信成本，理论上保证重构误差上界 | 在 LLaMA、GPT、ViT 上保持原有性能的同时降低 70%+ 参数传输量 |
| **Alloc‑MoE** | 引入 **activation budget** 概念，对 **MoE** 的专家激活在层‑粒度与 token‑粒度上进行最优分配 | **Alloc‑L**（动态规划层分配）+ **Alloc‑T**（基于路由分数的 token 重分配） | 在 DeepSeek‑V2‑Lite 上实现 1.15× prefill、1.34× decode 加速（预算减半） |
| **KV‑Cache Offloading** | 对长上下文任务（如 **Text2JSON**）进行 **KV‑cache 分层离线**，揭示传统低秩投影导致的 **显著精度下降** | 提出更稳健的 **landmark‑free** 离线策略，显著提升 Llama 3 与 Qwen 3 在长上下文上的准确率 | 在 Text2JSON 等 5‑KB+上下文任务上恢复 30%‑40% 的准确率 |
| **PolicyLong** | 将 **长上下文数据构造** 从一次性离线转为 **on‑policy 循环**，随模型能力升级动态筛选 entropy‑低样本 | 正负样本均来源于当前模型的 entropy landscape，实现 **自我课程** | 在 RULER、HELMET、LongBench‑v2 上对 Qwen2.5‑3B 带来 2.5‑3.0% 的 PPL 改进（尤其在 128K 长度） |

#### 2. 量化、低位精度与硬件适配  

- **Bit‑by‑Bit**、**QaRL**、**Rethinking Residual Errors**：从 optimizer‑层面的残差误差重新定义，到 **outlier channel splitting**，再到 **量化 rollout 对齐**，形成了完整的 **量化‑训练‑推理闭环**。  
- **Int4/Int2 in Federated Learning**（论文 58）展示了 **INT4** 在航空预测维护数据上几乎不损失精度，却将梯度通信压缩 8×，而 **INT2** 则因极端正则化出现不稳定性。  
- **HiFloat4** 与 **DMax** 共同表明 **FP4** 已进入实际部署阶段，且在 **Transformer‑style** 与 **Diffusion‑LLM** 两大主流模型上均可实现 **≈1%** 误差容忍度。

#### 3. 强化学习 + 验证 / 目标对齐  

| 论文 | 场景 | 方法核心 | 关键发现 |
|------|------|----------|-----------|
| **An Imperfect Verifier is Good Enough** | 代码生成、科学推理 | 在 RLVR 中加入 **噪声 verifier**（最高 15% 错误率） | 验证器 85% 精度即可，噪声对最终准确率影响 < 2% |
| **TTVS** | 测试时自适应 | **Variational Synthesis** 生成语义等价查询，**Hybrid Exploration** 保持一致性 | 仅使用未标记测试查询即可超越 8‑B 参数 RL‑基准 |
| **Skip‑Connected Policy Optimization** | 数学/代码推理 | 将稠密奖励与 **group‑relative** 目标通过 **skip‑connection** 链接 | 对 Qwen2.5‑Math‑7B、Llama‑3.2‑3B 提升 3‑6% |
| **Prior‑Planner Guided RL (PriPG‑RL)** | 部分可观测系统 | 训练时使用 **anytime‑feasible MPC** 规划器提供特权信息，学生通过 **P2P‑SAC** 蒸馏 | 在 Unitree Go2 上实现 30%‑40% 采样效率提升 |
| **Experience Replay for LLM RL** | LLM 后训练 | 通过 **Replay Buffer** 平衡新鲜度与生成成本 | 在多任务 RL 中显著降低生成计算（最高 70%）且不降性能 |

> **趋势**：RL‑LLM 的研究正从 **“必须全程 on‑policy”** 向 **“适度噪声、离线经验、特权信息”** 迁移，强调 **训练成本‑效能比** 与 **鲁棒性**。

#### 4. 多模态/可解释模型  

| 论文 | 任务 | 创新 | 实验结果 |
|------|------|------|----------|
| **Tree‑of‑Evidence (ToE)** | 多模态临床预测（MIMIC‑IV、eICU、LEMMA‑RCA） | **离散证据搜索** + **Evidence Bottleneck**，在 **beam search** 中定位最小证据子集 | 只用 ≤5 个证据单元即保持 0.98 AUROC，显著优于注意力/后置显著性 |
| **MolReAct** | 合成‑约束的药物 lead 优化 | **MDP** 中的 **合成‑受限动作空间**（已验证的反应模板）+ **GRPO** 策略 | 在 13 项 TDC + 1 项 docking 上 Top‑10 平均 0.571，13/14 任务前 2 名 |
| **Pearl** | 视觉‑语言推理 | **JEPA‑style 潜在预测**，不在推理时调用外部工具 | 在 6 项感知基准上匹配/超越基准 fine‑tuning 与重建‑latent 方法 |
| **Steering‑Vector Mechanistic Study** | LLM 对齐向量 | 通过 **multi‑token activation patching** 发现主要作用于 **OV**（output‑value）电路，QK 贡献极小 | 通过稀疏化向量仍保留 90‑99% 效果，解释了 “特征‑分类器不对齐” 现象 |
| **Bias‑Redistribution in Visual Unlearning** | 零售/性别偏见 | 评估 CLIP 在 **forgetting** 某一 demographic group 时对其他 group 的 **bias 转移** | 发现忘记 Young‑Female 时偏向 Old‑Female，表明当前 unlearning 可能放大性别偏差 |

#### 5. 稀疏、低资源与自动化数据选择  

- **Pruning Extensions for Time‑Series Classification**：系统化评估 **Hydra / Quant** 除枝，对 20 + 数据集进行 4000+ 配置实验，展示 **能耗降低 80%，精度损失 <5%**。  
- **Automating Aggregation Strategy Selection in Federated Learning**：两种模式（LLM‑驱动单次推断、轻量基因搜索）实现 **非 IID 场景下自动
