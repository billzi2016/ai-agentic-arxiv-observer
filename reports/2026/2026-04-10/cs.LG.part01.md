# 2026-04-10 · cs.LG · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑10  cs.LG 当日研究动态报告**  
（共 92 篇论文，全文基于摘要，未自行推断）

---

## 一、热点概览

| 类别 | 关键技术/概念 | 代表性论文（序号） | 主要方向 |
|------|--------------|-------------------|----------|
| **生成模型 & 采样加速** | Consistency Models (CM)、Diffusion Models (DM)、Classifier‑Free Guidance (CFG) | 1、3 | ① 通过 **Joint Flow Distribution Learning (JFDL)** 在已训练的 CM 上实现后置 CFG；② **Discrete Meanflow (DMF) Curriculum** 让 Meanflow 在 2000 epoch 内实现一‑步 FID 3.36（CIFAR‑10）。 |
| **多尺度 & 高效 Transformer** | Hierarchical Kernel Transformer (HKT)、信息论近似分析、稀疏注意、矩阵实现 | 2、63、59 | ① HKT 用 **可训练因果下采样 + 1.3125× 计算开销** 兼顾全局‑局部注意；② **RoME** 把 RoPE 重写为矩阵乘法，实现多维 RoPE 的显著加速；③ **集成光学硬件（TFLN MZM）** 替代 Softmax/ Sigmoid，展示 10 GBaud 的模拟非线性。 |
| **大语言模型 (LLM) 安全/行为监控** | LoRA 频谱分析、字典引导、Conformal‑风险控制、Safe‑policy 更新、行为漂移检测 | 4、5、11、34、58、67、87 | ① 低秩 LoRA 频谱可识别微调目标并预测 “有害合规” (AUC≈1.00)；② **DACO** 用 15 k 概念字典 + SAE 实现细粒度安全 steering；③ **CONFIDE** 将 **Conformal Prediction** 应用于 BERT/RoBERTa 的嵌入，实现更可靠的预测集合；④ **CORA** 通过 **Conformal Risk Control** 在 GUI 自动化中提供可调风险上限；⑤ **SafeAdapt** 通过 **Rashomon 集** 保障策略更新后保安全；⑥ **Ouro‑2.6B‑Thinking** 实验表明偏好信息以 **分布式输出模板** 编码；⑦ **单层/多层干预实验** 统一揭示 ICL 任务身份是 **分布式模板**，非局部激活。 |
| **链式思考 (Chain‑of‑Thought, CoT) 理论与蒸馏** | 错误幂律、深度阈值、容量差距、蒸馏评估协议 | 8、10、73 | ① 将 CoT 视为 **树形分类分解**，给出 **critical degree** 与 **optimal depth** 的理论阈值；② 重新审视 **容量差距**，提出 **前后比较评估**，说明在不同 teacher‑student 配对下效果并非单向劣化；③ 通过 **温度‑调节的 confidence‑remask** 达到 **多样性增强** 的采样。 |
| **不确定性、校准与行为关联** | 预测熵、MC‑Dropout、Ensemble、贝叶斯后验、Conformal、风险控制 | 12、17、41、91 | ① 通过 **预测熵** 同时捕捉模型校准错误与对重述敏感性；② **Nexus** 优化器通过梯度相似性推动各任务最小值靠拢，显著提升 OOD 泛化；③ **GOEN** 发现 **CenterLoss** 破坏 OOD 检测，提出 **多尺度 Mahalanobis** 方案。 |
| **图神经网络 & 异构图学习** | 单调性/单调图、Leverage LoRA、渐进注意、分区、流动层 | 22、12、15、44、54、79、84 | ① **Neighbourhood Transformer (NT)** 用 **局部自注意** 处理 **单调 (monophily)** 图，兼顾同质/异质；② **Causal‑invalid aggregation** 警示图‑CA 聚合会破坏因果假设，提出 **最小不可分割单元** 设计；③ **TMUR** 用统一路由解决跨视图不确定性标度不匹配；④ **NOMAD** 在 MPI 环境下实现 **大规模图嵌入**，显著加速 LINE/Node2vec；⑤ **On‑Meter GNN** 将 GCN/GraphSAGE 部署至边缘电表，展示真实边缘推理。 |
| **贝叶斯优化 & 高维采样** | Adaptive Candidate Thompson Sampling (ACTS)、高维稀疏采样、信息几何 | 13、31、37、71 | ① **ACTS** 在 GP 采样时自适应子空间，提升候选点密度；② **GeoPAS** 用 **几何切片** 表征黑箱目标，实现 **10‑倍** 运行时间下降；③ 对 **Mixture‑of‑Experts (MoE)** 给出 **主动容量** 与 **路由组合** 的 **标度律**；④ **随机收缩过程** 证明 **Randomized Kaczmarz/SGD** 达到 **O(1/t^{3/4})** 的收敛。 |
| **合成数据、隐私与数据效率** | Tabular diffusion (TabSyn)、全连接 GAN、混合精度量化、离线‑在线双模 | 14、30、36、62、66、78、88 | ① **TabSyn** 用扩散生成表格数据，满足 **>90%** 召回/精度不降；② **Fully‑Connected NN + 随机化损失** 超越现代 GAN，MMD 速度提升 **数量级**；③ **Batch Distillation** 合成真实‑仿真 **批量蒸馏数据**，实现 **化学过程** 的大规模异常检测；④ **ANTIC** 在 HPC 场景中实现 **时空自适应压缩**，减至 **10⁻³** 存储；⑤ **King‑Wen 序列** 虽有统计显著性但不提升训练；⑥ **KV‑Cache 序列压缩** 用 **语言 Trie** 达到 **>10⁶×** 超压缩；⑦ **EdgeRazor** 通过 **混合‑精度量化‑蒸馏** 在 LLM 上实现 **1.58‑bit** 存储与 **15×** 解码加速。 |
| **强化学习 (RL) 与离线/层次学习** | World‑Model 经验迁移、Goal‑Conditioned Meanflow、Truncated Rectified Flow, 多智能体通信 | 19、20、35、38、55、56、57、64、65、68、70、73、77、81、82、85、86、92 | ① **WOMBET** 生成并筛选不确定性惩罚的离线数据，再 **online‑fine‑tune**；② **Goal‑Conditioned Meanflow** 在离线 GCRL 中加入 **平均速度场**，提升子目标生成；③ **TRFP** 采用 **截断流+确定性‑随机混合** 实现 **一步采样**；④ **SeqComm‑DFL** 通过 **Stackelberg‑序列通信** 实现多智能体协同；⑤ **ACTS** 与 **ACTS** 之外的 **Local‑Search‑to‑Bandit** 框架实现 **O(log³ T)** regret；⑥ **AdaCubic** 将 **自适应立方正则** 融入深度学习，保持 **Newton‑cubic** 收敛；⑦ **ECHO** 通过 **一‑块‑一‑步 Diffusion** 实现 **8×** CXR 报告生成加速；⑧ **SafeAdapt** 通过 **Rashomon 集投影** 保证策略更新安全；⑨ **Meta‑Learned Basis Adaptation (KAPI)** 为线性 PDE 生成 **任务适配基**；⑩ **Lookahead Drifting Model** 引入 **多次漂移项** 提升单步生成质量。 |
| **多任务学习、优化器、梯度调度** | 高级优化器梯度与参数更新脱钩、APT 框架、动态权重、Group‑Adaptive 学习率 | 16、18、24、45、46、48、49、50、53、56、81、84、89、96 | ① **APT** 用 **自适应动量** 把 **高级优化器** 与 **MTL** 梯度解耦；② **DYPO** 将 **Group Alignment Loss** 与 **多教师蒸馏** 融合，动态调节 SFT/RL 权衡；③ **Nexus** 通过 **梯度相似性最大化** 促使不同任务的最小值更靠近；④ **MetaAdamW** 用 **自注意** 动态调节 **学习率+weight‑decay**；⑤ **Multi‑Stage** 方法（K‑API、SEGP‑VAE）在 **物理约束** 下实现稳健训练；⑥ **OASIS、OASIS‑CTR** 在 **在线激活子空间** 中循环更新低维投影，实现 **2×** 内存降低。 |

> **总体趋势**  
> 1. **后置指导 (post‑hoc guidance)** 成为加速 **CM/Meanflow** 采样的主流手段，摆脱对 DM 教师的依赖。  
> 2. **信息论与几何视角** 正在渗透到注意力、图学习、贝叶斯优化、生成模型的算法设计中。  
> 3. **低秩/稀疏适配 (LoRA、SAE、Sparse Attention)** 与 **可解释安全 steering** 深度结合，出现从 “后置安全” 到 “前置细粒度控制” 的完整链路。  
> 4. **不确定性量化 (Conformal, Predictive Entropy, Bayesian Post‑hoc)** 成为 **LLM/Transformer** 在高风险领域（GUI 自动化、医学 VQA、金融风险）部署的必备工具。  
> 5. **离线‑在线协同** 与 **层次规划** 在 RL、离线 GCRL、工业过程监控中不断突破采样与安全瓶颈。  
> 6. **合成数据和压缩技术**（从 tabular diffusion、语言 Trie、KV‑Cache 序列压缩到混合‑精度量化）正大幅降低大模型训练/部署的资源门槛。  

---

## 二、详细论文梳理（按主题划分）

### 1. 生成模型与采样加速  

| # | 题目 | 关键贡献 | 方法特点 | 实验/结果 |
|---|------|----------|----------|-----------|
| 1 | **Post‑Hoc Guidance for Consistency Models by Joint Flow Distribution Learning** | 首次在 **已训练的 Consistency Model (CM)** 上实现 **Classifer‑Free Guidance**（无需 DM 教师） | 将 CM 视作 ODE 求解器，利用 **Gaussian variance‑exploding noise** 进行 **Joint Flow Distribution Learning (JFDL)**，实现可调 “guidance knob” | 在 **CIFAR‑10 / ImageNet‑64** 上显著降低 FID，首次在 CM 中实现有效后置引导 |
| 3 | **Discrete Meanflow Training Curriculum** | 将 **Meanflow** 的连续目标离散化，形成 **Discrete Meanflow (DMF) Curriculum**，在 **2000 epoch** 内达 **FID 3.36 (CIFAR‑10)**，训练成本下降数十倍 | 基于 **预训练 Flow Model** 初始化，利用 **一致性离散化** 形成 curriculum | 证明少‑step / one‑step 采样可在 **极低计算预算** 下实现 |
| 25 | **U‑Cast: A Surprisingly Simple and Efficient Frontier Probabilistic AI Weather Forecaster** | 使用 **U‑Net + Monte‑Carlo Dropout** 的两阶段训练（MAE → CRPS）实现 **前沿气象概率预报**，训练算力仅 **1/10** 领先模型，推理 **11 s** 完成 60‑step 预报 | 仅 **U‑Net** + 简单训练流程，无专用扩散/集成 | 在 **1.5° 分辨率** 上的 **CRPS / Brier** 与 **GenCast / IFS‑ENS** 持平或更佳 |
| 73 | **A Tale of Two Temperatures: Simple, Efficient, and Diverse Sampling from Diffusion Language Models** | 在 **dLLM** 采样阶段加入 **温度‑调节的 confidence‑remask**，兼顾 **速度、质量、样本多样性** | 理论上通过 **fork‑token entropy** 分析，提出 **soft‑tempering** | 在 **pass@k** 与 **pass@NFE** 上显著提升多样性，克服仅追求单样本质量的局限 |

### 2. 多尺度与高效 Transformer  

| # | 题目 | 关键贡献 | 方法特点 | 实验/结果 |
|---|------|----------|----------|-----------|
| 2 | **Hierarchical Kernel Transformer** | **多尺度注意**：可训练因果下采样 + **凸组合** 跨层 score 矩阵；计算成本 **≤ 4/3** 标准注意 | 通过 **信息论近似误差分解** 给出理论误差界，证明 **单头注意 + 因果卷积** 为特例 | 在 **ListOps / CIFAR‑10 seq / IMDB char** 上提升 **4.77pp / 1.44pp / 7.47pp**，开销仅 **1.31×** |
| 63 | **Efficient Matrix Implementation for Rotary Position Embedding** | 把 **RoPE** 的向量拆分/合并改写为 **统一矩阵运算 (RoME)**，一次性完成 **多维 RoPE**，大幅提升硬件利用率 | 兼容 **多维 (2D/3D) RoPE**，无需手工分块 | 在 **NPU** 上实现 **算子层加速**，全模型推理约 **15%** 下降 |
| 59 | **Integrated electro‑optic attention nonlinearities for transformers** | 使用 **TFLN Mach‑Zehnder Modulators** 实现 **模拟 Softmax/Sigmoid**，在 4‑bit 量化下仍保持竞争精度 | **光学‑电子协同** 计算，最高 **10 GBaud** 编码速率 | 在 **ViT / LLM** 上保持准确度，显著降低 **latency**（软硬件协同示例） |
| 30 | **Synthesizing real‑world distributions from high‑dimensional Gaussian Noise** | 通过 **全连接 NN + 随机化损失** 将 **Gaussian** 直接映射到目标分布，MMD 逼近速度是现代 GAN 的 **数量级** | 仅 **FC 网络**，不需对抗训练 | 在 **25** 种表格数据上优于 **GAN/VAEs**，训练时间 **数十倍** 加速 |
| 31 | **GeoPAS: Geometric Probing for Algorithm Selection** | 用 **多尺度二维切片** 描述黑箱函数几何特征，结合 **有效视觉池化** 与 **先验** 实现 **算法选型** | 在 **12** 算法组合上，将 **平均运行时间** 从 **30.37** 降至 **≈3.1** | 实验覆盖 **单目标黑箱** 与 **跨问题迁移** |

### 3. 大语言模型安全、行为监控与可解释性  

| # | 题目 | 关键发现/方法 | 实验亮点 |
|---|------|----------------|----------|
| 4 | **Spectral Geometry of LoRA Adapters** |
