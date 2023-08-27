# 2023-08-22 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑08‑22 **cs.LG** 当日研究动态报告  

## 一、热点方向概览  

| 方向 | 涉及篇数（≈） | 代表性论文 | 主要研究动机 |
|------|--------------|------------|--------------|
| **图神经网络 / Graph Transformer** | 4 | 1、2、33、31（间接涉及） | ① 提升长距离、层次结构的注意力表达（HDSE）<br>② 将图结构嵌入体育竞技数据（Volleyball GNN）<br>③ 融合类标签提升无监督异常检测（CLAD）<br>④ 大模型调度中的图结构路由（Tryage） |
| **联邦学习 & 隐私保护** | 5 | 9、10、18、24、41 | ① 多模态大模型的行业垂直联合训练（Multimodal FL）<br>② 医疗PCOS治疗的隐私‑安全预测（FL for PCOS）<br>③ 数据‑自由后门防御（FilterFL）<br>④ 通过内部跨层梯度缓解系统异构（InCo Aggregation）<br>⑤ 基于变分密度传播的连续学习（VDP‑CL） |
| **强化学习 / 探索鲁棒性** | 4 | 14、16、19、41 | ① 约束MDP中的鲁棒拉格朗日与对抗策略（Robust Lagrangian RCPG）<br>② 形成感知的多智能体探索（FoX）<br>③ “谨慎估计、敢于探索” 的双Q软max 方案（Greedy‑Q）<br>④ 通过不确定性传播实现无灾难遗忘的持续学习（VDP‑CL） |
| **不确定性估计 / OOD 检测** | 3 | 17、26、37 | ① 基于注意力拓扑特征的Transformer不确定性（Topo‑UE）<br>② BROAD 基准的多样分布迁移检测（Broad OOD）<br>③ 通过Hessian‑Gradient对齐提升领域通用性（Hessian Alignment） |
| **自监督、表示学习 & 大模型调度** | 3 | 23、31、15 | ① 系统化梳理自监督视觉表示（Survey）<br>① “Tryage” 实时路由LLM专家模型（LLM Router）<br>③ 量子启发的机器学习综述（QiML Survey） |
| **计算化学 / 神经力场** | 2 | 3、12 | ① xxMD 数据集填补 MD17 只能覆盖平衡结构的空白（Reactive xxMD）<br>② 基于Tennessee Eastman 过程的域适应 benchmark（DA‑TEP） |
| **机器学习系统、编译、加速** | 2 | 4、29 | ① 基于关键路径线性聚类的自动任务并行（Ramiel）<br>② 线性元胞自动机驱动的 Reservoir Computing（ReLiCADA） |
| **公平性、偏差、可解释性** | 5 | 13、20、35、47、44 | ① 对 ML 研究中系统性偏差的系统性分类（Bias Survey）<br>② 目标导向的数据增广用于偏差缓解（TDA）<br>③ “两列表比一列表” 的人‑模型协同决策分析（Joint Decision）<br>④ 负责 AI 的数据收集度量框架（RAI）<br>⑤ 计数因果去偏模型（FLMD） |
| **应用层面多样化** | 7 | 6、7、42、43、48、40、45 | ① 通过段‑RNN 重塑长序列时间预测（SegRNN）<br>② 多模态时空建模的跨模学习框架（Simple Multi‑mode ST）<br>③ 深度神经算子在海洋预测中的可行性（Neural Operator‑Ocean）<br>④ 融入非局部 LWR 的物理感知 NN（PIDL‑Traffic）<br>⑤ 高通量 FEA + ML 预测碳纤维电池壳的碰撞性能（FEA‑ML）<br>⑥ 通过专家假设加速化学 BO（HypBO）<br>⑦ 物理贴片实现的免模型后门攻击（PatchBackdoor） |

> **总体趋势**：  
> 1. **大模型与隐私** 仍是热点，尤其在多模态垂直行业的 **联邦学习** 场景中，出现了 **模型聚合、异构系统、数据质量提升** 等细化技术。  
> 2. **图结构** 正在向更强的 **层次/距离编码**（HDSE）和 **跨模态/跨任务**（CLAD、Volleyball GNN）扩展。  
> 3. **不确定性** 与 **OOD 检测** 从仅关注 “未知类别” 向 **分布迁移多样性**（BROAD）和 **内部几何（拓扑、Hessian）** 迁移学习转变。  
> 4. **强化学习** 的探索/鲁棒性研究正借助 **形式化的拉格朗日/对抗策略** 与 **形成感知**（FoX）等新视角。  
> 5. **可解释性与公平性** 继续渗透不同任务：从 **偏差分类** 到 **针对特定偏差的插入式数据增强**（TDA），再到 **Rashomon集合** 的可信解释（Rashomon DETECT）。  

---

## 二、代表性工作详解  

### 1. Graph Transformers 与图结构编码  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 | 亮点 |
|------|----------|----------|-----------|------|
| **[1] Enhancing Graph Transformers with Hierarchical Distance Structural Encoding** | 提出 **Hierarchical Distance Structural Encoding (HDSE)**，在注意力层显式建模多层次距离；理论证明 HDSE 在表达能力上优于最短路距离。 | 将 HDSE 与任意 Graph Transformer 的 **位置编码** 并行融合；针对大规模图提出 **高层 HDSE**（线性 Transformer 的层次偏置）。 | 在 7 个图分类/回归数据集、11 个大规模节点分类（最大 10⁹ 节点）上显著提升。 | ① 兼容现有 Transformer；② 支持 **超大图**（10⁹）训练；③ 通过层次距离捕获社区/层级结构。 |
| **[2] Graph Encoding and Neural Network Approaches for Volleyball Analytics** | 构造 **contact‑by‑contact 的图编码**，把每一次球触碰视为节点并加入时空关联；使用 GNN 解决三项预测任务。 | 对现有公开排球数据 **无额外采集**，仅通过图结构增强上下文信息；对比多种 GNN 与基线模型。 | 任务包括 **rally outcome、set location、hit type** 预测；实验显示加入图编码后准确率提升 5%~12%。 | ① 示范 **体育数据** 中图建模的可行性；② 通过 **去除拦网击球** 简单调整即显著提升；③ 强调 **模型架构匹配任务** 的重要性。 |
| **[33] Class Label‑aware Graph Anomaly Detection (CLAD)** | 通过 **少量类标签** 辅助无监督图异常检测；提出 **跨类标签的特征传播模块**。 | 在 GNN 框架中加入 **标签感知层**，在仅有少数标记节点的情况下提升异常分数判别。 | 在 10 个真实图异常检测基准上均优于纯无监督方法，即使 **无类标签** 也表现稳健。 | ① 证明 **类标签信息** 对结构异常检测的增益；② 方法实现 **少标注** 场景的高效利用。 |

### 2. 联邦学习、隐私与大模型  
| 论文 | 核心贡献 | 方法特点 | 数据/实验 | 亮点 |
|------|----------|----------|-----------|------|
| **[9] Federated Learning in Big Model Era: Domain‑Specific Multimodal Large Models** | 首次在 **多模态大模型** 场景下系统化提出 **联邦学习框架**，支持跨企业垂直领域协同训练。 | 结合 **数据质量提升、效率微调、激励机制**；案例为 **城市安全运营管理**（能源、社区、城市运营）。 | 实验显示多家企业共同训练后，模型在能源设施安全、社区安防等任务上 **显著提升**（相对提升 8%–15%）。 | ① 将 **大模型** 与 **FL** 结合，可在不泄露私有数据的前提下实现行业级智能服务；② 提出 **行业生态合作** 的技术路线图。 |
| **[10] Federated Learning on Patient Data for Privacy‑Protecting Polycystic Ovary Syndrome Treatment** | 将 FL 应用于 **PCOS** 治疗药物推荐的合成患者数据集。 | 对比多种 **FL 聚合算法**（FedAvg、FedProx 等），证明在 **隐私保护** 前提下仍能学习有效的药物选择模型。 | 在合成 PCOS 数据上，各 FL 方案均达到 **>85%** 的预测准确率，且 **隐私泄漏风险** 低于单机集中训练。 | ① 首例 **妇科内分泌** 领域的 FL 实验；② 为 **医学 FL** 提供可复制的基准。 |
| **[18] FilterFL: Knowledge Filtering‑based Data‑Free Backdoor Defense for Federated Learning** | 提出 **数据‑自由触发生成 + 知识过滤** 的后门防御；利用 **全局模型差异** 快速生成潜在触发图像并过滤。 | 通过 **旧模型 vs 新模型的差分特征** 捕获触发学习快的子网络；过滤策略基于 **图像对模型输出的影响度**。 | 在 IID 与非 IID 场景下，防御 **80% 恶意客户端** 时仍保持 **>95%** 的主模型准确率；优于七个 SOTA 防御方法。 | ① 只需 **全局模型**，无需访问客户端原始数据；② 兼容现有 FL 体系，开创 **“数据‑免费”** 防御思路。 |
| **[24] Internal Cross‑layer Gradients for Extending Homogeneity to Heterogeneity in Federated Learning** | 通过 **内部跨层梯度（InCo Aggregation）** 在 **同构 FL** 方法中提升对 **系统异构** 的适应性。 | 在服务器端构造 **浅层‑深层梯度混合**，无需额外通信；可直接套用 FedAvg、FedProx、FedNova、Scaffold、MOON。 | 在多个异构实验（CNN、Transformer）上，InCo 提升 **3%‑7%** 的全局精度并加速收敛。 | ① 揭示 **层级相似性** 与 **客户端性能** 的正相关关系；② 通过 **梯度重加权** 解决异构问题，代码开源。 |
| **[41] Variational Density Propagation Continual Learning** | 将 **贝叶斯变分密度传播** 与 **MDL 原则** 融合，实现 **无 Monte‑Carlo** 的持续学习。 | 通过 **闭式 ELBO** 传播均值、协方差；在每个任务之间最小化 **KL**，实现参数稀疏化。 | 在 Split‑MNIST、Split‑CIFAR10、TinyImageNet 等增量任务上，忘记率下降 **30%‑45%**，模型参数增长 < 15%。 | ① 为 **连续学习** 提供 **无采样、低成本** 的不确定性估计方案；② 同时兼顾 **记忆节约** 与 **性能**。 |

### 3. 强化学习、探索与鲁棒性  
| 论文 | 核心贡献 | 方法特点 | 任务/实验 | 亮点 |
|------|----------|----------|-----------|------|
| **[14] Robust Lagrangian and Adversarial Policy Gradient for Robust Constrained MDPs** | 提出 **RCPG‑Robust Lagrangian** 与 **Adversarial RCPG** 两种改进，直接在 **拉格朗日** 上求最坏转移动力学。 | 对抗式学习 **最坏转移策略**（梯度下降），而非基于排序的离散求解；理论上推导 **鲁棒拉格朗日梯度**。 | 在 **库存管理** 与 **安全导航** 两个约束 RL 环境中，显著超越传统 RCPG、非约束基线。 | ① 解决 **RCPG** 只对价值函数鲁棒的问题；② **对抗学习** 让最坏动力学可增量更新。 |
| **[16] FoX: Formation‑aware exploration in multi‑agent reinforcement learning** | 引入 **形成等价关系**，在多智能体空间中只探索 **有意义的形成**；利用局部观测推断当前形成。 | 通过 **形成感知奖励** 鼓励智能体走向 **多样形成**；无需全局观测。 | 在 **Google Research
