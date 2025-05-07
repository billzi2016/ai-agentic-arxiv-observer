# 2025-05-03 · cs.LG · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑03 cs.LG 研究动态报告  

本报告基于当天 23 篇论文的标题与摘要，遵循 **“只写出现的内容、不推断”** 的原则，力求全面、细致、通俗。为帮助非专业读者理解，报告在每篇工作后均补充了概念解释、任务场景以及实验对象的说明。结构上先聚焦 **热点方向**，随后给出 **代表性工作**、**新颖方法** 与 **值得关注的趋势**，并对同一方向的多篇论文进行共性归纳与差异化点评。

---

## 1. 热点方向概览  

| 研究方向 | 涉及论文（序号） | 关键技术关键词 |
|----------|------------------|----------------|
| **（1）图结构数据中的公平性 & 因果推断** | 1、23 | NSCM、MPVA、clusterlet、fair clustering |
| **（2）训练效率与鲁棒性（长尾、梯度投影、Sharpness‑Aware）** | 2、3、6、11 | Focal‑SAM、APW、VLoRP、ProjFactor、AEPO |
| **（3）物理驱动的科学机器学习（PDE、人口、药物对接）** | 4、5、10、18 | PoseX、PeSANet、LSTM‑PINN、MSGL |
| **（4）联邦学习与隐私保护** | 8、12 | PPMLFPL、APPLE+DP/HE、CafCor |
| **（5）可靠性与可解释性（Conformal Prediction、ONNX 优化、解释框架）** | 7、9、13、22 | C‑PP‑COAD、CP、DiTOX、ABE |
| **（6）行业应用与数据稀缺情境** | 14、15、16、17、19、20、21、23 | FIFA 预测、LookAlike、BOOM、失业预测、DRSLF、ITA‑CTF、MISE、fair clustering |
| **（7）强化学习 / 离线 RL** | 11 | AEPO |

> **注**：以上划分并非绝对，部分工作跨越多个子领域（如 1 与 23 同属公平性，但 1 强调因果图模型，23 则提出基于“clusterlet”的聚类方法）。

---

## 2. 代表性工作与核心贡献  

### 2.1 图结构数据中的公平性与因果推断  （论文 1、23）

| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|------------|
| **1. Causally Fair Node Classification on Non‑IID Graph Data** | 首次在 **非独立同分布（Non‑IID）** 的图数据上系统化因果公平性。提出 **Network Structural Causal Model (NSCM)**，并基于 *可分解性* 与 *图独立性* 两个假设，使得在图上可用 **do‑calculus** 计算干预分布。 | - **Message Passing Variational Autoencoder for Causal Inference (MPVA)**：在图上传递信息以近似干预分布，进而实现因果公平的节点分类。<br>- 通过估计 **interventional distributions** 来校正偏差，而不是仅在观测分布上做公平约束。 | 在 **半合成** 图数据以及 **真实社交网络**（如 Cora、Citeseer 等）上对比传统公平方法，MPVA 在 **bias mitigation** 与 **分类准确率** 上均有显著提升。 |
| **23. Fair Clustering with Clusterlets** | 提出 **clusterlet‑based fuzzy clustering**，利用小而公平的 “clusterlet” 作为基础单元，理论上实现 **公平聚类的传递性**（即若小簇公平，则其聚合也公平）。 | - 通过 **clusterlet 距离** 与 **公平正则化** 同时优化经典聚类目标，实现 **高公平性** 与 **低重叠**。<br>- 采用极其简洁的匹配策略，避免复杂的全局搜索。 | 在多个公开数据集（成人收入、信用卡）上实验，匹配策略在 **公平指标（e.g., balance）** 与 **聚类内聚度** 两方面均优于现有基准。 |

**共性**：两篇工作都从 **“公平性在图/聚类结构中的传递”** 入手，强调 **结构化因果或局部公平基元** 的重要性。**差异**：1 侧重 **因果推断** 与 **节点分类**，使用 **变分自编码器** 与 **信息传递**；23 则聚焦 **聚类过程本身的公平性**，提供 **基于匹配的算法框架**，不涉及深度模型。

> **科普小结**：在社交网络或其他图结构数据中，传统公平算法往往把每个节点当作独立对象，忽略了节点之间的相互影响。论文 1 用因果图模型把“如果改变某个人的属性会怎样”这一问题搬到图上，得到更合理的公平决策；而论文 23 则通过先把数据划分成很多“小公平簇”，再把这些小簇合并，确保最终的大簇也保持公平。

---

### 2.2 训练效率、鲁棒性与优化新范式  （论文 2、3、6、11）

| 论文 | 任务场景 | 关键技术 | 理论/实验 |
|------|----------|----------|-----------|
| **2. Focal‑SAM** | 长尾分类（类别分布极不均衡） | 在 **Sharpness‑Aware Minimization (SAM)** 基础上引入 **class‑wise penalty**，实现 **细粒度控制** 而 **不增加反向传播次数**。 | 给出 **更紧的泛化上界**；在 **ResNet‑50**、**ViT‑B/16** 等模型上，对 **ImageNet‑LT**、**iNaturalist** 等长尾数据集均取得显著精度提升。 |
| **3. Adaptively Point‑weighting Curriculum Learning (APW)** | 通用深度网络训练 | 依据 **当前训练 loss** 为每个样本分配 **动态权重**，实现 **easy→hard** 的自适应进度。 | 给出 **训练有效性、稳定性、泛化性能** 的理论分析；在 **CIFAR‑10/100**、**ImageNet** 上实验表明 APW 超越传统固定 curriculum 方法。 |
| **6. Memory‑Efficient LLM Training by Various‑Grained Low‑Rank Projection of Gradients (VLoRP)** | 大语言模型微调（LLM） | 在 **Low‑Rank Gradient Projection (LoRP)** 上加入 **粒度控制**（行、块、子块级别），并提出 **ProjFactor** 优化器，实现 **更细粒度的投影** 与 **内存‑性能平衡**。 | 在 **commonsense reasoning、MMLU、GSM8K** 等任务上，VLoRP 在相同显存预算下比传统 LoRA 更稳定、收敛更快。 |
| **11. Analytic Energy‑guided Policy Optimization (AEPO)** | 离线强化学习（RL） | 将 **diffusion‑based政策生成** 与 **能量函数引导** 结合，推导 **闭式解** 的 **中间能量估计**（在 **conditional Gaussian** 假设下），并训练 **中间能量网络** 来逼近该闭式解。 | 在 **30+ D4RL** 基准任务中显著超越 **CQL、TD3‑BC、Diffusion‑RL** 等方法，证明了 **能量引导** 的有效性。 |

**共性**：四篇论文均围绕 **提升模型训练的效率或鲁棒性**（更快收敛、更好泛化、更低显存），通过 **理论分析** 与 **实证验证** 证明优势。  
**差异**：  
- 2、3 属于 **任务无关的通用训练技巧**（长尾、Curriculum），侧重 **loss landscape** 调控。  
- 6 针对 **大语言模型微调的显存瓶颈**，提出 **梯度投影粒度调节**。  
- 11 则专注 **离线 RL**，把 **能量函数** 引入 **diffusion policy**，理论上提供 **闭式解**，在实验上验证了对 **离线数据** 的高效利用。

> **科普小结**：  
> - **Sharpness‑Aware Minimization** 想象成在“山坡上走”，如果坡度太陡（loss 变化大），模型会不稳。**Focal‑SAM** 用更细的工具只在“尾部”山坡上平滑，兼顾速度。  
> - **Curriculum Learning** 就像老师先教简单题再教难题，**APW** 会根据学生（模型）当下的表现实时调节难度。  
> - **LoRA / LoRP** 是给大模型加一个“小插件”来调参，**VLoRP** 把插件拆成更细的拼图块，让显存使用更灵活。  
> - **AEPO** 把 **扩散模型**（一种生成模型）与 **能量函数**（给每个动作打分）结合，像在给机器人玩游戏时提供即时“好或坏”的提示。

---

### 2.3 物理驱动的科学机器学习  （论文 4、5、10、18）

| 论文 | 场景 | 方法创新 | 关键实验 |
|------|------|----------|----------|
| **4. PoseX** | 蛋白质‑配体 **交叉对接**（cross‑docking） | 构建 **开源基准**（718 自对接 + 1 312 交叉对接），整合 **23 种对接方法**（physics‑based 如 *Schrödinger Glide*；AI‑based 如 *DiffDock*；AI‑co‑folding 如 *AlphaFold3*）。提供 **后处理 relaxation** 与 **实时 leaderboard**。 | 实验显示 **AI 方法整体成功率 > physics 方法**；通过 **relaxation** 可大幅削减 AI 方法产生的原子冲突。 |
| **5. PeSANet** | PDE‑支配的复杂系统（如流体、气候）模拟 | 两大模块：<br>1) **Physics‑encoded block**：硬约束逼近局部微分算子；<br>2) **Spectral‑enhanced block**：在频域使用 **spectral attention** 捕获长程依赖。 | 在 **Navier‑Stokes、气象模型** 等多种 PDE 场景上，PeSANet 在 **长期预测误差** 上优于 **DeepONet、Fourier‑Neural‑Operator** 等基准。 |
| **10. LSTM‑PINN Hybrid** | 人口学 **年龄结构** 预测（2024–2054） | 将 **Physics‑Informed Neural Networks (PINN)** 与 **Long Short‑Term Memory (LSTM)** 结合，嵌入 **政策感知生育函数**（三孩、两孩政策）至 **transport‑reaction PDE** 中。 | 在三种政策情景下均能复现 **生育率变化对年龄分布** 的影响；相较于单纯 PINN，LSTM‑PINN 在 **跨岁‑跨时间依赖** 上收敛更快、误差更低。 |
| **18. Multi‑Scale Graph Learning (MSGL) / ASYNC‑MSGL** | 河流 **细尺度（≤1 km）** 水温预测 | **多任务学习**：利用 **粗尺度图**（数据丰富）提升 **细尺度图** 学习；引入 **cross‑scale interpolation**，通过 **水文连通性** 构造跨尺度边；提出 **异步** 训练方案 **ASYNC‑MSGL**，突破同步训练的限制。 | 在 **Delaware River Basin** 的每日水温数据上，MSGL 在 **RMSE、MAE** 上显著优于 **单尺度 GNN**、**传统插值** 方法，尤其在数据稀缺的细尺度站点处表现突出。 |

**共性**：四篇论文皆聚焦 **“物理知识+机器学习”** 的 **融合**，但融合方式各异：  
- PoseX 侧重 **基准构建与评测**，为 **AI‑物理混合** 方案提供统一平台。  
- PeSANet 将 **硬约束** 与 **频域注意力** 结合，兼顾局部微分和全局谱信息。  
- LSTM‑PINN 把 **时序记忆**（LSTM）与 **物理约束**（PINN）并行，解决 **跨年龄‑跨时间** 的长期人口预测。  
- MSGL 用 **多尺度图结构** 把 **空间连通性** 融入学习过程，专注 **细尺度预测** 的数据稀缺问题。

> **科普小结**：  
> - **交叉对接** 就像把钥匙放进与之不匹配的锁里，AI 方法通过学习大量已知配对的“钥匙‑锁”模式，更容易找到合适姿态；但仍然会出现“钥匙形状错误”（手性），需要 **物理后处理（relaxation）** 纠正。  
> - **PDE 模拟** 通常需要求解微分方程，传统数值方法算力巨大且依赖完整物理模型。**PeSANet** 用网络 *硬编码* 微分算子，再用 **谱注意力** 探索长程相互作用，像在方程中加了“记忆”。  
> - **LSTM‑PINN** 把“人口随时间演变的微分方程” 与 “记住过去年份趋势的记忆网络” 结合，让模型既尊重生育政策的物理规律，又能捕捉历史数据的长程依赖。  
> - **MSGL** 的核心是把 **大河流图**（粗尺度）和 **支流细节点图**（细尺度）联系起来，像在地图上用宽路指引细路的走向，弥补细尺度站点数据缺口。

---

### 2.4 隐私、联邦学习与安全  （论文 8、12）

| 论文 | 目标 | 创新机制 | 实验/结果 |
|------|------|----------|-----------|
| **8. Privacy Preserving Machine Learning Model Personalization through Feder
