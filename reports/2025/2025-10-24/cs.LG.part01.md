# 2025-10-24 · cs.LG · Part 1/1

> 论文数：125 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑24 cs.LG 每日研究动态报告**  
（共 125 篇论文，全文基于摘要信息，未进行任何推断）

---

## 1️⃣ 本日热点概览

| 热点方向 | 关键技术/概念 | 代表性论文（篇号） | 主要应用场景 |
|----------|---------------|-------------------|--------------|
| 隐私保护与安全学习 | 差分隐私、同态加密、梯度擦除、模型去记忆 | 1、6、38、66、76 | 强化学习、联邦学习、LLM 细化、边缘计算 |
| 高效推理 & 硬件协同 | CPU‑GPU 细粒度协同、轻量化同步、模型压缩、量化收敛 | 5、45、58、88、99、112 | 移动端、边缘设备、在线增量学习 |
| 图神经网络 & 自适应专家 | MoE、结构化图注意、图 Transformer 过聚合、经典算法预训练 | 21、28、68、70、71、73、98 | 图分类、分子图、工业图、社交网络 |
| 基础模型在结构化数据（表格 / EEG） | 合成先验、混合合成先验、跨域 4‑D 编码、Transformer‑CNN 混合 | 20、70、106、110、119 | 表格预测、脑电分析、金融风险、能源调度 |
| 分子属性预测与药物设计 | Motif‑驱动全局‑局部图、RL‑引导扩散、RL‑多目标、3‑D 生成 | 7、12、24、49、124 | 药物发现、材料设计、虚拟筛选 |
| 强化学习与决策理论 | 私有化策略梯度、世界模型混淆、POMDP belief 表示、Actor‑Critic 泛化、离线安全 RL | 1、8、11、15、40、51、53、54、55、57、61、66、81、94、101、110 | 机器人、医疗 IoT、金融、游戏、资源调度 |
| 鲁棒学习、分布迁移 & 公平性 | 最小化不良输出、最短答案启发、Nash regret、概率推断、价值敏感特征选择、对抗性防护 | 3、16、36、41、46、48、56、63、69、72、83、84、87、96、111、115、138 | 文本生成、分类、强化学习、医疗诊断 |
| 生成模型与解释性 | Flow‑matching 可解释、Score‑based Normalizing Flow、Few‑step Riemannian 生成、SHAP‑Tensor‑Network、机制解释 TSP、GAN‑式逆问题、物理信息学习 | 22、39、73、79、81、92、98、100、104、113、119、124 | 图像生成、物理模拟、化学、语言模型 |
| 新数据集 & 基准 | LLM 生成审稿数据（Gen‑Review）、SolarBoost PV 预测、PFΔ 电网潮流、Power Flow & 做图、Arousal AI 解释性、Tabular/Fake‑review、学生交互等 | 18、10、14、19、29、31、57、71、92、106、115、118、124 | 评测、科学发现、能源、教育、医学 |
| 优化/算法新框架 | Bilevel 合约设计、Gradient‑Based CLA、第二阶 AUC 代理、稀疏层级 RL、冻结‑解冻 BO、全局‑局部约束优化、随机神经网络在线学习 | 15、19、27、46、60、71、78、84、89、95、111、124 | 经济合约、在线学习、超参数调优、控制、资源分配 |

以上热点相互交叉：**隐私+高效推理**（5、6、38），**图神经网络+经典算法预训练**（68），**基础模型+表格/EEG合成先验**（20、70），**强化学习+决策理论+分布鲁棒**（40、51、66），**生成模型+可解释性**（22、39、73、79），展示了 2025 年机器学习研究正向“跨模态、跨领域、跨理论”深度融合的趋势。

---

## 2️⃣ 隐私保护与安全学习

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] On the Sample Complexity of Differentially Private Policy Optimization** | 首次从**样本复杂度**角度系统研究**差分隐私（DP）**在强化学习策略优化中的代价；提出针对**on‑policy**学习的 DP 定义。 | 统一框架分析 PG、NPG 等主流 PO 算法在 DP 约束下的样本需求；证明隐私成本往往只出现于**低阶项**。 | 机器人、健康护理、大模型训练等 PO 场景的理论分析。 |
| **[6] DictPFL: Efficient and Private Federated Learning on Encrypted Gradients** | 将**同态加密（HE）**与**字典分解**结合，实现 **全梯度加密**，但通信/计算开销仅约 **1/500–1/750**。 | 两大模块：Decompose‑for‑Partial‑Encrypt（静态字典+可加密查找表）+ Prune‑for‑Minimum‑Encrypt（历史‑驱动稀疏掩码）。 | 多机器学习任务的联邦学习；对比 FL‑HE 现有方法显示 2× 以内的运行时。 |
| **[38] Leverage Unlearning to Sanitize LLMs** | 提出 **SANI**：通过**神经元复位** + **细粒度微调** 让已微调 LLM 清除敏感记忆。 | 只在 **最后几层** 重置神经元，并在 **有限 epoch** 内完成，保持模型性能。 | 医疗、商业细调 LLM 的隐私合规化。 |
| **[66] Cost Minimization for Space‑Air‑Ground Integrated MEC** | 在 **SAGIN‑MEC** 框架下使用 **MADDPG‑COCG** 解决联合 **任务卸载‑轨迹‑资源分配** 的 NP‑hard问题。 | 多智能体 DDPG + 凸优化 + 联合博弈；兼顾 **时变网络、混合离散‑连续决策**。 | 对 UAV、卫星、地面用户的任务调度与成本最小化。 |
| **[76] DEEDEE: Fast and Scalable Out‑of‑Distribution Dynamics Detection** | 用 **两统计量（全局均值 + RBF 相似度）** 替代复杂的表示‑层检测，实现 **600×** 计算加速。 | 兼容多种 RL 轨迹，显示在 OOD 检测基准上 **+5%** 精度。 | 安全关键 RL 系统的异常检测。 |
| **[84] Joint Score‑Threshold Optimization for Interpretable Risk Assessment** | 使用 **混合整数规划（MIP）** 同时优化 **风险评分权重+阈值**，兼顾 **稀疏、符号约束**。 | 连续放宽 + MIP 求解，针对 **医院跌倒风险** 实验。 | 医疗风险评估工具的可解释、可部署化。 |

**共性**：均聚焦**在保证模型功能的同时，降低隐私泄漏或异常风险**。**差分隐私**（[1]）提供理论层面的样本需求分析；**同态加密 + 字典分解**（[6]）与**梯度擦除**（[38]）提供实用系统实现；**MDP / RL OOD**（[76]）和**MIP 风险评分**（[84]）则从**决策安全**角度出发。  

**趋势**：隐私与安全已从**单一加密/DP**向**端到端系统级协同**（如联合优化、模型去记忆、快速 OOD 检测）演进，且 **计算成本**正在被大幅压缩（例如 [6]、[38]、[76]）。

---

## 3️⃣ 高效推理与硬件协同

| 论文 | 核心贡献 | 方法亮点 | 应用/实验 |
|------|----------|----------|-----------|
| **[5] Accelerating Mobile Inference through Fine‑Grained CPU‑GPU Co‑Execution** | 在移动端通过 **OpenCL SVM** 实现 **细粒度 CPU‑GPU 同步**，并用 **机器学习预测** 各算子运行时间。 | 预测模型捕获 GPU kernel 调度时间；SVM 避免大量拷贝；实现 **线性层 1.89×、卷积层 1.75×** 加速。 | Pixel 5 上的 ResNet、MobileNet 推理。 |
| **[45] Randomized Neural Network with Adaptive Forward Regularization for Online Task‑free Class Incremental Learning** | 引入 **前馈正则化（–F）** 与 **随机 NN** 实现 **一次性闭式增量更新**，无回放、无灾难性遗忘。 | 基于 **Recursive Convex Optimization**，自动调节正则化强度。 | 图像增量分类（6 项指标），展示比传统 ridge 更优。 |
| **[58] Parameter‑Free Hypergraph Neural Network for Few‑Shot Node Classification** | **ZEN**：全线性、无参数的**超图 NN**，闭式解 + 冗余感知传播。 | 通过 **解析矩阵逆** 达到 **696×** 推理加速，且提供可解释的节点重要度。 | 11 个超图基准，显著超过 8 种基线。 |
| **[88] Transformer Based Linear Attention with Optimized GPU Kernel Implementation** | 设计 **CUDA 高度优化的 Linear Attention 前向/反向** 实现，提升 **3.3×** 速度、降低 **3.6×** 内存。 | 在 **1.4B 参数 LLM** 训练中达标，并在推理基准维持与 Softmax Attention 同等表现。 | 大规模语言模型训练与推理。 |
| **[99] K‑DAREK: Distance Aware Error for Kurkova Kolmogorov Networks** | 为 **KKAN** 推导 **距离感知误差界**，在安全控制案例中实现 **4×** 速度、**10×** 效率提升。 | 误差随最近训练点距离自适应；混合 **MLP‑spline** 架构。 | 真实房价估计、机器人安全控制。 |
| **[112] Agentic Reinforcement Learning for Real‑World Code Repair** | 构建 **可复现的 RL 代码修复管线**（1 K+ 真实 issue），展示 **SFT + RL** 在 **7‑20%** 绝对提升。 | 采用 **QL‑3‑B** 进行强化学习，使用 **思
