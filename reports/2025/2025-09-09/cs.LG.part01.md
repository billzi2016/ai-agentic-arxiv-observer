# 2025-09-09 · cs.LG · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑09 cs.LG（机器学习）每日研究动态报告**  
（共 68 篇论文，全文基于摘要，未作任何捏造）

---

## Ⅰ‑热点方向概览

| 序号 | 主题 | 关键趋势 |
|------|------|----------|
| 1 | **大语言模型（LLM）在医疗/安全/推理中的落地** | • 用 LLM 自动生成符合 NCCN 指南的癌症治疗路径（CancerGUIDE）<br>• 基于 **RLVR**（Reinforcement Learning with Verifiable Reward）改进多样性保持与梯度方差（DPH‑RL、VL Norm）<br>• 小模型通过 **K2‑Think**、**Spec‑Bias Suppression (SBS)**、**Selective Induction Heads** 实现与 100B‑级模型相当的推理能力<br>• 通过 **In‑Context Learning Credibility Transformer**、**PhysioCLR** 引入领域先验提升安全与解释性 |
| 2 | **联邦学习（Federated Learning）与隐私/安全** | • **FedTeddi** 引入时间漂移感知的调度，以应对边缘数据的非 i.i.d. 动态<br>• **Hammer & Anvil** 给出后门攻击的系统化理论并提出两类防御的组合<br>• **Sketched Gaussian Mechanism** 将压缩（sketch）与高斯噪声统一分析，实现更强 DP + 更低通信<br>• **FedFMs** 与 **M3T‑FedFMs** 将多模态多任务 foundation model 融入联邦学习，针对教育、隐私展开前瞻性探讨 |
| 3 | **神经算子 / 物理感知网络（PINN、Neural Operator）** | • **Rollout‑LaSDI** 与高阶有限差分 + rollout loss 提升长期 PDE 预测<br>• **NDNO** 用可微分同胚映射把复杂几何映射到统一参考域，再用神经算子学习残余应力‑形变耦合<br>• **Localized PCA‑Net** 采用局部‑全局 patch‑PCA 降低算子学习的维度成本 |
| 4 | **时序预测与非平稳学习** | • **AdaMixT**、**IBN**、**Water‑Demand Forecast**、**Russian‑Equipment Loss** 等均围绕 **多尺度/多源** 特征融合、缺失值不确定性建模展开<br>• **MARLINE** 与 **BR‑PW‑MARLENE** 通过多源映射或标签间依赖实现概念漂移下的在线学习 |
| 5 | **公平、可解释与鲁棒** | • **mmm‑fair**、**Multitype Protected‑Attributes** 通过正则化或交互式工具实现交叉公平权衡<br>• **Graph‑Based Integrated Gradients (GB‑IG)**、**Selective Induction Heads**、**Domain Mixed Unit (DMU)** 为解释性或算子可解释性提供新思路 |
| 6 | **高效神经表示 & 参数压缩** | • **SBS** 通过抑制谱偏置提升 Implicit Neural Representation 对 CNN 权重的压缩能力<br>• **uGMM‑NN** 把高斯混合建模嵌入神经元，实现单元层面的不确定性表达<br>• **DMU** 提出在对数/线性空间之间的门控，使算术单元能够在加减、乘除之间自适应 |
| 7 | **优化理论与新训练技巧** | • **Learning‑Rate Warmup** 的收敛加速理论化解释<br>• **VL Norm** 通过方差最小化的长度归一化显著提升 RLVR 收敛速度<br>• **Prescribe‑then‑Select** 把策略库化、元策略学习用于上下文随机优化 |
| 8 | **生成模型解释 & 数据合成** | • **InJecteD** 通过轨迹分析解读 DDPM 对 2‑D 点云的生成过程<br>• **ArtifactGen** 对比 WGAN‑GP 与 Diffusion 在 EEG 伪影合成中的效果，为医学信号增强提供基准 |
| 9 | **应用层面的突破** | • **EfficientNet + Digital Twin** 用于心脏骤停预测<br>• **Hybrid GCN‑GRU** 检测比特币交易异常<br>• **Conv4Rec**、**Vessel‑Type AIS**、**Sleep‑EEG**、**ECG‑PhysioCLR** 等将深度模型直接落地到医疗、金融、交通等领域 |

---

## Ⅱ‑代表性工作详述（按主题分组）

### 1. 大语言模型（LLM）在医疗与推理中的创新

| # | 论文 | 主要贡献 | 方法亮点 | 任务/实验 |
|---|------|----------|----------|-----------|
| 1 | **CancerGUIDE** | 构建 121 例 NSCLC 病例的纵向指南对齐数据集；证明现有 LLM 在 NCCN 指南推断上与专家标注高度相关（Spearman = 0.88）；提出**混合框架**：LLM + 一致性校验 meta‑classifier，取得 AUROC = 0.800 的可靠度估计。 | - 使用内部 **disagreement estimation** 检测模型自信度<br>- 元分类器输出校准置信区间，满足监管合规需求 | 自动生成符合 NCCN 的 NSCLC 治疗轨迹，降低人工标注成本 |
| 16 | **K2‑Think** | 32 B 参数的 Qwen2.5‑based 推理系统，在数学、代码、科学基准上与 120 B‑级闭源模型匹配或超越。 | - 长链‑of‑thought 监督微调<br>- RLVR（可验证奖励）强化学习<br>- 代理规划（Agentic planning）<br>- 推理时 **speculative decoding**、**test‑time scaling**、硬件优化（Cerebras WA) | 证明 **参数效率** 可以通过系统化的后训练手段实现 |
| 8 | **DPH‑RL**（Diversity‑Preserving Hybrid RL） | 揭示在 RLVR 中 **divergence函数选择** 对多样性保持的重要性；用 **mass‑covering f‑divergences**（前向 KL、JS）替代传统 reverse‑KL，实现 Pass@k 与 Pass@1 同时提升。 | - 将 divergence 本身视为“知识保留”机制<br>- 仅需采样初始策略，无需在线参考模型 | 数学与 SQL 生成实验显示跨域均有显著收益 |
| 12 | **VL Norm** | 设计 **Variance‑reduced Length‑dependent Normalization**，在 RLVR 中消除生成长度波动导致的梯度方差，理论上是 **无偏、最小方差** 的估计。 | - 代码实现少于 10 行<br>- 与 DAPO 结合可在 CountDown 任务上实现 2.67× 加速 | 对多种模型规模、最大生成长度均有效 |
| 42 | **In‑Context Learning Credibility Transformer** | 在 Credibility Transformer 基础上加入 **相似实例上下文批**，提升置信度建模和对未见类别的零样本泛化。 | - 通过 **CLS token** 的上下文增强实现自适应风险模式学习 | 预测新车辆模型等稀缺特征场景 |
| 40 | **PhysioCLR** | 将 **心电生理相似性** 融入对比学习的正负样本构造，使用 ECG‑专属增强保持标签不变，显著提升跨数据集的 AUROC（+12%）。 | - 融合**领域先验**与对比学习<br>- 混合损失强化生理意义的嵌入 | 多标签心律失常分类（Chapman、Georgia、ICU） |
| 53 | **Prescribe‑then‑Select (PS)** | 为 **上下文随机优化**（CSO）提供 **策略库+元策略** 框架，使用 **Optimal Policy Trees** 进行候选策略的自动选择。 | - 将政策选择问题转为 **可解释树模型**，兼顾可解释性与性能 | 单阶段 newsvendor 与两阶段运输计划均取得超越单一策略的表现 |
| 30 | **Uncovering Scaling Laws via Inverse Problems** | 立论 **逆问题** 可以在不进行大规模实验的情况下推断 LLM 的 **规模‑性能关系**，为成本‑效益的模型设计提供理论支撑。 | - 将机器学习的 **逆推** 与物理学中“发现定律”的方法类比 | 位置理论工作，为后续 LLM 规模设计提供方向 |

### 2. 联邦学习、隐私与安全

| # | 论文 | 主要贡献 | 方法亮点 | 任务/实验 |
|---|------|----------|----------|-----------|
| 3 | **FedTeddi** | 在联邦边缘学习中加入 **Temporal Drift** 与 **Collective Divergence**（通过类 Earth Mover’s Distance）进行 **调度 + 带宽分配**，实现 CIFAR‑10 收敛速率提升 58.4%（相较随机调度）。 | - 量化 **时间漂移** 与 **类分布非 i.i.d.**<br>- 联合优化调度/通信资源 | 动态数据演进的联邦学习场景 |
| 39 | **Hammer & Anvil** | 给出后门攻击的 **偏差 δ** 分类框架，分别对应 **Type 1（Anvil）**（大偏差）与 **Type 2（Hammer）**（小偏差）防御；提出 **原则化组合** 能抵御最强全信息适配攻击。 | - 理论证明单一或非原则化组合均易被适配攻击突破<br>- 实验验证组合防御 **HA_Flame**、**HA_Krum**、**HA_Multi‑Metrics** 在极端攻击下保持稳健 | 多数据集、单客户与多客户后门实验 |
| 41 | **Optimization Methods & Software for Federated Learning** | 系统梳理 **5 大挑战**（数据/设备异构、通信、隐私等），并基于这些挑战提供 **算法‑系统闭环** 的实现方案与开源软件（未列名），促进理论与实装的双向迭代。 | - 强调 **从实现逆向推动算法创新** 的观点 | 综述性工作，为后续实装提供指南 |
| 54 | **Sketched Gaussian Mechanism (SGM)** | 将 **梯度压缩 sketch** 与 **Gaussian DP** 直接融合；用 R\'enyi‑DP 给出整体隐私上界，证明在固定噪声下隐私提升与 **1/√b** 成正比（b 为 sketch 维度）。 | - 仅需 **log(d)** 的收敛依赖（d 为参数维度）<br>- 与非压缩 DP 相比在同等隐私预算下更高效 | 在 FL 中使用梯度下降或自适应服务器优化器均表现优秀 |
| 32 | **M3T Federated Foundation Models for Education** | 设想把 **多模态、多任务（M3T）基础模型** 与 **联邦学习** 结合，用于教育场景的 **隐私保护、个性化、包容性**。提出 **五大研究挑战**（隐私法规、模态异构、去学习、持续学习、可解释性）。 | - 前瞻性提出 **联邦 M3T** 的系统架构与研究路线 | 位置性论文，指明未来方向 |
| 33 | **ACE & Diverse Generalization via Selective Disagreement** | 通过 **自训练** 与 **选择性分歧** 学习一组概念，使模型在 **完整 spurious correlation** 情形下仍能实现多样化泛化。 | - 兼容 **不完整 & 完全** spurious 设定<br>- 可通过 **先验编码** 与 **无监督模型选择** 调整 | 在语言模型对齐的 “测量篡改检测” 基准上取得竞争性结果 |
| 59 | **Data Valuation & Selection in a Federated Model Marketplace** | 引入 **Wasserstein‑based 估计器** 评估不同数据源在 FL 中的贡献，支持 **分布式近似**（不暴露原始数据）并通过 **神经尺度律** 预估未训练组合的效果。 | - 将 **数据价值估计** 与 **模型市场** 融合<br>- 兼顾 **隐私** 与 **可扩展性** | 实验覆盖标签倾斜、噪标、无标签等多种异构情形 |
| 45 | **MMM‑fair** | 开源交互式工具箱，集合 **boosting‑based 多目标优化**、 **LLM 解释**、**Chat‑界面**，可在 **交叉公平** 与 **性能** 之间进行实时 Pareto 探索。 | - 首个支持 **多属性公平**、**无代码**、**交互式** 的完整平台 | 在多数据集上演示可视化公平-性能折中 |
| 46 | **Machine Learning with Multitype Protected Attributes** | 提出 **Distance‑Covariance 正则化**（JdCov、CCdCov）实现 **回归/分类** 场景的 **交叉公平**，并提供 **Jensen‑Shannon** 方法调节正则强度。 | - 同时处理 **离散+连续** 受保护属性，防止 **fairness gerrymandering** | 在 COMPAS 与保险理赔数据上验证 |

### 3. 神经算子、物理感知网络（PINN）与 PDE 求解

| # | 论文 | 主要贡献 | 方法亮点 | 实验 |
|---|------|----------|----------|------|
| 14 | **Primal‑Dual PINN for Homogenization** | 提出 **双对偶** PINN 框架，实现对周期热导复合材料的 **上下界误差保证**；对比 **强形式 PINN** 与 **Variational PINN (VPINN)**，展示 VPINN 在材料不连续系数下更稳健。 | - 双对偶导出 **误差上/下界**
