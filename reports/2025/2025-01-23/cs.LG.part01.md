# 2025-01-23 · cs.LG · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑23 cs.LG 每日研究动态报告**  
（共 83 篇论文，全部基于摘要撰写；所有专有名词、模型、数据集均保留原英文）

---

## 1. 核心热点概览  

| 热点方向 | 代表性论文 (标题) | 研究动机 | 关键创新点 | 典型实验/应用 |
|----------|-------------------|----------|------------|----------------|
| **高效训练与优化** | 1 *Exploring Variance Reduction in Importance Sampling for Efficient DNN Training* | 减少梯度估计方差、降低训练成本 | 仅用重要抽样的 minibatch 估算方差、实时学习率自适应、绝对效率度量 | 在 CIFAR、ImageNet 上对比现有重要抽样方法，方差持续下降、训练速度提升 |
| | 24 *Communication‑Efficient Stochastic Distributed Learning* | 分布式学习通信瓶颈 | ADMM‑式多本地步 + 随机梯度 + 可选方差约减，实现非凸收敛到局部最优 | 在大规模图像分类与推荐任务上显著降低通信轮数 |
| | 38 *Sample complexity of data‑driven tuning of model hyperparameters…* | 理论上解释超参数调优的样本需求 | 引入代数几何工具刻画效用函数不连续性，得到针对激活函数插值和 GNN kernel 参数的样本复杂度上界 | 在 CNN 激活函数插值、GNN 核心参数调优实验中验证上界紧致 |
| | 46 *Local Steps Speed Up Local GD for Heterogeneous Distributed Logistic Regression* | 证明本地多步梯度在异构 Logistic 回归上可提升收敛速率 | 通过大步长 analysis，理论收敛率 $O(1/KR)$ 超越传统 $Ω(1/R)$ | 在异构数据模拟与真实移动端实验中实现 2‑3× 加速 |
| **可解释/符号动力学建模** | 3 *Sparse identification of nonlinear dynamics and Koopman operators with Shallow Recurrent Decoder Networks* (SINDy‑SHRED) | 高维时空数据的可解释建模 | 结合 GRU + 浅解码器 + SINDy 正则化，自动得到 Koopman‑可解释模型，凸损失 | 对湍流流场、海表温度、视频序列的长时预测优于 ConvLSTM/PredRNN |
| | 9 *Learning to Bid in Non‑Stationary Repeated First‑Price Auctions* | 第价拍卖中的非平稳对手 | 动态 regret 框架 + Optimistic Mirror Descent + 两种“正则性度量” | 合成数据上实现最优最坏情况 regret，胜过已有在线算法 |
| | 19 *Spurious Forgetting in Continual Learning of Language Models* | 解释 LLM 持续学习中出现的性能下降 | “任务对齐”概念 + 通过冻结底层实现显著缓解 | 四种 CL 场景实验显示误差下降 20%+ |
| | 30 *FedPref: Federated Learning Across Heterogeneous Multi‑objectives Preferences* | FL 中多目标偏好异构 | 首个针对偏好异构的个性化 FL 框架，使用多目标评价指标进行聚合 | 在广告、推荐等多目标基准上显著提升 Pareto 前沿质量 |
| | 39 *GPT‑HTree* | 兼顾可解释性与层次分类性能 | 层次聚类 + 决策树 + LLM 生成的文本描述 | 对医学/金融层次分类数据实现 5%‑10% 召回提升，解释性提升 |
| **大模型压缩 / 量化** | 4 *Qrazor* | 4‑bit 量化 LLM 仍然损失大、实现繁琐 | “Significant Data Razoring (SDR)”保留 4 位最显著位 + 整数运算单元 | 在 LLaMA‑2‑7B 上 zero‑shot 超 12 分提升，优于 SmoothQuant |
| | 22 *MambaQuant* | Mamba 系列序列模型的量化尚未研究 | KLT‑增强旋转 + Smooth‑Fused 旋转，针对门与并行扫描的重尾分布 | 8‑bit PTQ 失真 <1% 在视觉/语言基准上保持 FP 精度 |
| | 60 *OstQuant* | 量化空间利用率不足导致 LLM 性能下降 | QSUR 指标 + 正交+缩放可学习变换 + KL‑Top 损失 | 在 LLaMA‑3‑8B W4A4KV4 设置下提升 32% 性能 |
| | 79 *Low‑Rank Adapters Meet Neural Architecture Search for LLM Compression* | PEFT 与 NAS 结合压缩 LLM | 超参数共享的超网络 + 低秩适配器搜索 | 在 7B‑13B 规模 LLM 上实现 2‑3× 参数压缩，推理速度提升 |
| **贝叶斯优化 / 多任务 / 多臂 Bandit** | 5 *Co‑Learning Bayesian Optimization* | 单 GP 在局部拟合不足导致 BO 陷入次优 | 多 GP 互补 + 基于 Rademacher 复杂度的 unlabeled agreement | 在 5 个玩具与 3 个工程基准上显著降低 regret |
| | 12 *Beyond Task Diversity: Provable Representation Transfer for Sequential Multi‑Task Linear Bandits* | 传统线性 Bandit 假设任务多样化不可实现 | 无需任务多样化的低秩表示学习算法，提供 $\tilde O(Nm\sqrt{\tau}+…)$ 上界 | 合成低秩任务实验验证优于标准 LinUCB |
| | 31 *Optimal Multi‑Objective Best Arm Identification with Fixed Confidence* | 多目标纯探索尚未覆盖全部目标 | “Surrogate Proportions” 采样策略，避免每步 max‑min 求解 | 理论最优、实验在 Pareto‑front 识别上提升 30%+ |
| **时序 / 预测 & 预测不确定性** | 13 *Time Series Embedding Methods for Classification Tasks: A Review* | 系统整理时序嵌入、评估其分类表现 | 完整 taxonomy + 大规模基准实验 | 为从业者提供方法选型指南 |
| | 15 *Load and Renewable Energy Forecasting Using Deep Learning for Grid Stability* | 可再生能源调度需要高精度短期预测 | 综述 CNN 与 LSTM 在负荷/光伏/风电预测中的表现 | 对比 CatBoost / Random Forest，指出深度模型的优势 |
| | 47 *Unveiling the Power of Noise Priors: Enhancing Diffusion Models for Mobile Traffic Prediction* (NPDiff) | 移动流量的非平稳性使单纯去噪网络不够 | 将噪声拆分为先验 + 残差，先验由数据动力学学习 | 在真实基站流量上提升 30%+ 预测准确率 |
| | 61 *FreEformer* | 频谱视角提升多变量时序预测 | DFT → 复数频谱 + 加强注意力（learnable matrix + L1 归一化） | 在 18 大基准（电力、交通、气象）上持续领先 |
| | 62 *Dual‑Branch HNSW…* | ANN 查询的局部最优与构建速度瓶颈 | 双分支 + LID 插入 + 桥接层，兼顾搜索质量与构建速率 | 在 CV/NLP 向量检索中 recall 提升 18%‑30%，构建快 20% |
| **图网络 & 图结构学习** | 18 *Deep Modularity Networks with Diversity‑Preserving Regularization* (DMoN‑DPR) | 传统 DMoN 缺乏特征空间多样性 | 三种正则化促进簇间距离、簇内离散度、轻量熵约束 | 在 Cora、Pubmed 等基准上显著提升 NMI / ACC |
| | 20 *KAA: Kolmogorov‑Arnold Attention* | 现有 GNN attention 的表达能力受限 | 将 KAN（基于 B‑spline）嵌入邻居评分函数，理论上几乎无限表达力 | 在节点分类 + 图分类上多数 GNN 提升 10%‑20% |
| | 23 *GCAD: Anomaly Detection in Multivariate Time Series from the Perspective of Granger Causality* | 传统异常检测缺乏因果解释 | 通过深度预测模型梯度动态发现 Granger 因果图 → 变化检测 | 在工业传感器数据上优于预测/重建基线 |
| | 43 *Crossfire* | BFA（比特翻转攻击）在 GNN 上尚无防御 | 融合稀疏、哈希、honeypot + OOD 权重纠正，无需重训练 | 对 55 位翻转攻击恢复 21.8% 更高的原始模型准确率 |
| | 59 *An Efficient Sparse Kernel Generator for O(3)‑Equivariant Deep Networks* | CG 张量乘是等变 GNN 的瓶颈 | GPU 静态分析 + 寄存器级 kernel 切分 + 结合卷积的融合实现 | 对 MACE 化学模型在 FP64 下实现 6.2× 推理加速 |
| | 69 *SIDDA: SInkhorn Dynamic Domain Adaptation for Image Classification with Equivariant Neural Networks* | 域适配仍需繁琐调参，尤其在等变网络上 | 使用 Sinkhorn 距离实现自动对齐，兼容 ENN | 在手写数字、天文图像上最高提升 ~40% 准确率，校准误差下降 10 倍 |
| **强化学习 / 多智能体** | 7 *One Fits All: General Mobility Trajectory Modeling via Masked Conditional Diffusion* (GenMove) | 轨迹任务碎片化（生成/恢复/预测） | Mask 条件统一输入格式 + 轨迹上下文嵌入 + classifier‑free 指导 | 在 4 大轨迹基准上整体提升 >13% |
| | 14 *Concurrent Learning with Aggregated States via Randomized Least Squares Value Iteration* | 多智能体并行探索的理论缺失 | RLSVI + 聚合状态，polynomial worst‑case regret，单代理 $Θ(1/\sqrt{N})$ | 实验验证对比 Russo‑2019/Agrawal‑2021 记忆占用更小 |
| | 27 *WFCRL* | 风场控制维度随机组数指数增长 | 首个公开 MARL 风场环境（FLORIS + FAST.Farm）+10 布局 | 对比两种最先进 MARL 算法，展示转移学习从 FLORIS 到 FAST.Farm 的可行性 |
| | 51 *Utilizing Evolution Strategies to Train Transformers in Reinforcement Learning* | 训练 Transformer‑policy 时常用梯度法不稳定 | 高度并行的 Evolution Strategies 直接优化 Decision Transformer 参数 | 在 MuJoCo Humanoid 与 Atari 中取得 SOTA 甚至超越 PPO |
| | 67 *Transfer Learning of Surrogate Models via Domain Affine Transformation* | 代理模型从仿真转向真实任务数据稀缺 | 对随机森林等非可微模型学习仿真‑真实仿射变换 | 在 BBOB 基准与 4 项真实工业案例中显著降低样本需求 |
| **安全、鲁棒性与验证** | 34 *Certified Robustness Under Bounded Levenshtein Distance* (LipsLev) | 文本分类对编辑距离的对抗性缺乏高效证书 | 直接估计 Levenshtein 下的 Lipschitz 常数，1‑step 计算 | 在 AG‑News 上 1‑step 认证准确率 38.8%（比前方法快 10⁴ 倍） |
| | 40 *Exact Soft Analytical Side‑Channel Attacks using Tractable Circuits* (ExSASCA) | SASCA 使用 loopy BP 缺收敛保证 | 利用知识编译 + 可踪电路实现精确后验推断 | 攻击 AES 成功率提升 31% 以上，计算成本仅略高于 SASCA |
| | 41 *Integrating Causality with Neurochaos Learning* | 纯 DL 忽视因果、能源高 | 将因果图学习与神经混沌单元结合 | 提出研究议程及初步实验，表明对稀疏数据更稳健 |
| | 42 *An Efficient Diffusion‑based Non‑Autoregressive Solver for Traveling Salesman Problem* (DEITSP) | NAR TSP 质量差、迭代慢 | 单步离散噪声 + 自洽增强 + 双模图 Transformer + 逐层噪声调度 | 在真实/大规模 TSP 上比现有 NAR 方法质量提升 15%+，推理时间保持毫秒级 |
| | 43 *Crossfire*（已列） | 见上表 |
| | 57 *PBM‑VFL* | VFL 场景下隐私释放缺失 | Poisson Binomial Mechanism + Secure MPC，实现特征隐私 + 样本隐私的 DP 保证 |
