# 2025-04-16 · cs.LG · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑16 cs.LG 每日研究动态报告**  
（共 52 篇论文，全文基于摘要信息撰写，未做任何虚构推断）

---

## 一、热点概览  

| 主题 | 代表性论文（编号） | 关键技术/创新点 | 主要实验/数据集 |
|------|-------------------|----------------|-----------------|
| **图神经网络 (GNN) 与自监督** | 1、6、14、23、24、28、33、39、40 | ① **H³GNN**：联合结构节点编码 + 教师‑学生自监督及难度驱动遮掩 <br>② **Fed‑GNODEFormer**：联邦学习 + 谱 GNN + 神经 ODE <br>③ **MI‑loss 在联邦学习** <br>④ **BSG**：信息论分解平衡图嵌入平滑度 <br>⑤ **Neural‑ADB**：非线性奖励的上下文 dueling bandit <br>⑥ **KAN‑MCP**：Kolmogorov‑Arnold 网络解释性 + 多模态平衡 <br>⑦ **H‑Sparse MoE**：稀疏专家的密集梯度回传 <br>⑧ **Transformer‑Gröbner**：几何理论支撑的 transformer 计算 | 1）在 7 个基准（4 异质、3 同质）上实现 SOTA；<br>2）对非 IID、异质图结构的联邦训练表现显著提升；<br>3）通过信息论剖析发现平滑度极端导致任务偏向；<br>4）实验涵盖节点分类、链路预测、推荐、欺诈检测等真实图数据 |
| **大模型采样、生成与鲁棒性** | 3、45、46、47、48、51、52 | ① **Adjoint Sampling**：on‑policy 扩展的扩散采样，允许梯度更新次数远超能量评估次数 <br>② **Generalization through variance**：噪声目标导致 diffusion 模型的“填补空白”归纳偏置 <br>③ **MOTBench**：菜单 OCR+翻译的多语言文档理解基准 <br>④ **Walsh 系数影响**：用于揭示真实/理论问题的变量交互图 <br>⑤ **RLVR 医疗数据选取**：过滤策略提升医学领域的 RL‑with‑Verified‑Rewards <br>⑥ **ToolRL**：针对工具使用的奖励设计，显著提升 LLM 对工具的泛化 <br>⑦ **RDI**：基于统计特征的攻击无关鲁棒度指标 | 1）Adjoint Sampling 在经典能量函数及神经网络能量模型上实现大规模 conformer 生成；<br>2）实验表明噪声目标是 diffusion 泛化的根本原因，对模型设计有直接指导意义；<br>3）MOTBench 用真实菜单数据检验 LVLM 在复杂布局下的 OCR/翻译能力；<br>4）RDI 计算仅 1/30 的攻击评估时间，却保持与 ASR 强相关性 |
| **联邦学习 & 隐私** | 2、6、14、16、20、25、30、31 | ① **区块链用户行为聚类**：利用 GNN 对 NFT 交互进行嵌入并聚类，指出潜在隐私泄露 <br>② **Fed‑GNODEFormer**：光谱 GNN + 神经 ODE 处理非 IID 图 <br>③ **MI‑loss**：在联邦学习中引入互信息损失提升公平性 <br>④ **FedCanon**：仅在服务器端执行一次 proximal 操作，跳过本地繁重的 prox 计算 <br>⑤ **Trusted Core (T‑Core)**：针对预训练编码器与下游数据的后门防御框架 <br>⑥ **FedEPA**：多模态联邦学习，结合个人化聚合与无监督模态对齐 <br>⑦ **FedBacys**：基于电池电量的循环调度，解决能量收集的联邦学习 <br>⑧ **Watermark Mimicry**：人类/LLM 在对话中会无意模仿 watermark，威胁检测可靠性 | 1）区块链行为聚类实验展示了极少的交易信息即可恢复用户行为模式 <br>2）Fed‑GNODEFormer 在同质与异质图上均优于仅 IID 方法 <br>3) FedCanon 在异构数据上保持收敛并显著降低计算开销 <br>4) T‑Core 在 5 种后门攻击、7 种数据中毒场景下均取得最佳防御效果 |
| **强化学习（RL）与离线 / 模型‑基** | 18、22、27、31、42、49 | ① **VIPO**：通过价值不一致惩罚提升模型‑基离线 RL 的模型精度 <br>② **无限时均值线性 MDP**：仅在访问到的状态上做 clipping，计算复杂度与状态空间无关 <br>③ **Delayed NeuralUCB / Delayed NeuralTS**：在奖励延迟的上下文 bandit 中提供 regret 上界 <br>④ **RLHF 书籍**：系统化阐述人类反馈强化学习的完整 pipeline <br>⑤ **生成系统动力学的 RNN**：揭示 skew‑sym 矩阵 + odd 激活函数可产生永久振荡 <br>⑥ **对话 watermark 模仿**：指出人的语言适应行为会误触 LLM watermark，引发误报风险 | 1）VIPO 在 D4RL 与 NeoRL 基准上几乎全部超越 SOTA <br>2）延迟反馈算法在 MNIST/Mushroom 等真实延迟场景下表现稳健 <br>3）RLHF 书籍提供了从指令微调到奖励模型再到强化学习的完整技术图谱 |
| **可解释 / 符号化 AI** | 36、40、41、53 | ① **从前馈网络到符号决策树**：逐层映射激活→决策路径，实现可解释的符号模型 <br>② **Transformer‑Gröbner**：证明已有数据生成方法足够通用，提供几何层面的理论保障 <br>③ **D2FT**：发现并利用并非所有 attention 都必需进行前向/反向传播，实现微调 40% 计算节省 <br>④ **MoE 解释与剪枝 (CAEP)**：层次稀疏字典学习发现专家协作模式并据此裁剪低贡献专家 | 1）通过实验验证，基于 D2FT 的 LoRA 微调在仅 1‑2% 精度损失的情况下大幅降低算力与通信开销 <br>2）符号化方法在安全关键系统中提供了审计依据 |
| **生成式逆设计 / 结构‑属性关系** | 26、33、34 | ① **Co‑VAE + QSPR**：在潜在空间中拟合 RON（辛烷值）并用差分进化搜索高 RON 燃料 <br>② **MoE LLM 协作可视化**：层次稀疏字典学习发现专家之间的语义协作并通过贡献感知剪枝提升 2.5% 性能 <br>③ **Activated LoRA (aLoRA)**：只在激活后 token 上适配 LoRA，支持即时调用“intrinsic”子模型 | 1）Co‑VAE 在 GDB‑13 子集上实现了高保真分子重建并准确预测 RON <br>2）aLoRA 代码已合入 HuggingFace PEFT，便于在对话链路中即时切换功能模块 |
| **公平与多目标优化** | 13、38、45 | ① **Factor‑MCLS**：基于奖励因子矩阵 + 多 critic 框架，让投资者可在训练时注入风险偏好 <br>② **M²FGB**：在梯度提升树中加入 min‑max 公平项，实现子群公平 <br>③ **Diffusion 泛化通过噪声**：理论解释噪声目标导致模型“填补”分布空洞，为公平/偏差分析提供新视角 | 实验显示 Factor‑MCLS 能在同等回报下显著降低风险指标；M²FGB 在二分类与回归子群公平基准上均实现显著提升 |
| **时间序列 / 递归 / 计算硬件** | 19、24、49 | ① **硬件友好延迟‑反馈 Reservoir (DFR)**：使用点积表示 + 全数字实现，适合 FPGA/ASIC <br>② **Neural‑Contextual Bandits 延迟反馈**：UCB/TS 方案给出 regret 上界 <br>③ **RNN 持续振荡理论**：skew‑sym 矩阵 + odd 激活保证 limit cycle，提升记忆能力 | 1）DFR 在 12 项多变量时间序列基准上实现更高准确率且芯片面积更小 <br>2）延迟 bandit 在真实延迟数据集上验证了理论 regret 仍可接受 |
| **能源 / 电池感知** | 30、50 | ① **FedBacys**：依据设备电池水平循环调度客户端，兼顾通信与计算能耗 <br>② **Hybrid EKF‑CNN‑LSTM**：基于差分容量(DCA)的锂电池健康预测，误差 <0.001% | 1）FedBacys 在非 IID 数据、极少充电条件下仍保持稳定学习 <br>2）电池健康模型在 4 种充/放电速率下均实现极低误差，验证 DCA 与深度模型的有效结合 |
| **模型压缩 / 高效推理** | 8、44、45、54 | ① **InferSave**：依据 KV‑cache 卸载与 SLO 选择最具性价比的 GPU 实例（成本节省 73.7%） <br>② **MOM**：将关键层切分为 mini‑sequence 并配合 KV‑cache 卸载，将 Llama‑3.2‑8B 的上下文长度从 155k 扩展至 455k <br>③ **Diffusion 泛化**（同上）<br>④ **RDI**（同上） | 1）InferSave 与 KV‑cache 卸载相结合，使离线推理成本大幅下降 <br>2）MOM 在保持输出一致性的前提下，使显存需求下降 50% 以上，解码吞吐仍保持竞争力 |
| **其他新颖方向** | 5、7、10、11、12、15、17、21、22、27、28、32、35、37、39、41、43、46、47、49、55 | 包括 **Echo State Network** 动态理论、**元学习低维流形**、**Certified VAE (CIVET)**、**Best‑Arm Retention**、**跨域语义边缘迁移 (DASEIN)**、**Weighted MaxSAT 超图 GNN**、**SemDiff**（语义属性优化的扩散攻击）、**Online SF‑UniDA 伪标签分析**、**Infinite‑horizon average‑reward Linear MDP**、**Delayed NeuralUCB/TS**、**KAN‑MCP**（可解释多模态情感）、**SCENT**（可扩展连续神经场）、**多目标 QUBO** 标准化、**Moran Eigenvector** 对空间机器学习的影响、**Default MoE**、**D2FT**、**持续学习 3D 工程回归**、**MOTBench**、**Walsh 系数掩码**、**RNN 振荡**、**Diffusion 泛化** 等。每篇的核心贡献与实验细节均在下文单独列出。

---

## 二、主题细分与论文逐篇解读  

### 1. 图神经网络（GNN）与自监督学习  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|-----------|
| **1** | **H³GNNs: Harmonizing Heterophily and Homophily in GNNs via Joint Structural Node Encoding and Self-Supervised Learning** | 提出统一的结构节点编码，使 GNN 同时适用于 **异质** 与 **同质** 图；加入 **教师‑学生** 预测架构和 **难度驱动动态遮掩**。 | (i) 线性+非线性特征投影 + K‑hop 结构经 Weighted Graph Convolution Network (WGCN) 融合；<br>(ii) 跨注意力增强对两类图的感知；<br>(iii) 两种基于节点难度的遮掩策略。 | 在 4 个异质数据集和 3 个同质数据集上均取得 SOTA（异质）或持平（同质）。 |
| **6** | **Federated Spectral Graph Transformers Meet Neural Ordinary Differential Equations for Non-IID Graphs** | 首个将 **谱 GNN + 神经 ODE** 融入 **联邦学习** 框架，专门解决 **非 IID、异质** 图数据的隐私训练。 | - 采用 **Spectral Graph Transformer** 捕获全局频谱信息；<br>- 用 **Neural ODE** 表示连续层演化，提升信息捕获；<br>- 设计 **带宽优化、隐私保护** 的通信策略。 | 在社交网络、推荐、欺诈检测等异质图上均优于仅 IID 方法；同质图上也保持竞争性能。 |
| **14** | **Benchmarking Mutual Information-based Loss Functions in Federated Learning** | 系统评估 **MI‑loss** 在联邦学习中提升 **公平性**（降低客户端间性能差异）和 **整体效果** 的能力。 | 将互信息用于特征提取与偏差抑制，兼顾 **隐私** 与 **公平** 两大需求。 | 在多个联邦数据集上对比传统损失，显示 MI‑loss 能显著压缩性能差距。 |
| **23** | **Balancing Graph Embedding Smoothness in Self-Supervised Learning via Information-Theoretic Decomposition** | 通过信息论将 SSL 目标分解为 **邻居损失 / 最小损失 / 散度损失**，指出现有方法在平滑度两端失衡导致下游任务偏差。 | 提出 **BSG** 框架，通过新增平衡三项的 loss，理论上兼顾 **局部相似** 与 **全局区分**。 | 在多真实图数据集（节点分类、链路预测）上实现 SOTA，尤其在需要兼顾平滑与非平滑任务时表现突出。 |
| **24** | **Active Human Feedback Collection via Neural Contextual Dueling Bandits** | 将 **神经上下文 dueling bandits** 用于 **人类偏好反馈** 收集，突破传统线性奖励假设。 | - 采用 **Bradley‑Terry‑Luce** 生成偏好概率；<br>- 提供 **子线性收敛率** 理论保证。 | 在公开偏好数据集上验证比随机采样更快收敛，降低标注成本。 |
| **28** | **Towards Explainable Fusion and Balanced Learning in Multimodal Sentiment Analysis** | 结合 **Kolmogorov‑Arnold Networks (KAN)** 的可解释单变量分解和 **MCPareto** 的模态平衡，解决 MSA 中的 **解释性** 与 **模态不平衡**。 | - KAN 直接给出跨模态交互的显式函数；<br>- **DRD‑MIB** 同时降维去噪并维持情感信息。 | 在 CMU‑MOSI、CMU‑MOSEI、CH‑SIMS v2 上刷新 SOTA，且提供可视化解释。 |
| **33** | **Unveiling Hidden Collaboration within Mixture-of-Experts in Large Language Models** | 揭示 **MoE LLM** 中专家之间的协作模式并提出 **Contribution‑Aware Expert Pruning (CAEP)**。 | - **层次稀疏字典学习 (HSDL)** 捕捉专家协同结构；<br>- 基于贡献度的剪枝提升 2.5% 性能。 | 在多任务基准（阅读、推理、代码）上验证协作模式
