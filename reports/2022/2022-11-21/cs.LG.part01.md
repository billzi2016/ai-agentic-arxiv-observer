# 2022-11-21 · cs.LG · Part 1/1

> 论文数：57 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑11‑21 cs.LG 当日研究动态报告  

**报告总览**  
本报告基于 arXiv 2022‑11‑21 当天 cs.LG（机器学习）全部 57 篇论文的标题与摘要，梳理出当前热点研究方向、代表性工作、创新方法以及值得关注的趋势。所有专有名词、模型、数据集均保留原英文形式，避免任何臆造或超出摘要的推断。  

---

## Ⅰ 热点研究方向概览  

| 方向 | 涉及篇数 | 主要任务/场景 | 关键技术/模型 |
|------|----------|----------------|----------------|
| **可验证控制与系统安全** | 1、7 | DNN‑控制系统的可达性分析、在线线性系统控制 | 抽象层（interval abstraction）、黑盒可达性、Disturbance‑Action Control (DAC) |
| **多模态/视觉‑语言统一表征** | 2、34、36 | VLP、概念瓶颈、代码模型的鲁棒与解释 | One‑tower Transformer **OneR**、概念瓶颈 **CBM**、对抗/对比学习 **CLAWSAT** |
| **自动化张量调度与高阶优化** | 3、15、41、47 | Tensor 程序搜索、GBDT 高阶梯度、图卷积注意力 | 层次强化学习 **HARL**、高阶导数 **High‑Order GBDT**、Hop‑interaction **HopGNN**、可学习卷积‑注意力 **L‑CAT** |
| **医学/生物信号建模** | 4、6、55、57 | 脑电/心电/睡眠分期、治疗公平性、健康表征、降维解释 | **GraphS4mer**、因果公平 **Causal Fairness Algorithm**、参与者不变表征 **PiRL**、**EVNet** |
| **联邦学习、隐私与对抗攻击** | 9、12、22、51、31、53 | 非 IID、OOD、模型中毒/逆向、差分隐私、联邦去学习 | 双正则化 **Personalized Invariance**, **SPIN**, **DPD‑fVAE**, **DP‑SGD**, **SIFU**, **PreMa** |
| **时空点过程与图结构** | 5、38、23、42、44、48 | 非平稳点过程、事件传播、缺失传感器预测、交通流、离线 RL 估值 | 非平稳核 **Deep Non‑Stationary Kernels**, **GRPP**, **FUNS**, **Traffic4cast** |
| **公平性‑鲁棒性二难 & 可靠性** | 21、45、46、49、50、55 | 机器学习公平度衡量、对抗脆弱性、校准、错误严重度、合作‑竞争多智能体 | **Burden**、公平‑鲁棒二难理论、**AdaFocal**、语义错误度量、CTDE 方法 |
| **不确定性估计、校准与泛化** | 18、46、47、54、57、56、33 | 预测不确定性、模型校准、表示稀疏性、LLM 验证、科学建模 | **ZigZag**、自适应焦点损失 **AdaFocal**、图注意力 **L‑CAT**、神经依赖 **Neural Dependencies**、**ReLM** |
| **理论分析与训练动态** | 10、19、26、27、30、31、37、52 | LSTM 稳定性、信息几何、持久化 Bellman、模型秩、隐式能量、EM 收敛、外推性 | **E\_ExpAbs**, **All‑Persistence Bellman**, **Linear Stability Hypothesis**, **Implicit Gradient** |
| **物理驱动/差分方程学习** | 11、16、20、43、40 | PDE‑潜在空间、磁流体、温室模拟、Poisson 求解、低延迟 SRL | **Physical Latent Space**, **Curriculum Collocation**, **Differentiable Greenhouse**, **DS‑GPS**, **Low‑Latency Adaptive Coding Spiking** |
| **表示学习的游戏论/多视图扩展** | 13、14、28、35、54 | GEP、Invariant Representation、变分流、可解释分解 | **Generalized EigenGame**, **Invariant Objective Models (IOM)**, **Variational Latent NF**, **Disentangled Representation Learning**, **Neural Dependencies** |

> **总体趋势**：  
> 1. **“可解释‑安全‑公平”**三位一体的思路正在渗透到从系统控制到大模型验证的各个细分领域。  
> 2. **抽象层/对抗‑对比融合**（如抽象‑基于训练、对抗代码视图）成为突破传统黑盒限制的关键手段。  
> 3. **联邦学习的隐私‑鲁棒双向攻防**正从算法层面（DP‑VAE、SPIN）向平台层面（边缘 TinyML 设备 PreMa）拓展。  
> 4. **高阶/层次化搜索**（HarL、High‑Order GBDT）显著缩短了搜索时间，推动了自动化编译和大模型调优的工业落地。  
> 5. **物理‑驱动神经网络**（Physical Latent Spaces、Differentiable Simulations）正尝试把“模拟”变为“可学习的隐空间”，在 CFD、流体、温室等连续域任务中展现出比传统 reduced‑order 方法更强的保真能力。  

下面按方向进一步展开，依次介绍每篇论文的核心贡献、方法特点、实验场景与亮点。

---

## Ⅱ 方向一：可验证控制与系统安全  

### 1. **Taming Reachability Analysis of DNN‑Controlled Systems via Abstraction‑Based Training**  
- **核心贡献**：在 DNN 控制系统的可达性分析中引入 **抽象层**（interval abstraction），将实数映射为不可区分的区间，从而避免对 DNN 进行多项式或其它白盒近似。  
- **方法亮点**：抽象层在训练与推理时保持一致，使得已训练的 DNN 可被视作 **黑盒oracle**，只需查询抽象状态的动作。方法对 **任意 DNN 类型、规模** 均保持无偏、紧致和高效。  
- **实验**：在多套基准（包括航天、自动驾驶等）上，所训练 DNN 性能与原始模型相当；相较于现有白盒可达性方法，**紧致度提升显著，运行效率提升数倍**。  

### 2. **Best of Both Worlds in Online Control: Competitive Ratio and Policy Regret**  
- **核心贡献**：统一 **Regret Minimization** 与 **Competitive Analysis** 两大在线控制评价框架，证明 **最优竞争政策** 可由 **Disturbance‑Action Control (DAC)** 多项式参数化类逼近。  
- **方法亮点**：利用 DAC 的凸参数化，将已有的在线控制算法（包括未知系统、无先验稳定控制器的情况）映射为 **子线性 regret 与最优竞争比** 的双重保证。  
- **实验**：在线性 dynamical 系统上，所提算法在 **子线性 regret** 与 **最优竞争比** 上均达到理论极限，且可扩展到 **未知系统** 场景。  

---

## Ⅲ 方向二：多模态/视觉‑语言统一表征  

### 1. **Unifying Vision‑Language Representation Space with Single‑tower Transformer**  
- **核心贡献**：提出 **OneR**，一种 **单塔 Transformer**，把图像与对应文本视为同一底层信息的两种 **视图**，在**模态无关**的统一空间中共同学习。  
- **关键发现**：相比于此前的双塔或模态‑专属方法，OneR 在 **零射对象定位、文本引导视觉推理、多模态检索** 等任务上展示了 **跨模态零样本能力**。  
- **实验**：在 COCO‑Captions、Flickr30K 等大规模 VLP 基准上，OneR 的 **统一表示** 达到或超越最新多模态模型的性能。  

### 2. **Learn to explain yourself, when you can: Equipping Concept Bottleneck Models with the ability to abstain on their concept predictions**  
- **核心贡献**：为 **Concept Bottleneck Models (CBM)** 添加 **不确定性触发的 Abstention** 机制，使模型仅在概念预测可信时才输出解释，提升在概念缺失或噪声环境下的鲁棒性。  
- **方法亮点**：利用概念预测的 **不确定度阈值** 动态决定是否 abstain，兼顾 **可解释性** 与 **预测精度**。  

### 3. **CLAWSAT: Towards Both Robust and Accurate Code Models**  
- **核心贡献**：首次将 **代码混淆 (obfuscation)** 视作 **对比学习的多视图**，并在 **自监督预训练** 与 **有监督微调** 阶段分别加入 **对抗视图** 与 **分阶段对抗训练**，实现 **鲁棒性 + 精度** 双提升。  
- **实验**：在 Python 与 Java 三大下游任务（代码摘要、代码检索、代码翻译）上，**鲁棒性提升 11%**，**精度提升 6%**，显著优于现有基线。  

---

## Ⅳ 方向三：自动化张量调度与高阶优化  

### 1. **HARL: Hierarchical Adaptive Reinforcement Learning Based Auto Scheduler for Neural Networks**  
- **核心贡献**：构建 **层次化 RL** 框架，对不同 **搜索粒度**（算子级、子图级、网络级）同时进行学习，并在搜索过程中 **实时自适应探索配置**。  
- **性能提升**：相较于最先进的 Auto‑Scheduler，**张量算子性能提升 22%**，**搜索速度提升 4.3×**；在端到端网络上同样获得显著加速。  

### 2. **High‑Order Optimization of Gradient Boosted Decision Trees**  
- **核心贡献**：把 **高阶导数**（二阶、三阶）引入 **GBDT** 的增量构造过程，直接在 **每棵树的叶子** 上利用高阶信息进行 **更精准的损失近似**。  
- **实验**：在多个回归/分类基准上，每迭代收敛速度显著快于传统一阶 GBDT，实现 **GPU 并行** 并保持 **代码侵入最小**。  

### 3. **From Node Interaction to Hop Interaction: New Effective and Scalable Graph Learning Paradigm**  
- **核心贡献**：将 GNN 的 **消息传递** 从节点层面转化为 **预处理的多跳特征**（hop interaction），显著降低 **邻居采样成本**，缓解 **过平滑**。  
- **实现**：在 **HopGNN** 中插入 **多任务自监督** 目标，兼顾 **节点级** 与 **图级** 表征；在 12 大基准上取得 **SOTA** 或接近 SOTA 的效果，且 **显存/时间开销** 明显低于传统 GCN/GAT。  

### 4. **Learnable Graph Convolutional Attention Networks**  
- **核心贡献**：提出 **CAT (Convolutional Attention)** 层，用卷积产生注意力分数；在 **L‑CAT** 中仅通过 **两个可学习标量** 在 **GCN、GAT、CAT** 三者之间 **自动插值**。  
- **实验**：在多种图结构数据集上，L‑CAT 超越单一 GCN/GAT，且 **跨数据集的鲁棒性** 更高，显著降低调参成本。  

---

## Ⅴ 方向四：医学/生物信号建模与公平性评估  

### 1. **Modeling Multivariate Biosignals With Graph Neural Networks and Structured State Space Models**  
- **核心贡献**：提出 **GraphS4mer**：将 **Structured State Space (S4)** 兼容 **动态图学习层**，统一捕获 **长时程依赖** 与 **空间电极关联**。  
- **实验**：在 **EEG 癫痫检测**（AUROC +3.1）、**PSG 睡眠分期**（macro‑F1 +4.1）以及 **12‑lead ECG 分类**（macro‑F1 +2.7）上，均显著超过现有 GNN/时序模型。  

### 2. **Causal Fairness Assessment of Treatment Allocation with Electronic Health Records**  
- **核心贡献**：针对 **治疗分配公平性** 提出 **因果公平算法**，在 **患者受益概率相同** 条件下比较不同群体的治疗分配。  
- **实验**：在 **冠心病** EHR 数据集上，评估 **社会决定因素** 对因果公平度的影响，揭示了潜在的 **系统性偏差**。  

### 3. **PiRL: Participant‑Invariant Representation Learning for Healthcare**  
- **核心贡献**：使用 **Maximum Mean Discrepancy (MMD)** 与 **Domain‑Adversarial Training** 学习 **参与者不变表征**，并通过 **Triplet Loss** 强化类间对齐。  
- **实验**：在 **睡眠呼吸暂停** 与 **压力检测** 两个公开健康数据集上，提升约 **5%** 的分类准确率。  

### 4. **EVNet: An Explainable Deep Network for Dimension Reduction**  
- **核心贡献**：结合 **数据增强 + 流形损失** 实现高质量降维，并通过 **显著图 (saliency maps)** 对每个维度的贡献进行解释。  
- **实验**：在图像、单细胞测序等多模态数据上，**结构保持性** 与 **可解释性** 均优于 SOTA（如 UMAP、t‑SNE、AutoEncoder）。  

### 5. **Burging the Burden Bubble? An Assessment of Sharma et al.'s Counterfactual‑based Fairness Metric**  
- **核心贡献**：系统对比 **Burden** 与 **Statistical Parity** 两种公平性衡量，在 **合成数据** 与 **真实数据** 上展示 **Burden 能捕获 Statistical Parity 未检测到的不公平**，但两者有时会**意见冲突**。  
- **结论**：建议 **联合使用** 两种度量以获得更完整的公平性评估。  

---

## Ⅵ 方向五：联邦学习、隐私与攻击防御  

| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **Exploiting Personalized Invariance for Better Out‑of‑distribution Generalization in Federated Learning** | 非 IID 联邦学习 + OOD 泛化 | 双正则化框架 **个人不变特征
