# 2022-11-24 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2022‑11‑24 cs.LG 研究动态报告  
**共 36 篇论文**（第 1/1 部分），涵盖 **数据与评估基准、可解释/安全/公平、隐私与弱监督、图神经网络与物理仿真、多任务学习与模型压缩、强化学习与技能迁移、预测‑优化交叉、可靠不确定性估计、元学习与自动化模型选择** 等多个前沿方向。下面按主题对核心贡献、方法亮点、实验场景以及可能的产业/学术影响进行系统梳理。

---

## 1. 热点方向概览  

| 方向 | 关键论文 | 研究动因 | 主要贡献 |
|------|----------|----------|----------|
| **① 数据集、评估基准与系统治理** | 【1】BAF、【6】Data Origin Inference、【25】CoralTDA/PrunIT、【30】CGP‑LiNGAM、【31】Sequential Gradient Coding、【22】FedTune、【12】KAFAL、【17】FFL | 真实世界数据往往偏斜、时变、缺失元信息，导致模型训练/评估难以复现。 | ① 提供首个大规模、隐私保留的**表格数据基准**（BAF），同时嵌入偏差与动态特性。<br>② **数据来源推断**技术，将多实例分类与 shadow‑training 结合，实现 98.96% 语言任务准确率。<br>③ **持久同调 (TDA) 计算加速**——基于 (k+1)‑core 与节点裁剪的 95% 加速。<br>④ **因果图估计**的参数化简化（CGP‑LiNGAM）。<br>⑤ **分布式梯度编码**加入时间维度，实现 16% 运行时提升。<br>⑥ **联邦学习系统调参**（FedTune）实现 8.5‑27% 开销下降。<br>⑦ **联邦主动学习**（KAFAL）在非 i.i.d. 场景下提升全局模型有效性。<br>⑧ **非统一标签的联邦医学AI**（FFL）显著提升跨机构诊断性能。 |
| **② 可解释性、可靠性与公平** | 【9】Explainable & Safe RL for ATC、【11】Invariant Rules for Anomaly Detection、【19】Interpretability Survey、【16】Peer‑Study Active Learning、【4】DP‑FC、【1】BAF（偏差/公平） | 高风险行业（航空、金融、医疗）对模型解释、对抗安全、公平性有硬性需求。 | ① 将 **安全 Q‑值** 与 **效率 Q‑值** 解耦，提供可解释的冲突解决策略，并提出针对性对抗攻击。<br>② 通过 **不变规则学习** 给异常检测提供明确逻辑解释，AUC 与 SOTA 相当。<br>③ 综述 **解释性哲学**，厘清线性模型/树模型等“易解释”背后的统一原理。<br>④ **Peer Study Learning** 通过客户端学生/教师结构、同伴反馈，实现隐私保护同时提升模型稳定性。<br>⑤ **DP‑FC** 在极强隐私 (ε < 1) 下采用线性回归 + 特征协方差，刷新 ImageNet‑1K 私密训练 SOTA。 |
| **③ 隐私、弱监督与半监督** | 【2】Weak Supervision for Structured Prediction、【21】PLSP、【12】KAFAL、【4】DP‑FC、【3】MP‑GELU BNN、【27】SampleNet | 标注成本高、数据隐私受限，迫切需要在噪声标签或有限标签下仍保持性能。 | ① 将 **弱监督噪声率估计** 从二分类推广到 **度量空间/常曲率流形**，提供近一致的误差界。<br>② **部分标签学习**转化为 **半监督** 框架，使用伪标签+一致性正则化显著提升高歧义场景性能。<br>③ **KAFAL** 将主动采样与全局‑局部知识不匹配问题结合，实现非 i.i.d. 环境下的标签高效利用。<br>④ **DP‑FC** 通过二阶信息与特征协方差实现极低 ε 下的高效私密学习。<br>⑤ **MP‑GELU** 通过解析化非线性传播，加速 BNN 的矩估计，提升回归任务的不确定性质量。<br>⑥ **SampleNet** 用能量分数 + Sinkhorn 散度直接学习输出经验分布，摆脱预设参数化假设。 |
| **④ 图神经网络 & 物理驱动模拟** | 【5】CrystalCLR、【20】Wind Turbine Wake GNN、【7】DSNO、【8】PINN for Turing Systems、【24】Greedy Auto‑Encoder Simulator、【32】Action‑Angle Networks、【30】CGP‑LiNGAM（也涉及图信号） | 物理/材料科学需要 **高效、可解释的数值模拟**，且标注代价极高。 | ① **CrystalCLR** 用晶体图的自监督对比学习，在少标签下匹配甚至超越手工特征。<br>② **Wind‑Turbine GNN** 直接在 **非结构化网格** 上预测 3D 流场，显著快于 CFD。<br>③ **DSNO** 将 **神经算子** 与 **时域卷积 (Fourier‑parameterized)** 融合，实现一次前向即完成全程采样，FID 达 3.78（CIFAR‑10）。<br>④ **PINN‑Turing** 用物理信息网络逆向推断反应‑扩散方程参数，误差 <10%。<br>⑤ **gLaSDI** 通过 **自适应贪心采样 + 物理误差指示**，在 2‑D Burgers、径向输运问题上实现 10⁻²‑10⁻⁴ 误差、数百倍加速。<br>⑥ **Action‑Angle Networks** 将 **可积系统** 的线性化演化嵌入网络，避免逐步积分误差，适用于类星体、摆动系统。 |
| **⑤ 多任务学习、模型压缩与高效 Transformer** | 【26】MTL via Weight Perturbation、【18】PAC‑Bayes Compression Bounds、【29】SVD 控制 via Tensor‑Train、【36】DBA (Dynamic Bilinear Low‑Rank Attention) | 现代深度模型在 **多任务、资源受限** 环境中仍面临梯度冲突、过度参数化、推理开销等问题。 | ① **Weight‑Perturbation MTL** 用噪声调节梯度范数，理论保证提升泛化，实验证明显著降低任务冲突。<br>② **PAC‑Bayes Compression** 在 **线性子空间量化** 上提供最紧的非空泛化界，解释大模型可压缩性。<br>③ **Tensor‑Train SVD 控制** 精确调节卷积层奇异值，保持稀疏硬件友好结构并提升对抗鲁棒性。<br>④ **DBA** 通过 **输入感知的低秩投影** 与 **Johnson‑Lindenstrauss** 扩展，实现序列长度&隐藏维度双向压缩，保持或提升性能且显著降低显存。 |
| **⑥ 强化学习、技能迁移与目标推理** | 【9】Explainable & Safe RL for ATC、【28】SkillS、【33】GEM (Graph‑based Active Reward Learning) | RL 在 **航空自主、长时序探索、一次性演示学习** 中仍缺少安全解释与高效技能复用。 | ① **Explainable RL** 通过安全/效率 Q‑值分离，使决策逻辑可视化，并在四倍稀疏攻击下仍保持低碰撞率。<br>② **SkillS** 将 **技能序列化** 与 **原始经验直接学习** 结合，克服 fine‑tune 与 distillation 的退化，显著提升数据效率。<br>③ **GEM** 通过 **图结构 + 等价映射** 表示空间目标，结合逆强化学习与主动奖励学习，在单次示范下实现跨环境目标泛化。 |
| **⑦ 预测‑优化交叉、业务可持续性** | 【13】ML + Forecasting & Optimisation、【14】Break‑suggestion (Lotka‑Volterra)、【15】Asymmetric Error Metrics | 在 **能源调度、推荐系统** 等业务场景中，预测误差的非对称性直接影响下游最优化成本。 | ① 系统性梳理 **预测‑优化** 的理论与实践空白，提出若干 **集成学习+约束** 框架。<br>② 将 **推荐系统** 建模为 **Lotka‑Volterra 动力学**，并通过 **最优控制** 学习断点策略，提升长期用户留存。<br>③ 在 **IEEE 预测‑优化挑战** 中指出 **过/低估** 在能源成本中的非线性影响，建议采用 **不对称损失** 进行后处理，以降低调度费用。 |
| **⑧ 可靠不确定性估计** | 【3】MP‑GELU BNN、【27】SampleNet、【34】NN Complexity of Chaos/Turbulence | 可靠的 **不确定性量化** 对安全关键任务（如医学、自动驾驶）至关重要。 | ① **MP‑GELU** 使 BNN 的 **一阶/二阶矩** 可解析求解，训练速度提升且预测误差更低。<br>② **SampleNet** 通过 **能量分数 + Sinkhorn 正则** 直接学习输出样本分布，兼容大规模回归。<br>③ 用 **内在维度** 评估网络对 **混沌/湍流** 图像的判别复杂度，提供一种用深度网络度量物理复杂性的全新视角。 |
| **⑨ 元学习与自动模型选择** | 【23】Meta‑Learning for Anomaly Detector Selection、【21】PLSP（部分标签） | 自动化机器学习 (AutoML) 正在向 **任务特化** 与 **少标签** 方向扩展。 | ① 用 **元特征**（如 hypervolume、FP‑rate）预测在 **仅有正常样本** 情况下的 **MCC**，实现异常检测器的自动选型。<br>② **PLSP** 将 **部分标签** 任务映射到 **半监督学习**，通过可靠伪标签+一致性正则显著提升高歧义数据集性能。 |

---

## 2. 代表性工作深度解读  

### 2.1 表格数据基准与公平评估——【1】Turning the Tables  
- **数据来源**：真实银行开户欺诈数据经 **最新表格生成模型** 匿名化后，得到 **Bank Account Fraud (BAF)** 套件。  
- **核心特性**：  
  - **时序动态**（数据随时间分布漂移）  
  - **极端类别不平衡**（欺诈比例极低）  
  - **多种偏差注入**（人为构造的采样偏差、标签偏差）  
- **实验**：对比传统二分类模型、公平学习方法在 **准确率 / AUC / 公平性指标** 上的表现。  
- **意义**：为 **Tabular ML** 提供首个 **开放、隐私安全、真实挑战** 基准，填补 CV/NLP 之外的评估空白，推动 **公平/鲁棒** 方法的实际落地。  

### 2.2 弱监督结构化预测——【2】Lifting Weak Supervision To Structured Prediction  
- **理论突破**：从 **二分类噪声率估计** 推广到 **有限度量空间** 与 **常曲率黎曼流形**。  
- **方法**：  
  - **伪欧几里得嵌入 +
