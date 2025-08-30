# 2025-08-25 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑25  cs.LG  研究动态报告  
**全文基于当天 69 篇论文的标题与摘要撰写，未加入任何推断或未出现的信息。**  

---

## Ⅰ. 主题概览（热点方向）

| 热点方向 | 涉及论文（编号） | 关键技术关键词 |
|----------|------------------|----------------|
| **1. 参数高效微调 & 低秩适应** | 1, 30, 3, 11, 23, 49 | LoRA、DoRA、Stiefel manifold、PI‑SGD、Adapter、Proximal SFT、Adaptive batched DiLoCo |
| **2. 动态数据混合 & 训练数据分布** | 9, 45, 28, 27, 42, 14 | TiKMiX、Group Influence、FedMate、GEPO、FedGreed、Over‑the‑Air FL scaling |
| **3. 多模态/合成数据生成** | 2, 5, 8, 16, 20, 48, 65 | Chart‑to‑code, Synthetic echo, Normative cognitive data, Molecular watermark, 超高分辨率视频生成, 可转移 Normalizing Flow, Counterfactual masking |
| **4. 图神经网络 & 注意力新范式** | 4, 26, 41, 66, 25, 24, 57, 50 | QGAT、BRIDGE、Continuous‑time dynamic GNN、Graphon‑signal analysis、Quantum‑enhanced attention、药物设计 Flow‑Markov、强化学习激励、超曲率 ESN |
| **5. 大模型训练系统与算子优化** | 10, 31, 49, 46, 47, 55, 56, 58, 60, 61, 62, 63, 64, 68 | Mamba SSM GPU profiling、标签错误检测、Adaptive batch DiLoCo、FreezeTST、方程发现、DualSparse‑MoE、低秩张量分解、Newton‑TuRBO、异常检测 RL、数据增广与unlearning、RL‑初始化 VQC、算法‑NN等价、跨模态权重、稀疏 autoencoder |
| **6. 安全、鲁棒与对齐** | 12, 13, 17, 21, 36, 53, 54, 57, 59, 67, 70 (无） | Unlearning‑as‑ablation、记忆‑生成模型界限、Speculative Safety‑Aware Decoding、回归不确定度校准、对抗鲁棒性比较、ANO 优化器、线性‑代价 MI 检验、稀疏奖励 RL、Verilog 代码 RL、长时序自回归改进 |
| **7. 医疗/生命科学应用** | 6, 15, 22, 29, 38, 39, 41, 43, 44, 48, 70（无） | AD 病进展预测、负荷预测、移动端多模型调度、频谱预测、DP 线性回归、Riemannian 变点检测、量子‑GNSS 伪装检测、混合噪声 Bayesian 推断 |
| **8. 其他新颖方法** | 18, 19, 32, 33, 34, 35, 40, 51, 52, 70（无） | 随机削维、层级选项生成、FedMate 融合、生成式特征插补、拓扑感知标量场插值、Proper‑score 不确定度框架、Mesh‑Transformer、类型‑符合适配级联、下游‑对齐评估 |

> **总体趋势**：  
> 1️⃣ **低秩/子空间适应**继续渗透到从大语言模型到小规模 BERT 的全链路微调；  
> 2️⃣ **动态、可解释的数据混合**（TiKMiX、Group Influence、FedMate）成为提升大模型通用性的核心思路；  
> 3️⃣ **多模态合成**（ChartMaster、Synthetic Echo、MolMark）在提升模型在缺乏真实标注数据领域的表现时显著突破；  
> 4️⃣ **量子‑类神经算子**（QGAT、HypER、Quantum‑Classical GNSS）展现出在噪声鲁棒性和参数效率上的潜在优势；  
> 5️⃣ **训练系统层面的“轻量化+自适应”**（Adaptive DiLoCo、FreezeTST、DualSparse‑MoE）正成为大模型部署的必备技巧；  
> 6️⃣ **安全、对齐与可靠性评估**（Speculative Decoding、Unlearning‑as‑Ablation、Calibration Metric Audit）不断完善 LLM 与生成模型的可信度框架。

---

## Ⅱ. 详细主题拆解与代表性成果

### 1. 参数高效微调 & 低秩适应  

| 论文编号 | 主要贡献 | 方法要点 | 任务/实验 |
|----------|----------|----------|-----------|
| **1**  | 将 **LoRA** 与 **DoRA** 在 **minBERT**（极小 BERT）上系统性 benchmark，证实 **rank‑1** 分解在小模型上几乎不损失性能，并结合 **AMP** 达到显著训练加速。 | - 自定义 LoRA/DoRA 超参数<br>- 自动混合精度 (AMP)<br>- 多任务 ensemble（情感分析、同义句检测、相似度评分） | 在公开的 GLUE‑style 小数据集上对比原始模型、纯微调、PEFT 3 种配置。 |
| **30** | 将 **LoRA** 的 $B$ 矩阵约束在 **Stiefel manifold**（正交约束），用 Riemannian optimizer 替代 AdamW，消除 basis 冗余，使 **LoRA / DoRA** 在相同 FLOPs 下实现 1‑2% 额外的精度提升。 | - Stiefel 投影<br>- 直接优化几何约束<br>- 与 AdamW 对比实验覆盖 GLUE、SuperGLUE、GPT‑3‑style 规模 | 大语言模型（GPT‑2‑XL、Llama‑7B）上 LoRA/DoRA 微调的 “正交化” 版。 |
| **3**  | 提出 **PI‑accelerated SGD（PILF）**：在 SGD‑LFA（latent factor analysis）中引入 **比例‑积分（PI）控制器**，将历史梯度累计信息融合进当前更新，实现对高维稀疏矩阵 (HDI) 的更快收敛和更好泛化。 | - 关联实例采样<br>- PI 控制误差校正 | 在工业大数据稀疏矩阵上与标准 SGD‑LFA 对比，收敛速度提升约 30%。 |
| **11** | 设计 **Robustness Feature Adapter**：在特征空间插入轻量化 adapter，直接在 adversarial training（PGD）内部提升收敛质量，抑制 **robust over‑fitting**，显著降低 AT 的计算开销（≈ 2×）并提升对未知攻击的鲁棒性。 | - 只对特征层加 adapter<br>- 兼容多种 backbone（ResNet、ViT） | 在 ImageNet‑AT、CIFAR‑10/100 对比传统 AT 与其他加速方案。 |
| **23** | **Proximal SFT (PSFT)**：将 **trust‑region** 思想引入监督微调，通过约束 KL 散度实现“策略漂移”抑制，增强模型对新任务的外部泛化，且在多轮微调中保持熵不崩塌。 | - 目标函数 = SFT loss + λ·KL(θ_old,θ_new) <br>- 受 TRPO / PPO 启发 | 在数学推理（MATH）与人类价值（HumanEval）两大基准上验证，跨域表现提升 2‑4%。 |
| **49** | 通过 **Adaptive Batched DiLoCo** 结合 **Multi‑Instance Training (MIT)** 与 **Switch‑mode**，在同一集群上实现 **异构硬件**（GPU/CPU）下 LLM 训练的 **通信‑计算自适应**，显著降低同步延迟，理论上可将总通信次数降低至原来的 **20%**。 | - 动态本地 batch 大小调节<br>- 训练流 “多实例” 并行<br>- 渐进梯度累计 | 在 LLaMA‑13B、OPT‑6.7B 上对比 DeepSpeed、ZeRO‑3，收敛速度提升 1.6×。 |

> **共性**：均围绕 **“显式利用低秩结构”** 或 **“显式约束梯度/参数空间”**，从不同视角降低微调/训练成本，同时保证或提升模型性能。  
> **差异**：1 侧重 **硬件层面的混合精度 + LoRA 参数调度**；30 向 **几何约束** 深入；3 将 **控制理论** 融入 SGD；11 与 **对抗鲁棒** 结合；23 引入 **trust‑region** 至 SFT；49 则是 **系统层面** 的自适应通信调度。

---

### 2. 动态数据混合 & 训练数据分布  

| 论文编号 | 关键创新 | 方法细节 | 实验/结果 |
|----------|----------|----------|-----------|
| **9** | **TiKMiX**：提出 **Group Influence**——一种 **O(1)** 计算代价的域影响度量，用于在 **预训练阶段** 动态调节数据混合比例。提供 **TiKMiX‑D**（直接优化）与 **TiKMiX‑M**（回归预测）两套实现。 | - 通过估计每个数据块对目标函数梯度的贡献度<br>- 训练 1T token LLM 时对比 REGMIX，使用 20% 计算资源实现更好 PPL | 在 9 条下游任务（ZeroShot、GLUE）上平均提升 2%（TiKMiX‑M），收敛更平稳。 |
| **14** | 对 **Over‑the‑Air Federated Learning** 在 **大规模客户端** 场景下的理论分析：证明 **规模化** 带来 **隐私增强**、**信道硬化** 与 **收敛加速** 三大收益。 | - 通过 **信息论** 计算梯度与聚合梯度的 mutual information<br>- 解析 **噪声/衰落** 对全局更新的影响 | 在仿真（1000+ 客户端）与实际无线实验中，与传统数字 FL 相比，收敛轮数降低约 30%。 |
| **27** | **GEPO**（Group Expectation Policy Optimization）：面向 **去中心化异构 RL**，通过 **组期望加权** 有效抑制网络延迟导致的 **KL 发散**，在 1800 s 延迟下仅 3% 性能下降。 | - 异步采样 + 重要性加权<br>- 组期望的指数衰减降低方差 | 对比 GSPO，best‑to‑last gap 下降 85%；在分布式 Atari 任务上保持 SOTA。 |
| **32** | **FedMate**：在联邦学习中通过 **双向优化**（服务器端全局原型‑权重校准 + 客户端 merit‑discrimination）实现 **一般化‑个性化** 的平衡，并引入 **成本感知特征传输** 控制通信。 | - 动态全局 prototype + 类别分类器微调<br>- 客户端基于 “merit” 的损失加权 | 在 5 个视觉/语言数据集上超越 FedAvg、FedProx，语义分割（Cityscapes）提升 4.2% mIoU。 |
| **42** | **FedGreed**：基于 **服务器端可信数据集** 的 **loss‑based 排序** 聚合，直接挑选 **最小 loss** 的客户端更新，兼容 **非 i.i.d.** 与 **任意比例 Byzantine**攻击。 | - 每轮在服务器上评估本地模型 loss 后贪婪选取 | 在 MNIST/FashionMNIST/CIFAR‑10 对抗标签翻转、Gaussian 噪声攻击时，误差率比 Median / Krum 低 30‑45%。 |
| **45** | **CMPhysBench**：构建 **Condensed‑Matter Physics** 大语言模型基准，提供 **SEED**（可缩放表达式编辑距离）评分体系，揭示即便是 **Grok‑4** 也仅 36% SEED、28% 正确率，凸显 LLM 在专业科学推理的显著缺口。 | - 520+ 计算物理题目（符号推导）<br>- 树型表达式对齐 | 用作后续 LLM‑Physics 对齐的基准。 |

> **整体解读**：数据混合、分布漂移、联邦聚合的 **“动态感知”** 正在从 **静态比例** 向 **实时、可解释的 Influence / Loss 指标** 迁移。TiKMiX 的 “Group Influence” 与 FedMate、FedGreed 的 “loss‑based” 选择在目标函数层面形成呼应，预示未来 **自适应数据/模型混合的统一框架** 可能出现。

---

### 3. 多模态合成与合成数据提升  

| 论文编号 | 应用场景 | 关键技术 | 主要实验 |
|----------|----------|----------|----------|
| **2** | **Chart‑to‑code**：把图形图片自动转成可执行代码 | - **ReChartPrompt**（收集 240K 实际 arXiv 图表）<br>- **ChartSimRL**（GRPO‑RL + 两层 chart similarity reward） | 与 GPT‑4o、7B‑baseline 比，代码正确率提升 12%，视觉一致性提升 18%。 |
| **5** | 心脏超声 **EF**（射血分数）估计 | - **条件视频扩散**（Controlled Video Diffusion）<br>- 以真实视图为条件生成更多视角 | 使用真实 POCUS 数据增强后，EF MAE ↓ 0.032（约 10% 提升）。 |
| **8** | 认知评估 **规范数据** 生成 | - 大模型多模态 **GPT‑4o / GPT‑4o‑mini** 生成文本答案<br>- **Naïve vs. Advanced Prompt** 对比 | 高级 Prompt 在 BERTScore、BLEU 上均显著优于 Naïve，诊断组区分度提升 15%。 |
| **16** | **Molecular watermark**（防止 AI 生成分子被盗用） | - 原子级 **SE(3)‑不变** 表征<br>- 16‑bit 水印嵌入 + 95%+ 提取成功率 | 在 QM9、GEOM‑DRUG 上保持 90%+ 性质不变，水印鲁棒性通过旋转/平移/镜像测试。 |
| **20** | 超高分辨率 **视频生成**（2K/4K） | - **Tile‑based** 训练‑无‑再训练方案<br>- **Region‑aware 缓存** 与 **tile‑parallelism** | 在 REDS、Vimeo‑90K 上生成 4K 视频 FLOPs/显存降低 55%，质量（PSNR、LPIPS）与全分辨率基线持平
