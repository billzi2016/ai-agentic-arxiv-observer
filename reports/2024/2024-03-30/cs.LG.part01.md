# 2024-03-30 · cs.LG · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑03‑30 cs.LG 当日研究动态报告**  

> 本报告基于 arXiv 2024‑03‑30 当天 cs.LG 类别 21 篇论文的标题与摘要撰写，严格遵循原文信息，未进行任何捏造或超出摘要的推断。为帮助非专业读者理解，报告在保留所有专有名词、模型/数据集名称的前提下，对技术要点、任务场景及实验表现做了通俗解释。  

---

## Ⅰ 热点方向概览

| 方向 | 关注点 | 代表性论文（编号） |
|------|--------|-------------------|
| **对比学习 & 基础模型** | 多视角/任务对比学习提升大模型的通用表示能力，系统化的综述需求日益迫切。 | 1、5 |
| **持续学习（Continual / Online‑Continual Learning）** | 在没有显式标签或记忆缓冲的情况下保持旧任务性能，兼顾新任务快速适应。 | 2、9、10 |
| **高效神经结构搜索（Zero‑Cost NAS）** | 用训练‑free 代理快速评估架构，跨搜索空间的可迁移性是关键难点。 | 4 |
| **模型压缩与量化** | 4‑bit 端到端量化大语言模型（LLM），解决 outlier 带来的困难。 | 11 |
| **安全与对抗（Prompt‑Based Backdoor / Clean‑Label 攻击）** | 在少样本 Prompt 学习场景中实现隐蔽、低污染率的后门攻击。 | 12 |
| **联邦学习 & 垂直联邦** | 客户端选择、模型分析闭环、计算/通信轻量化，让资源受限 IoT 设备也能参与学习。 | 7、15 |
| **理论/方法论创新** | 采用随机权重扰动、前向‑前向（Forward‑Forward）等新颖训练策略提升泛化或并行效率。 | 6、21 |
| **跨模态/数据科学** | 蛋白质结构表示、电子健康记录（EHR）表征、芯片网表图神经网络、建筑设计生成等多领域应用。 | 3、14、17、19 |
| **可解释/校准 & 可靠性** | 长文本生成的语言校准、基于因果世界模型的安全预测、LLM‑增强 RL 的角色划分。 | 13、16、5 |

---

## Ⅱ 代表性工作详解

### 1️⃣ 对比学习与基础模型的全景调研  
**论文 1 – “Heterogeneous Contrastive Learning for Foundation Models and Beyond”**  
- **核心贡献**：系统性梳理 *heterogeneous contrastive learning*（异构对比学习）在大规模基础模型中的应用，分为视图异构、任务异构两大类。  
- **技术要点**：  
  - 解释如何在多视角（如文本 + 图像）情境下构造正负样本，对比学习被用于 **pre‑training** 与 **fine‑tuning**。  
  - 讨论任务层面的异构性：把对比损失与特定下游任务（分类、检索等）结合。  
- **意义**：为后续研究提供统一的概念框架，指出当前方法在 **跨模态迁移、任务协同** 上的瓶颈和方向。

**论文 5 – “Survey on Large Language Model‑Enhanced Reinforcement Learning: Concept, Taxonomy, and Methods”**  
- **核心贡献**：提出 **LLM‑enhanced RL** 的四大角色（information processor, reward designer, decision‑maker, generator），并围绕这些角色构建完整的分类体系。  
- **技术要点**：  
  - 对比传统 RL，展示 LLM 在 **多任务学习、样本效率、跨领域规划** 中的优势。  
  - 展望机器人、自动驾驶、能源系统等高风险领域的落地前景。  
- **意义**：为把 LLM 与 RL 融合的研究提供“导航图”，帮助研究者辨析目标任务应聚焦的角色。

> **共性**：两篇均为 **survey**，旨在梳理快速增长的子领域，分别聚焦 **对比学习** 与 **LLM‑RL**，为学术界提供统一的术语、任务划分与未来挑战。

### 2️⃣ 持续学习（Continual / Online‑Continual Learning）  
| 论文 | 思路 | 关键创新 | 实验表现 |
|------|------|----------|----------|
| **2 – InfLoRA** | 基于 **PEFT**（Parameter‑Efficient Fine‑Tuning）在预训练模型上注入 **低秩适配矩阵**，把新任务的微调限制在预训练权重的子空间。 | 设计子空间𝑆，使得在𝑆上优化不产生 **interference**（对旧任务的负面影响），实现 **stability‑plasticity** 的平衡。 | 在多个持续学习基准数据集上 **超越** 现有 SOTA。 |
| **9 – MOSE** | 将在线连续学习模型拆解为 **多层次专家（stacked sub‑experts）**，引入 **多级监督** 与 **逆向自蒸馏**（reverse self‑distillation）。 | 同时解决 **over‑fitting**（对 rehearsal buffer 的重复学习）和 **under‑fitting**（新样本学习不足）两大难题。 | 在 Split CIFAR‑100 提升 **7.3%**，在 Split Tiny‑ImageNet 提升 **6.1%**（相对基线）。 |
| **10 – CLP** | **原型（prototype）** 驱动的学习方式，配合 **元可塑性（meta‑plasticity）** 学习率调节，实现 **无缓冲、少样本在线学习**。 | 同时具备 **novelty detection** 与 **unsupervised learning**，兼容 **神经形态硬件（Loihi 2）**。 | 在 OpenLORIS 数据集上 **99%** 基类准确率、**65%/76%**（5‑shot/10‑shot）新类准确率，且检测精度最高。 |

> **趋势**：从 **参数高效微调**（InfLoRA）到 **层级专家结构**（MOSE）再到 **原型+硬件友好**（CLP），持续学习的研究正从“消除干扰”向“结构化知识组织”和“硬件适配”演进。

### 3️⃣ 高效神经结构搜索（Zero‑Cost NAS）  
**论文 4 – “TG‑NAS: Generalizable Zero‑Cost Proxies with Operator Description Embedding and Graph Learning”**  
- **方法概览**：  
  - 用 **Transformer** 为每个算子生成描述向量（operator description embedding），捕捉算子内部语义。  
  - 再通过 **GCN**（Graph Convolutional Network）在搜索空间的拓扑图上学习结构‑to‑性能映射。  
- **创新点**：  
  - **无需再训练**：一次性训练的代理模型可直接在任意搜索空间（如 NAS‑Bench‑201、DARTS）使用。  
  - **跨空间一致性**：在多个 benchmark 中的 **rank correlation** 远超传统零成本指标（例如 FLOPs、参数量）。  
- **实验结果**：搜索效率提升 **最高 300×**；在 NAS‑Bench‑201 达到 **93.75%** CIFAR‑10 准确率，DARTS 空间实现 **74.9%** ImageNet top‑1。  

> **意义**：首次展示 **算子语义嵌入 + 图学习** 能够打造通用零成本代理，为 NAS 从 “搜索‑specific” 向 “搜索‑agnostic” 转型提供可行路径。

### 4️⃣ 模型压缩与量化：4‑bit LLM  
**论文 11 – “QuaRot: Outlier‑Free 4‑Bit Inference in Rotated LLMs”**  
- **关键思想**：对 **隐藏状态（residual）**、FFN 激活、注意力键值缓存等进行 **旋转变换**，将异常值（outliers）映射至均匀分布，从而消除量化误差的根源。  
- **技术细节**：  
  - 旋转是 **计算不变** 的，即不改变模型输出，仅改变数值分布。  
  - 采用 **4‑bit 统一量化**（权重、激活、KV 缓存全部 4‑bit），不保留任何高精度通道。  
- **实验表现**：在 LLaMa‑2‑70B 上，4‑bit 版本的 **WikiText‑2 perplexity** 只增加 **0.47**，保持 **99%** 零样本性能；同一框架还能在 **6/8‑bit** 下实现 **无损** 量化（无需标定数据）。  

> **影响**：为大规模 LLM 部署在算力受限的硬件（如边缘服务器）提供了 **极低位宽** 的可行实现方案。

### 5️⃣ 安全与对抗：Prompt‑Based Clean‑Label 攻击  
**论文 12 – “Shortcuts Arising from Contrast: Effective and Covert Clean‑Label Attacks in Prompt‑Based Learning”**  
- **攻击背景**：在 **Prompt‑tuning** 环境下，攻击者通过 **clean‑label**（标签不被篡改）方式植入后门，以保持隐蔽性。  
- **核心方法 – CSI（Contrastive Shortcut Injection）**：  
  - 利用 **对比特征** 选取触发器和毒化数据，使触发器与毒化数据的 **特征差异**（contrast）形成强 shortcut。  
  - 通过 **激活值** 直接指导触发器设计与样本挑选，提升攻击成功率且保持低污染率。  
- **实验结论**：在全样本和少样本文本分类任务上均实现 **高效**（低至 1%‑2% 的污染率）且 **隐蔽**（误报率低）的攻击；在少样本场景中，**数据选择** 起到更关键的作用。  

> **趋势**：攻击者正从单纯数据注入转向 **对比感知的 shortcut** 构造，表明 Prompt‑based 系统的防御需要关注 **特征空间的对比结构**。

### 6️⃣ 联邦学习：闭环分析与垂直轻量化  
| 论文 | 目标 | 方法亮点 | 主要实验 |
|------|------|----------|----------|
| **7 – Goal‑Directed Client Selection** | 在 FL 训练后，用 **模型分析（analytics）** 评估全局模型，需挑选最有价值的子集客户端进行再训练。 | 将挑选问题抽象为 **Stochastic Multi‑Armed Bandit**，提出 **Quick‑Init UCB** 与 **BP‑UCB** 两种上置信界算法；提供 **FA**（Federated Analytics） 与 **DA**（Democratized Analytics） 两种框架。 | 在模拟环境中，**FA** 场景下误差 < **1.44%**，**DA** 场景下误差 < **3.12%**，且均实现 **对数增长的 regret** 上界。 |
| **15 – LVFL (Lightweight Vertical Federated Learning)** | 解决 **IoT 终端** 在 **Vertical FL** 中的 **计算 + 通信** 双重瓶颈。 | 两层 **轻量化策略**：① 降低特征模型复杂度（本地计算），② 对特征嵌入进行压缩（通信）。给出 **收敛界**，显式加入 **计算/通信轻量化比率**。 | 在图像分类任务上，保持竞争性能的同时显著降低 **CPU** 使用与 **网络流量**（实验细节未列出）。 |

> **共性**：两篇均聚焦 **资源受限** 场景下的 **效率提升**，但 7 侧重 **客户端挑选**（策略层面），15 侧重 **模型/数据层面的轻量化**。均提供理论分析（上置信界、收敛界）支撑。

### 7️⃣ 训练与泛化的理论创新  
| 论文 | 方法 | 关键改进 | 效果 |
|------|------|----------|------|
| **6 – Revisiting Random Weight Perturbation** | 对 **Random Weight Perturbation (RWP)** 进行两方面提升：① **泛化‑收敛权衡**，② **扰动生成策略**（更贴近数据分布的随机噪声）。 | 通过实验表明改进版 RWP 在大规模任务上 **效率更高**，且在多数情况下 **匹配或超过 SAM（Sharpness‑Aware Minimization）** 的泛化提升。 | 代码已开源（GitHub）供社区复现。 |
| **21 – Going Forward‑Forward in Distributed Deep Learning** | 将 **Geoffrey Hinton** 提出的 **Forward‑Forward (FF)** 双前向传播算法用于 **分布式训练**。 | 通过 **数据并行** 的方式让每个节点仅执行两次前向传播，省去反向传播的梯度同步开销，实现 **3.75×** 加速（MNIST 四层网络、四节点）。 | 保持原有 **精度**，展示 FF 在 **并行化** 的潜在优势。 |

> **趋势**：从 **随机扰动** 到 **前向‑前向**，研究者正在探索 **去除梯度反向传播** 或 **降低计算成本** 的新路径，目标是 **大规模训练更高效**、**更接近生物学习机制**。

### 8️⃣ 跨模态/行业应用的深度学习进展  

| 方向 | 代表论文 | 核心任务 | 创新点 | 关键结果 |
|------|----------|----------|--------|----------|
| **蛋白质表示学习** | 3 – “Clustering for Protein Representation Learning” | 蛋白质折叠/酶活性分类等四项任务 | 将蛋白质视为 **图**（氨基酸为节点），使用 **迭代聚类 + 层级结构** 生成表示；聚焦 **关键氨基酸的权重** | 在四项任务上均取得 **SOTA**（具体数值未给出）。 |
| **EHR 表征 & 痴呆亚型** | 14 – “Leveraging Pre‑trained and Transformer‑derived Embeddings from EHRs…” | 使用 **预训练医药代码嵌入** 与 **Clinical BERT** 对患者记录建模，发现 **亚群** | 通过 **无监督聚类** 揭示基于共病和文本特征的子群体，提供临床解释价值。 |
| **芯片网表预测** | 17 – “DE‑HNN: An effective neural model for Circuit Netlist representation” | 预测 **布局‑布线优化工具** 的输出，用于快速设计反馈 | 将网表抽象为 **有向超图**，提出 **方向等变超图神经网络 (Directional Equivariant HNN)**，理论上能近似任意 **Permutation‑Equivariant** 函数。实验表明在预测 place‑and‑route 结果上显著优于现有 GNN / 超图模型。 |
| **建筑设计生成** | 19 – “Generative AI Models for Different Steps in Architectural Design: A Literature Review” | 系统回顾 **GAN / VAE / DDPM / Foundation Model** 在建筑设计六个阶段的应用 | 强调 **扩散模型（DDPM）** 与 **3D 生成** 的最新进展；指出技术‑人文鸿沟阻碍行业采纳。 | 为建筑师提供 **技术导航**，提出未来跨模态、交互式生成的方向。 |
| **安全预测** | 13 – “Zero‑shot Safety Prediction for Autonomous Robots with Foundation World Models” | 通过 **因果潜在表示** + **无监督 LLM** 预测机器人安全违规 |
