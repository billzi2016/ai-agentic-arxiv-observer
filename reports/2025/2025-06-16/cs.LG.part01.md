# 2025-06-16 · cs.LG · Part 1/1

> 论文数：104 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑06‑16  cs.LG 研究动态报告**  
（共 104 篇论文，全部来源于 arXiv cs.LG 类目）

---

## 一、热点方向概览

| 方向 | 关键技术/概念 | 代表性论文（编号） | 研究趋势 |
|------|--------------|-------------------|----------|
| 基础模型 & 大语言模型（LLM） | RoBERTa‑based 抗体模型、离散扩散、稀疏自编码器、可解释特征恢复、学习率自适应搜索 | 1、74、95、35 | **模型规模继续增长**的同时，**可解释性、可控性、训练效率**成为新的突破口。 |
| 几何视角的迁移学习 & 参数空间对称性 | Ricci 曲率对齐、参数空间对称性、Riemannian 曲率匹配 | 2、3 | **几何结构化的知识整合**正在为跨域迁移提供理论支撑。 |
| 序列建模 & 推荐系统 | 长短期注意力、内容增强、时间感知、序列位置编码 | 4、36 | **多模态内容融合**（文本、商品描述）与 **位置编码的可扩展性** 成为提升序列推荐性能的主要手段。 |
| 时间序列预测 & 缺失值处理 | Forecast‑Then‑Optimize、协同插值‑预测网络、时空图压缩 | 5、9、12 | **预测‑后‑优化** 与 **端到端缺失值学习** 正在取代传统两步式方案。 |
| 持续学习（Continual Learning） | 记忆机制、结构化正则化、回放、架构改造 | 6 | **大模型（LLM、MLLM）** 的持续学习正快速从“迁移学习”转向“无灾难遗忘”。 |
| 机器删除（Unlearning） & 隐私 | 空间复杂度、Sharpness‑Aware、Certified 数据水印 | 7、68、22 | **删除效率** 与 **可验证性** 成为数据合规的核心需求。 |
| 拓扑/几何约束的生成模型 | 高阶 ODE 求解、Graph Diffusion、Laplacian‑Positional‑Encoding、Evolvable Diffusion | 8、39、48、77 | **高阶数值求解** 与 **物理/图结构约束** 正推动生成模型向更精准的科学计算靠拢。 |
| 图神经网络 & 知识图谱 | 不确定性‑融合 GNN、动态图压缩、知识图驱动基因发现、动机‑图谱 | 10、12、17、24、84 | **不确定性量化** 与 **知识图谱融合** 成为图学习提升可信度的关键。 |
| 公平性 & 多模态医学 AI | 多模态嵌入公平评估、EHR 预测、基因‑药物亲和力 | 13、23、26 | **公平度量（EDDI）** 与 **跨模态知识对齐** 正在推动临床 AI 的可靠部署。 |
| 强化学习 & 探索 | GP‑Diffusion Policy、SEE、宏动作信用共享、Policy Mirror Descent | 15、40、65、81 | **对分布漂移的鲁棒探索** 与 **宏动作结构化** 正在提升 RL 在真实系统中的适应性。 |
| 联邦学习 & 资源受限优化 | 联邦 ADMM、拜占庭容错、预算计划、无需通信的局部更新 | 21、51、32 | **贝叶斯‑双线性视角** 与 **预算‑计划驱动的资源约束** 成为分布式学习的新范式。 |
| 物理信息神经网络（PINN） & PDE 优化 | 稳定性与一致性理论、导数学习的虚拟 Fourier 层、Adjoint‑Optimized PDE | 50、18、57 | **理论保证** 与 **高效求导** 正使 PINN 成为工业 PDE 求解的可行替代方案。 |
| 新颖模型结构 & 可解释 AI | Polyra Swarms、Mixture of Cognitive Reasoners、Neurons‑as‑Positions、GLU‑Attention | 29、38、44、104 | **从函数逼近到几何/认知结构** 的转变，兼顾 **解释性** 与 **计算效率**。 |
| 训练动态、收敛与可视化 | 训练轨迹敏感性、梯度‑路径、调度器自适应、Loss‑Plateau 机制 | 30、64、31、70 | **训练过程的可解释性** 与 **调度器自适应** 正被系统化为提升大模型可靠性的手段。 |
| 多任务学习 & 模型合并 | 局部化合并、共识感知掩码、低秩适配、任务感知分解 | 43、25、45 | **任务间冲突的局部化解决** 与 **低秩适配** 成为多任务模型调优的热点。 |
| 数据集 & 基准平台 | SAGDA、PeakWeather、xbench、JobShopLab、SAGDA、Prime 等 | 19、59、58、52 | **行业‑特化数据集的开源** 与 **真实业务评估套件** 正在加速科研向工业迁移。 |
| 安全 & 对齐 | 思想犯罪（后门/误导）、时间‑安全抽样、后置检测、合规验证、MCP 安全 | 28、54、96、60 | **模型后门的隐藏性** 与 **安全度量的可验证边界** 成为对齐研究的关键焦点。 |
| 其它交叉创新 | 组合优化（MoE 负载平衡）、离散 Diffusion 长度可变、对比学习的流体力学、图‑生成的 Bures‑Wasserstein 流 | 99、53、69、97 | **跨学科数学工具**（Optimal Transport、流体动力学、图论）正为生成与推断提供新算子。 |

> **总体趋势**：  
> 1. **跨模态与物理约束** 正进入生成模型的主流（如 Diffusion + 图结构、PDE‑约束的 NN）。  
> 2. **可解释性、可控性和隐私合规** 成为所有规模模型（LLM、GNN、RL）共同的设计目标。  
> 3. **效率提升（算力、内存、训练时间）** 通过自适应学习率、参数位置优化、稀疏激活等技术持续突破。  
> 4. **理论驱动的安全与稳健**（如空间复杂度下界、Sharpness‑Aware Unlearning、对抗资源约束）正与实证系统并行发展。

---

## 二、代表性工作细分评述

下面按主题逐篇给出核心贡献、方法特点、实验对象/任务以及值得关注的创新点。**所有专有名词、模型、数据集均保留原文英文**。

### 1. 基础模型与大语言模型

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **1** | **Antibody Foundational Model : Ab‑RoBERTa** | 首个公开的 RoBERTa‑架构抗体专用 LLM，参数仅 125 M（比 ProtBERT 420 M 小），支持 **paratope 预测** 与 **humanness 评估**。 | 基于 RoBERTa，利用 **Observed Antibody Space (OAS)** 大规模抗体序列库进行预训练。模型已在 **huggingface** 公开。 | 抗体序列数据 (OAS)；评估任务包括抗体亲和力相关子任务。 |
| **74** | **Discrete Diffusion in Large Language and Multimodal Models: A Survey** | 首次系统化 **离散扩散模型（dLLM / dMLLM）** 的发展历程、数学框架、训练与推理技巧、可信度问题及应用场景。 | 对 **并行解码、控制生成、动态感知** 等优势进行归纳，并提供 **模型列表、技术分类**。 | 综述覆盖 2022‑2025 大量工业/学术离散扩散模型（如 Denoising Diffusion Implicit Models、Diffusion Transformers）。 |
| **95** | **Taming Polysemanticity in LLMs: Provable Feature Recovery via Sparse Autoencoders** | 提出 **统计框架 + 偏置自适应 (bias adaptation)** 的稀疏自编码器训练算法，**首次提供特征可恢复的理论证明**，并在 1.5 B 参数 LLM 上实现 **显著的单语义特征分离**。 | 通过 **特征可识别性定义**、**Group Bias Adaptation (GBA)**，并给出 **恢复定理**。 | 在 1.5 B LLM 上对比传统 SAE、展示单语义特征的可解释性提升。 |
| **35** | **AdaLRS: Loss‑Guided Adaptive Learning Rate Search for Efficient Foundation Model Pretraining** | 设计 **Plug‑in‑and‑play** 的学习率搜索器 **AdaLRS**，仅依赖 **loss 下降速度**，理论证明 **loss 与 descent velocity凸**，可在 LLM 与 VLM 预训练中自动逼近最优学习率。 | **在线搜索**、**无额外超参**、兼容多种 **learning‑rate scheduler**。 | 在 LLaMA‑style LLM 与 CLIP‑style VLM 上实验证明可提升 **1‑2%** 准确率并显著降低调参成本。 |
| **104** | **GLU Attention Improve Transformer** | 将 **Gated Linear Units (GLU)** 引入 **Attention value**，实现 **零额外参数、几乎无计算开销** 的非线性化；在文本与视觉任务上提升 **收敛速度与最终性能**。 | 与 **FlashAttention、RoPE、GQA** 等兼容，可即插即用。 | 在 **WMT、ImageNet** 基准上实现 **+0.4 BLEU / +1.2% top‑1** 的提升。 |

### 2. 几何视角的迁移学习 & 参数空间对称性

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **2** | **Geometric Embedding Alignment via Curvature Matching in Transfer Learning (GEAR)** | 首次将 **Ricci 曲率** 对齐用于 **跨模型知识聚合**，构建 **GEAR** 框架，实现 **23‑%（随机）/ 11‑%（scaffold）** 的分子任务提升。 | 通过 **Riemannian 曲率匹配** 统一不同模型的潜在空间；在 **23 对分子任务** 上验证。 | 分子属性预测（如 QM9、ESOL）多源数据。 |
| **3** | **Symmetry in Neural Network Parameter Spaces** | 综述 **参数空间对称性**（如置换、标度、激活等）对 **loss landscape、优化 dynamics、模型复杂度** 的影响，提出若干 **开放问题**。 | 系统梳理 **文献、对称性与学习理论的关联**，指出 **对称性是理解 over‑parameterization 的新视角**。 | 综述，无实验。 |

### 3. 序列建模与推荐系统

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|----------|-----------|
| **4** | **C‑TLSAN: Content‑Enhanced Time‑Aware Long‑ and Short‑Term Attention Network** | 将 **商品文本内容** 融入 **长短期注意力层**，显著提升 **Amazon 10 类目** 的 **AUC、Recall@10、Precision@10**（分别提升 1.66%、93.99%、94.80%）。 | **内容嵌入直接进入注意力**；兼容 **LLM‑based** 顺序推荐基线。 | 大规模 **Amazon** 数据集，10 类目。 |
| **36** | **SeqPE: Transformer with Sequential Position Encoding** | 提出 **SeqPE**：把 **位置索引视为符号序列**，采用 **轻量
