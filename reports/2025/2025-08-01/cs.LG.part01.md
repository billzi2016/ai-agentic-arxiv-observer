# 2025-08-01 · cs.LG · Part 1/1

> 论文数：72 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑01 cs.LG 研究动态报告  
**全篇采用中文，严格依据摘要内容，禁止虚构信息。**  
报告按 **热点方向 → 代表性工作 → 新颖方法 → 未来趋势** 四层结构展开，并在每篇论文后列出核心贡献、方法要点、实验对象/应用场景。  

---

## 一、热点方向概览  

| 序号 | 方向 | 包含的论文 (标题 ID) | 关键技术关键词 |
|------|------|----------------------|------------------|
| Ⅰ | **大模型高效微调、校准与自监督推理** | 1、2、13、43、45、52、54、68、71 | LoRA、Khatri‑Rao Product、Label Smoothing、Co‑rewarding、Adacc、SaHa、VAULT、LKS、MoSSDA |
| Ⅱ | **图结构学习‑OOD/异常检测 & 解释** | 5、8、9、16、17、30、36、57、58 | GOODFormer、BOOD、SGPC、CoLL、CMUCL、DP‑DGAD、NeGPR、Edge Gradients、CoSER |
| Ⅲ | **强化学习在教学、交互与防御中的决策优化** | 3、10、27、58 | 多臂/上下文 Bandit、Proximal Policy Optimization、Drone Swarm Defense、CoSER |
| Ⅳ | **科学计算与物理驱动的机器学习** | 4、21、25、28、31、41、60、61、66、70 | 逆向工程‑Genetic Opt、MACE/SchNet/Allegro、SV‑SNN、DINOZAUR、GDFM‑GAN、量子‑VQC 编码、GPTQ‑Babai、Flow‑Matching、几何深度学习、XFMNet |
| Ⅴ | **时间序列、预测与不确定性量化** | 14、26、31、45、61、70、72 | ResE‑BiLSTM、KFS、GDFM‑GAN、Self‑aware Hard Negative Sampling、Flow‑Matching、XFMNet、MGSTC |
| Ⅵ | **医疗/健康大数据分析** | 23、29、42、62 | 病人相似图、连续潜在轨迹、解释型 CGPA 预测、学生压力监测 |
| Ⅶ | **数据生成、合成与隐私** | 8、15、37、38、39、40、47、48、53、55、57、61、64、70、71 | BOOD、ctdGAN、MOSTLY AI SDK、Adaptive Sampling、Feature Space Density、DDAE、小样本分类、PGNNIV、MORPHEUS、v‑PuNNs、Edge Gradients、Flow‑Matching、ZetA、XFMNet、MoSSDA |
| Ⅷ | **模型压缩、能效与硬件友好优化** | 43、49、55、60、64、71 | Adacc、Phantom Parallel、v‑PuNNs、GPTQ‑Babai、ZetA、MoSSDA |
| Ⅸ | **知识图谱、推荐与业务智能** | 12、23、46、50、63、69 | ExeKGLib、SBSCGM、U2QT、FinKario、BUS、Hat‑DFed |
| X | **多模态与跨域学习** | 24、45、53、59、65 | IAMAP、SaHa、MORPHEUS、FGBench、ECGTwin |
| XI | **算法理论与通用优化** | 11、18、20、56、60、66 | 双适应自适应 regret、延迟反馈 bandit、可解释模型定义、可调多保真贝叶斯优化、量化等价、几何深度学习 |  

> **总体趋势**：  
> 1. **PEFT 与模型校准**继续深化，出现利用 **Khatri‑Rao Product**（KRAdapter）提升有效秩的方案。  
> 2. **自监督与对抗生成**在 LLM 推理、图异常检测、合成数据方面取得突破（Co‑rewarding、SaHa、VAULT）。  
> 3. **图神经网络的 OOD 泛化** 和 **可解释性** 成为热点，出现 **GOODFormer、SGPC、Edge‑Gradients** 等模块化设计。  
> 4. **Physics‑informed & operator learning** 方向出现 **SV‑SNN、DINOZAUR、Flow‑Matching** 等新框架，旨在解决高频 PDE、量子模型、时间序列不确定性。  
> 5. **全链路系统效率**（内存‑计算‑能耗）不断优化，**Adacc、Phantom Parallel、ZetA** 等方法在大模型训练/推理阶段显著降低资源消耗。  
> 6. **跨模态与多源知识图谱** 在金融、遥感、医疗等业务场景落地，体现了 **LLM‑驱动检索增强** 与 **结构化图谱** 的结合。  

---

## 二、代表性工作（按方向细分）

### Ⅰ. 大模型高效微调 & 校准  

| ID | 标题 | 核心贡献 | 方法亮点 | 实验规模/任务 |
|----|------|----------|----------|----------------|
| 1 | **Towards Higher Effective Rank in Parameter‑efficient Fine‑tuning using Khatri–Rao Product** | 首次量化全秩 PEFT 与低秩 PEFT（LoRA）差距，提出 **KRAdapter** 利用 Khatri‑Rao 乘积实现高有效秩的权重更新。 | 保持 LoRA 的内存/计算优势；在 1B 视觉‑语言模型、8B 大语言模型上提升未见常识推理任务表现。 | 视觉‑语言、LLM 微调（1‑8B 参数） |
| 2 | **Calibrated Language Models and How to Find Them with Label Smoothing** | 发现 **指令微调后 LLM 校准显著下降**，提出基于 **Label Smoothing** 的 SFT 方案并给出 **跨词表大小的理论解释**。 | 设计自定义 kernel 降低交叉熵计算的显存占用；实验验证在大词表 LLM（LV‑LLMs）上平滑效能受限。 | 多种开源 LLM，指令微调后 |
| 13 | **Co‑rewarding: Stable Self‑supervised RL for Eliciting Reasoning in Large Language Models** | 提出 **Co‑rewarding‑I**（对比语义一致性）与 **Co‑rewarding‑II**（慢更新教师自蒸馏）两种自监督 RL 框架，显著提升数学推理基准。 | 对比式奖励降低“self‑consistent illusion”导致的训练崩溃；在 Llama‑3.2‑3B‑Instruct 上+7.49%；接近有标签 RLVR。 | GSM8K、数学推理基准 |
| 43 | **Adacc: An Adaptive Framework Unifying Compression and Activation Recomputation for LLM Training** | 首个 **张量级自适应策略** 同时决定 **压缩、保持、重算**，通过层级压缩算法与 MILP 调度实现 1.01‑1.37× 训练吞吐提升。 | 细粒度激活特征分析、动态更新策略；兼顾训练精度。 | 各类 LLM 训练 |
| 45 | **From Generator to Embedder: Harnessing Innate Abilities of Multimodal LLMs via Building Zero‑Shot Discriminative Embedding Model** | 零-shot 多模态嵌入，通过 **层次化提示 + Self‑aware Hard Negative Sampling (SaHa)** 替代大规模对比预训练。 | 只用少量数据即达 Massive Multimodal Embedding Benchmark，显著降低硬负例污染。 | 多模态检索 |
| 52 | **VAULT: Vigilant Adversarial Updates via LLM‑Driven Retrieval‑Augmented Generation for NLI** | 完全自动 **检索‑生成‑再训练** 流水线，使用 BGE+BM25 取样，LLM 生成对抗假设并经 Ensemble 验证。 | 在 SNLI、ANLI、MultiNLI 上分别提升 4.12%、5.91%、17.32% 以上。 | NLI 模型鲁棒性 |
| 54 | **Optimal Scheduling Algorithms for LLM Inference: Theory and Practice** | 提出 **RAD**（资源感知动态）调度器实现最优 tiling 与动态资源分配，理论证明吞吐最优；进一步的 **SLAI** 兼顾 TTFT 与 TBT 目标。 | 在 Mistral‑7B 上 53% TTFT 中位数下降，容量提升 26%。 | LLM 推理服务 |
| 68 | **Latent Knowledge Scalpel: Precise and Massive Knowledge Editing for Large Language Models** | 使用 **轻量超网络** 对 LLM 隐空间实体进行 **大规模编辑**（一次 10k 条目），保持通用能力。 | 与 Llama‑2、Mistral 实验验证编辑效果与模型保持。 | LLM 知识编辑 |
| 71 | **MoSSDA: A Semi‑Supervised Domain Adaptation Framework for Multivariate Time‑Series Classification using Momentum Encoder** | 两步 **Momentum Encoder + Mixup‑Enhanced Positive Contrastive** 框架，在多变量时间序列跨域任务中实现 SOTA。 | 将特征提取与对比学习解耦，显著提升少量目标标签情形。 | 6 大数据集，多种 backbone |

> **共性**：这些工作均聚焦 **提升大模型的效率、可校准性或自监督学习能力**，方法上既有 **数学层面的理论分析**（如 label smoothing 对隐藏层/词表大小的影响），也有 **系统层面的软硬件协同**（Adacc、RAD、Phantom Parallel）。

### Ⅱ. 图结构学习‑OOD/异常检测 & 解释  

| ID | 标题 | 核心贡献 | 方法亮点 | 实验/数据 |
|----|------|----------|----------|------------|
| 5 | **Invariant Graph Transformer for Out‑of‑Distribution Generalization** | 第一次把 **信息论熵引导的子图解耦** 与 **动态图子图 Positional‑Structural Encoder** 结合，用于 OOD 图任务。 | GOODFormer 三模块协同：子图分离、演化编码、Invariant Learning。 | 多项基准 OOD 图数据 |
| 8 | **BOOD: Boundary‑based Out‑Of‑Distribution Data Generation** | 使用 **扩散模型** 从 ID 特征的 **决策边界附近** 生成 OOD 图像，显著降低 CIFAR‑100 FPR95、提升 AUROC。 | 先学习文本‑条件特征空间，再跨边界扰动。 | CIFAR‑100 OOD 检测 |
| 9 | **Sheaf Graph Neural Networks via PAC‑Bayes Spectral Optimization** | 引入 **SGPC**：Sheaf 消息传递 + Optimal‑Transport 升维 + Variance‑Reduced Diffusion + PAC‑Bayes 正则。 | 提供 **置信区间**、线性复杂度训练。 | 9 条同质/异质图 |
| 16 | **Court of LLMs: Evidence‑Augmented Generation via Multi‑LLM Collaboration for Text‑Attributed Graph Anomaly Detection** | 将 **多 LLM 协作** 提取文本证据，配合 **Gating‑GNN** 融合高阶结构，实现 TAG 异常检测 13.37% AP 提升。 | 证据生成 + 可解释理由。 | 两套 TAG 基准 |
| 17 | **Text‑Attributed Graph Anomaly Detection via Multi‑Scale Cross‑ and Uni‑Modal Contrastive Learning** | **CMUCL** 同时对 **文本 & 图** 端做跨模态/单模态一致性学习，基于 **不一致度** 生成异常分数；提供 8 套新 TAG 数据集。 | 端到端、无额外特征抽取。 | 8 新数据集，AP 提升 11.13% |
| 30 | **DP‑DGAD: A Generalist Dynamic Graph Anomaly Detector with Dynamic Prototypes** | **动态原型** 存储时空 ego‑graph 表征，实现 **跨域、时变** 异常检测；采用 **伪标签自监督** 适配新域。 | 同时捕获 domain‑agnostic 与 domain‑specific 模式。 | 10 大真实动态图 |
| 36 | **Nested Graph Pseudo‑Label Refinement for Noisy Label Domain Adaptation Learning** | 对 **图级域适配** 引入 **双分支（语义/拓扑）** + **嵌套伪标签** 进行噪声感知正则化。 | 在强噪声设置下提升 12.7% 准确率。 | 图分类基准 |
| 57 | **Explaining GNN Explanations with Edge Gradients** | 给出 **梯度‑基 edge‑gradient** 与 **perturbation** 方法的理论等价性，揭示 **GNNExplainer** 可被简单 sign‑edge‑gradient 近似。 | 同时提供输入层解释与层级解释的统一视角。 | 合成与真实图 |
| 58 | **Centralized Adaptive Sampling for Reliable Co‑Training of Independent Multi‑Agent Policies** | **CoSER** 通过 **集中行为策略** 动态提升被低采样的联合动作概率，减少 **Joint Sampling Error**，提升独立策略梯度收敛可靠性。 | 在多智能体合作游戏中显著降低子最优收敛概率。 | 多智能体基准游戏 |

> **共性**：这些工作围绕 **图结构的 OOD 泛化、异常检测与解释**，创新点集中在 **子图分离、跨模态对齐、动态原型记忆** 与 **梯度解释的理论统一**。  

### Ⅲ. 强化学习在教学、室内设计、防
