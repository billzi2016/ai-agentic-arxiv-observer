# 2025-10-29 · cs.LG · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑29 cs.LG 研究动态报告**   
（共 92 篇论文，全文基于摘要，仅作客观归纳和解读）

---

## 一、热点方向概览  

| 方向 | 代表性论文（摘要关键词） | 主要创新点 | 近期趋势 |
|------|--------------------------|------------|----------|
| **1. 优化器与训练加速** | ① DWMGrad（动态加权动量） ② BSFA（Bulk‑Space‑Filtration‑Accelerator） ③ 两相凸/非凸训练 ④ Lipschitz‑aware Linearity Grafting ⑤ Gradient‑Weight Alignment (GWA) ⑥ Feedback‑Alignment on Low‑Rank Manifolds | • 动态更新动量、学习率（DWMGrad）<br>• 利用 Hessian 主/余子空间的不同学习效能（BSFA）<br>• 自动检测 loss 转入凸区域并切换 Adam ↔ CG（两相算法）<br>• 通过在激活函数中植入线性段降低验证松弛误差（Linearity Grafting）<br>• 直接利用梯度‑权重对齐度作训练‑时泛化度量（GWA）<br>• 将反馈对齐约束到 SVD 低秩子空间，保持局部学习（FA‑Low‑Rank） | • **几何感知**的优化器正逐步取代纯经验的 Adam/SGD；<br>• **子空间分解**（主/余空间、低秩 SVD）成为加速大模型预训练的常规手段；<br>• **训练‑时指标**（如 GWA）用于无验证集的早停和样本重要性评估。 |
| **2. 可解释性、鲁棒性与公平性** | ④ FairMIB（多视图信息瓶颈） ⑪ Lipschitz‑aware Linearity Grafting ⑮ FaCT（Faithful Concept Traces） ⑬ InvGNN‑WM（拓扑不变水印） ⑭ SmoothGuard（噪声‑聚类防御） | • 将 **特征 / 结构 / 扩散** 三视图解耦，并用对比学习最大化跨视图互信息（FairMIB）<br>• 通过紧化 $l_\infty$ 局部 Lipschitz 常数提升认证鲁棒性（Linearity Grafting）<br>• 通过 **全局共享概念** 且可追溯的概念层，提升概念解释的忠实度（FaCT）<br>• 将 **图的代数连通度** 作为隐蔽水印信号，兼具零/黑盒验证（InvGNN‑WM）<br>• 将 **随机噪声 + 聚类** 结合，用多数投票过滤对抗样本（SmoothGuard） | • **多视图信息瓶颈** 与 **信息论正则化** 成为公平学习的核心工具；<br>• 通过 **结构化激活函数**（线性 graft）与 **概念一致性度量**（C²‑Score）提升模型解释与认证的可验证性；<br>• **黑盒水印** 与 **噪声聚类防御** 为模型产权和安全提供轻量化解决方案。 |
| **3. 大模型、黑盒梯度与混合优化** | ② BOND（Bounded Numerical Differentiation） ②⁶ SemanticOpt（语义黑盒优化） ６⁰ PRESTO（指令优化） ６⁶ Hybrid Quantum‑Classical RNN | • 通过 **有限扰动界** 估计不可微模块的梯度并在端到端训练中使用（BOND）<br>• 将 **LLM** 与 **Bayesian Optimizer** 结合，利用自然语言的语义信息指导实验设计（SemanticOpt）<br>• 利用 **软映像（pre‑image）结构** 共享评价分数，提高黑盒指令搜索效率（PRESTO）<br>• 将 **可参数化量子电路** 作为递归隐藏状态，保持可微性并提供指数容量（Hybrid QRNN） | • **黑盒函数梯度化**（BOND）正成为非微分模块（模拟器、硬件）集成的关键；<br>• **大模型 + 语义信息**（SemanticOpt）开启了“语言驱动的实验设计”新范式；<br>• **量子‑经典混合递归** 为高维、长序列任务提供新的记忆机制。 |
| **4. 持续学习与自适应推荐** | ③ PESO（Proximally‑regularized LoRA） ⑨ BRIDGE（序列‑图端到端） ④⁴ Continual Low‑Rank Adapters for LLM‑based Recommender | • 在 LoRA 子空间加入 **近端正则化**，让适配器随时间平滑演化，兼顾“记忆”与“更新”（PESO）<br>• **TOKENXATTN** 实现序列事件与邻居序列的细粒度交互，实现 **序列‑图联合学习**（BRIDGE）<br>• 低秩适配器持续更新，针对 **推荐系统** 的用户/物品漂移提供轻量化解决方案（Continual LoRA） | • **子空间正则化** 成为 LLM 持续学习的核心思路；<br>• **跨模态交叉注意**（TOKENXATTN）让序列+图任务统一建模，预计将在金融、医疗等多实体关系场景迅速落地。 |
| **5. 物理感知与算子学习** | ⑥ Neural Differential Manifold（几何网络结构） ⑳ 层次物理嵌入学习 ②⁸ Learning Low‑Rank Neural Representations of Hyperbolic Waves ⑤⁹ Operator‑Transformer MoE‑POT ②⁹ MNO / MONet（多算子学习） | • 将 **流形几何**（Riemannian 度量）内嵌到网络层，实现 **自然梯度** 与 **曲率正则化**（NDM）<br>• **层次化 PDE 学习**：先学习符号组件再学习组合，天然支持 **符号回归**（层次物理嵌入）<br>• 将 **低秩张量** 结构绑定到 **超曲面波动**，直接在数据中学习波动的模式（LRNR）<br>• **MoE‑POT** 通过路由器在稀疏专家之间划分 PDE 类型，实现 **大规模预训练** 同时控制推理成本<br>• **MNO / MONet** 为 **多算子集合** 提供统一的 **普适逼近** 理论 | • **几何/信息瓶颈驱动的网络** 正在取代单纯的经验正则化；<br>• **层次式物理嵌入** 与 **算子多任务学习** 为模拟大尺度科学系统（流体、结构、天体）提供了可解释且高效的工具。 |
| **6. 因果推断、强化学习与策略优化** | ⑩ 因果效应估计与 DA  ⑴⁶ GRPO‑SG（Sharpness‑guided GRPO） ⑬ π_RL（Flow‑based VLA RL） ⑭ Infrequent Exploration (INFEX) | • 将 **数据增强** 当作 **对处理机制的干预**，实现类似工具变量的偏差校正（DA‑因果）<br>• 在 **RL‑with‑verification** 场景中加入 **sharpness 正则化**，通过抑制梯度爆炸提升策略的泛化（GRPO‑SG）<br>• 将 **flow‑matching** 过程建模为 MDP，以 **噪声‑SDE** 或 **离散‑MDP** 形式实现大规模 VLA 的 RL 微调（π_RL）<br>• **INFEX** 在保证探索次数极少的情况下仍能获得接近最优的 regret，适用于安全关键或成本高昂的场景 | • **因果‑导向的 DA** 开始与传统工具变量融合，形成 **IV‑like 回归**；<br>• **阈值/Sharpness** 成为 RL 训练中提高政策稳健性的常用手段；<br>• **稀疏探索**（INFEX）提供了理论可解释的“低频探索”方案，可能成为工业 RL 的默认配置。 |
| **7. 生成模型、流体与逆向建模** | ⑦ Neural Stochastic Flows ⑱ CDFlow（Circulant‑Diagonal Flow） ⑲ ScaleDiff（高分辨率扩散） ⑭⁰ Reversible Normalization (IBNorm) | • 直接学习 **条件正规化流** 逼近 SDE 转移概率，无需数值求解器（NSF）<br>• 用 **Circulant × Diagonal** 分解实现 **可逆线性层**，显著降低 Jacobian 计算与求逆复杂度（CDFlow）<br>• **NPA + LFM + Structure Guidance** 让 **预训练扩散模型** 在不再训练的前提下实现 **高分辨率** 高质量图像输出（ScaleDiff）<br>• **IBNorm** 将 **信息瓶颈** 原则注入标准归一化层，提升嵌入的任务信息密度 | • **流体‑式生成模型** 越来越注重 **结构化可逆层** 与 **采样自由**（NSF、CDFlow），在金融、物理模拟等高频采样场景有直接收益；<br>• **信息瓶颈归一化** 与 **几何正则化** 成为提升大型语言/视觉模型性能的低成本插件。 |
| **8. 典型应用与工具** | ⑪ OPS（Wildfire 线路切换） ⑫ CPU‑调度协同优化 ⑮ Selective Learning for TSF ⑮⁰ Burnout 预测 ⑱⁰ MLPrE（Spark‑DA） ⑲⁰ Geospatial FM 在健康预测 ⑳⁰ Active Learning on Graphs ②¹⁰ Parameter Averaging for KG link prediction | • **ML‑guided MILP** 在 **OPS** 中实现分钟级求解，展示 **学习‑启发式** 在电网安全的潜力<br>• **CPU‑调度 + 联邦学习** 通过时变网络权重实现 **全局收敛** 与 **log‑量化** 抗噪<br>• **Selective Learning** 采用 **不确定性/异常掩码** 只优化可信时间步，显著降低时间序列模型过拟合<br>• **Burnout** 通过 SVM + Streamlit 交互式 UI 展示 **机器学习在企业心理健康监测** 的可落地性<br>• **MLPrE** 与 **GeoFMs** 分别为 **大规模数据预处理** 与 **跨域空间嵌入** 提供了 **开源、可扩展** 的工业化工具<br>• **Active Learning on Graphs** 使用 **Balanced Forman Curvature** 引导标签采样，提升低标注率下的图分类效率 | • **端到端工业化**（OPS、CPU‑调度、MLPrE）正在向 **可解释 + 实时** 方向演进；<br>• **时序选择学习** 与 **主动学习** 结合图结构信息，将在金融、医疗等高风险预测场景获得更大落地价值。 |

---

## 二、代表性工作深度解读  

### 1. 动态加权动量优化器 – **DWMGrad**（论文 [1]）  
- **核心思路**：在传统动量/学习率基础上，引入 **历史数据驱动的动态加权机制**。优化器会根据过去的梯度统计自动调节动量衰减系数和学习率大小，实现对 **非凸、噪声、学习环境变化** 的自适应。  
- **实验亮点**：在多种深度网络（CNN、Transformer）和数据集（图像、语言）上均表现出 **收敛更快、最终精度更高**，尤其在学习率难以手工调节的情况下表现突出。  
- **意义**：为 **自适应学习率** 研究提供了更细粒度的动态机制，预示着未来的优化器将更多融合 **历史统计模型**（如贝叶斯后验）来实现“自我调节”。  

### 2. Bulk‑Space‑Filtration‑Accelerator – **BSFA**（论文 [16]）  
- **现象洞察**：梯度在 **Hessian 的主特征方向（Dom‑space）** 上幅度大，却对 loss 下降贡献小；而 **余空间（Bulk‑space）** 虽然幅度小，却是主要的学习推动力。  
- **技术实现**：利用 **PCA** 对历史梯度进行子空间分解，分别对 Dom‑space 进行 **抑制**（提升数值稳定性）并对 Bulk‑space 进行 **放大**（加速收敛），并且 **块级** 估计保证在大模型上仍保持 **O(1)** 的额外计算。  
- **实验结果**：在 **LLaMA‑72M** 与 **LLaMA‑134M** 预训练上实现约 **2×** 的加速，且不损失最终困惑度。  

### 3. 公平图表示学习 – **FairMIB**（论文 [4]）  
- **多视图分解**：将图分解为 **特征视图、结构视图、扩散视图**，分别捕捉节点属性、拓扑结构以及信息传播过程。  
- **信息瓶颈**：在每个视图上加入 **条件信息瓶颈**，最小化与 **敏感属性** 的互信息，同时通过 **跨视图对比学习** 保持任务效用。  
- **IPW 邻接校正**：在扩散视图中使用 **逆概率加权（IPW）** 修正偏置传播，使得消息传递过程不放大不公平信号。  
- **效果**：在 5 个真实图数据集上实现 **公平性指标（DP、EO）和效用指标（Acc、F1）双提升**，刷新了该领域的 SOTA。  

### 4. 黑盒梯度估计 – **BOND**（论文 [2]）  
- **Bounded Numerical Differentiation**：在黑盒函数的输入空间上施加 **自适应扰动界**，确保 **梯度符号** 的正确估计，而不需要函数的显式导数。  
- **实现优势**：仅依赖 **黑盒调用**（不需要内部梯度信息），并通过 **渐进收敛的扰动界** 达到比传统数值差分更好的 **方差‑偏差折衷**。  
- **实验情景**：将 **冻结网络**
