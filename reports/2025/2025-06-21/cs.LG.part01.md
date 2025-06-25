# 2025-06-21 · cs.LG · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑21 cs.LG 当日研究动态报告  

**数据来源**：arXiv cs.LG 第 1 页（共 36 篇）  
**撰写原则**  
- 只依据摘要内容，杜绝推断与捏造。  
- 所有模型、数据集、方法名称均保持原英文，避免译名歧义。  
- 报告结构完整，面向非专业读者解释技术要点。  

---

## 一、全局热点概览  

| 序号 | 主题方向 | 涉及篇数 | 核心关键词 |
|------|----------|----------|------------|
| 1 | **大模型选路、对齐与安全** | 5 | LLM selection、RLHF‑类对齐、LoRA 安全、AllReduce 量化、跨模型调度 |
| 2 | **图神经网络（GNN）深度、效率与安全** | 4 | over‑smoothing、模型提取、低延迟推荐、超图因果解释 |
| 3 | **物理驱动的神经算子与仿真** | 4 | PINN、Neural‑Operator、Physics‑informed、Foundation‑Model（PhysiX） |
| 4 | **可解释性、可信度与医学/工业应用** | 5 | SHAP、可信风险预测、Spherical‑Hypergraph、缺失视图、结构因果 |
| 5 | **强化学习与残差学习** | 2 | Residual RL、Uncertainty‑aware、强化学习样本效率 |
| 6 | **低精度、分布式与硬件友好训练** | 3 | Log‑Normal Multiplicative Dynamics、EQuARX AllReduce、低位量化 |
| 7 | **多分布/持续学习、理论进展** | 3 | Active Multi‑distribution Learning、Evolving‑Domain Generalization、Continual Learning PaPI |
| 8 | **跨模态提示与元学习** | 3 | Time‑Prompt、Mixture‑of‑Task‑Experts、Diffusion Parameter‑Generation |
| 9 | **边缘 AI 与 TinyML/TinyDL** | 1 | TinyML→TinyDL Survey |
| 10| **系统安全与鲁棒性** | 2 | 动态深度学习系统效率攻击、模型提取伦理与成本 |

> **趋势要点**  
- **LLM 生态日益多元**：从“如何在推理时选模型”（[11]）到“无需改权重的对齐”（[28]），再到“量化 AllReduce 加速分布式训练”（[7]），显示出 **推理层面** 的优化成为主流。  
- **图网络突破深度瓶颈**：通过 **Layer‑wise Gradual Training**（[4]）和 **因果超图解释**（[27]）让 30‑层‑以上 GCN 可用，且安全风险被正式量化（[15]）。  
- **物理驱动 AI 向通用模型迈进**：从专用 **PINN**（[5]）到 **4.5B 参数的PhysiX**（[20]），再到 **混合专家‑物理模型**（[17]），表明 **大规模物理模拟** 正在借助 foundation‑model 思路突破数据稀缺瓶颈。  
- **可解释性与可信 AI 成为实际落地的前置条件**：多篇工作把 **解释方法（SHAP、超图因果）** 与 **医学文献/行业标准** 串联，验证解释的真实有效性（[8]、[13]、[29]），并提供 **安全对齐的剪枝方案**（[34]）。  
- **低精度训练与硬件协同**：**Log‑Normal Multiplicative Dynamics**（[19]）和 **EQuARX**（[7]）展示了在 **TPU、GPU** 之上实现 **1.8–2× 加速** 的可行路径。  
- **理论层面的深化**：主动学习在 **多分布** 场景下的 **标签复杂度下界**（[6]）以及 **因果表征在时变域的最优性**（[16]）为后续算法提供了更坚实的数学底座。  

---

## 二、代表性工作详解  

### 1. 大模型选路、对齐与安全  

| 编号 | 工作标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|-----------|
| **[11]** | *Online Multi‑LLM Selection via Contextual Bandits under Unstructured Context Evolution* | 首个在 **无结构提示演化** 的在线环境下，用 **Contextual Bandit**（LinUCB）实现 LLM 动态调度。 | 1）定义 **myopic regret**，2）加入 **预算感知** 与 **位置感知**（早期满意度）两种扩展。 | 在多种 LLM 路由基准上实现 **更高准确率且成本更低**，无需离线微调。 |
| **[28]** | *Aligning Frozen LLMs by Reinforcement Learning: An Iterative Reweight‑then‑Optimize Approach* | 在 **保持模型权重不变** 的前提下，用 **RL** 框架对输出进行迭代校正，提升安全与偏好对齐。 | 1）每轮 **采样‑重采样‑训练轻量价值函数**；2）测试时通过 **搜索驱动的价值引导** 完成解码。 | 在公开对齐任务上 **显著降低有害输出**，且推理开销低于传统 RLHF。 |
| **[7]** | *EQuARX: Efficient Quantized AllReduce in XLA for Distributed Machine Learning Acceleration* | 在 **TPU XLA 编译器** 中实现 **块状 int8 量化 AllReduce**，解决跨设备求和的数值不稳定。 | 1）动态块划分，2）深度流水线计算‑通信重叠。 | 对 **Gemma‑3‑27B** 预填阶段提速 **1.25×**（12B: 1.1×），整体 AllReduce 速率 **1.8×** 于 BF16 基线。 |
| **[34]** | *Safe Pruning LoRA: Robust Distance‑Guided Pruning for Safety Alignment in Adaptation of LLMs* | 提出 **SPLoRA**：在 LoRA 微调后 **剪枝** 破坏安全对齐的层，使用 **Empirical‑DIEM** 量化安全偏移。 | 1）维度‑不敏感相似度度量；2）保留或提升 **utility** 同时显著降低 **harmful** 输出。 | 在混合恶意/良性微调数据上，安全指标提升 **>30%**，推理开销进一步下降。 |
| **[10]** | *Time‑Prompt: Integrated Heterogeneous Prompts for Unlocking LLMs in Time Series Forecasting* | 将 **软提示 + 硬文本化提示** 与 **跨模态语义对齐** 注入 LLM，实现 **长时段时间序列预测**。 | 1）统一 Prompt 框架；2）语义空间嵌入 + 跨模态对齐；3）低碳目标（计算碳排放监测）。 | 在 **6** 大公开数据集与 **3** 碳排放数据集上取得 **SOTA**，兼顾预测精度与能耗。 |

> **非专业解读**：这些工作围绕 **“怎样在不牺牲安全、效率或成本的前提下，让大语言模型更聪明、更快、更可靠”** 展开。  
- **选路**（[11]）像是智能客服系统里，实时挑选最合适的“助理”。  
- **对齐**（[28]、[34]）是在不动原模型的情况下，用“外部教练”让模型说得更安全。  
- **量化 AllReduce**（[7]）则是把模型的“内部交流”压缩到更小的数字，显著提升训练速度。  

---

### 2. 图神经网络（GNN）深度、效率与安全  

| 编号 | 工作标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|-----------|
| **[4]** | *Towards a deeper GCN: Alleviate over‑smoothing with iterative training and fine‑tuning* | 揭示 **可训练线性变换** 是深层 GCN 过平滑的主要根源，提出 **Layer‑wise Gradual Training (LGT)** 使 **32‑层 GCN** 保持性能。 | 1）逐层预训练；2）低秩适配；3）恒等初始化。 | 在常用图基准上实现 **SOTA**，并可与 **PairNorm / ContraNorm** 组合提升更深层网络。 |
| **[15]** | *CEGA: A Cost‑Effective Approach for Graph‑Based Model Extraction and Acquisition* | 评估 GNN 在 **模型提取攻击**（MEAs）下的脆弱性，并提出 **节点查询策略** 在 **查询受限** 场景下高效重建模型。 | 1）迭代学习节点重要性；2）使用历史反馈优化查询。 | 在多个基准图数据集上 **准确率、忠实度、F1** 均优于已有方法，展示 **攻击与低成本数据标注** 双重价值。 |
| **[27]** | *Actionable Interpretability via Causal Hypergraphs: Unravelling Batch Size Effects in Deep Learning* | 用 **深结构因果模型（DSCM）** 与 **超图** 捕捉 **batch size → 梯度噪声 → 最小点锐度 → 泛化** 的高阶因果链。 | 1）超图表示高阶交互；2）do‑calculus 量化直接/中介效应。 | 在引用网络、医学文本、 电商评论三类任务上证明 **小 batch** 能通过 **更噪声的梯度** 产生 **更平坦的最小点**。 |
| **[31]** | *Pathway‑based Progressive Inference (PaPI) for Energy‑Efficient Continual Learning* | 把 **路径选择** 引入 **持续学习**，实现 **\(\mathcal{O}(K)\)** 稳定‑可塑性提升并显著降低能耗。 | 1）能量约束的优化公式；2）Fisher 信息矩阵界定遗忘率。 | 在多任务持续学习基准上相较 **EWC / GEM** 兼具 **更低忘记率** 与 **更低功耗**。 |

> **非专业解读**：  
- **深层 GCN**（[4]）像是把图卷积层堆叠得很高，但要防止“信息被压得太平”。  
- **模型提取**（[15]）把“黑盒模型”当成“黑盒宝库”，通过精挑细选的查询把它复制出来，既是攻击也是**低标注成本**的正向工具。  
- **因果超图**（[27]）把“批大小”对学习结果的影响用因果图解释，让我们能**有依据地调参**。  
- **PaPI** 则是让模型在学习新任务时只激活必要的路径，像是灯光控制系统只点亮需要的灯泡，以实现 **低能耗**。

---

### 3. 物理驱动的神经算子与仿真  

| 编号 | 工作标题 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|----------|-----------|
| **[5]** | *LFR‑PINO: A Layered Fourier Reduced Physics‑Informed Neural Operator for Parametric PDEs* | 引入 **层化超网络** + **频域降维** 两大创新，使 **PINN** 在 **参数空间映射** 上更具表达力且显著降低内存。 | 1）每层专属参数生成；2）频域压缩保留关键谱特征。 | 四类 PDE 实验中 **误差降低 22.8%–68.7%**，内存占用 **下降 28.6%–69.3%**。 |
| **[20]** | *PhysiX: A Foundation Model for Physics Simulations* | 首个 **4.5 B 参数** 的物理仿真 foundation model，使用 **离散化 tokenizer** 将多尺度物理过程映射为离散序列，并配备 **refinement module** 缓解离散误差。 | 1）自回归离散 token 预测；2）跨任务多尺度联合训练。 | 在 **The Well** 基准上超越所有任务专属模型，证明 **自然视频知识可迁移** 到物理模拟。 |
| **[17]** | *Physics‑informed mixture of experts network for interpretable battery degradation trajectory computation amid second‑life complexities* | 对 **二手电池** 退役后老化轨迹进行 **物理‑驱动混合专家** 预测，可在 **仅一循环** 采集的信号上实现 **150‑循环** 预测。 | 1）自适应多老化模式分类；2）使用容量‑电压、放电‑恢复特征；3）用循环网络做长期预测
