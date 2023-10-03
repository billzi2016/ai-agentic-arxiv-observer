# 2023-09-28 · cs.LG · Part 1/1

> 论文数：65 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑09‑28  cs.LG（机器学习）当日研究动态报告**  
（共 65 篇论文，按研究主题归类并逐篇概括核心贡献、方法要点、实验设定及创新点）

---

## 一、整体概览

本日的 cs.LG 版面呈现出 **四大热点**：

1. **模型鲁棒性 & 可解释性**  
   - 对抗样本的不可避免性、对抗鲁棒性与可行动解释之间的权衡、以及对抗扰动中可感知特征的发现（[1],[26],[60]）。

2. **自监督、特征归一化与高效表示学习**  
   - 非对比学习动力学的理论澄清、特征归一化在防止表示坍塌中的作用（[2]）；  
   - 大规模自监督图/时间序列模型的组合与生成（[3],[7],[9],[25],[31]）。

3. **大模型（LLM）微调、量化与边缘部署**  
   - 2/3‑bit 低位量化 LoRA（ModuLoRA）实现 65B 参数模型在单卡 24 GB GPU 上微调（[5]）；  
   - 通过多样化 f‑divergence 的 Direct Preference Optimization（f‑DPO）提升对齐与多样性（[11]）；  
   - LLM 在 6G 边缘的部署挑战与技术路线（[42]）。

4. **联邦学习、连续学习与跨域协作**  
   - 低冗余蒸馏（LoRD）提升 CL 效率；  
   - 反 Matthew 效应的公平 FL（[16])；  
   - 异构联邦学习的相关性学习（FCCL+）与去除灾难性遗忘（[12])。

其余工作则集中在 **神经微分方程、物理模拟、时间序列原型、医学风险预测、强化学习效率界限、可解释图嵌入等**，显示出机器学习向 **科学计算、健康医疗、金融与产业应用** 的持续渗透。

下面按照上述主题逐一展开，**每篇论文均给出核心贡献、方法特点、实验场景以及与同类工作的差异**。

---

## 二、热点主题与代表性工作

### 1. 对抗鲁棒性、可解释性与人类可感知特征

| 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Adversarial Examples Might be Avoidable** | 证明 **数据分布的体积集中性** 决定是否存在鲁棒分类器；对低维线性子空间数据给出 **基于多面体的鲁棒保证**。 | 利用 **数据依赖的多面体（polyhedral）证书**，改进了可证明鲁棒性的下界。 | 在合成的低维子空间数据上对比现有可证明证书，显示更紧的鲁棒界。 |
| **[26] On the Trade-offs between Adversarial Robustness and Actionable Explanations** | 首次系统化 **鲁棒模型 vs. 可行动解释** 的理论/实验分析；给出 **成本/有效性** 的上、下界。 | 对 **线性与非线性模型** 推导鲁棒性对 recourse 成本的影响；实验覆盖 5 项真实数据集。 | 结果显示鲁棒模型显著提升解释成本、降低有效性。 |
| **[60] Investigating Human-Identifiable Features Hidden in Adversarial Perturbations** | 揭示对抗扰动中 **可被人类感知的特征**（masking 与 generation 效果），并量化其跨攻击算法的相似性。 | 使用 **像素级标注** 抽取人类可识别特征，验证这些特征可单独驱动攻击成功。 | 在 5 种攻击、3 个数据集上实验，表明特征跨模型具有高度迁移性。 |

**共性**：三篇均关注 **对抗扰动的本质**，但切入点不同——[1] 从 **分布几何** 解释可避免性；[26] 将 **鲁棒性与可解释性** 进行权衡分析；[60] 则用 **可感知特征** 解释对抗攻击的可解释性。  

**创新点对比**：  
- [1] 给出 **数据体积集中** 的可证鲁棒性条件，提供了**理论可避免性**的全新视角。  
- [26] 在 **可行动解释** 领域首次给出 **鲁棒性对成本的显式界**。  
- [60] 从 **视觉感知** 出发，提供了 **对抗扰动中人类可解释特征** 的实证证据，打开了 **人机交互式防御** 的可能性。

### 2. 自监督学习、特征归一化与生成模型组合

| 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **[2] Feature Normalization Prevents Collapse of Non-contrastive Learning Dynamics** | 通过 **余弦损失**（cosine loss）对 **非对比学习** 动力学进行 6 阶分析，证明 **特征归一化** 能天然生成**稳定平衡**，防止表示坍塌。 | 将 L2 → 余弦损失，引入 **第六阶微分方程**，推出稳态解。 | 对 BYOL/SimSiam 进行模拟与实际训练，展示在强正则化下仍不坍塌。 |
| **[3] Compositional Sculpting of Iterative Generative Processes** | 提出 **Compositional Sculpting** 框架，使 **GFlowNet、Diffusion** 等迭代生成过程可通过 **二元运算（调和均值、对比）** 进行组合并实现 **分类器指导采样**。 | 通过 **平衡条件** 与 **分类器引导** 统一多模型目标分布；实现 **多分布的 harmonic mean / contrast**。 | 在图像与分子生成任务上对比单模型基线，展示更好的多目标覆盖与样本质量。 |
| **[7] Generative Semi-supervised Learning with Meta-Optimized Synthetic Samples** | 用 **生成式 foundation model** 合成 **synthetic unlabeled样本**，实现 **无真实未标记数据** 的 SSL；通过 **元学习** 优化生成过程。 | 交替优化 (i) 生成模型 latent 以匹配真实标记分布；(ii) SSL 分类器在真实 + 合成未标记上训练。 | 在 CIFAR‑10/100 等数据集上，合成 SSL 超越传统使用真实未标记的基线且在极少标记情形下更显优势。 |
| **[9] Max‑Sliced Mutual Information** | 设计 **max‑sliced MI (mSMI)**：对高维变量做 **低维投影后互信息最大化**，在保留 CCA 线性优点的同时捕获非线性依赖。 | 提出 **可微分投影网络 + 神经估计器**，并给出 **非渐进误差界**。 | 在独立性检验、多视图表示学习、算法公平性、生成建模四类任务中均优于 CCA、MI、MINE 等方法。 |
| **[25] Diverse and Aligned Audio‑to‑Video Generation via Text‑to‑Video Model Adaptation** | 首次实现 **音频‑视频生成** 同时兼容 **文本‑音频双条件**；基于 **轻量 adaptor** 将 **音频特征映射到文本‑视频模型输入空间**。 | 采用 **预训练文本‑视频模型 + 预训练音频编码器 + adaptor**，并提出 **AV‑Align** 评价对齐度。 | 在三大数据集上显著提升 **语义一致性** 与 **时序对齐**，客观指标与主观评审均领先。 |

**共性**：这些工作都致力于 **降低监督成本**（[2] 防止坍塌提升训练稳定性、[3] 组合生成、[7] 合成 unlabeled、[25] 多模态对齐），并通过 **理论分析 + 实验验证** 展示优势。

**细分亮点**：

- **[2]** 为非对比学习提供 **六阶动力学理论**，解释了 **特征归一化** 的关键作用；  
- **[3]** 通过 **“二元运算”** 把 **迭代生成过程** 视作 **可组合的概率算子**，在 **GFlowNet** 与 **Diffusion** 上均可落地；  
- **[7]** 打破传统 SSL 必须拥有大规模未标记数据的假设，提出 **synthetic‑driven SSL**；  
- **[9]** 用 **投影最大化** 将 **信息论** 与 **线性投影** 结合，提供 **可扩展、可解释** 的依赖度量；  
- **[25]** 通过 **Adaptor** 桥接 **音频-文本-视频** 三模态，实现 **“音+文” 双条件生成**，并提供 **AV‑Align** 指标，推动跨模态生成评估。

### 3. 大模型微调、量化与边缘部署

| 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **[5] ModuLoRA: Finetuning 2‑Bit LLMs on Consumer GPUs** | 首次实现 **2‑bit/3‑bit LLM** 微调，仅需 **1 张 24 GB GPU**；集成 **任意量化器** 与 **LoRA**（低秩适配）。 | 在 **黑盒量化模块** 上实现 **量化无关的反向传播**，自适应恢复低精度权重；使用 **QuIP# (2‑bit)**、**OPTQ (3‑bit)**。 | 在文本分类、NLI、指令微调、摘要 ROUGE 上均超越 4‑bit、8‑bit 基线；开源 **llmtune**。 |
| **[11] Beyond Reverse KL: Generalizing Direct Preference Optimization with Diverse Divergence Constraints** | 将 **Direct Preference Optimization (DPO)** 推广到 **多种 f‑divergence**（Jensen‑Shannon、forward KL、α‑divergence），实现 **更高效的监督式对齐**。 | 解析 **KKT 条件**，消除 **Bradley‑Terry 正规化常数** 估计需求；在 **多 divergence** 下直接映射奖励 → 策略。 | 在 LLaMA 系列模型上对比 PPO，展示 **更佳的 ECE** 与 **生成多样性**。 |
| **[42] Pushing Large Language Models to the 6G Edge** | 综述 **LLM 在 6G 边缘计算** 的动机、挑战及技术路线；提出 **split learning / parameter‑efficient fine‑tuning / quantization / parameter‑sharing inference** 方案。 | 结合 **MEC 架构** 与 **LLM 资源限制**，系统化描述 **训练 & 推理** 两大场景。 | 该文为 **position paper**，提供未来 6G‑LLM 交叉研究的方向图。 |
| **[19] Transformer‑VQ: Linear‑Time Transformers via Vector Quantization** | 通过 **向量量化 (VQ) 键** 与 **缓存机制** 将 **自注意力计算** 从 **O(N²)** 降至 **O(N)**，实现 **8k–131k** 长序列的 3‑12 倍加速。 | 采用 **VQ‑encoded keys** + **cache**，实现 **线性时间 softmax**。 | 在 Enwik8、PG‑19、ImageNet64 上取得 **竞争性 ppl / bpb**，且推理明显更快。 |
| **[14] DeepPCR: Parallelizing Sequential Operations in Neural Networks** | 将 **层序、扩散步序** 视为 **线性方程组**，利用 **Parallel Cyclic Reduction** 将 **O(L)** 降至 **O(log₂L)**，实现 **30×（前向）/200×（后向）** 加速。 | 通过 **系统方程解法** 并行化 **MLP、ResNet、Diffusion** 的前/后向传播。 | 在 1024‑层 ResNet 与 8k‑32k 步扩散模型上验证显著加速。 |

**共性**：全部聚焦 **提升大模型的训练/推理效率**，但侧重点不同：

- **[5]** 将 **量化 + LoRA** 结合，实现 **极低位微调**；  
- **[11]** 在 **RLHF 替代方案** 中引入 **多样 divergence**，提升 **对齐/多样性**；  
- **[19]** 与 **[14]** 均从 **算法层面**（attention & sequential ops）优化 **时间复杂度**；  
- **[42]** 提供 **系统层面** 的 **6G‑Edge** 路线图，呼应 **资源受限** 场景。

### 4. 联邦学习、持续学习与异构协同

| 论文 | 核心贡献 | 方法要点 | 实验/评估 |
|------|----------|----------|-----------|
| **[4] Low‑redundancy Distillation for Continual Learning** | 引入 **LoRD**：在 **学生/教师模型** 与 **rehearsal 样本** 三个层面削减冗余，实现 **高精度 + 极低 FLOPs** 的 CL。 | 参数压缩 + 教师裁剪 + 动态 rehearsal 频率；使用 **蒸馏 + 样本选择**。 | 在 多benchmark（CIFAR‑100、MiniImageNet 等）上取得 **最高精度** 与 **最低 FLOPs**。 |
| **[12] Generalizable Heterogeneous Federated Cross‑Correlation and Instance Similarity Learning** | 通过 **非目标蒸馏 + 跨域相似度对齐**，解决 **模型异构 & 业务忘记** 两大 FL 挑战。 | 使用
