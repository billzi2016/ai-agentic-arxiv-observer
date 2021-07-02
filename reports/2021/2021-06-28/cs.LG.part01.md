# 2021-06-28 · cs.LG · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑06‑28 cs.LG 研究动态报告**  
（共 37 篇论文，全部基于原始摘要撰写，未加入任何推断）

---

## 一、热点方向概览  

| 方向 | 代表性子主题 | 关键技术/模型 |
|------|--------------|----------------|
| **资源受限与高效推理** | 低精度数值、稀疏/动态稀疏、Spiking 神经元、随机抽样流式算法 | Mondrian Forest（低位浮点）、Dynamic Sparse Training（FreeTickets）、Integrate‑and‑Fire 神经元、Importance Sampling |
| **模型鲁棒性与安全** | 对抗攻击防御、随机平滑、NAS 结构投毒、数据中毒、类别未知检测 | Jacobian 正则、Randomized Smoothing（Multiplicative 参数）、ENAS + Search‑Space‑Poisoning、Feature Importance Guided Attack (FIGA) |
| **自监督 & 对比学习在新任务中的迁移** | 对比学习在 Continual Learning、Hyperbolic / ideal 原型、在非图像任务的图像化 | Co²L、Hyperbolic Busemann Learning、CPC‑R |
| **深度模型的理论分析与优化** | 重尾梯度的非凸优化、small‑init 与谱学习、训练动力学、模块化 Credit Assignment | Heavy‑Tail SGD with clipping & momentum、Small Random Init → Spectral Learning、Common Model Structure Assumption、Modularity Criterion |
| **大模型与记忆友好模型** | 深度平衡网络（DEQ）、学习增强缓存、学习‑增强 RL、跨域迁移(BLS) | Jacobian‑regularized DEQ、Learning‑augmented caching、Causal RL with observational & interventional data、DABLS‑LLE |
| **多任务/持续学习与自动课程** | 自动课程（Minecraft）、无标签持续学习、任务无关的记忆增强 | Learning‑Progress Curriculum, KIERA, Co²L |
| **新型仿真与数字双胞胎平台** | Habitat 2.0、Tensorized Transformer 天气预测、PhysiNet、模拟器‑加‑物理引擎 | ReplicaCAD、TENT、Hybrid physics‑NN model |
| **贝叶斯与不确定性估计** | Laplace Approximation、深度集成（FreeTickets） | “laplace” 库、动态稀疏集成 |
| **优化与自动化** | 计算电路合成的并行贝叶斯优化、Transformer 在组合问题中的分区 | MACE、CSFI‑Transformer 分区 |

上述方向体现了 **（1）在资源受限环境下保持或提升模型性能的迫切需求；（2）对抗与安全的深度探索；（3）自监督与对比学习的迁移潜力；（4）理论工作向实践工具（如高效集成、贝叶斯库）转化的加速**。

---

## 二、代表性工作详述  

下面按照主题顺序，对每篇论文的 **核心贡献、方法特点、实验任务/数据集、值得关注的创新点** 进行逐条展开。为方便非专业读者，文中将概念解释简化为生活化的比喻。

### 1. 资源受限推理与数值精度

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验 / 数据集 | 备注 |
|------|------|----------|----------|----------------|------|
| **[1]** | *Reducing numerical precision preserves classification accuracy in Mondrian Forests* | 证明在 **Mondrian Forest**（一种基于决策树的在线学习模型）中，**浮点位宽**从 64 bit 下降至 **8 bit**，几乎不损失 F1 分数，某些情况下甚至提升表现。 | 将 OrpailleCC 实现的树节点数值改为低位浮点；把 **数值精度** 视为可调的 **超参数**。 | 人体活动识别数据集：**Recofit**, **Banos et al.**（两套常用 HAR 基准） | 对物联网、边缘设备有直接落地价值。 |
| **[18]** | *Integrate-and-Fire Neurons for Low-Powered Pattern Recognition* | 设计一种 **硬件友好的脉冲神经元**（Integrate‑and‑Fire），利用 RC 电路的充放电特性，实现低功耗的模式识别。 | 将神经元表达为递归形式，可直接映射到模拟电路；在 **犬姿势** 合成数据上实现并展示硬件原型。 | 合成犬姿势数据、硬件实验 | 为 **超低功耗边缘 AI**（如生物记录仪）提供了可实现的器件层方案。 |
| **[17]** | *Deep Ensembling with No Overhead for either Training or Testing: The All‑Round Blessings of Dynamic Sparsity* | 把 **动态稀疏训练** 与 **深度集成** 融合，提出 **FreeTickets**：在同一次稀疏训练过程中，自动捕获多个表现互补的稀疏子网络，形成集成。 | **动态稀疏**（权重随训练动态裁剪/恢复） + 直接从稀疏训练轨迹中抽取子网；无需额外训练或推理开销。 | ImageNet（ResNet‑50），对比传统深度集成、单模型基线 | 训练 FLOPs 仅为单模型的 1/5，却在 **准确率、uncertainty、OOD** 上均超越基线。 |
| **[30]** | *Adversarial Robustness of Streaming Algorithms through Importance Sampling* | 将 **重要性抽样** 与流式算法结合，得到一系列 **对抗鲁棒** 的流式回归、聚类、PCA、NMF 等算法。 | 证明 **重要性采样** 本身具备对抗鲁棒性；同时保留 **merge‑and‑reduce** 并行流式框架的优势。 | 合成对抗攻击场景，评估回归、k‑means、PCA 等任务的稳健性 | 首次在流式学习中系统化给出对抗防护方案，且不需要重新设计算法。 |

### 2. 模型鲁棒性、对抗安全与搜索空间防护  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验 / 数据集 | 备注 |
|------|------|----------|----------|----------------|------|
| **[2]** | *Stabilizing Equilibrium Models by Jacobian Regularization* | 为 **Deep Equilibrium Networks (DEQs)** 引入 **Jacobian 正则**，显著提升收敛速度与数值稳定性，使 DEQ 与 ResNet‑101 在速度/性能上持平。 | 在固定点迭代的前向/反向传播中加入 **‖∂f/∂x‖²** 正则；代价几乎不增加。 | WikiText‑103（语言模型）和 ImageNet（分类） | 为 **隐式深度**（constant‑memory）模型提供了实用的训练技巧。 |
| **[8]** | *Poisoning the Search Space in Neural Architecture Search* | 首次展示 **搜索空间投毒 (Search‑Space‑Poisoning, SSP)** 对 **ENAS** 产生的 **性能崩溃**：人为在搜索空间中加入低效算子，使子网络误判并大幅提升错误率。 | 通过在 ENAS 控制器中植入 **无效操作**；评估 **CIFAR‑10** 上的搜索与训练过程。 | CIFAR‑10 | 警示 NAS 的安全性，提醒研究者在公开搜索空间时考虑 **抗投毒** 设计。 |
| **[11]** | *Certified Robustness via Randomized Smoothing over Multiplicative Parameters of Input Transformations* | 将 **随机平滑** 推广到 **乘法型变换**（γ 校正），并采用 **非对称 Rayleigh** 分布，取得比 Gaussian/Laplace 更紧的证书。 | 证书针对 **gamma 校正**（图像亮度/对比度的非线性乘法）; 证明 **Rayleigh** 能提供更大概率的鲁棒性。 | CIFAR‑10 / ImageNet 受 perturbation 的实验 | 首例针对 **乘法噪声** 的可证明鲁棒性工作。 |
| **[25]** | *Feature Importance Guided Attack: A Model Agnostic Adversarial Attack* | 提出 **FIGA**：利用特征重要性排序，对 **表格数据**（如钓鱼检测、金融）进行 **无梯度、黑盒** 对抗攻击。 | 只需 **特征重要度** 与均值信息；在特征空间先定位最关键特征，再按目标类别方向扰动。 | 四个钓鱼检测数据集 + 一个金融数据集，表格攻击成功率 94%；进一步在 **钓鱼网页** 产生可视化相似的对抗样本（成功率 13%）。 | 为 **表格模型** 的安全评估提供了新的思路。 |
| **[34]** | *Evading Adversarial Example Detection Defenses with Orthogonal Projected Gradient Descent* | 通过 **梯度正交化**（Orthogonal PGD），成功规避四种 **检测防御**，实现 **0% 检测率** 的对抗样本生成。 | 在普通 PGD 的梯度基础上，对 **分类误差梯度** 与 **检测梯度** 做正交投影，防止其中一方被过度优化。 | 多个 ImageNet / CIFAR‑10 检测模型 | 在对抗检测研究中提供了新的 **攻击基准**。 |
| **[28]** | *Data Poisoning Won't Save You From Facial Recognition* | 批判 **Fawkes / LowKey** 这类 **数据投毒防御**：一旦用户图片被抓取并用于训练，后续的模型升级或新技术会直接跳过投毒的防护。 | 通过 **“oblivious”**（不考虑投毒）模型训练、黑盒攻击以及 **检测投毒图片** 两个维度验证失效。 | 大规模人脸识别系统（公开数据） | 强调投毒防御的 **时间不对称** 与 **不可逆性**，对隐私防护提出警示。 |
| **[19]** | *Ensembling Shift Detectors: an Extensive Empirical Evaluation* | 通过 **集成** 多种 **数据漂移检测器**（并对每个检测器的显著性水平进行自适应调校），实现 **全类型漂移** 的强健检测。 | 简单的 **加权/投票** 组合 + 统计显著性自适应；在 **真实结构化数据集** 上综合评估。 | 多种真实数据集 + 人工制造的漂移 | 为 **生产系统** 中的监控提供了实用的 **“一站式”** 方案。 |
| **[21]** | *Robust Learning‑Augmented Caching: An Experimental Study* | 实证评估 **学习增强缓存**（learning‑augmented caching）算法：在 **预测器失效** 时自动回退到传统在线算法，几乎没有额外开销。 | “跟随预测器或稳健算法，检测性能切换点” 的 **双模** 方法；使用真实缓存追踪数据。 | 真实网络请求日志 + 多种机器学习预测器 | 首次大规模 **实验验证** 学习增强的 **保底** 性质，为实际系统部署提供了理论与实践的桥梁。 |

### 3. 对比学习、超球面与超曲率表征  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验 / 数据集 | 备注 |
|------|------|----------|----------|----------------|------|
| **[9]** | *Co²L: Contrastive Continual Learning* | 将 **对比学习** 与 **持续学习** 结合，提出 **Co²L**：使用对比目标学习可迁移特征，并通过 **自监督蒸馏** 防止遗忘。 | 采用 **回放 (rehearsal)** + **对比损失** + **自监督蒸馏** 两阶段；在 **CIFAR‑100, TinyImageNet** 等 CL 基准上刷新 SOTA。 | CIFAR‑100/100‑class incremental, TinyImageNet | 说明 **对比表征** 天生更抗遗忘，为 CL 打开新思路。 |
| **[13]** | *Hyperbolic Busemann Learning with Ideal Prototypes* | 在 **双曲空间** 引入 **理想边界原型**（位于 Poincaré 球的无穷远），并提出 **penalised Busemann loss**，摆脱对类标签先验的需求。 | 原型位于 **理想边界**，无需预先定位；理论上等价于一维 **logistic 回归**；提供自然的 **置信度解释**。 | 标准图像分类基准（CIFAR‑10/100, ImageNet‑sub） | 为 **层次结构** 或 **树形标签** 的任务提供更直观的几何解释。 |
| **[5]** | *Deep Learning Image Recognition for Non‑images* | 将 **非图像数据**（任意维度）映射为 **热图**，保留全部高维信息；随后使用 **CNN** 完成分类/回归。 | 用 **成对映射**（pair‑value mapping）将 **n‑维向量** 编码为 2D 坐标，每对赋予灰度/颜色强度；相比单值映射 **压缩 2×**。 | 多个公开基准（金融、传感器等）| 为 **跨模态** 应用提供了 **统一的视觉化 pipeline**，并展示了 **可解释性（saliency）**。 |
| **[14]** | *Complexity‑based partitioning of CSFI problem instances with Transformers* | 使用 **Transformer** 先尝试解 **CNF 语义同构 (CSFI)**，再利用其错误分布训练第二个 Transformer 划分 **实例难度**。 | 两阶段：① **直接求解** → 产生错误标签；② **误差驱动的聚类/分类器** → 自动标记 “易解”“难解”。 | 人工生成的 CSFI 数据集 | 展示了 **深度模型的错误信息** 可以反向用于 **资源调度**（如何时调用昂贵的 SAT 求解器）。 |
| **[37]** | *High‑dimensional separability for one‑ and few‑shot learning* | 基于 **高维随机分离定理**，提出 **外部纠正器 (corrector)**：用极其简单的 **Fisher 判别** 在高维空间中实现 **一次学习**（one‑shot）错误纠正或新类学习。 | 通过 **理想化的高维分离**（“Blessing of Dimensionality”）证明 **线性判别** 足以分离少量错误；进一步扩展到 **多聚类** 情形。 | 在 CIFAR‑10 上用深度网络错误纠正、学习新类的实验 | 为 **AI 可维护性**（快速纠正、少量标注）提供了 **数学理论依据**。 |

### 4. 理论优化、收敛与初始化  

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验 / 数据集 | 备注 |
|------|------|----------|----------|----------------|------|
| **[3]** | *High‑probability Bounds for Non‑Convex Stochastic Optimization with Heavy Tails* | 在 **重尾梯度** 情形下，提供 **高概率收敛界**（而非期望），并允许 **任意光滑范数**；首次处理 **二阶光滑** 损失。 | 组合 **梯度裁剪 + 动量 + 归一化梯度下降**；提出 **burn‑in** 期后单调下降的理论解释（对应学习率 warm‑up）。 | 合成非凸
