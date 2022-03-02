# 2022-02-25 · cs.LG · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑02‑25 cs.LG 研究动态报告**  
（共 44 篇论文，全文依据摘要，全部保留原始英文专有名词）

---

## 一、当日热点方向概览  

| 方向 | 涉及篇数 | 关键技术/概念 | 适用任务 | 备注 |
|------|----------|--------------|----------|------|
| **时间序列的大规模缺失填补与异常检测** | 1、5、16、22、23 | MLP 自动结构搜索、线性动态层 + TCN、时空潜在图学习、神经网络熵（NNetEn） | 长缺口填补、异常检测、交通/能源预测 | 多篇工作均强调 **无监督/自适应** 机制，以应对非线性、噪声与多尺度特性。 |
| **图神经网络（GNN）新结构、鲁棒性与可解释性** | 2、10、39、43、40 | 有向图自编码、深度监督、投影排序攻击、Sign/ Basis 不变网络 | 链接预测、节点/图属性预测、对抗攻击防御 | 趋势是 **对称性约束**（SignNet、BasisNet）和 **防攻击**（Projective Ranking）两手并进。 |
| **元学习、少样本适应与迁移学习** | 3、13、33、42、30 | MAML + Curriculum Learning、CausalMIL、元‑bandit、强化学习的多臂老虎机、AutoFR（RL‑bandits） | 心电室性心律失常检测、实例标签预测、在线决策、广告拦截规则生成 | 强调 **任务分布不一致**（组/个体多样性）与 **快速适配**（少样本）。 |
| **自监督表征学习（生物、化学信号）** | 6、12、44 | Temporal‑Spatial Reverse Detection、对比学习（Contrastive） | ECG 表征、拉曼光谱匹配、石墨烯 Raman 分类 | 采用 **极简变换**（翻转）或 **对比损失**，实现 **少样本、无预处理**。 |
| **强化学习的目标网络稳定化与长程探索** | 8、36、26 | AT‑soft 更新、Consolidated AT‑soft、Sticky Mittens（Option Templates） | 机器人长时程任务、动态机制设计 | 把 **噪声鲁棒的目标网络** 与 **专家模板** 融合，显著提升学习效率。 |
| **交通/能源预测与调度的跨域迁移** | 9、16、17、24、28 | 动态图卷积 LSTM、时空潜在图生成、进化调度 + 进化策略、相对光滑在线镜像下降 | 飓风撤离交通、城市路网预测、大学校园能源成本 | 通过 **迁移学习**、**进化优化** 与 **相对光滑** 的理论保证，提升在 **稀缺数据、非平稳** 场景的表现。 |
| **多模态医疗 AI 与可解释性** | 4、41、11、20、19 | 概念激活向量（CAV）、Shapley‑value 多模态贡献、MUC‑驱动特征重要性、贝叶斯自编码器 | 诊断解释、医疗预测、随机森林解释 | 从 **概念层面解释** 到 **不确定性度量**，形成完整的 **可信 AI** 体系。 |
| **知识图谱、库与硬件加速** | 14、21、25、38、43 | 多模态 KG 嵌入库（NeuralKG）、最小二乘 SVM GPU 加速、Equilibrium Aggregation、双随机 GPLVM、Sign/Basis 对称网络 | 链接预测、分类、集合编码、降维 | 关注 **开源生态**（NeuralKG）和 **跨平台高效实现**（PLSSVM）以及 **新型聚合/潜在变量**。 |
| **理论分析与优化** | 28、29、31、34、35、45（未列出）、27、30、32、33 | 相对光滑动规、初始对齐（INAL）、数据实验平台（DataLab）、高阶 PGM 与约束合并、策略依赖线性规划、生成节奏谱等 | 在线凸优化、梯度下降可学习性、数据治理、约束推理、游戏化内容生成、广告拦截、容错网络 | 包括 **优化视角的学习保证**（动态 regret、INAL）和 **系统化平台**（DataLab）等。 |

> **总体趋势**：  
> 1. **自监督+对比学习** 正在渗透传统信号（ECG、Raman）及时序任务，强调 **少标签**、**跨域迁移**。  
> 2. **图神经网络的可解释性与对称性** 成为新热点，SignNet/BasisNet 与深度监督相结合，以缓解 **过平滑** 与 **对抗脆弱**。  
> 3. **元学习框架**（MAML、Curriculum、CausalMIL）与 **快速适配** 在医学、机器学习安全等高度个体化任务中展现优势。  
> 4. **硬件友好实现**（GPU‑跨平台 SVM、自动模型搜索）与 **开源库**（NeuralKG、DataLab）推动科研复现与工业落地。  
> 5. **不确定性量化**（贝叶斯自编码、MUC‑解释）与 **概念解释**（CAV）并行，构建更可靠的 AI 体系。

---

## 二、代表性工作细分与核心贡献  

### 1. 时间序列缺失填补 & 异常检测  
| 论文 | 贡献 | 方法亮点 | 实验数据 |
|------|------|----------|----------|
| **[1] Long‑Term Missing Value Imputation…** | 首次用 **MLP**（并自动搜索网络层数/宽度）填补 **数月‑多年** 的连续缺口，优于传统 **ImputeTS / mtsdi**。| 自动化 MLP 架构搜索、针对 **非线性** 时间序列设计 | 地下水位（日）、土壤湿度（日）、净生态系统交换（小时） |
| **[5] Stacked Residuals of Dynamic Layers…**（STRIC）| 将 **线性动态层**+**Temporal Conv Net** + **CUMSUM**（变分 f‑散度近似）形成端到端可微异常检测系统，能够自行适配时间尺度。| 组合 **线性‑非线性分离**、**残差级联**、**自适应 SARIMA 初始** | 多个公开异常检测基准（未列名） |
| **[16] Spatio‑Temporal Latent Graph Structure Learning…**（ST‑LGSL）| **MLP‑kNN** 生成 **时空潜在图**，并与 **Diffusion GCN** + **Gated Temporal Conv** 结合，显著提升交通预测。| 同时学习 **空间+时间** 拓扑、使用 **真实邻接矩阵初始化** | 两个城市交通公开数据集 |
| **[22] Novel techniques for improving NNetEn entropy…** | 提出 **6 种 reservoir 填充** 方法，阐明 **噪声/偏置** 对 **NNetEn** 的影响，验证在 **EEG 情绪识别** 中的鲁棒性。| 通过 **时间序列拉伸** 生成中间元素，提升短序列熵估计 | 合成混沌/周期/二值序列 + 真实 EEG 数据 |
| **[23] Statistics and Deep Learning‑based Hybrid Model…**（MES‑LSTM）| 将 **多元指数平滑** 与 **LSTM** 融合，既能 **精准预测** 又能 **给出预测区间**，进而用于 **异常检测**，在 **可再生能源** 场景表现优异。| 兼顾 **统计解释性** 与 **深度非线性**，并提供不确定性 | 可再生能源发电数据（未指明） |

### 2. 图神经网络新结构与鲁棒性  
| 论文 | 贡献 | 方法亮点 |
|------|------|----------|
| **[2] Directed Graph Auto‑Encoders** | 首个 **有向图** 自编码器，基于 **Weisfeiler‑Leman 对节点标签对的扩展**，使用 **参数化 GCN 编码器** 与 **非对称内积解码器**，在有向链路预测上领先。 |
| **[10] Addressing Over‑Smoothing…**（DSGNN） | 通过 **深度监督**（每层表示均参与训练）显著缓解 **GNN 深层** 的 **over‑smoothing**，在节点/图属性预测上超越基准。 |
| **[39] Projective Ranking‑based GNN Evasion Attacks** | 提出 **投影排序** 攻击框架，以互信息为依据评估每一次扰动的收益，实现 **预算动态适配** 与 **高转移性**。 |
| **[43] Sign and Basis Invariant Networks**（SignNet / BasisNet） | 设计 **对特征向量符号翻转与基变换** 均不变的网络，理论上 **通用** 于任意连续函数；在 **分子属性回归**、**图表示学习**、**神经场** 中显著领先。 |
| **[40] Self‑Supervised and Interpretable Anomaly Detection using Network Transformers**（NeT） | 将 **网络拓扑** 融入 **Transformer**，实现 **层次化特征解释** 与 **自监督训练**，成功定位工业控制系统（ICS）攻击的 **节点与连接**。 |

### 3. 元学习、快速适配与少样本  
| 论文 | 贡献 | 方法亮点 |
|------|------|----------|
| **[3] MetaVA** | 将 **MAML** 与 **Curriculum Learning** 结合，先在大规模 ECG 数据上元学习，再通过 **pre‑fine‑tuning** 解决个体瞬时差异；在 3 大公开 ECG 数据集上指标全胜。 |
| **[13] Multi‑Instance Causal Representation Learning**（CausalMIL） | 将 **MIL** 与 **可辨识 VAE** 结合，利用 **因果表示** 从包级标签恢复实例标签，并在 **OOD** 环境中保持鲁棒。 |
| **[33] Meta‑Learning for Simple Regret Minimization** | 为 **Bandit** 场景设计 **贝叶斯 / 频率** 两类元学习算法，给出 **$\tilde O(m/\sqrt n)$**（贝叶斯） 与 **$\tilde O(\sqrt m n + m/\sqrt n)$**（频率） 的 **simple regret** 上界。 |
| **[42] Non‑stationary Bandits and Meta‑Learning with a Small Set of Optimal Arms** | 通过 **子模最大化** 将任务转化为 **最优臂子集** 选择，取得 **$\tilde O(NM\sqrt{M\tau}+N^{2/3}M\tau)$** 的累计 regret，优于传统 $ \tilde O(\sqrt{KNT})$。 |
| **[30] AutoFR** | 使用 **多臂赌博机** (multi‑arm bandit) 的 RL 框架自动生成 **广告拦截过滤规则**，在数千网站上 86% 拦截率、视觉破坏率与 EasyList 相当，且可快速迁移至新站点。 |

### 4. 自监督与对比学习在生物/化学信号  
| 论文 | 贡献 | 方法亮点 |
|------|------|----------|
| **[6] A Simple Self‑Supervised ECG Representation Learning…** | 提出 **Temporal‑Spatial Reverse Detection**：对 ECG 进行 **时间/空间/时‑空 逆转** 四分类任务，学习通用表征；在 **房颤检测** 上显著提升。 |
| **[12] Raman Spectrum Matching with Contrastive Representation Learning** | 基于 **对比学习** 的光谱匹配，仅需 **每类一张参考光谱**，无需预处理；在 3 数据集上达到或超过最先进水平，还能给出 **置信覆盖** 的 **Conformal Prediction** 区间。 |
| **[44] Identifying charge density and dielectric environment of graphene…** | 用 **CNN**（及传统机器学习备选）对 **石墨烯 Raman** 进行 **电荷密度 / 介电环境** 分类，加入 **噪声/峰位平移** 的数据增强，可达 **99%** 准确率，展示深度学习对微弱光谱差异的鲁棒性。 |

### 5. 程序语言处理与多视图图表示  
| 论文 | 贡献 | 方法亮点 |
|------|------|----------|
| **[
