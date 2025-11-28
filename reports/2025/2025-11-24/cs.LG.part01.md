# 2025-11-24 · cs.LG · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑11‑24 **cs.LG** 当日研究动态报告  

**总览**  
本日共收录 105 篇 cs.LG 论文，涉及 **模型安全与可编辑、模型压缩与高效部署、图神经网络与图结构学习、时序预测与大规模基准、强化学习与多智能体、LLM 训练与对齐、理论/方法创新、跨领域应用以及评估基准/工具** 等九大热点方向。下面按照上述方向进行系统梳理，先概括共性趋势，再对每篇论文的核心贡献、方法细节、任务场景与实验对象作细致罗列，帮助非专业读者快速建立全局认知。

---

## 1️⃣ 模型安全、可编辑与对齐  

### 1.1  共性趋势  
- **训练数据不可得** 的场景日益增多（数据隐私、法规约束），推动 **source‑free** 方法。  
- **安全证书** 与 **鲁棒性评估** 越来越强调概率或统计保障，而非最坏情况的严格假设。  
- **编辑/忘记** 与 **对齐** 交叉出现：在保持模型效用的同时去除不良行为或偏见。  

### 1.2 代表性工作  

| # | 论文 | 核心贡献 | 方法亮点 | 任务/场景 |
|---|------|----------|----------|-----------|
|[1] | **Subtract the Corruption: Training‑Data‑Free Corrective Machine Unlearning using Task Arithmetic** | 在 **source‑free** 条件下实现 **Corrective Unlearning**；首次利用 **task arithmetic** 在权重空间构造“腐败向量”。 | 1）用少量代理腐败样本微调放大腐败信号；2）计算 **corruption vector** 并在权重空间减去校准倍数。<br>无需原始干净数据或忘记集合。 | 纠正标签噪声、后门触发，恢复模型效用。 |
|[2] | **Deterministic Continuous Replacement: Fast and Stable Module Replacement in Pretrained Transformers** | 系统性研究 **模块替换**（如自注意力 → 高效注意力）导致的 **不稳定** 问题，并提出 **DCR** 解决方案。 | 1）**确定性**、**渐进** 的教师–学生输出混合权重；2）理论上消除门控引入的梯度方差。<br>单随机种子实验显示收敛更快、对齐更强。 | 预训练 Transformer 中的算子替换（如稀疏/线性注意力）。 |
|[7] | **Towards Realistic Guarantees: A Probabilistic Certificate for SmoothLLM** | 将 **SmoothLLM** 的 **k‑unstable** 强假设放宽为 **(k, ε)-unstable**，给出更贴近实际的安全证书。 | 1）基于经验攻击成功率构建 **下界**；2）兼容梯度‑based、语义‑based jailbreak。 | LLM 对抗 jailbreak 的安全认证。 |
|[23] | **Periodic Asynchrony: An On‑Policy Approach for Accelerating LLM Reinforcement Learning** | 把 **RL** 的 **推理** 与 **训练** 解耦，提出 **周期性异步**（producer‑consumer）框架，保持 **on‑policy** 不产生 off‑policy 偏差。 | 1）每轮同步一次权重；2）统一 **tri‑model** 与 **shared‑prompt attention**；3）在 NPU、GPU 上分别实现 2×‑3× 吞吐提升。 | LLM 的 RL‑fine‑tuning（如 **GRPO**）提升训练效率。 |
|[27] | **How Learning Rate Decay Wastes Your Best Data in Curriculum‑Based LLM Pretraining** | 揭示 **curriculum‑based** 数据排序与 **学习率衰减** 的冲突，提供 **温和衰减** 与 **模型平均** 两种解决方案。 | 实验表明在 1.5B 参数、300 B token 规模上提升 1.64% 基准分数。 | LLM 大规模预训练的 curriculum 设计。 |
|[37] | **OrdMoE: Preference Alignment via Hierarchical Expert Group Ranking in Multimodal Mixture‑of‑Experts LLMs** | 利用 **MoE** 路由分数自然形成的 **内部偏好序列**，实现 **无人工标注** 的偏好对齐。 | 1）依据路由分数分层专家；2）分层激活生成递增质量的响应；3）直接用于标准偏好学习目标。 | 多模态 LLM 的对齐与自监督偏好学习。 |
|[45] | **Masked Diffusion Models are Secretly Learned‑Order Autoregressive Models** | 证明 **MDM** 的 **多变量噪声调度** 可视作 **可学习的解码顺序**，从而把 MDM 重新解释为 **带可学习顺序的自回归模型**。 | 给出噪声调度 ↔ 解码顺序的对应关系，突破 MDM 对噪声调度不变性的传统假设。 | 离散域生成模型的理论解释。 |
|[57] | **CDLM: Consistency Diffusion Language Models** | 通过 **一致性建模** 将 **采样步骤** 大幅压缩，并在 **块状因果注意力** 上实现 KV‑cache 兼容。 | 1）多 token 同时最终化；2）块状因果 mask 让模型支持 KV‑cache。 | LLM 生成的推理加速（3.6×‑14.5×）。 |
|[75] | **Flow Map Distillation Without Data** | **数据‑free** 的 **flow map** 蒸馏方法，仅采样 **先验分布**，避免 **Teacher‑Data Mismatch**。 | 1）学习预测教师采样路径并实时纠错；2）单步采样即可达 FID 1.45（ImageNet 256×256）。 | 高速流模型生成。 |
|[84] | **ModHiFi: Identifying High Fidelity predictive components for Model Modification** | 在 **无梯度、无损失函数** 的情况下，基于 **局部重构误差** 推导 **Subset Fidelity**，实现 **模型裁剪 / unlearning**。 | 证明 **Lipschitz 连续网络** 的全局误差可由局部误差线性上界；提出 **ModHiFi‑P**（剪枝）与 **ModHiFi‑U**（类‑wise unlearning）。 | 大模型修改（剪枝、类忘记）在无训练数据前提下的实用方案。 |
|[102] | **Pretraining Transformer‑Based Models on Diffusion‑Generated Synthetic Graphs for Alzheimer’s Disease Prediction** | 用 **class‑conditional DDPM** 生成大量 **合成多模态图**，对 **图 Transformer** 进行预训练，再迁移到真实 AD 数据。 | 与传统少样本学习相比，显著提升 AUC、准确率；提供 **MMD / FID** 等分布对齐指标。 | 医疗图谱（AD）预测的低样本强化学习。 |
|[101] | **Post‑Pruning Accuracy Recovery via Data‑Free Knowledge Distillation** | 基于 **DeepInversion** 合成 “dream” 图像，用 **KD** 恢复 **无数据** 条件下的模型剪枝精度。 | 兼容 ResNet、MobileNet、VGG，在 CIFAR‑10 上显著恢复精度。 | 隐私受限场景下的模型压缩。 |

> **趋势解读**：从 **源自由**（[1],[2]）到 **概率证书**（[7]）再到 **自监督对齐**（[37]），安全与可编辑技术正从“事后修复”向“前置约束、内部信号利用”的方向演进。  

---

## 2️⃣ 模型压缩、量化与高效部署  

### 2.1 共性趋势  
- **低比特量化** 正从 CNN/Transformer 向 **新型结构（KAN、Wavelet‑KAN）** 扩展。  
- **存储 I/O** 与 **KV‑cache** 成为大模型推理瓶颈，针对 **flash‑offload** 与 **KV‑压缩** 的硬件‑感知稀疏化方法层出。  
- **搜索‑式稀疏化/剪枝** 正使用 **单步 RL**、**确定性连续替换** 等高效策略，降低搜索成本。  

### 2.2 关键论文  

| # | 论文 | 贡献 & 场景 |
|---|------|------------|
|[4] | **QuantKAN: A Unified Quantization Framework for Kolmogorov Arnold Networks** | 将 **LSQ / LSQ+ / PACT / DoReFa / GPTQ / BRECQ / AdaRound / AWQ / HAWQ‑V2** 等量化算法推广到 **spline‑based KAN**，提供 **QAT** 与 **PTQ** 两种模式的统一实现；在 MNIST / CIFAR‑10/100 上展示 **4‑bit** 仍保持接近 FP 精度。 |
|[5] | **VLM in a flash: I/O‑Efficient Sparsification of Vision‑Language Model via Neuron Chunking** | **Neuron Chunking** 按 **存取连续性** 选取 **块级神经元**，在 Jetson Orin 系列上实现 **4.6×‑5.8×** I/O 加速。 |
|[29] | **SWAN: Sparse Winnowed Attention for Reduced Inference Memory via Decompression‑Free KV‑Cache Compression** | 使用 **离线正交矩阵** 旋转并 **裁剪** KV‑cache，直接在注意力中使用压缩后表示，无需解压；提供 **50‑60%** 内存削减且可 **运行时调节** 压缩率。 |
|[34] | **FastForward Pruning: Efficient LLM Pruning via Single‑Step Reinforcement Learning** | **单步 RL** 将策略优化与 **预算满足** 解耦，通过 **curriculum** 扩展搜索空间；在 LLaMA、Mistral、OPT 上优于强基线，仅用极少算力完成。 |
|[25] | **Nemotron‑Flash: Towards Latency‑Optimal Hybrid Small Language Models** | 系统性分析 **深‑窄 vs 窄‑深** 对 **小批量 latency** 的影响，结合 **高效注意力** 与 **进化搜索** 发现 **深‑窄** 并非最优；推出 **Nemotron‑Flash** 在同等参数下实现 **+5.5%** 准确率、**1.3‑1.9×** 延迟下降、**18‑45×** 吞吐提升。 |
|[30] | **Geometry‑Aware Deep Congruence Networks for Manifold Learning in Cross‑Subject Motor Imagery** | 通过 **几何共形变换**（DCT、DLDCT、DDCT‑UNet）对 **EEG 协方差流形** 进行对齐，提升跨受试者分类 2‑3%。 |
|[31] | **MIST: Mutual Information Estimation Via Supervised Training** | 建立 **元学习** 数据集（62.5 万合成分布）训练 **MI 估计网络**，提供 **分位数回归** 以输出置信区间，显著优于传统 KL‑based 与神经 MI 方法。 |
|[58] | **Tiny‑TSM: Efficiently Training a Lightweight SOTA Time Series Foundation Model** | 仅 **23 M 参数**、单机 A100 训练 1 周，即可在多任务时间序列基准上匹配甚至超越 **数百亿参数** 模型；提出 **因果输入归一化** 与 **SynthTS** 合成数据管线。 |
|[70] | **LLM‑Driven Stationarity‑Aware Expert Demonstrations for Multi‑Agent Reinforcement Learning in Mobile Systems** | 用 **LLM‑生成专家轨迹** 结合 **非平稳性界** 生成高质量示例，提升大规模移动网络 MARL 收敛。 |
|[71] | **Efficiency vs. Fidelity: A Comparative Analysis of Diffusion Probabilistic Models and Flow Matching on Low‑Resource Hardware** | 实验表明 **Flow Matching** 在低资源硬件上在 **步骤数=10** 时保持高保真度，明显优于 DDPM。 |
|[73] | **Learning Robust Social Strategies with Large Language Models** | 通过 **Advantage Alignment** 让 LLM 在社会博弈
