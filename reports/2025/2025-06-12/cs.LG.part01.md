# 2025-06-12 · cs.LG · Part 1/1

> 论文数：75 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑12 cs.LG 研究动态报告  
**共 75 篇论文**（分为 8 大主题，按出现频次与创新度排序）。  
所有阐述严格依据摘要，未出现的内容不予推断。专有名词、模型、数据集名称均保留原文英文。

---

## 1. 主题概览（热点方向）

| 大主题 | 涉及篇数 | 关键技术/模型 | 主要应用场景 |
|--------|----------|--------------|--------------|
| **元学习、少样本学习与多标注者** | 5 (1,5,12,13,15) | Meta‑learning, EM‑backprop, Transfer‑eluder dimension, PAJAMA | 众包标注、Sockpuppet 检测、LLM 属性推断、模型评估程序化 |
| **大模型安全、公平与可解释性** | 12 (13,31,32,33,39,48,51,55,56,58,69,70) | Causal representation learning, SPLINCE, Activation probes, PAJAMA, GUARD, Transfer‑eluder dimension, Diffusion‑based safety | 偏见消除、攻击防御、属性泄露、评估可靠性 |
| **多模态/图‑神经网络 + 大语言模型** | 6 (3,71,73,74,21,57) | Graph‑MLLM benchmark, MNN‑LLM, EAGLE, Vision‑Transformer for climate, Equivariant Neural Diffusion, Neural Operators → Function‑space | 社交网络、医疗影像、气候下采样、分子生成 |
| **学习型优化器、梯度/采样方法** | 7 (6,20,45,46,47,58,65) | PyLO (learned optimizers), MNN‑LLM, NoLoCo, CausalFM, Prefix‑Scannable Models, rKL‑LD loss, Constrained Diffusion | 预训练大模型、边缘推理、因果推断、序列加速 |
| **强化学习、在线/离线 Bandits 与多任务** | 5 (4,28,47,75,72) | Col‑UCB, WSEP/PWSEP, Prefix‑Scannable Models, Hierarchical Adversarial RL, Elevator Group Control | 组间协作、技能学习、序列模型、建筑电梯调度 |
| **时序/不规则多模态数据 & 预测** | 5 (7,17,29,59,64) | Spatio‑temporal GNN, IMM‑TSF, Time‑R1, PromptTSS, TSFMs | AQI 细粒度预测、工业/医疗时序、时间序列推理 |
| **物理/工程系统建模（神经算子、系统辨识）** | 6 (10,19,57,67,69,70) | History‑Aware Neural Operator (HANO), Kolmogorov‑Arnold Networks (KAN), Neural Operators ⇒ Function Spaces, Attention‑based Spatio‑Temporal Neural Operator (ASNO) | 材料本构、电子电路、科研 PDE、动力系统、梯度流泛化 |
| **其他领域创新** | 7 (2,8,21,30,38,44,54) | SDP verification interior‑point, LLF & HELiX, END, Hessian geometry, LSR Energy, Duo, ReGuidance | 神经网络形式化验证、语言反馈学习、分子生成、潜在空间几何、生成式对抗、逆问题采样 |

> **趋势解读**  
> 1. **元学习与少样本**成为跨任务噪声标注、欺诈检测和 LLM 属性推断的统一框架；EM‑可微分求解与转移‑eluder 维度提供了理论与算法的双重保障。  
> 2. **安全公平**方向出现“程序化评估”(PAJAMA) 与“内部概念编辑”(SPLINCE、GUARD) 等**可解释、低成本**的防御手段，显示业界正从“后置审计”向“前置干预”转变。  
> 3. **大模型部署**正被硬件感知库（PyLO、MNN‑LLM、NoLoCo）与轻量化通信方案（NoLoCo、FedNano）所驱动，目标是把 10B‑级模型搬到移动/边缘。  
> 4. **多模态图学习**通过统一 benchmark（Graph‑MLLM）以及新型跨模态算子（MNN‑LLM、EAGLE）实现了**结构信息+视觉/文本**的协同提升。  
> 5. **科学机器学习**的进展体现在**神经算子**从离散网络向**函数空间**迁移（Principled approaches for operator learning），并在材料科学、电子电路、气候预测等实际任务中取得显著效果。  

---

## 2. 代表性工作与详细拆解

下面按照上述主题，对每篇论文的核心贡献、方法特点、实验设置与关键结果进行逐条说明。为避免重复，先在同一方向中列出**共性要点**，随后标注每篇的**独特亮点**。

### 2.1 元学习、少样本学习与多标注者

| # | 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|---|------|----------|----------|-----------|
| 1 | **Meta-learning Representations for Learning from Multiple Annotators** | 首次将 **元学习** 与 **EM‑backprop** 结合，用于 *多标注者噪声* 的小样本学习。 | - 将每个任务的样本映射到潜在空间（神经网络）<br>- 在潜在空间上构建概率模型，估计任务特定分类器与标注者能力<br>- EM 步骤闭式可微，直接反向传播用于元学习 | 在真实众包数据与合成噪声数据上显著提升分类准确率 |
| 5 | **Detecting Sockpuppetry on Wikipedia Using Meta-Learning** | 将元学习用于 *Sockpuppet* 检测，侧重 **作者行为适配**。 | - 多任务元学习框架，快速适应新 Sockpuppet 群体风格<br>- 通过少量文本数据实现高精度 | 发布了新的 Sockpuppet 数据集；实验表明在数据稀缺情形下精度显著高于传统预训练模型 |
| 12 | **Can We Infer Confidential Properties of Training Data from LLMs?** | 引入 **PropInfer** 基准，评估 LLM 对 **训练数据属性** 的泄露风险。 | - 两种攻击：Prompt‑based generation + Shadow‑model (词频) <br>- 在 ChatDoctor QA/Chat‑completion 场景下验证 | 多种公开 LLM 在属性推断攻击中均表现出可观成功率，证明属性泄露是实际威胁 |
| 13 | **Discovering Hierarchical Latent Capabilities of Language Models via Causal Representation Learning** | 用 **线性因果图** 捕捉 LLM 的 **潜在能力层级**（问题求解 → 指令遵循 → 数学推理）。 | - 将 benchmark 表现视为线性变换<br>- 控制基模型作为共同混淆因子<br>- 通过 1500+ 模型/6 个基准得出 3‑节点因果结构 | 解释性分析揭示“通用问题求解”→“指令遵循”→“数学推理”的因果方向 |
| 15 | **Time To Impeach LLM-as-a-Judge: Programs are the Future of Evaluation** | 提出 **PAJAMA**：让 LLM 生成 **可执行审判程序** 替代直接打分。 | - LLM 自动合成代码评判器<br>- 本地运行成本降低数三个数量级<br>- 通过程序提取解释、降低偏见 (提升一致性 15.83%，降低偏差 23.7%) | 在 RewardBench、CHAT‑HARD、JudgeLM 上均超过基线模型，且成本更低 |
| 31 | **Data Shifts Hurt CoT: A Theoretical Study** | 第一次对 **Chain‑of‑Thought (CoT)** 在 **分布漂移 + 数据投毒** 场景下的理论退化进行严谨分析。 | - 通过 $k$‑parity 任务构造分布/投毒两类 shift<br>- 证明 CoT 在某些 shift 下表现更差<br>- 给出机制解释 | 实验验证了 CoT 在有噪声、分布不同的情况下比直接预测更差 |
| 56 | **Predictable Scale: Part II, Farseer** | 重新审视 **LLM 规模律**，提出 **Farseer** 能在 **小规模实验** 上更准确地预测大模型表现。 | - 直接建模损失曲面 $L(N,D)$（模型大小 $N$、数据量 $D$）<br>- 大规模实验 1000 模型、≈3M H100 GPU‑小时<br>- 对比 Chinchilla，外推误差下降 433% | 开源 1000+ 模型、日志、代码，提升研究者对训练预算的可预测性 |

**共性要点**  
- **少样本适配**：1、5、12 通过 **跨任务元学习** 或 **少量 prompts** 实现快速适应。  
- **安全/隐私评估**：13、31、56 为 **LLM 能力/安全** 提供量化框架。  
- **评估创新**：15 用“程序化评估”取代传统 LLM‑as‑judge，兼顾可解释性与成本。  

**差异亮点**  
- 1 引入 **EM 可微**，实现 **注释者能力估计**；  
- 5 将元学习聚焦 **作者行为**，并贡献新数据集；  
- 12 首创 **属性推断基准**，展示属性泄露风险；  
- 13 通过 **因果结构** 抽象出能力层次；  
- 15 引入 **代码生成评判器**，实现 **低成本高可信度** 评估；  
- 31 给出 **CoT 对数据漂移的理论负面**，警示实践者；  
- 56 通过 **大规模实验** 验证 **规模律** 的前提。

---

### 2.2 神经网络可信性验证（形式化方法）

| # | 论文 | 核心贡献 | 方法要点 | 实验 |
|---|------|----------|----------|------|
| 2 | **Interior-Point Vanishing Problem in Semidefinite Relaxations for Neural Network Verification** | 揭示 **SDP 放大** 在深层 ReLU 网络中会出现 **strict feasibility 丢失**（interior‑point vanishing），并提出 **五套提升 feasible 条件** 方法。 | - 理论证明深度增长导致 interior‑point 逐渐消失<br>- 实验表明 88% 原本不可解的问题被新方法解决（占总量 41%）<br>- 重新审视 ReLU 的上下界约束，指出其 **有害** | 在真实网络基准（包括 ACAS‑Xu、MNIST）上显著提升可解率 |
| 44 | **The Diffusion Duality** | 将 **离散 uniform‑state diffusion** 与 **高斯 diffusion** 关联，提出 **Duo** 通过 **curriculum learning** 与 **Discrete Consistency Distillation** 加速离散扩散模型。 | - 通过 Gaussian 过程设计 curriculum，减半训练方差<br>- 采用一致性蒸馏实现 **两位数** 采样加速 | 在 7/7 文本基准上零样本困惑度超过自回归模型，采样速度提升 100x |
| 58 | **Rethinking Losses for Diffusion Bridge Samplers** | 对 **Diffusion Bridge** (learned forward coeff.) 的 **损失函数** 进行重新审视，证明 **Log‑Variance (LV)** 并非真正的优化目标，提出 **rKL‑LD**（reverse KL + log‑derivative）更稳、无需大量调参。 | - 通过理论证明 LV 与 rKL‑LD 在非‑learnable forward 时等价，但在 bridge 中不等价<br>- 实验显示 rKL‑LD 在桥采样上表现更好且更稳定 | 在高维逆问题（图像上采样、去噪）上显著提升 PSNR 与 FID |
| 65 | **Constrained Diffusion Models for Synthesizing Representative Power Flow Datasets** | 将 **物理约束**（AC Power Flow）注入 **Diffusion** 采样，以生成 **符合电力系统可行性** 的合成数据。 | - 在采样阶段使用 **梯度指导** 基于电力约束<br>- 采用 **快速解耦** 方案加速训练/采样 | 在 IEEE 30‑、118‑节点系统上，生成数据的可行率与统计相似度均优于普通 Diffusion |
| 54 | **ReGuidance: A Simple Diffusion Wrapper for Boosting Sample Quality on Hard Inverse Problems** | 为 **逆问题（如大尺度 in‑painting、超分）** 提供 **后处理 wrapper**：先逆向 ODE 生成潜在，再用 DPS 细化。 | - 逆向概率流 ODE 产生潜在向量<br>- 将潜在用于 DPS 初始化<br>- 在多模态数据上实现 **奖励+数据一致性双提升** | 在大盒子填充、8×超分上，SSIM、PSNR 明显高于原始 DPS，且提供首次理论保证（奖励提升+接近数据流形） |

**共性要点**  
- **理论‑实验双重驱动**：2、58、44、54 均先给出 **数学分析** 再通过大规模基准验证。  
- **约束融入**：2 通过重新审视 ReLU 边界，65/54 通过 **梯度约束** 保证物理可行性。  

**差异亮点**  
- 2 专注 **SDP 可行性**，提供 **五种实用改进**；  
- 44 将 **Gaussian‑Diffusion 知识** 迁移到离散模型，实现 **两位数采样加速**；  
- 58 纠正了 **Diffusion Bridge** 的传统误用，提供 **更稳的损失**；  
- 65 首次在电力系统数据集上使用 **物理约束 Diffusion**；  
- 54 提出 **ReGuidance** 这一 **逆向 ODE + DPS** 组合，为硬逆问题提供 **理论保底**。

---

### 2.3 多模态图学习与大型语言模型

| # | 论文 | 核心贡献 | 方法要点 | 实验/基准 |
|---|------|----------|----------|----------|
| 3 | **Graph‑MLLM: Harnessing Multimodal Large Language Models for Multimodal Graph Learning** | 建立 **Graph‑MLLM** benchmark，统一评估 **Encoder / Aligner / Predictor** 三类 MLLM‑图学习范式。 | - 6 大真实 MMG 数据集（社交、医疗、推荐）<br>- 系统性对比三类方法<br>- 实证发现：<br> ① 融合视觉+文本比仅文本更好；<br> ② 使用 CLIP 作为 Encoder 足够；<br> ③ 将视觉转为文本可进一步提升
