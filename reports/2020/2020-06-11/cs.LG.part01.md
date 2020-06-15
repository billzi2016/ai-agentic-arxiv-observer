# 2020-06-11 · cs.LG · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑06‑11   cs.LG  当日研究动态报告（共 82 篇）**  

---

## 一、热点方向概览

| 方向 | 关键问题 | 代表性论文（编号） |
|------|----------|-------------------|
| **可解释/公平/安全机器学习** | 公平度量、模型可解释性、对抗鲁棒性、因果可解释 | 3、28、32、44、53、68、71 |
| **生成模型与流模型** | 参数效率、离散/连续流、鲁棒统计、GAN 目标多样化 | 12、14、38、40、50、59、62 |
| **强化学习与探索** | 样本高效学习、奖励‑自由探索、低秩 Q、带约束的搬运 | 2、8、13、18、19、21、54、56、61 |
| **表示学习与图神经网络** | 物体中心 3D 表示、通用 Graph‑BERT、分布式在线学习、几何感知的网络结构 | 1、5、7、20、31、46、65 |
| **持续学习与迁移学习** | 正则化统一、反转迁移、稀疏/低秩特征迁移 | 16、30、34、42、45、58、70 |
| **理论与优化** | 无梯度（ZO）优化、最小化对偶、梯度流及其隐式正则化、极限宽度行为、优化复杂度 | 10、17、35、47、49、66、71 |
| **应用驱动的机器学习** | 医学诊断（癫痫、乳糜泻、压力）、能源消费聚类、欺诈评论检测、控制系统安全 | 4、24、36、48、55、76、80 |
| **数据信息处理与大规模算法** | 超高维稀疏学习、快速聚类、张量程序生成、符号回归、NAS 加速 | 6、9、22、37、58、59、64、78 |

> **总体趋势**：2020 年 6 月的机器学习研究正从“提升模型容量”向“提升模型可控性、可解释性与资源效率”转移；在理论层面，宽度极限、隐式正则化、以及对抗鲁棒性的几何解释不断深化；在方法层面，低秩结构、结构化注意力、以及多阶段元学习成为提升样本效率和跨任务迁移的主要手段。

---

## 二、代表性工作细分

### 1. 生成模型与 Normalizing Flow 系列  
| 编号 | 题目 | 核心贡献与方法 | 实验/应用 |
|------|------|----------------|-----------|
| **12** | **NanoFlow** | 提出 **流指示嵌入（flow indication embedding）**，单一神经密度估计器共享于多阶段变换，实现 **子线性参数复杂度**；参数分解方案大幅减小模型体积。 | 在音频、图像生成任务上验证，显著降低参数量且保持或提升生成质量。 |
| **14** | **Latent Transformations for Discrete‑Data Normalising Flows** | 用 **隐式分布化的潜在变换** 替代离散参数的硬阈值；通过 **score‑function (REINFORCE) 估计** 使 marginal likelihood 可微。实验表明在 **二值 MNIST** 上仍面临高方差挑战。 |
| **38** | **Robust model training and generalisation with Studentising flows** | 将基准 **高斯潜在分布** 换成 **多元 Student‑t**，实现 **抗噪鲁棒** 与 **梯度裁剪等价** 效果，同时缩小 **泛化差距**。 | 多数据集实验验证鲁棒性提升且不牺牲对数似然。 |
| **40** | **Cumulant GAN** | 基于 **累积生成函数** 推导新型 GAN 损失，等价于 **Rényi 散度最小化**，统一 KL、Wasserstein、χ² 等常用 GAN 目标；对 **线性判别器** 与 **Gaussian 分布** 给出 **线性收敛证明**。 | 在图像生成上对比 Wasserstein GAN，显著提升 Inception Score 与 FID。 |
| **50** | **End‑to‑end Sinkhorn Autoencoder with Noise Generator** | 将 **Sinkhorn 距离** 融入 **自动编码器**，并在潜空间加入 **噪声生成器**，实现 **端到端对齐**；在 **ALICE 零度量热量计** 数据、MNIST、CelebA** 上表现优于 GAN/VAEs。 |
| **59** | **Ansor** | **分层搜索空间** + **进化搜索** + **学习的代价模型**，自动生成 **高性能张量程序**；在 **Intel/ARM CPU、NVIDIA GPU** 上分别提升 3.8×、2.6×、1.7×。 |
| **62** | **Deep Transfer Learning with Ridge Regression** | 将 **深层特征** 视作 **低秩**，使用 **核岭回归（KRR）** 的闭式解实现 **无微调** 的迁移学习；在 **监督 / 半监督** 迁移任务上均取得竞争表现。 |

> **趋势解读**：从“更大更深”向“更小更高效”转变。参数共享（NanoFlow）、潜分布的鲁棒化（Studentising flows）以及基于 **Optimal Transport**（Sinkhorn AE）成为提升生成模型可扩展性的关键技术。  

---

### 2. 表示学习、注意力与几何网络  
| 编号 | 题目 | 关键创新 | 场景/实验 |
|------|------|----------|-----------|
| **1** | **ROOTS: Object‑Centric Representation and Rendering of 3D Scenes** | **概率生成模型**：从部分视图自动搜索、分组对象区域，学习 **模块化 3D 对象表示** 并可从任意视角渲染整场景；全 **无监督端到端** 训练。 | 展示对象级操作、场景生成、跨场景泛化。 |
| **5** | **Implicit Kernel Attention** | 将 **Transformer / GAT** 的注意力分解为 **RBF 核** + **L²（或 Lᵖ）范数**；提出 **隐式核**、 **Lᵖ 范数**、 **结构化多头** 三种推广；在分类、机器翻译、回归上均优于原始注意力。 |
| **7** | **G5: A Universal GRAPH‑BERT for Graph‑to‑Graph Transfer and Apocalypse Learning** | **可插拔架构**：为每个源图单独**输入表示学习模块**，为每个任务单独**功能模块**，统一 **GRAPH‑BERT** 核心，通过 **输入尺寸统一层** 与 **输出融合层** 实现跨图迁移；提出 **Apocalypse Learning**（无训练数据任务）以及 **CCCM**、**CDR** 两种标签一致性最大化策略。 |
| **20** | **Wide and Deep Graph Neural Networks with Distributed Online Learning** | **宽部**采用 **线性图滤波器集合**，**深部**为标准 GNN；在线学习只更新 **宽部**（凸问题），并提供 **分布式** 收敛理论；在 **机器人群体控制（flocking）** 场景中验证。 |
| **31** | **Embed Me If You Can: A Geometric Perceptron** | 将 **Clifford 代数** 用于 **几何神经元**，实现 **3D 同构的超球面感知**；无需隐藏层激活函数即可在 **3D Tetris** 分类上超越普通 MLP；对噪声鲁棒性更佳。 |
| **46** | **Learning to Extrapolate Knowledge: Transductive Few‑shot Out‑of‑Graph Link Prediction** | **Graph Extrapolation Networks (GEN)**：在 **元学习** 框架下同时学习 **节点嵌入（归纳）** 与 **链接预测（传递）**；引入 **随机嵌入层** 估计 **不确定性**；在 **知识图谱** 与 **药物‑药物相互作用** 数据上显著提升。 |
| **65** | **Calendar Graph Neural Networks for Modeling Time Structures in Spatiotemporal User Behaviors** | 双层结构：**三部图（item‑session‑location）** + **层级日历图（hour/week/weekday）**；使用 **注意力** 捕获时空交互；在 **移动端新闻点击** 数据上优于强基线。 |
| **81** | **Neural Path Features and Neural Path Kernel** | 用 **神经路径特征（NPF）** 表示 **ReLU 门的 on/off 状态**， **神经路径值（NPV）** 表示权重；输出为两者内积；证明 **NPF** 学习是 **泛化** 的关键；可在 **两网络分别学习 NPF/NPV**。 | 在 MNIST、CIFAR‑10 上实验验证。 |

> **整体解读**：注意力机制被重新审视为**核 + 范数**的组合，推动 **隐式核注意力** 与 **结构化多头** 的出现；几何嵌入（几何感知感知机、神经路径特征）开启了**可解释的几何视角**；图表征跨图迁移（G5）与 **在线分布式学习**（WD‑GNN）显示出对 **数据分布漂移** 的鲁棒性。

---

### 3. 强化学习、探索与样本效率  
| 编号 | 题目 | 关键技术 | 贡献/实验 |
|------|------|----------|-----------|
| **2** | **Sample Efficient Reinforcement Learning via Low‑Rank Matrix Estimation** | 将 **Q‑函数** 看作 **低秩核**；提出 **低秩矩阵估计**（ℓ∞‑误差）与 **迭代学习算法**；在 **连续状态‑动作** 环境下将样本复杂度从 Ω(ε^{-(d₁+d₂+2)}) 降至 ˜O(ε^{-max(d₁,d₂)-2})**。 | 在若干 **随机控制任务** 上验证显著样本节约。 |
| **8** | **Exploration by Maximizing Rényi Entropy for Reward‑Free RL** | 在 **奖励‑自由探索** 阶段最大化 **Rényi 熵**（鼓励难到达状态‑动作），给出 **策略梯度** 推导并实现可扩展的探索算法；后期使用 **批量 RL** 规划任意奖励。 | 在 **多任务元 RL** 环境中表现出更高的样本效率与规划质量。 |
| **13** | **Adaptive Reward‑Free Exploration** | 将 **Reward‑Free UCRL** 与 **Fiechter (1994)** 的 **最佳策略识别** 变体相结合；提供 **SAH⁴/ε²** 级别的样本复杂度，显著优于此前上界。 |
| **19** | **TS‑UCB: Improving on Thompson Sampling With Little to No Additional Computation** | 结合 **后验采样** 与 **上置信界（UCB）** 的得分；可灵活接受多个后验样本；在 **Yahoo! 个性化文章推荐** 与 **深度带臂实验** 中显著降低累计 regret。 |
| **21** | **STL‑SGD: Speeding Up Local SGD with Stagewise Communication Period** | **阶段性增加通信周期** 同时 **递减学习率**；在 **强凸/PL 条件** 下通信复杂度降至 **O(N log T)**（IID） 与 **O(N^{½} T^{½})**（Non‑IID），保持 **线性加速**。 |
| **54** | **Deep Reinforcement Learning for Electric Transmission Voltage Control** | 将 **DQN** 与 **改进的经验回放** 结合，提供 **开源电压控制环境**；在 **500‑节点系统** 上实验，展示 DRL 在 **大规模电网** 中的潜力。 |
| **56** | **Bandits with Partially Observable Confounded Data** | 在 **线性上下文 bandit** 中利用 **离线混淆数据**（从固定策略采样）形成 **侧信息**；构造投影算法得到 **更小的 regret**（因可见维度而提升）。 |
| **61** | **On Frequentist Regret of Linear Thompson Sampling** | 证明 **LinTS** 的 **频率 regret** 必须有 **√d** 的惩罚；提出 **数据驱动后验膨胀** 方法，实现 **最优频率 regret**。 |
| **33** | **Multi‑Agent Reinforcement Learning in Stochastic Networked Systems** | **可扩展 Actor‑Critic** 框架，处理 **非局部、随机依赖**；给出 **有限时间误差界** 与 **信息传播速率** 关系；衍生 **TD 学习** 与 **随机近似
