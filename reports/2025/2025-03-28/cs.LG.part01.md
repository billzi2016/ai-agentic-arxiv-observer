# 2025-03-28 · cs.LG · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑28 cs.LG 每日研究动态报告  

**全文基于 60 篇论文的标题与摘要撰写，所有技术细节严格来源于摘要，未进行任何擅自推断。**  
为帮助非专业读者理解，我在每个小节后面加入了通俗解释，所有专有名词、模型、数据集名称均保持原英文形式。

---

## 1. 当日整体概览  

2025‑03‑28 cs.LG 版块呈现出 **四大热点方向**：

| 热点方向 | 代表性论文（编号） | 核心议题 |
|----------|-------------------|----------|
| **模型内部机理与可解释性** | 1、4、5、12、13、20、31、34、36、58 | 揭示 Transformer、RNN、ReLU、SGD、LLM 推理等内部结构或行为的数学/统计规律；提供可视化或度量工具。 |
| **架构搜索、模型合并与压缩** | 2、14、32、42、43、44、54 | 从离散表示学习、适应性秩裁剪、验证式忘记、服务调度到微控制器 NPU 的基准评估，推动模型高效化。 |
| **图结构、时序与多模态学习** | 6、9、13、16、24、38、39、51、55、57 | 将 GNN、时序对比学习、图神经网络、混合时空建模、LLM‑GNN 融合等用于 OOD 检测、健康记录、能源预测等实际场景。 |
| **强化学习、奖励建模与安全** | 11、19、20、22、23、34、46、59 | 在增量学习、RLHF、过程奖励、策略梯度分布不匹配、RL 任务部署、质量–多样性搜索等方面提供新算法或理论分析。 |

**交叉趋势**：  
- **大模型 + 专业领域**（如 6、21、30、35、57）展示了利用 LLM 的零‑shot 能力或在‑上下文学习中嵌入工程约束的尝试。  
- **不确定性/校准**（11、31、34、37、58）成为提升安全性和可靠性的共通关注点。  
- **离散化与可解释性**（2、5、41、47）体现了从连续到离散、从黑箱到可解释的研究潮流。  

下面按热点方向展开，先概括共性，再逐篇阐述核心贡献、方法特点、实验对象与应用场景。

---

## 2. 主题一：模型内部机理与可解释性  

### 2.1 共性观察  

- 多篇工作试图 **用数学结构解释深度网络的计算能力**：Fourier 分析（1），低秩/稀疏表示（1，14），概率空间分布（5），Fractal 动力学（36）。  
- **可视化或度量工具**（12、58）帮助人类观察 LLM 的推理轨迹或找出最脆弱的参数/输入维度。  
- 关注 **模型校准与置信度**：温度缩放在增量学习中的新方案（11），基于对抗扰动的校准（11），以及对模型整体鲁棒性的量化（31、58）。  

### 2.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|----------|
| **1** | Low Rank and Sparse Fourier Structure in Recurrent Networks Trained on Modular Addition | 证明 RNN 通过 **Fourier 乘法** 解决模加任务，发现 **低秩+稀疏** 的权重结构对应特定频率。 | 对权重进行频域分解并标记频率贡献；实验显示去除少量频率不影响性能，但大量频率被削弱时模型崩溃。 | 模块化加法任务（grokking 案例） |
| **4** | Concise One‑Layer Transformers Can Do Function Evaluation (Sometimes) | 形式化 **简洁 1‑层/2‑层 Transformer** 对离散函数评估的能力，给出 **polylog** 参数上界。 | 对输入编码方式进行区分：单位置 vs 多位置编码；提供可证明的正向/逆向可计算性。 | 对函数任务的理论证明 + 实验验证 |
| **5** | ReLU Networks as Random Functions: Their Distribution in Probability Space | 把训练后 **ReLU 网络** 视为 **随机仿射函数**，给出激活模式的 **离散概率分布** 与 **高斯正交概率** 的显式表达式。 | 通过激活模式映射到可数 affine 函数；提供支撑集近似算法。 | 通过概率分析解释 ReLU 对输入噪声的行为 |
| **12** | Landscape of Thoughts: Visualizing the Reasoning Process of Large Language Models | 首个 **“思路景观 (LoT)”** 可视化工具，用 **t‑SNE** 将推理轨迹映射为二维距离图，量化 **一致性、置信度**。 | 将每一步的文本状态转化为数值特征（与答案的距离），并可拓展为轻量验证器提升推理准确率。 | 多种多项选择数据集的实验 |
| **13** | Reasoning of Large Language Models over Knowledge Graphs with Super‑Relations | 引入 **Super‑Relations**，把图中多个路径聚合为一个高层关系，实现 **前向+后向** 推理，显著提升检索率。 | 通过路径汇总扩展搜索空间；在 9 大真实数据集上平均提升 2.92% 准确率。 | 知识图谱问答 |
| **20** | More Bang for the Buck: Process Reward Modeling with Entropy‑Driven Uncertainty | 提出 **EDU‑PRM**，利用 **预测熵** 自动定位推理步骤边界，无需手工标注。 | 在 ProcessBench 上比 Math‑Shepherd、Omega 等基线更好；使用 **EDU 采样** 将 token 使用量降低 32%。 | 数学推理任务 |
| **31** | Robustness quantification: a new method for assessing the reliability of the predictions of a classifier | 基于 **不确定概率**（imprecise probabilities）提出 **Robustness Quantification**，在小样本或分布偏移情形下仍能评估单条预测的可靠性。 | 与传统 **Uncertainty Quantification** 对比，显示对 shifted data 更稳健。 | 生成式概率分类器的实验 |
| **34** | Entropy‑guided sequence weighting for efficient exploration in RL‑based LLM fine‑tuning | 设计 **EGSW**，在 RL‑Fine‑Tuning 中根据 **优势 + 熵** 为生成序列动态加权，平衡探索与利用。 | 与 **GRPO** 结合，提升采样效率；可迁移至其他 RL 算法。 | LLM 微调实验 |
| **36** | Almost Bayesian: The Fractal Dynamics of Stochastic Gradient Descent | 证明 **SGD** 的扩散行为等价于 **分形景观** 上的 **贝叶斯采样**，给出 **fractal dimension** 的贝叶斯解释。 | 通过实验观测权重扩散，验证理论。 | 典型深度网络的训练轨迹 |
| **58** | Breach in the Shield: Unveiling the Vulnerabilities of Large Language Models | 引入 **FI (First‑order local Influence)**，量化单个参数/输入维度对模型脆弱性的贡献。 | 实验发现少数高 FI 参数/维度占大部分攻击成功率；在模型合并时抑制这些高 FI 参数可提升整体性能。 | LLM 与 VLM（1.5B–13B）安全分析 |

**非专业解读**：这些工作共同在回答 “**深度模型究竟在内部是怎么算的？**”。有的把网络看成 **频率分解的音响系统**（1），有的把它们当成 **随机函数的集合**（5），还有的把 **训练轨迹画出来**（12）帮助我们看清模型的思考路径。结果表明，深度模型的成功并非全凭“黑箱”，而是可以用数学工具解释并改进的。

---

## 3. 主题二：架构搜索、模型合并与压缩  

### 3.1 共性观察  

- **离散化** 取代传统的连续 VAE：*Arch‑VQ*（2）使用 **VQ‑VAE** + **autoregressive Transformer** 来学习离散架构潜在空间，显著提升有效生成率。  
- **自适应秩裁剪**（14）和 **标准差裁剪**（32）针对 **SVD**/**Wanda** 的局限性，引入 **动态学习** 或 **输入标准差** 作为裁剪依据。  
- **验证式忘记**（42）与 **可微切流**（39）为 **模型可撤销** 或 **可解释的特征筛选** 提供了新方式。  
- **硬件层面的基准**（44）与 **量化框架**（54）关注 **微控制器** 与 **State‑Space Model (SSM)** 在资源受限环境下的实际表现。  

### 3.2 代表性论文  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|------|----------|----------|----------|
| **2** | Arch‑VQ: Discrete Architecture Representation Learning with Autoregressive Priors | 将架构搜索空间从 **连续** 映射为 **离散**，显著提升 **有效/唯一** 生成率（+22% / +135% 等）。 | 使用 **VQ‑VAE** 学离散潜变量；先验由 **自回归 Transformer** 建模。 | NASBench‑101/201、DARTS 搜索空间上实验 |
| **14** | AdaRank: Adaptive Rank Pruning for Enhanced Model Merging | 提出 **AdaRank** 在模型合并时 **自适应选择奇异方向**，通过 **熵最小化** 在测试时学习秩裁剪。 | 发现在不同任务间 **主导奇异分量** 会产生干扰，动态裁剪可减小任务间冲突。 | 多种 backbone 与多任务设置，几乎消除 fine‑tuned 与合并模型之间的性能差距 |
| **32** | STADE: Standard Deviation as a Pruning Metric | 在 **Wanda** 的理论基础上，提出 **STD‑based** 评估输入贡献的 **STADE** 裁剪方法，适用于 Wanda 不再最优的情形。 | 提供 **理论证明**，并在 **Llama**、**OPT** 上验证不同训练条件下两者的表现。 | 大模型裁剪实验 |
| **39** | Learnable cut flow for high energy physics | 将传统 **cut flow** 变为 **可微** 神经网络，支持 **并行/顺序** 两种切割策略并输出 **Learnable Importance** 进行特征重要性解释。 | 使用 mask‑based 损失保持数据形状；在 6 个人造数据集和真实 **diboson vs QCD** 数据上评估。 | 高能物理事件分类 |
| **42** | Efficient Verified Machine Unlearning For Distillation | 推出 **PURGE** 框架，在 **知识蒸馏** 场景下实现 **验证式忘记**，只需对受影响的学生子集进行局部再训练。 | 通过 **分区映射** 与 **增量多教师** 策略限制信息泄漏，理论上大幅加速忘记过程。 | 多数据集实验，保持学生准确率 |
| **43** | Niyama : Breaking the Silos of LLM Inference Serving | 设计 **QoS‑driven** 调度系统，实现 **细粒度延迟分类** 与 **动态分块**，在共享硬件上同时服务交互式与批处理工作负载。 | 通过 **Hybrid Prioritization** 与 **Selective Request Relegation** 提升 32% 吞吐，SLO 违规下降 10 倍。 | 实际 LLM 推理服务基准 |
| **44** | Benchmarking Ultra‑Low‑Power μNPUs | 首次对 **多款商用微控制器级 NPU** 进行统一、开源的 **量化模型** 基准，揭示硬件规格与真实性能的 **意外差距**。 | 构建模型编译流水线，支持 **int8** 量化跨平台比较。 | 多平台 μNPU 性能报告 |
| **54** | Quamba2: A Robust and Scalable Post‑training Quantization Framework for Selective State Space Models | 为 **Mamba** 系列 **State‑Space Models** 提供 **W4A8/W4A16** 等多种低位宽量化方案，兼顾 **输入通道保序** 与 **激活持久性**。 | 采用离线 **聚类+排序** 对线性递归输入进行 8‑bit 量化，保证计算不变性。 | 在
