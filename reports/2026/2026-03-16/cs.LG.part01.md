# 2026-03-16 · cs.LG · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑16  cs.LG  当日研究动态报告**  
（共 123 篇论文，全文按照主题归类、代表性工作、创新方法、值得关注的趋势展开阐述。所有专有名词、模型、数据集、方法名称均保留原文英文写法，确保信息完整、可溯源。）

---

## Ⅰ. 当日热点方向概览  

| 序号 | 主题 | 关键关键词 |
|------|------|------------|
| 1 | **可解释性、可靠性与安全** | 计划验证（GNNVerifier、Graph‑Based Verifier）、因果追踪（AgentTrace）、误差分解（Decomposing Probabilistic Scores）、公平性评估（FairMed‑XGB、CrossADR）、模型忘记（MUNKEY）、解释主动扰动（EAGLE） |
| 2 | **大模型资源高效化** | 检索增强预测（Cross‑RAG、Zero‑Shot RAG）、动态采样/规划（Chain‑of‑Trajectories、CAMD、Mamba‑3、LOOM‑CFM、FlashSampling）、自适应推理（Directional Routing in Transformers） |
| 3 | **联邦学习、去中心化与异构协同** | HO‑SFL、DeFRiS、SFedHIFI、Joint Routing & Model Pruning、Byzantine‑Robust DP (Byz‑DM21) |
| 4 | **科学机器学习 & 物理驱动** | 蛋白质序列生成（Stochastic Attention）、GARCH‑FIS、PiGRAND、Physics‑Driven GAN for Full‑Waveform Inversion、OMNIFLOW、PiGRAND、PiGRAND、Physics‑Informed fine‑tuning (PFN) |
| 5 | **多模态医学/健康 AI** | ICU 早期恶化预测（Multimodal Deep Learning）、LaPro‑DTA、FairMed‑XGB、IgPose（抗体‑抗原结合）、Vib2ECG、BiTro（转录组‑病理图像） |
| 6 | **图神经网络理论 & 表达限制** | Lost in Aggregation（MP‑GNN 表达极限）、LLM as Graph Kernel（RAMP）、GNNVerifier、Directional Routing in Transformers |
| 7 | **强化学习安全、样本高效与元学习** | Safe Flow Q‑Learning、ADV‑0、Counteractive RL、Stackelberg PPO、Sample‑Efficient Hypergradient for Bi‑Level RL |
| 8 | **数据压缩、蒸馏与元学习** | Dataset Distillation (理论分析)、TabKD（表格蒸馏）、CASHomon Sets（Rashomon 集合跨模型类）、POLCA（LLM 生成式优化） |
| 9 | **基础模型与统一系统** | FuXiWeather2（端到端气象同化），ApolloPFN（零‑Shot 预测），Mamba‑3（SSM‑驱动序列模型），MobileLLM‑Flash（移动端 LLM），OMNIFLOW（多模态科学推理） |
| 10| **理论与数学分析** | 决策边界体积（Decision Boundary Volume），Local Urysohn Width，Deep Learning 与 Flow Approximation，Groking 的方差限制，Minimum‑Action Learning（符号物理定律） |

---

##Ⅱ. 代表性工作详解  

### 1. 贝叶斯分段模型 – **BayesBreak**  
- **核心贡献**：提供 **BayesBreak**，一个模块化离线 Bayesian segmentation 框架，**把局部块打分**（块的边际似然与矩）与 **全局动态规划** 完全解耦。  
- **技术要点**：  
  - 对指数族加权似然提供闭式块证据（利用累计充分统计量），支持 **精准的求和‑乘** 推断得到 segment 数、边界后验和 Bayes 回归曲线。  
  - 引入 **设计感知的分区先验**（适用于不规则观测、跨序列共享边界、潜在模板混合），并通过 **EM** 实现潜在模板的学习。  
  - 对非共轭 GLM 块，可嵌入 Laplace、变分推断、EP、数值积分等确定性局部近似。  
- **实验**：合成恢复、校准实验、2 × 10⁶ 规模实证；真实案例包括 **岩心测井、Array‑CGH 拷贝数、股票波动率、CpG‑甲基化**。  
- **影响**：在 **不均匀采样、跨序列** 场景下实现 **精确且可扩展的分段**，填补了传统 Bayesian Change‑Point 只能处理单序列或均匀设计的空白。

---

### 2. 多智能体系统故障定位 – **AgentTrace**  
- **核心贡献**：提出 **AgentTrace**，一种 **轻量级因果图追踪** 框架，针对部署在真实环境的多智能体工作流进行 **事后根因分析**。  
- **方法**：  
  - 从执行日志中 **重建因果图**（无需 LLM 推理），逆向追溯错误表现，利用 **结构信号**（节点度、拓扑深度）与 **位置特征**（时间戳）对候选根因进行排序。  
- **实验**：构造 50+ 多智能体失效基准，涵盖客服、DevOps 等常见部署模式；在 **亚秒级延迟** 内实现 **高准确根因定位**，显著优于启发式与 LLM‑基准。  
- **意义**：为 **Agentic AI** 的可靠性、可审计性提供了 **无需大模型、可直接离线运行** 的实用工具。

---

### 3. 生成式扩散模型的图‑规划 – **Chain‑of‑Trajectories (CoTj)**  
- **核心贡献**：提出 **CoTj**，一种 **train‑free**（无需额外训练）框架，把扩散采样重新表述为 **有向无环图 (DAG) 上的路径规划**。  
- **关键概念**：  
  - **Diffusion DNA**：低维签名量化每一步的去噪难度，作为高维噪声空间的代理。  
  - **Predict‑Plan‑Execute**：在 DAG 中使用 **图搜索** 动态分配计算资源，只在 **难度最高的阶段** 投入更多步数。  
- **实验**：在 Stable‑Diffusion、Latent Diffusion 等多种模型上验证，CoTj 能 **自动发现上下文相关采样轨迹**，提升生成质量、降低冗余计算。  
- **价值**：打开了 **资源感知、规划导向的扩散采样** 研究新方向，对后续 **自适应采样** 与 **高效推理** 有借鉴意义。

---

### 4. 检索增强的时间序列零‑Shot预测 – **Cross‑RAG**  
- **核心贡献**：针对 **Time‑Series Foundation Models (TSFMs)** 零‑Shot 预测的 **通用化不足**，提出 **Cross‑RAG**，在检索‑增强框架中 **显式建模 query‑retrieval 交叉注意力**。  
- **技术细节**：  
  - 使用 **query‑retrieval cross‑attention** 估计查询对每条检索样本的相关性，随后 **加权融合** 查询自身信息与检索样本信息。  
  - 动态决定检索样本数量，避免固定检索导致的 **噪声注入**。  
- **实验**：在 Chronos、Sundial、TimeMoE 等多个 TSFM 之上对比多种 RAG 方法，Cross‑RAG 在 **所有基准上均实现显著的误差降低**。  
- **意义**：展示了 **检索‑增强 + 交叉注意** 在时间序列预测上的通用价值，为未来 **Foundation Model + Retrieval** 的协同提供了参考。

---

### 5. 小样本蛋白质序列生成 – **Stochastic Attention (SA)**  
- **问题**：传统深度生成模型在 **<100** 条对齐序列的家族上容易 **过拟合/崩溃**。  
- **方案**：将 **Hopfield 能量** 看作 **Boltzmann 分布**，通过 **Langevin 动力学** 在对齐上采样，**注意力得分即能量梯度**，不需任何预训练或 GPU。  
- **性能**：在 8 个 Pfam 家族上，生成序列保持 **51‑66%** 与自然序列的氨基酸相似度，同时在 **ESMFold、AlphaFold2** 结构评估中表现更优；相较于 **Profile HMM、EvoDiff、MSA‑Transformer**，计算仅需 **几秒、CPU** 完成。  
- **创新点**：**训练‑自由**、**线性复杂度**、**温度自动预测**（基于 PCA 维度），为 **稀缺家族的蛋白质工程** 提供了极具实用价值的工具。

---

### 6. 多模态 ICU 病人恶化早期预测  
- **模型**：**双向 LSTM**（结构化时序） + **ClinicalBERT**（临床笔记） → **跨模态注意力融合**。  
- **数据**：MIMIC‑IV，74 822 例 ICU 住
