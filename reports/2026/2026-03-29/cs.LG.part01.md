# 2026-03-29 · cs.LG · Part 1/1

> 论文数：31 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑29  cs.LG 当日研究动态报告**  
（共 31 篇论文，全部基于作者提供的摘要撰写，未作任何推断或虚构）

---

## Ⅰ. 引言  

本日的 cs.LG 章节呈现出三个互相交织的宏观趋势：

1. **大模型推理效率与可控生成**：围绕 KV Cache 的压缩、运行时控制以及基于概率前缀树的统一缓存框架，出现了从量化到蒸馏再到实时干预的完整技术谱系。  
2. **生成式强化学习与安全约束**：扩散/flow 策值得到系统性分类并在机器人控制基准上完成统一基准；同时出现了针对稀疏奖励的自模仿 PPO 与对抗奖励的线性混合 CMDP 安全学习。  
3. **持续学习与参数高效适配**：从 LoRA、动态 MoE、软提示到多模态联邦学习，学术界持续探索“冻结骨干+小增量” 的记忆保持机制，并以因果公平、金融信用及智能合约等真实业务场景检验有效性。  

以下章节将按照以上热点方向展开，先概括共性，再逐篇阐释核心贡献、方法细节、实验设置与主要结果。

---

## Ⅱ. 热点方向概览  

| 方向 | 涉及论文 (序号) | 关键技术关键词 |
|------|----------------|----------------|
| **① 大模型推理与缓存压缩** | 2、3、24、29、30 | Uniform Angle Quantization、FlowCache‑style软剪枝、蒸馏式 KV‑Sculpt、运行时结构化控制、Probabilistic Language Tries |
| **② 生成式强化学习（RL）** | 1、7、27、16 | Diffusion/Flow Policies、Self‑Imitating PPO、线性混合 CMDP（安全约束）、Quiz‑Composition RL |
| **③ 持续学习 / 参数高效适配** | 4、14、17、11、12、20、21 | Drift‑aware 动态 MoE、软提示+原型联邦、LoRA、块式聚合、Spiking NN、自动化 Stan 迭代、时间序列反事实 |
| **④ 多模态 & 图学习的基础模型** | 10、15、18、8、13、19、22 | Cross‑attentive Subgraph、Cross‑Domain Heterogeneous Graph Foundation、Task‑aware Topology‑Modality Co‑evolution、二值潜在 QUBO、两阶段 M‑Estimation、子模最大化、延迟感知在线学习 |
| **⑤ 可解释性 & 因果公平** | 6、9、21、28、26 | 因果中介分析、模型‑中心可视化框架、Counterfactual 时序解释、谱尾指数诊断、Kernel 动力学的路径熵最大化 |
| **⑥ 概率/贝叶斯建模创新** | 5、20、23、25 | 分数后验变分、自动化 Stan、Regime‑Guided TTA、相对 TD 学习 |
| **⑦ 领域特定应用** | 8、12、31、18、23、24、27、28、30、31 | 蛋白质适配、胰岛素预测、异常检测、智能合约安全、测试时自适应、约束学习等 |

---

## Ⅲ. 代表性工作详述  

### 1. 大模型推理与缓存压缩  

#### 1.1 共同挑战  
- 长上下文 LLM 推理时 KV Cache 占用显著显存，成为硬件瓶颈。  
- 传统量化（int8/int4）只能在 **精度** 与 **压缩比** 之间做粗糙折中，往往忽视 **层间差异** 与 **注意力行为保持**。

#### 1.2 关键工作  

| 序号 | 题目 | 方法核心 | 实验场景 | 关键结果 |
|------|------|----------|----------|----------|
| **2** | **TurboAngle** | 在 Fast Walsh‑Hadamard 域对 KV 对的角度进行均匀量化；层级 **early‑boost** 根据每层重要性分配不同的码本大小；采用 **非对称 norm 量化**（键 8‑bit、值 4‑bit 对数） | 7 种 1‑7B 参数模型（包括 Mistral‑7B） | 在 6/7 模型实现 **无损**（4 模型）或 **近无损**（压缩至 3.28‑3.67 角度比特），对 perplexity 只增加 +0.0014 |
| **3** | **KV Cache Quantization for Self‑Forcing Video Generation** | 33 种量化+缓存策略的系统级实证，重点评估 **FlowCache‑style soft‑prune INT4** | Wan2.1 视频生成堆栈；MovieGen (10 s) 与 StoryEval (长叙事) | 软剪枝 INT4 达 **5.42‑5.49×** 压缩，显存从 19.28 GB 降至 ~11.7 GB，质量下降仅在 VBench/SSIM 等指标上出现 “适度” 影响 |
| **24** | **KVSculpt** | 将 KV 缓存视作 **连续嵌入**，使用 L‑BFGS 优化少量“虚拟” KV 对以匹配每层注意力行为；配合 **自适应预算分配**（基于层/Head pilot 误差） | Qwen2.5‑1.5B‑Instruct, 2048‑token 长度 | KL 散度比 **Select+Fit** 下降 **3.5‑4.1×**；层级/Head 预算自适应再提升 **1.3×** |
| **29** | **ATLAS‑RTC** | 运行时监控每一步解码，依据 **轻量信号** 检测偏离预设 “输出合同”，实时施加 **bias、mask、rollback** 干预 | 结构化生成、工具调用任务 | 首轮成功率提升 **20‑37.8 pp**，延迟降低 **最高 88 %** |
| **30** | **Probabilistic Language Tries (PLTs)** | 将生成模型的前缀结构显式化为概率前缀树；可做 **最优无损压缩**、**策略表示** 与 **查询缓存** 三位一体 | 棋类、网页搜索、机器人控制、LLM 推理等 | 在 2048‑token 场景下，将 Transformer 注意力 $O(n^2)$ 期望成本转化为 $p_r·O(\log N)+(1-p_r)·O(n^2)$，显著降低重复查询开销 |
| **2、3、24、29、30** 共同**突破**：从 **单维量化** → **层级/Head 预算感知** → **软剪枝/蒸馏** → **运行时纠错**，形成了*压缩‑保真‑可控*的完整技术链。  

---

### 2. 生成式强化学习（RL）  

#### 2.1 共同挑战  
- **策略表征**：传统高斯/离散网络难以表达多模态、连续且高维的控制分布。  
- **稀疏奖励** 与 **安全约束**：探索效率低下；在对抗或约束环境下缺乏理论保证。  

#### 2.2 关键工作  

| 序号 | 题目 | 方法核心 | 基准与实验 |
|------|------|----------|------------|
| **1** | **FlowRL** | 提出 **Diffusion/Flow 策略** 的 **统一分类学**，并实现 **JAX‑modular 框架**（JIT 高吞吐） | Gym‑Locomotion、DeepMind Control、IsaacLab；提供**系统化基准**比较不同扩散‑based 方法 |
| **7** | **Match or Replay** | **Self‑Imitating PPO**：使用 **Optimal Transport 距离** 在密集奖励环境下匹配最高回报轨迹；在稀疏奖励环境使用 **Uniform Replay** 复用成功轨迹 | MuJoCo（密集）、3D Animal‑AI Olympics、PointMaze（稀疏） | 在所有环境显著提升学习效率，收敛更快、成功率更高 |
| **16** | **Optimizing Coverage and Difficulty in RL for Quiz Composition** | 把 **试卷自动组装** 建模为 **序列决策**，对比 **DQN、SARSA、A2C/A3C** 的行为差异；加入 **教师目标** 与 **转移学习** 分析 | 合成与真实 MCQ 数据集 | 揭示不同算法在覆盖率/难度平衡上的微妙差异，配合用户实验验证可用于教学目标自动化 |
| **27** | **Near‑Optimal Primal‑Dual Algorithm for Linear Mixture CMDPs with Adversarial Rewards** | **Primal‑Dual** 结构配合 **加权岭回归** 估计转移，使用 **正则化对偶更新** 处理 **对抗奖励** | 线性混合约束 MDP（finite‑horizon） | 达到 $\widetilde O(\sqrt{d^2H^3K})$ 近似最优 regret 与约束违背，首次在该设定下给出理论保证 |
| **1、7、27、16** 共通**创新点**：① 将 **生成式分布**（扩散/flow）融合到 RL 策略框架；② 引入 **自模仿 / 轨迹回放** 机制提升稀疏奖励探索；③ 通过 **对偶优化 + 线性混合** 实现安全约束；④ 将 RL 应用于 **教育测评** 场景，展示跨领域可行性。  

---

### 3. 持续学习与参数高效适配  

#### 3.1 共性问题  
- **灾难性遗忘**：在顺序任务/指令微调时，模型参数被新任务覆盖。  
- **记忆-适应平衡**：希望 **冻结骨干** 以保持旧知识，同时加入 **小规模可学习模块** 提供新任务适应。  

#### 3.2 关键工作  

| 序号 | 题目 | 方法亮点 | 评估任务 |
|------|------|----------|----------|
| **4** | **On Token's Dilemma … DyMoE** | **动态 MoE**，在新增专家时使用 **drift‑aware token assignment**（基于路由分数分布的正则化）防止 **旧任务 token** 被错误路由 | 大型 Vision‑Language 模型 (LVLM) 的 **Continual Instruction Tuning** | 平均准确度提升 **7 %**，遗忘降低 **12 %** |
| **14** | **Prototype‑Anchored Federated Soft‑Prompts (ProtoFed‑SP)** | 双时尺度软提示：**短期稀疏 Prompt** + **长期原型库 Prompt**，原型通过 **差分隐私联邦聚合** 更新 | 8 大电商/推荐基准（Amazon‑Books, H&M, Taobao 等） | NDCG@10 提升 **+2.9 %**，HR@10 **+2.0 %**；忘记度 (AF) 与收敛速度显著改善 |
| **17** | **Low‑Rank Adaptation Reduces Catastrophic Forgetting** | 系统实验对比 **LoRA** (rank‑8) 与 **Full‑Fine‑Tuning、EWC**；引入 **冻结骨干 probe** 验证表征稳定性 | BERT、RoBERTa、GPT‑2 在四任务序列 (RTE→MRPC→CoLA→SST‑2) 上 | LoRA 平均遗忘 **0.6 %**（Full‑FT 19.9 %），统计显著 (p=0.002) |
| **11** | **BLOSSOM** | **块级聚合**：仅聚合共享模块，任务专属块保持私有，实现 **部分个性化**；支持 **任意子模态缺失** | 多模态 FL 数据集（自动驾驶、医疗） | 在 **模态稀疏** 场景提升 **18.7 %**，在 **模态独占** 场景提升 **37.7 %** |
| **12** | **An Energy‑Efficient SNN for Predictive Insulin Delivery** | 使用 **三层 LIF SNN**（事件驱动）训练血糖预测；对比 LSTM/MLP，虽精度略低但 **能耗 79 267×** 更低 | OhioT1DM + UVa/Padova 仿真数据 | 验证 SNN 在功耗与可穿戴部署上的优势，指出在难检测低血糖窗口的准确率仍是瓶颈 |
| **20** | **AutoStan** | **CLI 编码代理**在 Stan 中循环：写模型 → MCMC → 基于 **NLPD** 与采样诊断的自动接受/回滚 | 合成回归 + 四个真实数据集（层级、异方差、Poisson 等） | 自动从线性回归提升至 **Student‑t + 变异 + 受污染混合**，性能匹配或超越 TabPFN，保持全程可解释性 |
| **21** | **What‑If Explanations Over Time** | 综述 **时间序列反事实解释** 方法，统一比较 **邻近‑based、模式‑driven、梯度‑based、生成模型**；提供 **CFTS** 开源库 | 多种时序分类基准 | 阐明时序解释面临的 **时序连贯性、可行性、可操作性** 挑战，提出未来方向 |
| **25** | **Stability and Sensitivity Analysis of Relative TD Learning** | 对 **相对 TD**（基线减去）在 **线性函数近似** 下的 **稳定性** 与 **灵敏度** 进行理论分析，证明在任意折扣 $\gamma\to1$ 时 **偏差/协方差** 保持有界 | 纯理论+数值验证 | 为增强长期预测的 TD 方法提供了严谨的数理保障 |

**共性结论**：冻结+小增量（LoRA、软提示、原型、块聚合）是
