# 2024-08-27 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑27 cs.LG 每日研究动态报告  

**总览**：本日共收录 55 篇 cs.LG 类别的预印本文献，涵盖 **大语言模型（LLM）高效化与对齐、对抗鲁棒性、物理信息神经网络（PINN）及可解释网络、时间序列/异常检测、跨模态图学习、强化学习新范式、扩散模型创新、量化与算力优化、以及公平性/可解释性** 等多条前沿方向。以下报告遵循 **热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势** 的结构，力求在保证真实性的前提下，最大限度提炼每篇论文的核心贡献、技术要点、实验场景与评价指标，并对同一方向的多篇工作进行归纳比较，帮助非专业读者快速把握本日研究脉络。

---

## 1. 热点方向概览  

| 方向 | 涉及论文（序号） | 关键研究问题 |
|------|-------------------|--------------|
| **（1）LLM 高效化、稀疏化与对齐** | 1、8、36、40、41、44、35、37、45、46、47、48 | 如何在保持或提升语言模型能力的前提下降低显存/计算成本、实现结构化剪枝、PEFT、蒸馏、统一多源对齐信号等。 |
| **（2）对抗训练与鲁棒性** | 2、4、19、24、31、35、33 | 在提升模型对抗鲁棒性的同时，缓解干净准确率下降、实现差分隐私、在时间序列、金融等高风险场景下提供可证安全性。 |
| **（3）Physics‑Informed Neural Networks（PINN）与可解释网络** | 3、9、18、32、50 | 解决奇异扰动微分方程的高梯度边界层、将解释性管线化、在自然科学 PDE 求解中引入可解释结构。 |
| **（4）时间序列 / 多变量异常检测** | 5、7、19、23、24、29、30、53 | 利用图像基础模型、通道影响函数、对抗攻击等手段，提高异常检测的稳健性与可解释性。 |
| **（5）跨模态图学习与因果/规则推断** | 22、23、24、25、38、39、40、42、43 | 将 LLM、GNN、规则森林等多模态信息融合，用于化学属性预测、因果效应估计、药物/金融公平性等。 |
| **（6）强化学习（RL）新范式** | 10、13、26、27、28、29、34、47、52、54 | 从无监督离线技能预训练到在线微调、混合一阶/二阶优化、任务生成/课程发现、RL 在医学干预等实际场景的落地。 |
| **（7）扩散模型的生成质量、约束与真实时间应用** | 4、16、27、34、36、45、49、55 | 将扩散模型用于隐私保护、游戏引擎、约束生成、长程交互、Ewald 长程相互作用等。 |
| **（8）量化、硬件感知与能耗评估** | 30、41、42、45、48、50、55 | 探索 W8A8 per‑channel 量化失效原因、硬件感知 NAS、能源消耗统一评测框架以及边缘设备加速。 |
| **（9）可解释/公平/因果方法** | 12、14、15、17、20、21、31、33、44、45、46、51、57 | 通过规则森林、对抗解释、因果反事实、对齐统一框架等提升模型透明度与伦理合规。 |

> **注**：序号对应文献列表的顺序，后文将按编号逐一展开。

---

## 2. 代表性工作（每个热点方向挑选 1–2 篇最具示范性的论文）

### 2.1 LLM 高效化与对齐  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **1** | **PAT: Pruning‑Aware Tuning for Large Language Models** | 提出 **Hybrid Sparsification Modules (HSMs)** 置于 Attention 与 FFN 之间，实现结构化剪枝 + 微调的同阶段优化；引入 **Identity Loss** 解耦变换与缩放，提升训练鲁棒性。实验显示 Llama‑2‑7B 在 25% 剪枝下实现 1.33× 加速，且在相同训练开销下比 LoRA‑FT 提高 1.26% 的准确率。 |
| **36** | **The Mamba in the Llama: Distilling and Accelerating Hybrid Models** | 首次展示 **Transformer→Linear‑RNN（Mamba）** 的蒸馏技术：复用 Transformer 注意力层的线性投影权重，仅保留 ¼ 的注意力层即可；配合 **硬件感知 speculative decoding** 达到 20 FPS 单 TPU 运行；在 AlpacaEval2 与 MT‑Bench 上分别取得 29.61% 与 7.35% 的领先分数。 |
| **40** | **GIFT‑SW: Gaussian noise Injected Fine‑Tuning of Salient Weights for LLMs** | 引入 **generalized sensitivity metric** 统一已有的显著性衡量，针对显著列进行常规微调，对非显著列注入 **Gaussian noise** 保持其统计特性。实验在 LLaMA 系列上验证：在相同算力预算下超越全参数微调与主流 PEFT（LoRA、AdaLoRA 等），并可用于混合精度量化后恢复性能。 |
| **44** | **UNA: A Unified Supervised Framework for Efficient LLM Alignment Across Feedback Types** | 通过 **generalized implicit reward function** 同时吸收 **binary、pairwise、score‑based** 三类人类反馈，理论证明该奖励是 **log‑sum inequality** 下的最优策略。实验证明在 OpenAI‑ChatGP‑style 基准上统一框架显著提升对齐效果，降低对多种标注数据的依赖。 |

### 2.2 对抗鲁棒性与隐私  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **2** | **Improving Clean Accuracy via a Tangent‑Space Perspective on Adversarial Training** | 首次将 **tangent direction**（数据流形切空间）引入对抗训练，依据 **tangential component** 自适应调节扰动上限。实验在合成与真实基准（CIFAR‑10/100、ImageNet‑subset）上取得 **干净准确率提升 2‑4%**，且保持对抗鲁棒性。 |
| **4** | **Learning Differentially Private Diffusion Models via Stochastic Adversarial Distillation** | 采用 **teacher‑student** 框架：教师为普通扩散模型，学生通过 **噪声梯度 + 对抗判别器** 实现 **差分隐私 (DP‑SAD)**；在 MNIST、CIFAR‑10 上实现 **DP‑ε=1** 条件下的 PSNR 约 22 dB，显著优于现有 DP‑GAN/DP‑VAE。 |
| **19** | **Adversarial Attacks and Defenses in Multivariate Time‑Series Forecasting for Smart and Connected Infrastructures** | 在 **FGSM / BIM** 白盒攻击下对电力负荷与硬盘失效数据集进行 **输入投毒**，并通过 **adversarial training + model hardening** 将 RMSE 分别降低 72.41%（电力）和 94.81%（硬盘），首次展示跨领域 **攻击可迁移性** 与防御有效性。 |

### 2.3 PINN 与可解释网络  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **3** | **General‑Kindred Physics‑Informed Neural Network (GKPINN)** | 结合 **asymptotic分析** 获得边界层先验，将其注入网络结构，解决 **奇异扰动（SPDE）** 中的极陡梯度；在 1D/2D/时变 SPDE 上 **L2误差降低 2‑4 量级**，收敛速度提升数倍。 |
| **9** | **GINN‑KAN: Interpretability pipelining with applications in Physics‑Informed Neural Networks** | 将 **Growing Interpretable Neural Network (GINN)** 与 **Kolmogorov‑Arnold Networks (KAN)** 融合，形成 **GINN‑KAN**；在 Feynman 符号回归及 15 条 PINN PDE 上均超过单一 GINN / KAN，证明解释性与求解性能可以兼得。 |

### 2.4 时间序列异常检测 & 通道影响  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **5** | **Training‑Free Time‑Series Anomaly Detection: Leveraging Image Foundation Models** | 将时序经 **小波变换 → 图像** 编码后直接输入 **image foundation model**（如 CLIP、ViT），实现 **无训练、无超参数调优** 的异常检测；在 5 大基准上性能等同或优于深度模型，并提供 **频域可视化**。 |
| **7** | **Channel Matters: Estimating Channel Influence for Multivariate Time Series** | 首次提出 **Channel‑wise Influence (ChInf)** 基于 **influence function** 量化每个通道对模型的贡献；在异常检测与数据剪枝任务中，ChInf‑based 方法在 **Top‑1** 指标上领先所有对比基线。 |

### 2.5 跨模态图学习 & 因果/规则推断  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **22** | **Cross‑Modal Learning for Chemistry Property Prediction: Large Language Models Meet Graph Machine Learning** | 设计 **Multi‑Modal Fusion (MMF)** 框架，将 **LLM（化学文本）** 与 **GNN（分子图）** 融合，实现 **零样本/少样本** 预测；在 QM9、PCQM4M‑L 等基准上提升 3‑5% R²，显著缓解 **distribution shift**。 |
| **24** | **Causal Rule Forest: Toward Interpretable and Precise Treatment Effect Estimation** | 将 **规则森林** 与 **因果推断** 结合，学习 **多层布尔规则** → 可解释的 **HTE / CATE** 估计；在 IHDP、ACIC 真实/合成数据上提升 6‑9% 的平均绝对误差（MAE）并保留可解释性。 |

### 2.6 强化学习新范式  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **10** | **Unsupervised‑to‑Online Reinforcement Learning (U2O RL)** | 首次替换 **task‑specific offline RL** 为 **unsupervised离线技能预训练**，实现 **单一预训练模型** 可迁移至多个下游任务；实验在 9 个环境（state‑based & pixel‑based）上表现 **匹配或超越** 传统 offline‑to‑online 方法。 |
| **29** | **No Regrets: Investigating and Improving Regret Approximations for Curriculum Discovery** | 系统剖析 **UED**（Unsupervised Environment Design）中 **regret 近似** 与 **成功率** 的错位，提出 **learnability‑guided** 环境采样策略，显著提升 Minigrid 与真实机器人任务的学习效率。 |

### 2.7 扩散模型的生成质量与约束  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **16** | **Diffusion Models Are Real‑Time Game Engines** | 将 **Diffusion** 用作 **实时游戏引擎**（GameNGen），在 DOOM 场景下实现 **20 FPS**、PSNR 29.4 dB，且 **长轨迹自回归** 稳定；提出 **两阶段训练 + 条件增强** 的生成框架，为生成式 RL 提供新思路。 |
| **27** | **Constrained Diffusion Models via Dual Training** | 通过 **dual optimization** 将 **业务约束**（如公平采样、避免过拟合）直接嵌入扩散过程；在 **少数类公平采样** 与 **迁移微调** 两大任务上展示 **显著的约束‑质量权衡**。 |

### 2.8 量化、能耗评估与硬件感知  
| 编号 | 论文 | 代表性贡献 |
|------|------|------------|
| **41** | **The Uniqueness of LLaMA3‑70B Series with Per‑Channel Quantization** | 发现 **LLaMA3‑70B** 对 **W8A8 per‑channel** 量化异常退化的根本原因是 **权重分布** 而非激活范围；提出 **<3% 层细粒度分组量化** 与 **双平滑 (bi‑smoothing)** 两种补救方案，使量化后性能几乎等同 FP16。 |
| **30** | **Evaluating the Energy Consumption of Machine Learning: Systematic Literature Review and Experiments** | 完成 **ML 能耗评估工具全景**（50+ 工具），并提供 **实验协议** 对比 Vision、NLP、Large‑Scale 训练/推理的能耗；公开两套代码库以促进社区复现与扩展。 |

---

## 3. 新颖方法（按方向列出每篇论文的技术创新点）

| 编号 | 方法创新点（一句话概括） |
|------|---------------------------|
| 1 | **Hybrid Sparsification Module** + **Identity Loss** 实现结构化剪枝与微调同步进行。 |
| 2 | **Tangent Direction Guided Adversarial Training (TART)**：在流形切空间上对扰动幅度进行自适应调节。 |
| 3 | **GKPINN** 利用 **asymptotic 边界层先验** 建立专门网络，显著提升 SPDE 求解精度。 |
| 4 | **DP‑SAD** 将 **teacher‑student** 结构与 **对抗蒸馏**
