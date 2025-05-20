# 2025-05-16 · cs.LG · Part 1/1

> 论文数：162 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑16 cs.LG 研究动态报告  
**（共 162 篇论文）**  

> 本报告严格依据论文摘要撰写，所有专有名词、模型、数据集、方法均保留原英文形式。为便于阅读，首先给出本日 **热点方向概览**，随后在 **主题分组** 中逐篇列出核心贡献、技术亮点与实验价值，最后给出 **新颖方法与值得关注的趋势**。报告面向非专业读者，力求在科普层面解释每项工作的意义。

---

## Ⅰ. 当日热点方向概览

| 方向 | 关键技术/关键词 | 代表性论文 |
|------|----------------|------------|
| **联邦学习与隐私防护** | Vertical Federated Learning、Contrastive Federated Learning、随机客户端抽取、异构客户端采样、主动学习 | Random Client Selection on Contrastive Federated Learning for Tabular Data；Deep Latent Variable Model based Vertical Federated Learning；FedDuA: Doubly Adaptive Federated Learning；Heterogeneity‑Aware Client Sampling for Optimal and Efficient Federated Learning |
| **安全攻击与防御（LLM）** | Jail‑breaking、梯度攻击、对抗性自反、推理模型劫持 | LARGO: Latent Adversarial Reflection through Gradient Optimization；AutoRAN: Automated Hijacking of Safety Reasoning in Large Reasoning Models |
| **模型蒸馏、压缩与可解释性** | 知识蒸馏内部重构、二进制因子化、参数稀疏、特征重要性 | Distilled Circuits；Addition is almost all you need: Double Binary Factorization；FairSHAP；PatternLocal |
| **大模型合并与多任务** | 参数算术合并、模型合并基准、随机正交变换、进化式模型合并 | MergeBench；RanDeS: Randomized Delta Superposition；Mergenetic；MegaScale‑MoE |
| **强化学习 (RL) 与奖励塑造** | 稀疏/延迟奖励、注意力奖励塑形、离线 RL 的扩散规划 | Attention‑Based Reward Shaping for Sparse and Delayed Rewards (ARES)；Improving the Data‑efficiency of Reinforcement Learning by Warm‑starting with LLM (LORO)；Prior‑Guided Diffusion Planning |
| **LLM 与多模态/时间序列** | 文本‑时间序列对齐、局部‑全局 LLM 表征、上下文模仿 | Context‑Aware Probabilistic Modeling with LLM for Multimodal Time Series Forecasting (CAPTime)；Logo‑LLM；Context parroting (baseline) |
| **可逆学习、机器“忘记”** | 前馈准备的可忘记性、终身学习中的隐私 | Ready2Unlearn；Privacy‑Aware Lifelong Learning |
| **物理信息神经网络 & 科学发现** | 物理约束 PINN、FP64 高精度、主动学习的 CCS 表征 | Cell Library Characterization for Composite Current Source Models; FP64 is All You Need; Physics‑informed Temporal Alignment (PITA) |
| **时序预测新范式** | 频域分解、混合噪声、统一概率损失 | Fourier Adaptive Lite Diffusion Architecture (FALDA)；OLMA: One Loss for More Accurate Forecasting |
| **图神经网络 & 结构学习** | 关系图 Transformer、关系依赖图、偏好嵌入、异常检测的高维哈希 | Relational Graph Transformer；GraphOracle；Preference Isolation Forest / Hashing for Structure‑based Anomaly Detection |
| **异常检测 & 公平** | 基于偏差投影的公平检测、结构性异常定位 | FairAD；Preference Isolation Forest；Hashing for Structure‑based Anomaly Detection |
| **专用基础模型（科学领域）** | 质谱、细胞图像、药物/基因网络 | Foundation model for mass spectrometry proteomics；CellCLIP；VitaGraph |
| **理论分析与算法收敛** | Score‑based生成模型、子空间感知自适应 PCA、DeepSeekMoE 统计分析 | Approximation and Generalization of Score‑based Neural Network Generative Models；Global Convergence of Adaptive Sensing for Principal Eigenvector Estimation；On DeepSeekMoE |
| **优化、元学习与自监督** | Sobolev‑训练代理、KARE NTK、双层超梯度 | NeuralSurv；Sobolev training of End‑to‑End Optimization Proxies；Training NTK to Generalize with KARE |
| **数据集/基准发布** | POI‑QA、Massive‑STEPS、POCAII 超参数优化 | A Dataset for Spatiotemporal‑Sensitive POI Question Answering；Massive‑STEPS；POCAII: Parameter Optimization with Conscious Allocation |

> 以上方向相互交叉：例如，**LLM‑安全** 与 **模型合并**、**可解释性** 与 **蒸馏**、**时序预测** 与 **物理信息网络** 等，构成了本日 cs.LG 研究的主线。

---

## Ⅱ. 主题分组及论文细节

下面按照主题对 162 篇论文进行 **逐篇**（或 **小组**）描述，确保每篇的核心贡献、方法特点、实验对象或应用场景得到体现。

### 1️⃣ 联邦学习与隐私防护  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **Random Client Selection on Contrastive Federated Learning for Tabular Data** | 首次系统评估 **梯度攻击** 在 Contrastive Federated Learning (CFL) 中的危害，并证明 **随机客户端抽取** 能显著提升防御效果。 | 通过大量实验对比固定‑vs‑随机客户端选择，对梯度泄漏的防御进行量化。 | Tabular 数据的垂直联邦学习，攻击模型为梯度逆向推断。 |
| **Deep Latent Variable Model based Vertical Federated Learning with Flexible Alignment and Labeling Scenarios** | 将 VFL 中的 **对齐缺失** 视作 **缺失数据**，提出统一的 **主动学习 + 高斯过程回归** 框架，兼容任意缺失机制。 | 在 168 组合实验 (4 数据集 × 6 训练缺失 × 7 测试缺失) 中领先 9.6% 平均提升。 | 多机构特征分区、带标签/不带标签的协同学习。 |
| **FedDuA: Doubly Adaptive Federated Learning** | 将服务器端优化抽象为 **镜像下降**，在 **客户端异构性** 与 **坐标异构性** 双维度自适应学习率。 | 证明该双适应步长在凸目标上 **极小极大** 最优，且不增加通信/计算。 | 与 FedAvg、FedProx 等基线对比，显示 4‑36% 加速收敛。 |
| **Heterogeneity‑Aware Client Sampling for Optimal and Efficient Federated Learning** | 第一次统一理论解析 **通信异构** 与 **计算异构** 对全局目标一致性的影响，并提出 **FedACS** 采样策略消除所有不一致性。 | 证明收敛速率 $O(1/\sqrt{R})$，在动态异构环境下仍保证收敛到真实最优。 | 在 CIFAR‑10、EMNIST 等多数据集上显著降低通信/计算成本。 |
| **Vertical Federated Learning (VFL) with Random Client Selection** (同上第 1 条) | — | — | — |

### 2️⃣ 安全攻击与防御（LLM）  

| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **LARGO: Latent Adversarial Reflection through Gradient Optimization** | 引入 **潜在自我反射** 攻击，将梯度优化直接在 LLM 连续潜在空间进行，然后递归调用同一 LLM 解码为自然语言提示。 | 在 **AdvBench** 与 **JailbreakBench** 上比 AutoDAN 提升 44% 成功率，攻击既 **快速** 又 **可迁移**。 | 对 LLaMA、Gemma 等开源模型的黑盒攻击实验。 |
| **AutoRAN: Automated Hijacking of Safety Reasoning in Large Reasoning Models** | 第一个自动化 **劫持** 大型推理模型内部安全推理链路的框架。利用弱对齐模型模拟执行，逐步泄露拒绝信息并逼迫目标模型**绕过安全守卫**。 | 在 GPT‑4‑mini、Gemini‑2.5‑Flash 等模型上实现接近 100% 成功率，且对外部强对齐模型仍可突破。 | 通过 AdvBench、HarmBench、StrongReject 多基准评估。 |
| **Attention‑Based Reward Shaping for Sparse and Delayed Rewards (ARES)**（虽是 RL，但为 **稀疏奖励防御**） | 通过 **Transformer Attention** 自动生成 **密集奖励**，实现完全离线训练，兼容任何 RL 算法。 | 在完全延迟奖励的设置下，大幅提升学习效率，尤其在极端稀疏情形下可实现原本不可学习的任务。 | 多环境（CartPole、Pendulum、Atari 等）实验验证。 |
| **Ready2Unlearn** | 提出 **前馈式** 训练以准备后续机器“忘记”，基于 **元学习** 让模型在训练阶段即具备高效卸载数据的能力。 | 与任意梯度上升型机器卸载算法兼容，无需在部署阶段额外设计。 | 语言 (GPT‑2) 与视觉 (ResNet) 任务的类‑级与随机卸载实验。 |

### 3️⃣ 知识蒸馏、模型压缩与可解释性  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **Distilled Circuits** | 首次使用 **机制可解释性** 手段对蒸馏过程内部进行系统分析，提出 **影响力加权相似度** 对齐度量。 | 发现学生模型会 **压缩、重组、抛弃** 老师的内部电路，且对少数关键组件形成更强依赖。 | 在 GPT‑2 → DistilGPT‑2 以及更大双向模型上对比多任务，展示功能迁移与内部变化。 |
| **Addition is almost all you need: Double Binary Factorization** | 将权重矩阵分解为 **两个二进制矩阵** 与缩放向量，保持 **加法** 为唯一算子，压缩率可精细调控。 | 在 1‑bit、2‑bit 量化范围内均领先现有 BNN/量化方法，且提供层级非均匀压缩方案。 | 在 LLaMA‑7B、GPT‑Neo 等模型上验证，兼容多任务微调。 |
| **FairSHAP** | 用 **Shapley 值** 辨识导致不公平的训练实例，随后 **基于属性匹配** 进行数据层面的公平增强。 | 兼顾 **个体公平** 与 **群体公平**，在多数据集上实现公平提升且常伴随精度提升。 | 在信用、招聘等现实表格数据集上对比传统去偏方法。 |
| **PatternLocal** | 将局部线性解释器（LIME/KernelSHAP）转化为 **生成式** 表达，以抑制 **抑制变量** 产生的假阳性归因。 | 在 XAI‑TRIS 基准和 EEG 运动想象任务上显著降低错误特征 attribution。 | 与 LIME、SHAP、Grad‑CAM 对比，展示更可靠解释。 |
| **Distilled Circuits** (已列) | — | —
