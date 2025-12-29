# 2025-12-24 · cs.LG · Part 1/1

> 论文数：46 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑24 cs.LG 研究动态报告  
（共 46 篇论文，全文基于摘要，未进行任何捏造）

---

## 一、当日热点方向概览  

| 序号 | 热点方向 | 涉及论文（编号） |
|------|----------|------------------|
| 1 | **模型压缩·显存与计算资源高效化** | 1、7、45 |
| 2 | **对抗鲁棒性与形式化安全认证** | 2、4、26 |
| 3 | **图神经网络（GNN）及其在组合优化/时序预测中的应用** | 3、6、9、18、19、42 |
| 4 | **扩散模型的理论与应用创新** | 5、13、20、36 |
| 5 | **强化学习（RL）在新任务中的扩展** | 11、14、22、26、32、34 |
| 6 | **大语言模型（LLM）评估、调度与业务化** | 8、16、46 |
| 7 | **机器学习理论：特征学习动力学、稳定性、等变性** | 17、24、37、38 |
| 8 | **生成式模型与合成数据** | 10、32、36 |
| 9 | **药物发现与生物信息学** | 11、28、41 |
|10 | **多任务/数据效率、知识蒸馏** | 21、27、33 |
|11 | **面向工业/物理仿真的 AI 应用** | 9、39、44、45 |
|12 | **业务分析与营销决策的机器学习化** | 8、31、30 |
|13 | **医学/生命科学专用模型** | 23、43 |

> **总体趋势**：在“如何把大型模型跑进边缘/单卡” 与 “如何给模型提供可靠的安全、可解释、可调度保障” 这两条主线交叉的背景下，出现了大量 **系统层面的算法+实现**（如自定义 kernel、可逆块、SAM‑based 蒸馏）以及 **理论层面的形式化证书、学习动力学分析**。与此同时，**跨模态**（LLM+图、LLM+药物）与 **生成式大模型**（扩散、GP、RL‑驱动）继续向实际业务（定价、药物、航空）渗透。

---

## 二、代表性工作详解  

### 1️⃣ 模型压缩与显存友好实现  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] Memory‑Efficient Acceleration of Block Low‑Rank Foundation Models on Resource Constrained GPUs** | 首次用 **roofline 分析** 证明 BLR 在多 token 推理会因显存瓶颈失速；提出 **自定义 Triton kernel** 完成 **partial fusion + layout 优化**，实现 3.76× 加速、3× 压缩。 | - 针对 **Monarch / BLAST** 两种 BLR 方法的算子级实现 <br> - 在 **Jetson Orin Nano、A40** 等低显存 GPU 上验证，覆盖 Llama‑7B、GPT2‑S、ViT‑B 等多模型。 | 代码开源 <https://github.com/pabillam/mem-efficient-blr>，对实际部署提供直接可用的高效后端。 |
| **[7] RevFFN: Memory‑Efficient Full‑Parameter Fine‑Tuning of Mixture‑of‑Experts LLMs with Reversible Blocks** | 引入 **可逆 Transformer block**，使得 MoE 大模型在 **全参数微调** 时无需保存激活，显著降低峰值显存。 | - 设计 **Reversible Feed‑Forward + Attention** 结构，使前向输出即可恢复输入； <br> - 与 DeepSpeed、ZeRO、FSDP 相比，仅需单卡即可完成全参微调。 | 在 LLM‑MoE 上实现 **单卡完整微调**，开启了普通科研工作站可直接微调百亿参数模型的可能。 |
| **[45] LuxIA: A Lightweight Unitary matrix‑based Framework Built on an Iterative Algorithm for Photonic Neural Network Training** | 针对 **光子神经网络（PNN）** 的转移矩阵计算瓶颈，提出 **Slicing 方法**（分块乘法）兼容 **反向传播**，显著削减显存/时间。 | - 兼容大规模 **unitary / linear** 光子层； <br> - 与传统全矩阵乘法相比，内存占用降低 5‑10 倍，训练时间缩短 3‑4 倍。 | 在 MNIST、Digits、Olivetti 等基准上均超越现有 PNN 仿真工具，推动光子 AI 硬件的快速迭代。 |

> **为什么值得关注**：三篇工作共同表明，**从算子层面到体系结构层面**的协同优化正成为让大模型“跑进边缘”的关键路径。尤其是自定义 kernel 与可逆块的组合，为未来 **通用化的显存友好微调框架**奠定了技术基石。

---

### 2️⃣ 对抗鲁棒性与形式化安全认证  

| 论文 | 核心贡献 | 方法亮点 | 实验/效果 |
|------|----------|----------|-----------|
| **[2] Robustness Certificates for Neural Networks against Adversarial Attacks** | 把 **梯度训练过程** 抽象为 **离散时间动力系统 (dt‑DS)**，首次将 **Barrier Certificates (BC)** 引入 **数据投毒鲁棒性**  formal 认证。 | - BC 用 **神经网络** 参数化，训练于 **有限投毒轨迹**； <br> - 通过 **Scenario Convex Program (SCP)** 获得 **PAC** 下界，统一 **训练‑时** 与 **测试‑时** 攻击的证书。 | 在 MNIST、SVHN、CIFAR‑10 上可证 **非平凡扰动预算**，且不依赖特定攻击模型或污染程度。 |
| **[4] Time‑Efficient Evaluation and Enhancement of Adversarial Robustness in Deep Neural Networks** | 论文定位于 **红蓝对抗框架** 的 **时间瓶颈**，提供 **快速评估 + 加速增强** 方法（细节未公开）。 | - 通过 **算法层面的简化**（具体实现缺失）降低大模型对抗评估的计算成本。 | 为后续 **对抗训练/检测** 的工业化提供潜在加速思路。 |
| **[26] Improving the Convergence Rate of Ray Search Optimization for Query‑Efficient Hard‑Label Attacks** | 将 **Nesterov 加速** 思想迁移到 **硬标签黑盒攻击** 的 **射线搜索** 上，提出 **ARS‑OPT** 与 **PARS‑OPT**（融合 surrogate‑model 先验）。 | - 依据 **动量估计未来射线方向**，理论上提升收敛速率； <br> - 在 ImageNet、CIFAR‑10 上查询次数显著低于 13 种最先进方法。 | 为 **对抗鲁棒性评估** 提供更高效的 **攻击基准**，间接推动防御方法的研发。 |

> **趋势判断**：从 **形式化证书**（[2]）到 **高效攻击基准**（[26]），研究正在向 **“可证明、可量化、可加速”** 的全链条发展。未来可能出现 **统一的鲁棒性评估/认证平台**，兼容训练、测试、推理三阶段。

---

### 3️⃣ 图神经网络、组合优化与时序预测  

| 论文 | 场景 | 亮点 |
|------|------|------|
| **[3] From GNNs to Symbolic Surrogates via Kolmogorov‑Arnold Networks for Delay Prediction** | 网络流延迟预测 | - 引入 **KAN (Kolmogorov‑Arnold Network)** 替代 MLP，显著降低参数； <br> - **KAMP‑Attn** 将 KAN 融入消息传递与注意力； <br> - 进一步 **符号回归** 生成 **闭式方程**，实现透明轻量部署。 |
| **[6] Towards a General Framework for Predicting and Explaining the Hardness of Graph‑based Combinatorial Optimization Problems using Machine Learning and Association Rule Mining** | 组合优化实例硬度预测（最大团） | - 两阶段：**机器学习硬度分类** + **关联规则解释**（FP‑Growth）； <br> - 只用 **3 个图特征** 即可达到 **Weighted F1=0.992**； <br> - 解释规则 **support=0.883**，易于业务决策。 |
| **[9] A Multi‑fidelity Double‑Delta Wing Dataset and Empirical Scaling Laws for GNN‑based Aerodynamic Field Surrogate** | 航空气动场 GNN 代理 | - 发布 **2448 条多尺度流场** 数据集（VLM+RANS）； <br> - 通过 **经验幂律** (`error ∝ N^{-0.612}`) 解析 **数据规模‑模型容量** 关系； <br> - 为 **数据生成成本‑模型训练预算** 的权衡提供量化指南。 |
| **[18] Shared Representation Learning for High‑Dimensional Multi‑Task Forecasting under Resource Contention in Cloud‑Native Backends** | 云原生后端多任务时序预测 | - **共享编码 + 状态融合** 捕捉不同指标之间的 **结构依赖**； <br> - **自适应特征流调节** 抵御 **非平稳负载/拓扑漂移**； <br> - 在多指标监控数据上显著领先基线。 |
| **[19] A Mechanistic Analysis of Transformers for Dynamical Systems** | Transformer 在动力系统建模中的机制 | - 将 **因果自注意力** 解读为 **线性、历史相关的递归**； <br> - 对 **线性**、**非线性（部分可观测）** 两类系统给出 **表示能力限制/优势** 的理论分析； <br> - 揭示 **softmax 约束导致的过平滑** 与 **注意力作为自适应延时嵌入** 的双重角色。 |
| **[42] Graph Attention‑based Adaptive Transfer Learning for Link Prediction** | 跨图迁移的链接预测 | - **全局邻居嵌入** 作为 **self‑attention bias**，捕获跨数据集的全局特征； <br> - **轻量自适配层** 在微调阶段加速收敛； <br> - 在 7 大公开数据集上实现 **SOTA**。 |

> **共性**：所有工作均围绕 **“图结构”** 进行 **特征压缩、跨任务共享、可解释/可迁移** 三大需求展开。**KAN、FP‑Growth、经验幂律** 等方法为 **模型轻量化、可解释性和数据效率** 提供了新思路。

---

### 4️⃣ 扩散模型的理论深化与生成式应用  

| 论文 | 贡献 | 方法点 |
|------|------|--------|
| **[5] DiEC: Diffusion Embedded Clustering** | 利用 **预训练扩散模型的多尺度表示** 找到 **最佳聚类层+时间步**（COL/COT），无需对比学习或增强约束。 | - **无监督搜索** 在 **层×噪声时间** 空间定位 **最具聚类性的表示**； <br> - 采用 **DEC‑style KL‑divergence** + **随机时间去噪** 维持生成能力。 |
| **[13] Generalization of Diffusion Models Arises with a Balanced Representation Space** | 从 **表示学习视角** 证明 **记忆 vs. 泛化**：记忆对应 **尖锐局部表示**，泛化对应 **平衡表示**。 | - 在两层 ReLU DAE 上理论证明； <br> - 实验发现 **真实扩散模型**（无条件、文本到图像）同样出现该结构； <br> - 基于此提出 **记忆检测** 与 **表示驱动的编辑** 方法。 |
| **[20] STLDM: Spatio‑Temporal Latent Diffusion Model for Precipitation Nowcasting** | 将 **扩散模型** 与 **传统确定性预报** 结合，实现 **降水即刻预报**。 | - 双阶段：**条件网络（确定性）** + **潜在扩散（细化）**； <br> - 在多雷达数据集上 **性能 > SOTA**，且 **推理更快**。 |
| **[36] dUltra: Ultra‑Fast Diffusion Language Models via Reinforcement Learning** | 用 **RL (GRPO)** 学习 **并行解码的 unmasking 策略**，把 **Masked Diffusion LLM** 的并行度提升到 **>5 tokens / forward**。 | - 引入 **unmasking planner head**（Bernoulli 采样）； <br> - 多种奖励（真实性、蒸馏、解码步数）联合优化； <br> - 在数学推理、代码生成上 **精度‑效率** 双赢。 |

> **整体趋势**：从 **表示分析**（[13]）到 **任务特化搜索**（[5]）再到 **RL‑驱动的并行生成**（[36]），扩散模型正从 **“大而全”** 向 **“可解释+高效+任务适配”** 方向快速演进。

---

### 5️⃣ 强化学习在跨域任务中的新进展  

| 论文 | 应用场景 | RL 创新 |
|------|----------|--------|
| **
