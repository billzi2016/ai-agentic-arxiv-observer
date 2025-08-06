# 2025-08-02 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑02 cs.LG 每日研究动态报告**  
（共 42 篇论文，约 5 000 字，全文中文，专有名词、模型/数据集名称均保持原文）

---

## 一、当日热点方向概览  

| 方向 | 代表性论文（标题） | 关键技术关键词 |
|------|-------------------|----------------|
| **Transformer 与新型激活/结构创新** | 1、6、27、30、42 | Decoder‑only Transformer、Periodic Linear Unit (PLU)、History Tokens、Instruction‑based editing、Differential Attention、PolyNorm |
| **终身学习与模型合并** | 2、3、31、34 | 任务向量蒸馏（DisTaC）、Tokenized Skill Scaling (T2S)、硬件感知 NAS 代理模型（ESM） |
| **风险感知与元强化学习** | 4、5、13、18、24、33 | 多智能体风险控制、Risk‑Seeking Policy Optimization (RSPO)、元自适应控制、探索‑利用统一视角、频率约束长时序预测 |
| **科学与工程领域专用平台** | 7、8、15、16、20、22、23、26、32、36、40、41 | SpectrumLab、BSL、GraphVSSM、PINN、Monte‑Carlo 大偏差、DORIC、金融时间序列、Speculative Beam Search、FlashSVD、SimDeep、DeepGB‑TB、GNN‑Pavement |
| **图神经网络/半监督学习** | 9、10、11、12、14、19、21、28、38、39、43（未列出但与图相关） | GOODIE、MOFS、RelMap、Soft Separation & Distillation (SSD)、FedCD、LoRA‑ABO 收敛、关联记忆、Prototype‑ECG |
| **联邦学习与公平/统一性** | 12、14、36、19、29 | 全球统一性、参数解耦个性化、相似性聚合、学习率调度冷却阶段 |
| **大模型训练与效率** | 1、29、31、32、42 | Transformer‑PRNG、Cooldown 曲线、SVD‑压缩、FlashSVD、Motif‑2.6B |
| **生成式与扩散模型优化** | 34、35、41、45（未列出） | 奖励导向扩散、动作编辑、船体/翼型优化 |
| **理论分析与数值方法** | 17、20、37、38、40、44（未列出） | 融合抽样验证、Coulomb‑气体大偏差、刚性神经微分方程梯度消失、梯度‑Boosted 解释模型 |

> **总体趋势**：  
> 1. **Transformer 继续渗透至传统算法（如 PRNG、激活函数、序列编辑）**，实现“模型即算法”。  
> 2. **终身学习与模型合并** 通过任务向量调节、Token 化参数空间等手段，显著降低灾难性遗忘。  
> 3. **风险感知的多智能体强化学习** 与 **频率约束的长时预测** 正在突破传统 RL 只关注期望收益的局限。  
> 4. **跨学科平台化**（光谱学、药物发现、灾害韧性、流体重建）成为推动 AI 进入真实科学与工程的核心入口。  
> 5. **联邦学习** 关注 **公平性、全局统一性** 与 **通信高效**（LoRA‑ABO）已成为部署的关键瓶颈。  
> 6. **模型压缩&内存优化**（FlashSVD、Speculative Beam Search）为大模型在资源受限环境的落地奠定基础。  

---

## 二、代表性方向与论文深度解读  

### 1️⃣  Transformer 创新与跨域应用  

| 序号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **1** *Transformers in Pseudo‑Random Number Generation* | 首次从理论与实践两方面证明 **decoder‑only Transformer**（带 Chain‑of‑Thought）能够模拟经典 PRNG（LCG、Mersenne Twister）。 | - 证明 log‑precision Transformer 能表示非均匀 AC⁰；<br>- 通过 Chain‑of‑Thought 将随机数生成过程编码为自回归推理。 | NIST 随机性测试（多数通过）；用生成的随机数进行预测攻击评估。 |
| **6** *From Taylor Series to Fourier Synthesis: The Periodic Linear Unit* | 提出 **Periodic Linear Unit (PLU)** —— 可学习的正弦激活，配合 **Repulsive Reparameterization** 防止激活退化为线性。 | - 只需 **2** PLU 神经元即能完成螺旋分类；<br>- 与传统 ReLU、SiLU 等单调激活形成对比，展示指数级参数效率。 | 多层感知机在 **spiral classification** 与若干回归/分类基准上的实验。 |
| **27** *HT‑Transformer* | 为 **event‑sequence分类** 引入 **History Tokens**，在下一词预测预训练阶段实现全局状态累积，弥补 Transformer 缺乏单一序列向量的缺陷。 | - 对比 RNN，显著提升金融、电子商务、健康序列任务的准确率；<br>- 通过对比对比学习的局限性，证实 History Tokens 捕获了局部上下文。 | 三大真实业务数据集（金融、e‑commerce、health）实验，显著提升 F1／AUC。 |
| **30** *Instruction‑based Time Series Editing* | 首个 **自然语言指令驱动的时间序列编辑** 框架 **InstructTime**，把指令与序列映射到统一多模态嵌入空间，实现可插值的编辑强度控制。 | - 多分辨率编码器兼顾局部与全局编辑；<br>- 通过少量**few‑shot** 示例即可适配新指令。 | 合成与真实医学/金融时间序列编辑任务，编辑质量 (SSIM) 与可控性（编辑强度误差）均优于 Diffusion‑based 基线。 |
| **42** *Motif 2.6B Technical Report* | 交付 **2.6 B 参数** 的开源基础模型 **Motif‑2.6B**，引入 **Differential Attention** 与 **PolyNorm** 两大激活/注意力机制，提升长上下文理解、降低幻觉。 | - 系统化评估 **Differential Attention** 对上下文依赖的影响；<br>- **PolyNorm** 替代 LayerNorm，提升训练收敛速度与数值稳定性。 | 在 LLM 常用基准（MMLU、BIG‑Bench、RACE 等）对比同规模 SOTA，整体性能持平或略胜。 |

**共性**：这些工作均围绕 **Transformer 的计算图结构或激活函数的可塑性** 进行改造，目标是 **提升表达力、降低模型规模或实现新任务**（随机数生成、序列编辑、跨域生成）。它们的实验设计都遵循 **对标传统基线 + 加入新评价指标**（如 NIST、频率恢复、编辑强度） 的严谨路线。

**差异化亮点**  
- 1 侧重 **理论可表达性**（非均匀 AC⁰），并通过安全性（预测攻击）做评估。  
- 6 关注 **激活层面的非单调性**，提供 **Fourier‑like** 合成视角。  
- 27 通过 **历史 token** 引入 **全局状态向量**，解决 Transformer 在分类任务上缺失 “记忆状态”。  
- 30 把 **自然语言指令** 融入时间序列编辑，突破属性向量的硬编码限制。  
- 42 的 **Differential Attention** 与 **PolyNorm** 则是 **网络层面** 的结构创新，兼顾 **大模型训练效率** 与 **推理质量**。

---

### 2️⃣  终身学习、模型合并与多任务适配  

| 序号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **2** *DisTaC* | 揭示模型合并中 **任务向量范数差异** 与 **源模型置信度低** 两大根本瓶颈，提出 **Distillation for Task vector Conditioning**（DisTaC）预调节任务向量。 | - 通过知识蒸馏调节 **norm** 与 **confidence**；<br>- 保持任务特定信息不被蒸馏稀释。 | 多任务 Benchmarks（Vision, NLP）上对比 **Task Arithmetic**、**MergeNet**，在带有不利特征的模型上实现 **+8%~+15%** 的性能提升。 |
| **3** *T2S: Tokenized Skill Scaling* | 通过 **参数 Token 化** 把 Transformer 的线性映射改写为 **跨注意力**，实现 **skill token** 的低成本扩展；加入 **language‑guided skill scaling** 进行跨任务知识迁移。 | - 只需 **8%** 可训练 token 即可在 **LIBERO** 三套任务上学习新技能；<br>- 在 **NBT**（新技能记忆）上实现 **1.0%** 的灾难性遗忘率。 | 在 **LIBERO** 持续学习基准上对比 **Fine‑tuning**、**L2‑regularization**、**EWC**，表现最优。 |
| **31** *ESM* | 为 **硬件感知 NAS** 提供统一的 **Surrogate Model** 框架，系统分析 **数据集生成、特征工程、模型结构** 对延迟/能耗预测精度的影响。 | - 在 GPU 目标上，结合 **层级特征**（算子、张量形状）与 **自适应采样**，实现 **≤5%** 的相对误差。 | 与 **NeuralPredictor、Tabular‑GP** 等基线对比，显著提升 **预测稳定性** 与 **样本效率**。 |

**共性**：三篇均聚焦 **如何在有限参数或数据下实现多任务/多技能的高效迁移**。  
- **DisTaC** 通过 **任务向量的后处理** 提升合并鲁棒性；  
- **T2S** 通过 **Token 化的参数空间** 实现 **可扩展的技能增长**；  
- **ESM** 则从 **硬件约束** 角度抽象 **性能代理模型**，为 NAS 提供 **跨平台统一评估**。

**区别**：  
- DisTaC 属于 **后训练** 处理，强调 **知识蒸馏**；  
- T2S 则在 **模型结构层面** 进行改变（cross‑attention），强调 **可扩容**；  
- ESM 更偏向 **系统层面**（数据管线、特征抽象），关注 **硬件‑模型协同**。

---

### 3️⃣  风险感知与元强化学习  

| 序号 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **4** *MARS* | 提出 **Meta‑Adaptive RL 框架**：异构多智能体 + 安全 Critic + 高层 Meta‑Adaptive Controller（MAC）实现 **风险感知的资产组合管理**。 | - 通过 **Safety‑Critic** 强制每个智能体在不同风险区间行动；<br>- MAC 按市场 regime 动态切换（牛市‑熊市）以最小化回撤。 | 在 **S&P500、MSCI、Nikkei** 等国际指数上实验，最大回撤下降 **≈30%**，波动率下降 **≈15%**，收益保持竞争水平。 |
| **5** *RSPO* | 针对 **LLM** 的 **Pass@k / Max@k** 评估指标，提出 **Risk‑Seeking Policy Optimization**，直接对这些 **风险‑偏好** 指标进行梯度优化，解决 “hitchhiking” 问题。 | - 推导 **闭式概率** 计算样本在 k 次抽样中成为最大/成功的概率；<br>- 设计 **无偏 gradient estimator**，兼容 **多响应嵌套**。 | 在 **Codex、ChatGPT‑like** 模型上进行 **code generation** 与 **reasoning** 任务，Pass@10 提升 **≈4%**，Max@10 提升 **≈3%**。 |
| **13** *Exploitation Is All You Need… for Exploration* | 通过 **环境结构**、**记忆** 与 **长时信用分配** 三要素，证明 **纯贪心** 目标即可自发产生 **信息探索** 行为。 | - 在 **多臂老虎机** 与 **时序网格世界** 中实验，对比 **intrinsic reward** 与 **随机噪声** 方法；<br>- 通过 **伪 Thompson Sampling** 解释长时信用分配的隐式探索。 | 发现若缺失结构或记忆，探索行为消失；但即使去掉 **长时信用**（只保留 1‑step TD），仍可出现探索。 |
| **18** *Is Exploration or Optimization the Problem for Deep RL?* | 引入 **实用性子最优估计器**（sub‑optimality estimator），量化 **优化瓶颈** 对深度 RL 性能的影响。 | - 通过 **经验回放** 采集的 **最佳轨迹** 与 **学习策略** 的表现差距，发现 **仅利用 30%‑33%** 的好经验。 | 在 **Atari、MuJoCo** 环境中对比 **PPO、SAC、TD3**，均出现类似差距，暗示 **优化难题** 并非仅是探索不足。 |
| **24** *UniExtreme* | 为 **极端天气** 预报构建 **通用基础模型**，核心模块 **Adaptive Frequency Modulation (AFM)** 与 **Event Prior Augmentation (EPA)** 捕捉 **频谱差异** 与 **层级驱动因子**。 | - AFM 用 **Beta‑distribution filter** 学习区域频谱差异；<br>- EPA 利用 **双层记忆融合** 注入区域极端事件先验。 | 在全球 **13** 类极端天气任务上（台风、暴雨、热浪等），对比 **GraphCast、Four
