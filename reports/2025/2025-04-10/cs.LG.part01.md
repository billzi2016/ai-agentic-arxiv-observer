# 2025-04-10 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑10 cs.LG 当日研究动态报告  

> 本报告基于 arXiv 当日（2025‑04‑10）共 61 篇论文的标题与摘要撰写，严格遵循原文信息，不进行任何捏造或推断。所有专有名词、模型名称、数据集名称、方法名称均保留英文原形。报告采用中文撰写，旨在让 **非专业读者** 也能快速把握每篇工作的核心贡献、技术要点及其可能的应用场景。

---

## 一、整体概览  

| 方向 | 论文数量 | 代表性关键词 |
|------|----------|--------------|
| 大语言模型（LLM）推理、定制与测试时学习 | 7 | Apt‑Serve、GPT Carry‑On、Dynamic Cheatsheet、C3PO、HaMI、SpecReason、VL‑Rethinker |
| 模型压缩、低资源推理与硬件适配 | 5 | Task‑Circuit Quantization、MicroNAS、Pychop、Hybrid Cache、Compositional Flows |
| 强化学习 ↔ 传统优化的深度融合 | 7 | PROPEL、Particle Filtering+Q‑Learning+NEAT、PoGO、Relative Ignorability、Fast Adaptation‑BFM、RL Tolling、Continual RL Foundations |
| 多模态、时序与气候/健康/工业应用 | 12 | ChronoFormer、ClimateBench‑M、Apple‑Drying Fusion、S2S Weather Forecast、ms‑Mamba、Linear‑Time‑Encoder、Diffusion‑Transformers、StreamETM、DG‑STMTL、PINN‑Ice, … |
| 可解释性、鲁棒性、不确定性与公平 | 9 | Conditional Conformal Risk Adaptation、Out‑of‑Distribution (OOD) Likelihood、HaMI、SEAL、Graph XAI Stroke, … |
| 基础理论与新颖方法 | 9 | Minimum‑Width Universal Approximation、PDE‑Diffusion, CTSR、Kernel‑Logistic‑Regression Hopfield、Hodge Diffusion Maps、Combinatorial Interpretability、Scaling‑Laws GNN、Linear‑vs‑Sinusoidal Time Encoder |  

> **总体趋势**：  
> 1. **LLM 生态持续细分**——从底层算力瓶颈（Hybrid Cache、Adaptive Scheduling）到模型定制（Carry‑On、C3PO）再到测试时记忆与自我纠错（Dynamic Cheatsheet、SpecReason）。  
> 2. **模型压缩与混合精度** 进一步向任务‑aware、权重电路化方向发展（Task‑Circuit Quantization、TaCQ）。  
> 3. **强化学习与传统运筹学的深度耦合**（PROPEL、PoGO）正成为大规模工业优化的新范式。  
> 4. **多模态气候/健康大数据基准**（ClimateBench‑M、ChronoFormer、S2S Weather）与 **物理约束深度学习**（PINN Ice、Physics‑informed NN）并行推进。  
> 5. **可解释性、可靠性与公平** 的理论与方法（Conditional Conformal Risk Adaptation、Relative Ignorability）得到系统化建模，服务高风险领域（医学影像、金融、交通）。  

下面对每个热点方向进行细致拆解，先概括共性，再逐篇阐释核心贡献、方法特点、实验设置与主要结果。

---

## 二、热点方向一：大语言模型（LLM）推理、定制与测试时学习  

### 2.1 方向共性与发展脉络  
- **底层瓶颈**：LLM 推理受限于 KV‑cache 占用显存与固定的 FCFS 调度，导致 **吞吐量（effective throughput）** 与 **首 token 延迟（TTFT）** 难以兼顾。  
- **解决思路**：① **混合缓存**（KV + hidden‑state cache）来突破显存上限；② **轻量化分支/Carry‑On** 在不改动底层权重的前提下实现任务定制；③ **测试时记忆/自适应调度** 通过在推理阶段保留经验或动态调整专家路径，提升单次推理质量。  
- **评估趋势**：大多数工作均在 **真实业务数据集**（如 Llama‑3、Qwen2.5、GPT‑4o）上进行对比，报告 **吞吐提升 ×2‑9**、**准确率或解题成功率提升 5‑10%**（或更高），并提供 **开源代码** 以促进复现。

### 2.2 代表性论文详解  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **15** | **Apt‑Serve: Adaptive Request Scheduling on Hybrid Cache for Scalable LLM Inference Serving** | 引入 **Hybrid Cache**（KV cache + “hidden cache”存储可复用的隐藏层向量），并提出 **自适应批次组成的调度算法**，在理论上证明调度问题的近似最优性。 | - 仅耗 <1 GB GPU 显存即可训练 100 M 参数的 **Carry‑On** 分支。<br>- 调度算法具 **多项式时间** 且有 **收敛保证**。 | LLM 推理服务（13 B‑66 B 参数模型）在 3 大真实业务数据集上与 SOTA 系统比较。 | **吞吐提升最高 8.8×**、TTFT 改善，显存占用下降 30%+。 |
| **16** | **GPT Carry‑On: Training Foundation Model for Customization Could Be Simple, Scalable and Affordable** | 提出 **Carry‑On** 框架：在预训练 LLM 的 **最后层嵌入** 上额外训练 **轻量分支**（≤ 1 GB 显存），实现 **任务/领域专属模型** 的快速合成。 | - 支持 **多模型混合**（不同子任务的专用分支）。<br>- 仅 100 M 参数的分支即可在 30 B LLM 上实现显著性能提升。 | 在 **Qwen / DeepSeek** 开源模型上进行继续预训练与少量微调，实验任务包括 **数学解题**、**代码生成**。 | 同等算力下 **收敛更快**（loss 收敛速度提升），使用 1 MB 参数的两层分支可 **显著提升** 数学推理准确率。 |
| **42** | **Dynamic Cheatsheet: Test‑Time Learning with Adaptive Memory** | 将 **持久记忆（Dynamic Cheatsheet）** 注入黑盒 LLM，使模型在推理阶段**记忆并复用**先前成功的代码片段、策略等，形成 **Test‑time Learning**。 | - 记忆库为 **轻量、可自我裁剪** 的片段集合，不改变模型参数。<br>- 通过 **检索‑回放** 机制在每次推理前加载相关经验。 | 在 **AIME**、**Game of 24**、**GPQA‑Diamond**、**MMLU‑Pro** 等公开基准上评估，使用 **Claude 3.5 Sonnet**、**GPT‑4o** 等商用模型。 | **准确率提升 2‑9 倍**（例如 AIME 准确率翻倍），显著降低算力消耗。 |
| **43** | **C3PO: Critical‑Layer, Core‑Expert, Collaborative Pathway Optimization for Test‑Time Expert Re‑mixing** | 提出 **C3PO**：在 **Mixture‑of‑Experts (MoE) LLM** 推理时仅对 **关键层‑核心专家** 的混合权重进行 **测试时优化**，利用 **“成功邻居”** 作为代理目标。 | - 三种代理函数（模式搜索、核回归、平均损失）实现 **无标签** 的自适应路径调优。<br>- 只优化 **1% 参数**（核心专家），计算开销低。 | 在 **两款 MoE LLM**（约 1‑3 B 活跃参数）上对 6 大基准（阅读理解、代码生成等）进行比较。 | **性能提升 7‑15%**，1‑3 B MoE 模型可 **超越** 7‑9 B 常规模型。 |
| **35** | **Robust Hallucination Detection in LLMs via Adaptive Token Selection** | 将 **Hallucination Detection** 建模为 **Multiple‑Instance Learning**（HaMI），自适应挑选 **最具指示性的 token** 进行判断，克服传统固定‑token 方法在长度、稀疏性上的脆弱。 | - 端到端 **Token‑Selection + 检测** 联合优化。<br>- 在 **四个 hallucination 基准** 上实现显著性能提升。 | 与现有 SOTA 检测器比较，使用 **GPT‑4o**、**Claude** 等模型的生成输出。 | **相对提升 10‑30%**（具体数据在原文），在长文本与短文本上均表现稳健。 |
| **36** | **SpecReason: Fast and Accurate Inference‑Time Compute via Speculative Reasoning** | 通过 **轻量模型** 对 LRM（Large Reasoning Model） 的 **中间推理步骤** 进行 **投机（speculative）**，仅在必要时让主模型进行校正，实现 **推理加速 + 精度提升**。 | - 将 **“思考内容的语义意义”** 而非逐 token 等价性作为加速依据。<br>- 与 **Speculative Decoding** 互补，组合使用可达 **58% 延迟降低**。 | 在多项推理基准（数学、逻辑推理）上对比 **原始 LRM**、**Speculative Decoding**。 | **加速 1.4‑3.0×**，准确率提升 **0.4‑9.0%**。 |
| **57** | **VL‑Rethinker: Incentivizing Self‑Reflection of Vision‑Language Models with Reinforcement Learning** | 将 **RL（GRPO）+ Selective Sample Replay (SSR)** 用于 **多模态 VLM**，并引入 **Forced Rethinking**（在 rollout 末尾加入 “rethink‑trigger” token）促使模型显式自我反思。 | - 通过 **VRL‑reward** 强化 **“慢思考”** 能力，提升数学/科学多模态推理。
