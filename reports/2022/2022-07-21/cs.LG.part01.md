# 2022-07-21 · cs.LG · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑07‑21  cs.LG 当日研究动态报告**  
（共 35 篇论文，约 4500 字，信息密度极高，兼具科普性，严格依据摘要撰写）

---

## 1. 热点方向概览

| 方向 | 论文数量 | 关键技术/模型 | 主要应用/任务 |
|------|----------|--------------|---------------|
| **联邦学习 & 公平/平台** | 5 | FAA / FOCUS、UniFed、FOCUS、FSSDA、加权节点双层优化 | 异构数据公平训练、框架统一、跨域自监督 |
| **安全与隐私（对抗攻击 / 模型提取）** | 4 | Auto‑Attack、KGAttack、JAW / JAWA、模型提取实验 | 推荐系统黑盒攻击、预测不确定性审计、对抗训练模型泄露 |
| **图与子图搜索** | 2 | NSUBS（encoder‑decoder + look‑ahead loss） | 大图中小查询图匹配 |
| **序列建模 / 强化学习** | 3 | 序列化离线 RL、RL‑guided针刺、序列化动作评分 | 离线 RL 乐观偏差、前列腺活检、MOBA 玩家评分 |
| **生成模型 & 多模态** | 3 | ME‑GAN、PirouNet、GAN‑latent‑truncation | 多视角 ECG 合成、舞蹈创作、GAN 潜空间几何 |
| **高效注意力 / 多分辨率** | 2 | MRA‑Attention、ROAST‑Hashing | 长序列 Transformer、模型压缩 |
| **大模型缩放 & 架构比较** | 2 | Scaling‑Laws 对比 (Transformer·MLP‑Mixer·Performer…) | 评估不同归纳偏置的 scaling 行为 |
| **弱/半监督学习 & 标签噪声** | 3 | ProMix、半监督 CAN 检测、半监督图转导（预训练） | 噪声标签学习、车载网络异常检测、临床图预训练 |
| **科学机器学习 / PDE 求解** | 1 | Legendre‑Galerkin NN（无监督） | 奇异扰动 PDE（边界层） |
| **其他应用** | 6 | 多资产 CLRM、时间序列检索、交通事故堆叠、GreenDB、BigIssue、TDA‑持久同调 | 油藏管理、需求预测、道路安全、可持续消费、代码错误定位、环境遥感图像 |

下面对每个方向进行 **综合概述 → 代表性工作 → 细节亮点** 的层层展开。

---

## 2. 联邦学习（Federated Learning）——公平、平台化与跨域自监督

### 2.1 方向共性与趋势

- **公平性**：传统 FL 通过 **FedAvg** 等统一优化全局模型，忽视本地数据质量的异构性。2022 年出现首个把 **“贡献度”** 融入公平定义的工作 **FAA (Fairness via Agent‑Awareness)**，并据此设计聚类‑驱动的 **FOCUS** 训练框架，理论上证明在凸损失下更高的公平性且不牺牲整体精度。  
- **平台统一**：**UniFed** 面向工业落地，整合 11 大开源 FL 框架，提供 **20‑字段配置 schema**，并实现分布式执行、日志与数据分析。其对 15 种横跨水平/垂直场景的系统评测，为选择适配框架提供了可复现的基准。  
- **跨域自监督**：**FSSDA** 将 **半监督域自适应 (SSDA)** 与 **联邦学习** 结合，采用 **知识蒸馏** 进行并行源‑目标训练，关键的 “模仿参数” 控制跨域知识流量，使算法可扩展到 **多源** 情形。  
- **节点加权双层优化**：另一篇 **Bilevel‑FL** 通过外层验证集优化节点权重，内层执行加权 FedAvg，提出 **误差上界** 分析并说明在特定假设下优于本地训练或均匀加权的联邦方案。  

> **科普解释**：在联邦学习中，参与方（手机、车载设备等）贡献的训练数据往往质量差异大，传统做法把所有方等同对待会导致“好数据”被“拉低”。上述四篇工作分别从 **公平指标、统一平台、跨域知识**, 以及 **自动权重调节** 四个维度，提供了更“人性化”和“可操作”的联邦学习方案。

### 2.2 代表性论文细节

| 编号 | 题目 | 方法核心 | 理论/实验贡献 |
|------|------|----------|----------------|
| **[2]** | **FOCUS: Fairness via Agent‑Awareness for Federated Learning on Heterogeneous Data** | FAA 公平定义 → 基于 **agent clustering** 的训练算法 FOCUS | 证明在 **线性/一般凸** 损失下 **收敛+最优**；实验四套 FL 数据集显示 **公平度提升显著**（不牺牲准确率） |
| **[11]** | **UniFed: All‑In‑One Federated Learning Platform** | 配置‑驱动的 **schema**，统一调度 11 种 FL 框架 | 通过 178 节点实验评估 **功能、隐私、性能**，提供 **框架选型指南** |
| **[27]** | **Federated Semi‑Supervised Domain Adaptation via Knowledge Transfer** | **并行 source/target** 训练 + **知识蒸馏** + **imitation 参数** 调节 | 支持 **多源** 场景，实验验证 **SSDA** 在联邦环境下的 **有效性和效率** |
| **[31]** | **Federated Learning on Adaptively Weighted Nodes by Bilevel Optimization** | **双层优化**：内层加权 FedAvg，外层最小化验证误差 | 给出 **误差上界**，在理论上优于本地/均匀加权方案；实现 **通信高效** 的求解器 |

---

## 3. 机器学习安全与隐私 —— 对抗攻击、模型提取与不确定性审计

### 3.1 方向共性与新趋势

- **对抗训练的副作用**：已知对抗训练可提升模型在 **Adversarial examples** 下的鲁棒性，但 **[21]** 揭示其会 **放大模型提取攻击** 的成功率，且提取的模型仍保留 **对抗鲁棒性**。这提示“安全”与“隐私”往往是 **相互冲突的**，需要新的防护手段。  
- **黑盒推荐攻击**：**[10] KGAttack** 利用 **知识图谱**（公开属性）对推荐系统进行 **黑盒攻击**，通过 **层次化策略网络** 生成高质量假用户画像，实现在不访问模型参数的情况下的有效攻击。  
- **预测不确定性审计**：**[25] JAWS** 通过 **Jackknife+‑Weighted (JAW)** 与 **影响函数近似 (JAWA)**，在 **协变量漂移** 环境下提供 **分布自由的置信区间** 与 **错误概率估计 (JAW‑E / JAWA‑E)**，显著优于现有不确定性基线。  

> **科普解释**：对抗训练像给模型装上“防弹衣”，但这件防弹衣会让攻击者更容易复制模型的结构（模型提取），相当于让模型的 **“骨骼”** 更易被剥离。KGAttack 则利用公开的 **商品属性图** 作为“地图”，在黑盒环境中导航生成“假用户”。而 JAWS 在数据分布变化时仍能给出 **可靠的预测区间**，帮助业务在**数据漂移**时评估风险。

### 3.2 代表性论文细节

| 编号 | 题目 | 方法核心 | 实验/理论亮点 |
|------|------|----------|--------------|
| **[4]** | **One‑vs‑the‑Rest Loss to Focus on Important Samples in Adversarial Training** | 将 **SOVR**（交叉熵 → one‑vs‑rest）用于 **logit margin** 较小的关键样本 | 证明 **logit margin** 提升两倍；在 **Auto‑Attack** 下稳健性优于已有 **importance‑aware** 方法 |
| **[21]** | **Careful What You Wish For: on the Extraction of Adversarially Trained Models** | 将 **查询‑only** 的 **模型提取** 迁移至 **对抗训练模型**，比较 **准确率、协议查询量** | 发现对抗模型 **提取准确率提升 ≤1.2×**，且 **鲁棒性** 随之迁移 |
| **[10]** | **Knowledge‑enhanced Black‑box Attacks for Recommendations** | 将 **KG（属性图）** 融入 **层次化策略网络**，通过 **深度强化学习** 生成假用户 | 在真实推荐数据集上证实 **攻击成功率** 大幅提升，且不依赖目标模型内部信息 |
| **[25]** | **JAWS: Auditing Predictive Uncertainty Under Covariate Shift** | **JAW**（Jackknife+ 加 **数据依赖的似然比权重**） + **JAWA**（高阶 influence function 近似） | 在多种 **偏置数据集** 上实现 **更窄且覆盖率更好** 的置信区间；提供 **错误概率评估**（JAW‑E / JAWA‑E） |

---

## 4. 图学习与子图匹配 —— NSUBS 与无监督图预训练

| 编号 | 题目 | 方法概述 | 关键创新 |
|------|------|----------|----------|
| **[9]** | **Detecting Small Query Graphs in A Large Graph via Neural Subgraph Search** | **NSUBS**：① **Encoder‑Decoder** 网络在每一步搜索中动态计算查询‑目标匹配信息；② **Look‑ahead loss** 为策略网络提供更前瞻的奖励信号 | 在 6 大真实图上显著提升子图匹配效率和成功率 |
| **[22]** | **Unsupervised pre‑training of graph transformers on patient population graphs** | 基于 **masked language modeling (MLM)** 思想，对 **异构多模态临床图** 进行掩码预训练；模型为 **graph‑transformer** 结构 | 在 **TADPOLE、MIMIC‑III、Sepsis** 三个医学数据集上展示 **自监督 + 转移学习** 的效果提升 |

> **科普**：子图匹配类似在巨大的社交网络或化学分子中找出“小图案”。NSUBS 用强化学习的“向导”让搜索更快；而在医学中，**患者人口图** 通过 **掩码学习** 捕捉跨患者的共享结构，提升疾病预测等下游任务。

---

## 5. 序列建模与强化学习 —— 解决乐观偏差、医疗游戏评分、前列腺活检

| 编号 | 题目 | 关键任务 | 方法亮点 |
|------|------|----------|----------|
| **[7]** | **Addressing Optimism Bias in Sequence Modeling for Reinforcement Learning** | 将 **离线 RL** 视作 **序列建模**（状态‑动作统一序列），解决在 **对抗/随机环境** 中的 **乐观偏差** | 明确 **policy‑world‑model** 解耦，测试在 **自动驾驶模拟** 中表现优于原有序列化方法 |
| **[8]** | **Action2Score: An Embedding Approach To Score Player Action** | MOBA（例如《英雄联盟》）玩家个人贡献评分 | 使用 **GRU** 序列模型 + **自定义团队匹配 loss**，实现对单个玩家动作的量化评分，克服团队胜负掩盖个人表现的问题 |
| **[33]** | **Strategising template‑guided needle placement for MR‑targeted prostate biopsy** | 基于 **MR** 磁共振图像的前列腺活检路径规划 | 通过 **MDP** 把 **超声‑针头定位** 视为连续动作空间任务，RL‑learned 策略在 54 例患者上**命中率 93%**、**癌组织采样长度 11 mm**，并自适应病灶大小 |

> **科普**：离线 RL 把过去经验当成一本“小说”来学习，若不拆开“情节”和“角色”会产生**过度乐观**的预测。MOBA 评分模型则像给每一次游戏操作贴上 **“价值标签”**，帮助玩家自评。前列腺活检的 RL 策略像 **“智能医生助理”**，能够在手术前模拟并优化针头路径。

---

## 6. 生成模型与潜空间几何 —— GAN、VAE、音乐/舞蹈/心电

| 编号 | 题目 | 生成对象 | 主要技术 |
|------|------|----------|----------|
| **[17]** | **Unveiling the Latent Space Geometry of Push‑Forward Generative Models** | GAN / VAE 的 **latent space** | 通过 **几何测度** 给出 **维度 > 模式数** 的 **最优性充要条件**；提出 **simplicial truncation** 改进 GAN 采样 |
| **[23]** | **ME‑GAN: Learning Panoptic Electrocardio Representations for Multi‑view ECG Synthesis Conditioned on Heart Diseases** | 多视角 **ECG** 信号 | 引入 **mixup normalization** 将疾病信息精确注入波形；使用 **view discriminator** 纠正视角顺序；新评价指标 **rFID** |
| **[35]** | **PirouNet: Creating Dance through Artist‑Centric Deep Learning** | 舞蹈序列 | **半监督条件变分自编码器** + **舞者标注 web‑app**；仅需 **1%** 标注数据即可生成符合 **Laban Time Effort** 的新舞段 |
| **[21]**（补） | **Careful What You Wish For...**（模型提取） | 侧面涉及 **GAN** 生成的对抗示例 | 研究对抗训练模型的 **可复制性**，间接说明生成模型的 **安全风险** |

> **科普**：生成模型的“潜空间”类似 **艺术家的调色板**，若调色板结构不合理（比如缺少分离的颜色块），生成的图像就会跑偏。ME‑GAN 为 **心电图** 设计了 “多视角调色板”，而 PirouNet 则让 **舞蹈编导** 能在极少标注下让 AI 学会 **按情感风格** 生成动作。

---

## 7. 高效注意力、模型压缩与资源受限部署

| 编号 | 题目 | 目标 | 方法要点 |
|------|------|------|----------|
| **[5]** | **Multi Resolution Analysis (MRA) for Approximate Self‑Attention** | 在 **Transformer** 中实现 **高效自注意力** | 借鉴 **Wavelet** 多分辨率思想，结合 **硬件友好** 设计，实现对 **短/长序列** 都有优势的近似注意力 |
| **[24]** | **Efficient model compression with Random Operation Access Specific Tile (ROAST) hashing** | **参数压缩 + 缓存友好** | **ROAST** 将参数映射到 **随机 Tile**，利用 CPU/GPU **缓存层级**；提出 **全局共享** 超越 HashedNet；实现 **压缩 100‑1000×** 的 **BERT**，训练/推理加速 25‑50 倍 |
| **[28]** | **The trade‑offs of model size in large recommendation models** | **DLRM** 超大嵌入表压缩 | **参数共享方案 (PSS)** 在 **criteo‑tb** 上实现 **10000×** 压缩，仅需 **4.5×
