# 2021-04-01 · cs.LG · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑04‑01 **cs.LG** 当日研究动态报告  
**共 34 篇论文**（第 1/1 部分）  

---

## Ⅰ. 热点概览  

| 主题 | 代表性论文 | 研究趋势 |
|------|------------|----------|
| **公平性、偏差与模型选择** | ① *Are Bias Mitigation Techniques for Deep Learning Effective?*、20 *Model Selection's Disparate Impact…* | 对偏差缓解算法的严格评估、模型选择环节对公平性的潜在影响，呼吁更统一、可复现的评估协议。 |
| **图神经网络与图结构学习** | ② *Sub‑GMN…*、18 *Bayesian Graph Convolutional Network…*、23 *BRepNet…*、25 *GABO…* | 从子图匹配到贝叶斯图卷积，再到直接在 B‑rep CAD 数据上做卷积，图结构的表示学习正向更细粒度、更不依赖手工特征的方向发展。 |
| **联邦学习、分布式训练与通信** | 9 *On the Convergence Time of Federated Learning…*、10 *Federated Few‑Shot Learning…*、19 *PyVertical…*、28 *Reservoir‑Based Distributed Machine Learning…* | 将无线信道不完善、少样本学习、特征水平垂直划分以及硬件受限的边缘节点纳入联邦学习框架，关注收敛时间、通信成本与隐私。 |
| **鲁棒性 / 对抗防御** | 8 *Domain Invariant Adversarial Learning*、21 *TRS: Transferability Reduced Ensemble*、31 *No Cost Likelihood Manipulation…*、30 *Coalitional strategies for efficient individual prediction explanation*（解释层面） | 通过域不变特征、梯度正交+模型平滑、后处理的条件风险最小化等手段降低对抗转移率与提升解释可信度。 |
| **训练效率与硬件友好实现** | 3 *Fast Jacobian‑Vector Product…*、4 *Optimizer Fusion*、6 *Using Python for Model Inference in Deep Learning*、7 *The Compact Support Neural Network* | 关注计算图层面的加速（JVP、优化器融合）以及在 Python 环境下的高效推理，兼顾易部署与硬件亲和性。 |
| **新型神经网络结构与理论** | 13 *Learning with Neural Tangent Kernels in Near Input Sparsity Time*、16 *Learning Rates for Multi‑task Regularization Networks*、29 *Reconciling the Discrete‑Continuous Divide…*、32 *Novel DNNs for Stiff ODEs* | 将 NTK 近似、向量值 RKHS 学习率分析、离散/连续混合信息论、刚性 ODE 近似等理论工具引入大规模学习与科学计算。 |
| **持续学习、元学习与强化学习** | 12 *Avalanche*、11 *Optimization Algorithm for Feedback and Feedforward Policies…*、15 *Touch‑based Curiosity*、5 *Variational Inference MPC using Tsallis Divergence* | 通过持续学习库、组合反馈/前馈策略、触觉驱动好奇心以及基于 Tsallis 散度的 VI‑MPC，探索更稳健、样本高效的学习范式。 |
| **应用导向的深度学习** | 14 *Latent Space Data Assimilation…*、22 *Is Label Smoothing Truly Incompatible with Knowledge Distillation…*、24 *ProcessTransformer*、34 *Prediction of Solar Radiation Using ANN*、27 *Confidence Calibration for Domain Generalization…* | 把深度模型嵌入气象数据同化、业务流程预测、太阳辐射预测等实际场景，并进一步探讨校准、知识蒸馏等细节。 |

> **总体趋势**：2021 年 4 月初的机器学习研究正从“构建更大、更深的网络”转向**“更安全、更公平、更高效、可解释”**的多维度需求。方法层面出现大量**统一评估协议**、**硬件友好实现**以及**跨域/跨任务泛化**的探索；图结构和时序/轨迹建模继续向更丰富的表示空间（如 B‑rep、贝叶斯图）扩展。

---

## Ⅱ. 主题细分与代表性工作  

### 1. 公平性、偏差缓解与模型选择的公平影响  

| 编号 | 贡献要点 | 方法细节 | 实验与发现 |
|------|----------|----------|------------|
| **①** *Are Bias Mitigation Techniques for Deep Learning Effective?* | - 提出统一的评估协议、度量指标以及 **Biased MNIST** 数据集；<br>- 在同一网络架构与超参策略下复现 7 种最先进偏差缓解算法； | 采用 **visual question answering (VQA)** 与 **Biased MNIST** 两大基准，分别考察隐藏偏差与多源偏差的鲁棒性； | 发现现有算法：<br>① 利用隐藏偏差；② 难以伸缩至多种偏差形式；③ 对调优集合极度敏感。强调需更严格的评估。 |
| **20** *Model Selection's Disparate Impact in Real‑World Deep Learning Applications* | - 研究模型选择阶段（度量选择）对不同人口群体公平性的潜在影响； | 以真实医用影像数据训练深度模型，比较不同衡量指标（如仅考虑平均精度 vs. 考虑变异性）的模型选择结果； | 实验证明：若仅使用不考虑波动的指标，模型选择的结果会在族群间产生显著差异，提示“模型选择本身也是公平风险点”。 |

**共同点**：两篇工作都从 **评估协议** 入手，指出 **偏差/公平** 并非单靠训练阶段即可解决，而是贯穿 **数据、算法、模型选择** 全链路。  

**建议关注**：后续研究可考虑在 **自动化模型选择** 流程中加入 **公平性约束**，并将 **Biased MNIST** 作为统一基准。

---

### 2. 图神经网络与图结构学习  

| 编号 | 关键创新 | 细节或实现 |
|------|----------|-----------|
| **②** *Sub‑GMN: The Neural Subgraph Matching Network Model* | - 首次端到端学习 **子图匹配**，可处理 **可变查询图**；<br>- 结合 **图表示学习**、**度量学习** 与 **注意力机制**；<br>- 直接输出 **节点‑到‑节点匹配列表**。<br>实验表明在两个数据集上 **准确率提升 12.21% / 3.2%**，且 **运行时间 20‑40×** 快于 FGNN。 |
| **18** *Bayesian Graph Convolutional Network for Traffic Prediction* | - 将 **图结构视为随机变量**，使用 **贝叶斯生成模型** 融合 *(1) 常量邻接矩阵*（捕获物理路网） 与 *(2) 可学习邻接矩阵*（捕获负相关）；<br>- 通过 **Monte Carlo dropout** 近似后验。<br>- 在 5 大真实交通数据集上超越最先进方法。 |
| **23** *BRepNet: A topological message passing system for solid models* | - 直接在 **CAD B‑rep** 数据结构上进行卷积；<br>- 定义 **基于共向 coedge** 的卷积核；<br>- 发布 **Fusion 360 Gallery**（35k+ 标注模型）数据集。<br>- 相比基于网格/点云的方法取得更高分割精度。 |
| **25** *GABO: Graph Augmentations with Bi‑level Optimization* | - 在 **ogbg‑molhiv** 上使用 **双层优化** 学习图增强策略；<br>- 将 **GIN** 与 **虚拟节点** 结合的生成器进行增强，获得 **77.77% ROC‑AUC**，是该分类器的最佳增强方式。 |

**共性**：均围绕 **图结构的更精细表达**（子图、贝叶斯不确定、CAD 拓扑、自动增强），并在 **可扩展性** 与 **推理速度** 上实现显著提升。  

**差异**：  
- Sub‑GMN 强调 **匹配任务** 与 **可变查询**；  
- BGCN 与 BRepNet 关注 **预测/分割** 场景中的 **结构不确定**；  
- GABO 则把 **增强策略** 纳入 **双层优化**，体现 **元学习** 思路。  

**趋势预测**：未来图学习将更倾向于 **直接操作原始图形数据结构**（如 B‑rep），并结合 **贝叶斯/不确定性** 与 **自动增强**，以服务交通、CAD 等工业级任务。

---

### 3. 联邦学习、分布式训练与通信效率  

| 编号 | 研究焦点 | 方法与实验 |
|------|----------|-----------|
| **9** *On the Convergence Time of Federated Learning Over Wireless Networks Under Imperfect CSI* | - 将 **信道状态信息 (CSI) 不完整** 纳入联邦学习收敛时间分析；<br>- 引入 **传输速率阈值**，丢弃低速客户端；<br>- 实验显示通过忽略无法维持最小速率的客户端，可显著缩短收敛时间。 |
| **10** *Federated Few‑Shot Learning with Adversarial Learning* | - 目标：**少样本** 联邦学习；<br>- 通过 **模型间 divergence 正则化** 与 **对抗式特征学习**，避免客户端模型决策边界不一致；<br>- 在视觉任务提升 **>10%**，语言任务提升 **5%**。 |
| **19** *PyVertical: A Vertical Federated Learning Framework for Multi‑headed SplitNN* | - 提供 **Vertical Federated Learning**（特征水平划分）框架；<br>- 使用 **Private Set Intersection** 关联跨拥有者的 ID；<br>- 示例为 **双头 SplitNN** 在 MNIST 上的纵向分布训练。 |
| **28** *Reservoir‑Based Distributed Machine Learning for Edge Operation* | - 利用 **Deepdelay Loop Reservoir Computing (DLR)** 在资源受限 **RF 边缘传感器** 上实现 **在位训练**；<br>- 通过 **Delay‑loop** 将数据分离后，使用轻量 **Ridge Regression** 完成分类；<br>- 在 **射频发射体识别** 与 **协议识别** 中实现 **高精度+低功耗**；<br>- 支持 **分布式聚合**，通信开销极低。 |

**共性**：四篇均聚焦 **现实约束**（无线信道、极少样本、特征分割、硬件资源）对联邦/分布式学习的影响，并通过 **算法层面（阈值、正则化、加密匹配、硬件友好模型）** 进行适配。  

**亮点**：  
- **9** 提出 **基于统计 CSI 的收敛优化**，为无线边缘 FL 提供理论支撑。  
- **10** 将 **对抗学习** 引入 **few‑shot** 联邦框架，实现任务泛化。  
- **19** 通过 **Private Set Intersection** 让 **数据所有者不泄露原始特征**，实现跨企业合作的技术原型。  
- **28** 将 **Reservoir Computing** 与 **分布式训练** 结合，突破传统深度网络在边缘的计算瓶颈。

**趋势**：随着 **5G/6G** 与 **IoT** 的普及，**信道感知、资源受限模型、加密协作** 将成为联邦学习的核心设计维度。

---

### 4. 对抗鲁棒性、转移性与解释  

| 编号 | 主要贡献 | 实验结论 |
|------|----------|----------|
| **8** *Domain Invariant Adversarial Learning (DIAL)* | - 在 **自然 → 对抗** 域之间引入 **Domain Adversarial Neural Network (DANN)** 变体，实现 **特征域不可区分**；<br>- 可作为 **模块化插件** 融入任意对抗训练流程。 | 在多项基准上提升 **鲁棒性** 与 **标准精度**。 |
| **21** *TRS: Transferability Reduced Ensemble* | - 理论分析 **对抗转移性** 的充分条件；<br>- 提出 **梯度正交 + 模型平滑** 双约束的 **Transferability Reduced Smooth (TRS)** 训练策略；<br>- 与 6 种最先进集成基线在 8 种白盒攻击上显著优于。 |
| **30** *Coalitional strategies for efficient individual prediction explanation* | - 通过检测 **属性子集（coalitions）** 影响预测，提供 **解释**；<br>- 与 **SHAP** 相比在 **计算时间** 上大幅缩减，且保持可接受精度。 |
| **31** *No Cost Likelihood Manipulation at Test Time for Making Better Mistakes* | - 使用 **Conditional Risk Minimization (CRM)** 在推理阶段 **后处理** 预测，基于 **层级代价矩阵** 调整错误结构；<br>- 只需少量代码改动，可在任何交叉熵模型上使用，显著降低 **层级错误距离**。 |

**共性**：四篇都围绕 **“错误的质量”** 而非仅仅 “错误率”。从 **特征域对齐**（DIAL）到 **梯度/平滑约束**（TRS），再到 **解释的高效性**（Coalitional）以及 **后处理的风险最小化**（CRM），形成了 **提升模型可靠性、可解释性、以及错误代价控制** 的完整链条。  

**趋势**：未来对抗防御不再是单一的 **对抗训练**，而是 **多层次**（特征不变、模型平滑、后置风险最小化）以及 **解释驱动**（属性子集） 的协同体系。

---

### 5. 训练效率与硬件友好实现  

| 编号 | 方法概览 | 加速点 |
|------|----------|--------|
| **3** *Fast Jacobian‑Vector Product for Deep Networks* | - 针对 **Continuous Piecewise Affine** 激活（Leaky‑ReLU、max‑pool、maxout）设计 **快速 JVP** 计算；<br>- 与现有最快实现相比 **平均 2×** 加速；<br>- 完全 **不依赖自动微分**，只需少量代码改动。 |
| **4** *Optimizer Fusion: Efficient Training with Better Locality and Parallelism* | - 将 **优化器更新** 与 **前向/反向** 计算 **融合**，改善 **数据局部性** 与 **并行度**；<br>- 在多配置实验中 **最高 20%** 训练时间缩减；<br>- 兼容所有迭代优化器（即 **plug‑in**）。 |
| **6** *Using Python for Model Inference in Deep Learning* | - 通过 **多 Python 解释器** 同进程运行，实现 **可伸缩推理**；<br>- 设计 **新容器格式** 同时存放 **Python 代码 + 数据**，省去 **TensorFlow Graph / TorchScript** 导出步骤；<br>- 对大模型性能持平，小模型因解释器开销仍保持可伸缩。 |
| **7** *The Compact Support Neural Network* | - 提出带 **紧支撑（compact support）** 的神经元（ReLU + 形状参数），输出在有限域外为
