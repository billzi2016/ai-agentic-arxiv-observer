# 2023-02-01 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑02‑01   cs.LG   当日研究动态报告**

---

## 一、热点方向概览

| 方向 | 包含的主要论文（序号） | 研究动机/核心问题 | 近期发展趋势 |
|------|------------------------|-------------------|----------------|
| **1. 优化与训练加速** | 1、9、18、31、40、45、62 | 大模型的非凸优化、收敛速度、学习率自适应、带约束的随机近似 | 多阶段/分层学习、**预测权重**、**超参数‑免费**的学习率调度、利用问题结构（如准凸）实现更低计算开销 |
| **2. 模型压缩、量化与知识蒸馏** | 7、12、45、55 | 在资源受限设备上部署 GNN、CNN 等深度网络 | **聚合感知量化** (A²Q) 依据节点聚合强度自适应位宽、系统化的 **图上知识蒸馏** 调研、张量网络聚类展示压缩后仍保持 SOTA 性能 |
| **3. 稳健性、可证性与防御** | 8、11、44、46、61、67 | 对抗样本、分布外鲁棒、随机平滑的认证半径、后门检测、预测多样性 | **环境标签平滑** 提升 DAT 稳定性、**准凹优化** 让随机平滑获得更大认证半径、**移动目标防御** 在恶意软件检测中的局限性、**通用对抗扰动** 用于后门检测 |
| **4. 生成模型 & 扩散模型** | 4、37、51、57、54 | 高维概率分布建模、样本质量‑覆盖权衡、物理驱动生成 | **分数扩散 + 超分辨率** 实现日尺度太阳辐照预测、**条件流匹配 (CFM/OT‑CFM)** 让 CNF 训练更高效、**扩散模型作为粗粒子力场**、**稳定目标场** 在训练目标上做方差‑偏差权衡 |
| **5. 图神经网络 & 物理仿真** | 6、7、48、56、38、32、33 | 大规模图表示、几何不变性、物理模拟 surrogate | **张量网络密度聚类** 用 fidelity 定义密度、**聚合感知量化** 针对 GNN 拓扑、**图神经算子** 在空间转录组上提升组织分类、**等变消息传递** (EMPNN) 处理晶体对称性、**梯度‑自由线性 GNN** 解决 over‑smoothing |
| **6. 联邦学习、隐私与安全** | 10、47、69、46、41 | 跨设备数据协同、通信压缩、差分隐私、能耗感知 | **FS‑GAN** 用联邦自监督生成/分类混合流、**DoCoFL** 首次关注下行压缩、**各向异性 Langevin** 在隐私‑效能权衡上展示优势、**PII 泄露** 对 GPT‑2 的系统评估 |
| **7. 强化学习 & 控制** | 14、58、43、59、23、68 | 连续控制、离线 RL、任务共享、少样本学习 | **HJ‑B‑PPO** 将 PINN 约束引入 PPO、**Q‑switch Mixture of Policies** (QMP) 通过跨任务行为共享提升样本效率、**Distillation Policy Optimization** 统一 on‑policy 与 off‑policy 数据、**选择性不确定性传播** 在离线 RL 中平衡分布移位 |
| **8. 可解释性、因果 & 预测解释** | 2、13、15、39、46、66 | 解释模型决策、发现潜在对称性、政治意识形态预测、Shapley 值近似 | **TwinExplainer** 为汽车数字孪生提供三层解释 pipeline、**LieGAN** 自动发现 Lie 群对称性、**过滤上下文** 将中性/立场向量解耦、**USB** 用通用对抗扰动检测后门 |
| **9. 任务导向的应用** | 5、20、21、27、33、72、73 | 医疗风险预测、流形学习解释、内部奖励 RL、老年生物年龄、太阳能功率、EEG‑Obesity 分类、智能 RefleX 测试 | **MMD 出血预测** 用 ANN 获 75%+ 准确率、**字典驱动流形学习** 通过稀疏非线性回归得到可解释参数化、**内部奖励 RL** 解决奖励模型–策略耦合不稳定、**深度生物年龄** 融合病死率信息提升判别力、**基于状态空间 GP** 实现大规模 PV 预测、**VAE‑EEG** 在肥胖分类上显著提升 |

---

## 二、代表性工作细览（按研究方向逐篇阐述）

### 1. 优化与训练加速

| 论文 | 核心贡献 | 方法特点 | 实验/评估 |
|------|----------|----------|-----------|
| **1. Multi‑Grade Deep Learning** | 将深层网络学习划分为若干“年级”，每级只训练一个浅层子网；上层网络保持不动，累计叠加形成阶梯形网络。 | 通过分段非凸优化降低原始大规模问题的难度；理论上证明每一新年级若非平凡则误差严格下降。 | 在若干函数逼近基准与实际深度网络训练任务上，实验证明多级模型显著优于单一端到端训练且更稳健。 |
| **9. Weight Prediction Boosts the Convergence of AdamW** | 在每个 mini‑batch 前预测 AdamW 的**未来权重**，使用预测权重进行前向/反向传播，从而强化梯度的时效性。 | 仅在 AdamW 现有更新规则上做一次前向预测，几乎不增加实现成本。 | 在 ImageNet 分类与语言模型训练上，显著提升收敛速度并取得比原 AdamW 更高的最终精度。 |
| **18. QLABGrad** | **超参数‑免费**的学习率自适应方案：在每一步仅多一次前向传播即最小化二次损失近似（QLAB）得到最佳学习率。 | 形式上等价于在当前梯度方向上解一个二次规划，理论上在 Lipschitz 连续损失下可证明收敛。 | 在 MNIST、CIFAR‑10、ImageNet 上的 MLP、CNN、ResNet 训练中，整体训练时间下降 10%‑30% 且精度领先多种传统自适应优化器。 |
| **31. Bandit Convex Optimisation Revisited** | 将 **多点核估计** 转化为采样‑基带（sampling‑based）带噪估计，并嵌入 **FTRL**，实现 \(\tilde O(t^{1/2})\) 的对抗性带宽 regret。 | 通过构造等价的随机估计器，简化实现且保持理论最优率。 | 在标准带宽凸优化基准上对比前沿算法，实验验证 regret 与时间复杂度均符合理论预测。 |
| **40. Iterative Deepening Hyperband** | 提出 **增量式 Hyperband**，在预算不足时可以继续扩展已收集的搜索信息，而无需从头重新运行。 | 保持原 Hyperband 的理论保证，同时支持 **预算自适应**。 | 在多个公开 HPO 基准（CIFAR‑10、NAS‑Bench 等）上展示 1.5‑2× 的搜索效率提升。 |
| **45. Experimental observation on a low‑rank tensor model for eigenvalue problems** | 将 **低秩张量模型 (LTM)** 作为函数逼近器，用梯度下降求解 Laplacian 与谐振子本征值问题；对比 **张量神经网络 (TNN)** 与 **多项式 LTM**。 | 证明 PLTM 在数值误差与收敛速度上优于 TNN，且在 MNIST 分类上也具备竞争力。 | 实验覆盖 1D/2D Laplacian、谐振子本征值以及 MNIST 分类任务。 |
| **62. Tame Riemannian Stochastic Approximation** | 首次研究 **可测 (tame)**、非光滑函数在 **黎曼流形约束** 下的随机近似行为，证明 SGD‑类算法在此框架下的期望下降与渐近收敛。 | 将 **o‑minimal** 拓扑概念推广到流形优化，提供理论解释为何深度学习常用的 **Retracted SGD** 能收敛。 | 在实验中对简单球面约束优化验证理论收敛速率。 |

### 2. 模型压缩、量化与知识蒸馏

| 论文 | 核心贡献 | 方法亮点 | 实验对象 |
|------|----------|----------|----------|
| **7. A²Q: Aggregation‑Aware Quantization for GNNs** | 基于 **聚合值大小** 为每个节点自适应位宽（**混合精度**），并提出 **Local Gradient** 作为量化误差监督；引入 **Nearest Neighbor** 策略提升在未见图上的泛化。 | 量化比最高 **18.6× (1.70bit)**，在 8 个公开 GNN 数据集上比同类最优量化提升 **9‑11%** 准确率并实现 **2×** 加速。 | 节点级 (Cora、PubMed) 与图级 (MUTAG、PROTEINS) 任务。 |
| **12. Knowledge Distillation on Graphs: A Survey** | 系统梳理 **KDG**（图上知识蒸馏）的 **what/whom/how** 三大维度；覆盖 **特征、结构、标签** 三类蒸馏目标以及 **教师‑学生** 的多种匹配方式。 | 为后续 **图模型轻量化** 提供统一框架，指出 **跨层、跨模态** 蒸馏是未来趋势。 | 调研 50+ 论文，提供公开数据集与基准。 |
| **55. Deep Dependency Networks for Multi‑Label Classification** | 将 **依赖网络 (Dependency Network)** 作为 **神经网络输出层**，结合 **迭代 Join Graph Propagation**、ILP 与 **ℓ₁** 结构学习提升多标签建模。 | 虽保持 Gibbs 采样的简易训练，却通过深度端到端学习显著提升 mAP，尤其在 **Charades、MS‑COCO** 等大规模标签集合上。 | 视频活动分类 (Charades、TACoS) 与图像多标签 (MS‑COCO、VOC、NUS‑WIDE) 实验。 |
| **45. Experimental observation on a low‑rank tensor model for eigenvalue problems**（同上） | Demonstrates **低秩张量** 在 **物理本征值** 与 **图像分类** 上的可压缩性，对比传统 **张量神经网络**。 | 通过 **多项式基** 提升表达性，兼具解释性与参数稀疏。 | 详见上表。 |

### 3. 稳健性、可证性与防御

| 论文 | 核心贡献 | 方法/理论要点 | 实验/评估 |
|------|----------|----------------|-----------|
| **8. Free Lunch for Domain Adversarial Training: Environment Label Smoothing** | 引入 **环境标签平滑 (ELS)**，使域判别器输出软概率，抑制过度自信并降低标签噪声对 DAT 的负面影响。 | 从 **信息论** 角度证明 ELS 能提升局部收敛性与鲁棒性。 | 在 Office‑31、DomainNet、PACS 等域通用/适应基准上，实现 **SOTA** 性能，尤其在环境标签噪声高时提升 3‑7%。 |
| **11. Towards Large Certified Radius in Randomized Smoothing using Quasiconcave Optimization** | 通过识别 **准凹** 结构，针对每个样本求解最优 **输入‑特定高斯噪声尺度**，显著提升随机平滑的 **认证半径**。 | 只增加极小的计算开销（一次额外的二分搜索），保持原始 **Monte‑Carlo** 采样流程。 | 在 CIFAR‑10、ImageNet 上对标 **SmoothAdv、Consistency‑Regularized** 方法，平均认证半径提升 **30‑50%**。 |
| **44. Effectiveness of Moving Target Defenses for Adversarial Attacks in ML‑based Malware Detection** | 系统评估 **MTD**（周期性切换模型/特征）在 Android 与 Windows 恶意软件检测中的实际防御效果。 | 显示 **转移攻击** 与 **查询攻击** 能有效绕过 MTD；攻击者还能通过 **指纹识别** 暴露防御超参数。 | 在 VirusTotal、AndroZoo 等真实恶意软件数据集上，MTD 的 **成功率** 仍高达 70%‑80%。 |
| **46. Analyzing Leakage of Personally Identifiable Information in Language Models** | 建立 **三类 PII 泄露**（抽取、推断、重构）的**游戏化**定义；在 GPT‑2 上做大规模黑盒实验，比较 **无防护、差分隐私、scrubbing** 三种策略。 | 发现 **句级 DP** 仍可泄露约 **3%** PII；提出 **10×** 更高效的抽取攻击。 | 在法律文档、健康记录、电子邮件三类数据集上验证。 |
| **61. Pathologies of Predictive Diversity in Deep Ensembles** | 用近 600 验证集的 **大规模深度网络集合** 研究 **预测多样性** 对 ensemble 效果的影响；结果表明对高容量模型而言 **降低多样性** 反而更好。 | 系统对比 **Bagging、Heterogeneous Architecture、训练噪声** 等多样性手段，提供 **“多样性‑效能曲线”**。 | 在 CIFAR‑10、ImageNet、OpenImages 等 12 种任务上进行实验，结论对 **深度集成** 方法具有重要指导意义。 |
| **67. Universal Soldier: Using Universal Adversarial Perturbations for Detecting Backdoor Attacks** | 利用 **通用对抗扰动 (UAP)** 作为后门检测信号：后门模型的 UAP 需要更少扰动即可诱导错误分类。 | 通过 **UAP 长度/强度阈值** 判别模型是否被植入后门，并可逆向重建触发器。
