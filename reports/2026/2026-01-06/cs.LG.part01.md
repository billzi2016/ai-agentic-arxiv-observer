# 2026-01-06 · cs.LG · Part 1/1

> 论文数：70 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑06 cs.LG 每日研究动态报告  

**数据来源**：本报告围绕 arXiv cs.LG 类别于 2026‑01‑06 发布的 70 篇论文（标题 + 摘要）进行梳理。所有阐述均严格基于摘要内容，未作任何未出现的信息补充。  

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 包含论文（标题） | 关键关键词 |
|------|------|-------------------|----------|
| 1 | **大语言模型（LLM）训练/推理加速** | Chronicals (1) • Ratio‑Variance R²VPO (47) • Joint KV‑Cache Encoding (26) • LoRA + theory (1) • CRoPE 参数化 (9) | 3.51× 加速、内存融合、梯度压缩、KV‑Cache 共享、软硬件协同 |
| 2 | **RL‑驱动的后训/对齐** | Prioritized Replay for RL Post‑training (3) • Q‑Regularized Generative Auto‑bidding (11) • RAILS 攻击 (59) • SPICE（贝叶斯 ICRL） (23) • Ratio‑Variance R²VPO (47) | 任务级优先重放、双 Q‑价值正则、无梯度攻击、贝叶斯更新、方差约束 |
| 3 | **机制可解释性 & Prompt/Latent Steering** | Gradient‑Ascent Persona Control (18) • ATLAS (29) • Prompt‑Counterfactual Explanations (34) • Mechanistic Interpretability Stress‑test (25) • PromptPort (66) | 人格控制、动态潜在验证、反事实 Prompt、稀疏自编码器、格式可靠性 |
| 4 | **多模态 LLM 在专业领域的落地** | Uni‑FinLLM (6) • Aligning Findings with Diagnosis (48) • ChemBART (19) • PanSubNet（病理子型） (57) | 金融宏观‑微观统一、医学报告自洽、化学合成全流程、病理图像基因子型 |
| 5 | **公平性、因果 & 鲁棒学习** | Causal Manifold Fairness (24) • Multi‑Distribution Conformal Prediction (22) • Counterfactual Fairness with Graph Uncertainty (42) • Topology‑Independent Robustness (7) | 几何不变、分布覆盖、图不确定性、标签投毒拓扑独立性 |
| 6 | **图神经网络（GNN）Prompt 与稀疏化** | Spiking Graph Prompt Feature (4) • MixTTE（MoE 交通） (20) • Sparse Leaf‑Incidence Kernels (10) | 脉冲神经元、稀疏叶子核、专家混合 |
| 7 | **高维特征选择 & 医疗/生物数据** | MAFS (5) • HEEGNet（超曲面 EEG） (49) | 多头注意、过滤先验、超bolic 嵌入 |
| 8 | **量子机器学习** | Quantum‑Enhanced Neural Contextual Bandits (15) • Projected Quantum Kernels + CNN (54) | QNTK‑UCB、量子核、参数节约 |
| 9 | **扩散模型的效率与可控性** | RadioDiff‑Flux (12) • Scalable‑Precise Concept Unlearning (69) • Critic‑Guided Diffusion Unlearning (43) | 中点复用、谱正则、时序 critic |
| 10 | **时序/时间序列方法的系统化** | Scaling Laws of ML‑OPF (8) • Electricity Price Forecasting (14) • RATS 时间序列增强 (35) • Time‑Aware Synthetic Control (31) | 数据/计算规模律、线上学习、增广库 |
| 11 | **自监督/自演化的模型结构探索** | From Memorization to Creativity (21) • Polymath RL (32) • Autonomous Research Agents (46) | 架构生成、单样本强化、AI 科研管线 |
| 12 | **能效 & 生产部署** | Green MLOps (65) • KV‑Cache 共享 (26) • Energy‑aware inference 与阈值控制 (65) | 碳足迹、闭环调度、硬件适配 |
| 13 | **理论与方法论** | Sparse Knowledge Distillation (40) • LUT‑KAN (52) • Spectral Archaeology (60) • SIGMA‑模型坍缩 (56) • Convergence of Preconditioned GD (36) | 软化算子、查表量化、谱指纹、矩阵特征、预调梯度 |

> **总体趋势**：  
> - **加速与内存压缩**仍是 LLM 产业化的核心瓶颈，出现了从算子融合（Chronicals）到 KV‑Cache 共享（Joint KV‑Cache）的一体化解决方案。  
> - **RL‑后训练**的研究正从“更好挑选训练样本”向“更稳健利用旧轨迹”扩展，表现为 **Prioritized Replay**、**Q‑Regularized Auto‑Bidding**、**Ratio‑Variance R²VPO** 等多角度突破。  
> - **可解释/可控生成**领域出现 **梯度上升 Prompt 发现**、**ATLAS 动态潜在验证**、**Prompt‑Counterfactual** 等方法，强调 **解释可追溯 + 自动化**。  
> - **多模态对齐**在金融、医学、化学等高价值场景快速落地，**统一 Transformer + 任务头**的架构（Uni‑FinLLM）显示出 *跨尺度* 信息融合的潜力。  
> - **公平性**与 **鲁棒性**正从单一分布转向 **多源/多分布** 与 **拓扑无关** 的理论框架，为真实系统的安全部署奠定数学基础。  

---

## Ⅱ. 代表性工作深度解读  

### 1. Chronicals：LLM 微调的“全栈”加速器  
- **核心贡献**：在 **7B 参数**模型的全微调情境下，实现 **3.51×**（对比 Unsloth）速度提升，且在 LoRA‑rank‑32 场景下提升 **4.10×**。  
- **技术要点**（四大优化）  
  1. **融合 Triton 核**：RMSNorm、SwiGLU、QK‑RoPE 进行算子融合，显著削减 **75%** 的显存读写。  
  2. **Cut Cross‑Entropy**：在线 softmax 将 logits 所占显存从 **5 GB** 降至 **135 MB**。  
  3. **LoRA+**：理论推导的 **16×** 差分学习率，用于 adapter 矩阵的快速收敛。  
  4. **Best‑Fit‑Decreasing（BFD）序列打包**：补齐 padding，恢复 **60‑75%** 的计算效率。  
- **实验**：在 A100‑40GB 上对 Qwen2.5‑0.5B 完整微调，达到 **41 184 tokens/s**；对比 Unsloth 仅 **11 736 tokens/s**。  
- **附加价值**：公开全部数学证明（online softmax 正确性、FlashAttention 复杂度、LoRA+ 学习率推导）以及 **pip 包** 支持快速复现。  

### 2. Ratio‑Variance Regularized Policy Optimization (R²VPO)  
- **问题定位**：传统 PPO/GRPO 的 **ratio clipping** 会硬性截断高回报动作的梯度，导致稀有但关键的“eureka” 轨迹被抹去，且在数据稍显陈旧时直接丢弃。  
- **创新点**：将 **policy ratio 的方差** 作为约束，形成 **平滑的信赖域**，并在 **原始-对偶** 框架下实现 **off‑policy** 样本的动态再加权。  
- **实验**：在 DeepSeek‑Distill‑Qwen‑1.5B 与 openPangu‑Embedded 系列（1B/7B）上分别针对数学推理基准测试，**相对提升最高 17%**，且 **rollout 采样量减半**。  
- **意义**：提供了一条 **理论可解释 + 经验高效** 的路径，使 RL‑fine‑tuning 在大模型对齐中更具数据利用率。  

### 3. ATLAS：自适应测试‑时潜在 Steering  
- **背景**：固定强度的潜在干预在不同题目上表现差异大，易出现 **过度** 或 **不足** 的 steering。  
- **方案**：引入 **轻量外部验证器**（latent verifier），在解码每一步时评估当前隐藏状态的推理质量，决定 **是否**、**何强度** 应用 Steering。  
- **结果**：在多个数学推理基准（如 GSM8K、MATH）上 **显著提升准确率**，同时 **降低 token 使用量**，显示出 **推理效率 + 质量** 的双赢。  

### 4. Uni‑FinLLM：跨尺度金融大模型  
- **任务**：**微观**（单支股票走势预测）—**中观**（信用风险评估）—**宏观**（系统性风险预警）三层任务统一建模。  
- **架构**：共享 **Transformer** 主干 + **模块化任务头**，并通过 **跨模态注意力** 融合文本、数值时间序列、公司基本面与视觉（如资产图片）四类数据。  
- **实验**：在公开金融数据集上，  
  - 股票方向精度 **67.4%**（提升 **5.7%**）  
  - 信用风险 **84.1%**（提升 **4.5%**）  
  - 系统性风险预警 **82.3%**（提升 **2.7%**）  
- **价值**：首次展示 **统一多模态 LLM** 能在同一模型内部捕获 **资产行为** 与 **宏观脆弱性** 的关联，具备 **可扩展、可迁移** 的金融决策引擎特性。  

### 5. Causal Manifold Fairness (CMF)  
- **核心假设**：敏感属性（如性别、种族）会 **扭曲数据流形的几何结构**，而不仅是简单的分布平移。  
- **方法**：在潜在空间中 **保持 Riemannian 度量张量与曲率不变**，通过对 **解码器的 Jacobian / Hessian** 加约束实现。  
- **实验**：在合成 SCM 数据上验证能够 **分离几何扭曲** 并保持任务性能；在真实数据上提供了 **几何公平‑效用权衡** 的度量。  

### 6. Spiking Graph Prompt Feature (SpikingGPF)  
- **动机**：传统 GPF 对全部节点特征维度进行 Prompt，冗余且对噪声敏感。  
- **技术**：借鉴 **脉冲神经元** 产生稀疏输出，学习 **稀疏 Prompt 向量**；并用 **稀疏表示理论** 将 Prompt 表达为 **Prompt atoms 的稀疏线性组合**。  
- **实验**：在多个图数据集（Cora、PubMed 等）上实现 **更轻量、抗噪** 的微调效果，证明稀疏化并不牺牲表现。  

### 7. Quantum‑Enhanced Neural Contextual Bandits (QNTK‑UCB)  
- **痛点**：在量子神经网络（QNN）上直接训练容易出现 **barren plateau**，且参数量级极大。  
- **关键想法**：冻结 QNN 随机初始化，利用 **Quantum Neural Tangent Kernel (QNTK)** 作为 **固定核函数** 进行 ridge regression，形成 **UCB** 探索策略。  
- **理论**：在时间视野 $T$ 与动作数 $K$ 下，所需样本复杂度从经典 **Ω((TK)^8)** 降至 **Ω((TK)^3)**。  
- **实验**：在 synthetic 非线性任务和量子 VQE 基准上，展示 **更高样本效率**，尤其在 **低数据** 环境下优势显著。  

### 8. RadioDiff‑Flux：面向 6G 的快速 Radio Map 生成  
- **难点**：扩散模型的迭代过程在 **实时** 场景（高速移动体）中导致不可接受的延迟。  
- **突破**：发现 **latent 中点在相似场景下高度一致**，提出两阶段框架：① 先对 **静态环境** 生成并缓存 **中点 latent**；② 只在第二阶段对 **动态因素**（如发射器位置）做细粒度调优。  
- **性能**：推理 **加速至 50×**，精度下降 < **0.15%**，实现了 **秒级** 的 Radio Map 更新。  

### 9. Scaling Laws of Machine Learning for Optimal Power Flow (OPF)  
- **研究空白**：此前对 ML‑OPF 的研究缺乏 **系统化的规模律**，导致部署时只能经验调参。  
- **贡献**：在 **数据规模 0.1K‑40K** 与 **模型 FLOPs** 两维上，统一给出 **幂律** 关系，覆盖 **预测误差 (MAE)**、**约束违例率** 与 **推理速度**。  
- **发现**：对 AC‑OPF，误差随 **数据量** 与 **计算资源** 均呈 **饱和式幂律**（指数 < 1），并给出了 **计算‑最优前沿** 的可视化。  

### 10. From Memorization to Creativity：LLM 生成新神经网络结构  
-
