# 2020-02-24 · cs.LG · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑02‑24 cs.LG 研究动态报告  
**共 53 篇论文**（第 1 页 / 共 53 页）  

---

## Ⅰ. 热点方向概览

| 方向 | 涉及篇数 | 关键词（抽取自摘要） |
|------|----------|----------------------|
| **深度强化学习 & 近似控制** | 5 | Deep Q‑Agents 转移学习、Q‑learning 方差、鲁棒自适应控制、因果战略回归、延迟影响的多臂赌博 |
| **表示学习、字典/嵌入 & 生成模型** | 15 | ℓₚ‑范数字典学习、Omni‑Scale 时序卷积、二值/脉冲网络、隐蔽网络嵌入、几何正则化形状、嵌入物理粗粒化、递归 Dirichlet Belief Network、对比相似匹配、变分 Hyper‑RNN、动态 Normalizing Flow、Wasserstein 重心、层次化 VAE、稀疏网络学习 |
| **公平性、鲁棒性 & 对抗安全** | 9 | 一步 FGSM 对抗训练、FR‑Train 公平+鲁棒、个体公平证书、线性回归对抗训练权衡、深度最近邻异常检测、xAI‑GAN、BatchNorm 对残差块的偏置、解释性 LRP、黑盒 BOBYQA 对抗样本 |
| **元学习、NAS、优化算法** | 12 | 半监督 NAS、SGD‑无放回收敛、Lagrangian 分解验证、滚动 BO、Scheduled‑Restart Momentum、Mirror‑Descent 重参数化、ReLU 网络凸优化、PAC 多源学习、结构化分布学习、PU 学习正偏移、受损专家建议预测、特征选择 R 包 |
| **多臂赌博 & 图/网络分析** | 6 | 多臂赌博“贪婪”算法、节点消歧 FONDUE、适应性传播 GCN、消息传递高阶路径、非存在属性聚类、基于规则的 SupRB |
| **数据删除 & 隐私/安全** | 2 | 线性/逻辑模型近似数据删除、神经网络内部隐藏隐蔽模型 |
| **小数据/领域知识** | 2 | 小样本分类器校准、注入领域知识进行跨精度计算调优 |

> **总体趋势**：  
> 1. **表示学习的多样化**——从经典字典学习到高维几何正则化、从二值化到脉冲网络、从隐蔽模型到时序生成模型，体现 “把物理/结构先验嵌入神经网络” 的强烈需求。  
> 2. **对抗安全与公平的合成**——多篇工作把 **鲁棒性**、**公平性** 与 **效率** 同时纳入训练目标（FGSM + PNIL、FR‑Train、个体公平证书），预示未来安全‑公平‑高效三位一体的训练框架将成为主流。  
> 3. **算法效率的极致追求**——从 **一次步长对抗训练**、**自适应传播的 GCN**、**滚动 BO 的蒙特卡罗加速**、**SGD‑无放回的收敛紧界** 到 **Scheduled‑Restart Momentum**，显示社区对 **减少计算成本、提升收敛速度** 的持续关注。  
> 4. **元学习与自动化**——**半监督 NAS**、**结构化分布学习**、**多源 PAC** 等把 **少量标注/不可信数据** 与 **大规模模型搜索** 结合，凸显对 **数据稀缺** 与 **模型可验证** 的双重需求。  

---

## Ⅱ. 代表性工作（精选 10 篇）

| # | 论文 | 主要贡献 | 方法要点 | 任务/实验 |
|---|------|----------|----------|------------|
| 1 | **How Transferable are the Representations Learned by Deep Q Agents?** | 首次系统性评估 **Deep RL** 中 **表征 vs. 策略** 的可迁移性，发现迁移效益高度非对称且依赖环境复杂度。 | 在多组 Atari 游戏对中 **保留/冻结** 部分卷积层后再微调；比较 **冻结** 与 **微调** 两种方式。 | 在相同/相关游戏上进行转移学习实验，展示简易环境可帮助复杂任务，加速学习。 |
| 2 | **Complete Dictionary Learning via ℓₚ‑norm Maximization** | 提出 **ℓₚ（p>2）最大化** 的完整字典学习框架，理论证明全局极大点与真字典高概率接近，且对高斯噪声鲁棒。 | 基于 **Generalized Power Method (GPM)**，先快速进入全局极大点邻域，再 **线性收敛**。 | 大规模合成与真实信号实验表明 **p=3** 在计算效率与鲁棒性上优于传统方法。 |
| 3 | **Omni‑Scale CNNs: a simple and effective kernel size configuration for time series classification** | 通过 **OS‑block**（一组素数尺度卷积核）实现 **一次性覆盖最优感受野**，省去数据集级别的搜索。 | 根据时间序列长度自动选取若干 **素数** 大小的卷积核，拼接形成 **Omni‑Scale** 块。 | 在 4 大单/多变量时序基准上（UCR、UCI 等）取得 SOTA，且模型结构极其简洁。 |
| 4 | **Exploring the Connection Between Binary and Spiking Neural Networks** | 证明 **极端量化的脉冲网络**（Binary Spiking NN）在 CIFAR‑100、ImageNet 上可达到几乎 **full‑precision** 精度，开启 **二值脉冲硬件** 的可能。 | 采用 **非脉冲网络的标准训练** → **转换为脉冲网络**；加入 **设计时/运行时优化** 降低推理延时。 | 实验显示延时下降 **1 量级**，且在 **In‑Memory** 二值硬件上无精度损失。 |
| 5 | **Causal Strategic Linear Regression** | 在 **战略分类** 中引入 **因果** 视角：特征改变会影响 **真实结果**，并提出三类目标的 **有效学习算法**（预测、激励、系数估计）。 | 通过 **交互式决策规则** 实现 **因果干预**，克服此前的 **NP‑hard** 限制。 | 在合成线性环境与信用评分案例中验证 **样本效率** 与 **系数恢复** 的优势。 |
| 6 | **Robust Learning‑Based Control via Bootstrapped Multiplicative Noise** | 将 **非渐近统计不确定性**（bootstrap 估计的方差）直接嵌入 **LQR‑乘性噪声** 控制器，实现 **鲁棒自适应控制**。 | 三步：最小二乘估计 → **Bootstrap 重采样** 量化不确定性 → **乘性噪声 LQR** 设计。 | 在数值仿真（倒立摆、线性系统）中对比 **确定性等价控制**，显著降低 **期望 regret** 与 **风险 regret**。 |
| 7 | **Approximate Data Deletion from Machine Learning Models** | 提出 **线性/逻辑模型** 的 **近似删除** 方法，**计算复杂度 O(d)**，与训练数据量 **n** 无关，是现有 **超线性** 方法的突破。 | 基于 **Sherman‑Morrison‑Woodbury** 公式的增量更新；设计 **特征注入测试** 检验删除彻底性。 | 在合成与真实数据（UCI）上验证 **删除误差** 远低于重新训练。 |
| 8 | **Towards Rapid and Robust Adversarial Training with One‑Step Attacks** | 通过 **均匀噪声初始化** + **Pixelwise Noise Injection Layer (PNIL)** 让 **FGSM** 具备 **PGD** 级别的鲁棒性且 **训练更快**。 | PNIL 在每次前向时从 **学习的高斯分布** 采样噪声；噪声 + FGSM 防止 **梯度遮蔽**。 | 在 CIFAR‑10/100、SVHN 等数据上，FGSM + PNIL 的鲁棒精度 **匹配或超越** PGD‑based 对抗训练，并显著加速训练。 |
| 9 | **SemiNAS: Semi‑Supervised Neural Architecture Search** | 将 **未评估的架构** 当作 **无标记样本**，通过 **迭代预测‑标签** 循环提升 **NAS** 效率。 | 初始用少量 **架构‑精度对** 训练 **准确率预测器** → 为大量 **未评估架构** 生成伪标签 → 再次训练提升预测器。 | 在 **NASBench‑101** 上仅用 **1/7** 的真实对即可达 **94.02 %** 测试精度；在 ImageNet、LJSpeech 等任务上同样表现优越。 |
|10| **Batch Normalization Biases Residual Blocks Towards the Identity Function in Deep Networks** | 揭示 **BatchNorm** 在 ResNet 初始化时把 **残差支路** 缩小约 **√depth**，从而使网络**靠近恒等映射**；基于此提出 **无需 BN 的初始化**。 | 通过理论推导与实验验证 **BN** 的标度效应；提出 **scale‑aware 初始化** 使深层 ResNet 在无 BN 情况下可训练。 | 在 ResNet‑101/152 上对比 **学习率、批大小**，显示 **BN** 对大批次有显著优势，小批次影响有限。 |

> **这些工作代表了当日 cs.LG 最具影响力的创新点**：从 **表示迁移**、**高效生成**、**因果战略**、**鲁棒控制**、**公平鲁棒** 到 **优化加速**，覆盖了机器学习理论、算法、系统三个层面。

---

## Ⅲ. 新颖方法速览（按技术子类划分）

### 1. 表示学习与生成模型
| 方法 | 亮点 | 适用场景 |
|------|------|----------|
| ℓₚ‑norm 最大化字典学习（[2]） | 使用 **p>2** 的范数提升噪声鲁棒性，GPM 收敛快 | 信号恢复、稀疏编码 |
| Omni‑Scale Block（[3]） | 采用 **素数** 组合自动覆盖最优感受野 | 1‑D 时序分类、工业监控 |
| Binary‑Spiking 网络（[4]）
