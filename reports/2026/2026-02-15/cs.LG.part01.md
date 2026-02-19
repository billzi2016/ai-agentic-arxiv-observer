# 2026-02-15 · cs.LG · Part 1/1

> 论文数：43 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑15 cs.LG 研究动态报告  

**数据来源**：本报告基于 arXiv 2026‑02‑15 当日 cs.LG 类别的 43 篇论文标题与摘要。所有信息均严格引用摘要内容，未加入任何推测。  

---

## Ⅰ. 当日热点方向概览  

| 序号 | 主题 | 涉及论文（标题） | 关键技术/概念 |
|------|------|-------------------|--------------|
| 1 | **机器学习可学习性理论 & 信息结构** | 1 | 信息论层次、可表达性/可计算性/可学习性三属性 |
| 2 | **代码驱动的 AutoML 与多智能体** | 2 | 多智能体 iML、代码导向规划/模块化/可验证集成 |
| 3 | **强化学习在大语言模型 (LLM) 中的新范式** | 4、5、6、23、25、40、41、42、39、24 | RL‑token化、体验式 RL、量化 rollout、深度密集探索、批次大小调度、零样本 LTL、Uncertainty‑aware world model、STL Shield |
| 4 | **可学习的分词、位置编码与长上下文** | 4、13、26 | 强化学习分词、随机浮点采样 PE、All‑[MASK] 预测 |
| 5 | **高效训练与优化（量化、微分、批次调度、CUDA）** | 6、8、20、25、26、35、31、30 | Quantized rollout、常步长 SA、Penalty‑based QP 微分、功能尺度批次调度、MAGE、KernelBlaster、Radial‑VCReg、跨户 TL |
| 6 | **模型可解释性、可信赖性与安全** | 18、19、21、22、38、24 | 稀疏自编码器基准、ROAST、MoE 专业化正则、Prompt 攻击 LODO、Transformer 信任度、TS‑Haystack 长序列检索 |
| 7 | **领域特定生成模型与科学计算** | 7、9、16、17、12、3、11、15 | NP‑专用化学语言模型、KoopGen、神经 OT、物理约束 PointNet、UniST‑Pred、需求预测层次选择、EIDOS 时序预训练、熵退火的策略梯度 |
| 8 | **联邦/去中心化学习与能量感知** | 14、37、43 | 能量收集 DFL、DeepFusion 联邦 MoE、FedEMA‑Distill |
| 9 | **多智能体协同、代理化框架** | 2、29、34、27 | iML 多智能体代码框架、MAD 异常检测辩论、适应性群体提问、鲁棒多任务 Boosting |
| 10 | **评估基准、偏差与可持续服务** | 10、22、28、24 | S2SServiceBench 气候服务、Prompt 攻击 LODO、金融 LLM 偏差、TS‑Haystack 长时序检索 |

> **趋势解读**：  
> - **“代码 + 代理” 正在成为 AutoML 与 LLM 微调的主流范式**（iML、MAGE、KernelBlaster）。  
> - **RL 与 LLM 的深度耦合** 体现为从“RL‑tokenization”到“经验式 RL”再到“深度密集探索”，说明业界正尝试把 RL 细粒度地嵌入语言模型训练管线。  
> - **信息结构视角**（论文 1）为预测不同任务的可伸缩性提供了理论基准，呼应了大量工作对 **“可学习性层级”** 的关注。  
> - **高效训练** 方向（量化 rollout、功能尺度批次调度、CUDA‑knowledge‑base）在算力成本持续攀升的背景下呈现爆发。  
> - **安全/可信** 仍是焦点：从稀疏自编码器的基准检验到 Prompt 攻击的真实性评估，再到 Transformer 在关键行业的可靠性审查。  
> - **跨模态、跨任务基准**（S2SServiceBench、TS‑Haystack）突显“长上下文+多模态”需求正在成为模型评估的硬指标。

---

## Ⅱ. 细分方向与代表性工作  

### 1. 信息结构决定可学习性上限  
**论文**：*Why Code, Why Now: An Information-Theoretic Perspective on the Limits of Machine Learning*（[1]）  
**核心贡献**  
- 提出 **五层可学习性层级**，基于 **可表达性 (expressibility)、可计算性 (computability)、可学习性 (learnability)** 三属性构建层次。  
- 用形式化模板展示 **代码生成** 之所以在规模化时表现更可预测的根本原因：每个 token 都提供 **密集、局部、可验证的反馈**，而强化学习任务的反馈往往稀疏且层次化。  
- 实证分析表明 **任务在层级中的位置** 能比模型规模更好地预估 **尺度化效果**，挑战了“一味扩大模型即可解决所有问题”的观点。  

**影响**：为后续 **RL‑tokenization**、**经验式 RL** 等工作提供理论解释，也暗示 **任务分析**（而非盲目增模型）将在资源受限环境下更具价值。

---

### 2. 代码驱动的多智能体 AutoML  
**论文**：*A Multi‑Agent Framework for Code‑Guided, Modular, and Verifiable Automated Machine Learning*（[2]）  
**核心贡献**  
- **iML** 框架：① **Code‑Guided Planning**（通过自主经验分析生成可验证的蓝图），② **Code‑Modular Implementation**（把前处理与建模拆分为独立组件、通过严格接口契约约束），③ **Code‑Verifiable Integration**（动态合约验证与自我纠错）。  
- 在 **MLE‑BENCH** 与新建 **iML‑BENCH** 上实现 **85% 有效提交率**、**45% 奖牌率**，并在信息缺失情形下仍保持 **70% 成功率**。  

**关联工作**：与 **MAGE**（[26]）的注意力稀疏化、**KernelBlaster**（[35]）的记忆增强RL、以及 **iML** 对 **代码生成质量** 的关注形成呼应，显示 **“代码是可验证的中间表示”** 正在成为 AutoML 与 LLM 交叉的关键桥梁。

---  

### 3. 强化学习在 LLM 训练/推理中的新范式  

| 论文 | 主要创新 | 任务/实验 |
|------|----------|-----------|
| **[4] You Can Learn Tokenization End-to-End with Reinforcement Learning** | 用 **score‑function（REINFORCE）** 直接学习离散分词边界；引入 **时间折扣** 降低方差；在 1‑亿参数模型上超越 Straight‑Through 估计。 | Tokenization 改进 |
| **[5] Experiential Reinforcement Learning** | 引入 **经验‑反思‑巩固** 循环：模型先尝试 → 收到环境反馈 → 生成反思 → 再次尝试；只在训练阶段增加一次回合，推理时无额外成本。 | 稀疏奖励控制、工具使用推理 |
| **[6] QuRL: Efficient Reinforcement Learning with Quantized Rollout** | **量化 actor**（INT8/FP8）用于加速 rollout；**Adaptive Clipping Range (ACR)** 动态调节 clip；**Invariant scaling** 缓解权重更新微小导致的量化噪声。 | RLVR 训练加速 20%‑80% |
| **[23] Deep Dense Exploration (DDE)** | **Pivot‑driven resampling**：在失败轨迹中定位 *可恢复的深层 pivot*，在该 pivot 进行局部密集采样；通过 **dual‑stream 目标** 将全局策略学习与局部纠正解耦。 | 数学推理基准显著提升 |
| **[25] Fast Catch‑Up, Late Switching** | 基于 **功能尺度律 (FSL)** 推导 **最优批次大小调度**：对“难任务”保持小批次、在后期快速切换到大批次，实现 **fast catch‑up** 效应。实验覆盖 **1.1B 参数 LLM**。 | 训练效率理论与实证 |
| **[40] Adaptive Efficient Rollout Optimization (AERO)** | 在 **GRPO** 基础上使用 **自适应 rollout 采样、选择性拒绝、贝叶斯后验** 防止零优势死区；在相同 rollout 预算下 **≈48% 计算节省**，且不损失 Pass@8。 | LLM 对齐 RL |
| **[41] Zero‑Shot Instruction Following in RL via Structured LTL** | 把 **LTL 规范** 编码为 **布尔公式序列**；层次神经网络捕获逻辑结构并通过 **注意力** 推理子目标。 | 零样本任务执行 |
| **[42] WIMLE** | 将 **IMLE** 融入模型‑基 RL，学习 **多模态世界模型** 并通过 **ensemble+latent sampling** 估计不确定性；对**不确定的合成转移** 加权。 | 连续控制、样本效率提升 |
| **[39] Conformal Signal Temporal Logic Shield** | 将 **STL** 规范与 **在线共形预测** 结合，形成 **shield** 在执行时过滤不安全动作；对比规则‑based shield，提供更强鲁棒性。 | 航空控制（F‑16） |

**总体趋势**  
- **从“单步优化”→“经验/反思闭环”→“结构化逻辑推理”**，RL 正在逐层引入 *结构化信息*（经验、逻辑、时序约束）来降低稀疏奖励的学习难度。  
- **效率提升** 成为主流：量化 rollout、批次调度、适配式 rollout 策略、CUDA‑knowledge‑base（见下文）。  
- **安全性** 通过 **formal shield**（STL+Conformal）和 **结构化任务表示**（LTL）得到强化。

---  

### 4. 可学习的分词与位置编码  

| 论文 | 方法 | 关键实验 |
|------|------|----------|
| **[4]**（同上） | REINFORCE‑式 token 边界学习 | 1e8 参数模型上比 Straight‑Through 更好 |
| **[13] Position Encoding with Random Float Sampling (RFS)** | 用 **连续随机浮点** 取代离散位置索引；可直接植入 **Sinusoidal、RoPE、ALiBi** 等已有 PE。 | 在长度泛化任务和零‑shot 常识推理上均显著提升 |
| **[26] MAGE** | 利用 **All‑[MASK]** 第一步的注意力分布预测 KV 重要性，实现 **一次精确注意力** + 稀疏解码 | LongBench、Needle‑in‑a‑Haystack 上 3‑4× 加速且几乎无精度损失 |

**解读**：从 **离散分词→端到端 RL 学习** 再到 **连续位置编码**，研究者正尝试把 **“离散化”** 的硬编码搬到 **可微、可优化** 的训练流程中，以提升 **长上下文** 能力与 **算力利用率**。

---  

### 5. 高效训练与数值优化  

| 论文 | 目标 | 技术要点 |
|------|------|----------|
| **[6] QuRL** | 减少 RLVR rollout 开销 | 量化 actor、ACR、Invariant scaling |
| **[8] Steady‑State Behavior of Constant‑Stepsize SA** | 给定固定步长时提供 **非渐进** 的 **Wasserstein 与 Tail** 误差界 | 对 SGD、线性 SA、非线性收敛 SA 给出 **α^{1/2} log(1/α)** 级别界 |
| **[20] dXPP** | **黑盒 QP** 的微分 | 先解 QP，后对 **惩罚近似** 做隐式微分，只需求解 **小规模线性系统** |
| **[25] Fast Catch‑Up, Late Switching** | 批次大小调度理论 | 功能尺度律解释 **后期大批次** 的 “快速追赶” 现象 |
| **[26] MAGE** | KV 缓存稀疏化 | All‑[MASK] 注意力决定 KV 预算，单次精准注意力 |
| **[35] KernelBlaster** | CUDA 代码优化的 **记忆增强** RL | **Persistent CUDA Knowledge Base** + **profile‑guided 文本梯度**；在 KernelBench 各层次实现 1.4‑2.5× 加速 |
| **[31] Radial‑VCReg** | 进一步正则化自监督特征分布 | **径向 Gaussianization** 使特征范数匹配 χ 分布，提升信息熵 |
| **[30] DEL
