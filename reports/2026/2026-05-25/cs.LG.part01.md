# 2026-05-25 · cs.LG · Part 1/1

> 论文数：115 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑25 **cs.LG** 当日研究动态报告  

> **报告原则**  
> - 全部内容直接取自论文摘要，未出现的结论不作推断。  
> - 专有名词、模型名称、数据集、算法保持原英文形式（不翻译）。  
> - 结构化呈现：**热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势**，每一小节均展开论述。  

---

## Ⅰ. 热点方向概览  

| 序号 | 热点方向 | 关键议题 | 关联论文（标题序号） |
|------|----------|----------|------------------------|
| 1 | **可解释模型的对抗安全** | Concept Bottleneck Models（CBM）在概念层面易受微扰 → 引入概念层攻击模型与鲁棒防御 | 1 |
| 2 | **时间序列与需求预测** | 多模型融合、特征选择、SHAP解释、进化算法优化 | 2 |
| 3 | **世界模型 / 预测架构** | 传统向量潜空间缺乏不确定性结构 → 单位矩阵密度模型、连续时间向量场 | 3, 11 |
| 4 | **LLM 代理故障定位与自动修复** | 步骤级因果归因、最小化对比修复、训练监督生成 | 4, 7, 50 |
| 5 | **可证化鲁棒性** | 利用预训练潜空间的近似 Gaussian mixture 结构，提供闭式证书 | 5 |
| 6 | **PDE 逆问题与神经算子** | 统一基准（PDEInvBench）、两阶段训练、连续时间流匹配 | 6, 11, 62 |
| 7 | **图神经网络异常检测** | 语义对齐的 Relational Fingerprint、特征对齐不足的批评 | 14 |
| 8 | **生物序列 / 病毒基因组基准** | NFMs 在病毒基因组任务的系统评测，评估生物理解与安全风险 | 8 |
| 9 | **多臂赌博（Bandits）与调度** | 考虑噪声的 Contextual MP‑MAB、免费探索的 regret‑saving 策略 | 9, 45 |
| 10 | **优化器与训练加速** | EMA‑Nesterov 的低噪声加速、Ada‑DIW 的投影梯度提升 | 10, 20 |
| 11 | **模型量化与低位表示** | STE‑free 量化、激活分布设计、残差‑free Transformer、混合 2‑D 编码 | 18, 52, 85, 107 |
| 12 | **持续学习与稀疏化** | 稀疏自动编码器特征蒸馏、稀疏化后可修复性诊断 | 22, 21 |
| 13 | **安全对齐、评估与元学习** | Rank‑instability、行为可信度三难、因果方法在 LLM 开发中的潜力 | 19, 40, 68 |
| 14 | **基准化与评估新框架** | 多模态、代码合并、图预训练、部署完整性、合规性基准 | 55, 67, 84, 71 |
| 15 | **大模型训练系统创新** | BigMac 打破计算‑内存 Pareto、数据调度的质量‑规模平衡、分层规划 | 16, 39, 58 |

---

## Ⅱ. 代表性工作细读  

### 1️⃣ 可解释模型的对抗安全  
**论文 1 – “When Interpretability Becomes a Liability: Adversarial Attacks on CBM Concept Layers”**  

- **核心贡献**：首次系统化展示 Concept Bottleneck Models（CBM）在概念瓶颈层的对抗脆弱性。  
- **攻击方法**：在输入像素上加入最小化扰动，使概念激活出现目标错误，从而导致整体误分类。  
- **理论分析**：提出概念空间鲁棒性度量，给出攻击成功的最小扰动范数下界。  
- **实验**：在 CUB‑200‑2011 数据集上，标准 CBM 的最小扰动范数仅 0.46，极易被攻击。  
- **防御方案**：SPECTRA（Semantic Perturbation‑based Concept Training for Robustness against Attacks），通过对概念激活的稳定性正则化，使最小扰动阈值提升至 >4 200，且分类准确率下降 ≤ 2.2%。  

**意义**：把可解释性的“中间层”视为全新攻击面，为解释性机器学习与对抗安全交叉研究打开了新方向。  

---

### 2️⃣ 时间序列与需求预测  
**论文 2 – “Electricity Consumption Forecasting: An Approach Using Cooperative Ensemble Learning with SHapley Additive exPlanations”**  

- **方法**：利用 LSTM、RF、SVR、XGBoost 四种基模型，结合 **SHAP** 进行特征筛选，再通过 **遗传算法（GA）** 与 **粒子群优化（PSO）** 调参。  
- **创新点**：提出 **Weaker Separator Booster（WSB）**，一种协同集成学习框架。  
- **实验**：在巴西联邦理工学院 IFPR 两所校区的 7 年历史数据上，WSB 达到 sMAPE 13.90%（Palmas） / 18.72%（Coronel Vivida）并显著降低 MAE。  
- **洞察**：滞后序列是关键特征，气候变量的影响相对有限。  

**价值**：展示了 **SHAP** 在时间序列特征解释中的实用性，并提供了在资源受限环境下的高效需求预测方案。  

---

### 3️⃣ 世界模型与预测架构  
**论文 3 – “UWM‑JEPA: Predictive World Models That Imagine in Belief Space”**  

- **技术要点**：在 Joint Embedding Predictive Architecture（JEPA）中，用 **密度矩阵（density‑matrix）** 作为潜在表示，并引入 **unitary predictor** 保证在盲 rollout 中保持谱不变。  
- **实验**：在 “hidden‑velocity indicator” 任务上，UWM‑JEPA 在 5 步前向模拟中保持 0.77 的准确率，而同规模的 LSTM‑JEPA 仅 0.53。  
- **发现**：在部分可观测环境中，潜在空间的几何结构与预测器的动力学决定了想象能力，单纯的上下文编码不足以保证可靠的推理。  

**关联工作**：论文 11（Autoregression‑Free Neural Operators）同样关注在 **潜在空间** 中避免传统的 **autoregressive** 误差累积，提出 **flow‑matching** 学习连续时间向量场。  

---

### 4️⃣ LLM 代理故障定位与自动修复  
**论文 4 – “CausalFlow: Causal Attribution and Counterfactual Repair for LLM Agent Failures”**  

- **框架**：把执行轨迹视为因果链，使用 **Causal Responsibility Scores（CRS）** 通过对每一步的反事实干预评估其对最终失败的贡献。  
- **修复生成**：对高危步骤生成 **最小编辑（minimal edit）** 以逆转失败，得到 (错误步骤, 修正步骤) 的对比对。  
- **两种使用方式**：  
  1. **测试时修复**：在推理期间即时纠正错误，行为漂移最小。  
  2. **训练时监督**：为离线偏好优化或奖励模型提供高质量对比监督。  
- **实验**：在四大基准（数学推理、代码生成、问答、医学检索）均实现 **高因果共识分数**，显著优于基于检索的启发式修复。  

**衍生工作**：  
- **论文 7 – “Not only where, But when: Temporal Scheduling for RLVR”** 引入 **时间调度**（逐步衰减 credit‑allocation 标准）提升 RLVR 中的策略熵与学习稳定性。  
- **论文 50 – “When Self‑Belief Misleads: Active Label Acquisition for RLVR”** 通过 **主动标签获取** 与 **CARE** 进行噪声‑感知的奖励估计，进一步提升 RLVR 在标注预算受限下的鲁棒性。  

---

### 5️⃣ 可证化鲁棒性的新思路  
**论文 5 – “Certified Robustness from Approximate Gaussian Mixture Structures in Pretrained Latent Spaces”**  

- **理论突破**：证明若预训练的 encoder 把输入映射到 **KL‑ε 接近** 的 Gaussian mixture，则 **证书鲁棒性** 可以“平滑下降”，并给出明确的误差界。  
- **实际贡献**：无需对数据分布作严格的 Gaussian mixture 假设，直接使用现有的预训练 encoder，即可在 **CIFAR‑10 / ImageNet** 上取得 **state‑of‑the‑art** 或 **竞争** 的证书准确率，且保持干净性能与低计算开销。  

**关联**：此工作与 **论文 18（JacQuant）**、**论文 85（InfoQuant）** 均在 **量化/鲁棒性** 的交叉点上提供 **理论/实践** 双重支撑。  

---

### 6️⃣ PDE 逆问题与神经算子  
**论文 6 – “PDEInvBench: A Comprehensive Dataset and Design Space Exploration of Neural Networks for PDE Inverse Problems”**  

- **数据集**：提供涵盖 **时间依赖** 与 **非时间依赖** PDE 的大规模数值解与对应参数，包含 **in‑distribution** 与 **out‑of‑distribution** 两类评估切分。  
- **设计空间实验**：  
  1. **优化方式**：监督 → 自监督 → 测试时训练。  
  2. **表示方式**：不同网络结构（CNN、Transformer、UNet）与 **条件方式**（直接拼接、FiLM、Hyper‑net）。  
  3. **尺度**：模型大小、数据规模两者的扩展效果。  
- **关键经验**：两阶段训练（先监督再基于 PDE 剩余项的测试时微调）显著提升精度；**导数特征**（PDE 的一阶/二阶导数）作为额外输入对效果有一致帮助；**多样化初始条件** 的增益大于参数范围的扩大。  

**后续工作**：  
- **论文 11 – “Autoregression‑Free Neural Operators for Time‑Dependent PDEs”** 提出 **AFNO**，利用 **flow‑matching** 在潜在空间学习连续时间向量场，避免传统的 autoregressive rollout 误差累积。实验表明在 6 大 PDE 上均优于基线。  
- **论文 62 – “Small Models, Strong Priors: Architectural Inductive Bias for Parameter‑Efficient Neural PDE Solvers”**（WaveLiT）进一步证明 **小模型 + 结构先验** 可匹敌上百倍规模的 foundation model。  

---

### 7️⃣ 图神经网络通用异常检测  
**论文 14 – “Rethinking Feature Alignment in Generalist Graph Anomaly Detection: A Relational Fingerprint‑based Approach”**  

- **问题诊断**：现有通用 GAD 方法只通过 PCA‑投影对齐特征维度，忽略 **特征语义**，导致负迁移。  
- **提出**：**Relational Fingerprint (ReFi)**，在原始特征空间上构造语义感知的指纹，捕捉上下文与结构异常线索。  
- **模型**：Transformer 编码器 + **SNR‑guided** 微调模块，实现对新图的零‑训练检测。  
- **结果**：在 14 个数据集上显著超越 SOTA。  

**关联**：**论文 42 – “Invariant‑Based Weight Sharing for Message Passing”** 通过 **图不变式** 进行权重共享，进一步提升 MPNN 的表达能力，也在 **subgraph counting** 与 **真实数据** 上取得竞争优势。  

---

### 8️⃣ 生物序列基准与安全风险  
**论文 8 – “ViroBench: Benchmarking Nucleotide Foundation Models on Viral Genomics Tasks”**  

- **基准**：首个系统化评估 **Nucleotide Foundation Models (NFMs)** 在 **病毒基因组** 任务的框架，覆盖 18 种情景、4 类任务（理解/生成）。  
- **发现**：  
  1. **跨谱系、时间漂移** 下的 **生物理解** 能力显著下降，说明模型的 **外推** 能力薄弱。  
  2. **生成任务** 中 **统计似然** 与 **生物功能有效性** 脱钩，潜在 **生物安全风险**。  
  3. **税onomic 多样性** 在预训练数据中比单纯的参数规模更关键；轻量模型在多样化数据上提升 **67.5%**。  
- **贡献**：提供可解释、诊断性的评估指标及 **公开数据/代码**（GitHub）。  

**安全意义**：对 **LLM 生成式生物序列** 的潜在滥用风险提供了评价基准，呼应 **论文 19（SafetyRepro）** 对对齐评估可靠性的担忧。  

---

### 9️⃣ 多臂赌博与免费探索  
**论文 9 – “A Context Augmented Multi‑Play Multi‑Armed Bandit Algorithm for Fast Channel Allocation in Opportunistic Spectrum Access”**  

- **创新**：将 **渠道噪声** 视作 **奖励函数扰动**，并使用 **信道状态信息（CSI）** 作为上下文，分别建模 **线性** 与 **非线性** 的噪声‑上下文相关性，推出两种 **指数指数索引（index）** 策略（线性‑模型 与 神经网络）。  

**论文 45 – “On the Benefits of Free Exploration for Regret Minimization in Multi‑Armed Bandits”**  

- **新模型**：**UFE‑KLUCB‑H**，两阶段：**UFE** 进行自由探索（log‑scale 预算），随后 **KLUCB‑H** 实现历史感知的 regret 最小化。  
- **理论**：在 **free‑exploration 预算 ≈ log(T)** 的 regime 下提供 **instance‑dependent** 上界，证明相较于无免费探索的策略 **严格更低** 的累计 regret。  
- **实验**：在多种合成环境中显示 **显著 regret 节省** 与 **接近最优** 的性能。  

---

### 🔟 优化器与训练加速
