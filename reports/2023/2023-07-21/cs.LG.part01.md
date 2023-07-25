# 2023-07-21 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑21 cs.LG 当日研究动态报告**  
（共 45 篇论文，全文基于摘要，未进行任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 关键词 | 代表性问题 | 主要方法/模型 |
|------|--------|------------|--------------|
| **1. 隐私评估与保护** | 隐私度量、差分隐私、成员推断攻击、联邦学习隐私 | 如何在不接触训练数据的前提下量化模型的隐私风险；在资源受限的联邦环境中实现高效隐私防护 | **Epsilon\***（黑盒隐私度量）、**MAS**（多任务联邦学习资源调度） |
| **2. 公平性理论与实证** | 全局/局部公平、信息分解、恶意噪声、综合公平‐效用 | 在联邦学习或一般监督学习中，如何权衡不同层面的公平；噪声对公平约束的鲁棒性 | **PID**（Partial Information Decomposition）解析公平来源；**CFU**（强化学习综合公平‑效用框架）；**随机化模型**对公平约束的噪声容忍性 |
| **3. 联邦学习 (FL) 与资源优化** | 多任务 FL、模型切分、训练延迟、能源消耗 | 多任务并行训练导致的算力、能耗瓶颈；如何在边缘设备上实现低延迟、低功耗的联邦学习 | **MAS**（Merge‑and‑Split 统一多任务训练），**Training Latency Minimization for Model‑Splitting Allowed Federated Edge Learning**（切分‑FL latency 优化），**Project Florida**（FL‑as‑a‑Service 平台） |
| **4. 离线/模型‑基强化学习 & 技能发现** | 离线 RL、计数保守、全局‑局部价值正则化、多代理技能发现 | 在缺少交互的离线数据上学习安全且高效的策略；如何在多代理系统中自动发现有助于探索的 “选项” | **Count‑MORL**（计数保守离线 RL），**OMIGA**（全局‑局部价值正则化），**Scalable Multi‑agent Covering Option Discovery**（基于 Kronecker 图的技能发现），**Offline Diversity Maximization Under Imitation Constraints**（离线无监督技能发现） |
| **5. 对抗攻击与防御** | 迁移性对抗样本、贝叶斯攻击、特征图剪枝、测试时防御 | 提升对未知模型的攻击成功率；在不显著增加推理成本的前提下提升模型鲁棒性 | **Improving Transferability of Adversarial Examples via Bayesian Attacks**（贝叶斯参数‑输入多样化），**Adversarial Feature Map Pruning for Backdoor**（特征图剪枝），**Robust Feature Inference**（光谱投影防御） |
| **6. 理论基础与新型模型** | 随机特征注意力、核函数、分离超平面、Sliced Wasserstein 收敛、线性递推模型的通用性 | 对注意力层、核学习、凸优化等核心结构的可解释性与收敛性提供严格界限 | **What can a Single Attention Layer Learn?**（随机特征视角），**Random Separating Hyperplane Theorem and Learning Polytopes**，**Convergence of SGD for Training Neural Networks with Sliced Wasserstein Losses**，**Universality of Linear Recurrences Followed by Non‑linear Projections** |
| **7. 医疗/社会经济应用** | 生存预测、潜在状态估计、贫困率预测、EHR 时间序列 | 将深度学习方法落地到真实的健康或发展经济问题 | **A Deep Learning Approach for Overall Survival Prediction in Lung Cancer with Missing Values**（Transformers 处理缺失特征），**A New Deep State‑Space Analysis Framework for Patient Latent State Estimation**，**Poverty rate prediction using multi‑modal survey and earth observation data** |
| **8. 其它前沿应用** | 时序扩散模型、查询优化 RL、广告拍卖、特征选择、GPU 能耗 | 将新颖算法迁移到实际系统，评估能耗、效率或成本 | **TSDiff**（自监督时序扩散），**JoinGym**（RL 训练查询优化），**Advancing Ad Auction Realism**（广告拍卖对手模型），**Finding Optimal Diverse Feature Sets with Alternative Feature Selection** |

---

## 二、方向细分与代表性工作

### 1. 隐私评估与资源‑高效联邦学习

#### (1) **Epsilon\***：全新黑盒隐私度量  
- **核心贡献**：提出 **Epsilon\***，仅需模型输出（black‑box）即可在训练前、训练中、训练后评估单个模型实例的隐私风险。  
- **方法特性**：基于成员推断攻击的 **TP/FP** 率构造 $(\epsilon,\delta)$‑类型下界，实现数值稳定的实现方式；可视化隐私‑效用关系。  
- **实验**：在公开基准上对比 DP 与非 DP 训练模型，Epsilon\* 值在 DP 训练时下降最高 800%，验证其对隐私风险削减的灵敏度。  

#### (2) **MAS (Merge and Split)**：多任务联邦学习的资源调度  
- **问题**：在计算、能源受限的边缘设备上，同时训练多个 FL 任务容易超载。  
- **创新**：先将所有任务 **合并** 为一个多任务网络进行若干轮训练，随后依据任务间的 **亲和度** 自动 **拆分** 为若干子任务继续训练。  
- **效果**：相较于基线方法，训练时间缩短约 2 倍，能源消耗下降 40%。  

#### (3) **Training Latency Minimization for Model‑Splitting Allowed Federated Edge Learning**  
- **目标**：在 **模型切分**（split‑learning）+ **联邦学习** 环境下最小化全局训练轮的最大本地延迟。  
- **技术**：使用回归模型刻画 **cut‑layer** 与模型参数、设备算力之间的关系，将原本的混合整数非线性规划转化为连续优化；交替优化求解 cut‑layer 选择与资源分配两子问题。  
- **实验**：在 EfficientNetV2 + MNIST 场景中验证显著降低延迟并保持准确率。  

#### (4) **Project Florida**：面向大规模跨设备的 FL‑as‑a‑Service 平台  
- **贡献**：提供云端架构、跨语言 SDK（C++/Java/Python），实现 **FL 工作流解耦** 与 **服务化交付**，降低部署门槛。  
- **价值**：为科研和工业界快速搭建大规模 FL 系统提供统一基础设施。

> **趋势**：隐私评估从 **训练机制**（DP）转向 **模型实例层面**（Epsilon\*），而 **多任务联邦学习** 与 **模型切分** 成为降低边缘设备资源消耗的关键手段。平台化（Project Florida）正推动 FL 从学术原型向工业落地。

---

### 2. 公平性理论、度量与鲁棒性

#### (1) **Demystifying Local and Global Fairness Trade‑offs in Federated Learning Using Partial Information Decomposition**  
- **信息论视角**：利用 **Partial Information Decomposition (PID)** 把公平性拆解为 **Unique Disparity、Redundant Disparity、Masked Disparity**。  
- **理论成果**：给出 **global‑local fairness** 之间的基本限制，提出 **AGLFOP**（准确度‑全局‑局部公平最优性问题）作为凸优化框架，描绘任何 FL 策略在给定数据分布下的最优公平‑效用边界。  
- **实验**：在合成数据及 **ADULT** 数据集上验证理论预测。  

#### (2) **CFU (Comprehensive Fairness‑Utility)**  
- **任务**：在多任务分类器上同步提升 **15 种公平度量**（覆盖 70+ 现有指标）与 **模型效用**。  
- **方法**：基于 **强化学习** 的奖励函数融合 **综合公平测度** 与 **新提出的度量**（通过对公平指标间关系的深入分析获得）。  
- **结果**：在 6 项任务、3 种模型、15 种公平‑效用组合上平均提升 37.5% 且不牺牲准确率，优于所有已知基线。  

#### (3) **On the Vulnerability of Fairness Constrained Learning to Malicious Noise**  
- **问题**：公平约束学习在出现 **恶意噪声** 时的脆弱性。  
- **关键发现**：若允许 **随机化分类器**，可将对 **Demographic Parity** 的精度损失降至 $Θ(\alpha)$（$\alpha$ 为噪声率），对 **Equal Opportunity** 限制在 $O(\sqrt{\alpha})$，并给出对应下界。  
- **意义**：相较于只能使用 **proper learner** 的 $\Omega(1)$ 损失，随机化显著提升鲁棒性，为公平学习提供更细粒度的噪声容错分析。  

> **趋势**：公平性研究正从单一指标转向 **多维度、全局‑局部统一分析**（PID、AGLFOP），并关注 **噪声鲁棒性** 与 **综合优化**（CFU），为部署公平‑合规模型提供理论与实践工具。

---

### 3. 离线强化学习、技能发现与多代理协同

#### (1) **Count‑MORL**  
- **创新点**：在 **模型‑基离线 RL** 中首次引入 **计数保守**（count‑based conservatism），利用状态‑动作出现次数估计模型误差。  
- **理论**：证明误差与计数呈反比，政策在该保守模型下可获得 **近似最优** 性保证。  
- **实验**：在 D4RL 基准上，以 **hash‑code** 实现计数，显著超越现有离线 RL 方法。  

#### (2) **OMIGA**（Offline Multi‑Agent RL with Implicit Global‑to‑Local Value Regularization）  
- **挑战**：离线多代理 RL 需同时考虑 **全局价值正则化** 与 **局部学习** 的兼容性。  
- **方案**：将全局正则化等价转化为 **隐式局部正则化**，并实现 **in‑sample** 学习，桥接价值分解与离线正则化。  
- **结果**：在 MuJoCo 与 StarCraft II 微观管理任务上，几乎在所有基准上超越最先进的离线 MARL 方法。  

#### (3) **Scalable Multi‑agent Covering Option Discovery based on Kronecker Graphs**  
- **目标**：在 **多代理** 环境中发现 **覆盖选项**（covering options）以提升稀疏奖励任务的探索。  
- **技术**：将 **联合状态空间** 近似为 **Kronecker 图**，利用各代理的转移图谱的 **拉普拉斯特征** 估计整体的 **Fiedler 向量**，进而生成跨代理的选项。  
- **扩展**：对无限状态空间采用 **深度学习** 估计特征函数。实验表明在多代理 Mujoco 任务中显著提升探索效率并优于现有方法。  

#### (4) **Offline Diversity Maximization Under Imitation Constraints**  
- **贡献**：提出 **离线无监督技能发现** 框架，兼顾 **多样性最大化** 与 **模仿专家状态占据约束**（KL‑约束）。  
- **方法**：利用 **Fenchel 对偶** 将 **互信息** 最大化转化为 **RL + KL 约束** 的优化；在 D4RL 与 12‑DoF 四足机器人离线数据上验证，学习的技能在仿真‑实机迁移中表现良好。  

> **趋势**：离线 RL 正在 **计数保守**、**全局‑局部正则化** 与 **多代理技能自动发现** 等方向取得突破，旨在 **减少真实交互需求**、提升 **跨代理协同探索**。

---

### 4. 对抗攻击的迁移性提升与测试时防御

| 方法 | 关键思路 | 主要实验 | 结果 |
|------|----------|----------|------|
| **Improving Transferability of Adversarial Examples via Bayesian Attacks** | 同时对 **模型参数** 与 **模型输入** 引入 **贝叶斯分布**，实现参数‑输入双重多样化；利用先进后验近似提升迁移率 | 对 ImageNet、CIFAR‑10 进行 **无微调** 攻击 | 在所有基准上显著超越现有最强迁移攻击，成功率提升 10%‑30% |
| **Adversarial Feature Map Pruning for Backdoor (FMP)** | 直接 **剪枝后门特征图**（而非重建触发器），随后在安全子集上微调 | CIFAR‑10/100 中复杂、不可视触发器 | 将 ASR 降至 2.86%（比基线低 19.2%‑65.41%），保持高 RA（≈87%） |
| **Robust Feature Inference (RFI)** | 在 **特征协方差谱** 中投影到 **最鲁棒子空间**，无需额外推理成本 | CIFAR‑10/100、tiny‑ImageNet、ImageNet 上多种攻击（包括自适应） | 在 RobustBench 基准中普遍提升鲁棒性，且计算开销几乎不增 |

> **趋势**：对抗研究从 **单一输入扰动** 向 **模型‑输入联合不确定性**（贝叶斯）迁移，同时出现 **轻量级、无需额外模型的防御**（RFI、FMP），显示出在 **攻防两端** 都在追求 **高效、可部署** 的方案。

---

### 5. 理论分析与新型模型结构

#### (1) **What can a Single Attention Layer Learn?**  
- **视角**：把多头注意力层视作 **随机特征（Random Features）** 网络，查询/键矩阵随机冻结，价值矩阵可训练。  
- **理论**：证明该层能够 **表达** 任意 **对键向量置换不变** 的函数族，并给出 **超额风险（excess risk）** 上界，显示在相同头数下相较于两层随机特征网络 **样本复杂度更低**。  
- **实验**：仿真数据验证理论，展示查询‑键均值非零的高斯权重提升学习效率。  

#### (2) **Random Separating Hyperplane Theorem and Learning Polytopes**  
- **核心**：提出 **随机分离超平面定理（RSH）**，在多维空间中随机挑选的超平面以 **$1/\operatorname{poly}(k)$** 概率成功分离点与 **$k$** 顶点多面体，且保证 margin $\Omega(\delta/\sqrt{d})$。  
- **应用**：基于 RSH 设计 **Hausdorff 问题** 的多项式查询算法，用 **优化 oracle** 学习多面体近似；进一步给出 **顶点近似恢复** 的完整流程，适用于主题模型（LDA）等潜在变量问题。  

#### (3) **Convergence of SGD for Training Neural Networks with Sliced Wasserstein Losses**  
- **问题**：在使用 **Sliced Wasserstein (SW)** 距离作为生成模型损失时缺乏收敛理论。  
- **结果**：在 Bianchi 等人 2022
