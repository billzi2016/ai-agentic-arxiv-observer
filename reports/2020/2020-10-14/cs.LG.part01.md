# 2020-10-14 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑10‑14 cs.LG 研究动态报告  
（共 48 篇论文）

---

## 1. 本日热点方向总览  

| 方向 | 涉及论文（序号） | 主要挑战 |
|------|------------------|----------|
| **多任务/梯度平衡** | 1 | 多损失冲突导致的训练不稳定 |
| **对抗鲁棒性 & 攻击** | 2、6、23 | 黑盒文本攻击、感知可感知度、胶囊网络的安全漏洞 |
| **公平性 & 因果视角** | 4、30、25、22、41、43 | 预测模型的歧视风险、跨层级公平、环境推断、因果不变性、属性归因鲁棒 |
| **图/网络表示学习** | 3、14、10、34、27、44 | 三部网络、超大图、层次化图、动态图生成、自动学习视图 |
| **元学习 & 少样本** | 19、20、7、29、31、33 | 数据增广、对比学习、低数据迁移 Ensembles、在线深度森林、softmax 温度调节、激活函数对小模型的影响 |
| **联邦学习 & 隐私** | 8、48、26 | 客户端聚类、非 IID 提升、分布式目标检测 |
| **时间序列 / 预测** | 5、34、46、31、33 | 重建异常、图结构预测、优惠个性化、软最大温度对序列任务的影响 |
| **优化新范式** | 1、24、18、32、36、45、31、33 | 梯度符号 dropout、Frank‑Wolfe、隐式层、向量成本、残差反馈、类选择性 vs 稳健性、温度调节 |
| **模型压缩 & 知识转移** | 15、28、31、45 | 权重映射、无数据量化/剪枝、温度对压缩的影响 |
| **可解释性 / 可解释模型** | 38、39、40、41、37、35 | 高维 Shapley、GBM‑加法模型、基于 Shapley 的公平解释、归因鲁棒、压缩视角的学习、决策树 VC 维度分析 |

> **共性**：多数工作围绕 “如何在资源受限、数据不平衡或分布漂移的真实场景中保持模型的 **有效性、鲁棒性与公平性**”，并在 **优化、表示学习、元学习** 三大技术路径上提出新方法。  

> **趋势**：① 以 **概率或信息论视角**（GradDrop、FAR、温度理论）重新审视传统梯度/损失；② **跨模态、跨任务的自监督/对比学习**（Viewmaker、Function Contrastive Learning）成为提升少样本与迁移性能的关键；③ **因果与公平的统一框架**（多层公平、环境推断）开始渗透到监督学习、元学习与强化学习中。

---

## 2. 多任务与梯度平衡 —— GradDrop  

**论文 1**：《Just Pick a Sign: Optimizing Deep Multitask Models with Gradient Sign Dropout》  
- **问题**：在多任务网络中，各任务的梯度可能相互冲突，导致训练不收敛或性能下降。  
- **方法**：提出 **Gradient Sign Dropout (GradDrop)**：在激活层对梯度进行 **概率掩码**，仅保留“符号一致性”较高的梯度。实现为普通层，可直接插入任意网络并与现有梯度平衡技术（如 GradNorm）协同。  
- **实验**：在传统多任务学习和迁移学习基准上，GradDrop 超越最新多损失方法；此外，研究表明 GradDrop 将 **梯度随机性** 与多损失最优训练联系起来。  
- **意义**：为多任务训练提供了 **轻量且即插即用** 的解决方案，尤其适用于需要共享底层特征的大规模模型（如多语言、视觉+语言联合任务）。

---

## 3. 对抗鲁棒性与黑盒攻击  

| 论文 | 关键贡献 | 任务场景 |
|------|----------|----------|
| **2** 《Explain2Attack》 | 利用 **跨域可解释模型**（在相似领域训练的解释模型）估计词重要性，替代对目标模型的查询；显著降低黑盒攻击的查询次数。 | 文本分类的黑盒对抗攻击 |
| **6** 《GreedyFool》 | 通过 **多因素感知损失 (MulFactorLoss)** 综合四类人眼感知因素，配合 **差分进化 + 贪心近似** 生成 100% 成功率的黑盒图像攻击。 | ImageNet、CIFAR‑10 |
| **23** 《An Evasion Attack against Stacked Capsule Autoencoder》 | 针对 **SCAE** 的胶囊结构，利用 **object capsule 输出** 生成扰动，保持图像结构不变的同时实现高成功率攻击。 | 胶囊网络的安全性评估 |

**整体评价**：三篇工作分别从 **文本、通用图像、专用胶囊网络** 三个方向突破了黑盒攻击的 **查询成本、感知隐蔽性、结构安全** 三大瓶颈，表明对抗研究正从 **单一模型** 向 **跨模型解释、感知兼容** 演进。

---

## 4. 公平性、因果与多层次公平  

| 论文 | 关注层面 | 方法亮点 |
|------|----------|----------|
| **4** 《Equitable Allocation of Healthcare Resources with Fair Cox Models》 | 生存分析（Cox） | 定义多种 **公平性约束**（如独立于人口属性），在两公开生存数据集上实现公平性提升且不牺牲预测精度。 |
| **30** 《Causal Multi-Level Fairness》 | 多层因果公平 | 将 **宏观（地区）** 与 **微观（个体）** 敏感属性统一到 **因果图** 中，提出缓解宏观层不公平的算法并在收入预测任务中验证。 |
| **25** 《Environment Inference for Invariant Learning (EIIL)》 | 环境推断 | 在无环境标签的情况下，自动 **推断最具信息量的环境划分**，随后执行不变学习；在 CMNIST、Waterbirds 等基准上显著提升最差分组表现。 |
| **22** 《Learning Robust Models Using The Principle of Independent Causal Mechanisms》 | ICM 原理 | 基于 **ICM** 推导 **梯度正则化目标**，迫使模型捕获跨环境不变因果关系，理论上保证恢复真实因果机制；实验验证在分布漂移下的优越性。 |
| **41** 《FAR: A General Framework for Attributional Robustness》 | 归因鲁棒 | 将 **归因图的局部相似度** 作为正则项，提出 **AAT / AdvAAT** 两种实现，兼顾预测与解释的鲁棒性。 |
| **43** 《Fairness in Streaming Submodular Maximization》 | 流式子模优化 | 首个 **流式公平子模算法**（单调/非单调），在聚类、推荐、社交网络等任务中验证公平约束对效用的有限影响。 |

**综合观察**：公平性研究已经从 **单任务约束** 扩展到 **因果层次、环境推断、归因稳健** 等更深层次的理论工具，形成了 **因果‑公平‑鲁棒** 的三位一体框架。

---

## 5. 图结构与表示学习  

| 论文 | 目标网络 | 方法要点 | 实验 |
|------|----------|----------|------|
| **3** 《TriNE》 | **Tripartite Heterogeneous Networks**（用户‑物品‑标签） | 基于 **metapath‑guided random walk** + **heterogeneous skip‑gram**，显式建模观测链接与潜在跨三部链接。 | 在线用户响应预测 |
| **14** 《InstantEmbedding》 | 单节点表示 | **本地 PageRank** 计算，理论证明 **子线性时间** 可得到全局一致嵌入；在10⁹边图上 **9k×** 更快、**8k×** 更省内存。 | 节点分类、链接预测均达或超 SOTA |
| **10** 《Scalable Graph Networks for Particle Simulations》 | N‑body（引力、库仑） | 将 **全连接图** 转化为 **层次化稀疏图**（O(N) 边），预处理 O(N log N)；在单 GPU 上实现大规模模拟，能量守恒误差随 N 增大而降低。 | 大规模引力、库仑模拟 |
| **34** 《Graph Deep Factors (GraphDF)》 | 大规模时间序列集合 | **混合全局‑局部图模型**：图结构引导的全局因子捕获跨序列依赖，局部因子在子图内学习；可在任意图拓扑上工作。 | 云资源使用预测，提升集群利用率 47.5% |
| **27** 《Disentangled Dynamic Graph Deep Generation》 | 动态图（分子反应、蛋白折叠） | **因子化 VAE** + **递归图解卷积**，显式分离 **静态/动态** 与 **节点/边** 因子，实现可解释的动态图生成。 | 多数据集实验验证 |
| **44** 《Viewmaker Networks》 | 无监督表示学习 | 采用 **生成式视图网络**（bounded adversarial perturbation）学习 **任务无关的视图**，在 CIFAR‑10、语音、传感器等多模态上逼近或超越手工增强。 | 迁移学习、鲁棒性测试 |

**共性解读**：  
- **稀疏化/层次化**（TriNE、InstantEmbedding、Scalable Graph Networks）是提升 **大规模图** 计算的关键手段。  
- **图结构作为先验**（GraphDF、Disentangled Dynamic Graph）使得 **时间序列或生成任务** 能兼顾全局依赖与局部可解释性。  
- **自学习视图**（Viewmaker）展示了 **数据增强** 可以从“人设”转向“机器学”，降低对领域专家的依赖。

---

## 6. 元学习、少样本与低数据迁移  

| 论文 | 主体任务 | 创新点 |
|------|----------|--------|
| **7** 《Deep Ensembles for Low-Data Transfer Learning》 | 少样本迁移 | 将 **预训练模型多样性** 视作自然 ensemble；使用 **最近邻准确率** 排序并 **贪心选取** 子集，显著降低推理成本且在 VTAB 上创 SOTA。 |
| **19** 《Data Augmentation for Meta-Learning》 | Few‑shot分类 | 系统拆解 **图像层面** 与 **类级别** 两种增广，提出 **meta‑specific augmentation**；在 MiniImageNet、TieredImageNet 等提升显著。 |
| **20** 《Function Contrastive Learning of Transferable Meta-Representations》 | 元表征学习 | **对比学习** 通过 **函数相似性**（同函数的样本对）训练 encoder；在噪声数据上仍保持强迁移性能。 |
| **29** 《Adaptive Deep Forest for Online Learning from Drifting Data Streams》 | 在线高维流 | 将 **深度森林** 与 **自适应决策树** 结合，实现 **流式深度模型**，在图像/文本流任务中超越所有浅层流模型。 |
| **31** 《Temperature check: theory and practice for training models with softmax‑cross‑entropy losses》 | Softmax 温度调节 | 通过 **早期学习理论** 解释 **逆温度 β** 与 **logits 初始幅度** 的交互，实验显示在 CIFAR‑10、ImageNet、IMDB 上调 β（10⁻²‑10¹）显著提升泛化。 |
| **33** 《Effects of the Nonlinearity in Activation Functions on the Performance of Deep Learning Models》 | 激活函数 | 系统比较 **ReLU vs Leaky‑ReLU**，发现 L‑ReLU 在 **参数较少** 时更有优势，且在 VGG‑16 的全连接层上可提升迁移学习效果。 |
| **35** 《Decision trees as partitioning machines…》 | 决策树理论 | 引入 **partitioning function** 概念，精准给出 **决策树 VC 维度** 上界并设计 **基于此的剪枝算法**，在多个数据集上优于 CART，且无需交叉验证。 |

**总体评述**：  
- **低数据/少样本** 仍是核心挑战。  
- 通过 **模型多样性（Ensembles）**、**对比函数学习**、**任务感知增广**、**自适应树结构** 等手段，研究者显著提升了 **小样本** 场景的鲁棒性与性能。  
- **温度 & 激活非线性** 的系统性分析为**超参数调节**提供了理论依据，降低经验调参成本。

---

## 7. 联邦学习、分布异构与隐私  

| 论文 | 关键技术 | 主要实验结果 |
|------|----------|--------------|
| **8** 《FedGroup》 | 基于 **优化方向相似度** 的聚类；**数据驱动距离**；新设备冷启动机制 | 在 FEMNIST (+14.1%)、Sentiment140 (+3
