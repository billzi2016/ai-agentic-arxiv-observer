# 2025-06-18 · cs.LG · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑18 cs.LG（机器学习）每日研究动态报告**  
*共 83 篇论文（第 1/1 部分）*  

---

## Ⅰ. 当日研究热点概览  

| 主题 | 涉及论文数 | 主要技术趋势 |
|------|------------|--------------|
| **大模型（LLM）安全、可解释与隐私** | 13 | Hallucination 诊断、跨模型安全（LoX、SecP‑Tuning、RePCS、AutoRule、DBellQuant、Polysemanticity PRISM、LLM 代码风格鉴别） |
| **优化算法与训练效率** | 12 | 新型强化学习超参搜索（SPG）、Muon/Lion‑𝒦 约束解释、High‑Precision 网络（HiPreNets）、Stable‑Gradients、SGD 线性代数简化、Kronecker‑SVD PEFT（SoKA），以及低内存 DP（DP‑GRAPE） |
| **联邦学习 / 分布式学习** | 9 | Centroid 逼近下界（Centroid Approx.）、PNCS 客户端挑选、FedWB（Wasserstein Barycenters）、FL‑BrainAGE、ImprovDML（拜占庭+DP）、DP‑GRAPE、模型融合（Retrofit） |
| **生成模型 & Diffusion 扩散** | 9 | 探索‑熵最大化（Maximum‑Entropy Diffusion）、Schrödinger‑Bridge FWI、Diffusion‑Transformer 分子构象（DiTMC）、图像生成“创造力”分析、Rectified Flow 边界约束、Acoustic Waveform Inversion、Diffusion‑Based 轨迹相似度 |
| **可解释性、可验证性、可靠性** | 10 | XAI 体系化评估（VXAI）、像素级认证解释（Randomized Smoothing）、机器学习可忘记性的验证调查、Polysemanticity（PRISM）、SAE 密集特征分析、机器学习不确定性 VS 人类感知、对比学习的主动学习理论 |
| **图/时空图网络 & 结构学习** | 8 | 时空图网络过压（Over‑squashing）、稳健同质学习（RHO）、图‑基公平标签校正（GFLC）、OT 基础度量学习（Global Ground Metric），以及 VLSI 设计相似度（Pieceformer） |
| **强化学习 & 奖励建模** | 5 | 奖励模型综述、Zero‑Shot RL 在部分可观测下、Corruption‑Averse AWR、Stable‑Gradients RL、Policy‑Trajectory 观察学习（Learning Algorithms in the Limit） |
| **应用驱动的机器学习** | 16 | 交通缺失数据填补（NCPF）、电动汽车充电基础设施（DOVA‑PATBM）、供应链金融信用风险（QRGMM+DeepFM）、临床实验室预测（Universal Lab Model）、高效分子动力学（KD 框架）、冰山漂移（IDRIFTNET）、EV 充电、医学轨迹（DeepJ）、ICU 死亡预测、土壤 GHG 预测（KG‑FGNN）等 |

> **总体趋势**：  
> 1. **大模型安全与可解释** 成为跨学科焦点，往往与隐私保护（MPC、DP）并行展开。  
> 2. **轻量化与高效微调**（SPG、SoKA、DP‑GRAPE）继续突破传统大模型微调的算力瓶颈。  
> 3. **联邦/分布式学习的鲁棒性** 越来越多地关注拜占庭容错、梯度正则化以及客户端多样性挑选。  
> 4. **生成模型的探索性利用**（熵最大化、Schrödinger‑Bridge）显示出在科学计算（地震、流体）中的潜力。  
> 5. **理论层面的可验证性**（机器忘记、主动学习、对比学习）为实际系统提供更可靠的安全底线。  

---

## Ⅱ. 代表性工作按主题细分  

### 1. 大模型安全、隐私与可解释  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 | 备注 |
|------|------|----------|----------|-------------|------|
| **[4]** | **HEAL** | 首次系统化研究基于 LLM 的具身代理在场景‑任务不一致时的幻觉现象。 | 构造 12 种模型 + 2 种仿真环境的 **hallucination probing set**，实现 40× 幻觉率提升以评估模型鲁棒性。 | 长时序导航任务（Scene‑Task 不匹配） | 为具身 AI 提供 “幻觉率” 评价基准。 |
| **[46]** | **LoX** | 通过 **Low‑Rank Extrapolation**（LoX）在无需再训练的情况下提升 LLM 对细调攻击的安全性。 | 识别安全子空间对细调高度敏感，直接在低秩子空间外推，使参数进入更平坦区域。 | 多种 LLM（对齐模型）在 benign / malicious fine‑tuning 场景下 | 攻击成功率下降 11%–54%。 |
| **[15]** | **SecP‑Tuning** | 第一次在 **MPC** 环境下实现高效 **Prompt Tuning**，实现 12‑16× 计算加速、20‑17× 通信压缩。 | 前向‑Only Tuning（FoT）+ 隐私保护 Random Feature Attention（RFA）取代 softmax。 | LLM 在医疗、金融等隐私敏感任务的 few‑shot 调优 | 只做前向计算，无梯度泄露。 |
| **[36]** | **RePCS** | 提出 **Retrieval‑Path Contamination Scoring** 检测 RAG 系统是否仅凭检索信息产生输出。 | 计算查询‑仅模型与检索‑增强模型输出分布的 KL 散度，给出 PAC‑style 阈值。 | Prompt‑WNQA 基准 | ROC‑AUC 0.918，延迟 < 4.7%（T4 GPU）。 |
| **[49]** | **AutoRule** | 自动从偏好反馈中抽取**规则‑奖励**，提升 RLHF（Llama‑3‑8B）在 AlpacaEval2.0/MT‑Bench 上的表现。 | 三阶段：推理模型解释偏好 → 规则抽取 → 语言模型验证计分。 | 人类偏好数据 → 规则‑奖励混合 | 减少 reward‑hacking，提升 28.6% length‑controlled win rate。 |
| **[62]** | **Fractional Reasoning** | 在推理阶段通过 **潜在 steering 向量** 实现对推理深度的连续调节。 | 只需对已有 LLM 进行向量伸缩，无需模型再训练。 | GSM8K、MATH500、GPQA | 在 breadth 与 depth 两类推理策略均显著提升。 |
| **[68]** | **Pieceformer** | 使用 **Hybrid Message‑Passing + Linear Transformer** 为 VLSI 设计提供可伸缩的图相似度度量。 | 线性 Transformer + 分区训练管线，显著降低显存。 | CircuitNet（合成/真实） | MAE 降低 24.9%，真实设计组聚类全部成功。 |
| **[71]** | **Learning to Adapt Frozen CLIP** | 为 **Few‑Shot Test‑Time Domain Adaptation** 引入 **输入空间学习**（side‑branch + revert attention）补强 CLIP。 | 文本特征贪心增强 + 域提示生成，实现 ViT‑B/16 上的 +5.1 F1（iWildCam）等提升。 |
| **[72]** | **LLM Code Stylometry** | 首个针对生成代码的 **作者归属** 任务，构建 **CodeT5‑Authorship** 与 **LLM‑AuthorBench**。 | 仅使用 encoder 输出 + 两层 classification head。 | 32k C 程序（8 种 LLM） | 二分类 97.56% 准确率，五类 95.40%。 |
| **[79]** | **DBellQuant** | **双钟形变换**（Dual‑Bell）实现近 1‑bit 权重量化、6‑bit 激活，保持 LLaMA2‑13B 在 Wikitext2 上 perplexity 14.39。 | Learnable Transformation + 逆变换平滑激活分布。 | 大语言模型后训练量化 | 超越 BiLLM 等前沿。 |
| **[43]** | **Task‑Agnostic Experts Composition** | 通过 **Zero‑Shot Expert Ensembling** 实现组合学习，显著提升连续学习基准的准确率且计算成本更低。 | 零样本专家模型集合，任务无关的组合策略。 | 多任务组合学习基准 | 展示了“专家‑组合”在持续学习中的潜力。 |
| **[38]** | **PRISM** | 解决 LLM 中 **多概念（polysemantic）特征** 的描述不足，提供 **多概念特征描述框架**。 | 同时输出单/多概念描述，提供 polysemanticity score。 | 大语言模型内部特征解释 | 超越单概念描述方法。 |
| **[51]** | **Dense SAE Latents Are Features** | 证明稀疏自动编码器中 **密集潜特征** 并非噪声，而是具有明确功能（位置追踪、上下文绑定等）。 | 抗对称对偶、层级功能演化分析。 | 语言模型内部特征 | 为 SAE 解释提供新视角。 |

> **共性**：这些工作围绕 **“安全‑可解释‑高效”** 三大需求展开，既有 **测试‑评估方法**（HEAL、RePCS、VXAI、Certified Explanations），也有 **防御/稳健技术**（LoX、SecP‑Tuning、AutoRule、Fractional Reasoning），更有 **模型压缩/量化**（DBellQuant、LoX）与 **代码/行为鉴别**（CodeT5‑Authorship、PRISM）等。

---

### 2. 优化算法、训练效率与理论分析  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/数据集 | 备注 |
|------|------|----------|----------|-------------|------|
| **[1]** | **Sequential Policy Gradient (SPG)** | 通过 **一次前向传播生成 padded state‑action 轨迹**，实现超轻量在线超参优化。 | 基于 DeepSeek‑V3 多token 预测网络的 **临时模块** 扩展。 | 5 大数据集：ImageNet / COCO / GLUE / SQuAD / SUPERB | 性能提升 +0.2%~7%，计量成本显著降低。 |
| **[2]** | **Muon under Spectral Norm Constraints** | 将 Muon 优化器映射到 **Lion‑𝒦** 框架下的 **核范数**，解释其隐式正则化为 **谱范数约束**。 | 理论证明 + 通过不同凸映射 𝒦 推导新族算法。 | 通用深度学习优化 | 为 Muon 提供严谨理论支撑。 |
| **[3]** | **HiPreNets** | **多阶段残差细化** 训练框架，显著降低 **L∞**（最坏误差）并逼近机器精度。 | 逐层残差学习 + 高误差区域自适应采样、局部贴图、边界感知。 | Feynman 回归基准、20‑维电力系统 ODE | RMSE / L∞ 大幅下降，推断加速 238×。 |
| **[17]** | **When and How Unlabeled Data Provably Improve In‑Context Learning** | 证明 **多层/循环 Transformer** 能通过 **多项式估计器** 隐式利用缺标签数据。 | 与 EM 对齐的多项式结构、深度指数级提升。 | 二元 GMM 演示 + 真实表格基准 | 为 ICL 的半监督能力提供理论依据。 |
| **[40]** | **Stable Gradients for Stable Learning at Scale in Deep RL** | 通过 **梯度流稳定化干预**（简易层级修改）缓解大规模网络深度/宽度带来的非平稳性。 | 与 PPO/IMPALA 等主流 RL 算法兼容。 | 多环境、多网络规模实验 | 让深度 RL 能在更大模型上保持性能。 |
| **[37]** | **A Simplified Analysis of SGD for Linear Regression with Weight Averaging** | 用 **线性代数** 重塑已有 SGD 偏差‑方差界，去除 PSD 操作。 | 结果等价于 Zou‑2021，但更易推广至 mini‑batch、学习率调度。 | 线性回归理论 | 提供教学友好版本的 SGD 分析。 |
| **[45]** | **DP‑GRAPE** | 通过 **随机高斯投影** 替代 SVD，显著降低 **DP‑Adam** 的内存占用（≥63%）并保持 DP‑SGD 效用。 | 梯度在投影空间中 privatized，利用梯度奇异值谱平坦化特性。 | Vision Transformer 预训练、RoBERTa‑Large 微调、OPT‑6.7B | 支持 6.7B 参数 LLM 的 DP 训练。 |
| **[41]** | **DAILOC** | **Domain‑Incremental Indoor Localization**，同时解决设备异构
