# 2017-11-20 · cs.LG · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2017‑11‑20 机器学习（cs.LG）研究动态报告  

## 一、当天热点方向概览  

| 热点方向 | 涉及论文（编号） | 主要研究诉求 |
|----------|----------------|--------------|
| **模型安全、隐私与鲁棒性** | 1、2、5、9、10、14 | 数据删除/公平、模型提取监测、对抗扰动验证、鲁棒聚类、半监督抗噪、缺失传感器恢复 |
| **新型网络结构与可扩展架构** | 4、6、7、8、12、16 | 旋转等变卷积、模块化持续学习、深层正交 NMF、双向条件 GAN、图卷积网络、非对称 VAE |
| **可解释与可复现的工程实践** | 3、11、13、15 | 正半定嵌入、Deep Q‑Network 复现指南、医学诊断基准、天气敏感需求预测 |
| **理论突破与算法层面创新** | 5、9、16 | 混合整数规划验证、Sum‑of‑Squares（SOS）张量松弛、引入辅助变量的变分推断 |

> **科普提示**：上述方向都围绕“让机器学习模型更安全、更可靠、更易于在真实场景中落地”。其中**鲁棒性**指模型在面对噪声、对手攻击或数据缺失时仍能保持预期表现；**可扩展性**则是指模型能够在大规模或多任务环境下高效运行。

---

## 二、代表性工作深度解读  

### 1. 模型安全与隐私‑鲁棒性  

| 编号 | 题目 | 核心贡献 | 关键技术点 | 实验/应用场景 |
|------|------|----------|------------|--------------|
| **1** | **Deletion‑Robust Submodular Maximization at Scale** | 首次提出 **内存高效** 的中心化、流式及分布式算法，能够在任意数量的**对手删除**（出于隐私或公平）下取得 **常数因子近似** 保障。 | - 子模函数 (submodular) 最大化<br>- 常数因子近似证明<br>- 支持批量删除的 **streaming** 与 **distributed** 框架 | (i) Uber 接客点位在位置隐私约束下的选点；(ii) 收入与犯罪率预测中的 **公平特征选择**；(iii) 2,458,285 条人口普查特征向量的鲁棒摘要 |
| **2** | **Model Extraction Warning in MLaaS Paradigm** | 在 **机器学习即服务（MLaaS）** 场景下，提供 **实时监控**，量化模型被“提取”进度，帮助模型所有者提前预警。 | - 基于 **信息增益** 的学习速率度量<br>- **查询摘要** 与 **特征空间覆盖** 统计（针对协同攻击）<br>- 计算开销低，可直接做为云服务插件 | 在 **BigML** 平台上对决策树模型进行实验，使用公开数据集并模拟多种提取攻击策略 |
| **5** | **Evaluating Robustness of Neural Networks with Mixed Integer Programming** | 将 **分段线性网络** 的鲁棒性验证等价转化为 **混合整数规划（MIP）**，在 **最小对抗扰动** 任务上实现 **数百倍** 加速。 | - 对 ReLU、max‑pool 等非线性层的 **紧致 MIP 表达**<br>- **预求解（presolve）** 算法充分利用约束信息<br>- 可对 **上千层、上万 ReLU** 的卷积网络进行完整证明 | 在 MNIST 上精确评估 $l_\infty$ ≤ 0.1 的对抗准确率；首次给出 **4.38%** 样本有对抗例、其余具 **证书** 的鲁棒率 |
| **9** | **Better Agnostic Clustering Via Relaxed Tensor Norms** | 引入 **SOS（Sum‑of‑Squares）张量范数** 的凸松弛，为 **$k$‑means** 在 **无模型假设、带异常点** 的环境下提供 **多项式时间** 的近似算法。 | - 将 **注入张量范数** 松弛为 SOS 程序<br>- 证明 **Poincaré 不等式** 分布族的张量范数上界<br>- 兼容 **$\gamma$‑分离** 条件下的 **高斯混合** 学习 | 通过理论分析给出 $\Omega(k^{\gamma})$ 分离要求；在加入 $\epsilon$ 比例异常点仍保持恢复能力 |
| **10** | **Virtual Adversarial Ladder Networks For Semi‑supervised Learning** | 将 **Ladder 网络** 与 **虚拟对抗训练（VAT）** 融合，使 **潜在空间** 同时受 **噪声平滑** 与 **层级噪声** 双重正则，显著提升少标签学习效果。 | - **层级虚拟对抗噪声（LVAN‑LW）** 机制<br>- 在 **MNIST** 上仅 5 个标签/类即可达到 **1.42%** 错误率<br>- 对 **L2‑正则化快速梯度攻击** 的鲁棒率提升至 **2.4%** | 对比 Ladder、VAT 单独使用的结果，展示了 **协同增强** 的效果 |
| **14** | **Recover Missing Sensor Data with Iterative Imputing Network** | 通过 **迭代填补网络（Iterative Imputing Network）** 捕获隐藏的时间动态，实现对 **传感器缺失值** 的高精度恢复。 | - 基于 **上下文摘要** 的循环填补<br>- 多次迭代更新提升估计质量<br>- 在 **北京空气质量/气象** 数据集上显著优于传统插值 | 在不同缺失率下均保持领先，表明对 **时间序列缺失** 的鲁棒处理潜力 |

### 2. 新型网络结构与可扩展架构  

| 编号 | 题目 | 创新点 | 结构/方法细节 | 主要实验 |
|------|------|--------|----------------|----------|
| **4** | **Learning Steerable Filters for Rotation Equivariant CNNs** | 通过 **可旋转滤波器（Steerable Filters）** + **群卷积** 实现 **平移+旋转等变**，避免插值失真。 | - 滤波器表示为 **原子滤波器的线性组合**，使用 **He 初始化** 的推广<br>- 多方向采样提升样本复杂度 | 在 **Rotated MNIST** 与 **ISBI 2012 2D EM** 任务上取得 **SOTA** |
| **6** | **Modular Continual Learning in a Unified Visual Environment** | 提出 **模块化强化学习** 框架，配合 **奖励映射预测（Reward‑Map Prediction）** 与 **动态神经投票（Neural Voting）** 进行任务切换。 | - 环境支持统一视觉交互，多任务统一表示<br>- 模块结构采用 **早期瓶颈 + 低阶多项式非线性 + 对称性** 设计 | 与传统网络比较，模块仅需更少样本/神经元即可达到相同或更好表现 |
| **7** | **Deep Approximately Orthogonal Nonnegative Matrix Factorization for Clustering** | 将 **非负矩阵分解 (NMF)** 深度化，同时加入 **近似正交约束**，实现层次化聚类。 | - 多层 NMF 结构，层间通过 **正交化** 控制特征冗余<br>- 兼顾 **非负性** 与 **正交性** 的优化 | 在两个人脸数据集上超越所有单层 NMF 及其他深层变体 |
| **8** | **Bidirectional Conditional Generative Adversarial Networks** | 在 **cGAN** 基础上加入 **逆向编码器**，实现 **$x\!\rightarrow\!(z,c)$** 的双向映射，且通过 **外部因子损失** 与 **动态权重** 提升 **$c$ 的解码准确度**。 | - 同时训练 **Generator、Discriminator、Encoder**<br>- 引入 **Extrinsic Factor Loss** 与 **动态重要性权重** | 与同类 **Encoder‑cGAN** 对比，展示更好的 **条件分离** 与 **生成质量** |
| **12** | **Residual Gated Graph ConvNets** | 将 **卷积神经网络** 推广至 **任意大小图**，引入 **门控边缘** 与 **残差连接**，系统性比较 **Graph RNN** 与 **Graph ConvNet**。 | - 设计 **Gated Edge** 加权与 **Residual** 结构<br>- 对 **子图匹配** 与 **图聚类** 两大基准进行受控实验 | 在准确率上提升 **3‑17%**，速度提升 **1.5‑4×**，残差提升约 **10%** |
| **16** | **Asymmetric Variational Autoencoders** | 通过向 **变分分布** 引入 **辅助变量**（无需密度评估），构造 **隐式复杂后验**，实现更灵活的推断网络。 | - **Auxiliary Variable** 交叉熵不参与 ELBO 计算<br>- 实际后验为 **混合** 多个简单后验的 **概率混合**<br>- 可用 **神经网络** 参数化 | 在多种 **密度估计** 任务上表现优于传统 VAE、IWAE 等基线 |
| **3** | **Positive semi-definite embedding for dimensionality reduction and out-of-sample extensions** | 提出 **正半定核** 的 **无限维 SDP** 形式，得到 **自适应非线性嵌入**，并提供 **外推公式** 以实现 **样本外推**（out‑of‑sample）能力。 | - 求解 **正半定核** 的特征向量作为嵌入坐标<br>- 在弱/强平滑假设下均有解<br>- 具备 **鲁棒对异常值** 的优势 | 与传统 **谱嵌入** 比较，展示更高的异常值鲁棒性 |

### 3. 可解释、可复现的工程实践  

| 编号 | 题目 | 价值说明 | 关键内容 |
|------|------|----------|----------|
| **11** | **Implementing the Deep Q‑Network** | 为 **DQN** 的复现提供 **完整实现细节**（终止条件、梯度下降、平台兼容性），帮助研究者降低实现壁垒。 | - 代码结构与超参数透明化<br>- 性能优化技巧（如并行经验回放） |
| **13** | **On Breast Cancer Detection: An Application of Machine Learning Algorithms on the Wisconsin Diagnostic Dataset** | 系统比较 **6 种 ML**（GRU‑SVM、线性回归、MLP、最近邻、Softmax 回归、SVM），验证在医学影像诊断中 **模型选择** 的重要性。 | - MLP 达到 **≈99.04%** 测试准确率<br>- 所有模型均 >90% |
| **15** | **Utilizing artificial neural networks to predict demand for weather-sensitive products at retail stores** | 构建 **ANN** 需求预测模型，针对 **Walmart** 零售链的 111 种受天气影响的商品，展示 **天气事件** 对库存管理的直接影响。 | - 特征工程覆盖 **历史销量、天气指数** 等<br>- 实验报告模型的 **准确性** 与 **鲁棒性** |
| **3**（再次提及） | **Positive semi-definite embedding…** | 提供 **out‑of‑sample** 公式，使得降维模型在 **新数据** 到来时无需重新训练，提升实际部署的便利性。 |

### 4. 理论突破与算法层面创新  

| 编号 | 题目 | 理论贡献 | 适用范围 |
|------|------|----------|----------|
| **5** | **Evaluating Robustness of Neural Networks with Mixed Integer Programming** | 将 **完整验证**（complete verifier）问题转化为 **紧致 MIP**，实现 **规模提升**（10×以上） | 任何**分段线性**（ReLU、max‑pool）网络 |
| **9** | **Better Agnostic Clustering Via Relaxed Tensor Norms** | 引入 **SOS 张量范数** 松弛，证明 **Poincaré** 分布族的张量上界，提供 **强鲁棒聚类** 理论 | 多种 **Poincaré** 分布（高斯、强对数凹等） |
| **16** | **Asymmetric Variational Autoencoders** | 通过 **辅助变量** 打破对 **变分后验密度** 的计算限制，使 **隐式复杂后验** 成为可能 | 任意 **潜在变量模型** 的变分推断 |

---

## 三、新颖方法细节（按论文编号逐条展开）  

1. **Deletion‑Robust Submodular Maximization**  
   - **算法**：三套实现（中心化、流式、分布式），均采用 **单遍遍历** 与 **局部更新**，内存占用仅与 **当前选取集合大小** 成线性。  
   - **理论**：对 **任意对手删除**（数量不受限）证明 **$(1-1/e-\epsilon)$** 近似（常数因子）。  
   - **应用**：在 Uber 数据上加入 **位置隐私噪声** 后仍能挑选
