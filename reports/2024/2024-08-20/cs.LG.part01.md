# 2024-08-20 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑08‑20 cs.LG 每日研究动态报告  
**总览**：本日 arXiv 共有 57 篇 cs.LG 论文，研究热点聚焦在 **物理驱动的算子学习 / PDE 求解**、**多模态生成与公平/隐私**、**大模型压缩与安全**、**强化学习新范式**、**时间序列预测与可解释性**、**图学习与图基模型**、以及 **形式化验证与不确定性量化** 等方向。下面按照主题对共性进行归纳，并对每篇论文的核心贡献、方法要点、实验场景做细致说明，力求让非专业读者也能把握技术脉络。

---

## 1️⃣ 物理驱动的算子学习与 PDE 逆/前向求解  
> **核心趋势**：将深度算子网络（DeepONet、Neural Operator）与传统数值分析（POD、有限元、误差估计）深度融合，提升 **跨任务迁移**、**数据效率** 与 **不确定性量化** 能力。

| 编号 | 论文 | 关键技术 | 任务/实验 | 亮点 |
|------|------|----------|----------|------|
| **1** | *Transfer Operator Learning with Fusion Frame* | 将 **Fusion Frame** 理论与 **POD‑Enhanced DeepONet** 结合，构建可迁移的算子学习框架 | 多种 PDE（热方程、Navier‑Stokes 等）间的迁移学习 | 首次在算子学习中引入 **融合框架**，显著提升跨数据集/任务的泛化 |
| **18** | *Inferring Underwater Topography with FINN* | **FINN**（Finite‑Volume Neural Network） + 物理约束 | 基于 **浅水方程** 推断海底地形 | 在仅观测波动数据的情况下，实现 **无监督逆问题**，超越传统 ML 与混合模型 |
| **34** | *Multilevel CNNs for Parametric PDEs based on Adaptive Finite Elements* | **U‑Net‑style 多层 CNN** + **自适应有限元网格 & 误差估计** 作为网络输入 | 参数化 PDE（不确定性量化基准） | 通过误差估计引导网络，实现 **数据复杂度 10×‑100×** 降低，且提供收敛性证明 |
| **48** | *Total Uncertainty Quantification in Inverse PDE Solutions Obtained with Reduced‑Order Deep Learning Surrogate Models* | **贝叶斯 MAP 随机化** + **深度算子 surrogate** | 非线性扩散方程（地下水流） | 给出 **完整后验抽样** 流程，比较 **迭代 Ensemble Smoother** 与 **Deep Ensembling**，证明所提方法在不确定性表达上更为丰富 |
| **57** | *Fredholm Integral Equations Neural Operator (FIE‑NO)* | **Random Fourier Features** + **Fredholm Integral Operator** 结构化神经算子 | 边值问题（Darcy 流、Laplace、Helmholtz） | 通过 **积分方程视角** 捕获不规则边界，单一边界条件训练即可 **跨场景泛化** |
| **26** | *Accelerated training of deep learning surrogate models for surface displacement and flow, with application to MCMC‑based history matching of CO₂ storage operations* | **Residual U‑Net**（饱和度/压力）+ **残差 U‑Net**（地表位移）+ **层次化 MCMC** | CO₂ 储存历史匹配（含地表位移观测） | 只使用 **少量耦合仿真 + 大量单向流动仿真**，实现 **4%** 以下的相对误差，并在 MCMC 中直接引入 **模型误差协方差** |
| **27** | *Towards Foundation Models for the Industrial Forecasting of Chemical Kinetics* | **MLP‑Mixer** 结构用于 **刚性化学动力学**（ROBER 系统） | 与传统数值积分对比 | 展示 **MLP‑Mixer** 在 **刚性 ODE** 上的可行性，为化学反应的 **基础模型** 打下初步框架 |
| **2** (虽然是多模态，但方法同样基于能量模型) | *Learning Multimodal Latent Space with EBM Prior and MCMC Inference* | **Energy‑Based Model (EBM) 先验** + **短程 Langevin MCMC** 在潜空间进行推断 | 多模态生成（图像↔文本等） | 为 **算子学习** 中的 **潜空间正则化** 提供可借鉴的 **EBM+MCMC** 思路 |
| **11** | *Overcoming Growth‑Induced Forgetting in Task‑Agnostic Continual Learning* | **SparseGrow**（梯度稀疏 + 参数稀疏） | 多任务、任务无标签的持续学习 | 虽非 PDE，但 **稀疏化** 思路对大规模算子网络的 **增量学习** 具有启示意义 |

**综合评述**：  
- **融合理论**（Fusion Frame、Fredholm 积分）正成为提升 **跨物理场** 迁移的关键。  
- **误差估计** 与 **自适应网格** 直接作为网络输入，推动了 **物理约束的端到端学习**。  
- **不确定性量化**（贝叶斯 MAP 随机化）已从前向预测拓展到 **逆问题求解**，为工业决策提供更可靠的风险评估。  

---

## 2️⃣ 多模态生成、公平与隐私 —— 从 **EBM** 到 **对抗防御**  

| 编号 | 论文 | 关键技术 | 任务/实验 | 亮点 |
|------|------|----------|----------|------|
| **2** | *Learning Multimodal Latent Space with EBM Prior and MCMC Inference* | **EBM 先验** + **短程 Langevin** | 跨模态生成（图↔文） | 通过 **能量先验** 捕获模态复杂性，显著提升 **共享潜变量** 学习效果 |
| **12** | *PerturBench* | 统一 **benchmark 平台** + 多数据集/指标 | 细胞扰动预测模型评估 | 揭示 **模式崩溃** 与 **秩指标** 的重要性，提供 **可扩展基准** |
| **29** | *Generating Synthetic Fair Syntax‑agnostic Data by Learning and Distilling Fair Representation* | **公平表征蒸馏**（小模型→大模型）+ **语法无关** | 合成公平数据生成（多模态） | 在 **公平、样本质量、数据效用** 三维均实现 **+5‑10%** 增益 |
| **30** | *Universal Novelty Detection Through Adaptive Contrastive Learning* | **AutoAugOOD**（自适应负样本生成）+ **对比学习** | 图像新颖性检测（多种分布转移） | 通过 **可调增强** 获得 **跨任务通用** 检测器，统一 **一类、无标签多类、标签多类** 场景 |
| **31** | *Inverse Deep Learning Ray Tracing for Heliostat Surface Prediction* | **iDLR**（逆向深度光线追踪） + **NURBS** 参数化 | 通过 **单个 heliostat 辐射图像** 预测表面误差 | 在 **类光学逆问题** 中展示 **Deflectometry 级精度**，并提供 **新 NURBS 参数化** |
| **33** | *STGormer* | **Spatio‑Temporal Graph Transformer** + **Mixture‑of‑Experts** | 城市交通流预测（多城市真实数据） | 通过 **空间结构编码** 与 **时序门控** 实现 **SOTA** 预测 |
| **41** | *Wave‑Mask/Mix* | **离散小波变换 (DWT)** + **Mask / Mix** 数据增强 | 多变量时间序列预测（金融、健康等） | 首次在 **多变量 TSF** 上系统评估 **小波增强**，在 **冷启动** 场景表现尤佳 |
| **42** | *Atmospheric Transport Modeling of CO₂ with Neural Networks* | **UNet / GraphCast / Spherical Fourier Neural Operator / SwinTransformer** + **质量守恒校正** | CO₂ 大气输送模拟（CarbonBench） | **SwinTransformer** 在 90 天预测上 **R²>0.99**，展示 **高分辨率长期物理一致性** |
| **47** | *MS³D* | **RG‑Flow 基于多尺度结构自相似** 正则化 | GAN 在 **少量数据** 场景的训练 | 通过 **多尺度梯度一致性** 抑制**模式崩溃**，显著提升图像质量 |
| **17** | *Privacy‑preserving Universal Adversarial Defense for Black‑box Models* | **模型蒸馏 + 随机平滑**（Certified 防御） | 图像分类黑盒模型对抗攻击 | 在 **不泄露模型参数** 前提下实现 **白盒防御水平**，并降低 **成员推断攻击** 成功率 |
| **46** | *DOMBA* | **双模型聚合 (Double Model Balancing)** + **最小有界平均**（harmonic mean） | 多层访问控制数据集上的 LLM 训练/推理 | 在 **保密性** 与 **模型效用** 之间实现理论上 **安全保障** |
| **15** | *LLM‑Barber* | **块感知稀疏掩码重建**（一次性剪枝）+ **权重×梯度** 评分 | LLaMA / OPT 7‑13B 的剪枝 | 在 **30 分钟** 完成 **单卡 A100** 剪枝，保持 **perplexity** 与 **zero‑shot** 性能最优 |
| **3** | *Tracing Privacy Leakage of Language Models via Adjusted Influence Functions* | **Heuristically Adjusted IF (HAIF)** | 追踪 GPT‑2、QWen‑1.5 等模型的 PII 泄露 | 在两套 PII 数据集上 **追踪准确率提升 20.96%‑73.71%**，显著改善 **隐私审计** 能力 |
| **44** | *ConFIG* | **冲突自由梯度合成**（正点积） | PINN 训练（物理方程、边界条件） | 通过 **梯度对齐** 克服多任务冲突，提高 **收敛速度** 与 **最终误差** |

**综合评述**：  
- **能量模型 + MCMC** 成为 **多模态潜空间** 的新基石，可为算子学习提供更强的先验。  
- 在 **隐私与安全** 方向，**影响函数校正**、**块感知剪枝**、**双模型聚合** 等手段让大模型在**合规**与**高效**之间取得平衡。  
- **公平生成** 与 **对比学习的自适应负样本** 展示了 **生成式 AI** 趋向 **可控、通用、低成本** 的发展趋势。

---

## 3️⃣ 强化学习（RL）新范式：端到端、反探索、任务共享  

| 编号 | 论文 | 方法核心 | 任务/实验 | 亮点 |
|------|------|----------|----------|------|
| **4** | *An End‑to‑End Reinforcement Learning Based Approach for Micro‑View Order‑Dispatching in Ride‑Hailing* | **两层 MDP** + **Deep Double Scalable Network (D2SN)** 编码‑解码直接输出匹配 | 滴滴真实订单调度数据 | 单阶段框架取代传统两步流程，显著提升 **匹配效率** 与 **用户体验** |
| **9** | *Decision MetaMamba* | 将 **Mamba** 中的 **Token Mixer** 替换为 **Dense Layer** + **位置结构保留** | 多种离线 RL 基准 | 在 **参数更小** 的情况下实现 **SOTA**，证明 **选择性扫描** 的信息损失问题 |
| **25** | *Offline Model‑Based RL with Anti‑Exploration (MoMo)* | **反探索奖励** + **策略约束** + **Rollout 截断** | D4RL 连续控制任务 | 与 **Ensemble** 方法相比无需大规模模型集合，仍能抑制 **值函数过估计** |
| **35** | *Centralized Reward Agent for Knowledge Sharing and Transfer in Multi‑Task RL* | **集中奖励代理 (CRA)** 为多个 **分布式策略** 共享奖励信息 | Meta‑World 多任务稀疏奖励 | 通过 **奖励形状** 实现 **任务间知识迁移**，在未见任务上仍保持高效学习 |
| **43** | *Accelerating Goal‑Conditioned RL Algorithms and Research* | **JaxGCRL**：GPU‑加速 replay buffer、环境、对比 RL | 多种 GCRL 基准（模拟机器人等） | 训练速度提升 **22×**，并提供 **实现细节**（对比损失、稳定化技巧），为 **自监督 GCRL** 打下实验基础 |
| **32** | *Learning Randomized Algorithms with Transformers* | **Transformer + 随机化**（学习随机算法）+ **梯度/演化优化** | 关联记忆、图着色、网格探索 | 首次展示 **Transformer** 能在 **随机策略** 下超越 **确定性基准**，提升 **鲁棒性** |

**综合评述**：  
- **端到端** 与 **统一决策过程** 正替代传统的 “预测+优化” 双阶段框架，尤其在 **时空调度**（如网约车）表现
