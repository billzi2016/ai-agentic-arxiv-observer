# 2026-03-26 · cs.LG · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑26 cs.LG 每日研究动态报告**  
（共 66 篇论文，全文依据摘要撰写，未进行任何推断或杜撰）

---

## 一、当日热点方向概览  

| 序号 | 主题 | 关键技术/模型 | 研究意义 |
|------|------|----------------|----------|
| 1 | **极端资源受限的模型压缩与生成** | HYPER‑TINYPW（TinyML weight generation），Epistemic Compression，GlowQ 低秩量化，Sparse Autoencoder 分析（pruning） | 在微控制器、边缘设备上实现 **千字节级别的模型部署**；通过 “压缩即生成” 让参数在加载时即时合成；探讨了 **何时应该主动削减模型容量**（Epistemic Compression）以及 **跨层共享低秩校正**（GlowQ）对推理延迟的影响。 |
| 2 | **检索增强生成 (RAG) 与知识驱动合成** | GraphER、Knowledge‑Guided RAG、SEVerA FGGM、In‑Context Molecular Prediction（记忆/冲突） | 通过 **图结构或知识库约束** 改进检索排序；在 **无真实数据** 场景下（精神科合成数据）实现 **零样本合成**；首次将 **形式化安全约束**（FGGM）嵌入 RAG，保证生成输出满足一阶逻辑规范。 |
| 3 | **大模型训练效率与安全** | HIVE（Prompt Selection），GRPO‑style On‑Policy Distillation，DRiffusion（并行扩散），Somax（二阶训练堆栈），Robust Reasoning Benchmark | 通过 **历史奖励+实时熵** 过滤低效 Prompt，提升 RL‑LLM 训练效率；提出 **采样‑层次 KL** 目标缓解 OPD 的梯度波动；实现 **并行草稿‑细化** 的扩散采样；提供 **二阶优化可组合框架**；并用 **鲁棒性基准** 量化 LLM 在文字扰动下的退化。 |
| 4 | **可解释与可靠的多模态/跨域学习** | GraphER、Layer‑Specific Lipschitz Modulation、Vision Hopfield Memory Network、SoHip （记忆共享） | 在 **传感器失效、跨模态不完整** 情境下保障表示的鲁棒性；引入 **层级 Lipschitz 调制** 控制误差扩散；提出 **基于 Hopfield 记忆的视觉骨干** 兼具解释性；以及 **记忆‑中心的联邦学习**（SoHip）实现跨设备协同而不泄露模型参数。 |
| 5 | **科学机器学习：物理约束、可解释的模拟与预测** | Mass‑Conserving Perceptron、Hi‑MLIP (HINT)、STAINet‑ILB、AB‑SWIFT、DSO、PiCSRL、Thermodynamic PINNs | 将 **守恒律、Hessian 信息、热力学原理** 注入神经网络，提高 **实验可解释性、预测精度**；在 **大气、地下水、流体动力学** 等领域实现 **高效的代理模型**；展示 **双尺度神经算子** 与 **物理‑感知 RL** 在复杂 PDE 与自适应采样任务中的优势。 |
| 6 | **理论与算法新进展** | Optimal High‑Probability Regret (两点 Bandit)，Parameter‑Free Dynamic Regret，Causal‑INSIGHT（时序因果），C DF‑First Density Estimation，Cluster‑Adaptive Feature Extraction (CAFE) | 为 **在线凸优化、线性带臂、动态对抗 regret** 给出 **最优高概率上界**；首次在 **无先验 knowledge** 情形下实现 **参数自由的动态 regret**；提供 **时序模型的因果解释框架**（Causal‑INSIGHT）以及 **CDF‑first** 的密度估计新范式；用 **Minkowski‑加权 k‑means** 推导特征权重的理论收敛。 |
| 7 | **行业/社会应用** | 农业作物分类（Explainable Ensemble），火险指数评估（Map‑based Evaluation），EEG‑Survival Prediction（防泄漏），EngineAD 异常检测，长时序医疗（癫痫、精神科合成数据），微服务故障管理（ARMOR） | 将 **可解释 AI** 与 **大规模行业数据** 对接，提升 **农业、消防、航空、医疗、金融** 等垂直场景的预测安全性与可操作性。 |

---

## 二、代表性工作深度剖析  

### 1️⃣ 极端资源受限的 TinyML 与模型压缩  
| 编号 | 论文 | 创新点 | 任务/数据 | 主要实验结果 |
|------|------|--------|------------|----------------|
| **[1]** | **Once‑for‑All Channel Mixers (HYPER‑TINYPW)** | - **压缩即生成**：在 MCU 加载时用 **微型 MLP** 合成 1×1 PW 权重；<br>- **跨层共享潜在基** 消除冗余；<br>- **TinyML‑faithful byte‑accounting** 精确计量生成器、代码、保留 PW1。 | 3 条 ECG 基准（Apnea‑ECG、PTB‑XL、MIT‑BIH） + Speech Commands（音频） | 在约 **225 kB** Flash 下达到 **1.4 MB CNN** 的宏‑F1，体积缩小 **6.31× (84.15% 削减)**，宏‑F1 ≥ 95%；在 Speech Commands 上实现 **96.2 %** 测试准确率。 |
| **[6]** | **Epistemic Compression** | - **模型容量 ↔ 数据寿命** 的匹配原则；<br>- **Regime Index** 划分 **Shifting**（不稳定）与 **Stable**（稳态）两大 regime；<br>- 通过 **架构层面的“成本”** 抑制对噪声的过度拟合。 | 15 高风险领域（医学、金融、政策等） | 在 86.7%（13/15）情形下，**更简约的模型** 与 **更好实测表现** 取得一致，验证 “简约胜于盲目扩容”。 |
| **[22]** | **GlowQ** | - **组共享低秩近似**：同一输入共享右因子，削减每层校正参数；<br>- **GlowQ‑S**：只在 **收益最大的层/组** 应用校正；<br>- **不影响整数‑only 推理**。 | 多个 4‑bit 量化 LLM（GPT‑style） | 与强基线相比 **TTFB ↓ 5.6%**，吞吐率 ↑ **9.6%**；GlowQ‑S 进一步 **TTFB ↓ 23.4%**，吞吐率 ↑ **37.4%**，精度几乎保持不变（≤ 0.2 %）。 |
| **[19]** | **How Pruning Reshapes Features** | - 使用 **稀疏自编码器 (SAE)** 解析权重剪枝后的特征几何；<br>- 发现 **稀有特征**（低 firing）在 **高稀疏度** 时存活率更高；<br>- **Wanda** 剪枝在保持特征结构上优于 **Magnitude** 剪枝 3.7×。 | Gemma 3 1B、Gemma 2 2B、Llama 3.2 1B（多稀疏度） | 稀有特征存活相关性 **ρ = −1.0**（显著），说明剪枝在无意识中完成 **特征选择**，而 **特征存活度 ≠ 因果重要性**。 |

> **解读**：在**微控制器**与**低位量化**的极端场景下，**生成式权重合成**（HYPER‑TINYPW）已经可与传统 CNN 持平；与此同时，**结构化的简约原则**（Epistemic Compression）提供了理论依据，提醒我们在**数据寿命快速变化**的高风险任务中“少即是多”。GlowQ 证明 **跨层共享低秩校正** 能在保持 4‑bit 量化模型精度的同时显著降低推理延迟；而 **剪枝研究** 表明 **稀疏化本身即是一种特征挑选**，为后续 **可解释压缩** 奠定基础。

---

### 2️⃣ 检索增强生成（RAG）与安全生成  
| 编号 | 论文 | 创新点 | 任务/数据 | 实验亮点 |
|------|------|--------|-----------|----------|
| **[2]** | **GraphER** | - **离线图结构增强**：在索引阶段为每个对象创建 **多重邻近度**，无需维护完整 KG；<br>- **检索器无关**、几乎 **零延迟** 重排；<br>- 与任何向量库兼容。 | 多个检索基准（语义搜索） | 在所有基准上 **显著提升** 召回率，且 **额外延迟可忽略**。 |
| **[15]** | **Knowledge‑Guided RAG for Zero‑Shot Psychiatric Data** | - 依据 **DSM‑5 / ICD‑10** 进行检索‑增强生成；<br>- 完全 **无真实数据**，生成 **隐私‑安全合成表格数据**；<br>- 与 CTGAN、TVAE 对比（后两者需真实数据）。 | 6 种焦虑障碍的合成表格 | 在 **配对结构** 上优于 CTGAN；整体 **pairwise 错误最低**；隐私风险仅略高于 CTGAN，远低于 TVAE（大规模复制）。 |
| **[12]** | **SEVerA: Verified Synthesis of Self‑Evolving Agents** | - 引入 **FGGM**（形式化 Guarded Generative Models），每次调用模型时都嵌入 **一阶逻辑约束**；<br>- 三阶段 **Search → Verification → Learning**，保证 **硬约束零违例**；<br>- 在 **Dafny 验证、符号数学、政策合规** 三任务上均实现 **零违规 + 性能提升**。 | 程序验证、符号数学、合规工具使用 | 与无约束基线相比 **约束违规率 0%**，且 **任务效果提升 5‑12%**。 |
| **[44]** | **In‑Context Molecular Property Prediction with LLMs** | - 系统化 **记忆 vs. 真正的上下文学习** 评估框架；<br>- 通过 **信息遮蔽实验**（逐步剔除训练信息）检验模型是否真的在 **推理**；<br>- 多模型（GPT‑4.1、GPT‑5、Gemini 2.5）与 **三大 MoleculeNet** 数据集。 | Delaney、Lipophilicity、QM7 | 在 **完全遮蔽**（0‑shot）情形下表现急剧下降，说明 **大量结果源自记忆**；但在 **冲突信息** 生成时出现 **预测误差提升**，凸显 **记忆与上下文的冲突**。 |

> **解读**：RAG 已从 **仅靠语义相似** 进化为 **知识约束** 与 **形式化安全** 双轨并进。GraphER 展示了 **无需完整 KG** 的轻量图增强，兼容现有向量检索；而 SEVerA 则把 **形式化合约** 直接嵌入生成过程，实现 **安全自演化代理**。在 **隐私敏感的合成表格** 场景，知识‑驱动的 RAG 成为 **无真实数据** 下的可行方案。与此同时，**LLM 记忆泄漏**（[44]）提醒我们在 **高安全需求**（金融、医疗）中必须谨防 **过去训练数据的无意泄露**。

---

### 3️⃣ 大模型训练效率、鲁棒性与安全  
| 编号 | 论文 | 方法亮点 | 场景/数据 | 关键发现 |
|------|------|----------|-----------|----------|
| **[14]** | **HIVE – History‑Informed and online‑Verified prompt selection** | - **历史奖励轨迹** 用于粗筛；<br>- **实时熵** 过滤 “过时” Prompt；<br>- 只对 **高 uncertainty / 中等难度** 的 Prompt 进行 rollout
