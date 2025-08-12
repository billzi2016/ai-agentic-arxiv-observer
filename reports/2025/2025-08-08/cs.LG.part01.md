# 2025-08-08 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑08 cs.LG 每日研究动态报告**  
（共 69 篇论文，全部基于标题与摘要撰写，未作任何捏造）

---

## Ⅰ 热点概览

1. **大语言模型（LLM）规模化与高效化**  
   - 2‑bit Signed‑Zero Ternary（SZT）量化、动态层级精度分配（DP‑LLM）以及基于 **First‑Token Surprisal** 的推理压缩（ASAP）展示了在保持或提升模型质量的前提下降低计算/存储成本的多样路径。  
2. **LLM 训练稳健性与策略改进**  
   - 稳定的 **Group‑Relative Policy Optimization**（S‑GRPO）以及 **Reparameterization Proximal Policy Optimization**（RPO）针对噪声奖励和梯度利用率提出了新颖的优势权重与剪枝机制。  
3. **LLM 安全、去除与对齐**  
   - **GRIN**、**MSCP**、**Deep Ignorance**、**In‑Training Defenses** 四类工作分别从梯度噪声、投影、训练前数据过滤和正则化四个角度提升模型的可删除性与抗欺骗性。  
4. **强化学习（RL）与离线 RL**  
   - **MCRQ**、**GCHR**、**OM2P**、**LinguaFluid**、**SCAR** 等围绕 **offline RL、goal‑conditioned RL、语言引导奖励**以及 **网络状态压缩** 提出了更高样本利用率或更好扩展性的算法。  
5. **图神经网络（GNN）与异构/异质图**  
   - **AHGNN**、**HGMN**、**RGVQ**、**KGAT/​KSGC/​KAPPNP**、**CISO** 分别在 **heterophily、role‑aware表示、代码簿坍缩、跨模型知识蒸馏** 等方向取得突破。  
6. **联邦学习与隐私保护**  
   - **RR‑Cluster**、**FedMeNF**、**GFed‑PP**、**HeteRo‑Select**、**Differentially Private Federated Clustering** 等聚焦 **噪声抑制、元学习、个性化推荐、极端异构** 场景下的通信与安全。  
7. **生成模型与合成数据**  
   - **ActivityDiff**、**MPS‑based DP Synthetic Data**、**TabularARGN**、**Diffusion LLMs + D2F** 以及 **R‑VQ** 针对 **药物设计、表格/时序数据、模型蒸馏** 提供了更高质量、可解释或更快的生成方案。  
8. **时序/时间序列建模**  
   - **Dual Signal Decomposition**、**Effective Sample Size for Temporal Networks**、**Segemented Confidence Sequences (SCS) & MACS**、**TokenCast**、**Fast Convex Conditioned Network** 等从 **去噪、有效样本评估、异常检测、跨模态预测** 视角提升时序学习的可靠性与效率。  
9. **优化、组合决策与在线学习**  
   - **CMOSS**、**MCTS‑OPS**、**GCHR**、**SACO** 以及 **Near‑Optimal Regret** 等工作在 **多臂赌博、组合优化、约束优化** 中实现了 **去 logarithm‑T、加速收敛** 等理论与实践突破。  
10. **跨学科/科学应用**  
    - **Early Detection of Pancreatic Cancer**、**Oral‑Cancer Lesion Inpainting**、**Multi‑Omics Cancer Subtype (GTMancer)**、**SCAR**、**CISO** 等把机器学习直接落地到 **医学诊断、植物材料、生态建模**。  

---

## Ⅱ 细分方向与代表性工作

### 1. 大语言模型的量化、压缩与推理加速  

| 编号 | 关键贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|------------|
| **[1]** | **Signed‑Zero Ternary (SZT)**：2 bit 量化，前向无精度损失、梯度信息保留 | 通过在零符号上加入符号位，实现 deterministic gradient 传递；对比非量化模型信息密度提升 | 通过信息密度分析，展示在固定资源预算下 SZT 能提高效能 |
| **[13]** | **DP‑LLM**：根据解码步的输入值动态分配层级精度 | 观察每层灵敏度随解码步骤变化，实时选择最恰当的 bit‑width；兼容多尺度量化 | 在多模型、多基准上验证在同等延迟下显著提升性能 |
| **[9]** | **ASAP**：Coarse‑to‑fine CoT 压缩框架，基于 **First‑Token Surprisal** 进行逻辑关键步筛选 | Anchor‑guided 剪枝+Surprisal 评分 → 只保留关键推理步骤；随后通过蒸馏让模型自行生成精简 CoT | 在多个数学推理基准上保持 SOTA 精度，显著降低训练/推理时间 |
| **[10]** | **MCTS‑OPS**：将 **Monte‑Carlo Tree Search** 用于多步 Prompt 选择 | 将 Prompt 序列视为决策树，MCTS 探索并优化每一步 Prompt，提升代码生成质量 | 在网络优化任务中实现 2‑4×奖励提升、3× 标准差下降，优化成功率提升约 10% |
| **[48]** | **Generalized Scaling Laws**：统一稠密与稀疏 LLM 的经验缩放律 | 通过对现有稠密/稀疏经验律进行统一建模，可预测 **模型规模‑Token‑Compute** 关系 | 对 DeepSeek‑V3 等 MoE‑LLM 进行 IsoFLOP 对比，提供最优稀疏度估计 |
| **[64]** | **Discrete Diffusion Forcing (D2F)**：让 **diffusion LLM** 以块级并行实现比 AR 更快的推理 | 两大创新：块级自回归（利用 KV‑cache）+ 跨块并行预测；通过不对称蒸馏实现 | 在 GSM8K 上比 LLaMA‑3、Qwen‑2.5 提速 2.5×，对比 LLaDA、Dream 提速 > 50×，质量保持相当 |

**趋势**：从 **硬件层面的位宽压缩**（SZT、DP‑LLM）到 **算法层面的推理压缩**（ASAP、D2F），研究正向“**1‑bit/2‑bit 量化+结构化推理**”双轨并进，以实现 **LLM 在边缘设备与大规模部署中的可持续计算**。

### 2. LLM 训练策略、策略优化与鲁棒性  

| 编号 | 贡献要点 | 方法核心 | 实验亮点 |
|------|----------|----------|----------|
| **[4]** | **Stable GRPO (S‑GRPO)**：噪声感知的优势权重，缓解 Think‑Answer Mismatch | 从 GRPO 推导噪声‑aware advantage weight，提供闭式最优解 | 在 Qwen‑Math‑7B、Llama‑3.2‑3B、Qwen‑Math‑1.5B‑Instruct 上 +2.2%~2.5%；在 20% 合成噪声下仍能学习 |
| **[21]** | **Reparameterization PPO (RPO)**：统一 **RPG** 与 **PPO**，加入 clipping 与 KL 正则 | 证明在样本复用下 RPG 实际优化 PPO‑style 目标；clip + KL 防止不稳定 | 在多任务基准上保持 PPO 级别样本效率，且在离线和在线设置均达 SOTA |
| **[25]** | **In‑Training Defenses**：四种正则化防止 **Emergent Misalignment (EMA)** | (i) KL‑regularization to safe base, (ii) ℓ₂ feature distance, (iii) evil‑persona steering, (iv) perceptual‑gap‑guided interleaving数据 | 实验显示 interleaving 通过 perplexity‑gap 选取最有效，可在保持任务性能的同时抑制 EMA |
| **[40]** | **LLM Optimization with Reset Replay (LoRR)**：高重放 + 定期 reset 防止 primacy bias | 通过重放全部数据并周期性回到初始策略，实现“记忆保鲜” | 在数学推理与通用推理基准上显著提升 DPO、PPO 等方法的最终得分；样本利用率提升 2‑3× |
| **[41]** | **GRIN**：梯度比率驱动的 LLM “忘记” | 先用梯度比率定位记忆参数 → 噪声注入 → 微调恢复 | 在 TOFU、WMDP、SafePKU 等忘记基准上达到更高忘记率且保持原有功能 |
| **[62]** | **Multi‑Level Safety Continual Projection (MSCP)**：无需再训练的安全投影 | 多层安全激活聚类 → 局部 + 全局投影 → 参数扰动 < 1% | 在多模型上显著降低有害输出率与 jailbreak 成功率，任务性能几乎不受影响 |

**趋势**：**噪声感知、优势重加权、梯度指向的参数调控** 正成为提升 **大模型训练鲁棒性** 的核心思路，尤其在 **对齐安全** 与 **微调后重用** 场景中表现突出。

### 3. 强化学习、离线 RL 与多任务 RL  

| 编号 | 核心贡献 | 方法/架构 | 评估任务 |
|------|----------|------------|----------|
| **[3]** | 揭示 **PIELM** 激活矩阵因**渐近项**导致的严重 ill‑conditioning | 提出 **Shifted Gaussian Encoding** 过滤激活，保持 convexity 并提升矩阵秩 | 在稳态对流‑扩散方程、multi‑frequency 函数学习中误差降低 10⁻⁶ 级；比上百万参数深网快 |
| **[6]** | **Mildly Conservative Regularized Evaluation (MCRE)**：平衡保守性与性能的 Bellman 备份 | TD‑error + 行为克隆项 → **MCRQ**（off‑policy actor‑critic） | 在 D4RL 等离线 RL 基准上超越 CQL、IQL、TD3‑BC |
| **[16]** | **Hindsight Goal‑conditioned Regularization (HGR)**：在 HER 基础上加入动作正则先验 | 生成 HGR priors + HSR 自模仿正则 → 经验利用率提升 | 在导航、操作任务套件上取得 **最佳** 样本效率 |
| **[28]** | **OM2P**：离线多智能体 **Mean‑Flow Policy**，一次采样即得动作 | 结合 reward‑aware mean‑flow matching loss + Q‑function 监督；引入通用 timestep 分布 & 导数‑free 估计 | 在 Multi‑Agent Particle 与 MuJoCo 基准上 GPU 记忆减少 3.8×、训练加速 10.8× |
| **[7]** | **LinguaFluid**：使用 **SBERT** 语义相似度作为奖励的语言驱动流体控制 | 目标文本 ↔ 当前状态的余弦相似度 → 语义奖励 → RL 训练 | 在多个流体任务中无需手工奖励即达到竞争性控制水平 |
| **[22]** | **SCAR**：使用聚类 + RBF‑网络对 CQI 状态进行压缩，随后 RL 进行车辆网络管理 | ML‑based state compression → RL policy 兼顾效率与 NGMN‑定义公平性 | 与未压缩的 RL 基线相比，Feasible 区间提升 14%，不公平时段下降 15% |
| **[32]** | **Unsupervised Partner Design (UPD)**：动态生成学习伙伴的无监督伙伴 curricula | 通过随机混合 ego‑policy 与偏置行为生成伙伴 → 方差‑based 学习性度量筛选 | 在 Overcooked‑AI、Generalisation Challenge 上超过基于 population 的对手生成方法 |
| **[55]** | **CORAL**：将 **ICRL** 视为两代理通信问题，预训练信息代理 (IA) 生成通用上下文 | IA 使用 Causal Influence Loss 学习可传递的消息 → 控制代理 (CA) 零样本适应 | 在稀疏奖励环境中显著提升样本效率，实现 zero‑shot 适配 |

**趋势**：**信息压缩、奖励重构、经验复用** 成为 **RL** 与 **Offline RL** 增效的关键。离线 MARL 采用 **Mean‑Flow** 架构实现一次采样；语言导向奖励突破了**手工奖励** 的瓶颈。

### 4. 图神经网络（GNN）与异构/异质图学习  

| 编号 | 目标 | 方法亮点 | 数据/实验 |
|------|------|----------|-----------|
| **[12]** | 兼顾 **heterophily** 与 **heterogeneity** 的 HG 表示 | **AHGNN**：异质‑aware卷积（每 hop & meta‑path 的异质性分布）+ 粗细注意力融合 | 7 张真实图、20 种基线，尤其在高异质性场景显著领先 |
| **[42]** | 将 **role‑aware** 信息引入节点分类 | **HGMN**：利用超图 + mamba‑transformer 融合角色/邻接嵌入；两种超图构建（degree / neighborhood） | OGB、ACM、DBLP、Cora、PubMed 等均刷新 SOTA |
| **[43]** | 解决 **Graph VQ** 中的 codebook collapse | **RGVQ**：Gumbel‑Softmax 软分配 + 结构对比正则，显式利用拓扑与特征相似性 | 多下游任务（图分类、节点分类）上提升 token 多样性与性能 |
| **[56]** | 用 **Kolmogorov‑Arnold Networks (KAN)** 增强 GNN 表达性 | 将 KAN 替换 GAT、SGC、APPNP 中的线性层 → KGAT / KSGC / KAPPNP；随后多教师蒸馏至图‑独立 KAN 学生 | 节点分类基准表现提升，且推理无需显式图结构 |
| **[57]** | 为 **KAN** 设计鲁棒水印 | **DCT‑AW**：基于离散余弦变换对激活进行微扰，保持任务独立性 | 对抗 fine‑tuning、剪枝、重训练攻击的鲁棒性显著提升 |
| **[59]** | 处理 **物种分布** 中的 **不完整观测**（biot​ic interactions） | **CISO**：深度学习模型接受可变数量的物种观测 + 环境特征，条件式预测 | 在 sPlotOpen、SatBird、SatButterfly 数据集上相较于传统 SDM 提升显著 |
| **[27]** | 多组学癌症亚型分类 | **GTMancer**：图 Transformer + 对比学习统一多组学嵌入；解开多图优化的双重注意力 | 7 个真实癌症数据集上超越所有对比方法 |

**趋势**：从 **单一拓扑卷积** 向 **异构/异质/角色‑aware** 表示迁移；同时 **可解释性
