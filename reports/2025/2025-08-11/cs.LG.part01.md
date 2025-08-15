# 2025-08-11 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑11 cs.LG 每日研究动态报告**  
（共 69 篇论文，全文基于摘要信息编写，严禁捏造、推断）

---

## Ⅰ. 研究热点概览

| 热点方向 | 代表性论文（编号） | 关键驱动因素 |
|----------|-------------------|--------------|
| **公平、可靠与安全的时空模型** | 1、4、12、54 | 城市交通、公共服务等时空预测中隐含的社会偏差；不确定性驱动的选择预测；多回合 jailbreak 仍可轻易突破；基于神经元的公平故障定位与修复 |
| **物理先验 + 多模态融合** | 2、31、33、34、47、65、64 | 将领域知识（轴承频率、航天动力学、因果结构）直接嵌入深度模型，提升鲁棒性、解释性和跨数据集迁移能力 |
| **多模态远程推理与调度** | 3、13、19、48、49、57 | 传感器数据随时间老化（Age of Information）导致的传输瓶颈；图神经网络结构学习捕捉动态空间相关性；LLM 与视觉定位融合实现室内导航 |
| **大语言模型（LLM）对齐、评估与多目标优化** | 11、26、28、30、58、59、62 | 细粒度偏好数据选择、统一 SFT+RL 框架（GRAO）、Pareto 多目标对齐（PAMA）、自演化链式思考（EvoCoT）、理论解释（注意力 = OT） |
| **生成模型的鲁棒性与数据增强** | 6、33、41、45、61 | 误差在数据流形上保持、得分增强（ScoreAug）在噪声空间做数据增强、后门威胁（BadPromptFL）与少量子句 Tsetlin 机的高效学习 |
| **可解释、可验证的推理与因果** | 9、14、15、56、60、64、68 | 归因解释的理论统一、轻量化序列分类（GLiClass）、海事多任务 LLM、神经逻辑网络、层次化联邦学习+表示学习、快速权重编程与神经生物学、稀疏部分最优传输 |
| **能源、可持续与硬件友好** | 20、21、35、36、50、55, 70 (能源消耗/AI 效率) | GPU 资源与能耗线性关系；无需训练的 ANN→SNN 转换实现低延迟；无超参数的特征加权 k‑means（SHARK）；大模型训练框架 WeChat‑YATT 通过动态调度降低资源浪费；知识追踪的记忆‑遗忘模型；跨医院癫痫预测的公平联邦学习 |
| **离线/在线强化学习、控制与时序预测** | 18、22、24、25、27、38、43、63、69 | 临床文档的多模态离线 RL（MORE‑CLEAR）、基于互信息的数据清洗、双层路由 MoE 对抗遗忘、离线 RL 理论与覆盖条件、稀疏图电路、最大团算法选择、业务流程的迁移学习、带离线数据的线性匪徒、层次适配的测试时适应网络 |

---

## Ⅱ. 详细论文拆解与贡献

### 1️⃣ 公平性与可靠性（Fairness & Trustworthiness）

| 编号 | 题目 | 任务/场景 | 方法核心 | 数据/实验 | 主要结论 |
|------|------|-----------|----------|-----------|----------|
| **1** | **FairDRL‑ST** | 城市移动需求预测（时空） | 采用 *解耦表征学习* + 对抗学习，在**无监督**下剥离敏感属性；区别于监督式公平约束的**过度补偿**问题 | 实际城市移动数据集（未指明具体城市） | 在保持竞争预测性能的前提下显著缩小公平差距；较少性能损失 |
| **4** | **Uncertainty‑Driven Reliability** | 高风险领域的选择性预测 | 利用**模型训练轨迹**的中间检查点集合进行**轻量级后置集成**，实现不改变模型结构的**置信度估计**；兼容**差分隐私**；进一步给出**选择性分类缺口的有限样本分解**，揭示校准不足的根因 | 多任务实验（未细化） | 达到 SOTA 选择性预测；在 DP 环境下仍保持稳健；提出对抗性操纵不确定性的防御 |
| **12** | **Multi‑Turn Jailbreaks Are Simpler Than They Seem** | LLM 安全性评估 | 对 GPT‑4、Claude、Gemini 等模型进行 **多轮 jailbreak** 自动化攻击；使用 **StrongREJECT** 基准 | 实验显示多轮攻击成功率>70%，且相当于多次**单轮重采样** | 多轮攻击并不比单轮更“高级”，暗示防御应关注 **对抗学习的迭代性** |
| **54** | **FairFLRep** | DNN 分类公平性（图像/表格） | **公平感知的故障定位+修复**：定位对敏感属性（种族、性别）产生偏差的神经元并调整其权重；双阶段 **fault localization** 与 **repair** | 四个图像数据集 + 四个表格数据集 | 在提升公平性的同时几乎不牺牲整体准确率，且比其它基线更高效 |

> **趋势**：从 **监督约束** 向 **表征分离**、**训练轨迹利用** 迁移，强调 **无性能牺牲** 与 **可解释的公平因子定位**。安全方面，多轮 jailbreak 被归结为 **重复单轮**，提示防御重点在 **统计检测** 而非复杂对抗技术。

---

### 2️⃣ 物理先验与多模态融合（Physics‑informed & Multimodal）

| 编号 | 题目 | 场景 | 关键技术 | 数据/基准 | 结果 |
|------|------|------|----------|-----------|------|
| **2** | **Physics‑Informed Multimodal Bearing Fault Classification** | 轴承故障诊断（可变工况） | 多模态 CNN（振动+电流） + **物理损失**（基于 BPFO/BPFI 频率） + 三种 **Transfer Learning**（TSFT、LAS、HFR） | Paderborn 数据集、KAIST 数据集 | LAS + 物理损失 达到 **98%** 准确率，显著提升跨域鲁棒性 |
| **31** | **Learning Robust Satellite Attitude Dynamics with Physics‑Informed Normalising Flow** | 小卫星姿态建模 + MPC 控制 | 将 **PINN** 信息嵌入 **Real‑NVP** 正规流；比较纯数据驱动 vs. 物理感知 | Basilisk 仿真数据 | PINN‑Flow 将相对误差降低 **27.08%**，MPC 控制误差下降 **最高 62%** |
| **33** | **Score Augmentation for Diffusion Models** | 扩充扩散模型训练 | **ScoreAug**：在噪声空间进行数据增强并让去噪器**预测增强后的目标**；理论上证明 **Score Aug** 与 **等变学习** 的关系 | CIFAR‑10、FFHQ、AFHQv2、ImageNet | 在所有基准显著提升 FID / IS；对小规模数据特别有效 |
| **34** | **Adaptive Fine‑Tuning via Pattern Specialization for Deep Time Series Forecasting** | 非平稳时间序列预测 | 先对历史序列做 **聚类‑模式分割**，为每类模式微调 **专门的子模型**；配合 **概念漂移检测** 动态切换 | GluonTS 库中多个基准 | 对比标准 DNN，显著降低 MAE / RMSE，证明模式专化有效 |
| **47** | **Fast weight programming and linear transformers: from machine learning to neurobiology** | 理论/生物学桥接 | 综述 **Fast Weight Programmers (FWP)** 与 **线性 Transformer** 的等价性，联系突触可变权重 | 综述性，无实验 | 为未来 **神经可塑性** 与 **Transformer** 的交叉研究提供框架 |
| **65** | **Differentiable Cyclic Causal Discovery Under Unmeasured Confounders** | 因果结构学习（有循环+未观测混杂） | 交替优化 **图结构** 与 **混杂分布**，使用 **interventional data**；提供 **一致性** 证明 | 合成数据 + 基因扰动真实数据 | 在恢复循环因果图与混杂变量上领先现有方法 |

> **趋势**：**物理约束** 与 **多模态特征** 融合逐渐成为提升 **跨域鲁棒性** 与 **解释性** 的主流路径；在生成模型中同样出现 **物理/噪声空间的增强**（ScoreAug），说明 **“先验+噪声”** 正在收敛为通用技术。

---

### 3️⃣ 多模态远程推理与调度（Multimodal Remote Inference & Scheduling）

| 编号 | 题目 | 场景 | 方法 | 关键发现 |
|------|------|------|------|----------|
| **3** | **Multimodal Remote Inference** | 多传感器实时推理（网络受限） | 将 **Age of Information (AoI)** 作为误差函数，构建 **SMDP**，针对 2‑模态证明 **阈值指数策略**；对 >2 模态提出 **EAST**（误差感知切换‑传输）以及 **EAT**、**FT** 两个低复杂度变体 | 在 3 个案例中 EAST 将误差降低 **44.8%**；EAT、FT 在计算成本上分别快 **6.6×**、**3000×** | 体现 **AoI‑驱动的调度** 对多模态实时系统的有效性 |
| **13** | **Discovering Spatial Correlations of Earth Observations for weather forecasting by using Graph Structure Learning** | 天气预报（观测点不固定） | **STGNN + 动态结构学习**（自适应节点度、距离约束） → **CloudNine‑v2** | 东亚实测气象数据；RMSE 降低 **15%** | 解决 **结构信息丢失+过平滑** 的两大难题 |
| **19** | **Semantic‑Enhanced Time‑Series Forecasting via Large Language Models** | 金融/能源/IoT 时间序列 | **SE‑LLM**：将时间序列周期/异常映射到 LLM 语义空间，插件 **长短期依赖注意力层**；冻结 LLM、降低 token 维度 | 多个公开时间序列基准 | 在 SOTA 方法上显著提升，且计算开销大幅下降 |
| **48** | **Grid2Guide: A* Enabled Small Language Model for Indoor Navigation** | 室内导航（无外部定位） | **A\*** 生成路径 → **SLM**（小语言模型）将路径转化为自然语言指令 | 多种室内布局实验 | 实现轻量、无基础设施的实时导航 |
| **49** | **Vision‑Based Localization and LLM‑based Navigation for Indoor Environments** | 同上（视觉定位 + LLM） | ResNet‑50 视觉定位 → **LLM**（ChatGPT）生成路线描述 | 办公走廊实验，定位准确率 **96%**，导航指令准确率 **75%** | 展示 **视觉+LLM** 的端到端室内导航可行性 |
| **57** | **Cross‑Subject and Cross‑Montage EEG Transfer Learning via Individual Tangent Space Alignment and Spatial‑Riemannian Feature Fusion** | 跨受试者 EEG BCI（音乐康复） | **ITSA**（受试者对齐）+ **RCSP 与 Riemannian 融合** | 多受试者实验 | 提升跨受试者泛化，验证 **几何对齐+特征融合** 的有效性 |

> **趋势**：**信息新鲜度（AoI）** 与 **图结构自适应** 正成为多模态实时系统的设计原则；同时 **LLM 与传统搜索/视觉模型** 联合产生 **轻量化、可解释的导航/指令**。

---

### 4️⃣ 大语言模型对齐、评价与多目标优化（LLM Alignment & Multi‑Objective）

| 编号 | 题目 | 关键贡献 | 实验/数据 |
|------|------|----------|-----------|
| **11** | **Data Selection for LLM Alignment Using Fine‑Grained Preferences** | 将 **偏好冲突度 (PD)** 转化为 **数据子集选择**；理论上证明 **loss‑bound optimality**；仅用 **30%** 数据即可超越全数据基准 | 多种公开指令微调数据集 |
| **26** | **Learning to Align, Aligning to Learn: A Unified Approach for Self‑Optimized Alignment** | **GRAO**：多样本生成 + **Group Direct Alignment Loss** + **Reference‑aware 参数更新**；提供 **收敛与样本效率** 理论 | 对比 SFT、DPO、PPO、GRPO；提升 **57.7%–5.2%** 相对增益 |
| **28** | **Pareto Multi‑Objective Alignment for Language Models** | **PAMA**：把多目标 RLHF 转化为 **凸优化闭式解**；复杂度从 **O(n²·d)** 降至 **O(n)**（n 为目标数） | 125M‑7B 参数模型，多目标实验（信息量‑简洁度、帮助度‑创造性） |
| **30** | **EvoCoT** | **自进化教学**：在稀疏奖励 RLVR 场景下，先 **自生成并验证 CoT**，随后 **收敛步长**；实现对 **硬问题** 的稳健学习 | Qwen、DeepSeek、Llama 系列；显著提升未解难题解决率 |
| **58** | **Part I:
