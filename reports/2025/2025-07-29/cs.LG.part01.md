# 2025-07-29 · cs.LG · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑29 cs.LG   当日研究动态报告**  
（共 48 篇论文，全文依据摘要撰写，未作任何虚构或推断）

---

## 一、整体概览与热点划分

| 方向 | 代表性论文（编号） | 关键技术/模型 | 主要任务或应用 |
|------|-------------------|--------------|----------------|
| 长序列 / 状态空间模型硬件加速 | 1、5 | **EpochCore**（基于 systolic array 的 SSM 加速器）、**ReasonCache**（KV‑cache 共享） | 提升 State‑Space Model 与 Large Reasoning Model 的推理吞吐、降低能耗 |
| 神经算子 / PDE 近似 | 6、23、32、41、43 | **PVD‑ONet / PVD‑Net**、**Effective‑Field‑Theory 分析的 FNO**、**Weight‑Parameterization**、**Scaling‑Law‑驱动的数据源估计**、**Weighted Conditional Flow Matching (W‑CFM)** | 求解奇异扰动边界层、解析 FNO 稳定性、连续时间网络权重建模、优化 BO 数据源、提升连续流模型采样效率 |
| 图结构与几何深度学习 | 4、13、14、21、26 | **GraphTorque**、**Hyperbolic Genome Embeddings**、**DGP（Dual‑Granularity Prompting）**、**RF‑CRATE**、**DynamicMPNN** | 图重连、基因组序列嵌入、图增强 LLM 欺诈检测、RF 复合值解释、跨构象蛋白设计 |
| 强化学习与决策优化 | 2、7、28、31、33 | **MOCHA（Multi‑Objective weighted‑Chebyshev Actor‑Critic）**、**RAGDP**、**RL‑trained 广告文本（AdLlama）**、**Structure‑Informed DRL**、**Foundation‑Model Ensemble** | 多目标 RL、扩散策略加速、广告点击率提升、库存管理、需求预测 |
| 连续学习 / 资源受限学习 | 8、27、36 | **Capacity‑Constrained LQG**、**SLA‑Centric 算法选型框架**、**SourceSplice** | 受限容量的线性‑二次‑高斯学习、云端算法/硬件匹配、数据源子集选择 |
| 联邦学习与分布式适应 | 9、41 | **Latte（协作式 Test‑Time Adaptation）**、**Scaling‑Law‑based 数据源效用估计** | 多客户端视觉‑语言自适应、面向特定领域的微调资源分配 |
| 基准完整性、评估方法学 | 3、10、24、37、46、47 | **LIT‑PCBA 漏洞审计**、**LLM‑Agent 评估 Survey**、**ODE 发现框架**、**Wasserstein 数据集相似度**、**NeuCoReClass AD**、**PALACE** | 虚拟筛选数据泄漏、LLM‑Agent 评估体系、噪声 ODE 逆求、时序数据相似度、异常检测多任务、隐藏 token 计费审计 |
| 不确定性与概率一致性 | 15、22、33、40、44 | **Probabilistic Consistency**、**Bayesian NN surrogate for CCS BO**、**Dual‑Strategy Ensembling**、**TRIBE**、**NeuroAR** | 分类概率自洽、碳捕获 BO、需求预报集成、全脑 fMRI 编码、脑老化生成 |
| 其他创新方法 | 11、12、16、17、18、19、20、25、30、34、35、38、39、42、48 | **层次 SDE 潜在流形学习**、**Categorical Distribution 事件预测**、**PREIG**、**Neural‑extended 对应状态**、**ZS‑PAG（零‑shot 机器删除）**、**evoxels**、**TempRe**、**CVD 预测分析**、**矿物特征蜂蜜分类**、**Curriculum via Parameter Continuation**、**S3/S4 激活函数**、**CTG‑Insight**、**SHAP‑驱动负荷预测**、**Agent‑centric Empowerment**、**OpenFPL** | 多种应用驱动的模型与工具 |

从整体上看，**（1）长序列模型与大模型推理效率**、**（2）神经算子与 PDE 近似的理论化**、**（3）图/几何深度学习的结构化创新**、**（4）强化学习在实际业务中的端到端落地** 以及 **（5）评估/基准安全性与可解释性** 成为本日最突出的研究热点。

---

## 二、硬件与系统层面的突破——加速长序列与大模型推理

### 1. 论文 [1]  *Systolic Array‑based Accelerator for Structured State‑Space Models*

- **核心贡献**：提出 **EpochCore**，一种基于 **systolic array (SA)** 的专用加速器，专为 **State‑Space Models (SSM)** 设计。  
- **技术细节**：在 SA 中加入 **LIMA‑PE**（可执行传统 MAC 与 SSM 专用积分运算的通用算子），并配套 **ProDF** 数据流，实现对连续微分方程求解的流水线化。  
- **实验**：在 Long‑Range Arena (LRA) 数据集上，推理吞吐比 GPU 提升 **≈ 2000×**，相较于传统 SA（如 TPU）性能提升 **250×**，能耗降低 **45×**。  
- **意义**：为处理 **极长序列**（上千‑上万时间步）提供了硬件层面的根本解决方案，预示着 SSM 在实际业务（如时序预测、自然语言）将摆脱 GPU 内存瓶颈。

### 2. 论文 [5]  *ReasonCache: Accelerating Large Reasoning Model Serving through KV Cache Sharing*

- **核心贡献**：观察到 **Large Reasoning Models (LRM)** 在自回归推理时产生高度相似的 **KV‑cache** 状态，提出 **ReasonCache** 通过 **Collaborative Filtering** 挖掘可复用缓存块，实现 **zero‑copy** 共享。  
- **实验结果**：在多用户并发推理场景下，峰值吞吐提升 **89.2%**，平均提升 **40‑60%**，且相较于传统 KV‑cache 管理技术保持更高的推理准确度。  
- **实用价值**：为企业级 AI 服务提供了显著的 **QoS** 改进，有助于在云端部署大规模推理服务时降低算力成本。

### 3. 论文 [7]  *Retrieve‑Augmented Generation for Speeding up Diffusion Policy without Additional Training*

- **核心思路**：利用 **RAG**（检索增强生成）构建专家演示的向量库，推理时先检索最相似的动作，再与 **Diffusion Policy** 的噪声去除过程结合，显著削减扩散步骤。  
- **效果**：在保持或提升 7% 以上准确率的同时，实现 **≈20×** 的加速，相比 **Consistency Policy (CP)** 等蒸馏方法表现更佳，且无需额外蒸馏训练。  
- **意义**：提供了一种 **“检索+生成”** 的通用加速范式，可迁移到其他依赖扩散采样的模型（如图像生成）。

---

## 三、神经算子、连续时间模型与理论分析

### 1. 论文 [6]  *PVD‑ONet: A Multi‑scale Neural Operator Method for Singularly Perturbed Boundary Layer Problems*

- **创新点**：针对 **奇异扰动边界层**，提出 **PVD‑Net**（基于 Prandtl‑Van Dyke 匹配原理）以及其算子版 **PVD‑ONet**。  
- **两种版本**：  
  - **Low‑order**：两网络 + Prandtl 匹配 → 稳定性优先。  
  - **High‑order**：五网络 + Van Dyke 匹配 → 捕获细尺度结构，高精度。  
- **实验**：在常系数/变系数二阶方程、内部层问题上均超越现有 Physics‑Informed DeepONet、PINN，且支持 **逆问题**（推断边界层厚度指数）。  

### 2. 论文 [23]  *Analysis of Fourier Neural Operators via Effective Field Theory*

- **理论贡献**：将 **Effective Field Theory (EFT)** 引入 **Fourier Neural Operators (FNO)**，推导 **kernel 递推式** 与 **四点顶点**，分析 **非线性激活** 对频率传递的影响。  
- **关键发现**：  
  - 非线性激活不可避免地将低频信息耦合到高频模式，导致频率泄露。  
  - 对宽网络提供 **criticality 条件**，确保输入扰动在深层保持尺度不变。  
- **实用成果**：提出 **criterion‑matched initialization**，在 **PDEBench Burgers** 基准上显著提升收敛速度、降低测试误差。  

### 3. 论文 [32]  *Weight‑Parameterization in Continuous Time Deep Neural Networks for Surrogate Modeling*

- **技术要点**：将时间变化权重限制在 **低维多项式基**（单项式或 **Legendre 多项式**）上，分别在 **Neural ODE** 与 **ResNet** 中实验。  
- **发现**：Legendre 基因正交性带来更稳健的训练动力学、较低的计算开销，并在高维基准上与无约束模型表现持平或更好。  

### 4. 论文 [41]  *Using Scaling Laws for Data Source Utility Estimation in Domain‑Specific Pre‑Training*

- **方法**：通过对 **多次不同 Compute 规模的 annealing** 运行，拟合 **数据源的 scaling law**，从而在 **微调阶段**（第二阶段 pre‑training）进行 **成本‑效益** 决策。  
- **实验**：在 7B 参数模型上对 **医学** 与 **数学** 两个域进行验证，发现仅凭单点微调（micro‑annealing）会误判最优数据源。  

### 5. 论文 [43]  *Weighted Conditional Flow Matching*

- **创新**：在 **Conditional Flow Matching (CFM)** 损失中引入 **Gibbs‑kernel 加权**，实现对 **熵正则化 OT** 的近似，使训练路径更接近直线，显著降低推理时的离散步数。  
- **实验**：在合成与真实数据集上，生成质量、保真度、样本多样性均优于常规 CFM 与小批量 OT 基准。  

> **趋势解读**：本批次论文展示了 **从理论到系统实现** 的完整链路——从 **物理约束的算子设计**（PVD‑ONet）到 **频率行为的理论解释**（EFT‑FNO），再到 **权重参数化** 与 **尺度律** 的实用方法，为 **高保真物理模拟** 与 **大模型预训练** 提供了多层面的技术支撑。

---

## 四、图结构与几何深度学习的多样化创新

| 论文 | 关键模型 | 主要创新 | 实验亮点 |
|------|----------|----------|----------|
| **[4]** | **GraphTorque** | 受 **扭矩** 启发的层级图重连：基于特征距离（杠杆臂）与邻居特征（力）计算扭矩，高扭矩边剪枝、低扭矩边增连。 | 在异构（heterophilous）与同质（homophilous）图基准上均优于现有重连方法。 |
| **[13]** | **Hyperbolic Genome Embeddings** (Hyperbolic CNN) | 将基因序列映
