# 2021-09-24 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑24 cs.LG 研究动态报告（第 1 部分，共 34 篇）**  

> 本报告严格依据 34 篇论文摘要撰写，所有专有名词、模型、数据集均保留原英文。为帮助非专业读者理解，每段均在技术细节后给出通俗解释。  

---

## 一、热点方向概览  

| 方向 | 涉及篇数 | 主要研究问题 |
|------|----------|----------------|
| **高效矩阵压缩与低秩近似** | 1 | 通过 **Frequent Directions**（FD）提升大规模数据的矩阵 sketch 速度与精度。 |
| **强化学习（RL）算法改进与理论** | 6、8、9、16、29、31 | ① 采样效率（SAC、优先采样）；② 估计偏差（确定性策略梯度）；③ 正则化提升泛化（Bayesian RL）；④ 新的 **f‑Divergence** 目标；⑤ RL‑辅助整数规划用于鲁棒调度；⑥ 长序列 Transformer 融合时空信息。 |
| **图神经网络（GNN）与图结构学习** | 3、10、25、27、31 | ① 跨视角图池化（Co‑Pooling）；② 几何信息驱动的分子属性预测（GeomGCL）；③ 基于图的电压‑无功控制；④ 通用时空克里金（SATCN）；⑤ 将变量视作时空 token（Spacetimeformer）。 |
| **半监督 / 噪声标签学习** | 5、24、22 | ① 只需极少标注的 EEG 表情识别（MixMatch / FixMatch / AdaMatch）；② 心电图噪声标签处理（DivideMix+SWA）；③ 通过 **Importance / Poisson Sampling** 高效估计测试指标。 |
| **对抗鲁棒性与安全** | 4、11、23、33、34 | ① 对抗性行程推荐（ANT）；② 使用 **Local Intrinsic Dimensionality (LID)** 检测对抗样本；③ 联邦学习的生成式安全交换（SGDE）；④ 金融交易系统的逆向梯度压力测试；⑤ 对抗因子模型净化自闭症生物标记。 |
| **可解释性与透明 AI** | 17、21、28、33 | ① RNN 状态空间的符号解释；② 基于 ICD‑9 描述的标签注意力解释器；③ **AI Explainability 360** 工具包的使用与影响；④ 金融交易模型的梯度‑基解释。 |
| **隐私保护与加速** | 30、23 | ① 在 Graphcore **IPU** 上实现高吞吐的 **DP‑SGD**（NanoBatch Privacy）；② 通过差分隐私生成器替代梯度传输（SGDE）。 |
| **新型优化 / 表示学习框架** | 13、14、15、20 | ① 无偏 MoE 采样（Gumbel‑Matching）；② 近似 **Latent Force Model** 变分推断；③ 通过线性回归近似梯度实现多层 GBDT 的 BP；④ 分布式稀疏逆协方差图学习。 |
| **行业应用案例** | 2、19、26、31 | ① 基于 GRU+BO 的自驾模型在线标定；② MCTS 在《指环王》卡牌游戏中的玩家构建；③ 可微分的 **Social Force** 行人模拟；④ 长序列 Transformer 用于交通、用电、天气等时空预测。 |

> **总体趋势**：在 **效率‑精度‑可解释‑安全** 四大维度上同步发力。尤其是把 **图结构信息** 与 **对抗/隐私防护** 融入深度学习体系，成为 2021‑Q3 的核心驱动力。

---

## 二、代表性工作细分与核心贡献  

### 1. 矩阵压缩与低秩近似  
- **[1] An Improved Frequent Directions Algorithm for Low‑Rank Approximation via Block Krylov Iteration**  
  - 通过 **Block Krylov Iteration** 与随机投影相结合，提出 **r‑BKIFD**。  
  - 理论上保持与原 Frequent Directions 相同的误差界，且迭代次数可令近似误差几乎为零。  
  - 实验表明在合成与真实数据集上，计算时间与精度均显著优于现有 FD 变种。  

> *通俗解释*：FD 是把大矩阵压成“小指纹”，但原版慢。新方法把 “Krylov 子空间” 这个数学工具加入进去，让压指纹既快又准。

### 2. 强化学习算法创新  

| 论文 | 关键改进 | 任务/实验 | 效果 |
|------|----------|-----------|------|
| **[6] Improved Soft Actor‑Critic** | ① 采样优先级机制；② 将 **优先的 off‑policy** 样本与最新 **on‑policy** 样本混合训练 | MuJoCo 连续控制基准 | 相比原 SAC，收敛更快、样本利用率更高，且在多任务上更稳定。 |
| **[8] Parameter‑free Reduction of the Estimation Bias in Deep RL for Deterministic Policy Gradients** | 引入 **线性组合的双 critic** 采样区间，消除高方差奖励导致的 **under‑estimation** | MuJoCo 与 Box2D 连续控制 | 在所有基准上显著超越现有去偏方法，提升最终策略质量。 |
| **[9] Regularization Guarantees Generalization in Bayesian RL through Algorithmic Stability** | 将 **正则化** 视为提升 **算法稳定性** 的手段；利用 **mirror descent** 的二次增长特性证明泛化上界。 | 基于 PAC 框架的元 RL 设定 | 证明正则化策略可在贝叶斯 RL 中获得更可靠的跨任务泛化。 |
| **[16] The f‑Divergence Reinforcement Learning Framework** | **同时间**最小化学习策略与采样策略之间的 **f‑divergence**；把求解转化为 **Fenchel 对偶** 的鞍点问题。 | Atari 2600 游戏 | 在实验中实现与传统 DRL 持平或更好，并自然抑制了价值函数的过估计。 |
| **[29] NICE: Robust Scheduling through RL‑Guided Integer Programming** | 用 **RL** 学习一个系数抽取网络，将复杂鲁棒目标嵌入 **整数规划** 中；在航班机组排班任务上显著降低中断次数。 | 航空公司调度 | 相比基线和显式鲁棒 IP，NICE 在 33‑48% 的中断削减上更快（< 2 s）完成求解。 |
| **[31] Long‑Range Transformers for Dynamic Spatiotemporal Forecasting** | 把多变量时间序列视作 **“时空序列”**，每个 token = (变量, 时间)；利用 **Long‑Range Transformer** 直接捕获跨空间‑时间依赖。 | 交通、用电、天气预测基准 | 在无需手工构造图的情况下取得竞争性或领先的预测精度。 |

> **共性**：均围绕 **“更好利用历史经验”** 与 **“降低估计偏差”** 两大需求展开；实现方式分别是 **采样优先级、双 critic、正则化/稳定性、f‑divergence 同步评估、RL‑驱动的整数系数抽取**，以及 **全序列 Transformer**。

### 3. 图神经网络与跨视角结构学习  

| 论文 | 方法 | 亮点 |
|------|------|------|
| **[3] GeomGCL** | 双视角 **GeomMPNN**（2D + 3D 分子图）+ **几何对比学习** | 保留分子几何信息，避免传统图增强破坏化学属性；在 7 个公开分子数据集上均领先 SOTA。 |
| **[10] Edge but not Least: Cross‑View Graph Pooling** | **Co‑Pooling**：同时池化 **节点视图** 与 **边视图**，交叉强化 | 处理带有不同节点属性的图，15 个基准上显著提升分类/回归表现。 |
| **[25] A Graph Policy Network Approach for Volt‑Var Control** | 将配电网拓扑视为图，采用 **GNN‑RL** 策略网络 | 与向量化 RL 相比收敛更慢但更鲁棒，针对传感器失效和测量错位仍可维持性能。 |
| **[27] Spatial Aggregation and Temporal Convolution Networks (SATCN)** | **SAN**（多聚合函数 + 掩码）+ **TCN**；归纳学习，可处理未见节点/图结构 | 在交通、气候三大实测数据集上超越传统和 GNN‑克里金基准。 |
| **[31] Spacetimeformer**（已列于 RL） | 把变量‑时间对直接喂入 **Transformer**，实现时空关联学习 | 无需预定义图，自动学习跨变量交互，预测精度与 GNN‑based 方法相当甚至更好。 |

> **共性**：**跨视角（节点/边、2D‑3D、时空）** 与 **对比学习/自监督** 成为提升图表示的核心手段；同时 **可扩展性**（处理未见节点、不同属性）被多篇工作强调。

### 4. 半监督 / 噪声标签学习  

- **[5] Holistic Semi‑Supervised Approaches for EEG Representation Learning**  
  - 将 **MixMatch、FixMatch、AdaMatch** 移植到 EEG 情感识别（SEED / SEED‑IV）。  
  - 实验显示 **AdaMatch** 在极少标注（每类 1 样本）下仍保持高准确率，彰显方法的 **标签效率**。  

- **[24] Reduced‑Lead ECG Classifier Model Trained with DivideMix and Model Ensemble**  
  - 采用 **DivideMix** 双模型噪声过滤 + **Stochastic Weight Averaging (SWA)** 集成，缓解 12‑lead→多类 Lead 的标签不一致。  
  - 在挑战赛隐藏测试集上分别取得 0.49‑0.47 的宏观指标，排名前 10%。  

- **[22] Sample Efficient Model Evaluation**  
  - 对 **Importance Sampling** 与新提出的 **Poisson Sampling** 两种抽样评估方法，推导 **最小误差抽样分布** 并给出置信区间。  
  - 理论与实验均表明 **Poisson Sampling** 在估计准确率、F1 等指标时更优。  

> **趋势**：从 **全监督** 向 **极少标注** 与 **噪声鲁棒** 迁移，尤其在医学信号（EEG/ECG）上表现突出。

### 5. 对抗安全与隐私保护  

| 论文 | 对抗/安全核心 | 关键技术 |
|------|----------------|----------|
| **[4] Adversarial Neural Trip Recommendation (ANT)** | 生成对抗式行程，结合 **强化学习 + 对抗学习** | 注意力 Encoder‑Decoder + Discriminator（提供奖励），并引入 **Learning from Demonstration** 预训练。 |
| **[11] Local Intrinsic Dimensionality Signals Adversarial Perturbations** | 给出 **LID** 的上下界证明，解释其对 **对抗样本** 的敏感性 | 下界随扰动幅度正相关，实验验证在 benchmark 上的有效性。 |
| **[23] SGDE: Secure Generative Data Exchange for Cross‑Silo Federated Learning** | 用 **差分隐私生成器**（β‑VAE）替代梯度共享，提升安全性、鲁棒性 | 在跨机构 FL 场景中提升精度、平衡公平、抗攻击。 |
| **[33] Interpretability in Safety‑Critical Financial Trading Systems** | 通过梯度逆向 **stress‑testing** 揭示模型在 OOD 条件下的风险 | 在 S&P 500 股票实验中发现隐藏的负向返回诱因，强调端到端评估必要性。 |
| **[34] Adversarial Factor Models for the Generation of Improved Autism Diagnostic Biomarkers** | 使用 **adversarial linear factor model** 去除混淆因素、学习解耦表征 | 在多模态 ASD 数据上提升预测性能，展示对抗方法在生物医学特征净化中的潜力。 |

> **总体观察**：对抗学习不仅用于 **生成更逼真的推荐/轨迹**（ANT），也用于 **检测/净化**（LID、Factor Model），且 **隐私生成器**（SGDE）体现了对 **数据泄露** 的系统防护。

### 6. 可解释性与透明 AI  

- **[17] Understanding Spending Behavior: RNN Explanation and Interpretation**  
  - 通过 **线性回归** 逼近 RNN 隐状态，实现 **符号化解释**；进一步用 **逆回归 + 动力系统** 标记吸引子，解析消费行为的潜在规律。  

- **[21] Description‑based Label Attention Classifier for Explainable ICD‑9 Classification**  
  - 将 **ICD‑9 描述** 融入 **标签注意力**
