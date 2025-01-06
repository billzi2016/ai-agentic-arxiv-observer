# 2025-01-02 · cs.LG · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑02 cs.LG 每日研究动态报告  

> **报告撰写原则**  
> - 仅依据论文摘要信息，严禁臆造。  
> - 所有模型、数据集、方法名称均保留英文原词（不翻译）。  
> - 兼顾科研深度与科普可读性，力求让非专业读者也能把握核心贡献。  
> - 结构化呈现：热点方向 → 代表性工作 → 关键创新 → 关注趋势。  

---

## Ⅰ. 生成模型、概率建模与逆向推理  

| # | 论文 | 关键贡献 | 方法亮点 | 实验场景/数据 |
|---|------|----------|----------|----------------|
| 1 | **Optimizing Noise Schedules of Generative Models in High Dimensions** | 在高维扩散模型中系统化分析 **VP**（variance preserving）与 **VE**（variance exploding）噪声调度的特性；提出针对两者的专属调度，使模型能够同时恢复“低层”（单模分布）与“高层”（模间不对称）特征；证明 ODE‑discretization 步数从 Θ(√d) 降至 Θ(1)。 | - 基于 **stochastic interpolants** 框架；<br>- 在 **Gaussian Mixture** 与 **Curie‑Weiss** 两种合成分布上进行对比实验。 | 合成数据（GM、CW） |
| 11 | **Graph Generative Pre‑trained Transformer (G2PT)** | 首次用 **auto‑regressive Transformer** 对 **node‑set / edge‑set 序列** 进行图生成，摆脱传统的邻接矩阵表示；展示了在分子与一般图数据上的生成质量提升，并通过 **fine‑tuning** 支持目标导向生成与属性预测两类下游任务。 | - 新的序列化图表示；<br>- 统一的 **next‑token prediction** 目标；<br>- 大规模 **pre‑training → fine‑tuning** 流程。 | 多种公开图/分子数据集（QM9、ZINC 等） |
| 13 | **GLinear: A Novel Architecture for Enhanced Time Series Prediction** | 提出 **Gaussian‑activated Linear (GLinear)** 模型，强调 **数据效率**：仅需少量历史序列即可捕获周期模式；在四个常用 TSF 基准（ETTh1、Electricity、Traffic、Weather）上超越 NLinear、DLinear、RLinear 等线性基线，并在多数情况下优于 **Autoformer**。 | - 线性层加 **Gaussian 激活** 以建模周期性；<br>- 只用**少量历史窗口**实现高精度。 | 4 个公开多变量时间序列数据集 |
| 24 | **Model Merging as Adaptive Projective Gradient Descent** | 将 **多任务模型融合** 形式化为 **约束优化**：最小化合并模型与每个任务专有模型的差距，同时保持共享知识。提出 **adaptive projective GD** 在共享子空间投影梯度，并把融合系数视为自适应学习率，实现 **无数据** 融合。 | - 任务向量的 **投影梯度**；<br>- 训练‑自由的 **任务感知系数**；<br>- 在视觉与 NLP 多任务上实现 SOTA。 | 多任务视觉/NLP 基准（Taskonomy、GLUE 等） |
| 29 | **Difficult Examples Hurt Unsupervised Contrastive Learning** | 从理论层面证明 **难例**（接近决策边界的样本）在 **无监督对比学习** 中会降低下游分类的泛化；提出 **移除难例**、**温度调节**、**margin 调整** 等简单策略即可显著提升性能。 | - 基于 **相似度矩阵** 的理论框架；<br>- 经验上提供 **困难样本筛选** 算法。 | 多个对比学习基准（CIFAR‑10/100、ImageNet‑100） |
| 30 | **Domain‑Invariant Feature Learning in Brain MR Imaging for CBIR** | 提出 **SE‑ADA**（style encoder adversarial domain adaptation）实现 **低维特征 (LDR)** 的域‑无关提取，利用 **对抗学习** 分离域信息并保留病理特征，实现跨站点的 **内容检索**（CBIR）精准度领先现有方法。 | - **Style encoder** + **adversarial loss**；<br>- 可在 8 个公开脑 MR 数据集（ADNI, OASIS, PPMI）上统一评估。 | 8 个脑 MR 数据集 |
| 36 | **CORAL: Concept Drift Representation Learning for Co‑evolving Time‑series** | 将 **概念漂移** 表示为时间序列生态系统中的 **自表示学习矩阵**；通过 **核‑诱导** 自表示捕获共演特征，提供漂移检测与适应的统一工具。 | - **Kernel‑based self‑representation**；<br>- 可直接接入任意深度学习骨干网络。 | 多种概念漂移基准（电力负荷、金融行情等） |
| 43 | **BoxingGym: Benchmarking Progress in Automated Experimental Design and Model Discovery** | 首个面向 **LLM 科学代理** 的 **实验设计 + 模型发现** 基准；提供 10 个真实科学领域的 **概率生成模型** 环境，评估系统的 **信息增益 (EIG)** 与 **解释能力**。 | - 基于 **EIG** 的实验价值度量；<br>- 同时衡量 **模型解释** 与 **预测误差**。 | 10 个模拟科学任务（心理学、生态学等） |

**趋势评述**  
- **噪声调度对高维生成模型的影响**被重新审视，显示 **VP/VE** 互补的调度设计能够显著降低数值求解成本。  
- **图生成**正从矩阵表征向 **序列化、Transformer‑pre‑training** 迁移，说明大模型的 **通用表示能力** 正在向结构化数据扩展。  
- **简化模型（线性/高效 Transformer）**在时间序列任务中重新获得关注，强调 **数据效率** 与 **计算成本** 的平衡。  
- **概念漂移表示**与 **无监督对比学习**的理论分析为 **动态环境** 下的模型鲁棒性提供了新视角。  

---

## Ⅱ. 强化学习与奖励设计  

| # | 论文 | 关键贡献 | 方法亮点 | 实验场景 |
|---|------|----------|----------|----------|
| 2 | **Bootstrapped Reward Shaping (BSRS)** | 提出 **自举式潜在奖励 shaping**：把 **当前状态价值估计** 直接作为 PBRS 的潜在函数，实现 **奖励稠密化** 且不改变最优策略；给出 **表格情形下的收敛证明**，并在 **Atari** 套件中验证训练加速。 | - 利用 **深度价值网络** 生成潜在函数；<br>- 与传统手工设计 PBRS 相比无需任务先验。 | Atari 2600 游戏 |
| 8 | **Towards Adversarially Robust Deep Metric Learning** | 揭示 **DML** 在 **聚类推断** 场景下的脆弱性；提出 **Ensemble Adversarial Training (EAT)**，通过 **模型集成** 与 **自转移机制** 强化每个子模型的鲁棒特征，实现对抗攻击下的显著性能提升。 | - **多模型 ensemble** + **自转移**；<br>- 在 **三大公开 DML 数据集**（CUB‑200‑2011、Cars196、Stanford Online Products）上验证。 | 图像检索 / 度量学习任务 |
| 45 | **Predicting the Performance of Black‑box LLMs through Follow‑up Queries** | 采用 **后续提问** 采集 LLM 输出概率，训练 **线性预测器** 估计模型答案正确率与鲁棒性；在 **QA 与推理基准** 上的预测精度超过 **White‑box** 方法，且可用于 **检测模型被攻击或冒充**。 | - 将 **后续查询响应** 视作特征向量；<br>- 仅需 **黑盒 API** 调用。 | 多个 QA/推理基准（MMLU、TruthfulQA） |

**趋势评述**  
- **奖励 shaping** 正在从人工设计转向 **自适应、基于价值函数的自动化** 方法。  
- **度量学习** 与 **对抗训练** 的结合通过 **ensemble** 获得更稳健的表征，暗示 **多模型协同** 将成为防御新趋势。  
- 对 **封闭式 LLM** 的行为预测逐渐依赖 **交互式查询**，而非内部激活，代表 **安全评估** 正向外部行为转移。

---

## Ⅲ. 公平性、偏差与鲁棒学习  

| # | 论文 | 关键贡献 | 方法亮点 | 数据/任务 |
|---|------|----------|----------|------------|
| 3 | **Is It Still Fair? Investigating Gender Fairness in Cross‑Corpus SER** | 首次系统评估 **跨语料库** 语音情感识别的 **性别公平性** 可迁移性；提出 **联合公平适配机制** 同时校正源、目标语料库的性别偏差。 | - 区分 **性能** 与 **公平性** 两个维度；<br>- 通过 **迁移学习** 与 **公平约束** 同时优化。 | 多个公开 SER 语料库 |
| 17 | **An Inclusive Theoretical Framework of Robust Supervised Contrastive Loss against Label Noise** | 建立 **对比学习** 在 **标签噪声** 环境下的 **通用鲁棒性条件**，证明传统 **InfoNCE** 非鲁棒；推出 **Symmetric InfoNCE (SymNCE)**，在噪声基准上实现显著提升。 | - **鲁棒条件** 的数学推导；<br>- **SymNCE** 通过对称化负样本处理抵消噪声影响。 | CIFAR‑10/100、WebVision 等噪声标签数据集 |
| 35 | **Best Transition Matrix Estimation or Best Label‑Noise‑Robust Classifier?** | 对 **噪声转移矩阵估计** 与 **鲁棒分类器** 两条路线进行系统实验；提出 **T‑Revision‑Alpha/Softmax** 改进版，提高估计稳定性与分类性能。 | - **Anchor‑point** 假设 + **T‑Revision** 系列；<br>- 在 **FashionMNIST**、**CIFAR‑10** 上对比。 | 有/无已知噪声转移矩阵的分类任务 |
| 41 | **Quantifying True Robustness: Synonymity‑Weighted Similarity for Trustworthy XAI Evaluation** | 针对 **文本 XAI** 的对抗攻击评估，提出 **同义权重** 机制，使得评估指标区分 **语义相似** 与 **字面改变**，防止误判攻击成功率。 | - 将 **同义词相似度** 融入 **信息检索指标**（如 BLEU、ROUGE）；<br>- 提供更可信的 **鲁棒性度量**。 | 文本解释模型（LIME、SHAP）对抗样本 |
| 42 | **Transfer Neyman‑Pearson Algorithm for Outlier Detection** | 为 **异常检测** 引入 **转移学习** 框架，采用 **Neyman‑Pearson** 判别准则，在目标域异常稀缺时仍能保持 **误报/漏报** 控制；在 **神经网络** 实例上优于传统平衡分类转移方法。 | - **元算法** + **NP‐约束**；<br>- 兼容 **深层网络**。 | 多种异常检测基准数据集 |

**趋势评述**  
- 公平性研究从 **单语料** 扩展到 **跨语料/跨任务**，强调 **迁移学习** 中的公平适配。  
- 对 **标签噪声** 与 **对比学习** 的理论化让 **鲁棒损失** 设计更加系统，InfoNCE 的局限性被明确指出。  
- XAI 对抗评估进入 **语义层面**，同义权重的加入提升了评估的 **可信度**。  

---

## Ⅳ. 物理驱动、科学计算与工程应用  

| # | 论文 | 关键贡献 | 方法亮点 | 实验/应用 |
|---|------|----------|----------|-----------|
| 4 | **Physics‑informed Gaussian Processes for Safe Envelope Expansion** | 将 **物理模型** 作为 **GP 均值函数**，在 **T‑38 飞行测试** 数据上实现 **俯仰力矩系数** 的高精度估计，无需预设试验点；显著降低实验成本并捕获 **短周期模态**。 | - **GP + 物理先验**；<br>- 对 **任意飞行轨迹** 均可预测。 | T‑38 实际飞行数据 |
| 6 | **CryptoMamba: Leveraging State Space Models for Accurate Bitcoin Price Prediction** | 基于 **Mamba‑SSM** 架构捕获加密货币价格的长程依赖与 regime shift；在 **Bitcoin**
