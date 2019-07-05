# 2019-07-01 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑07‑01 cs.LG 研究动态报告**  
（共 37 篇论文，全文基于摘要原文撰写，未进行任何杜撰或推断）

---

## 一、当日热点方向概览  

| 序号 | 主题 | 包含的论文（篇号） | 研究动机 & 主要突破 |
|------|------|-------------------|----------------------|
| 1 | **表格（Tabular）数据建模与合成** | 1 | 通过 **Conditional GAN**（TGAN）处理离散‑连续混合、类别不平衡及多模态分布，显著超越 Bayesian 网络基线。 |
| 2 | **强化学习（RL）在连续控制、层次结构与探索‑利用分离上的创新** | 2、10、21、23、28 | ① 将 **Finite‑Difference** 与 **DDPG** 融合（FiDi‑RL），提升 ARS 的数据效率；② **World Graph** 抽象加速层级 RL；③ **MULEX** 将探索与利用的损失并行优化；④ **Landmark Value Functions** 为多任务 RL 提供拓扑覆盖与转移学习机制；⑤ **SLAC** 引入 **latent variable model** 把表示学习与 RL 解耦，显著提升图像‑基连续控制的样本效率。 |
| 3 | **聚类、无监督分解与可解释性** | 3、12、13、35、36 | ① **学习同时选择聚类算法与度量**（Learning to Link），实现算法‑度量的联合自适应；② **SpectACl** 将谱聚类的最小割与 DBSCAN 的密度准则统一；③ 在 **Boolean Matrix Factorization** 中引入 **FDR** 控制，提供统计可靠的模式发现；④ 两篇 **半监督自组织映射（SOM）** 工作（SS‑SOM、ALTSS‑SOM）在标签稀缺情形下兼顾聚类与分类。 |
| 4 | **模型压缩与数值稳定** | 6 | 通过 **Weight Normalization** 抑制权重长尾分布，实现量化误差显著下降，CIFAR‑100 与 ImageNet 上刷新 SOTA。 |
| 5 | **AutoML 与 NAS 效率提升** | 11、25、29 | ① 两阶段优化明确 **数据管道** 对比 **超参数** 的重要性并给出搜索时间分配策略；② **Open‑source AutoML Benchmark** 为系统间公平比较提供基准；③ **Single‑Path NAS** 以单条超参数化网络实现数小时级搜索，兼顾 **Squeeze‑and‑Excitation** 可搜索化。 |
| 6 | **高维稀疏学习与在线决策** | 15、17 | ① **CMAB‑RL** 通过显式稀疏相关维度建模，实现维度依赖的 regret 降至 $\tilde{O}(T^{1-1/(2+2\bar d_x + \bar d_a)})$；② **Local Differential Privacy** 利用通信复杂度得到交互层数的指数样本复杂度分离。 |
| 7 | **图神经网络与图结构抽象** | 20、37 | ① **iPool** 用信息熵准则进行参数‑自由的图池化，提升图分类表现；② **Graph‑Augmented Time‑Sensitive Model** 将患者‑与医生‑双向图的拉普拉斯特征融入序列模型，提高 CLL 治疗起始预测。 |
| 8 | **可解释/公平机器学习** | 4、22、33、24 | ① 基于 **cosine similarity** 的对抗过程更有效削弱子任务信息；② **Neural Logic Rule Layers** 将任意逻辑式转化为可端到端训练的层；③ 对 **Counterfactual Fairness** 的未测量混杂进行灵敏度分析；④ 对 **Adv‑BNN** 防御的批评指出需针对 BNN 的随机性设计对抗攻击。 |
| 9 | **跨域应用驱动的深度学习** | 7、8、9、16、30、31、32、34 | ① 绿色温室 **LSTM** 预测番茄产量与 Ficus 生长；② **GP‑RNN** 结合 GP 与双向 LSTM 捕获非马尔可夫、长程神经动力学；③ **Matrix Capsules** 实现细致的实现经验与常见陷阱；④ 基于 **深度自编码器** 的车辆位置异常检测；⑤ 用 **VAE+Normalizing Flows** 构建可逆的 **synthesizer 控制空间**；⑥ **Tensor Rank Regularization** 通过低秩约束提升多模态时间序列恢复；⑦ **GAN‑Boosted RNN** 检测罕见疾病 EPI，PR‑AUC=0.56；⑧ **DriveFI** 通过贝叶斯故障注入在数小时内发现上百关键故障。 |

> **总体趋势**： ① **模型与学习目标的联合优化**（如算法‑度量共同学习、探索‑利用并行损失）正成为提升鲁棒性与效率的关键；② **结构化的抽象（World Graph、Landmark、Graph‑Augmented）** 为大规模、层次或多任务环境提供可复用的知识；③ **可解释性与公平性** 通过对抗、逻辑层或统计控制（FDR）逐步从“黑箱”走向可审计；④ **效率‑驱动的 AutoML / NAS** 正在从“算力密集”向“搜索成本小时级”转变；⑤ **跨学科应用**（农业、医学、汽车、音频）仍是深度学习创新的主要试验场。

---

## 二、代表性工作深度剖析  

### 1. 表格数据生成 —— **TGAN**
- **核心贡献**：首次将 **Conditional GAN** 直接用于混合离散/连续列的表格数据生成，解决了列间不平衡、多模态等难点。  
- **实验设置**：构建 7 个仿真 + 8 个真实表格数据基准，与多种 **Bayesian Network** 方法对比。  
- **结果**：在多数真实数据集上 **TGAN** 超越 Bayesian 基线，而常规深度模型几乎失效。  

### 2. 强化学习的多维创新  

| 论文 | 关键方法 | 目标任务 & 实验 |
|------|----------|----------------|
| **FiDi‑RL** (2) | 将 **Deep Deterministic Policy Gradient (DDPG)** 与 **Augment Random Search (ARS)** 融合，引入 **Finite‑Difference** 策略搜索提升 ARS 数据效率。 | 连续控制基准（MuJoCo），在性能与稳定性上匹配或超越主流深度 RL。 |
| **Learning World Graphs** (10) | 两阶段：① **Latent pivotal state model + curiosity‑driven goal‑conditioned policy** 学习任务无关的图结构；② **Manager‑Worker** 层级框架在新任务中利用图进行子目标规划。 | 多 Maze 环境，显著提高收敛速度与成功率。 |
| **MULEX** (21) | **探索‑利用损失并行**：一个对应真实累计奖励，其他对应探索奖励；统一使用 **off‑policy** 经验回放进行优化。 | Hard‑exploration 环境（Monte‑Zuma），展示出更高的样本效率和鲁棒性。 |
| **Landmark Value Functions** (23) | 设计 **可遍历性度量** 与 **拓扑覆盖**（Landmark）并在 **Goal‑Based Multi‑Task RL** 中提供三种转移机制（LOVR 扩展、Zombie 策略、密集奖励学习）。 | 多任务导航/抓取，理论上证明了 Q‑值界限并实现 **action‑pruning**。 |
| **SLAC** (28) | 将 **Stochastic Sequential Latent Variable Model** 与 **Actor‑Critic** 结合，首先学习紧凑 latent 表示（VAE‑style），随后在 latent 空间执行 RL。 | 高维图像控制（Atari、DeepMind Control Suite），在最终表现与样本效率上均优于模型‑自由与模型‑基方法。 |

> **共性**：均尝试 **把表示学习/结构学习** 与 **策略学习** 解耦或联合，以克服连续控制中的高维度与样本稀缺问题；**层次化**（World Graph、Manager‑Worker）和 **探索‑利用解耦** 是实现高效学习的两条主要思路。

### 3. 聚类、无监督分解与可解释性  

- **Learning to Link (3)**：提出在 **linkage‑based** 聚类族（单链、全链等）上通过 **凸组合** 学习距离度量的框架。利用 **应用特定的聚类实例分布** 采样，交替优化算法选择与度量组合，使得在同一数据集上可获得 **近最优** 的聚类效果。实验表明相较于固定算法+度量，误差下降显著。  

- **SpectACl (12)**：创建 **SpectACl**，融合 **Spectral Clustering** 的全局最小割优势与 **DBSCAN** 的密度准则。通过一个 **密度目标函数**，在保留谱方法易实现性的同时，克服噪声敏感与变密度限制。对合成与真实数据均表现出更稳健的簇划分。  

- **BMF 与 FDR（13）**：在 **Boolean Matrix Factorization** 中首次引入 **False Discovery Rate** 控制，基于 **近似误差最小化** 的两类概率上界，提供 **模式可靠性** 的理论保证。实验显示在噪声数据集上显著降低假阳性率。  

- **半监督 SOM 系列 (35、36)**：  
  - **SS‑SOM**：在传统 **Self‑Organizing Map** 基础上加入 **标签驱动的监督切换**，在标签稀缺时自动回到无监督模式。  
  - **ALTSS‑SOM**：进一步加入 **自适应局部阈值**，依据每个簇的局部方差动态调节学习率/邻域。两者均在低标签率实验中超越现有半监督方法。  

> **综合观察**：本方向的热点在 **“算法/度量/模型自适应选择”** 与 **“统计可靠性/解释性”** 两条并行——即通过 **数据驱动联合学习** 提升聚类质量，同时给出 **可解释/可置信的** 结果。

### 4. 模型压缩与量化  

- **Weight Normalization based Quantization (WNQ) (6)**：针对网络权重的 **长尾分布**，先通过 **Weight Normalization** 将权重重新尺度化，随后进行 **均匀/非均匀量化**。在 CIFAR‑100 与 ImageNet 上的实验显示，WNQ 在保持或提升精度的前提下，量化误差显著低于同类方法，成为量化领域的最新 SOTA。  

### 5. AutoML 与 NAS 高效化  

| 论文 | 关键点 |
|------|--------|
| **Two‑stage Optimization (11)** | 先量化 **数据管道** 对模型性能的贡献，再在 **算法超参数** 上分配搜索时间；提出 **pipeline‑algorithm independence metric** 用于 **cold‑start** 场景的元学习。 |
| **Open‑source AutoML Benchmark (25)** | 构建 **持续、可扩展、公开** 的基准平台，涵盖 39 个数据集、4 个 AutoML 系统，统一评估流程以消除“异构实验”偏差。 |
| **Single‑Path NAS (29)** | 通过 **单条超参数化卷积网络** 共享所有候选结构的卷积核，转化 NAS 为 **一次前向/反向** 的可微优化；加入 **Squeeze‑and‑Excitation** 作为可搜索单元，使得在 **~3 小时**（8 epoch，24 TPU‑h）内得到 75.62% Top‑1（ImageNet），“5 000×”加速。 |

> **趋势**：从 **“搜索成本天级”** 向 **“搜索成本小时/分钟级”** 迁移，且 **benchmark 标准化** 正在推动社区对 AutoML 真正有效性的公正评估。

### 6. 高维稀疏在线学习  

- **CMAB‑RL (15)**：在 **Contextual Multi‑Armed Bandit** 框架下，假设奖励仅依赖于 **少数相关维度**。提出 **CMAB‑RL** 通过 **相关维度学习** 与 **稀疏回归** 使 regret 与 **全部维度** 成正比的传统上限相比显著降低；在 **血糖控制** 场景中展示出实际收益。  

- **Local Differential Privacy (17)**：构建 **通信复杂度 ↔ 本地差分隐私样本复杂度** 的桥梁，利用 **hidden layers** 与 **pointer chasing** 的已知通信下界，证明 **交互轮数** 与 **样本量** 之间存在 **指数级分离**，为 LDP 协议设计提供理论指导。

### 7. 图神经网络与图结构抽象  

- **iPool (20)**：提出 **信息熵准则**（基于邻居条件熵）评估节点信息量，依据该准则进行 **无参数** 节点采样与图 coarsening，得到 **同构不变** 的层级表示。实验在生物信息与社交网络的图分类基准上取得 **SOTA**。  

- **Graph‑Augmented Time‑Sensitive Model (37)**：利用 **患者‑医生双向 bipartite 图** 的 **Laplacian 特征**（前 K 个特征向量）作为附加输入嵌入，
