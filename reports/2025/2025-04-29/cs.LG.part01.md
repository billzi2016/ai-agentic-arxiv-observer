# 2025-04-29 · cs.LG · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑29 机器学习（cs.LG）每日研究动态报告  

**总体概览**  
本日共有 79 篇 cs.LG 论文入选，涵盖 **贝叶斯实验设计、动力系统与流形学习、图神经网络（GNN）新范式、生成模型与扩散模型、时序模型与强化学习、因果推断与公平性、语言模型训练与压缩、量子‑机器学习、医学/气象/工业等跨学科应用**，以及 **可解释性、可靠性与安全** 等热点。  
以下报告按照研究主题进行归类，先概述该方向的共性进展，再逐篇阐述核心贡献、方法要点、实验场景与值得关注的创新点，力求让非专业读者也能把握每项工作的技术本质。

---

## Ⅰ. 贝叶斯实验设计与模型辨识  

### 1. 代表性工作
- **《Bayesian Experimental Design for Model Discrepancy Calibration: An Auto-Differentiable Ensemble Kalman Inversion Approach》**  
  - **核心贡献**：提出 **AD‑EKI**（auto‑differentiable ensemble Kalman inversion），在 **贝叶斯实验设计（BED）** 中实现梯度‑自由的信息增益估计，克服了模型偏差（model discrepancy）导致的高维参数难题。  
  - **方法亮点**：将低维物理参数的标准 BED 与高维偏差的 AD‑EKI 交替优化，实现 **双层（bilevel）** 设计；在对流‑扩散案例中展示了对偏差校准的“信息最优”实验收集策略。  
  - **趋势意义**：为 **元学习、结构优化** 等需要双层优化的问题提供了可扩展的计算框架。

---

## Ⅱ. 动力系统、慢流形与分支图的生成  

### 2. 生成慢流形与分支图  
- **《Generative Learning for Slow Manifolds and Bifurcation Diagrams》**  
  - **核心贡献**：将 **条件得分模型（cSGM）** 用于 **慢流形（slow manifold）** 初始化以及 **分支图（bifurcation diagram）** 中的稳态采样。  
  - **创新点**：条件采样直接在 **低维 reduced‑order** 表征上生成符合给定 **QoI（quantity of interest）** 的状态，能够“填补”分支图的缺失段。  

### 3. 流形聚类新范式  
- **《Manifold Clustering with Schatten p-norm Maximization》**  
  - **核心贡献**：提出 **Schatten p‑norm最大化** 以保持类间平衡，同时使用 **标签引导的流形学习**，实现数据结构与标签的一致性。  
  - **实验验证**：在多类数据库上超越传统 **K‑means + Manifold** 方法，显示对 **非线性可分** 数据的强鲁棒性。

---

## Ⅲ. 物理模型数值求解的深度学习加速  

### 4. Boltzmann 方程的神经谱算子  
- **《FourierSpecNet: Neural Collision Operator Approximation Inspired by the Fourier Spectral Method for Solving the Boltzmann Equation》**  
  - **核心贡献**：把 **Fourier 谱方法** 与 **深度网络** 融合，直接在 **Fourier 空间** 学习碰撞算子，具备 **分辨率不变学习（resolution‑invariant）** 与 **零-shot 超分辨** 能力。  
  - **理论保证**：证明所学算子在离散细化极限下收敛到谱解。  
  - **实验**：在 **Maxwellian**、**hard‑sphere** 以及 **非弹性** 碰撞案例上保持精度的同时将计算成本下降 1‑2 量级。

---

## Ⅳ. 时序点过程、强化学习与推理  

### 5. 异步扩散时间点过程  
- **《ADiff4TPP: Asynchronous Diffusion Models for Temporal Point Processes》**  
  - **方法**：设计 **异步噪声调度**，在扩散的每一步向不同时间段注入不同尺度噪声，使得 **早期事件** 生成更快、**远期预测** 更有条件信息。  
  - **训练目标**：基于 **conditional flow matching** 推导的目标函数。  
  - **实验**：在标准 TPP 基准上显著提升 **下一时刻间隔** 与 **事件类型** 预测，且支持可变长度的观测/预测窗口。

### 6. 大模型推理的并行采样  
- **《Reviving Any-Subset Autoregressive Models with Principled Parallel Sampling and Speculative Decoding》**  
  - **创新**：重新激活 **any‑subset autoregressive models (AS‑ARMs)**，提出 **ASSD（Any‑Subset Speculative Decoding）**，在保持 **正确联合分布** 的前提下实现 **并行生成**，理论上网络调用次数上界等于待生成 token 数。  
  - **实验**：在 **填空** 基准上跑出 200M 参数模型的 SOTA，接近 50× 更大的模型性能。

### 7. 强化学习对大模型推理的改进  
- **《Token‑Efficient RL for LLM Reasoning》**  
  - **核心思路**：在 **LoRA** 参数高效微调框架下，只对 **关键 token 子集** 进行奖励信号传播，提出 **S‑GRPO** 与 **T‑SPMO** 两种 **critic‑free** 策略。  
  - **结果**：在 **SVAMP** 基准上将 46% 的准确率提升至 70% 以上，展示 **选取 token 级别奖励** 的正则化效应。

### 8. 迁移学习中的 **1‑shot** RL 训练  
- **《Reinforcement Learning for Reasoning in Large Language Models with One Training Example》**  
  - **关键发现**：仅使用 **1‑2** 个数学示例即能把 **Qwen2.5‑Math‑1.5B** 的 MATH500 任务准确率从 36% 提升至 74% 左右，且 **cross‑category 泛化** 与 **自我反思** 增多。  
  - **机制阐释**：实验表明 **policy‑gradient loss** 是提升的主要驱动力，而 **熵正则** 对探索至关重要。

---

## Ⅴ. 图神经网络（GNN）新视角  

### 9. 动态同质性（Homophily）  
- **《Understanding GNNs and Homophily in Dynamic Node Classification》**  
  - **新概念**：提出 **动态同质性** 衡量节点 **未来标签** 与 **当前邻居标签** 的一致性。  
  - **理论**：在 **GCN** 中证明判别性能受该概率控制。  
  - **实验**：基准数据集显示 **低动态同质性** 时常规 GNN 崩溃，提示后续需要 **时序‑aware** 的邻域聚合。

### 10. 异质图的**位置编码**  
- **《Learning Laplacian Positional Encodings for Heterophilous Graphs》**  
  - **贡献**：提出 **LLPE**，利用 **完整 Laplacian 谱** 学习可捕获 **同质/异质** 结构的 **可学习位置编码**。  
  - **理论**：证明能近似任意图距离并拥有良好 **泛化界**。  
  - **实验**：在 12 项基准上为多种 GNN（含 **Graph Transformer**）提升 **35%（合成）** 与 **14%（真实）** 的精度。

### 11. 稀疏流动注意力（SFi‑Former）  
- **《SFi-Former: Sparse Flow Induced Attention for Graph Transformer》**  
  - **方法**：通过 **网络流（network flow）** 与 **ℓ₁ 正则化** 学习稀疏注意力模式，缓解 **GT** 的 **过度全局化** 与 **结构偏差**。  
  - **结果**：在 **LongRange Graph Benchmark (LRGB)** 上取得 SOTA，在标准 GNN 基准上也保持竞争力，且 **泛化差距** 明显缩小。

### 12. 结构偏差与对抗防御  
- **《Mitigating the Structural Bias in Graph Adversarial Defenses》** 与 **《Quantifying the Noise of Structural Perturbations on Graph Adversarial Attacks》**  
  - **两篇关联**：前者提出 **hetero‑homo 增强图构造 + k‑NN 增强 + 多视图注意** 以缓解低度节点的防御偏差；后者定义 **噪声 (noise)** 量化每条对抗链接的攻击强度，并提出基于 **噪声 + 分类边际** 的三种攻击策略。  
  - **意义**：为 **GNN** 的 **鲁棒性评估** 与 **防御设计** 提供了 **可解释的度量** 与 **结构化的解决方案**。

### 13. 图 OOD 检测与零样本学习  
- **《GLIP-OOD: Zero‑Shot Graph OOD Detection with Graph Foundation Model》**  
  - **创新**：借助 **图基础模型（GFM）**，仅使用 **类标签名称** 即可进行 **节点层 OOD** 检测，甚至在无 OOD 名称的情形下通过 **LLM** 生成 **伪 OOD 标签**（GLIP‑OOD），实现 **全零样本** 检测，性能媲美监督基准。  
- **《Graph Synthetic Out‑of‑Distribution Exposure with Large Language Models》**  
  - **思路**：利用 **LLM** 零‑shot生成 **伪 OOD** 节点并进行 **暴露（exposure）**，在无需真实 OOD 数据的情况下提升 OOD 检测 AUROC 达 **23.5%**。  

---

## Ⅵ. 因果推断、个体化治疗与公平性  

### 14. 数据漂移下的因果效应估计  
- **《The Estimation of Continual Causal Effect for Dataset Shifting Streams》**  
  - **框架**：**ICE‑PKD**（Incremental Causal Effect with Proxy Knowledge Distillation），包括 **多处理提升网络** + **增量训练 + replay‑based 知识蒸馏**，专为 **时间序列数据漂移** 设计。  
  - **贡献**：提出 **新评估指标** 兼顾 **多处理** 场景，已在 **骑行平台** 实际营销系统中部署。

### 15. 兼顾匹配与可忽略性的表征学习  
- **《Representation Learning Preserving Ignorability and Covariate Matching for Treatment Effects》**  
  - **技术**：两段式网络：① **梯度匹配** 跨域子抽样实现 **因果侧信息**；② **协变量匹配变换** 生成 **近似有效调整集**，理论上可给出 **因果效应区间** 的可测界。  
  - **实验**：在 **IHDP、Jobs、Cattaneo** 以及 **影像 Crowd Management** 数据集上显著降低 **ATE** 与 **PEHE** 误差。

### 16. 决策中心公平（Decision‑Centric Fairness）  
- **《Decision‑centric fairness: Evaluation and optimization for resource allocation problems》**  
  - **核心观点**：只在 **决策阈值区间** 强制 **人口统计平等（demographic parity）**，避免在全分布上施加过于严格的约束导致 **性能退化**。  
  - **实验**：在多套 **半合成** 数据上证明该方法在保持 **资源分配质量** 的同时提升公平指标。

### 17. 模型约束的子群识别  
- **《MOSIC: Model‑Agnostic Optimal Subgroup Identification with Multi‑Constraint for Improved Reliability》**  
  - **创新**：将 **约束优化（size、倾向性等）** 直接嵌入 **原始（primal）** 子群搜索，通过 **无约束可微 min‑max** 重构实现 **梯度降‑上** 求解。  
  - **实验**：比传统 **CATE‑阈值** 方法在 **约束满意度** 与 **效益子群** 上均有显著优势。

---

## Ⅶ. 大语言模型（LLM）训练、压缩与安全  

### 18. 低秩梯度投影提升 LLM 训练规模  
- **《GaLore 2: Large‑Scale LLM Pre‑Training by Gradient Low‑Rank Projection》**  
  - **进展**：解决 **SVD 计算开销** 与 **FSDP 并行** 的兼容性，实现对 **Llama‑7B** 的 **5000 亿 token** 预训练；展示 **显存节约** 与 **训练效率** 的两位数提升。

### 19. 硬件‑友好的注意力机制  
- **《Softpick: No Attention Sink, No Massive Activations with Rectified Softmax》**  
  - **技术**：用 **非归一化、矩形（rectified）Softmax** 替代传统 Softmax，完全消除 **attention sink**，降低激活峰度，提升 **低位量化** 与 **稀疏化** 效果。  

### 20. 结构化剪枝：AMP  
- **《Efficient LLMs with AMP: Attention Heads and MLP Pruning》**  
  - **方法**：基于 **输入投影权重** 评估 **Attention Head** 与 **MLP** 重要性，实现 **30% 剪枝**（保留 70% 参数）且 **零样本任务** 下降 < 1.5%。在 **常识推理** 上比前沿方法提升 **1.49%**。

### 21. 低秩稀疏注意力的可解释性  
- **《Towards Understanding the Nature of Attention with Low‑Rank Sparse Decomposition》**（Lorsa）  
  - **贡献**：将 **MHSA** 分解为 **低秩 + 稀疏** 两部分，发现 **算术、继承、成功者等** 注意头的更细粒度行为，且在 **Llama‑3.1‑8B** 上发现 **完整算术电路**。  

### 22. 大模型安全的代理系统  
- **《AegisLLM: Scaling Agentic Systems for Self‑Reflective Defense in LLM Security》**  
  - **系统**：由 **orchestrator、deflector、responder、evaluator** 四类自主代理组成，使用 **DSPy** 自动化提示优化，实现 **强‑拒绝（StrongReject）** 基准上 **51%** 提升，且 **误拒率** 仅 **7.9%**。  

###
