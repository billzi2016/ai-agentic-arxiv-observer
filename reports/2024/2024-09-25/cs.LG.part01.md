# 2024-09-25 · cs.LG · Part 1/1

> 论文数：69 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑09‑25 cs.LG 论文日度研究动态报告  
（共 69 篇论文，全部基于标题与摘要信息进行梳理，未加入任何推断或外部信息）

---

## 一、热点方向概览  

| 方向 | 近期关注点 | 代表性论文（编号） |
|------|------------|--------------------|
| **边缘智能与 QoE‑驱动的推理分割** | 将大模型拆分为本地‑边缘与服务器两段，实现低延迟、低资源占用；首次将 **QoE（用户感知体验）** 纳入资源分配优化。 | ① |
| **大模型高效推理（量化、低位累加、FlashAttention）** | 精度‑带宽‑功耗三维平衡；**HiFloat8、INT‑FlashAttention、AXE（Accumulator‑aware PTQ）** 等新数据格式与量化框架；通过 **KV‑Cache**、注意力层改进提升吞吐。 | ③、⑨、⑲、③9、④5 |
| **自监督与不规则时间序列** | 事件驱动的掩码预训练（EMIT）针对医疗不规则采样，提高稀疏数据下的特征捕获能力。 | ④ |
| **图神经网络的跨域迁移/适配** | **GraphLoRA** 通过结构感知 MMD 与低秩适配；**ETR** 零训练图删除；**GB‑RVFL** 与 **Discriminative Anchor** 提升多视图聚类与可解释性。 | ⑭、⑮、⑱8、③4 |
| **自动化结构搜索（NAS）与成本‑效率** | **AutoSTF** 解耦时空搜索空间、参数共享，实现 13× 加速；**Scalable Ensemble Diversification**（SED）在大规模 OOD 场景下实现多模型多样性，且不依赖 OOD 样本。 | ⑥、⑳25 |
| **强化学习理论与应用** | 离线/分布式 RL（无线资源管理、AoI 最小化、空间碎片清理）；**符号状态划分**、**Kalman‑Filter层**、**Fractional 多智能体 RL** 通过新数学工具提升收敛与鲁棒性。 | ⑲19、⑳30、⑭24、⑮28、⑧33 |
| **模型可解释性、影响力度量与安全** | **Formal Local Implication**、**Influence‑Function再探索**、**Most Influential Subset Selection**，以及 **Counterfactual Token Generation** 为 LLM 提供因果追踪能力。 | ⑰17、⑵9、⑶7、⑹41 |
| **理论与数学基础** | **数值逼近容量**（NSdim）、**超水平集学习率**、**等变映射分解**、**Transformer 非渐近收敛**、**残差流稳态区**等，为深度模型的可解释性与通用性提供新视角。 | ⑯16、⑲22、⑶5、⑶7、⑥46 |
| **隐私、伦理与公平** | **ABC​Fair**（可适配公平基准）、**DP‑Regularization**、**KIPPS**（知识注入的隐私合成数据）以及 **Differential‑Privacy‑aware Quantization**（AXE）在保护数据的同时保持性能。 | ⑳36、⑲48、⑱55、⑳45 |
| **科学计算与大规模模拟代理** | **嵌套 Fourier‑DeepONet**、**参数化 Kernel‑DMD**、**Implicit Runge‑Kutta PINN**、**风场多高度数据的隐式神经表示**等，显著降低高维 PDE/风场仿真的计算成本。 | ⑤、⑧​27、⑨​29、⑴​60 |

> **科普说明**  
- **QoE（Quality‑of‑Experience）**：用户感知到的服务质量，区别于传统的 **QoS（Quality‑of‑Service）** 指标。  
- **KV‑Cache**：Transformer 生成阶段缓存键值对，用于加速解码。  
- **Low‑Rank Adaptation (LoRA)**：在大模型上只学习少量低秩矩阵，从而实现参数高效微调。  
- **Kalman‑Filter层**：在神经网络内部实现闭式高斯滤波，直接对隐藏状态的不确定性建模。  

---

## 二、方向细分与代表性工作  

### 1. 边缘智能 & QoE‑感知分割推理  
**① A QoE‑Aware Split Inference Accelerating Algorithm for NOMA‑based Edge Intelligence**  
- **核心贡献**：提出 **ERA（Elastic Resource Allocation）**，在 **NOMA**（非正交多址）网络下同时优化 **推理延迟、资源消耗、用户 QoE**。  
- **方法特点**：以 **梯度下降 + 循环迭代 GD** 求解离散化参数；理论分析收敛性、复杂度、近似误差。  
- **实验**：相较于已有方法显著提升推理速度与用户体验。

### 2. 大模型推理加速与低位量化  
| 编号 | 主题 | 关键技术 |
|------|------|----------|
| **③** | 混合精度量化 & KV‑Cache 访问压缩 | **Precision‑Alignment**（加法运算要求同精度），实现 **25%** KV‑Cache 访问降低、**1.3×** 注意力加速。 |
| **⑨** | 新型 8‑bit 浮点格式 **HiFloat8** | 7/8/16 组合指数‑尾数，兼顾前向/反向传播，实验显示在 LLM 与传统网络上均保持或提升性能。 |
| **⑲** | **INT‑FlashAttention** | 第一次在 **FlashAttention** 中全 INT8 计算，速度提升 **72%**，量化误差降低 **82%**。 |
| **④5** | **Accumulator‑aware PTQ (AXE)** | 为 **Post‑Training Quantization** 增加 **多阶段累加器** 设计，保证溢出安全；对 **Llama‑3 8B** 16‑bit累加器保持 **98%** FP16 perplexity。 |
| **③9** | **HiFloat8**（详见 ②） | 细化说明略同上。 |

### 3. 不规则时间序列的自监督学习  
**④ EMIT – Event‑Based Masked Auto‑Encoding for Irregular Time Series**  
- **任务场景**：医疗 ICU（MIMIC‑III、PhysioNet）中测量间隔不均。  
- **创新**：基于 **变化率** 选取掩码点，保持时间不均特性；在 **潜空间** 重建。  
- **实验**：显著优于常规预测‑式预训练。

### 4. 图神经网络的跨图迁移、适配与安全  

| 编号 | 方向 | 关键创新 |
|------|------|----------|
| **⑭** | **GraphLoRA** | 结构感知 MMD 对齐特征分布，低秩适配层注入，参数仅调 **20%**，在 8 大数据集上超 14 基线。 |
| **⑮** | **Erase‑then‑Rectify (ETR)** | 两阶段 **训练‑免费** 图删除：① 掩码关键参数，② 梯度近似恢复性能；显著降低计算成本。 |
| **⑱8** | **Granular Ball RVFL (GB‑RVFL)** & **GE‑GB‑RVFL** | 用 **Granular Ball** 代替单点，提高鲁棒性与可扩展性；加入 **图嵌入** 维护拓扑结构。 |
| **⑭34** | **Discriminative Anchor Learning for Multi‑view Clustering** | 视图‑特定判别特征 + 共享锚点图，正交约束保证多视图一致性。 |
| **⑭62** | **InfoMGF** | 信息感知的多层图融合，通过 **SMMD** 与视图‑独特信息最大化，去噪后在无监督任务上超有监督基线。 |

### 5. 自动化结构搜索（NAS）与成本‑效率  

| 编号 | 任务 | 亮点 |
|------|------|------|
| **⑥** | **AutoSTF** – 自动化时空预测模型 | 将时空搜索空间 **解耦** 为时间/空间两部，采用 **参数共享 + 表示压缩**；实现 **13.48×** 速度提升且保持最优精度。 |
| **⑳25** | **Scalable Ensemble Diversification (SED)** | 动态识别 **硬样本** 让模型成员产生分歧；避免 O(N²) 计算；在 ImageNet 上提升 OOD 泛化与检测。 |

### 6. 强化学习（RL）理论·算法·真实系统  

| 编号 | 子方向 | 核心贡献 |
|------|--------|----------|
| **⑲19** | **离线+分布式 RL**（无线资源管理） | 使用 **离线数据 + 分布式返回分布**，在不与环境交互的前提下超越在线 RL 10% 以上。 |
| **⑳30** | **Fractional Multi‑Agent RL for AoI‑Minimal MEC** | 将 **AoI** 目标转化为 **分数目标**，采用 **分数强化学习** 与 **异步半‑牛顿** 求解，降低 AoI 最高 **50.6%**。 |
| **⑭24** | **Symbolic State Partitioning** | 通过 **符号执行** 自动抽取状态划分，提升稀疏奖励环境的学习效率。 |
| **⑮28** | **Kalman‑Filter Layer for DRL** | 将线性卡尔曼滤波层嵌入模型自由并行，实现 **不确定性显式建模**，在部分可观测任务上超越 RNN、Transformer。 |
| **⑨29** | **IRK‑PINNs**（隐式 Runge‑Kutta 物理感知网络） | 用高阶隐式 RK 形式学习相空间流，成功求解中心力场与周期电场下的粒子运动。 |
| **⑩33** | **RL‑Guided Multi‑Debris Rendezvous** | 基于 **masked PPO** 与 **Lambert 求解器**，在模拟空间碎片清除任务中比遗传/贪婪启发式快 **10–14%**。 |
| **⑮49** | **随机度量视角的连续时间 RL** | 引入 **随机测度** 描述连续时间探索控制；证明网格采样极限收敛，提供理论工具箱。 |
| **⑩69** | **拓扑视角的 RL** | 通过 **Banach 收敛定理** 将 Bellman 方程映射到 Banach 空间，解释 RL 收敛的深层数学结构。 |

### 7. 可解释性、影响力与安全  

| 编号 | 任务 | 关键方法 |
|------|------|----------|
| **⑰17** | **Formal Local Implication** | 形式化 **N2 ⇒ N1** 在整个输入区域的局部蕴含关系，适用于 **剪枝/量化/蒸馏** 网络的安全验证。 |
| **⑱9** | **Revisiting Inverse Hessian Vector Products** | 通过 **随机 sketching** 设定 LiSSA 超参数，使 iHVP 在大模型上可行；对比 **PBRF** 验证有效性。 |
| **⑦41** | **Counterfactual Token Generation** | 基于 **Gumbel‑Max 因果模型** 让 LLM 生成 **反事实** 文本，几乎无额外计算，帮助 **偏见检测**。 |
| **⑷67** | **Most Influential Subset Selection** | 分析 **集合影响力** 与传统单点影响函数的差异，提出 **自适应贪心** 在可解释性与计算成本间的折中。 |
| **⑰21** | **Interpreting DNN Receiver** | 通过 **信息量** 测度定位对 **SNR** 最敏感的网络单元，提供通信系统的可解释性。 |
| **⑱53** | **Neural Network Plasticity & Loss Sharpness** | 实验证明 **损失锐度正则化** 对 **持续学习** 中的塑性提升作用有限。 |

### 8. 理论与数学基础  

| 编号 | 主题 | 主要贡献 |
|------|------|----------|
| **⑯16** | **有界参数的近似容量** | 引入 **ε outer measure** 与 **Numerical Span Dimension (NSdim)**，量化 **参数受限网络** 的逼近上限。 |
| **⑲22** | **超水平集 & 指数衰减的学习率** | 建立 **Lyapunov** 稳定性框架，证明 **自适应学习率** 使 **损失超水平集** 连通且等连通。 |
| **⑴35** | **等变映射的分解** | 证明 **G‑equivariant** 映射等价
