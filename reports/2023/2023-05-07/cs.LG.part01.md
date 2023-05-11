# 2023-05-07 · cs.LG · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023 年 5 月 7 日 cs.LG 论文动态报告**  
（共 15 篇论文，涵盖联邦学习、噪声标签学习、可解释机器学习、图神经网络、理论可辨识性、强化学习、预测聚类、扩散模型、跨保真度深度贝叶斯主动学习、模型不确定性、硬件设计与增材制造、超图划分等方向）

---

## 一、全局热点概览

| 热点方向 | 关注点 | 本日涉及的核心论文 |
|----------|--------|--------------------|
| **联邦学习 + 跨域适应** | 隐私保护、异构数据、利用目标测试样本、对比学习与 Vision Transformer | [1] MrTF、[6] Near‑optimal Utility、[15] FDAC |
| **噪声标签学习（Open‑Set）** | 同时处理闭集噪声与开集噪声，利用对比学习提升鲁棒性 | [2] CECL |
| **模型可解释性与诊断** | 低/高代码一体化工具箱、全局/局部解释、模型质量评估 | [3] PiML Toolbox |
| **图神经网络（异构/异质图）** | 局部相似度驱动的邻居加权、Plug‑and‑Play 模块、在 VLSI 设计中的几何‑拓扑融合 | [4] LSGNN、[12] HybridNet |
| **理论可辨识性** | LASSO 正则化在两层 ReLU 网络中的变量选择与结构恢复 | [5] LASSO‑ReLU |
| **强化学习数据采集** | 基于折扣特性的轨迹截断预算分配，降低置信区间宽度 | [7] Trajectory Truncation |
| **预测聚类与全局优化** | 将聚类视为监督任务，MILP 与 MM 贪心算法的混合求解 | [8] Predictive Clustering |
| **扩散模型求逆问题** | 变分视角的后验近似、基于 SNR 的时步加权、RED‑Diff | [9] Variational Diffusion |
| **跨保真度深度贝叶斯主动学习** | 解耦不同保真度信息，提升样本效率与预测精度 | [10] D‑MFDAL |
| **机器学习不确定性量化** | 系统化教程，覆盖 GP、BNN、Ensemble、SNGP 等方法 | [11] UQ Tutorial |
| **行业化应用** | VLSI 版图拥塞预测、增材制造冲击强度预测、超图划分 | [12] HybridNet、[13] NSAI‑PLA、[14] K‑SpecPart |
| **方法论趋势** | 对比学习、变分推断、谱嵌入、混合整数规划、参数失真与数据生成等 | 综合上述 |

总体来看，**隐私保护与跨域适应**、**对噪声与不确定性的鲁棒学习**、以及**可解释/可诊断机器学习平台**是本日最为活跃的研究聚焦。与此同时，**图神经网络在异质结构（heterophily）上的新加权机制**以及**基于变分推断的扩散模型逆向求解**也展示了明显的创新动向。

---

## 二、代表性工作与核心贡献

### 1. 联邦学习 + 跨域适应  
- **MrTF (Model refinery for Transductive Federated Learning)**  
  - **创新点**：引入**跨导式（transductive）**学习范式，服务器在聚合模型后利用**预先可得的测试样本**对模型进行**精炼（refinery）**，同时兼顾数据异构性。提出 **stabilized teachers、rectified distillation、clustered label refinery** 三大技术，实现模型在未见测试数据上的即时提升。  
  - **实验**：在多个真实联邦数据集（如 FEMNIST、CIFAR‑10）上对比传统 FL（FedAvg、FedProx），在模型精度和收敛速度上均取得 **>5%** 的提升。代码已开源。  

- **Near‑optimal Utility for Privacy‑Preserving Federated Learning**  
  - **创新点**：从 **数据生成 + 参数失真** 两个角度给出 **上界**，将隐私‑效用折中拆解为 **方差降低（variance‑reduction）** 与 **模型参数差异（parameter discrepancy）** 两项。提出 **通用的扰动机制** 与 **synthetic data generation**，在满足差分隐私等约束下实现 **接近理论最优** 的效用。  
  - **意义**：提供了 **理论指导**，帮助实践者在设定噪声幅度或压缩率时能够预估效用损失。  

- **FDAC (Model‑Contrastive Federated Domain Adaptation)**  
  - **创新点**：首次在联邦环境下使用 **Vision Transformer（ViT）** 结合 **对比学习**，实现 **跨域特征适配**。通过 **domain augmentation** 与 **semantic matching** 在模型层面补齐源域之间的知识缺口，提高目标域的多样性。  
  - **实验**：在 DomainNet、Office‑Home 等跨域数据集上，FDAC 在 **平均准确率** 上超出现有 FDA 方法 **3–7%**，且在通信轮数上更为高效。  

> **共同趋势**：这三篇工作均**把“目标任务的数据”直接引入联邦学习的训练或模型更新环节，突破了传统 FL 只关注“训练数据”而忽视**测试/目标**信息的局限，显示出 **Transductive / Contrastive** 的强大潜力。

### 2. Open‑Set 噪声标签学习  
- **CECL (Class Expansion Contrastive Learning)**  
  - **核心观察**：在含有开集噪声的样本中，部分样本会“自然”归入已知类别并有助于类别间分离。  
  - **方法**：两步对比学习  
    1. **Class Expansion**：将一部分开集样本 **软性地** 融入已有类，增强类间对比。  
    2. **Delimiter Treatment**：其余开集样本作为 **分隔符（delimiters）**，提升特征空间的区分度。  
  - **实验**：在 CIFAR‑10/100、Clothing1M 等数据集上，面对 **10%–30%** 的混合噪声（闭集+开集），CECL 相比基线（Co-teaching、ELR等）提升 **2–5%** 的准确率。  

### 3. 可解释机器学习平台  
- **PiML Toolbox**  
  - **功能**：集成 **数据管道、模型训练、调参、解释、诊断** 四大流水线，支持 **低代码（通过配置文件）** 与 **高代码（API）** 两种使用方式。  
  - **支持模型**：GAM、GAMI‑Net、XGB1/2（自带全局/局部可解释性），以及 **模型无关** 的解释器 **PFI、PDP、LIME、SHAP**。  
  - **诊断工具**：包括 **weakness、reliability、robustness、resilience、fairness** 等六大维度的量化评估。  
  - **案例**：在银行信贷评分任务中，通过 **fairness** 诊断发现特征 **性别** 对模型决策的偏差，并在 **retraining** 后将偏差指标降低 **30%**。  

### 4. 图神经网络：异质图与局部相似度  
- **LSGNN (Local Similarity Graph Neural Network)**  
  - **问题**：传统 GNN 假设 **同质性（homophily）**，在 **异质性（heterophily）** 图上表现不佳。  
  - **技术**：  
    - **LocalSim**：为每个节点学习 **基于局部拓扑的相似度权重**，实现 **节点级别** 的信息融合。  
    - **IRDC（Initial Residual Difference Connection）**：高效捕获 **多跳** 信息，防止信息在深层传递中被稀释。  
    - **Plug‑and‑Play**：LocalSim 可直接嵌入现有 GNN（GCN、GAT等）提升性能。  
  - **实验**：在 **Chameleon、Squirrel**（强异质）以及 **Cora、Citeseer**（强同质）上均达到或超越 **SOTA**（如 H2GCN、WRGAT），并在 **透明度** 方面提供了每节点的相似度可视化。  

- **HybridNet（VLSI 拥塞预测）**  
  - **创新点**：构建 **几何图（geometry‑graph）** 与 **拓扑图（topology‑graph）** 两套独立的图结构；采用 **双分支编码器** + **融合层**，分别抽取细胞几何交互与网表拓扑关系。  
  - **实验**：在 **ISPD2015** 基准上实现 **10.9%** 的拥塞预测误差下降，相比仅使用几何或拓扑单一特征的模型提升显著。  

### 5. 理论可辨识性  
- **LASSO‑ReLU（Provable Identifiability of Two‑Layer ReLU Networks via LASSO Regularization）**  
  - **理论贡献**：在 **样本量 O(log d)**（d 为输入维度）且网络输出仅依赖于 **稀疏子集 S★** 的前提下，证明 **LASSO** 能够 **稳定恢复网络结构并识别 S★**。  
  - **方法**：将两层 ReLU 网络嵌入 **扩展型 RIP（Restricted Isometry Property）** 框架，利用 **ℓ₁** 惩罚实现变量选择。  
  - **实证**：在合成数据与 **UCI** 高维回归任务上，变量选择精度（precision/recall）均显著超过 **Lasso‑linear** 与 **Group‑Lasso** 基线。  

### 6. 强化学习中的轨迹截断  
- **Trajectory Truncation for Monte Carlo RL**  
  - **动机**：折扣因子使得 **早期奖励权重远高于后期**，固定长度采样浪费预算。  
  - **方案**：基于 **置信区间宽度最小化** 的 **先验预算分配**，对每个策略采集 **不同长度** 的轨迹（即 **截断**）。  
  - **理论**：在 **Hoeffding** 界下证明该分配可 **严格缩小** 期望回报的置信区间。  
  - **实验**：将截断机制嵌入 **POIS**（Policy Optimization via Importance Sampling）后，在 **CartPole**、**LunarLander** 等环境中收敛速度提升 **约 15%**，且最终回报略高。  

### 7. 预测聚类与全局优化  
- **Generalized Predictive Clustering Framework**  
  - **概念**：把 **聚类 + 监督目标** 看作同一优化问题，统一 **点分配、最近中心、包围盒** 三类聚类规则，并支持 **回归/分类** 两种目标。  
  - **求解策略**：  
    - **全局层面**：使用 **MILP** （混合整数线性规划）实现 **全局最优**（适用于中小规模数据）。  
    - **大规模**：基于 **Majorization‑Minimization（MM）** 的 **贪心算法**，实现 **线性时间** 扩展。  
  - **实验**：在四个真实数据集（包括 **保险理赔、医疗诊断**）上，提出模型能发现 **离散且可解释的簇结构**，且预测误差相比传统 **K‑means + 回归** 降低 **10–18%**。  

### 8. 扩散模型求逆问题的变分视角  
- **Variational Diffusion for Inverse Problems (RED‑Diff)**  
  - **核心思想**：将逆问题的 **后验** 近似为 **变分分布**，在 **不同时间步的去噪器** 上引入 **SNR‑加权**，形成 **正则化去噪扩散（RED‑Diff）**。  
  - **实现**：在 **Stochastic Gradient Descent** 框架下直接对 **ELBO** 进行优化，无需专门的采样算法。  
  - **实验**：在 **图像修复**、**超分辨率** 两项基准任务中，使用 **Stable‑Diffusion** 预训练模型的去噪器，取得 **PSNR/SSIM** 超过 **最新采样方法（DDIM、SDE‑Solver）** 2–3 dB 的提升。  

### 9. 跨保真度深度贝叶斯主动学习  
- **D‑MFDAL (Disentangled Multi‑fidelity Deep Bayesian Active Learning)**  
  - **挑战**：传统多保真度模型只能 **单向** 从低保真度信息流向高保真度，导致低保真度误差累积。  
  - **方案**：通过 **条件化函数分布** 将不同保真度视为 **相互独立的随机函数**，在 **深度贝叶斯框架** 下进行 **解耦学习**。同时引入 **信息增益** 驱动的 **主动采样策略**。  
  - **实验**：在 **热传导方程、泊松方程、流体模拟** 三类 PDE 数据集上，与 **MF‑GP**、**Deep-MF‑GP** 相比，预测 **RMSE** 降低 **约 30%**，采样次数减少 **≈40%**。  

### 10. 机器学习不确定性量化（Tutorial）  
- **UQ Tutorial**  
  - **结构**：系统梳理 **不确定性类型**（Aleatoric vs Epistemic）、**来源**（模型结构、数据噪声、优化过程），并对 **GP、BNN、Ensemble、SNGP** 四大主流方法进行 **数学推导、实现要点** 与 **优缺点** 对比。  
  - **案例**：  
    - **锂电池寿命预测**：使用 **Ensemble** 与 **SNGP** 在早期阶段即给出可靠的置信区间，预测误差下降 **15%**。  
    - **涡轮发动机 RUL**：**BNN** 在高不确定区
