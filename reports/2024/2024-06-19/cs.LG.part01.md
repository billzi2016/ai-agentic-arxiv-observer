# 2024-06-19 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑06‑19 cs.LG 日度研究动态报告**  
（共 64 篇论文，全文基于摘要原文撰写，未加入任何推断或未出现的信息）

---

## Ⅰ 热点方向概览

| 方向 | 代表性论文（编号） | 关键技术/新颖点 |
|------|-------------------|----------------|
| **图神经网络（GNN）与图学习** | 2, 9, 10, 11, 12, 14, 22, 34, 40, 52, 53, 55 | ① Shar‑ness‑Aware 训练（GraphSAM） ② 稳健图凝练（RobGC） ③ 动态结构公平（FairDGE） ④ 自解释时序图网络（TGIB） ⑤ 组合对齐（CombAlign） ⑥ 基于梯度的对抗攻击（AGSOA） ⑦ 预训练安全检测（PPT‑GNN） ⑧ 不变学习公平（FairINV） ⑨ KAN‑式特征提取（GraphKAN） ⑩ 基于核 PCA 的注意力（RPC‑Attention） ⑪ 椭圆注意力（Elliptical Attention） ⑫ 原始‑对偶注意力框架（Attention‑BN / Attention‑SH） |
| **联邦学习 / 去中心化学习 & 隐私** | 6, 13, 20, 33, 38 | LoDMeta（局部去中心化元学习） ③ Entity‑Wise Top‑K 稀疏化（FedS） ④ 资源自适应碎片化（Fed‑RAA） ⑤ 完全去中心化异步 SGD（DRACO） ⑥ 贝叶斯容量上界（DP‑SGD 反演攻击） |
| **合成数据、生成模型与科学应用** | 1, 8, 16, 41, 44, 59, 63 | 零售合成数据评估框架 ② 多模态 LLM 跨分子‑文本预训练（PRESTO） ③ 多体等变交互（ENINet） ④ 气候下采样扩散（Latent Diffusion） ⑤ MCTS‑增强 GFlowNet ⑥ 稀疏分解量化（SDQ） ⑦ 基于扩散的 km 级天气同化 |
| **参数高效微调 & 模型压缩** | 5, 56, 59 | Sparse High Rank Adapters（SHiRA） ② 低秩知识蒸馏（LoRA‑KD） ③ 稀疏分解量化（SDQ） |
| **公平性 / 偏差消除** | 7, 10, 34, 48, 64 | DeCon（长尾半监督） ② FairDGE（动态图公平） ③ FairINV（多敏感属性公平） ④ 回归公平度量一致性 ⑤ SSF‑NAS（长尾 NAS 与自监督） |
| **可解释性 & 解释模型** | 11, 39, 50, 51, 52, 53, 55 | TGIB（内建解释的时序图） ② FreqRISE（频域解释） ③ DIPS（数据‑驱动伪标签筛选） ④ 概念漂移可视化（Parallel Histograms） ⑤ 基于核 PCA 的注意力解释（RPC‑Attention） ⑥ 椭圆注意力（Mahalanobis） ⑦ 原始‑对偶注意力框架（Attention‑BN / SH） |
| **强化学习 / 离线 RL** | 25, 42, 57 | 先模仿后改进的离线 RL ② 多项式逻辑函数逼近的模型‑基RL ③ 基于分位数预测的电力套利 |
| **理论/综述** | 15, 45, 46, 47, 49, 62 | 量子机器学习综述 ② 能量基模型综述 ③ 二元分类变分视角 ④ 校准误差上界突破 ⑤ 树切片 Wasserstein ⑥ 资源分配预测必要性理论 |

---

## Ⅱ 代表性工作深度解读

### 1. 图神经网络与图学习的多维突破

| 编号 | 题目 | 主要贡献 | 方法亮点 | 任务/实验 |
|------|------|----------|----------|------------|
| **2** | **Efficient Sharpness‑Aware Minimization for Molecular Graph Transformer Models** | 将 SAM 迁移至图 Transformer 并削减计算成本，提升泛化 | ① 梯度近似：用前一步更新梯度估计扰动梯度 ② 损失景观近似：理论证明误差限于 SAM 期望损失的窄区间 | 六个分子图数据集，显著提升更新效率和泛化 |
| **9** | **RobGC: Towards Robust Graph Condensation** | 第一次将噪声抑制嵌入图凝练（GC）过程，实现噪声鲁棒的压缩图 | 使用凝练图作为反馈信号进行原图去噪；交替优化 + 标签传播 | 与多种 GC 方法兼容，在不同噪声水平下显著提升训练与推理精度 |
| **10** | **Toward Structure Fairness in Dynamic Graph Embedding** | 首个关注**动态**图嵌入结构公平的问题 | 双重去偏（趋势感知 + 对比学习）对高/低度节点分别去偏 | 动态链路预测任务上同时提升有效性和公平性 |
| **11** | **Self‑Explainable Temporal Graph Networks based on Graph Information Bottleneck** | 将信息瓶颈理论引入时序图网络，实现 **预测 + 解释** 一体化 | 为每个时间事件引入随机性，利用 Graph‑IB 捕获关键信息 | 在链路预测基准上超越现有解释模型，解释质量提升 |
| **12** | **CombAlign: Enhancing Model Expressiveness in Unsupervised Graph Alignment** | 系统分析 **表达能力** 对无监督图对齐的影响，提出 **混合 OT + WL‑式嵌入** | 交叉维特征交互、非均匀边际先验、传统最大匹配后处理 | 对齐准确率提升 14.5%（显著） |
| **14** | **AGSOA: Graph Neural Network Targeted Attack Based on Average Gradient and Structure Optimization** | 通过 **平均梯度** 消除局部最优，加入 **结构相似度/同质性** 约束提升攻击隐蔽性和迁移性 | 对比度 + 平滑梯度，可在 3‑8% 误分类率提升 | 在三个常用图数据集上验证 |
| **22** | **PPT‑GNN: A Practical Pre‑Trained Spatio‑Temporal Graph Neural Network for Network Security** | 首个面向 **实时入侵检测** 的预训练时空 GNN，使用自监督预训练降低标注需求 | 近实时预测，支持跨网络微调，仅需少量标注 | 在三公开网络流数据集上提升 10.38% 准确率，部署友好 |
| **34** | **One Fits All: Learning Fair Graph Neural Networks for Various Sensitive Attributes** | 采用 **不变学习** 视角一次训练即可适配任意敏感属性 | 将敏感属性视为混淆因子，利用分区 + 环境不变约束 | 多真实数据集上显著超越现有公平 GNN 方法 |
| **40** | **GraphKAN: Enhancing Feature Extraction with Graph Kolmogorov Arnold Networks** | 将 **KAN**（可学习激活函数） 替换 GNN 中的 MLP，避免信息丢失 | 直接在图层使用 KAN，保持端到端可微 | 在若干图分类基准上验证有效性 |
| **52** | **Unveiling the Hidden Structure of Self‑Attention via Kernel Principal Component Analysis** | 解释自注意力为 **核 PCA** 投影，提出 **RPC‑Attention**（鲁棒主成分注意力） | 通过核 Gram 矩阵的特征向量构造 value，提升抗噪性 | ImageNet‑1K、WikiText‑103、ADE20K 实验表明优势 |
| **53** | **Elliptical Attention** | 用 **Mahalanobis 距离** 替代点积，形成 **超椭圆邻域**，缓解表示坍缩 | 关注上下文相关方向，提高鲁棒性 | 在图像分类、分割、语言建模等任务上均优于基线 |

**共性趋势**  

1. **从“精度‑效率‑解释”三位一体出发**：GraphSAM、TGIB、PPT‑GNN 等均在提升模型表现的同时，关注计算开销或解释能力。  
2. **鲁棒性与噪声容忍**：RobGC、AGSOA、Elliptical Attention 均通过结构或距离层面的创新，提高对噪声/对抗扰动的抵抗。  
3. **公平/偏差消除向图学习渗透**：FairDGE、FairINV、DeCon（长尾半监督）表明公平性不是单独的监管问题，而是需要在模型结构层面系统设计。  
4. **理论驱动的表达能力分析**：CombAlign 用“判别能力”和“一一对应保证”提供了对齐模型的可解释性边界，为后续方法提供评估基准。  

### 2. 联邦学习、去中心化学习与隐私保护

| 编号 | 题目 | 核心贡献 | 方法要点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **6** | **Communication‑Efficient and Privacy‑Preserving Decentralized Meta‑Learning** | 首个在 **去中心化元学习** 场景下兼顾 **通信压缩** 与 **差分隐私** 的框架 LoDMeta | 本地辅助参数 + 随机扰动；理论收敛 & 隐私上界 | 在多组 few‑shot 数据集上与中心化元学习同等精度 |
| **13** | **Communication‑Efficient Federated Knowledge Graph Embedding with Entity‑Wise Top‑K Sparsification** | 通过 **实体级 Top‑K** 动态稀疏化显著降低每轮上传/下载参数量 | 上传：挑选变化最大的实体向量；下载：聚合后再 Top‑K 返回；间歇同步缓解异构性 | 三个 KG 数据集上几乎无性能下降的通信提升 |
| **20** | **A Resource‑Adaptive Approach for Federated Learning under Resource‑Constrained Environments** | 提出 **Fed‑RAA**：根据客户端计算/通信能力分配 **模型碎片**，实现异步更新 | 片段分配：在线贪婪算法；理论证明收敛 | MNIST / CIFAR‑10 / CIFAR‑100 实验显示显著加速且保持公平性 |
| **33** | **DRACO: Decentralized Asynchronous Federated Learning over Row‑Stochastic Wireless Networks** | 在 **全去中心化、行随机 gossip** 网络上实现 **异步 SGD**，解耦通信与计算时间线 | 连续通信模型 + 计算‑通信调度分离；支持 straggler | 数值实验验证收敛性和容错能力 |
| **38** | **Bayes' capacity as a measure for reconstruction attacks in federated learning** | 用 **信息论量化信息流** 框架界定 **DP‑SGD** 对重建攻击的泄露上限（Bayes capacity） | 通过 **Sibson 互信息** 计算上界；实验展示该度量对比传统全局灵敏度更紧 | 对比多种 DP‑SGD 机制的泄露量，验证度量有效性 |

**共性趋势**  

- **去中心化 + 本地化**：LoDMeta、DRACO、Fed‑RAA 均强调不依赖中心服务器，适应异构网络和资源受限的 IoT 场景。  
- **通信压缩新思路**：Entity‑Wise Top‑K 与模型碎片化分别在 **参数维度** 与 **模型结构** 上进行稀疏化，显著提升带宽利用率。  
- **隐私分析深化**：
