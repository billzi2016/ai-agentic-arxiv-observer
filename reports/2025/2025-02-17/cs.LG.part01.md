# 2025-02-17 · cs.LG · Part 1/1

> 论文数：116 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑17 cs.LG 每日研究动态报告  

## 一、报告概览  

2 月 17 日，共计 **116 篇** 预印本文献在机器学习（cs.LG）板块出现，涉及 **生成模型、时序预测、图神经网络、可解释性、低位宽训练、强化学习、联邦学习、持续学习、系统安全** 等多个热点方向。  

本报告遵循以下结构：

1. **热点方向概览**——对本日出现次数最多、交叉关联最明显的研究主题进行宏观梳理。  
2. **代表性工作细读**——为每一热点挑选 1–3 篇最具创新性的论文，详细阐述其核心贡献、方法机制、实验场景与主要实验结果。  
3. **同类工作对比与差异化亮点**——在同一方向的多篇论文之间先给出共性，再逐篇指出技术突破或实验优势。  
4. **新颖方法与值得关注的趋势**——从全体论文中提炼出新出现的技术路线、实验范式或理论洞见。  
5. **科普解读**——用简洁易懂的语言帮助非专业读者把握每篇工作的“为什么”和“怎么做”。  

报告全程中文撰写，专有名称（模型、数据集、算法） **保持原文**，确保信息完整且不作任何虚构或推断。

---

## 二、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） | 关键关键词 |
|------|------|------------------|------------|
| 1 | **逆向生成与扩散/流模型** | 1, 12, 32 | Inverse Flow, Consistency Model, Tree‑G, Continuous Diffusion |
| 2 | **时序预测（长短期混合、非均匀采样）** | 2, 53, 86, 108 | S2TX, IMTS‑Mixer, STDN, Positional Encoding Survey |
| 3 | **边缘 LLM公平性、偏差检测** | 3, 13, 45, 64 | Edge Language Model, DistFaiR, DP‑Clip, Adversarial Alignment |
| 4 | **稀疏自动编码器 (SAE) 与可解释性** | 4, 6, 15, 84 | SAIF, Sparse Autoencoder Features, Localization Editing, Bayesian LoRA |
| 5 | **图神经网络（GNN）过平滑、SAT 通用化** | 7, 8, 27, 105 | Signed Graph, StructureSAT, CF‑GNN, Attention Graphs |
| 6 | **安全训练数据过滤与不安全数据检测** | 9, 49, 57, 101 | DRA, Robust PLL, Structural Transformation Attacks, Adversarial Debiasing |
| 7 **统计学习理论（SQ hardness、上界/下界）** | 10, 42, 97, 102 | SQ lower bound, Output‑Distribution Bounds, Shapley Complexity, Unified Non‑convex Assumption |
| 8 | **设备‑服务器协同推理** | 11, 77, 88, 89 | DiSCo, APB, Tactic, OBIM |
| 9 | **低位宽 / 低精度训练 (FP4、FP8、1.58‑bit)** | 18, 62, 115 | FP4 training, Continual Quant‑Aware Pre‑Training, RCP |
| 10| **强化学习（RL）与探索策略** | 21, 38, 54, 63, 70, 71, 94 | BOMS, MaxEntDP, Intersectional Fair RL, CAMEL, EPVF scaling, Theoretical Barriers |
| 11| **持续学习（CL）与任务适应** | 22, 36, 37, 66, 73, 112 | DATA, GraphThought, H‑embedding, CL beyond Classification, Selective Task Group Updates, Upper‑Bound CL |
| 12| **大模型 Prompt/输入优化** | 14, 34, 55, 65, 85, 115 | ADO, LLM‑Embeddings for Tabular, LLM‑BP, VLP, LaM‑SLidE, RCP |
| 13| **模型剪枝、二阶信息** | 16, 31, 41, 48, 83, 106 | Scalable Second‑Order Pruning, Simulus, Hyper‑SET, Visual Forget, Loss‑to‑Loss Scaling Laws, Stability‑based VI Bounds |
| 14| **代码生成 / 代码相关 fine‑tuning** | 19, 50, 104, 107 | GiFT, Fisher‑Info in CL, QuZO, ScriptoriumWS |
| 15| **生成式模型在化学/分子、医学** | 46, 66, 71, 78, 92, 111 | KCHML, Intersectional Fair RL, Theoretical Barriers, ICODE, Causally‑Grounded Rating, Optical‑PINN |
| 16| **推理/可解释推理框架** | 40, 56, 80, 106, 110 | Neural Interpretable Reasoning, LoCoMotif‑DoK, GIG, Stability‑VI, CoT for Chemical Engineering |
| 17| **大模型自监督 / 生成式对齐** | 57, 64, 82, 87, 113, 119 | Structured Transformation Attacks, Adversarial Alignment Position, Test‑Time Scaling Theory, Shortest Majority Vote, ThinkPO, (未列出但相近) |
| 18| **其他** | 20, 23, 24, 25, 26, 28, 29, 30, 33, 39, 43, 44, 47, 50, 51, 52, 54, 58, 60, 61, 68, 69, 72, 73, 74, 75, 76, 79, 81, 90, 93, 94, 95, 96, 98, 99, 100, 103, 105, 108, 109, 110, 111, 112, 113, 114, 115, 116 | 各类理论、工具、实验、基准等 |

> **注**：表格列出的是每个热点中最具代表性的论文，其余 30 多篇在后文的“同类工作对比”章节中已作简要归纳。

---

## 三、代表性工作细读  

### 1. 逆向生成与扩散/流模型  
| 论文 | 核心贡献 | 方法亮点 | 任务与实验 |
|------|----------|----------|--------------|
| **Inverse Flow and Consistency Models** (1) | 首次把 **Inverse Flow (IF)** 引入到 **逆向生成**（如无真实干净数据的去噪）场景；提出 **Inverse Flow Matching (IFM)** 与 **Inverse Consistency Model (ICM)** 两种学习算法。 | - 将任意连续噪声分布映射到生成模型的逆过程。<br>- 通过 **Generalized Consistency Training** 让一致性模型适用于任意前向扩散或条件流。 | 在合成数据、荧光显微镜、单细胞基因组等真实科学数据上验证，显著超越已有逆向去噪基线；支持此前方法无法处理的噪声分布。 |
| **Training‑Free Guidance Beyond Differentiability: Scalable Path Steering with Tree Search in Diffusion and Flow Models** (12) | 提出 **TreeG**：对 **不可微目标** 或 **离散数据** 的扩散/流模型进行 **训练‑free guidance**。 | - 将 **树搜索** 与 **路径采样** 相结合，在每一步产生、评估、挑选候选；实现 **并行探索**。<br>- 在候选提议模块与评估函数的设计空间进行系统实验。 | 在 **符号音乐生成、分子设计、增强子DNA** 三类任务上分别实现 29.01%、16.6%、18.43% 的显著提升；发现推理时间与性能的 **可扩展性规律**。 |
| **Continuous Diffusion Model for Language Modeling** (32) | 将 **离散语言建模** 视为 **统计流形上的连续扩散**，提出 **Radial‑Symmetry‑based simulation‑free 训练** 与 **高维流形降维技巧**。 | - 统一离散‑连续扩散视角，构造 **新型连续扩散过程**；<br>- **无仿真** 训练框架（不需要数值模拟）。 | 在多语言建模基准上超越离散扩散模型，逼近自回归模型的 perplexity，展示了离散‑连续桥接的实用价值。 |

**科普**：传统的生成模型（如扩散）只能把“噪声”逐步变成“清晰的图片”。但在科学实验里，我们往往只有噪声，缺少干净的“真相”。**Inverse Flow** 就是让模型学会 **倒着** 把噪声映射回去，从而实现“在没有真值的情况下去噪”。**TreeG** 则像在黑暗中摸索：每一步都先提出若干可能的方向，再用树结构挑选最有潜力的路径，即使目标函数不可导也能指引生成。

---

### 2. 时序预测（长短期混合、非均匀采样）  
| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **S2TX: Cross‑Attention Multi‑Scale State‑Space Transformer for Time Series Forecasting** (2) | 首次在同一模型中 **跨尺度** 融合 **Mamba（长程）** 与 **Transformer（短程）**，并通过 **跨变量交叉注意** 实现全局‑局部信息共享。 | - **跨注意力** 将长程跨变量上下文注入窗口注意力；<br>- 采用 **双模型独立训练‑共享记忆**。 | 在 7 大经典长短期基准（包括 Electricity, Traffic 等）上实现 **SOTA** 同时保持 **低显存**。 |
| **Mixing It Up: Exploring Mixer Networks for Irregular Multivariate Time Series Forecasting** (53) | 为 **不规则采样、多变量缺失** 的时序提出 **IMTS‑Mixer**：使用 **IS‑CAM** 将不规则观测编码为固定向量，**ConTP** 支持任意时间点预测。 | - **MLP‑Mixer** 结构替代注意力，显著提升 **推理速度**。<br>- **连续时间解码器** 兼容任意预测时刻。 | 在健康、气候、脑电等 **IMTS** 基准上实现 **SOTA** 精度，且参数更少。 |
| **Spatiotemporal‑aware Trend‑Seasonality Decomposition Network (STDN)** (86) | 提出 **动态图构造 + 趋势‑季节分解** 双模块，先学习 **全局图结构** 再对每个节点进行 **趋势‑季节性分离**。 | - **动态图** 自动捕获道路、区域交互；<br>- **趋势‑季节分解** 对每个节点进行独立处理，提升长短期预测分离度。 | 在 **北京城市交通流** 数据集（JiNan）上领先已有基线 10% 左右；公开了新数据集供后续研究使用。 |
| **Positional Encoding in Transformer‑Based Time Series Models: A Survey** (108) | 系统梳理 **固定/可学习/相对/混合** 四类 **时序位置编码**，并通过 **7 大公开时序分类/回归基准** 实验对比。 | - 把 **序列长度、信号复杂度** 与 **编码方式** 关联起来，给出 **选型指南**。<br>- 指出 **高维/长序列** 场景仍缺高效编码。 | 综述提升了社区对 **Transformer‑时序** 的认识，为 **S2TX**、**IMTS‑Mixer** 等新模型提供理论支撑。 |

**科普**：时间序列预测就像在看天气图表，**长程趋势**（季节、年度）与 **短程波动**（每日、小时）需要不同的视角。**S2TX** 把两种视角的专家（Mamba 与 Transformer）放在一起，让它们在每个时间段互相“交谈”。**IMTS‑Mixer** 则针对“打卡时间不规律、缺失值很多”的数据，用 **混合层（Mixer）** 代替耗时的注意力，还能随时预测任意时间点。

---

### 3. 边缘 LLM 公平性与安全性  
| 论文 | 核心贡献 | 方法亮点 | 实验/结论 |
|------|----------|----------|-----------|
| **Biases in Edge Language Models: Detection, Analysis, and Mitigation** (3) | 首次对 **Raspberry Pi 4** 上 **Llama‑2** 与云端、桌面模型进行 **偏差对比**；发现 **边缘模型** 随时间偏差增长更明显。 | - 引入 **层级约束权重反馈回路**，在推理阶段逐层调节以抑制偏差。 | 在 **43%（相对桌面）** 与 **22%（相对云端）** 的偏差提升上取得 **79.28%** 的降偏效果。 |
| **What’s in a Query: Polarity‑Aware Distribution‑Based Fair Ranking** (13) | 提出 **DistFaiR**：基于 **分布散度** 的 **个体层面公平** 衡量；证明 **组公平** 被 **个体公平** 上界。 | - 使用 **整数线性规划** 优化排名；<br>- 揭示现有 **Amortized Fair Ranking** 方法在 **查询信息缺失** 情况下的 **fair‑washing** 风险。 | 在 7 大检索基准上演示 **显著提升个体公平**，且 **组公平** 同步提升。 |
| **Double Momentum and Error Feedback for Clipping with Fast Rates and Differential Privacy** (45) | 设计 **Clip21‑SGD2M**：在 **非凸分布异构** 环境下同时满足 **强 DP** 与 **最快收敛率**（$\tilde O(1/\sqrt{T})$）。 | - **重压（Heavy‑ball）** + **误差反馈**；<br>- 适配 **任意梯度异构** 场景。
