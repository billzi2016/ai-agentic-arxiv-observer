# 2026-02-13 · cs.LG · Part 1/1

> 论文数：97 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑13 cs.LG 当日研究动态报告  

**总览**  
本日共收录 97 篇 cs.LG（机器学习）论文，涵盖 **序列建模、注意力/稀疏专家、强化学习、联邦学习、图神经网络、扩散/流动模型、可解释与安全、医学与时序预测、以及新型理论工具** 等多个热点。下面按照主题聚类，对同类工作先给出共性结论，再逐篇阐释核心贡献、方法细节、实验对象及意义，最后提炼值得关注的趋势与未来方向。

---  

## 1. 序列建模与非‑Attention 结构  

### 1.1 代表性工作  

| 论文编号 | 标题 | 核心贡献 | 方法亮点 | 任务/实验 |
|---|---|---|---|---|
| **[1]** | *A Theoretical Analysis of Mamba's Training Dynamics* | 首次对 **Mamba**（单层选择性状态空间模型）在有噪声、含无关特征的数据上提供 **非渐近** 的样本复杂度与收敛速率上界。 | 通过引入 **输入‑依赖 gating** 将特征筛选过程形式化，证明 gating 向量会自适应对齐与类别相关特征；采用 **majority‑voting 与 locality‑structured** 两种数据结构进行理论分析。 | 合成数据实验验证理论；对比 Transformer‑centric 解释，提供 SSM‑style 归纳偏置的理论依据。 |
| **[16]** | *HyperMLP: An Integrated Perspective for Sequence Modeling* | 将自回归注意力头重新诠释为 **上下文条件化的两层 MLP**，并据此推出 **HyperMLP / HyperGLU** 两种动态混合机制。 | 使用 **reverse‑offset（lag）布局** 把时间混合显式对齐；理论上给出表达能力上限；在参数预算相同的情况下，显著超越软max‑Attention 基线。 | 对标 Transformer、performer 等模型，在语言建模（WikiText‑103）和机器翻译任务上进行实验。 |

### 1.2 共性与趋势  
- **理论驱动的非‑Attention 结构**：Mamba 与 HyperMLP 均强调 **递归/混合 MLP** 可在特征筛选或上下文混合上取得与注意力相媲美的效果；两篇工作都在 **解释性** 与 **计算成本** 上提供了新的视角。  
- **特征‑选择机制与稀疏回归**：Mamba 的 gating 被证明等价于注意力的 “selective recurrence”，说明 **稀疏递归** 可能成为对抗大规模 Transformer 的新方向。  

---

## 2. 视觉‑语言模型（VLM）与多模态 LLM  

### 2.1 关键论文  

| 编号 | 题目 | 贡献 | 方法细节 | 实验 |
|---|---|---|---|---|
| **[2]** | *On Robustness and Chain‑of‑Thought Consistency of RL‑Finetuned VLMs* | 揭示 **RL‑微调** 在视觉推理基准上提升准确率的同时，导致 **视觉 grounding 脱钩**、Hallucination 增多以及 **CoT 一致性** 降低。 | 系统化的 **文本扰动**（误导性标题、错误 CoT）实验；提出 **faithfulness‑aware reward** 与 **对抗增强** 的组合。 | 开源 VLM（如 LLaVA）与闭源模型对比，展示闭源模型在鲁棒性上的优势。 |
| **[8]** | *AMPS: Adaptive Modality Preference Steering via Functional Entropy* | 通过 **实例感知诊断指标** 量化每个样本的模态信息贡献，实现 **细粒度、可调的模态偏好校正**。 | 引入 **功能熵** 作为信息度量；学习一个 **可微 scaling 模块** 在推理时自动调节 steering 强度。 | 在多模态推理基准（VQAv2、ScienceQA）上显著降低错误率，保持生成质量。 |
| **[5]** | *Constraint‑Rectified Training for Efficient Chain‑of‑Thought* | 提出 **CRT** 框架，通过 **reference‑guarded 约束优化** 实现 **推理长度‑准确率** 的动态平衡。 | 两阶段训练：① 最短可靠 CoT 发现；② 在固定长度预算下细化准确率；采用 **长度‑准确率约束** 替代经验式奖励。 | 在数学、代码生成等 CoT 基准上削减 30%~40% token 使用量，几乎不损失答案质量。 |
| **[45]** | *Extending confidence calibration to generalised measures of variation* | 将 **ECE** 推广至 **VCE**，用 **Shannon entropy** 与其他变异度量评估模型整体校准性。 | 在合成完全校准的预测上验证 VCE 随样本增大趋于 0，说明该度量在衡量整体分布校准方面更具鲁棒性。 | 代码开源，提供了对比实验与实现细节。 |

### 2.2 共性与趋势  
- **多模态偏好与视觉 grounding**：AMPS 与 RL‑Finetune 研究均说明 **视觉与语言信息的不对齐是当前开源模型的主要薄弱点**。  
- **推理过程（CoT）与效率**：CRT 与 VCE 关注 **推理长度、解释一致性与校准**，体现社区从单纯 **准确率** 向 **可解释性、成本与可靠性** 多维度评价转变。  
- **评估框架升级**：从传统的 **benchmark‑only** 到 **鲁棒性、faithfulness、校准** 的多元评估体系，预示未来模型对 **安全/可信** 需求将更高。

---

## 3. 强化学习、模型‑基 RL 与多智能体  

### 3.1 代表性工作  

| 编号 | 题目 | 贡献 | 方法 |
|---|---|---|---|
| **[3]** | *Bench‑MFG* | 首个 **Mean‑Field Game（MFG）** 统一基准，提供 **问题类别（无交互、单调、潜在、动力耦合）** 与 **MF‑Garnets 随机实例生成**；系统评估多种 RL‑MFG 算法，包括 **MF‑PSO**（黑盒可利用性最大化） | 基准代码公开，促进 MFG‑RL 方法的可重复实验。 |
| **[4]** | *Multi‑Agent Model‑Based RL with Joint State‑Action Learned Embeddings* | 将 **变分自编码器 + SALE（State‑Action Learned Embedding）** 融入想象 roll‑out 中，实现 **跨智能体的统一表征** 与 **高效规划**。 | 在 StarCraft II、MuJoCo‑MA、Level‑Based Foraging 上取得显著提升。 |
| **[23]** | *Unifying Model‑Free Efficiency and Model‑Based Representations via Latent Dynamics* | 提出 **ULD**：在潜在空间中强制 **线性价值**，实现 **模型‑Free 与 Model‑Based 的优势融合**，无需显式规划。 | 在 80 个 Gym、DeepMind‑Control、Atari 环境上与专门模型相匹配或超越。 |
| **[35]** | *Hierarchical Successor Representation for Robust Transfer* | 引入 **HSR** 通过 **时间抽象 + NMF** 产生 **策略无关的稀疏表示**，有效支撑跨任务快速迁移与高效探索。 | 在多段式迷宫、ProcGen 等大规模环境中验证。 |
| **[41]** | *Amortized Reasoning Tree Search* | 通过 **Flow Matching** 将验证器的概率流估计用于 **Decoupled proposal/decision**，在 MATH-500 上实现 **无微调** 的 74.6% Pass@16，克服 **Normalization Squeeze** 病灶。 |
| **[55]** | *TCRL* | 针对 **temporally‑coupled 对手扰动** 设计 **Worst‑case‑perceived cost** 与 **双约束防御**，提升 **安全约束 RL** 在连续扰动下的鲁棒性。 |
| **[62]** | *Bus‑Conditioned Zero‑Shot Trajectory Generation* | 将 **任务向量算术** 与 **公交时刻表** 融合，实现在目标城市 **零样本轨迹生成**，并提供 **任务向量迁移** 的理论稳定性分析。 |
| **[70]** | *FlashSchNet* | 在 **GNN‑MD**（分子动力学）层面实现 **I/O‑aware** 加速，四大 “flash” 技术将 GPU 内存访问次数降低 6‑8 倍，实现 1 ns/天 级别的模拟吞吐。 |
| **[72]** | *Learning to Approximate Uniform Facility Location via GNN* | 将 **近似算法原理** 嵌入 **可微图神经网络**，在保持 **近似保证** 的前提下提升实际性能。 |
| **[76]** | *Why is Normalization Preferred?* | 给出 **Heavy‑tailed 噪声** 环境下 **归一化 vs 剪裁** 的最坏情况复杂度对比，解释归一化在大规模训练中的经验优势。 |

### 3.2 共性与趋势  
- **统一框架与理论保障**：Bench‑MFG、UL​D、HSR、MF‑PSO 等致力于 **统一评估/统一表示**，并提供 **收敛/近似保证**，表明 RL 社区正从经验驱动转向 **形式化、可验证** 的方法论。  
- **模型‑基与模型‑自由的融合**：ULE 通过 **潜在线性化价值** 把两派的优势合二为一；Multi‑Agent MBRL 用 **SALE** 将想象与真实执行紧密耦合，进一步缩小 **样本效率** 与 **规划质量** 的差距。  
- **安全、约束与鲁棒性**：TCRL、VI‑CuRL、VI‑CuRL（见 4）等聚焦 **对手扰动、约束满足与梯度方差** 等实际部署难点，显示 **安全/约束 RL** 正在成为独立子领域。  

---

## 4. 大模型稀疏专家（MoE）与专家专化  

| 编号 | 题目 | 关键发现 | 改进方法 |
|---|---|---|---|
| **[10]** | *SD‑MoE* | 通过 **谱分解** 观察到专家参数/梯度在 **低秩主导子空间** 上高度对齐，导致 **专家功能重叠**。 | **Spectral‑Decoupled MoE** 在参数与梯度空间上进行分离，增强专家间的谱差异。 |
| **[13]** | *Multi‑Head Attention as a Source of Catastrophic Forgetting in MoE Transformers* | 归因 **多头注意力** 产生的 **路由输入冲突**（高 $N_{eff}$）导致 **遗忘**；提出 **MH‑MoE** 进行 **head‑wise routing**。 | 实验在 TRACE 连续学习基准上显著降低 BWT。 |
| **[25]** | *SLA2* | 通过 **可学习路由器 + 学习比例** 替代原始 **阈值分配**，并加入 **量化感知微调**（QAT）实现 97% 稀疏度、18.6× 加速。 | 兼容视频扩散模型，保持生成质量。 |
| **[30]** | *QTabGAN* | 首个 **混合量子‑经典 GAN** 用于 **表格数据合成**，利用量子电路的高维表达能力。 | 在分类/回归基准上相对传统 GAN 提升至 54% 以上。 |
| **[31]** | *Physics‑Informed Laplace Neural Operator* | 将 **LNO** 与 **物理残差** 相结合，加入 **虚拟输入** 与 **时序因果权重**，在小样本 PDE 预测上显著提升。 |
| **[34]** | *Adaptive Structured Pruning for TSC* | 通过 **实例稀疏损失 + 全局激活分析** 自动确定剪枝比例，实现 InceptionTime、LITETime 在 UCR 128 数据集上的 58%‑75% 参数压缩。 |
| **[59]** | *Diverging Flows* | 在 **Flow Matching** 中加入 **异常传输惩罚**，实现离线检测 **外插**（extrapolation）而不牺牲预测质量。 |
| **[66]** | *R‑Diverse* | 通过 **记忆惩罚** 与 **技能感知多样性度量**，缓解 **Self‑Play** 中的 **Diversity Illusion** 病灶，持续提升多轮数学/推理任务。 |
| **[71]** | *Quantization‑Robust LLM Unlearning via LoRA* | 将 **LoRA** 用作 **隐私擦除** 的适配层，保证在 **4‑bit 量化** 环境下仍保留显著的未学习效果。 |
| **[74]** | *The Speed‑up Factor* | 为 **主动学习** 引入 **多迭代效率指标**，提供“相当于随机采样所需样本比例”的直观度量。 |
| **[84]** | *γ‑weakly θ‑up‑concavity* | 开发统一的 **非凸函数上界线性化** 框架，统一 **DR‑submodular** 与 **OSS** 的近似理论，拓宽 **组合优化** 的可分析范围。 |

### 4.1 共同点与趋势  
- **光谱视角**（SD‑MoE）首次从 **参数/梯度的谱分布** 解释 MoE 失效；随后提出 **谱解耦** 方案，标志着 **理论驱动的专家专化** 正在兴起。  
- **路由机制的细粒度化**（MH‑MoE、SLA2）和 **层/头部选择** 成为提升 **忘记抑制** 与 **计算效率** 的主流手段。  
- **跨模态/跨域适配**：AMPS、R‑Diverse、QTabGAN 等展示 **实例感知**、**任务向量算术** 与 **量子增强** 正在被用于解决 **偏好、鲁棒性和数据稀缺** 的根本问题。  

---

## 5. 联邦学习、分布式协同与隐私  

| 编号 | 题目 | 亮点 |
|---|---|---|
| **[11]** | *Fractional Order Federated Learning for BEV Energy Modeling* | 引入 **非整数阶局部优化 + 粗糙度感知近端正则**，提升在 **车辆能源预测** 场景下的收敛稳定性。 |
| **[20]** | *Efficient Personalized Federated PCA* | 通过 **ℓ₁ + ℓ₂,₁ 正则** 与 **Manifold ADMM** 实现 **IoT 异构异常检测** 的 **个性化** 与 **鲁棒** 融合。 |
| **[49]** | *Towards Uncertainty‑Aware Federated Granger Causal Learning* | 给出 **闭式协方差递推** 与 **谱半径收敛条件**，实现 **因果边缘的置信区间** 估计。 |
| **[58]** | *Quantization‑Aware Collaborative Inference* | 为 **嵌入式体感 AI** 推导 **量化失真上/下界**，并在 **延迟
