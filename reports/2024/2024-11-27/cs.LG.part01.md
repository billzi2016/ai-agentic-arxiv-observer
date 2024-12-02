# 2024-11-27 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑27 cs.LG 研究动态报告  
（共73篇论文，73 % 为公开预印本，全部严格依据摘要撰写，专有名词、模型、数据集保留原文）

---

## Ⅰ. 当日热点方向概览  

| 序号 | 主题 | 涉及论文（题号） |
|------|------|------------------|
| 1 | **大语言模型（LLM）与多模态/跨领域应用** | 4、16、18、22、26、42、57、61、62、70、71、72 |
| 2 | **强化学习（RL）在安全、资源调度、长程规划中的创新** | 8、15、17、25、48、66 |
| 3 | **隐私保护、差分隐私与联邦学习** | 3、30、56 |
| 4 | **多变量时间序列（MTS）分类与预测** | 5、7、27、37、41、42 |
| 5 | **神经算子与物理感知深度学习（科学计算）** | 6、40、67、68 |
| 6 | **可解释性、偏差与公平性** | 11、13、36、44、45、52、65 |
| 7 **模型压缩、加速与高效推理** | 9、21、29、32、49、50、69、70 |
| 8 **医学与健康的机器学习** | 14、22、38、39、55、60、73 |
| 9 **理论与训练动力学** | 12、20、31、44、63、71、72 |

下面分别对每一方向进行**共性概述**，随后**逐篇解读**亮点与技术细节；在每个方向的末尾给出**趋势与值得关注的研究路径**。

---

## Ⅱ. 大语言模型（LLM）与多模态/跨领域应用  

### 2.1 方向共性  

- **跨模态融合**：多篇工作将 **语言模型** 与 **视觉、时间序列、图像、结构化医学数据** 结合，利用 **Transformer** 或 **多模态编码器** 抽取语义信息。  
- **任务适配**：通过 **prompt engineering**（如 SCoTT 的 *Strategic Chain‑of‑Thought*）、**微调**（如 MM‑TSimTA、LLM‑ABBA）或 **模块化路由**（Cache‑Conditional MoE）实现特定领域任务（机器人导航、医学预后、图像解释等）。  
- **效率与可解释性**：面对 6G、移动端或资源受限环境，出现 **FastSwitch**、**Cache‑Conditional Experts**、**Split‑Learning for LLMs** 等系统层面的调度与缓存优化。  
- **安全/伦理**：**SEUF** 探索 MoE LLM 的“撤销学习”（unlearning），**Task‑Arithmetic 研究**把模型合并视作 **FedAvg**，提供理论保障。  

### 2.2 逐篇亮点  

| 号 | 论文标题 | 核心贡献 |
|----|----------|----------|
| 4 | **Regularized Multi‑LLMs Collaboration for Enhanced Score‑based Causal Discovery** | 将 **多个 LLM** 的输出用于 **因果图的得分函数**，提出 **Regularized Collaboration** 框架，以降低对人工先验知识的依赖。 |
| 16 | **Semantic Edge Computing and Semantic Communications in 6G Networks** | 综述 **SEC** 与 **SemCom**，并提出统一视角，强调 **LLM‑驱动的语义编码** 在 6G 实时边缘智能中的作用。 |
| 18 | **SCoTT: Strategic Chain‑of‑Thought Tasking for Wireless‑Aware Robot Navigation in Digital Twins** | 使用 **Vision‑Language Models (VLMs)** 通过 **Chain‑of‑Thought** 逐步分解无线约束路径规划，取得 **2 %** 接近最优路径增益并可加速 DP‑WA\* 62 % 计算。 |
| 22 | **Multimodal Integration of Longitudinal Noninvasive Diagnostics for Survival Prediction in Immunotherapy Using Deep Learning** | 提出 **MMTSimTA**（多模态 Transformer‑based Simple Temporal Attention），融合血液、用药、CT 体积信息，实现 **3‑12 月生存 AUC≈0.84‑0.81**，证明多模态时序融合的临床价值。 |
| 26 | **Large Models Enabled Ubiquitous Wireless Sensing** | 首次展示 **大型语言模型** 用于 **MIMO‑OFDM** 空间 CSI 预测，利用环境文字描述生成 **语义化 CSI**，为 5G/6G 频道估计提供新思路。 |
| 42 | **LLM‑ABBA: Understanding time series via symbolic approximation** | 将 **ABBA** 符号化方法嵌入 **LLM**，在 **UCR**、医学时间序列分类上取得 **SOTA**，并通过 **固定多边形链** 抑制符号漂移。 |
| 57 | **Cyber‑Attack Technique Classification Using Two‑Stage Trained Large Language Models** | 两阶段训练（先大规模增强数据，再专注主数据），在 **TRAM** 与 **MITRE ATT&CK** 上提升 **Macro‑F1 5‑9 pp**，展示 LLM 在安全情报文本分类的潜力。 |
| 61 | **SEUF: Is Unlearning One Expert Enough for Mixture‑of‑Experts LLMs?** | 通过 **专家归因 + Router Anchor Loss** 对 **MoE LLM** 进行定向“忘记”，实现 **5 %** 更好忘记率、**35 %** 效用提升，仅修改 **0.06 %** 参数。 |
| 62 | **Stratified Non‑Negative Tensor Factorization** | 将 **Stratified‑NMF** 扩展到张量，保留 **多模态层级结构**，在文本与图像上实现 **更低内存** 与 **可解释话题**。 |
| 70 | **Mixture of Cache‑Conditional Experts for Efficient Mobile Device Inference** | 在 **移动端** 仅缓存常用专家，用 **路由复用** 改善 **缓存局部性**，实现 **2×** 推理加速，保持 **Zero‑Training‑Cost**。 |
| 71 | **Multi‑Label Contrastive Learning : A Comprehensive Study** | 对 **多标签对比学习** 进行系统评估，发现 **监督对比损失** 在 **大标签集合** 上提升 **Macro‑F1**，并指出对 **小标签** 与 **排序指标** 的局限。 |
| 72 | **Differential learning kinetics govern the transition from memorization to generalization during in‑context learning** | 在小型 **Transformer** 上通过理论分析揭示 **记忆子电路** 与 **泛化子电路** 学习速率的差异，给出 **记忆标度律**，解释 ICL 出现的阈值与分布。 |

### 2.3 趋势与前瞻  

1. **Prompt‑Driven跨模态推理** 正快速向实际控制（机器人、无线路径）迁移，结合 **Chain‑of‑Thought** 与 **VLM** 成为新范式。  
2. **模型合并与撤销学习** 已从经验技巧转向 **联邦学习/优化理论**（Task‑Arithmetic ↔ FedAvg），未来可能出现 **统一的模型融合框架**。  
3. **资源受限推理**（FastSwitch、Cache‑Conditional MoE、Split‑Learning）显示 LLM 正在向 **边缘/移动** 渗透，后端调度与 KV‑cache 细粒度管理是关键技术点。  
4. **多模态时序预测**（MMTSimTA、LLM‑ABBA）证明 **符号化 + 语言模型** 能够从稀缺医学/工业数据中提取有用特征，值得在 **健康监测** 与 **工业 IoT** 继续深化。

---

## Ⅲ. 强化学习（RL）在安全、资源调度与长程规划  

### 3.1 方向共性  

- **安全/可靠性**：RL 与 **物理模型**（如电网功率流灵敏度）结合，形成 **Physics‑Guided RL**（PG‑RL），显著提升 **黑暗断电** 预防。  
- **公平／多目标**：在 **MORL** 中加入 **Lorenz dominance** 与 **λ‑Lorenz**，实现 **奖励分配公平**，并在 **大城市交通/规划** 中验证可扩展性。  
- **长期规划**：**神经‑符号归纳**（ABIL）将 **归纳推理 + 模仿学习** 融合，解决 **长时程任务** 的感知‑推理冲突。  
- **业务决策**：**动态定价**（Q‑Learning）和 **离线 RL**（R2PVI）展示 RL 在 **零售**、**机器人感知**、**离线数据** 场景中的应用价值。  

### 3.2 逐篇亮点  

| 号 | 论文标题 | 核心贡献 |
|----|----------|----------|
| 8 | **RL for Mitigating Cascading Failures: Targeted Exploration via Sensitivity Factors** | **PG‑RL** 利用 **功率流灵敏度** 引导探索，实时线切换策略在 **Grid2Op** 评测中显著降低黑客断电概率。 |
| 15 | **Scalable Multi‑Objective Reinforcement Learning with Fairness Guarantees using Lorenz Dominance** | 引入 **Lorenz dominance**（公平支配）与 **λ‑Lorenz**，在 **西安、阿姆
