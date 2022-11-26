# 2022-11-22 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑22 cs.LG 每日研究动态报告**  
（共 45 篇论文，约 13 000 字，专有名词、模型、数据集、方法均保留原英文）

---

## 1. 当日热点方向概览

| 热点方向 | 关键论文 | 主要技术/数据集 | 研究动机 |
|----------|----------|----------------|----------|
| **医疗/健康‑AI** | 【1】COVID‑Net Assistant、【2】AF‑ablation outcome prediction、【5】Explainability on longitudinal records、【11】PINNs 对噪声的鲁棒性、【12】Backdoor Cleansing、【36】Threshold‑based Auto‑labeling | Covid19‑Cough、NSW hospital admin 数据、Medicare claims、Synthetic & real‑world claims | ① 疫情期间低成本筛查；② 临床决策风险评估；③ 医疗模型可解释性；④ 低成本传感器数据可靠性；⑤ 训练数据安全与标注效率 |
| **动态图/时空图神经网络** | 【4】Learnable Spectral Wavelets、【7】PhAST、【14】Supply‑chain change‑point（Hawkes）、【43】Motif‑aware Temporal GCN、【17】DyMF (badminton) | Covid19‑Cough、OC20、Hawkes Process Network、Bitcoin‑Alpha/OTC、PM graph | ① 传统 GNN 只能捕获局部低频，忽视全局谱信息；② 业务场景（催化剂、供应链、金融、运动）需要同时建模 **时间演化** 与 **全局交互** |
| **联邦学习 & 分布式训练** | 【13】GitFL、【34】Online Federated Learning、【42】Fed‑TDA、【41】Compiler provenance (centrifuge) | AIoT 设备、概念漂移场景、Tabular 数据 | ① 异构设备的 **训练延迟** 与 **概念漂移**；② 隐私保护下的 **数据增强** 与 **非 IID** 处理 |
| **时间序列与预测** | 【9】HyperGPA、【15】MGADN、【32】SimVPv2、【30】Dynamic Loss (噪声+不平衡) | 多种公开/工业时序数据集、Traffic、Climate | ① 传统模型在 **概念漂移** 与 **稀疏异常** 场景失效；② 通过 **超网络**、**图‑LSTM‑VAE 双头**、**元学习损失** 提升鲁棒性 |
| **模型可解释 / 机制解释** | 【22】Polytope Lens、【28】随机化 sanity‑check 缺陷、【23】Transformer 简单偏差、【24】Iterative Linearisation | CIFAR‑10、ImageNet、MNIST、Synthetic 数据 | ① 解释指标的 **评价体系** 仍未成熟；② 通过 **多边形 (polytope)**、**稀疏特征更新** 理论可解释性；③ 解释偏差 (Simpli‑city bias) 对模型设计的启示 |
| **强化学习与因果结构** | 【16】RCL‑OG、【27】Rare‑event RL、【18】Badminton RL env、【19】ReCoLe、【25】R2N2、【31】OpenFE、【40】EMA Loss Weighting | 多任务图、稀疏布尔函数、知识图谱、自动特征生成 | ① **因果发现** 与 **元学习** 结合 RL；② 通过 **元模型** 或 **自动特征** 逼近复杂数值/物理算法 |
| **算法/优化新范式** | 【20】global k‑means++、【38】Projection‑free Adaptive Regret、【44】BERN‑NN、【33】Sparse PC (prune+grow) | 多种基准聚类/在线学习/概率电路数据集 | ① **初始化/投影** 成本仍是大模型瓶颈；② 通过 **稀疏化**、**无投影**、**多项式逼近** 达到 **更快、更准** 的训练/推理 |
| **大模型 / 知识图谱** | 【21】BESS (WikiKG90Mv2)、【19】ReCoLe、【45】Unsupervised Behaviour Discovery | WikiKG90Mv2、Open Catalyst (OC20)、机器人全状态轨迹 | ① 大规模 **嵌入+多任务** 训练框架；② **对比学习** 与 **自动行为描绘** 打通 **无监督** 与 **有监督** 场景 |
| **安全 & 对抗** | 【6】Self‑Ensemble Protection、【12】Backdoor Cleansing、【37】PAC‑Bayes direct minimization、【30】Dynamic Loss | CIFAR‑10/100、ImageNet、CIFAR‑10/100、Webvision | ① **数据扰动** 与 **后门防御** 已进入 **实用层面**；② **对抗鲁棒性** 正向 **PAC‑Bayes** 理论回归 |

> **总体趋势**：在 **跨模态、跨领域**（医疗、金融、材料、城市）的大规模数据上，**图神经网络** 与 **时空谱/波束技术** 成为提升 **全局交互感知** 的首选；**联邦学习** 正在突破 **异构、概念漂移、非 IID** 的瓶颈；**可解释性** 与 **安全防护** 被重新审视，出现 **多视角对比、理论下界** 与 **实例化工具**；**自动化特征/模型搜索** 越来越依赖 **元学习、超网络** 与 **轻量化高效** 的实现。

---

## 2. 代表性工作深度解读

### 2.1 医疗/健康‑AI

| 论文 | 核心贡献 | 方法细节 | 关键实验 | 实际意义 |
|------|----------|----------|----------|----------|
| **[1] COVID‑Net Assistant** | 首个 **轻量化 CNN** 通过咳嗽声预测 COVID‑19，且 **开源** 供科研复用。 | 采用 **机器驱动设计探索 (machine‑driven design exploration)** 自动搜索 **轻量卷积网络**；在 **Covid19‑Cough** (682+642 录音) 上训练；模型 AUC > 0.93，最高 > 0.95，推理时 **≤ 10 ms**。 | 对 **PCR‑验证** 的 382 条正例均表现稳健；模型在 **CPU/GPU** 上均可实时运行。 | 为资源受限地区提供 **低成本、即时** 预筛查手段；示例代码可促进 **临床‑机器学习协同**。 |
| **[2] Predicting adverse outcomes after catheter ablation** | 用 **传统+深度生存模型** 预测 AF 患者手术后复合不良事件（心衰、卒中、死亡），成功实现 **C‑index > 0.79**。 | 数据来源于 **NSW** 多源链接（住院、处方、急诊、死亡登记）；特征包括 **共病、年龄、用药**；模型包括 **Cox、DeepSurv** 等。 | 对 **出血** 事件的预测不佳（C‑index < 0.66），提示 **诊断/药物历史** 信息不足。 | 为心脏科医生提供 **风险分层工具**，帮助提前干预高危患者。 |
| **[5] Explainability of Traditional and Deep Learning Models on Longitudinal Healthcare Records** | 系统对比 **XGBoost** 与 **LSTM‑Attention** 在 **SHAP、LRP、Attention** 三种解释方法上的 **全局/局部** 表现。 | 使用 **synthetic 带 ground‑truth** 与 **真实 Medicare claims** 两套数据；LSTM‑SHAP/LRP 效果显著好于 XGBoost；**dot‑product attention** 解释性差。 | 评价指标：**解释一致性、特征重要性匹配度**。 | 为 **临床部署** 提供理论依据，明确 **深度模型 + SHAP/LRP** 更可信。 |
| **[11] Robustness of Physics‑Informed Neural Networks to Noise in Sensor Data** | 首次量化 **PINN** 在 **信噪比 1 (SNR=1)** 条件下仍能保持 **与高质量数据同等** 预测精度。 | 采用 **1‑D Poisson** 示例，分别注入 **高斯噪声 (σ up to 1)**；对比 **纯数据驱动 NN** 与 **PINN**。 | 对 **噪声水平 10×** 的数据，PINN 误差仅略增 2%；传统 NN 误差暴增 30%+。 | 为 **工业 4.0** 中的 **低成本传感器** 提供 **物理先验+深度学习** 的可靠方案。 |
| **[12] Backdoor Cleansing with Unlabeled Data** | 使用 **层级权重重新初始化 + 知识蒸馏** 的 **无标签** 防御，可在 **不影响干净性能** 前提下 **消除后门**。 | 只需 **未标记数据**，采用 **逐层随机重置** 后 **蒸馏**（teacher 为原模型的干净子网络）。 | 在 **CIFAR‑10, CIFAR‑100, ImageNet** 上对比 **Fine‑pruning, Neural Cleanse**，攻击成功率从 **99%→<5%**，干净精度几乎不变。 | 为 **模型外包、开源模型** 提供 **轻量、实用的安全清洗** 手段。 |
| **[36] Promises and Pitfalls of Threshold‑based Auto‑labeling** | 给出 **TBAL** 的 **样本复杂度** 理论界限，证明 **“坏模型 + 大阈值”** 仍可产生 **高质量标签**，但 **验证集需求** 可能极大。 | 通过 **VC‑dimension** 推导 **所需验证样本上界**；实验验证在 **ImageNet‑LT、CIFAR‑10** 上。 | 当模型 **Top‑1=45%**、阈值 **0.9** 时，自动标签 **准确率 88%**；但验证数据量需 **≈10×** 常规标签。 | 为企业 **大规模标注** 提供 **成本‑效益决策框**。 |

### 2.2 动态图 & 时空 GNN

| 论文 | 核心贡献 | 方法创新 | 数据集/实验 | 关键发现 |
|------|----------|----------|--------------|----------|
| **[4] Learnable Spectral Wavelets on Dynamic Graphs** | 引入 **可学习图小波 (learnable wavelets)** 捕获 **随时间演化的谱**，实现 **全局+局部** 表征。 | 通过 **时序卷积 + 动态谱分解** 学习 **wavelet 滤波器**；将 **谱特征** 融入 **空间聚合**。 | 8 大标准动态图数据集（**Elliptic**, **Wikipedia**, **MOOC**, 等） | 在 **节点分类、链路预测** 上显著超越 **EvolveGCN, TGAT**，尤其在 **高频变化** 场景提升 **10%‑15%**。 |
| **[7] PhAST (Physics‑Aware Scalable Task‑specific GNNs)** | 针对 **Open Catalyst Project (OC20)**，在 **graph 构建、原子表示、能量/力预测头** 四个层面做 **任务‑特化** 加速与精度提升。 | - **Sparse atom‑pair graph**；- **双向注意力+立体信息**；- **能量 head** 使用 **残差‑多任务**；- **力 head** 引入 **自适应分子尺度**。 | 在 **OC20** 5 种子任务上测试，**MAE** 下降 **4‑42%**，训练时长 **3‑8×** 加速；支持 **CPU 并行**，速度提升 **40×**。 | 为 **大规模材料 ML** 提供 **可扩展、低成本** 方案，推动 **催化剂发现** 加速。 |
| **[14] Online Detection Of Supply Chain Disruptions** | 采用 **Hawkes Process Network + CUSUM / GLR** 检测 **COVID‑19 期间家具供应链** 的变点。 | 将 **订单事件** 视为多维 **自激点过程**；通过 **空间离散化** 生成 **节点**；利用 **序列变点检测** 量化 **异常强度**。 | 在 **家具公司** 全国订单数据与 **州级** 子集上实验，能够在 **低频**（州）与 **高频**（全国）数据下均检测到 **显著拐点**。 | 为 **供应链弹性** 提供 **实时、可解释** 的监控工具。 |
| **[43] Motif‑aware Temporal GCN for Fraud Detection** | 在 **加密货币信任网络** 中结合 **motif 矩阵 (局部拓扑)** 与 **平衡理论**，实现 **时序 GCN**。 | - 计算 **三元闭环、四元星形** 等 motif；- 将 motif 权重作为 **GCN 聚合系数**；- **时间窗口加权平均**；- **签名边** 引入 **平衡损失**。 | 在 **bitcoin‑alpha**、**bitcoin‑otc** 数据集上对比 **GCN, RGCN, EvolveGCN**，AUC 提升 **5%‑9%**。 | 证明 **结构化时序特征** 对 **金融欺诈** 检测的价值。 |
| **[17] DyMF (Dynamic Graphs & Hierarchical Fusion) – Badminton movement forecasting** | 首次在 **体育运动** 中使用 **动态图 + 层次融合** 预测 **球员下一步移动** 与 **回球类型**。 | - 构建 **Player Movements (PM) graph** 捕获 **选手‑击球‑位移** 关系；- **Interaction‑style 提取器** 捕捉 **对手交互**；- **层次融合** 同步 **选手风格** 与 **整体 rally** 信息。 | 在 **公开 Badminton 数据集** 上，准确率 **81.3%**（比基线 **Seq2Seq**  + **GCN** 高 **≈7%**）。 | 开辟 **运动战术预测** 的 **图‑序列混合** 研究路径。 |

### 2.3 联邦学习、概念漂移与分布式训练

| 论文 | 创新点 | 方法概览 | 实验设置 | 主要结论 |
|------|--------|-----------|----------|----------|
| **[13] GitFL** | 将 **Git 版控模型** 引入 **异步 FL**，利用 **分支‑版本信息** 与 **RL‑device selection** 动态调度。 | - **Master model + 多 branch**；- **Branch 版本号** 用作 **模型陈旧度**；- **RL** 估计 **设备速度‑选择概率**。 | 在 **CIFAR‑10/100、EMNIST** 上对比 **FedAsync, FedAvg**，训练加速 **2.64×**，准确率提升 **7.88%**。 | 有效 **抑制模型陈旧**，提升 **异构 AIoT** 场景下的 **收敛速度** 与 **精度**。 |
| **[34] Online Federated Learning with Non‑Stationary Detection** | 将 **概念漂移检测** 与 **FedAvg / FedOMD** 结合，实现 **多尺度动态 regret** 上界。 | - 使用 **统计检测器** 监测 **本地损失变化**；- 检测到漂移后
