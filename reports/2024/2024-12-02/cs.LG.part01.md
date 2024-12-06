# 2024-12-02 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑02 cs.LG 每日研究动态报告**  
（共 82 篇论文，全文基于摘要，未作任何推断或捏造）

---

## Ⅰ 热点主题概览  

| 序号 | 主题 | 代表论文（标题） | 关键创新点 |
|------|------|-------------------|------------|
| **A** | **大模型高效推理 / 结构压缩** | 3 *Detecting Memorization in Large Language Models*、39 *Efficient LLM Inference using Dynamic Input Pruning and Cache‑Aware Masking*、16 *RILQ: Rank‑Insensitive LoRA‑based Quantization Error Compensation*、36 *Behavior Backdoor for Deep Learning Models*、74 *Free Process Rewards without Process Labels* | • 通过神经元激活探针实现几乎完美的记忆检测<br>• 动态输入剪枝（DIP）+缓存感知掩码在移动端实现 46% 内存削减、40% 吞吐提升<br>• RILQ 通过“rank‑insensitive”激活误差损失，在 2‑bit 量化 LLM 上恢复 5–12% 绝对性能<br>• 首例利用模型量化行为触发的 **行为后门**（Quantification Backdoor）<br>• 只用结果层标签即可隐式学习过程奖励模型（PRM），突破传统逐步标注需求 |
| **B** | **几何深度学习 & 超图模型** | 4 *Learning Structured Representations with Hyperbolic Embeddings*、46 *Adversarial Attacks on Hyperbolic Networks*、47 *ReHub: Linear Complexity Graph Transformers*、62 *From ChebNet to ChebGibbsNet*、58 *Structure‑Guided Input Graph for GNNs facing Heterophily* | • **HypStructure**：在超曲率空间中加入树形正则化，实现层级标签的低维嵌入<br>• 首次系统性对比欧式 vs 超曲率网络的对抗鲁棒性，发现二者受不同几何模式驱动的漏洞支配<br>• **ReHub** 采用“hub‑spoke”动态重分配，保持线性复杂度且性能媲美稠密图 Transformer<br>• **ChebGibbsNet** 在 ChebNet 上加入 Gibbs 抑制因子，显著提升均匀图和异构图的逼近能力 |
| **C** | **联邦学习、隐私与分布式优化** | 10 *Federated Motor Imagery Classification*、29 *FedAH*、19 *HumekaFL*、48 *Effectiveness of L2 Regularization in Privacy‑Preserving Machine Learning*、54 *Review of Mathematical Optimization in Federated Learning*、82 *Federated Block‑Term Tensor Regression* | • **FedBS** 结合本地批次归一化 + Sharpness‑Aware 目标，在 EEG 运动想象任务上超越中心化基线<br>• **FedAH** 通过“element‑level”聚合头部实现全局知识共享，显著提升 2.9% 准确率<br>• **HumekaFL** 用 FL + SVM 在新生儿窒息检测上取得比所有已有中心化模型更好表现<br>• L2 正则化在抵御 Membership Inference Attack 方面可媲美差分隐私（DP）<br>• 综述 54 系统化了非 i.i.d. 数据、DP 噪声等特有约束的 FL 优化理论 |
| **D** | **可解释性、可公平性、模型删除** | 8 *Lookahead Counterfactual Fairness*、35 *Explaining the Unexplained*、30 *Explainable fault and severity classification for rolling element bearings*、23 *Siamese Machine Unlearning*、22 *Divergent Ensemble Network*、45 *ConsistentFeature*、32 *A Versatile Influence Function* | • **LCF** 将公平约束延伸至模型的 **未来状态**，并给出可实现的路径依赖公平算法<br>• **RealExp** 将 Shapley 值分解为特征重要性+相关性两部分，实现对特征交互的细粒度解释<br>• **Siamese Unlearning** 通过 “knowledge vaporization & concentration” 在不需要完整数据/额外存储的前提下实现高效机器抹除<br>• **DEN** 用共享特征层 + 多支路实现高效不冗余的不确定性估计 |
| **E** | **时序建模、非规则采样与低维正则化** | 7 *MuSiCNet*、49 *How Much Can Time‑related Features Enhance Time Series Forecasting?*、55 *FSMLP*、45 *ConsistentFeature*、28 *Learning Smooth Distance Functions via Queries* | • **MuSiCNet** 通过多尺度‑多相关注意力，把不规则采样视作从粗到细的层次化序列，统一解决分类、插值、预测三大任务<br>• **TimeSter/TimeLinear** 在线性预测器中嵌入时间戳特征，使 MSE 平均下降 23%，且保持极低参数量<br>• **FSMLP** 将通道权重约束在单纯形上，显著降低 Rademacher 复杂度，提升多通道时间序列预测的鲁棒性 |
| **F** | **强化学习、生成策略与多智能体协作** | 9 *Multi‑Agent Deep Reinforcement Learning for Distributed and Autonomous Platoon Coordination*、26 *Revisiting Generative Policies*、14 *Dense Dynamics‑Aware Reward Synthesis*、66 *MALT: Improving Reasoning with Multi‑Agent LLM Training*、77 *Explore Reinforced*、44 *Task Adaptation of Reinforcement Learning‑based NAS Agents* | • **TA‑QMIX** 引入注意力‑增强的 Q‑mix，协同学习速度达 0.001 s/决策，燃油节约 19%<br>• **GMPO/GMPG** 对生成式政策进行统一划分，提供极简的优势加权回归与梯度‑稳定实现，刷新离线 RL SOTA<br>• **Dense dynamics‑aware reward** 将先验经验 + 少量专家示范凝练为稠密奖励，大幅加速稀疏‑奖励 RL<br>• **MALT** 用三角色（生成‑验证‑改进）多智能体循环，提升数学推理基准 7–15% |
| **G** | **结构化/多模态表征学习** | 13 *Multi‑Scale Representation Learning for Protein Fitness Prediction*、24 *EsurvFusion*、15 *SUICA*、21 *Rectified Flow For Structure Based Drug Design*、38 *Hierarchical VAE with a Diffusion‑based VampPrior*、4 *HypStructure* | • **S3F** 将序列、骨架向量感知网络（Geometric Vector Perceptron）和表面拓扑统一为三尺度表示，刷新 ProteinGym SOTA<br>• **EsurvFusion** 用 Gaussian 随机模糊数建模单模态不确定性，并在决策层做证据融合，实现多模态生存分析新纪录<br>• **SUICA** 将图增强自编码器嵌入隐式神经表示（INR），在空间转录组数据上提升数值保真度、统计相关性与生物保持性 |
| **H** | **细分应用：金融、交通、环境、医学等** | 1 *e‑Fold Cross‑Validation*（推荐系统能耗）、5 *Adaptive Traffic Element‑Based Streetlight Control*、6 *Research on Optimizing Real‑Time Data Processing in High‑Frequency Trading*、42 *Fire‑Image‑DenseNet*、43 *CSP‑AIT‑Net*、70 *A Novel Generative Multi‑Task Representation Learning Approach for Predicting Postoperative Complications* | • **e‑Fold CV** 将交叉验证折数降至 41.5% 能耗，仅牺牲 1.81% 结果误差<br>• **Streetlight** 通过 IoT 事件构建概率图并用多目标遗传聚类发现邻居关系，实现自适应路灯点亮<br>• **HFT** 采用动态特征选择 + 裁剪卷积网络，实现低延迟高收益的实时交易预测<br>• **FIDN** 在 300+ 野火案例上取得 97% SSIM，且推理速度快 3 量级 |

---

## Ⅱ 主题深度剖析  

### A. 大模型推理、压缩与安全  
1. **记忆检测（Paper 3）**：通过对 LLM 神经元激活模式的分析，训练二分类_probe 能在 99%+ 召回率下区分“记忆”与“未记忆” token。实验展示在 GPT‑3‑style 模型上可成功抑制记忆而不损失整体 perplexity。  
2. **动态输入剪枝（Paper 39）**：基于激活幅度预测的 **DIP** 直接在输入层生成稀疏掩码，配合 LoRA 适配器恢复 0.1 perplexity 以内的精度；在 Phi‑3‑Medium 上实现 46% 内存削减、40% 吞吐提升。  
3. **LoRA‑量化误差补偿（Paper 16）**：提出 **RILQ**，通过跨层低秩适配器共同纠正 2‑bit 量化后的激活偏差，实验在 LLaMA‑2/3 系列量化推理基准上提升 5–12% 绝对准确率。  
4. **行为后门（Paper 36）**：利用模型量化过程本身作为触发行为，提出 **Quantification Backdoor**；攻击者无需修改输入，只通过量化参数即可让模型在特定行为上产生错误输出。  
5. **过程奖励隐式学习（Paper 74）**：证明只需训练结果层的 **Outcome Reward Model**（ORM）即可隐式得到过程分步奖励（PRM），在 MATH 解题任务中用 1/38 的标注数据超越基于完整步骤标注的 MCTS‑based PRM。

**趋势**：从 **能耗‑效率**（e‑Fold CV）→**稀疏激活**（DIP）→**低位量化**（RILQ）→**安全边界**（行为后门）→**标注成本**（隐式 PRM），形成完整的大模型部署生态链。

---

### B. 几何深度学习与超图  
1. **超曲率正则化（Paper 4）**：**HypStructure** 将标签层级映射到超曲率空间的树形结构损失 + 中心化 loss，可在低维 (d≤64) 视觉基准上显著提升 OOD 检测。  
2. **超曲率网络对抗攻击（Paper 46）**：提出针对超曲率模型的 FGM / PGD 变体，实验证明 Euclidean 与 Hyperbolic 网络在脆弱性分布上截然不同，提示几何选择应同步考虑安全需求。  
3. **线性复杂度图 Transformer（Paper 47）**：**ReHub** 采用“hub‑spoke”
