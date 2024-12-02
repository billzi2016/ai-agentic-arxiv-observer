# 2024-11-28 · cs.LG · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑11‑28  cs.LG  当日研究动态报告（共 45 篇）**  

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文 |
|------|------|----------|
| 1 | **联邦学习 × 图神经网络（FGL / FCGL）** | 3、5、7、18、26、39、13（隐私‑MIR/LLP） |
| 2 | **模型鲁棒性‑硬件容错** | 10、12、11（Pilot‑Contamination‑aware Transformer 作为通信系统容错的示例） |
| 3 | **大模型系统化加速 & 低代码 / 多模态推理** | 1、6、8、20、27、28、32、18（LLM‑FedAMoLE） |
| 4 | **可解释性与可解释模型评价** | 4、21、42、43 |
| 5 | **时序 / 预测模型的可靠性与不确定性** | 14、22、23、24、29、34、38、30 |
| 6 | **科学计算与专用领域深度学习** | 9、15、16、25、33、36、40、41、35 |
| 7 | **新数据集 / 基准** | 2（IMO‑Steps）、8（ICLERB）、13（Optimal‑Bagging） |
| 8 | **方法论趋势** | 31（Scale‑aware GNN）、28（Diffusion‑Model Generalization）、32（VQ‑MoE） |

下面对每个方向进行**详细展开**，并对**每篇论文的核心贡献、方法特点、实验场景**做完整梳理。报告面向 **非专业读者**，故在技术细节后附有简明科普解释。

---

## 二、热点方向一 ― **联邦学习 × 图神经网络（FGL / FCGL）**

### 1）背景科普  
联邦学习（Federated Learning, FL）让多个拥有私有数据的设备在不共享原始数据的前提下共同训练模型。图神经网络（Graph Neural Network, GNN）擅长从“节点‑边”结构数据中学习表征。将两者结合，能够在 **分布式隐私约束** 下对 **图结构数据**（如社交网络、物联网拓扑、知识图谱）进行协同建模，但面临 **非 IID 数据、噪声标签、客户端异构** 等挑战。

### 2）代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 |
|------|----------|----------|-----------|
| **[3] Swarm‑Intelligence‑Driven Client Selection for FL in Cybersecurity** | 首次系统评估 9 种**群体智能（Swarm Intelligence, SI）** 优化算法在 **FL 客户端选择** 中的表现，聚焦 **网络安全**（入侵检测）场景。 | 对比 **Grey Wolf Optimization (GWO)、Particle Swarm Optimization (PSO)、Cuckoo Search、Bat、Bee Colony、Ant Colony、Fish Swarm、Glow Worm、Intelligent Water Droplet** 四种客户端参与模式（固定/动态/非 IID/对抗噪声）。 | 实验表明 **GWO** 在所有配置下取得最高 **Accuracy / Recall / F1**，证明 SI 能显著提升鲁棒性。 |
| **[5] FedRGL: Robust Federated Graph Learning for Label Noise** | 针对 **联邦图学习** 中的 **标签噪声**，提出 **双视角一致性噪声节点过滤** 与 **图对比学习** 两大机制。 | - **全局模型 + 子图结构** 双重阈值实现噪声节点筛除；<br>- **图对比学习** 为编码器提供噪声鲁棒性并生成高置信度伪标签；<br>- **预测熵度量** 用于自适应全局模型聚合。 | 在多个真实图数据集（含不同噪声率、噪声类型、客户端数量）上 **超越 12** 种基线。 |
| **[7] Federated Continual Graph Learning (FCGL)** | 将 **连续学习（Continual Learning, CL）** 与 **联邦学习** 结合，解决 **演化图数据** 的遗忘与冲突问题。 | - 引入 **POWER** 框架：<br>  1. **经验节点（Experience Nodes）** 通过 **最大局部‑全局覆盖** 保存，缓解 **Local Graph Forgetting (LGF)**；<br>  2. **伪原型重建 + 轨迹感知知识转移** 解决 **Global Expertise Conflict (GEC)**；<br>- 在服务器端引入 **pseudo‑prototype reconstruction**。 | 在多个演化图基准（包括社交、交通、化学）上，POWER **显著优于** 传统 CGL 的联邦改造与视觉中心的联邦连续学习方法。 |
| **[18] Personalized Federated Fine‑Tuning for LLMs via Data‑Driven Heterogeneous Model Architectures** | 针对 **大语言模型（LLM）** 跨机构微调的隐私需求，提出 **FedAMoLE**：支持 **客户端模型结构异构**（不同 LoRA 结构） 的联邦微调框架。 | - **异构 LoRA 专家模块** 通过 **混合低秩适配（Mixture of LoRA）** 实现模型聚合；<br>- **逆向选择（reverse‑selection）** 根据客户端数据分布决定使用哪类 LoRA 专家；<br>- 轻量化、内存/通信开销可控。 | 在 7 种跨域微调场景（医院、金融等）中，FedAMoLE **提升 5.97%** 的下游任务表现，且保持 **训练/通信成本** 在可接受范围。 |
| **[26] Controlling Participation in Federated Learning with Feedback** | 将 **控制理论（Integral Feedback）** 引入 **ADMM‑based FL**，实现 **每个客户端的参与率动态调节**。 | - 将客户端参与视为 **离散时间动态系统**；<br>- 通过 **积分反馈控制器** 把客户端的优化残差映射到参与概率；<br>- **全局收敛性** 证明基于最新 ADMM 收敛理论。 | 在图像分类任务上，FedBack **通信/计算开销降低 ≈ 50%**，同时保持或提升模型精度。 |
| **[39] Streamlined Federated Unlearning (SFU)** | 解决 **“被遗忘权”** 在联邦环境中的高效实现，提出 **多教师系统** 使模型在去除特定数据后 **不降性能**。 | - **多教师（Multi‑Teacher）** 通过多模型引导“忘记”过程；<br>- **计算/存储开销低**（仅需少量额外模型）；<br>- **通用性强**，适用于图像、文本等任务。 | 实验显示 **时间/通信效率显著优于** 重新训练的基准，在对抗 **后门攻击** 时亦能成功消除恶意影响。 |
| **[13] Aggregating Data for Optimal and Private Learning** | 从 **隐私视角** 研究 **Multiple Instance Regression (MIR)** 与 **Learning from Label Proportions (LLP)** 中的 **最优分袋（bagging）** 方案。 | - 给出 **理论最优分袋**（近似为 **k‑means** / **标签聚类**）的 **效用上界**；<br>- 提供 **差分隐私** 机制，使分袋过程满足 **label‑DP**；<br>- 扩展至 **广义线性模型（GLM）**。 | 在合成与真实数据上验证，**聚类‑式分袋** 能提升线性回归、GLM 的下游性能，并在隐私约束下仍保持可接受的效用损失。 |

### 3）共性与趋势  

| 共性 | 说明 |
|------|------|
| **噪声/非 IID 处理** | 通过 **噪声过滤（FedRGL）**、**SI 客户端选择（[3]）**、**控制参与（[26]）** 等手段，使模型在异构、受噪声干扰的分布上仍保持鲁棒。 |
| **知识保留与冲突缓解** | **POWER**（[7]）引入经验节点、伪原型，以对抗 **局部遗忘** 与 **全局冲突**；**FedAMoLE** 通过 **异构 LoRA** 让不同客户端保留专属能力。 |
| **隐私与合规** | **SFU** 提供 **高效忘记**；**[13]** 则把 **差分隐私** 与 **最优分袋** 结合，强调 **数据聚合** 同时保护隐私。 |
| **系统化评估** | 多篇工作在 **真实大规模图数据集**（如社交网络、交通图）上做 **端到端实验**，展示方法的 **可扩展性** 与 **实际部署价值**。 |

---

## 三、热点方向二 ― **模型鲁棒性 & 硬件容错**

### 1）背景科普  
深度网络在 **边缘设备**（IoT、自动驾驶、卫星）上运行时，会遭遇 **位翻转（bit‑flip）**、**电压漂移**、**温度波动** 等硬件故障。若不加防护，这些错误会导致 **模型输出失真**、甚至 **系统失效**。研究目标是 **在不显著牺牲精度的前提**，提升模型对突发错误的容忍度。

### 2）代表性工作  

| 论文 | 核心贡献 | 方法要点 | 实验概况 |
|------|----------|----------|----------|
| **[10] Harden Deep Neural Networks Against Fault Injections Through Weight Scaling** | 提出 **权重尺度（Weight Scaling）** 预处理：在写入易受故障的存储介质前，将权重乘以常数；推断时再除回
