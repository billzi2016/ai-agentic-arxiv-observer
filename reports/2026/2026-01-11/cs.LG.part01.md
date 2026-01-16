# 2026-01-11 · cs.LG · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑11 cs.LG 每日研究动态报告  

**数据来源**：本报告基于 arXiv 2026‑01‑11 当日 cs.LG 类别共 28 篇论文的标题与摘要，所有信息均直接摘自摘要，未作任何捏造或推断。  

---  

## 1. 当日热点方向概览  

| 热点方向 | 关键论文（序号） | 研究动机与应用场景 |
|----------|------------------|-------------------|
| **图神经网络 & 异构图学习** | 1、7 | 教育评估、金融欺诈，聚焦大规模图结构下的高效训练与早期预测。 |
| **隐私保护的联邦/持续学习** | 3 | 医院影像分类在数据隐私与时间漂移双重约束下的模型更新。 |
| **物理驱动的深度学习** | 4、8、17、15 | 集体运动控制、单细胞轨迹推断、流域水文模拟、材料原子势能的高效学习。 |
| **大语言模型（LLM）高效化与安全** | 5、11、18、27、28、24、23、22 | 参数高效微调、低成本 MoE 训练、压缩/量化、知识编辑、安全干预时机、幻觉可靠性。 |
| **机器学习可解释性、可信度与去学习（unlearning）** | 2、9、16、19、20、25 | Rashomon 效应、预测准确性对鲁棒比率的影响、去学习在相似样本、分布漂移下的理论保障、去中心化 SGD 的收敛分析、统一自适应优化器 NOVAK。 |
| **跨模态、生理信号与情感/认知监测** | 6、13、21、26 | 心率变异 + EEG 替代、质量感知的数据增强、放射基因组学、EEG‑to‑LLM 情感识别。 |
| **强化学习/在线决策（Bandits）** | 14 | 非线性效用的 MNL 上下文杠杆带来 √T 级 regret 保障。 |
| **多任务/多模态生成与增强** | 12、13 | 个性化移动 AI 的自适应掩码、质量感知的多模态情感数据增强。 |

> **总体趋势**：  
> 1. **效率与隐私并重**：从图模型的轻量化（OES）到医院联邦持续学习，再到低成本 MoE 与 ultra‑low‑bit 量化，均体现对算力、带宽、隐私的严苛限制下的算法创新。  
> 2. **从“预测性能”向“可靠性、可解释性、可撤销性”转变**：Rashomon 效应、机器去学习、分布鲁棒竞争比率（DRCR）以及幻觉方差诊断，标志着社区正系统化模型不确定性与后果评估。  
> 3. **跨学科融合**：物理/生物/医学模型与机器学习的深度耦合（例如 Lie‑Poisson 神经网络、WFR‑FM、脑‑心交叉模型）呈现快速增长。  
> 4. **LLM 生态的细分**：微调（LoRA 与人工纠缠度分析）、编辑（MOSE）、安全干预时机、量化/压缩、以及大模型在非语言模态（EEG、情感）中的迁移，形成多条并行的技术路线。  

---  

## 2. 代表性工作分主题详述  

### 2.1 图神经网络与异构图学习  

| 论文 | 方法核心 | 任务 & 数据 | 主要实验结果 |
|------|----------|--------------|---------------|
| **[1] Predicting Student Success with Heterogeneous Graph Deep Learning and Machine Learning Models** | 构建 **graph metapath** 结构，结合 **动态评估特征**；与传统机器学习基线对比； | 利用 **Open University Learning Analytics (OULA)** 数据，预测学生在学期不同进度的成功概率。 | 仅在 7% 学期进度时验证 F1 = 68.6%，比最优机器学习基线提升 4.7%；学期末 F1 ≈ 89.5%。 |
| **[7] Graph Neural Network with One‑side Edge Sampling for Fraud Detection** | **One‑Side Edge Sampling (OES)**：基于边分类的预测置信度动态采样边，理论证明可抑制 over‑smoothing； | 金融欺诈检测（两个公开金融图数据），评估 **训练时间** 与 **浅/深 GNN** 的表现。 | OES 在浅层和深层 GNN 上均实现 **显著加速** 且 **提升精度**，对比原始模型效果更好。 |

**共性**：两篇均关注 **大规模图** 训练成本与 **早期/稀疏信息** 的有效利用。区别在于 **异构图元路径** 用于教育领域的时间序列特征，而 **OES** 侧重 **边采样** 与 **结构平滑** 的理论与实验分析。  

### 2.2 隐私保护的联邦持续学习  

| 论文 | 方法核心 | 任务 & 数据 | 主要实验结果 |
|------|----------|--------------|---------------|
| **[3] Federated Continual Learning for Privacy‑Preserving Hospital Imaging Classification** | **DP‑FedEPC**：在 **FedAvg** 框架内融合 **Elastic Weight Consolidation (EWC)**、**原型‑based rehearsal** 与 **client‑side DP‑SGD**（高斯噪声剪裁梯度）。 | 多医院 **胸部 X‑光** 分类，数据流随时间变化（病例、标注、设备更替）。 | 在保持 **差分隐私**（ε、δ）保证的同时，有效防止 **灾难性遗忘**，实现持续学习。 |

**亮点**：首次在医学影像联邦学习中将 **弹性权重约束**、**原型记忆** 与 **差分隐私** 统一，兼顾 **隐私合规** 与 **跨任务稳定性**。  

### 2.3 物理驱动学习与动态系统  

| 论文 | 方法核心 | 任务 & 数据 | 主要实验结果 |
|------|----------|--------------|---------------|
| **[4] Structure‑preserving learning and prediction in optimal control of collective motion** | **Control Optimal Lie‑Poisson Neural Networks (CO‑LPNets)**：显式保 **Poisson** 结构与 **Casimirs**；基于 **Hamiltonian flows** 生成 **Poisson maps**。 | 3 粒子在 **SO(3)** 与 **SE(3)** 群上的耦合刚体/无人机运动预测。 | 仅约 **200** 个采样点、约 **1000** 参数即可在数百时间步保持 **高精度** 再现轨迹。 |
| **[8] WFR‑FM: Simulation‑Free Dynamic Unbalanced Optimal Transport** | 将 **Flow Matching** 扩展至 **Wasserstein‑Fisher‑Rao**（WFR）几何，回归 **位移向量场** 与 **增长率函数**；理论证明 **WFR‑FM** 损失等价于 **WFR** 最短路。 | 单细胞转录组快照（有增殖、凋亡），评估 **轨迹推断**、**增长场估计**、**生成式动力学**。 | 领先所有基线在 **稳定性**、**效率** 与 **重建误差**，成功捕获 **质量变化**。 |
| **[17] Towards Operational Streamflow Forecasting in the Limpopo River Basin using LSTMs** | 评估 **LSTM** 在 **数据稀缺** 环境下对 **跨境流域** 的水文径流模拟；对比 **输入特征** 与 **人类干预** 效果。 | 非洲 **Limpopo** 河流域的气象‑水文数据（缺失、稀疏）。 | 证实 **数据稀缺** 是制约因素，提出 **模型适配** 与 **小样本学习** 的潜在方向。 |

**共性**：均致力于 **保持/利用物理结构**（Poisson、WFR、流体动力学），在 **少样本**、**高维** 场景下实现 **可解释且高效** 的预测。  

### 2.4 LLM 微调、编辑与高效部署  

| 论文 | 方法核心 | 任务 & 数据 | 主要实验结果 |
|------|----------|--------------|---------------|
| **[5] Artificial Entanglement in the Fine‑Tuning of Large Language Models** | 将 **低秩微调 (LoRA)** 与 **Matrix Product State (MPS)** 视角对应，定义 **Artificial Entanglement**（参数熵）；对 **LLaMA‑1B/8B** 在 **Tulu3 / OpenThoughts3** 上进行分析。 | 对比 **LoRA** 与 **全参数微调 (FFT)** 的 **内部/外部 entanglement** 分布。 | 发现 **内部 entanglement** 呈 **体积律 + 峰谷**，**外部 entanglement** 呈 **面积律**，提出 **“no‑hair”** 类比，解释 LoRA 效果。 |
| **[11] MoE‑DisCo: Low Economy Cost Training Mixture‑of‑Experts Models** | **Disentangled Clustering & Coordination**：将 MoE 拆分为 **多个密集子模型 + 单专家**，使用 **无通信** 的 **无监督聚类** 分配数据子集；仅在低成本设备上并行训练，随后在高端 GPU 上 **全模型微调**。 | 训练 **Qwen1.5‑MoE‑2.7B** 与 **Llama‑MoE‑3.5B**，在多下游任务上评估 **PPL、loss**。 | 在 **训练成本** 上降低 **47.6%‑69.5%**，性能与完整 MoE **持平或更优**。 |
| **[18] HAS‑VQ: Hessian‑Adaptive Sparse Vector Quantization for High‑Fidelity LLM Compression** | **Hessian‑Masked Decoupling** 将高感度权重从主体中剥离；对主体进行 **Vector Quantization**；加入 **稀疏残差反馈** 修复误差。 | 对 **SmolLM2‑1.7B** 进行 **4‑bit** 及 **7‑bit** 量化。 | 在 **4.23 BPP** 达 **PPL = 14.23**（优于 INT4 基准）；在 **7 BPP** 与 **FP16** “无感” 匹配（PPL ≈ 10.1）。 |
| **[27] Sliced‑Wasserstein Distribution Alignment Loss Improves the Ultra‑Low‑Bit Quantization of Large Language Models** | **SW‑Loss**：对 **全精度 vs 低比特** 输出分布在随机线性投影下做 **切片 Wasserstein** 对齐；可与 **OmniQuant / TesseraQ** 结合。 | LLaMA‑2‑7B、OPT‑6.7B、LLaMA‑2‑13B 在 **< 4 bit** 量化情形。 | 恢复 **4.12‑20.37%**（OmniQuant） 与 **3.63‑7.63%**（TesseraQ） 的精度损失。 |
| **[28] Which Quantization Should I Use? A Unified Evaluation of llama.cpp Quantization on Llama‑3.1‑8B‑Instruct** | 系统性基准：评估 **3‑8 bit K‑quant** 与 **legacy** 方案在 **推理、指令、真相性** 四类基准上的 **Perplexity、CPU 吞吐、压缩率、量化时间**。 | 单模型 **Llama‑3.1‑8B‑Instruct**。 | 为 **本地部署者** 提供 **量化方案选型指南**，帮助在**资源预算**与**任务需求**之间权衡。 |
| **[24] Multiplicative Orthogonal Sequential Editing for Language Models** | **MOSE**：用 **正交矩阵乘法** 替代传统 **加法** 知识编辑；保持 **数值稳定性**（condition number、norm）。 | 对比多种 **knowledge editing** 方法在 **连续编辑** 与 **下游任务** 上的表现。 | 在 **序列编辑** 上提升 **12.08%**，保持 **95.73%** 的通用能力。 |
| **[23] When Should We Introduce Safety Interventions During Pretraining?** | 通过 **三种介入起始时间**（0%、20%、60%）实验，评估 **安全干预** 对 **鲁棒性、可操控性、内部表征分离** 的影响。 | 同一数据源、相同干预内容，测评 **下游微调安全性** 与 **解码质量**。 | 发现 **20‑60%** 介入时对 **下游鲁棒性** 最佳；**全程介入** 对 **安全感知推理** 最有帮助。 |
| **[22] Hallucinations Live in Variance** | 提出 **Semantic Stability (SS)** 与 **Paraphrase Consistency (PC@k)**，衡量同义改写下模型输出的一致性（方差）。 | 通过稀疏化 Qwen3‑0.6B，观察 **SS** 随 **稀疏度** 的变化。 | 稀疏 32% 时 **一致率** 从 23.8% 提升至 55.9%，展示 **方差削减** 可提升可靠性。 |

**共性**：围绕 **LLM 高效化**（训练、微调、压缩、量化）以及 **安全/可靠性**（编辑、干预时机、幻觉方差）展开。不同论文侧重点分别是 **理论分析**（Entanglement、MOSE、Hallucination）、**系统实现**（MoE‑DisCo、HAS‑VQ、SW‑Loss、llama.cpp 基准）、**安全策略**（预训练干预、幻觉一致性）。  

### 2.5 机器学习的可解释性、鲁棒性与去学习  

| 论文 | 方法核心
