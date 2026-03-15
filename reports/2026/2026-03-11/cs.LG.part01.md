# 2026-03-11 · cs.LG · Part 1/1

> 论文数：119 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑11  cs.LG  当日研究动态报告（第 1/1 部分，共 119 篇）**  
（所有专有名词、模型、数据集、方法名称均保留原文，未出现的内容严格不写入；以下内容全部基于各篇摘要）

---

## 一、热点方向总览

| 方向 | 代表性论文（序号） | 主要技术趋势 |
|------|-------------------|--------------|
| **大语言模型 (LLM) 与图/结构化数据的深度融合** | 2、118、73、74、9、65、109 | 参数高效的结构注入（GaLoRA、GNN‑as‑Judge）、稀疏 MoE 路由可解释性（Task‑Conditioned Routing Signatures、Binary Routing in MLPs）、层级共享递归（SCORE） |
| **生成模型的训练稳健性与效率** | 10、11、31、36、69、75、100、101、102 | 方差感知自适应权重、基于 RL 的图流学习、Wasserstein 梯度流（Gradient Flow Drifting）、一键采样的流模型（Riemannian MeanFlow）、高维格点量化（Leech Lattice VQ） |
| **因果推断、潜在混淆与概念图** | 1、8、27、71、73、74、11、68 | Copula‑ResLogit 通过深度残差捕获隐藏混淆；稀疏自编码器 + DAG 学习得到 Causal Concept Graphs；跨市场有向二部图用于结构化特征筛选 |
| **金融与经济时间序列预测** | 3、22、23、41、42、44、85、101 | 基于 LLM 的 regime‑aware in‑context 学习、世界模型式电池老化预测、UAV‑MARL 医疗物流、极端事件动力学感知、时空需求预测、对抗样本防御、Jailbreak 成功率尺度律 |
| **优化/训练调度新方法** | 4、9、25、65、109、30、46、51、52、55、66、71、81、86 | 学习率调度形状搜索、MoE 专家‑注意力比例的扩展 scaling law、共享残差递归（SCORE）、二值路由解释、非线性 Query、硬件‑感知集成、稀疏 RL 基准、Ergodicity ↔ RL、Hessian‑aware调度、模型‑参数‑资源三元协同 |
| **联邦学习与极端非 IID 场景** | 7、18、40、63、64、96、119 | FairFAL 的类‑公平采样、Prompt‑free Diffusion Unlearning、Sign‑Prioritized FL、RIS‑辅助安全检测、LEO‑NTN Beam Management、统计特征条件的客户端‑条件 FL、FedACT 多任务调度 |
| **时空/非局部算子学习与降维** | 6、14、19、20、33、38、54、70、84、95、108 | 数据驱动积分核、双维度压缩数据蒸馏 (STeMDist)、多分辨率 ConvLSTM 堆叠、肌肉协同约束的仿真、异常检测可解释性、机器学习工作流语法、分层天气‑导向建筑能耗、神经场热成像、视频 ViT 机制、稀疏序列建模、BCI 合成数据 |
| **可靠性、鲁棒性与不确定性评估** | 13、17、37、39、44、57、58、60、70、78、93、106、111 | LLM 偏差校正与审计（PP‑LUCB）、FP4‑量化均值偏置消除、贝叶斯 Dropout vs Conformal、CUPID 统一不确定性插件、随机平滑防对抗、KDE‑驱动成员泄露风险、谱风险控制（RAD）、测试时间排序库（Scorio）、神经场逆解、跨气候模型迁移、教师引导 OOD、离线安全呼吸、癫痫控制 |
| **跨学科应用（生物、医学、材料、能源等）** | 5、13、15、16、21、24、26、28、29、32、34、35、43、45、47、48、49、50、56、62、68、73、79、80、82、87、92、94、97、98、99、103、104、105、107、110、112、113、114、115、116、117、118、121‑124… | 蛋白质语言模型采样、服务系统文本评估、健康指标时序对齐、广义高斯混合过程、内在维度估计、长度膨胀控制、调度强化学习、Riemannian VAE for BCI, Transformer‑ based 统计推断, 条件期望奖励, MHD 代理模型, 对抗示例证明, 蛋白质 Counterfactual, 冷启动核‑合成, 大气校正框架, 基因型‑表型合成, 超球面 VAE 防崩塌, 软件安全 LLM 基准, 跨物种电生理‑转录组映射, 图‑Token 化, 量子 CNN, 高阶模组注意力, 持续预训练嵌入式代码, 亨廷顿病 ASR, 可微相平衡, 时序调度 ASR, 单分子定位显微, 客户端‑条件 FL, 重尾 PCA, Langevin 动力学稳健性, 逆向概率 RL, 多语言金融欺诈, 抗生素处方 RL 环境, 费用‑感知特征获取, 离线 RL 呼吸机安全, 蛋白质二级结构 GP‑GP, BCI 合成整体综述… |

> **整体趋势**  
> 1. **LLM + 图结构** 正在快速转向 **参数高效**（LoRA、GaLoRA、GNN‑as‑Judge）和 **可解释路由**（Causal Concept Graph、Task‑Conditioned Routing Signatures）。  
> 2. **生成模型训练** 关注 **方差均衡**（Diffusion 训练权重）、**动态流场**（梯度流、MeanFlow）以及 **硬件友好量化**（Leech Lattice VQ、FP4‑Mean‑Bias）。  
> 3. **因果建模** 与 **潜在混淆检测** 正在利用 **深度残差 + Copula** 与 **稀疏自动编码器 + DAG 学习** 的组合实现可解释性。  
> 4. **联邦学习** 在 **极端非 IID & 类别不平衡** 场景下通过 **自适应公平采样**、**信号重要性调度** 与 **多任务调度器** 等手段提升鲁棒性。  
> 5. **时空大模型** 趋向 **双向压缩**（STeMDist）和 **多尺度集成**（多分辨率 ConvLSTM），并结合 **物理约束**（World‑Model 电池、MHD 回归、热成像）实现更高的可解释性与预测可信度。  
> 6. **不确定性、可靠性** 评估工具链日趋成熟：从 **Conformal Prediction**、**Monte‑Carlo Dropout** 到 **谱风险控制** 与 **软硬件协同的安全 RLHF**，形成完整的 **安全‑可解释‑可部署** 生态。

---

## 二、代表性工作详解（按方向分组）

### 1. 大语言模型与图结构化数据的深度融合  

| 论文序号 | 题目 | 核心贡献 | 方法要点 | 任务/数据 |
|---------|------|----------|----------|-----------|
| **2** | **GaLoRA: Parameter‑Efficient Graph‑Aware LLMs for Node Classification** | 首次在 LLM 中 **只使用 0.24% 参数** 即实现与 SOTA 相当的节点分类性能 | 采用 **LoRA** 在 LLM 的内部层注入结构信息；在 Text‑Attributed Graph (TAG) 上进行 **结构‑文本联合学习** | 三个真实 TAG 数据集（社交网络、引用图、推荐系统） |
| **118** | **GNN‑as‑Judge: Unleashing the Power of LLMs for Graph Learning with GNN Feedback** | 通过 **GNN 生成可信伪标签** 并在低资源下提升 LLM 预测质量 | 1) 受影响的未标记节点筛选 2) LLM 与 GNN 之间的 **一致/不一致** 进行标签融合 3) 基于弱监督的 LLM 微调 | 多个 TAG 基准，突出在 **极少标注** 情况下的提升 |
| **73** | **Graph Tokenization for Bridging Graphs and Transformers** | 将 **可逆图序列化 + BPE** 直接转化为 Transformer 可接受的 token 序列，兼容 BERT 等预训练模型 | 序列化过程受 **子结构全局统计** 引导，使常出现的子结构被 BPE 合并为语义 token | 14 个图基准（化学、社交、知识图谱），取得 SOTA |
| **74** | **Task‑Conditioned Routing Signatures in Sparse Mixture‑of‑Experts Transformers** | 定义 **routing signatures**（专家激活向量），展示同任务 prompts 的签名高度相似，证明 MoE 路由具 **任务感知结构** | 在 OLMoE‑1B‑7B‑Instruct 上统计激活，层间相似度分析，使用 logistic regression 完成 4‑类任务分类 92%+ | 任务分类实验验证 |
| **9** | **Optimal Expert‑Attention Allocation in Mixture‑of‑Experts** | 提出 **专家‑注意力 compute 比例 r** 的 **扩展 scaling law**，并给出闭式公式指导在固定 FLOPs 下的 **r\*** 分配 | 大规模 GPT‑style MoE Transformer 实验，验证 **power‑law** 与 **稀疏度** 的交互 | 为 MoE 模型设计提供 “Chinchilla‑plus‑MoE” 框架 |
| **65** | **The Discrete Charm of the MLP: Binary Routing of Continuous Signals in Transformer Feed‑Forward Layers** | 揭示 **MLP 层内部二值路由**：少数 **“默认‑ON”** 神经元与 **异常处理 neuron** 决定 token 是否需非线性计算 | 在 GPT‑2 Small 中定位 7 个共识 neuron、1 个异常 neuron，层级路由进化分析 | 通过消融实验量化路由对 perplexity 的影响 |
| **109** | **Beyond Linearity in Attention Projections: The Case for Nonlinear Queries** | 将 **Query 投影** 替换为 **线性 + 小瓶颈 MLP**（非线性残差），显著提升验证 loss 与 perplexity | 在 GPT‑3‑style 小模型上实验，参数仅比基线多 12.5% 但性能提升 6%+ | 证明 Attention 投影不必线性，可加入轻量非线性提升表现 |

**趋势解读**  
- **参数高效**：GaLoRA、LoRA‑style 结构注入、Sparse‑MoE 共享专家显著降低训练/推理成本。  
- **可解释路由**：Task‑Conditioned Routing Signatures、Binary Routing 为 **条件计算的可解释性** 提供量化工具，指向未来“路由‑调度+解释”一体化方向。  
- **跨模态 token 化**（Graph Tokenization）为 **LLM** 探索 **非文本**（图、分子、代码）提供统一入口。

---

### 2. 生成模型的训练稳健性与效率  

| 序号 | 题目 | 关键技术 | 训练/推理收益 | 实验数据 |
|------|------|----------|---------------|----------|
| **10** | **Variance‑Aware Adaptive Weighting for Diffusion Model Training** | 动态调整 **噪声层 loss 权重** 依据 **log‑SNR 的方差分布** | 在 CIFAR‑10/100 上 **降低 FID**，并显著 **减少随机种子间的性能波动** | Diffusion 网络 50 步训练 |
| **11** | **Graph‑GRPO: Training Graph Flow Models with Reinforcement
