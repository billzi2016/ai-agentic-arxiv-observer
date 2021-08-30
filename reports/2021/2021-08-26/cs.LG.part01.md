# 2021-08-26 · cs.LG · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑08‑26 机器学习（cs.LG）每日研究动态报告**  
*共 33 篇论文，覆盖生成模型、强化学习安全、图神经网络、可解释性、联邦学习、时间序列、神经架构搜索等多个前沿方向。以下内容全部依据摘要撰写，未加入任何推断或捏造。*  

---

## 1️⃣ 生成模型与高效采样  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|---|------|----------|----------|-----------|
| **1** | **Bilateral Denoising Diffusion Models** | 提出 **BDDM**，在 **仅 3–16 步** 内即可生成与传统 DDPM（1000 步）同等甚至更好的样本，实现 **62×** 采样加速。 | 采用 **双向建模目标**：前向过程由 **score network** 参数化，逆过程由 **scheduling network** 参数化；推导出比标准 ELBO 更紧的下界作为训练目标。 | 在公共图像生成基准上，使用 16 步即可获得与 1000 步 DDPM 相当的 FID，且可直接对已有 DDPM 进行噪声调度优化。 |
| **15** | **Disentangled Generative Models for Robust Prediction of System Dynamics** | 将 **系统参数** 视为生成过程的因素变量，使用 **监督式 disentanglement** 与 **因果 factorization** 将其从动力学中分离，实现对 **未见域参数** 的鲁棒预测。 | 在 **VAE** 基础上加入 **domain‑factor 分离层**；在相空间和视频序列两类动力学任务上进行 OOD 测试。 | 在视频序列预测中，解耦模型显著降低长时预测误差；在相空间任务中对未出现的参数组合保持高精度。 |
| **4** | **Latent Space Energy‑Based Model of Symbol‑Vector Coupling for Text Generation and Classification** | 构建 **latent‑space EB prior**，通过 **continuous‑latent ↔ one‑hot symbol** 耦合，实现 **无监督/半监督** 两种学习模式下的高质量文本生成与类别判别。 | 同时学习 **generator、inference network、symbol‑vector coupling**；引入 **信息瓶颈正则** 促使潜在向量保留对类别有辨别力的特征。 | 在多个文本数据集上，生成文本在 **质量、 diversity、可解释性** 上均优于纯生成模型；分类准确率在无标签情形下亦能达到竞争水平。 |

### 趋势点评  
- **采样步骤大幅压缩**：从千步到十几步的跨越表明，生成模型正进入 **实时或交互式** 应用的可行阶段。  
- **语义‑连续潜在空间耦合** 与 **因素分离** 成为提升 **OOD 鲁棒性** 与 **可解释性** 的重要思路。  

---

## 2️⃣ 强化学习的安全、隐私与探索机制  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|---|------|----------|----------|-----------|
| **6** | **Adaptive Control of Differentially Private Linear Quadratic Systems** | 首次在 **非表格**（连续）RL 环境下提供 **差分隐私** 保障，提出 **PRL** 算法，实现 **子线性 regret**。 | 将 **线性二次 (LQ) 系统** 与 **自适应控制** 相结合；采用 **隐私噪声** 注入的 **噪声调度**，并给出隐私成本上界 \(\mathcal{O}\!\big(\frac{\ln(1/\delta)^{1/4}}{\epsilon^{1/2}}\big)\)。 | 在模拟 LQ 环境中验证了 regret 与隐私参数的理论关系，且与非隐私基线性能相差不大。 |
| **12** | **Model‑based Chance‑Constrained Reinforcement Learning via Separated Proportional‑Integral Lagrangian** | 引入 **SPIL**（比例‑积分 Lagrangian）框架，解决 **chance‑constrained RL** 中的 **振荡** 与 **过度保守** 两大痛点。 | 将 **惩罚权重** 看作 **控制输入**，安全概率视为 **控制输出**；通过 **比例‑积分分离** 限制积分累计，且 **基于模型** 计算安全概率梯度提升训练效率。 | 在 **车距跟随仿真** 与 **真实机器人导航** 两个任务上，显著降低策略的安全概率波动，同时保持或提升成功率。 |
| **18** | **When should agents explore?** | 探索行为从 **单一单调** 迁移到 **模式切换（mode‑switching）** 的新视角，提出 **两模探索** 在 **亚回合（sub‑episodic）** 级别的切换机制。 | 通过 **自适应触发信号** 与 **稳健的切换策略** 实现探索模式的快速切换；避免了传统方法的超参数调节负担。 | 在 **Atari** 基准上使用两模探索，取得了显著的分数提升并提供了细粒度的行为分析。 |

### 趋势点评  
- **安全约束与隐私保护** 正在向 **模型层面** 渗透，理论上提供明确的 **regret‑privacy** 权衡。  
- **探索策略的多模化** 越来越受到关注，暗示未来的 RL 可能更加类似 **生物的探索-利用切换**，而非固定的 ε‑greedy 或噪声注入。  

---

## 3️⃣ 图神经网络、知识图谱与推荐系统  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|---|------|----------|----------|-----------|
| **8** | **GNNSampler: Bridging the Gap between Sampling Algorithms of GNN and Hardware** | 提出统一的 **GNNSampler 编程模型**，并通过 **数据局部性** 优化，缩短大图 GNN 训练的 **显存访问开销**。 | 对多种采样算法（如邻居采样、层采样）抽象为统一流程；实现 **局部性感知** 的缓存/预取策略。 | 在 **大规模图**（如 Ogbn‑Products）上，训练时间比原始实现提升 **30%‑50%**，且精度保持不变。 |
| **19** | **When Do Contrastive Learning Signals Help Spatio‑Temporal Graph Forecasting?** | 系统化研究 **对比学习** 在 **STG 预测** 中的增益，提出 **节点层/图层两类对比任务** 与 **四种数据增强**（结构、时间、频率、噪声）。 | 基于 **joint‑learning** 框架，将对比损失与预测损失共同训练；使用 **语义过滤负样本** 的规则提升对比效果。 | 在多个 STG 基准（如 METR‑LA、PEMS‑BAY）上， **图层对比 + joint‑learning** 达到 **+3%‑5%** 的 MAE 改进。 |
| **20** | **DSKReG: Differentiable Sampling on Knowledge Graph for Recommendation with Relational GNN** | 在 **KG‑驱动的推荐** 中引入 **可微采样**，学习 **交互项的相关性分布**，并与 **Relational GNN** 联合优化。 | 通过 **soft‑sampling** 机制，使采样过程可梯度传播；针对 **节点度不均** 与 **噪声交互** 进行专门建模。 | 在公开 KG‑推荐数据集上，显著超越 **KGAT、KGIN** 等最先进方法，点击率提升 **5%‑8%**。 |

### 趋势点评  
- **硬件感知的采样** 与 **可微采样** 正在成为提升 **大规模 GNN** 与 **KG 推荐** 效率的关键技术。  
- **对比学习** 已从图像/文本扩展至 **时空图**，但 **图层对比**（而非节点层）更能捕获全局结构信息。  

---

## 4️⃣ 长尾分布、噪声标签与稀疏学习  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|---|------|----------|----------|-----------|
| **7** | **Robust Long‑Tailed Learning under Label Noise** | 首次系统研究 **长尾分布 + 标签噪声** 的共存问题，提出 **\algo** 框架：基于 **距离度量** 的 **原型噪声检测** + **软伪标签**（label smoothing + 多样化猜测）。 | 通过 **原型距离** 判断噪声样本；兼容 **半监督学习** 进一步提升泛化。 | 在多种 **长尾 + 噪声** 基准上，比 **DivideMix** 提高 **3%** 以上的测试精度；代码即将开源。 |
| **9** | **Machine Unlearning of Features and Labels** | 首个支持 **大规模特征/标签** 彻底删除的 **机器学习模型** 方法，基于 **影响函数** 给出 **闭式参数更新**。 | 对 **强凸** 损失提供 **可证明的 unlearning** 保证；对 **非凸** 损失通过实验验证 **显著加速**（比重新训练快数十倍）。 | 在 **Logistic Regression** 与 **深度网络** 上演示了对敏感特征/标签的快速删除，满足 GDPR 等法规要求。 |
| **3** | **A New Interpolation Approach and Corresponding Instance‑Based Learning** | 提出 **ADB 插值** 与 **基于插值的实例学习**，强调 **高维并行**、**隐式距离加权** 与 **可解释性**。 | 采用 **“求和‑乘‑差”** 公式实现高维插值；将其直接用于 **实例分类**，兼具 **数学严谨性** 与 **大数据并行**。 | 在若干公开数据集上实现 **高效、低误差** 的分类；被视为 **wide learning**（宽学习） 与 **深度学习** 的互补。 |

### 趋势点评  
- **长尾 + 噪声** 共同出现时，传统的 **小损失筛选** 失效，需要 **全局原型** 与 **距离度量** 的新型检测机制。  
- **机器抹除（unlearning）** 正从 **单点样本** 向 **特征/标签整体** 扩展，影响函数成为实现 **闭式更新** 的核心工具。  

---

## 5️⃣ 可解释性、对抗鲁棒性与安全评估  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|---|------|----------|----------|-----------|
| **13** | **Scalable and Modular Robustness Analysis of Deep Neural Networks** | 引入 **模块化块摘要（Block Summarization）**，在 **DeepPoly** 框架上实现 **BBPoly**，显著提升大规模网络的鲁棒性验证效率。 | 将网络划分为 **块**，对每块生成 **摘要** 再进行整体分析；CPU 实现对 **百万神经元** 网络 **≤1h** 完成一次输入的验证。 | 在 **SkipNet、ResNet** 等网络上保持 **相似精度**，且验证时间比 DeepPoly 快 **10–40 倍**。 |
| **14** | **Why Adversarial Reprogramming Works, When It Fails, and How to Tell the Difference** | 给出 **一阶线性模型**，解释 **对抗重编程** 成功的关键是 **平均输入梯度大小** 与 **输入维度**。 | 通过 **梯度对齐度** 与 **维度** 两个因素，构建可预测成功率的 **理论指标**；在 **14** 个任务上验证相关性。 |
| **16** | **A Hierarchical Assessment of Adversarial Severity** | 首次从 **语义层级** 角度度量对抗攻击的 **严重性（Severity）**，并提出 **层级攻击** 与 **层级课程训练**。 | 在 **iNaturalist‑H** 数据集上设计 **层级攻击**（利用标签树结构），并通过 **层级课程** 提升模型对高层错误的抵抗力。 | 通过层级防御，整体 **Robustness** 提升 **1.85%**，**Severity** 降低 **0.17**（平均）。 |
| **26** | **Understanding the Logit Distributions of Adversarially‑Trained Deep Neural Networks** | 通过 **logit 统计** 揭示 **AT** 网络的三个关键特征：**max logit**、**logit gap**、**非最大 logit 排序**。 | 给出 **理论证明** 说明 AT 会压缩最大 logit 与 gap；实验展示 **高置信度/低置信度** 样本分布差异。 | 在多个数据集上通过 **蒸馏实验** 证明 **非最大 logit 信息** 对保持鲁棒性至关重要。 |
| **29** | **Towards Self‑Explainable Graph Neural Network** | 提出 **自解释 GNN** 框架，直接在预测时返回 **K 最近标记节点**，兼顾 **节点相似度** 与 **局部结构相似度**。 | 引入 **可解释相似度模块**，在训练阶段即学习解释；无需事后解释
