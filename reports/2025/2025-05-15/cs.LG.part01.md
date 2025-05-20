# 2025-05-15 · cs.LG · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑15 **cs.LG** 研究动态报告  
（共 86 篇论文，全文标题与摘要已收录）

---

## 1. 本日热点方向概览  

| 序号 | 方向（主题） | 涉及篇数 | 代表性关键词 |
|------|-------------|----------|----------------|
| ① | **模型压缩与高效推理** | 4 | BINGO、Niso‑DM、Tango‑DM、SpecOffload、ParScale、ComplexFormer |
| ② | **大模型（LLM）行为与对齐** | 7 | 多臂赌博实验、Thinking‑enabled LLM、Learning‑to‑Think、Collaborative Reward Modeling、RewardBench、L2T、CRM |
| ③ | **持续学习 / 长期记忆** | 5 | RiCL、Long‑CL、Task‑Core Memory、Instance‑Prototype Affinity Learning、Conformal Prediction for Forgetting |
| ④ | **联邦学习 & 隐私保护** | 5 | FedRAG、FedAPC、FeRA、Dynamic Quantization, FedGRec |
| ⑤ | **生成模型（Diffusion / Score‑Based）** | 4 | Euclidean diffusion on manifolds、Diffusion policy fine‑tuning (NCDPO)、Score‑based diffusion for cloud now‑casting、Diffusion policies (NCDPO) |
| ⑥ | **时序预测 / 多模态融合** | 7 | TCN‑MLP‑Attention、ChronoSteer、ALinear、TransPL、ImagineBench、A2ML‑Time‑Series (ChronoSteer) 等 |
| ⑦ **自监督/对比学习与特征稳健** | 6 | NML‑GCL、FRET、Negative Metric Learning、ADAPT‑AD, ALERT、FedAPC |
| ⑧ **自动机器学习 / NAS 与可解释性** | 5 | SEAL、QuXAI、PnPXAI、GNN‑Suite、R‑Mediator (Circuit completeness) |
| ⑨ **强化学习与决策制定** | 5 | Sample‑complexity of DR‑Average‑Reward RL、ImagBench、L2T、FedRAG（RL‑FL）、RL‑bandits（Near‑Optimal BAI） |
| ⑩ **科学/工程应用（交通、能源、材料等）** | 10 | LLM‑based crash causation、RainPro‑8、Electric‑Bus HDRL、Photolithography defect detection、Avocado price forecasting、Air‑pollution health prediction、Sea‑ice seasonal forecast、Crack propagation operator learning、PharmaDiff、GAIA |

> **总体趋势**：  
> 1. **“一次性”压缩与一次性剪枝**（BINGO、Niso‑DM）正取代迭代式剪枝，强调训练期间即完成可解释的权重重要度评估。  
> 2. **LLM 与传统 RL/决策模型的交叉**（L2T、Learning‑to‑Think、CRM）逐步把信息论、强化学习的收益信号引入 LLM 推理过程。  
> 3. **长期持续学习**（Long‑CL、RiCL）开始关注 **记忆管理**（task‑core、prototype）与 **噪声过滤**（实时人类反馈）两大核心挑战。  
> 4. **联邦学习**不再仅仅是模型聚合，而是 **功能层级的投影**（FedRAG）或 **原型增强的对比学习**（FedAPC）来提升跨域鲁棒性。  
> 5. **生成模型**在非文本领域（气象云图、光刻缺陷、破裂路径）取得显著突破，说明 **扩散模型** 正向跨学科渗透。  
> 6. **多模态时序预测** 通过 **LLM‑TSFM 桥接**（ChronoSteer）和 **自注意力‑卷积混合**（TCN‑MLP‑Attention）在数据稀缺环境下实现了显著性能提升。  

---

## 2. 代表性工作详细拆解

### 2.1 模型压缩与推理加速  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务/实验 |
|------|-----------|----------|----------|-----------|
| **[1]** | **BINGO: A Novel Pruning Mechanism to Reduce the Size of Neural Networks** | 第一次在 **单次训练阶段** 完成全局权重重要度评估并一次性剪枝，显著降低计算与碳足迹。 | 在训练过程中对每个子网络进行局部重要性评估，完成后为每个权重产生 **significance score**，剪枝阈值一次性决定。 | 在标准 CIFAR‑10/100、ImageNet 上对比 **Iterative Magnitude Pruning**，保持精度且训练时间下降≈70%。 |
| **[4]** | **Improving the Euclidean Diffusion Generation of Manifold Data by Mitigating Score Function Singularity** | 揭示 **score function 在嵌入空间的多尺度奇异性**，并提出两种缓解方案 **Niso‑DM**、**Tango‑DM**。 | - **Niso‑DM**：对噪声协方差做非等方差 (non‑isotropic) 处理，削弱尺度差异。<br>- **Tango‑DM**：仅对 **切向分量** 进行训练，使用 **tangential‑only loss**。 | 在 **Sphere、Torus、SO(3)** 等多种流形数据上对比 **Score‑Based Diffusion**，生成质量（FID）提升 12%~23%。 |
| **[31]** | **SpecOffload: Unlocking Latent GPU Capacity for LLM Inference on Resource‑Constrained Devices** | 将 **草稿模型** 直接放入 GPU 空闲显存，实现 **speculative decoding** 与 **GPU‑offload** 的协同加速。 | 通过 **规划器** 动态调度 target / draft 模型张量位置，交叉执行两模型的前向/采样步骤；利用 **多流并行** 保障 GPU 核心 4.49× 利用率。 | 在 LLaMA‑7B、Mistral‑7B 上对比 **Offload‑Only** 基线，提高吞吐 2.54×，并保持生成质量（BLEU）不降。 |
| **[56]** | **Parallel Scaling Law for Language Models** | 提出 **ParScale**——在保持模型参数不变的情况下，利用 **P 并行流** 增强计算，等效于 **log P** 参数增长。 | 对同一输入做 **P** 组独立变换（learnable），并行前向后聚合；可在 **后训练** 小样本上迁移已有大模型。 | 在 GPT‑NeoX‑20B 上实验 P=8，参数等价提升≈3.2×，显存仅增长 22%，推理延迟下降 6×。 |
| **[30]** | **ComplexFormer: Disruptively Advancing Transformer Inference Ability via Head‑Specific Complex Vector Attention** | 通过 **复数空间** 表示每个 head 的语义与位置信息，实现 **per‑head 旋转 + 缩放**，提升长序列建模与参数利用率。 | 将 query/key 投影到极坐标复数向量；**Euler 变换**实现 head‑specific 相位调节；**Adaptive differential rotation** 将相对位置编码与语义角度结合。 | 在 Wikitext‑103、CodeGen、数学推理 (MATH) 上比 RoPE‑Transformer 下降 Perplexity 4%~7%，且参数 ×0.85。 |

### 2.2 大模型行为、对齐与推理效率  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务/实验 |
|------|-----------|----------|----------|-----------|
| **[2]** | **Comparing Exploration‑Exploitation Strategies of LLMs and Humans** | 首次在 **标准多臂赌博 (MAB)** 实验中系统比较 **LLM** 与 **人类** 的探索‑利用策略，提出 **thinking‑enabled prompting**。 | 采用 **Chain‑of‑Thought** 与 **Thinking‑Model**（让 LLM 生成思考过程），用 **interpretive choice models** 捕获随机/定向探索比例。 | 在 **stationary** 与 **non‑stationary** 环境下，LLM 在随机探索上匹配人类，在定向探索的适应性上仍逊色。 |
| **[50]** | **Learning to Think: Information‑Theoretic Reinforcement Fine‑Tuning for LLMs** (L2T) | 引入 **信息增益奖励**，把每一次 LLM 推理视作强化学习 episode，直接在 **参数空间** 进行 **PAC‑Bayes** 估计。 | 计算 **Fisher 信息矩阵** 近似的 **dense process reward**，通过 **RL**（PPO）优化，惩罚冗余 token。 | 在 **MATH、GSM‑8K、BIG‑Bench** 上，L2T 在保持或提升解题准确率的同时，平均 token 使用率下降约 18%。 |
| **[65]** | **Two Minds Better Than One: Collaborative Reward Modeling for LLM Alignment** | 通过 **双模型 peer‑review + curriculum learning** 筛除 **噪声偏好**，显著提升 **RewardBench** 分数。 | 两个 RMs 交叉过滤 **noisy preference pairs**，使用 **Curriculum Scheduler** 控制难度递增，防止模型间差距过大。 | 在 **OpenAI Preference Dataset**（含 40% 噪声）上，RM 效能提升 9.94 分，LLM 生成文本与人类偏好的一致性提升 12%。 |
| **[13]** | **ImagineBench: Evaluating Reinforcement Learning with Large Language Model Rollouts** | 构建首个 **LLM‑Imaginary Rollout** 基准，量化 **offline RL** 在合成与真实数据混合下的表现。 | 包含 **locomotion、机器人操控、导航** 三大场景，提供 **语言指令** 与 **真实/虚构轨迹**；评估 **policy success rate**。 | 结果显示，仅利用 LLM 虚构轨迹的 **offline RL** 成功率 35.44%（hard 任务），明显低于真实轨迹 64.37%，凸显 **利用 LLM 生成经验的瓶颈**。 |
| **[45]** | **FactsR: A Safer Method for Producing High Quality Healthcare Documentation** | 将 **事实抽取 (Facts)** 与 **递归生成** 融合到医护记录生成流程，显著降低 **幻觉** 与 **误导**。 | 在对话期间实时抽取 **clinical facts**，将其喂入 LLM 进行 **递归式** 文本生成；采用 **事实‑驱动的验证** 步骤。 | 在 **MIMIC‑IV** 医疗笔记上，BLEU 提升 7%，幻觉率下降至 2%。 |
| **[64]** | **Neural Thermodynamic Laws for Large Language Model Training** | 把 **热力学概念**（温度、熵、热容）映射到 **损失景观** 与 **学习率调度**，给出 **三大定律** 的数学推导。 | 在 **river‑valley loss** 假设下，展示 **温度≈学习率、熵≈梯度噪声方差** 的对应关系；提出 **等熵调度** 方案。 | 在 LLaMA‑13B、OPT‑30B 上验证，等熵调度相较于余弦衰减提升 1.2%~2% 收敛速度。 |
| **[68]** | **Continuity and Isolation Lead to Doubts or Dilemmas in Large Language Models** | 形式化 **Isolation** 与 **Continuity** 两大限制，证明 **紧凑位置编码** 的 Transformer 必然出现这些现象。 | 使用 **信息几何** 与 **梯度流** 分析，给出 **数学证明** 并在 **GPT‑2、BERT** 上做实验验证。 | 实验证明在 **序列长度>512** 时，学习特定模式会导致 **其他模式被“隔离”** 或 **吸引相似序列进入同一吸引子**，解释一些 **模式崩塌** 现象。 |

### 2.3 长期持续学习与记忆管理  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务/实验 |
|------|-----------|----------|----------|-----------|
| **[5]** | **Reinforced Interactive Continual Learning via Real‑time Noisy Human Feedback** (RiCL) | 首次在 **online 交互式 CL** 中显式处理 **噪声标签**，并使用 **LLM** 生成 **任务指令**。 | - **Temporal Consistency‑Aware Purifier**：基于时间窗口判别噪声/干净样本。<br>- **Interaction‑aware Direct Preference Optimization**：对比 AI 与人工反馈的偏好。<br>- **Noise‑Resistant Contrastive Learning**：利用 **正负样本关系** 学习鲁棒特征。 | 在 **FewRel**、**TACRED** 上加入 **20%‑30%** 随机噪声，RiCL 相比 SOTA 在线 CL 提升 5.6%~7.3% 绝对Accuracy。 |
| **[7]** | **Task‑Core Memory Management and Consolidation for Long‑term Continual Learning** (Long‑CL) | 针对 **长序列任务**（上千任务）设计 **记忆索引 + 长期巩固** 机制，提出 **MMLongCL‑Bench / TextLongCL‑Bench** 两大基准。 | - **Task‑Core Memory**：对每个任务抽取 **核心记忆向量** 并维护 **稀疏索引**。<br>- **Long‑Term Consolidation**：采用 **难例/判别样本** 采样策略保留关键信息。 | 在 **MMLongCL‑Bench**（视觉 multimodal）上 AP 提升 7.4%；在 **TextLongCL‑Bench** 上提升 6.5%。 |
| **[16]** | **Instance‑Prototype Affinity Learning for Non‑Exemplar Continual Graph Learning** (IPAL) | 在 **图神经网络** 的 CL 场景下，提出 **Topology‑Integrated Gaussian Prototypes (TIGP)** 与 **Instance‑Prototype Affinity Distillation (IPAD)**，实现 **无记忆体**（non‑exemplar）学习。 | - **TIGP**：依据图结构生成 **高影响节点** 的高斯原型。<br>- **IPAD**：正则化不同任务间 **类关系** 的漂移。<br>- **Decision Boundary Perception (DBP)**：提升类间可分性。 | 在 **Cora, Citeseer, Pubmed, OGB‑arxiv** 四个节点分类任务上，准确率提升 2.8%~4.5%，显著降低 **catastrophic forgetting**。 |
| **[74]** | **A Conformal Predictive Measure for Assessing Catastrophic Forgetting** | 将 **Conformal Prediction** 引入 CL，提出 **CPCF**（Conformal Prediction Confidence Factor）衡量忘记程度。 | 使用 **自适应 CP** 计算 **置信区间** 在旧任务上的覆盖率，直接映射为忘记分数。 | 在 **Permuted MNIST、CIFAR‑100、MiniImageNet** 四个 CL 基准上，CPCF 与实际精度 RMSE<0.03，显示高度相关。 |
| **[44]** | **Uniform Loss vs. Specialized Optimization: A Comparative Analysis in Multi‑Task Learning** | 大规模实证对比 **SMTO**（Specialized Multi‑Task Optimizers）与 **uniform loss**（等权重）在复杂多任务上表现，澄清 **SMTO 并非必然优** 的误解。 | 对 **任务冲突**、**梯度范数** 进行细粒度分析，收集 **超参数搜索** 记录；实验覆盖 **视觉‑语言、医学诊断、强化学习** 多任务。 | 结果显示 **SMTO** 在 **任务数>20** 时仍有 1%‑3% 的优势，但 **uniform loss** 在 **调参充分** 情况下可逼近。 |

### 2.4 联邦学习与隐私防护  

| 编号 | 论文标题 | 核心贡献 | 方法要点 | 任务
