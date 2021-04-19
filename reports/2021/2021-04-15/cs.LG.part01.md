# 2021-04-15 · cs.LG · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑15 cs.LG 当日研究动态报告**  
（共 42 篇论文）  

---

## 一、热点研究方向概览  

| 方向 | 代表性论文（序号） | 关注点 |
|------|-------------------|--------|
| **1. 模型压缩、低精度/高效推理** | 9 《All-You-Can-Fit 8‑Bit Flexible Floating‑Point…》、25 《Efficient Click‑Through Rate Prediction…》 | 通过可配置的 8‑bit 浮点格式（FFP8）或直接使用 **tabular learning** 替代传统巨型 DNN，实现 **≤0.3 %** 的精度损失并显著降低存储/带宽需求。 |
| **2. 隐私保护与安全** | 10 《Fast Private Parameter Learning…》、26 《See through Gradients: Image Batch Recovery via GradInversion》 | ① 使用 **secret‑sharing** 的整数除法实现对 **Sum‑Product Networks** 的分布式参数学习；② 通过 **GradInversion** 证明即使在大批量、深层 ResNet 上，梯度仍泄露完整输入图像，提示梯度聚合并非安全防护的万金油。 |
| **3. 联邦学习 & 去中心化拓扑** | 12 《D‑Cliques…》、21 《FedSAE…》、35 《Personalized Semi‑Supervised Federated Learning…》、36 《Efficient Ring‑topology Decentralized Federated Learning…》 | 通过 **拓扑设计**（D‑Cliques、Ring）缓解 **数据/系统异构**；利用 **自适应任务分配**（FedSAE）或 **半监督+主动学习**（FedAR）提升收敛速度与精度；实验均在 1000 节点规模下展示 **90 %+** 的通信/边数削减。 |
| **4. 可解释性 & 解释框架** | 13 《Facilitating Machine Learning Model Comparison and Explanation Through A Radial Visualisation》、15 《NICE: An Algorithm for Nearest Instance Counterfactual Explanations》、41 《LEx: A Framework for Operationalising Layers of Machine Learning Explanations》 | **RadialNet Chart** 用 **递归生成的线/弧** 同时展示模型性能、特征重要性；**NICE** 通过最近异类实例实现全模型、全预测的 **稀疏/近似/可行** 反事实；**LEx** 将解释需求映射到 **情感敏感度** 与 **决策风险** 两维度的层级框架。 |
| **5. 不确定性建模 & 区间数据** | 4 《Towards Handling Uncertainty‑at‑Source in AI – A Review and Next Steps for Interval Regression》 | 用 **区间** 代替标量，系统评估 **线性区间回归** 方法的 **数学一致性** 与 **可解释可视化**，并提出确保模型在整个区间上保持闭合性的改进。 |
| **6. 图神经网络新几何** | 18 《Lorentzian Graph Convolutional Networks》 | 将 **超曲率（Lorentzian）** 坐标系下的特征变换、激活、邻域聚合实现 **严格遵循双曲几何**，在 **树形/层级结构图** 上显著降低嵌入失真。 |
| **7. 强化学习新方法** | 7 《Conditional Action Trees》、19 《Curiosity‑Driven Exploration via Latent Bayesian Surprise》、30 《An \(L^2\) Analysis of Reinforcement Learning…》、42 《Predictor‑Corrector TD Learning》 | ① **Conditional Action Trees** 用层级子空间分解降低离散动作空间维度；② **Latent Bayesian Surprise** 在 **潜在动力学空间** 计算信息增益，提升对 **随机转移** 的鲁棒探索；③ 通过 **曲率自适应步长** 与 **Predictor‑Corrector** 方案提升 **Monte‑Carlo** 与 **TD(0)** 收敛速度。 |
| **8. 连续学习与记忆重放** | 17 《Rehearsal revealed: The limits and merits of revisiting samples in continual learning》 | 发现 **Rehearsal** 在保持低损失域的同时易导致 **记忆过拟合**，并提供 **任务级** 与 **样本级** 的系统性实验验证。 |
| **9. 少样本学习任务生成** | 5 《Embedding Adaptation is Still Needed for Few‑Shot Learning》 | 引入 **ATG**（**A**daptive **T**ask **G**eneration）聚类框架，控制训练/测试任务信息共享度，生成 **易‑中‑难** 三类新基准，重新评估 **梯度‑基** 与 **度量‑基** 方法的相对表现。 |
| **10. 医疗与健康 AI** | 27 《Demographic‑Guided Attention…》、33 《Machine Learning Approaches for Type 2 Diabetes Prediction…》、39 《Tracking agitation in people living with dementia…》、40 《Assessment of deep learning based blood pressure prediction…》 | ① 在 **fMRI** 上加入 **人口统计引导注意力** 提升对 **神经疾病异质性** 的辨识；② 提出从 **识别‑分层‑干预‑测量** 四阶段对 **2型糖尿病** 的全链路预测框架；③ 通过 **多模态可穿戴** 实现 **失调行为（agitation）** 自动检测（AUC ↑0.062）；④ 对 **PPG/rPPG** 进行 **分段参数化** 与 **个性化微调**，展示血压预测误差随血压分布稀疏程度的上升趋势。 |
| **11. 能源系统 & 非侵入式负荷监测** | 1 《State and Topology Estimation…》、31 《A Novel Hybrid Deep Learning Approach for Non‑Intrusive Load Monitoring…》 | ① 使用 **双 DNN** 完成 **配电网拓扑识别** 与 **三相不平衡状态估计**，在 **SMD** 稀缺条件下仍比传统方法更准；② **LSTM+CNN** 端到端 **序列‑序列** 框架在 **REFIT** 数据上实现 **95.93 %** 的准确率提升。 |
| **12. 多模态/音频/时序** | 2 《Attentive max feature map…》、24 《HIVE‑COTE 2.0…》 | ① **Attentive max feature map** 将 **注意力** 与 **最大特征映射** 结合，实现 **DCASE‑2020/2021** 单模型最佳表现；② **HIVE‑COTE 2.0** 通过新子模型 **TDE**、**DrCIF** 与 **Arsenal (ROCKET ensemble)** 将 UCR 与 UEA 基准的准确率整体提升。 |

---

## 二、代表性工作深度解读  

### 1. 深度学习驱动的配电网状态与拓扑估计  
**论文 1** 提出 **两套 DNN**（分别用于 **Topology Identification (TI)** 与 **Distribution System State Estimation (DSSE)**），在 **同步相量测量装置 (SMD)** 部署稀缺的真实时间场景下仍能实现 **准确性提升**、**SMD 数量减少**。论文还给出 **数据‑驱动的 SMD 选址策略**，并在 **非高斯噪声** 环境中验证鲁棒性。对电力系统的 **实时监控** 与 **自愈** 提供了可落地的深度学习方案。  

### 2. 注意力‑最大特征映射在声景分类中的突破  
**论文 2** 通过 **Attentive Max Feature Map** 同时保留 **注意力加权信息** 与 **最大激活信息**，克服单纯注意力可能“过度丢弃”有效特征的缺陷。结合 **多任务学习**（引入抽象标签）实现 **DCASE‑2020 Subtask A** 单模型 **SOTA**，且参数量显著低于竞争模型；在 **DCASE‑2021** 中排名第 4。  

### 3. 迭代对齐流（Iterative Alignment Flows）  
**论文 3** 解决 **多分布对齐**（fair representation、domain adaptation）时常见的 **独立流** 与 **对抗学习** 计算负担。受 **一维最优传输** 启发，提出 **迭代两步**：① 变分逼近分布散度；② 基于闭式 **OT 对齐映射** 的可逆变换。算法 **无需对抗网络**、计算成本低，且天然支持 **>2 分布** 对齐。  

### 4. 区间回归综述与方法改进  
**论文 4** 系统评测了 **区间线性回归** 的 **状态‑‑‑‑‑‑‑‑‑**（保数学一致性），并针对 **模型在区间算子上的封闭性** 提出 **扩展方案**。实验涵盖 **合成 & 真实** 数据集，配合 **新型可视化**（区间预测图）提升解释性。为 **不确定性‑at‑source**（传感器、人工测量）在 AI 中的直接建模奠定基础。  

### 5. ATG：自动任务集合生成器  
**论文 5** 通过 **聚类 + 信息共享约束** 生成训练/测试任务集合，避免了 **同分布假设** 与 **语义依赖** 两大评估偏差。实验显示，在 **更具挑战** 的任务集合上，**梯度‑基** 方法（原被认为弱）能够 **超越度量‑基** 方法，重新解读少样本学习的 **方法优劣**。  

### 6. 神经快照集成（NeuSE）  
**论文 6** 将 **协同过滤** 的 **中间快照模型** 视为 **多样化基学习器**，并使用 **记忆网络** 对每个 **用户‑物品对** 动态加权。相较于单一全局模型，**相对误差提升
