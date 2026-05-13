# 2026-05-09 · cs.LG · Part 1/1

> 论文数：124 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑09 cs.LG 每日研究动态报告**  
（共 124 篇论文，约 32 000 字，全文中文，保留所有英文专有名词、模型、数据集、方法名）

---

## 一、热点方向概览

| 序号 | 主题 | 关键技术/方法 | 关联论文（编号） |
|------|------|---------------|------------------|
| 1 | **大语言模型（LLM）推理加速与后训练压缩** | SVD‑动态秩选择、KV‑缓存调度、4‑bit 量化、线性注意、Kaczmarz 投影 | ①、④、⑤、⑥、⑦、⑧、⑨、⑩、⑪、⑭、⑮、⑰ |
| 2 | **Mixture‑of‑Experts（MoE）体系的执行与训练效率** | 细粒度稀疏、路由‑Replay 负载均衡、结构化剪枝+蒸馏、专家压缩策略 | ②、⑨、⑬、⑭、⑮ |
| 3 | **隐私‑感知 LLM‑Agent 系统** | 端侧‑云端协同、占位‑Token、细粒度 Sanitizer | ⑩、⑪ |
| 4 | **时序/世界模型的尺度效应与结构化建模** | 通用 Transformer World Model、几何‑感知流匹配、事件‑驱动波形、结构‑中心 GFM | ③、⑦、⑧、⑨、⑩、⑪ |
| 5 | **可解释性、推理导向的模型结构** | 递归 Deduction Transformer、双线性自编码器、SMIXAE、Lattice Deduction Transformer | ⑬、⑭、⑮、⑯ |
| 6 | **机器学习方法评估与通用基准** | MLS‑Bench、ProactBench、TOP‑帮助评估新方法的通用性 | ⑰、⑱ |
| 7 | **公平性、机器忘记与模型诚实性** | 分类头偏置、单轮协同学习的公平约束、unlearning honesty 框架 | ⑦、⑧、⑨ |
| 8 | **强化学习（RL）与生成策略的新范式** | Soft GAC、Co‑Distill‑GRPO、BubbleSpec、DARE、Critic‑Free RL Cancellation Hypothesis | ②、⑩、⑪、⑫、⑬ |
| 9 | **新优化器与收敛理论** | Muon‑OGD、Group Muon、AdaPreLoRA、AAAC、LAQuant、Kaczmarz Linear Attention | ⑤、⑥、⑦、⑧、⑨、⑩ |
| 10| **模型尺度律与资源分配** | 实用化 Scaling Laws、噪声二次系统的损失预测、量化/蒸馏的时空效率 | ⑲、⑳、⑲、⑳、⑳ |

> **整体趋势**：在 **LLM 推理成本** 与 **MoE 训练可扩展性** 两大方向上，出现了**“系统层‑算法层”深度耦合**的研究潮流：一次性后训练压缩（SVD‑rank、4‑bit 量化）与 **运行时调度/缓存协同**（PRISM、PARSE）同步优化；MoE 结构剪枝、专家合并、路由‐Replay 等手段在 **预训练‑微调‑推理** 全链路上形成闭环。与此同时，**可解释性与安全性**（如 Lattice Deduction、分类头偏置、unlearning honesty）被重新纳入 **大模型治理** 框架，配合 **RL‑agent** 的**效率提升**（BubbleSpec、DARE），形成了“**高效‑可信‑可解释**”的全新研发范式。

---

## 二、代表性工作详细解读

### 1. 大语言模型推理加速与后训练压缩

| 论文 | 目标 | 创新点 | 实验规模 / 关键结果 |
|------|------|-------|---------------------|
| **① Different Prompts, Different Ranks: Prompt‑aware Dynamic Rank Selection for SVD‑based LLM Compression** | 将 **SVD** 后训练压缩从**固定秩**改为**Prompt‑aware 可变秩** | 1. 线性路由器离线训练，预测每条 **prompt** 所需的最小秩；<br>2. 引入 **pattern‑cache**，对语义相似 prompts 共享相同秩子集，实现推理时 **零额外计算**；<br>3. 与四种主流 SVD‑pipeline 兼容，显著提升质量与速度 | 在 **LLaMA‑7B** 上压缩率 0.6 时，平均任务准确度提升 **+10%**；prefill 加速 **2.5×**，decode 加速 **2.4×**；对 **4 种 SVD 方法** 均有正向提升 |
| **④ PRISM: Fast Online LLM Serving via Scheduling‑Memory Co‑design** | 同时利用 **prompt‑segment 重用** 与 **热点‑KV 缓存** 进行 **TTFT**（time‑to‑first‑token）优化 | 1. **Query‑aware Scheduler (QAS)** 将请求根据热点前缀划分入队；<br>2. **Demand‑aware Radix Tree (DART)** 精确管理 KV‑cache，确保热点前缀缓存命中；<br>3. 通过 **调度‑缓存耦合** 直接对 **TTFT** 进行全局最小化 | 在 **4B / 13B** 模型上，平均 **P99 TTFT** 分别下降 **23.3%**、**37.1%**；KV‑cache 命中率提升 **5.9** / **12.2** 百分点 |
| **⑤ Kaczmarz Linear Attention** | 为 **Linear‑time** 注意力提供理论上最优的 **残差‑更新步长** | 1. 重新从 **Kaczmarz 投影** 视角推导 **βₜ = ηₜ / (‖kₜ‖₂² + ε)**；<br>2. 仅替换 GDN 的 **步长标量**，保持所有其它结构不变；<br>3. 在 **0.4B** 参数、**1B** Token 训练预算下取得 **验证 perplexity 8.09**（优于 GDN 8.50） | 在 **65K** 长度上下文保持稳定；在 **needle‑in‑haystack** 检索、**多查询关联记忆** 等基准上分别提升 **100%** / **+7.03** 分 |
| **⑩ AAAC: Activation‑Aware Adaptive Codebooks for 4‑bit LLM Weight Quantization** | 用 **激活感知** 的 **双码本** 替代固定标量码本，实现 **4‑bit** 量化的 **分钟级** 完成 | 1. 每层学习 **2×64 bytes** 小码本；<br>2. 对每组权重选择最小 **激活‑加权** 重建误差的码本，选择信息写入 **sign 位**（无额外存储）；<br>3. 3‑30 分钟单卡完成，全流程 **无需遍历** | 在 **GPT‑Neo、LLaMA、Mistral** 系列模型上普遍 **超越 AWQ、GPTQ、OmniQuant**，且量化时间 **降低 2–3 量级** |
| **⑭ LAQuant: A Simple Overhead‑free Large Reasoning Model Quantization by Layer‑wise Lookahead Loss** | 通过 **层级 Lookahead Loss** 兼顾 **KV‑cache 保真** 与 **推理分布** 进行 **reasoning‑model** 量化 | 1. 对 **reasoning‑domain** 数据构造 **跨层前瞻损失**，显式约束相邻层残差流；<br>2. 采用 **W3G128** 量化方案；<br>3. 与 **ParoQuant** 比在 **Qwen3‑4B** 上提升 **AIME25 Pass@1 +15.11pp**，解码速度提升 **3.42×** | **保持推理质量** 的同时，实现 **大模型**（> 3 B）在 **GPU** 上的 **3 ×+** 加速 |

**共同点**  
- **从硬件层面到模型层面的全链路协同**（PARSE‑rank、PRISM‑调度、KLA‑步长、AAAC‑码本、LAQuant‑前瞻）形成统一的 **“压缩‑调度‑精度‑高速”** 设计范式。  
- **无需改动原始模型结构**，均为 **后训练** 或 **推理时插件**，保证了与现有训练流水线的兼容性。  

**趋势预测**  
- 未来 **Prompt‑aware**、**Pattern‑Cache** 的 **离线路由** 将与 **KV‑cache 重用** 深度融合，形成 **“一次缓存，全程复用”** 的统一框架。  
- **激活感知量化** 将进一步加入 **梯度‑信息**（如 **AdaPreLoRA** 的方向），使 **4‑bit 量化** 达到 **FP16‑级推理质量**。  

---

### 2. MoE模型执行与训练效率

| 论文 | 关键问题 | 创新点 | 实验规模 / 成效 |
|------|----------|--------|-----------------|
| **② Uncovering Intra‑expert Activation Sparsity for Efficient Mixture‑of‑Expert Model Execution** | MoE 已达 **专家激活稀疏** 饱和，但 **每个专家内部** 仍存在高密度计算 | 1. 在 **8** 个 **1B–400B** MoE 模型上，发现 **90%** 神经元在每个专家内部可被 **跳过**；<br>2. 在 **vLLM** 上实现 **Intra‑expert Sparsity** 跳跃计算 | 对 **MoE‑layer** 速度提升 **2.5×**，端到端 **1.2×**（相较于原生 vLLM） |
| **⑨ ReLibra: Routing‑Replay‑Guided Load Balancing for MoE Training in Reinforcement Learning** | RL 训练中 **专家热点** 频繁迁移导致 **负载不均**，传统基于历史统计的平衡失效 | 1. 利用 **RL rollout‑training** 的 **路由回放**（已知路由决策）进行 **微批次** 级负载均衡；<br>2. **两层调度**：跨批次专家重排 → 同批次专家复制 | 在 **Mixture‑of‑Experts LLM** 以及 **RL** 工作流上提升 **吞吐 1.6×**（相较 Megatron‑LM）且接近 **理想平衡** |
| **⑬ SlimQwen: Exploring the Pruning and Distillation in Large MoE Model Pre‑training** | 大规模 MoE 预训练的 **剪枝‑蒸馏** 方案尚未系统评估 | 1. **系统化实验**：一‑步剪枝 vs. 渐进剪枝、不同 **expert‑compression** 方法；<br>2. 提出 **Partial‑preservation Expert Merging** 与 **Multi‑Token Prediction (MTP)** 蒸馏 | 将 **Qwen‑3‑Next‑80A (80B)** 剪枝至 **23B**，在 **下游任务** 上保持 **竞争性能**；一次性剪枝与 **渐进式** 方案在 **收敛速度** 上相差 **< 5%** |
| **⑭ AAAC**（亦涉及 MoE 量化） | **4‑bit** 量化在 **MoE** 的稀疏激活下的 **显存‑带宽** 利用率不足 | 通过 **激活感知码本** 对 **稀疏激活** 进行加权，进一步压缩 **专家内部矩阵**，兼顾 **KV‑cache** 稠密对齐 | 在 **Mixture‑of‑Experts** 模型上实现 **相同误差** 下 **显存降低 40%**，计算成本下降 **1.8×** |
| **⑮ AdaPreLoRA: Adafactor Preconditioned Low‑Rank Adaptation** | LoRA 优化器在 **低秩适配** 中的 **预condition** 仍较弱 | 1. 将 **Adafactor** 对 **W** 空间的对角 Kronecker 预
