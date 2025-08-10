# 2025-08-06 · cs.LG · Part 1/1

> 论文数：81 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑06 cs.LG 每日研究动态报告**  
（共 81 篇论文，全文基于摘要原文撰写，未进行任何推断或杜撰）

---

## 1. 本日热点研究方向概览  

| 序号 | 方向 | 关键主题/问题 | 代表性论文（标题） |
|------|------|----------------|-------------------|
| 1 | **可控隐私与少样本感知** | IMU 传感数据的用户可调隐私标签、少样本敏感活动检测、语言驱动的数据消毒 | *Dynamic User‑controllable Privacy‑preserving Few‑shot Sensing Framework* |
| 2 | **大模型适配与 LoRA 合并** | 多任务 LoRA 融合的任务干扰、张量化聚类、统一 CP 分解 | *Tensorized Clustered LoRA Merging for Multi‑Task Interference* |
| 3 | **联邦学习中的对比学习与防御** | 数据异构导致的对比学习失效、对齐/均匀性解耦、后门攻击的潜在触发器 | *Decoupled Contrastive Learning for Federated Learning*、*FLAT: Latent‑Driven Arbitrary‑Target Backdoor Attacks in Federated Learning* |
| 4 | **模型安全与隐私泄露** | Vision‑Language Model（VLM）逆向攻击、分布式特征拆分防逆向、对比学习隐私风险 | *Do Vision‑Language Models Leak What They Learn?*、*PrivDFS: Private Inference via Distributed Feature Sharing* |
| 5 | **时间序列与 Forecasting** | 基于 Transformer 的多模态时间序列、LLM‑Agent‑驱动的数据清洗、量子‑增强 Forecasting、频谱/相位显式算子 | *Quantum Temporal Fusion Transformer*、*T3Time: Tri‑Modal Time Series Forecasting*、*Empowering Time Series Forecasting with LLM‑Agents*、*Hilbert Neural Operator* |
| 6 | **图神经网络与图基础模型** | 跨数据集的图表示、结构先验、预训练‑微调的高效适配、链接预测的大规模预训练框架 | *GraphProp: Training the Graph Foundation Models using Graph Properties*、*A Scalable Pretraining Framework for Link Prediction* |
| 7 | **神经网络优化、量化与硬件协同** | 交替最小化训练、混合精度/多精度量化、整数‑6 位量化硬件实现、全局信息流量化搜索 | *Stochastic Alternating Minimization with Trainable Step Sizes*、*InfoQ: Mixed‑Precision Quantization via Global Information Flow*、*FlexQ: Efficient Post‑training INT6 Quantization* |
| 8 | **连续学习 & 终身学习** | 多实例学习的增量更新、联邦持续推荐、神经形态持续入侵检测 | *Continual Multiple Instance Learning for Hematologic Disease Diagnosis*、*Federated Continual Recommendation*、*Neuromorphic Cybersecurity with Semi‑supervised Lifelong Learning* |
| 9 | **LLM 微调/指令与推理安全** | 小样本微调对短答案评分的提升、奖励函数的因果校正、Consistency‑aware policy 优化、对齐/一致性梯度消失的解决方案 | *Fine‑tuning for Better Few Shot Prompting*、*Causal Reward Adjustment*、*COPO: Consistency‑Aware Policy Optimization* |
| 10 | **公平性、可解释性与评估** | 多视角聚类公平性、对多模态注意模型的可解释性系统综述、层级评分评估误差影响 | *Adversarial Fair Multi‑View Clustering*、*Decoding the Multimodal Maze*、*Hierarchical Scoring for Machine Learning Classifier Error Impact Evaluation* |
| 11 | **生成式模型与多模态 Few‑Shot** | 大规模多模态模型用于 Few‑Shot、分子属性驱动的强化学习、SVG 生成、Diffusion‑based 人口合成 | *A Foundational Multi‑Modal Model for Few‑Shot Learning*、*AttriLens‑Mol*、*SVGen*、*Generating Feasible and Diverse Synthetic Populations Using Diffusion Models* |
| 12 | **强化学习在真实环境中的应用** | 视觉‑语言模型的 RL 训练、动态治疗规划（临床）、多智能体调度、能源恢复公平性 | *Vision‑Language Decoupled Actor‑Critic*、*Are Large Language Models Dynamic Treatment Planners?*、*HCRide*、*Uncertainty‑aware Predict‑Then‑Optimize Framework for Equitable Post‑Disaster Power Restoration* |
| 13 | **工具、基准与调研** | PyTorch vs TensorFlow 可用性/性能对比、主动学习平台、自动化模型解释、深度活跃学习基准 | *A Comparative Survey of PyTorch vs TensorFlow*、*ALScope: A Unified Toolkit for Deep Active Learning*、*A Visual Tool for Interactive Model Explanation using Sensitivity Analysis* |

> 通过对 81 篇论文的主题聚类，可见 **隐私/安全**、**大模型的高效适配**、**时间序列/预测**、**图神经网络的跨域迁移**、**量化与硬件协同**、以及 **LLM 的因果推理/奖励校正** 成为当日最活跃的研究热点。

---

## 2. 代表性工作细分（按方向）  

### 2.1 可控隐私与少样本感知  （论文 1）  

- **核心贡献**：提出 **PrivCLIP** 框架，实现用户可动态调节的隐私标签（黑名‑白名‑灰名）并通过 **few‑shot** 学习检测敏感活动。  
- **技术要点**  
  - 多模态对比学习将 **IMU** 运动序列与自然语言活动描述映射到同一嵌入空间。  
  - 检测到敏感活动后，使用 **语言引导的 activity sanitizer** 与 **IMU‑GPT**（运动生成模块）把原始数据转化为语义上等价的非敏感数据。  
- **实验**：在人类活动识别（HAR）多数据集上，PrivCLIP 在隐私保护率与数据效用两项指标上均显著优于基线。

### 2.2 大模型适配与 LoRA 干扰抑制  （论文 2）  

- **核心贡献**：**TC‑LoRA**（Tensorized Clustered LoRA）库，分别在 **文本层面**（对输入进行嵌入空间聚类）和 **参数层面**（对 LoRA 参数做联合 CP 分解）降低多任务合并时的干扰。  
- **细节**  
  - 聚类产生若干子任务，每个子任务学习专属 LoRA。  
  - CP 分解将 LoRA 参数拆分为 **任务‑特定因子** 与 **共享因子**，保留关键知识的同时削弱跨任务冲突。  
- **实验**：在 Phi‑3 与 Mistral‑7B 上的零‑shot 推理、推理组合任务上，比 SVD‑based 合并提升 1.4%~2.3% 准确率。

### 2.3 联邦学习中的对比学习与后门攻击  （论文 3、8）  

- **DCFL（论文 3）**  
  - 通过**对齐**（alignment）与**均匀性**（uniformity）两条独立目标解耦传统对比损失，避免在联邦环境中负样本不足导致的梯度偏差。  
  - 在 CIFAR‑10/100、Tiny‑ImageNet 上，DCFL 在对齐度和负样本均匀性上均领先现有方法，并在全局模型精度上取得持续提升。  

- **FLAT（论文 8）**  
  - 采用 **latent‑driven conditional auto‑encoder** 生成多样、目标可控的触发器，实现 **任意目标** 的后门攻击。  
  - 通过潜在码在不重新训练的情况下切换目标，实现高成功率且对现有防御（如差分隐私、聚合剪枝）具鲁棒性。  

### 2.4 模型逆向与分布式特征拆分防护  （论文 10、25）  

- **SMI‑AW（论文 10）**  
  - 针对 **Vision‑Language Model** 的 token 生成特性，提出 **Sequence‑based Model Inversion with Adaptive Token Weighting**，依据每个 token 的视觉 grounding 进行梯度加权，显著提升图像重构质量（人类评测 61.21% 重建成功）。  

- **PrivDFS（论文 25）**  
  - 将中间特征 **二进制掩码切分** 成稀疏、非重叠的多份，分别在多数诚实服务器上独立处理，单服务器看到的特征不足以进行高保真重建。  
  - 在 CIFAR‑10/100、CelebA、ImageNet‑1K 上，重建 PSNR 降低 10+，而整体分类精度损失 <1%。  

### 2.5 时间序列预测与多模态融合  （论文 6、19、17、56）  

| 论文 | 主要创新 | 实验/结果 |
|------|----------|-----------|
| **Quantum Temporal Fusion Transformer**（6） | 将 **variational quantum algorithm** 嵌入 TFT，利用 NISQ 设备实现 **量子‑类‑混合** 前向传播。 | 在两个公开时序预测数据集上训练后，训练/测试 loss 均优于经典 TFT。 |
| **T3Time**（19） | **三模态**（时间、频谱、prompt）框架，采用 **自适应多头对齐** 与 **残差融合**，并在不同预测 horizon 上动态调节光谱/时间特征权重。 | MSE 平均降低 3.28%，在 5%/10% 低标注数据的 few‑shot 场景下分别再降 4.13% / 3.62%。 |
| **DCATS**（17） | LLM‑Agent 负责 **数据清洗**（基于元数据）而非模型搜索，提升四个交通流量预测模型整体 6% 的误差降低。 | 通过元数据驱动的自动化清洗，实现 **数据中心化** 的性能提升。 |
| **PA‑RNet**（56） | **扰动感知残差网络**：先在文本模态上做扰动感知的特征精炼，再与数值序列对齐，理论上证明对 zero‑mean 文本扰动的 Lipschitz 连续性。 | 在多域时间序列基准上，稳健性实验表明在注入文本噪声后仍保持领先。 |

### 2.6 图结构学习与预训练  （论文 44、49、41）  

- **GraphProp**（44）  
  - 两阶段训练：① 预测 **图不变量**（结构先验），得到强结构化 GFM；② 将结构嵌入作为 **位置编码** 融入完整的图模型，进一步学习节点属性。  
  - 在无节点属性的图分类任务上显著领先，尤其在跨域图任务中提升鲁棒性。  

- **A Scalable Pretraining Framework for Link Prediction**（49）  
  - 首次系统评估 **节点模块** 与 **边模块** 的迁移性，提出 **late‑fusion** 与 **Mixture‑of‑Experts** 预训练策略，随后通过 **参数高效微调** 实现快速适配。  
  - 在 16 个低资源链接预测数据集上，以 **10,000×** 更低的计算开销达到 SOTA。  

- **PRISM**（41）  
  - 采用 **对称多分辨率卷积层**（受 FIR 线性相位滤波器启发）实现 **轻量化多变尺度卷积**，在 UEA 多变量时序分类基准上保持或超越 Transformer、CNN，同时参数量下降约 50%。  

### 2.7 优化算法、量化与硬件协同  （论文 14、57、28）  

- **SAMT**（14）  
  - 将深度网络的每层视为 **block**，交替优化子问题，结合 **元学习式可训练步长**（标量、逐元素、行/列）提升收敛速度与稳定性。理论上给出 **收敛上界**，实验表明在 CIFAR‑10/100、ImageNet 上比 SGD、Adam 更快收敛且泛化更好。  

- **InfoQ**（57）  
  - **全局信息流** 评估每层量化对后续层 mutual information 的影响，使用单次前向传播得到层敏感度分数，随后以整数线性规划求解全局最优位宽分配。  
  - 在 MobileNetV2、ResNet18 上实现 **1%** 左右的准确率提升，搜索成本比 LIMPQ 低两个数量级。  

- **FlexQ**（28）  
  - 针对 **INT6** 缺乏硬件支持，提出 **算法‑系统协同**：全层 6‑bit 权重量化 + 关键层 8‑bit 激活，配合 **Binary Tensor Core** 仿真 kernel，显著提升 GPU 上的矩阵乘性能。  
  - 在 LLaMA‑2‑70B 上实现 **1.33×** 推理加速与 **1.21×** 内存节省，精度几乎不受影响（perplexity 误差 ≤0.1）。  

### 2.8 连续学习、联邦持续推荐与神经形态安全  （论文 27、60、47）  

- **Continual MIL for Hematologic Diagnosis**（27）  
  - 首个针对 **多实例学习**（MIL）设计的 **rehearsal‑based** 增量学习方案，结合实例注意分数与类/包均值距离挑选代表样本。  
  - 在真实一月血液实验室数据流 (leukemia) 上的 class‑incremental 场景中，显著优于 EWC、Replay 等 SOTA 方法。  

- **F3CRec（FCRec）**（60）  
  - 在 **Federated Continual Recommendation** 场景下，引入 **Adaptive Replay Memory**（客户端）和 **Item‑wise Temporal Mean**（服务器）实现本地记忆与全局同步。  
  - 实验表明在用户偏好漂移的联邦环境中，推荐准确率保持在高水平，远超传统 FedRec 与 CLRec 单独方案。  

- **Neuromorphic Cybersecurity**（47）  
  - 采用 **Spiking Neural Network**（SNN）两阶段结构：静态 SNN 负责快速异常检测，动态 SNN 在触发后进行细粒度分类，使用 **GWR‑inspired** 结构可塑性与 **Ad‑STDP** 学习规则实现 **终身学习**。  
  - 在 UNSW‑NB15 数据集上实现 85.3% 整体准确率，并展示在 **Intel Lava** 仿真环境中的稀疏激活，适配低功耗神经形态芯片。  

### 2.9 LLM 微调、奖励校正与一致性优化  （论文 7、15、11、16）  

- **Fine‑tuning for Better Few‑Shot Prompting**（7）  
  - 对比 **OpenAI** 闭源微调服务（~100 示例）与 **QLoRA** 开源微调，在 **短答案评分**（ASAG）任务上发现：对 Llama 开源模型微调收益有限，但对 OpenAI 模型可显著超越 few‑shot 基线。  
  - 通过 **synthetic data**（廉价生成的示例）进一步提升 Llama 3.1 8B‑Instruct 的表现。  

- **Causal Reward Adjustment (CRA)**（15）  
  - 将外部推理系统的 **过程奖励模型**（PRM）视为有 **混淆语义特征** 的因果图，使用 **稀疏自编码器** 抽取解释性特征并通过 **后门校正**（Backdoor Adjustment）消除混淆。
