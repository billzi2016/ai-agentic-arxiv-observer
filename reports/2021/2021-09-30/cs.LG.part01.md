# 2021-09-30 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑30 cs.LG 研究动态报告**  
（共 45 篇论文，全文基于摘要信息，未做任何捏造）

---

## 一、热点方向概览

| 方向 | 关键关键词 | 代表性趋势 |
|------|------------|------------|
| **时间序列建模 & 域适应** | 多源 domain adaptation、缺失值处理、异构/不规则序列、风速预测、运动传感 | 通过 **对比‑对抗学习**、跨源标签信息、专用缺失值特征学习提升多源、缺失场景的鲁棒性；将 **图卷积 + WaveNet** 融入多尺度时空建模。 |
| **强化学习（RL）在决策与控制** | PPO、协同多智能体 RL、监控规避、移动网络协同、金融高频交易、顺序式 Bandit | 将 **深度 RL** 与 **贝叶斯/高阶优化**、**协同图结构** 结合，解决 **连续监控规避**、**大规模基站协同**、**高频加密货币交易** 等真实世界的高维、时变决策问题。 |
| **模型压缩、蒸馏与稀疏化** | 剪枝‑蒸馏、数据自由剪枝、结构化激活、稀疏化自蒸馏、架构搜索 | 通过 **先剪枝再蒸馏**、**自蒸馏剪枝**、**RED++ 哈希剪枝** 等策略，在保持或提升精度的前提下显著降低参数和计算量；同时 **NAS+自动增强** 进一步挖掘轻量化网络。 |
| **可解释性、鲁棒性与安全** | DOME 激活、局部解释 XPROAX、树模型解释稳定性、零日攻击检测、伪造检测、O​OD 检测 | 研发 **新型激活函数**（DOME）提升对抗鲁棒性；提出 **基于反事实的局部解释**；系统评估 **全局特征重要性** 稳定性；用 **零样本学习** 检测未知网络攻击；提供 **OOD 检测实用指南**。 |
| **生成模型与时空数据** | SPATE‑GAN、COT‑GAN、自动回归嵌入、物理逆向学习 | 将 **因果最优传输** 与 **自回归嵌入 loss** 融合，提高对 **复杂流体、天气、点过程** 等时空数据的生成质量；提出 **基于物理逆向的高阶优化** 来克服梯度波动。 |
| **图神经网络 / 网络嵌入** | 神经过程 NPGNN、对抗自编码器、社区检测一致估计、规则化表示学习 | **Meta‑学习的 Neural Process** 让 GNN 在 **归纳链路预测** 中既能利用小子图也能快速迁移；**对抗自编码器** 捕捉显式与潜在图结构；提出 **SCSTC** 框架统一评估社区检测一致性。 |
| **联邦学习、隐私与分布式训练** | 编码抗拖延、FedDrop、隐私分布式 DRL、梯度代码 | 使用 **一次性填充 + 梯度码** 兼顾 **隐私** 与 **抗拖延**； **FedDrop** 按通信信道自适应剪枝； **全局‑本地混合网络** 实现 **多代理 DRL** 隐私协作。 |
| **物理驱动学习、逆问题** | Scale‑invariant 学习、物理逆向、自动微分 | 将 **高阶逆问题求解器** 的更新嵌入梯度流，显著提升在 **强非线性物理系统**（如控制、参数估计）上的学习效率。 |
| **自动机器学习、超参数优化** | GPBT、DAAS、规则化可解释分类、Deep Embedded K‑Means | **血缘‑种群训练** 让超参数随模型进化，提高搜索效率；**可微 NAS + 自动增强** 同时搜索网络结构和数据增强策略；**规则化表示学习** 用连续投影实现可解释且可扩展的离散规则。 |
| **医学、农业、生物信息** | OOD 检测、血液电子病历、Mulberry 产量、Molecule3D、表格提取 | 为 **临床 EHR** 提供 OOD 评估框架；用 **随机森林** 预测 **桑叶产量**；构建 **4M 分子 3D 基准**；发布 **PubTables‑1M** 大规模表格结构数据集。 |

---

## 二、主题深度拆解与论文细节

### 1. 时间序列建模与域适应
- **共性**：多数工作聚焦在 **跨域、跨源、缺失值** 等真实数据痛点，使用 **对比学习、对抗学习、图卷积** 或 **专门的缺失值编码** 来提升特征表达的鲁棒性。
- **论文亮点**  
  1. **CALDA**（[1]）  
     - 将 **contrastive learning** 与 **adversarial domain alignment** 结合，针对 **多源时间序列 UDA**。  
     - 通过 **跨源标签信息** 拉近同标签样本、拉远异标签样本，**无需数据增强或伪标签**，在 **人类活动识别**、**肌电**、**合成数据** 上显著超越基线。  
  2. **LIFE**（[8]）  
     - 采用 **“个体特征学习”** 思路：利用 **相关维度的辅助信息** 抑制缺失维度噪声，兼顾 **相关性利用** 与 **干扰抑制**。在 3 大真实 MTS 数据集上优于 SOTA。  
  3. **Multi Scale Graph Wavenet**（[30]）  
     - 将 **图卷积** 与 **Dilated WaveNet** 融合，捕获 **空间‑时间** 依赖，针对 **丹麦风速** 多站点数据提升 4‑5%。  
  4. **PIETS**（[35]）  
     - 设计 **不规则编码器 + 并行子网络 + 注意力**，应对 **多源、时间不规则** 的疫情（COVID‑19）数据，显著超过现有方法。  
  5. **Two ways towards combining Sequential Neural Network and Statistical Methods**（[37]）  
     - 提出 **分解‑统计‑机器学习** 双路框架：对线性/非线性稳定部分使用统计模型，对不稳定部分使用深度网络；或将统计特征并入学习输入，两种方式在不同稳定度序列上提升 >60%。  
  6. **Wind speed forecasting** 与 **LIFE**、**PIETS** 的实验共同表明，**多尺度/多源信息融合** 正在成为时间序列预测的主流趋势。

### 2. 强化学习（RL）在高风险决策与大规模系统
- **共性**：将 **深度 RL** 与 **贝叶斯、协同图、连续控制** 结合，目标是 **提高样本效率、处理连续动作空间、实现多代理协同**。
- **论文亮点**  
  1. **Bitcoin Transaction Strategy Construction Based on Deep Reinforcement Learning**（[2]）  
     - 使用 **PPO** + **LSTM** 预测价格、构造交易策略；在模拟环境中收益比最佳基准提升 **31.67%**，证明高频加密交易可用深度 RL。  
  2. **Surveillance Evasion Through Bayesian Reinforcement Learning**（[5]）  
     - 连续 2‑D 逃逸任务：**GP** 估计未知监视强度，**Hamilton‑Jacobi PDE** 规划最优轨迹，**置信上界** 平衡探索‑利用；实验显示显著优于传统基于离散图的 RL。  
  3. **Coordinated Reinforcement Learning for Optimizing Mobile Networks**（[26]）  
     - 引入 **coordination graph** 把基站之间的相互干扰显式建模，使用 **edge‑value NN** 学习协同策略；局部更新与参数共享支持 **百级基站** 大规模优化。  
  4. **Adapting Bandit Algorithms for Settings with Sequentially Available Arms**（[29]）  
     - 定义 **Seq** 元算法，将经典 **MAB** 策略扩展到 **顺序出现的臂** 场景（广告投放、环境监测），在前期获取更多信息，保持原理论保证。  

### 3. 模型压缩、蒸馏与稀疏化
- **共性**：**先剪枝后蒸馏**、**自蒸馏剪枝**、**数据自由哈希剪枝** 以及 **NAS+自动增强** 成为降低模型体积的关键技术；多数方法在 **GLUE、ImageNet、ResNet 系列** 上验证有效。  
- **论文亮点**  
  1. **Prune Your Model Before Distill It**（[17]）  
     - 提出 **剪枝‑再蒸馏** 框架，理论上剪枝模型起到 **正则化** 作用，降低学生网络的泛化误差。提供 **代码**。  
  2. **Deep Neural Compression Via Concurrent Pruning and Self-Distillation**（[20]）  
     - **自蒸馏** 通过 **交叉相关 loss** 同时指导剪枝与知识保持，显著提升 **GLUE/XGLUE** 上的单语言和跨语言性能，且比同等规模的独立小模型更好。  
  3. **RED++ : Data-Free Pruning of Deep Neural Networks via Input Splitting and Output Merging**（[43]）  
     - 仅利用 **权重哈希** 发掘冗余，提供 **理论准确率保底** 与 **高压缩比**（在 ResNet、MobileNet、EfficientNet 上均优于其他无数据剪枝方法）。  
  4. **DAAS: Differentiable Architecture and Augmentation Policy Search**（[33]）  
     - 将 **可微 NAS**（Gumbel‑softmax） 与 **策略梯度自动增强** 融合，实现同时搜索网络结构与数据增强策略，取得 **CIFAR‑10 97.91%**、**ImageNet 76.6% Top‑1** 的新纪录。  
  5. **Semi-tensor Product-based TensorDecomposition for Neural Network Compression**（[27]）  
     - 引入 **半张量乘积** 让因子维度不必严格匹配，得到 **STTu / STT / STR** 分解，分别在 **ResNet**、**WideResNet** 上实现 **9‑179×** 更高压缩率（仅 2% 精度下降）。  

### 4. 可解释性、鲁棒性与安全
- **共性**：针对 **模型解释的准确性/稳定性**、**对抗鲁棒性** 与 **未知攻击检测** 提出新方法，并对现有技术进行系统评估。  
- **论文亮点**  
  1. **Introducing the DOME Activation Functions**（[4]）  
     - **DOME**（Difference Of Mirrored Exponential）激活函数自然产生 **类紧凑** 与 **正则化** 效果，可替代 **sigmoid / tanh** 或 **softmax**，实验显示对 **对抗攻击** 更具鲁棒性。  
  2. **XPROAX-Local explanations for text classification**（[19]）  
     - 使用 **反事实** 为起点的 **两阶段采样** 构造更具意义的邻域，生成 **词级 intrinsic / extrinsic 解释**，在定性/定量指标上均优于竞争方法。  
  3. **On the Trustworthiness of Tree Ensemble Explainability Methods**（[38]）  
     - 系统评估 **global feature importance**（gain、SHAP）在 **输入扰动** 与 **模型扰动** 下的 **准确性/稳定性**，发现在高维噪声或不同随机种子下表现不佳，提示需慎用。  
  4. **From Zero-Shot Machine Learning to Zero-Day Attack Detection**（[9]）  
     - 将 **零样本学习** 引入 **网络入侵检测**，在属性学习阶段映射已知攻击到语义属性，推断阶段通过属性关系检测 **零日攻击**；使用 **Wasserstein Distance** 量化攻击相似度，发现某些高级攻击在特征分布上高度异质，导致检测率低。  
  5. **Impact of Channel Variation on One-Class Learning for Spoof Detection**（[14]）  
     - 研究 **编解码器模拟的信道变化** 对 **单类分类防伪系统** 的影响，发现严格的嵌入空间约束会削弱性能；**多条件训练** 与 **自定义 mini‑batch** 能提升约 35.5%。  

### 5. 生成模型与时空数据
- **共性**：在 **复杂时空过程**（流体动力学、天气、点过程）上，**GAN** 与 **因果最优传输（COT）** 结合，并加入 **自回归嵌入 loss** 或 **物理逆向高阶优化**，提升生成质量与物理一致性。  
- **论文亮点**  
  1. **SPATE‑GAN**（[21]）  
     - 基于 **COT‑GAN** 引入 **自回归嵌入 loss**（SPATE 指标衡量空间‑时间自相关），无需改动网络结构即可在 **湍流、log‑Gaussian Cox、全球气象** 数据上提升表现。  
  2. **Scale‑invariant Learning by Physics Inversion**（[22]）  
     - 将 **高阶逆问题求解器** 的更新作为 **梯度替代**，解决 **物理过程梯度波动大** 的痛点，在多种物理系统中显著加速收敛。  

### 6. 图神经网络、网络嵌入与社区检测
- **共性**：强调 **元学习**、**对抗正则化** 与 **统一一致性评估**，提升 **链路预测、节点分类、社区检测** 的泛化与解释性。  
- **论文亮点**  
  1. **How Neural Processes Improve Graph Link Prediction**（[13]）  
     - **NPGNN** 使用 **Neural Process** 元学习框架，让 GNN 在 **归纳链路预测**（仅有子图训练）上仍保持强竞争力；实验显示在真实图上超越 SOTA。  
  2. **Latent Network Embedding via Adversarial Auto‑encoders**
