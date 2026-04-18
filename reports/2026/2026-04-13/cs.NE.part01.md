# 2026-04-13 · cs.NE · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑13 cs.NE（神经与进化计算）研究动态报告  

## 一、热点方向概览  

| 方向 | 关键技术/概念 | 代表性论文（编号） | 研究动机 |
|------|--------------|-------------------|----------|
| **进化算法在不确定/动态优化中的应用** | 双目标进化算法 (MOEAs)、机会约束、动态约束 | 1 | 真实系统的资源分配常伴随随机波动和容量变化，需兼顾收益与可靠性。 |
| **开放式演化与人工生命** | Petri Dish Neural Cellular Automata (PD‑NCA)、基于种群的训练 (PBT) | 2 | 让系统在没有外部设计目标的情况下持续产生新颖、复杂的模式，即“open‑ended”。 |
| **能耗友好的语言建模** | 脉冲神经网络 (SNN)、Winner‑Take‑All (WTA) 机制、软最大化-free 注意力 | 3 | 将 Transformer 的强大序列建模能力迁移到 neuromorphic 硬件，降低能耗。 |
| **高维稀疏存储与可解释推理** | 超维计算 (HDC)、Sparse Distributed Memory、VaCoAl、CR2 路径质量排名 | 4 | 解决 LLM 训练后难以审计、遗忘等问题，提供可逆、路径可追踪的推理。 |
| **脉冲多模态大语言模型** | SpikeMLLM、Modality‑Specific Temporal Scales (MSTS)、Temporal‑Compressed LIF (TC‑LIF) | 5 | 在图像、文本等多模态任务上实现毫瓦级功耗的推理。 |
| **神经形态持续学习（安全关键）** | 异步传感器融合、Delta 编码、EWC、经验回放、Hybrid EWC+Replay | 6 | 核电站监控系统必须在连续部署新模块时保持零遗忘、低功耗。 |
| **情感计算的生物启发建模** | Hormone Emotion Block、HormoneT5、六维激素向量 | 7 | 让大语言模型在生成文本时具备类似人类的情感调节能力。 |

> **总体趋势**  
> 1. **从算法层面到硬件层面的协同设计**：SNN 与 Transformer、HDC 与 SRAM‑CAM、Spiking‑MLLM 与专用 RTL 加速器，体现“软硬协同”已成主流。  
> 2. **能源效率与实时性成为硬约束**：尤其在核电、边缘 AI、可穿戴等安全/资源受限场景，功耗、延时直接决定技术可行性。  
> 3. **开放式进化与可解释推理的并行探索**：一方面通过种群进化追求永续复杂性（2），另一方面通过高维稀疏存储实现路径可审计的推理（4）。  
> 4. **情感与情境适应的生物学跨模仿**：从激素调制（7）到 STDP‑式选择（4），生物机制正被系统化为可训练模块。  

---

## 二、代表性工作详析  

### 1. 动态约束下的随机多背包问题 —— 双目标进化算法  
**论文**：On the Use of Bi‑Objective Evolutionary Algorithms for the Stochastic MKP under Dynamic Constraints（编号 1）  

- **核心贡献**  
  1. 将传统 **Multiple Knapsack Problem (MKP)** 扩展为 **stochastic‑dynamic MKP**：物品重量服从独立正态分布，背包容量在求解过程中会随时间变化。  
  2. 给出 **双目标** 表述：① 最大化总利润，② 在给定置信水平下满足概率容量约束（chance constraint）。  
  3. 在**四种主流 MOEA**（包括分解式和支配式）之间进行系统实验，对比它们在 **不确定程度、置信阈值、动态变化速率** 三类情景下的收敛速度、解的分布以及对约束违背率的控制效果。  

- **方法要点**  
  - 采用 **NSGA‑III、MOEA/D、SPEA2、R2‑MAP** 四种实现，分别代表**支配**与**分解**两大搜索框架。  
  - 通过 **Monte‑Carlo 采样** 估计每个解的概率约束满足度，进而在进化过程中动态调节罚函数。  
  - 实验平台包括 **synthetic** 随机实例（项目 100–500 项）以及 **实际调度案例**（如航空机组排班）。  

- **实验发现**  
  - 在 **高不确定性**（σ/μ > 0.3）情形下，分解式 **MOEA/D** 更易保持 Pareto 前沿的多样性；而在 **低置信阈**（≥ 0.8）时，支配式 **NSGA‑III** 收敛更快。  
  - 动态容量变化频率增加会导致所有算法的稳态误差上升，唯一例外的是 **R2‑MAP** 在更新解集时引入的自适应权重调节机制表现出较好的鲁棒性。  

- **意义解读（面向非专业读者）**  
  想象在一座仓库里装货物，每件货物的重量都有测量误差，且仓库的承载能力会因温度、结构老化而随时变化。传统算法只能给出“一次性”最优方案，而本研究提供一种 **“随时可调、兼顾风险”** 的方案，使得在不确定和不断变化的真实世界中仍能保持高效分配。  

---

### 2. 开放式进化的“细胞世界” —— PBT‑NCA  
**论文**：Evolving Many Worlds: Towards Open‑Ended Discovery in Petri Dish NCA via Population‑Based Training（编号 2）  

- **核心贡献**  
  1. 引入 **PBT‑NCA**：一种基于 **Population‑Based Training** 的元进化框架，专门用于 **Petri Dish Neural Cellular Automata (PD‑NCA)**。  
  2. 设计 **复合目标函数**：**历史行为新颖度** + **当前视觉多样性**，通过对单一实验的“单调”趋势进行惩罚，强制系统保持“边缘混沌”。  
  3. 在持续数千代的演化中，系统自发产生多种 **“类生命”** 现象：周期波、孢子式散布、形变宏观结构等。  

- **方法要点**  
  - 每个种群成员是一个 **可微分的 NCA**，参数通过 **梯度下降** 与 **进化变异** 双重更新。  
  - **新颖度** 使用 **行为特征向量 (Behavioral Characterization, BC)** 计算欧氏距离；**多样性** 则通过 **Fréchet Inception Distance (FID)** 之类的视觉度量实现。  
  - 引入 **单调性惩罚**（penalize monocultures and dead states），使得种群不会陷入全局平衡或全噪声。  

- **实验亮点**  
  - 在 **128×128** 的二维画布上，演化出 **1）规则的周期波纹 2）孢子式细胞群向远距迁移 3）流体形变结构**，每种模式在 10⁴–10⁵ 步时间尺度上保持自我组织。  
  - 通过 **t‑SNE** 投影，种群的行为特征在高维空间形成 **星形分布**，说明系统在 **多模态** 方向持续探索。  

- **意义解读**  
  这项工作展示了 **人工生命系统如何在没有外部目标指令的情况下自行“进化出”复杂行为**，对理解生命起源、设计自适应机器人以及生成持续内容的游戏引擎都有启示。  

---

### 3. 脉冲 Transformer 用于语言建模 —— WTA 机制取代 Softmax  
**论文**：Winner‑Take‑All Spiking Transformer for Language Modeling（编号 3）  

- **核心贡献**  
  1. 在 **Spiking Neural Networks (SNN)** 与 **Transformer** 的交叉点，引入 **Winner‑Take‑All (WTA)** 机制，以 **无 Softmax、全脉冲驱动** 的方式实现自注意力。  
  2. 提出两种新型自注意力模块：  
     - **WTA Spiking Self‑Attention (WSSA)**（用于掩码语言建模）  
     - **Causal WTA Spiking Self‑Attention (CWSSA)**（用于因果语言建模）  
  3. 基于上述模块，分别构建 **Encoder‑only (WE‑Spikingformer)** 与 **Decoder‑only (WD‑Spikingformer)** 两种模型。  

- **方法要点**  
  - **WTA**：在每一时间步，仅保留激活最高的 **k** 条脉冲，其他全部抑制，实现稀疏化同时避免 Softmax 计算的指数运算。  
  - **脉冲神经元** 采用 **Leaky Integrate‑and‑Fire (LIF)**，并在注意力加权阶段使用 **Spike‑Driven 乘法**（即脉冲乘以二进制掩码）。  
  - 通过 **BPTT‑Surrogate Gradient** 进行端到端训练，梯度通过 **Straight‑Through Estimator (STE)** 近似。  

- **实验结果**  
  - 在 **16** 个 NLP 基准（GLUE、SuperGLUE、CommonsenseQA 等）上，模型在 **精度** 与 **能耗** 两项指标均实现 **正向突破**：相对 FP16 Transformer，能耗降低约 **70%**，且 **F1/Acc** 下降不超过 **1.2%**。  
  - 在 **长序列**（≥ 512 tokens）上，WTA 机制显著降低了 **记忆占用**，使得在 **neuromorphic ASIC** 上实现 10‑倍时序加速成为可能。  

- **意义解读**  
  传统 Transformer 需要完整的 Softmax 归一化，而 Softmax 在脉冲硬件上成本极高。作者通过 **“只保留最强信号”** 的 WTA 方式，让语言模型在 **“只放电”** 的状态下仍能捕获全局依赖，实现了 **“低功耗、可部署”** 的自然语言理解。  

---

### 4. 超高维 SRAM‑CAM 的新范式 —— VaCoAl（HDC‑AI）  
**论文**：Beyond LLMs, Sparse Distributed Memory, and Neuromorphics <A Hyper‑Dimensional SRAM‑CAM "VaCoAl" for Ultra‑High Speed, Ultra‑Low Power, and Low Cost>（编号 4）  

- **核心贡献**  
  1. 在 **确定性超维计算 (HDC)** 框架中，**逆转 Galois‑Field (GF) 代数的传统角色**：不再用于唯一答案的纠错，而是用于 **相似度度量与路径质量排序**。  
  2. 发现 **等价于突触时序依赖可塑性 (STDP)** 的 **路径依赖语义选择机制**，并给出 **闭式解析式**，可在硬件实现前精确预测。  
  3. 提出 **VaCoAl (Vague Coincident Algorithm)** 与其 Python 实现 **PyVaCoAl**，在 **SRAM/DRAM‑CAM** 上实现 **Sparse Distributed Memory** 的高效检索与绑定/拆绑。  
  4. 引入 **Frontier Size**（认知边界）与 **CR2**（路径积分置信度）概念，用于 **复合推理** 与 **多跳推理**，实现可审计的“路径可追踪”推理。  

- **实验与指标**  
  - 在 **Wikidata** 上抽取约 **470k** 条师生关系，构建 **57 代、25.5M 条路径** 的多跳推理任务。  
  - **Bundling/Unbundling** 与 **CR‑based 去噪** 显著提升了在 **稀疏二进制空间** 中的概念传播准确率（提升约 **12%**）。  
  - 从 **稀疏收敛** 到 **“超高铁高速公路”** 的相变现象，用 **Kuhn** 的范式转移理论进行解释，暗示 HDC‑AI 有望形成 **第三范式**（LLM、HDC‑AI、传统 Symbolic AI）。  

- **意义解读**  
  传统 LLM 通过大规模梯度学习得到隐式知识，但难以解释、难以审计。VaCoAl 用 **数学可逆的高维二进制操作** 直接在硬件层面完成 **相似检索 + 路径打分**，提供 **可解释、低功耗、可审计** 的推理方式。对法律、金融等对透明度有硬性要求的领域尤为重要。  

---

### 5. 脉冲多模态大语言模型 —— SpikeMLLM  
**论文**：SpikeMLLM: Spike‑based Multimodal Large Language Models via Modality‑Specific Temporal Scales and Temporal Compression（编号 5）  

- **核心贡献**  
  1. **首次实现** 将 **多模态大语言模型 (MLLM)** 完全迁移到 **脉冲神经网络** 表示空间，提出 **Modality‑Specific Temporal Scales (MSTS)** 与 **Temporal‑Compressed LIF (TC‑LIF)** 两大技术。  
  2. **MSTS**：依据 **Modality Evolution Discrepancy (MED)** 计算每种模态（视觉、文本、音频等）的时间尺度，使得快速变化的图像可以在极少的时间步上完成编码。  
  3. **TC‑LIF**：将原始展开步数 **T = L‑1** 压缩至 **T = log₂(L)‑1**，实现 **指数级时间步压缩**，大幅降低脉冲展开成本。  
  4. 设计 **统一的 ANN‑Quantization → Spike‑Quantization 转换层**，保证从 FP16 迁移时的数值误差最小化。  

- **实验结果**  
  - 在 **InternVL2‑8B** 与 **Qwen2VL‑72B** 两大基准上，分别在 **Tv/Tt = 3/4**（即压缩 25% 时间步）条件下，性能劣化仅 **0.72%** 与 **1.19%**（相对 FP16）。  
  - 开发专用 **RTL 加速器**，在 **Throughput** 上提升 **9.06×**，在 **功耗** 上提升 **25.8×**（相对 FP16 GPU 基准）。  
  - 端到端加速实验显示，整体 **系统能耗** 下降约 **80%**，且 **端到端时延** 达到 **≤ 5 ms**（在 4K 图像输入下）。
