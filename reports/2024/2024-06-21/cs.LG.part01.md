# 2024-06-21 · cs.LG · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑21 cs.LG 每日研究动态报告**  
（共 63 篇论文，约 10 页排版，以下内容全部基于摘要，未进行任何推断或捏造）

---

## Ⅰ. 本日热点主题概览

| 序号 | 主题 | 包含的论文（编号） | 关键趋势 |
|------|------|-------------------|----------|
| 🔥 1 | **可解释/解释性学习** | 5、21、35、44、55、56、27、24、47 | ① 利用 **大语言模型（LLM／MLLM）** 为生成模型的 latent 变量生成自然语言解释（LatentExplainer）；② 对 **图神经网络（GNN）** 解释性的度量与改进（Faithfulness、Fine‑grained attention、Mountaineer 视觉分析）；③ 通过 **对比学习** 消除噪声对符号回归的影响（DN‑CL）；④ 通过 **拓扑/几何** 手段提升解释的稳健性（GTN、BrowNNe）。 |
| 🔥 2 | **大模型效率与硬件友好** | 10、16、32、33、39、52、48、41、42 | ① **滑动窗口注意力** 的异构长度配置（MoA）显著提升长上下文 LLM 的吞吐与记忆占用；② **Grouped‑Query Attention** 的非对称分组（AsymGQA）在保持/提升精度的同时降低计算量；③ **部分模型训练** 让弱设备也能参与联邦学习（EmbracingFL）；④ **KalMamba** 把 **Mamba** 与 **Kalman 过滤** 结合，实现高效概率状态空间模型；⑤ **AdaGrad** 在 **各向异性光滑** 假设下得到更佳收敛率；⑥ **Sketch‑GNN** 通过子线性 sketch 使超大图训练成为可能；⑦ **SubLIME** 用自适应抽样大幅降低 LLM 与文本‑图像模型评估成本。 |
| 🔥 3 | **多模态/跨域学习** | 1、2、30、63、49、45、31、29、19、34、46、64 | ① **MU‑Bench** 建立统一的 **机器消除（Machine Unlearning）** 基准，覆盖文本、图像、**语音、视频** 四大模态；② **DYffusion+SFNO** 实现全球气候模型的 **条件生成**（Spherical Diffusion）模拟；③ 对 **混合型时间序列（MTTS）** 的融合方式进行系统对比，揭示 **跨模态交互强度** 对融合策略的决定性影响；④ **GOAL**、**Uni‑Mol2**、**Geneverse** 等展示 **统一模型或预训练** 在化学、基因、组合优化等多任务上的可扩展性；⑤ **Wi‑GATr** 用几何变换器学习无线信道；⑥ **Anime Popularity** 用 **文本‑图像** 多模态网络预测作品热度。 |
| 🔥 4 | **图神经网络新算子与任务** | 4、12、25、38、57、43、47、28、33、34、48 | ① **Tensor Product Graph Convolution (TPGC)** 为 **边特征** 提供卷积算子；② **Alignment Regularization (AReg)** 用正则化替代昂贵的节点对齐；③ **NegAmplify**+**CSS** 通过负样本质量/数量/变化的累计选择提升 GCL 鲁棒性；④ **ExDAG** 通过 **MIQP** 精确学习 **DAG**；⑤ **Physics‑Informed GNN** 融合 **GraphSAGE**+**LSTM** 预测极地冰层；⑥ **Sketch‑GNN** 使用 **Polynomial Tensor‑Sketch** 实现子线性复杂度。 |
| 🔥 5 | **强化学习（RL）理论与安全** | 14、31、33、40、53、54、58、59、61、62 | ① **时间离散化** 对 RL 回报定义的细微影响（Idiosyncrasy）；② **Option‑Based Meta‑Algorithm** 为 **高层/低层** 同时学习提供理论保证；③ **KalMamba** 将 **概率状态空间** 与 **Mamba** 高效实现相结合；④ **Kernel‑Based RL** 的 **最优 regret** 仍是开放问题；⑤ **Pareto‑Optimal Preference Learning (POPL)** 通过 **Lexicase selection** 实现多组人类偏好的公平 RL；⑥ **Catastrophic‑risk‑aware** 策略利用 **极值理论** 规避罕见大损失；⑦ **Robust RLHF (R³M)** 用 **ℓ₁ 正则化** 抗击人类标注噪声。 |
| 🔥 6 | **联邦学习、隐私与资源调度** | 11、32、46、41、45、50、56、47、51 | ① **两阶段 DDPG（TP‑DDPG）** 在 **层次式联邦学习** 中平衡延迟与精度；② **EmbracingFL** 让 **弱客户端** 通过 **输出侧层** 部分训练参与进来；③ **GluADFL** 采用 **异步去中心化** 联邦学习预测血糖，兼顾隐私与“冷启动”；④ **FT‑AED** 提供大规模 **高速公路异常检测** 数据集；⑤ **GenoTEX** 为基因表达分析提供 LLM‑Agent 基准；⑥ **SAIL** 将 **在线 RLHF** 转化为 **双层优化** 框架，实现自我提升；⑦ **DataFreeShield** 在无原始数据条件下实现对抗鲁棒性。 |
| 🔥 7 | **基准、数据集、评测生态** | 1、2、19、28、41、47、48、59、57、60 | ① **MU‑Bench**、**FT‑AED**、**UB‑GOLD**、**SubLIME**、**GenoTEX**、**Geneverse** 等均为 **新数据集/基准**，推动统一评测；② **Neural Incremental Data Assimilation** 用端到端学习实现 **数据同化**；③ **Testing Feasibility of Linear Programs** 在 **Bandit 反馈** 场景给出可行性测试的理论下界；④ **Contextual Sprint Classification** 跨领域将 **Set Transformer** 与 **双向 GRU** 用于足球冲刺分类。 |
| 🔥 8 | **生成模型安全、偏见与攻击** | 37、58、56、34, 57? (RUL) | ① **Backdooring Bias (B²)** 向 Stable Diffusion 注入文本触发的 **偏见后门**；② **DataFreeShield** 在 **无数据** 场景构造 **对抗样本**；③ **BrowNNe** 用 **Brownian 随机激活** 证明在小样本下的泛化优势；④ **GTN** 用 **拓扑** 解释低维潜空间生成优势。 |
| 🔥 9 | **科学计算 / 物理‑驱动 ML** | 2、19、28、43、57、62 | ① **Spherical DYffusion** 以 **SFNO** 部署 **全球气候** 条件生成模型；② **Wi‑GATr** 用 **几何代数 Transformer** 学习无线信道；③ **Neural Incremental Data Assimilation** 用 **高斯先验** 学习物理系统的同化算子；④ **Physics‑Informed GNN** 预测极地冰层厚度；⑤ **PIML** 为 **航空发动机剩余寿命（RUL）** 融合 **随机微分方程** 与 **LSTM**；⑥ **Recurrent Stochastic Configuration Networks** 为时间序列提供 **无假设** 动态建模。 |
| 🔥10 | **优化与组合问题的通用学习** | 8、29、22、31、44、23、24、25、45 | ① **Greedy Policy** 为 **昂贵多目标组合优化** 实现 1.69× 查询节省；② **GOAL** 用 **混合注意力+多类型 Transformer** 实现 **通用组合优化**；③ **Behaviour Distillation (HaDES)** 用 **演化策略** 合成 **四状态‑动作样本** 训练 RL；④ **NegAmplify** 与 **CSS** 改进 **图对比学习** 负样本采样；⑤ **Tri‑VQA** 用 **逆因果** 问题提升医学 VQA 可解释性；⑥ **Latent Space Translation** 通过 **相对投影** 实现跨模型潜空间迁移。 |

> **综述**：本日的论文分布广泛，但聚焦点集中在 **可解释性、资源高效的大模型、跨模态融合、图神经网络新算子、强化学习安全与理论、联邦学习隐私、以及大量新基准与数据集**。这些方向相互渗透——例如 **MoA** 与 **AsymGQA** 同属提升 LLM 长上下文效率；**MU‑Bench** 与 **Backdoor Bias** 同时关注模型在 **数据删除/注入** 场景下的行为；**Meta‑learning (GOAL, GOAL‑CO)** 与 **Greedy Policy** 均在 **组合优化** 里探索 **通用学习**。

---

## Ⅱ. 代表性工作详细解读（按主题划分）

### 1. 可解释 / 解释性学习

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 备注 |
|------|------|----------|----------|-----------|------|
| **5** | **LatentExplainer** | 自动为 **VAE / Diffusion** 的 latent 变量生成 **语义化解释**。 | 1）对 latent 进行扰动并观察生成样本变化；2）利用 **多模态大语言模型（MLLM）** 生成自然语言解释；3）兼顾 **不确定性量化** 与 **归纳偏置对齐**。 | 在多个真实与合成数据集上对比解释质量，显著优于基线。 | 首次把 **LLM** 塞进 **生成模型解释** 流程。 |
| **21** | **Using Neural Networks for Data Cleaning in Weather Datasets** | 用 **神经网络** 将 **风场 → 热带气旋位置** 的映射视作 **标签噪声** 去噪，提升 IBTrACS 标注的可靠性。 | 在仅使用 **噪声标签** 训练的情况下，模型表现出 **去噪效果**，在人类评估上优于原始标签。 | 气象数据对齐（ERA5 ↔ IBTrACS）难题的实用解决方案。 |
| **35** | **Reconsidering Faithfulness in Regular, Self‑Explainable and Domain Invariant GNNs** | 系统分析 **解释忠实度（faithfulness）** 指标的非等价性，证明 **完美忠实度** 在 **注入式 GNN** 中可能导致解释无信息。 | ① 证明 **injective regular GNN** 的忠实解释不可区分；② 对 **模块化/self‑explainable GNN** 探讨忠实度与 **OOD 泛化** 的关系。 | 理论工作，提供 **实验验证** 与 **代码**。 |
| **44** | **Fine‑grained Attention in Hierarchical Transformers for Tabular Time‑series** | 提出 **Fieldy**，在 **行/列层级** 的 transformer 中加入 **细粒度字段注意力**，增强跨行/列的特征交互。 | 在公开 **tabular time‑series** 数据集上实现 **更高精度**，且模型规模不增。 | 适用于金融、健康等 **时间序列表格** 场景。 |
| **55** | **MOUNTAINEER** | 使用 **拓扑数据分析（TDA）** 把不同 **局部解释**（如 SHAP、LIME）转化为 **统一的图结构**，并提供交互式可视化。 | ① 将解释映射为 **拓扑图**；② 通过 **多视图关联** 与原始数据、模型预测进行联动。 | 两个真实案例展示了 **解释差异定位** 与 **模型比较** 的能力。 |
| **56** | **BrowNNe** | 引入 **Brownian 非局部激活函数**，基于 **随机过程的非局部方向导数** 进行反向传播，理论证明其 **ε‑子梯度** 性质。 | 在 **低数据** 环境下对比 **ReLU**，显示 **更好泛化**；实验涵盖多个经典网络。 |
| **27** | **Latent Space Translation via Inverse Relative Projection** | 用 **相对空间（relative space）** 作为中介，将 **源 latent** 投影到 **目标 latent**，并利用 **尺度不变性假设** 实现 **跨模态（文本 ↔ 图像）** 的 **零样本拼接**。 | 通过 **角度保持** 的相对表示实现 **可逆性**，在 **零样本** 跨模型任务上表现卓越。 |
| **24** | **Discovering Common
