# 2024-02-02 · cs.LG · Part 1/1

> 论文数：116 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑02‑02  cs.LG（机器学习）每日研究动态报告**  
*共 116 篇论文（第 1/1 部分）*  

---

## Ⅰ. 本日热点方向概览  

| 热点方向 | 关联论文数 | 主要技术/主题 | 关键问题 |
|---|---|---|---|
| **联邦学习 / 分布式 AI** | 12 (1,7,19,43,49,83,88,90,91,93,103,111) | – 混合精度聚合（FedShift）<br>– 鲁棒性/隐私/公平性理论框架（Trustworthy Distributed AI）<br>– 量化/梯度符号防御（Truncated Non‑Uniform Quantization、SignSGD‑FD）<br>– 个性化 & 异构模型（pFedMoE、DFML、FedPFT）<br>– 方案评估与基准（TESSERACT、A‑Auction Marketplace） | 1️⃣ 通信成本与通信噪声的权衡 2️⃣ 客户端硬件异构导致的模型漂移 3️⃣ 隐私泄露与恶意微调 4️⃣ 多模型融合的排列不变性 |
| **基础模型在特定领域的迁移** | 13 (2,10,60,61,62,63,64,70,81,82,86,89,112) | – 多模态公平增强（Chameleon）<br>– 自动驾驶、药物化学、时间序列等领域的 Foundation Model 应用综述（Survey for AD、Survey in Chemistry、Survey of Few‑Shot Graph Learning、Survey of LLMs for Time‑Series）<br>– Prompt‑driven弱监督（Prompted Weak Supervision）<br>– 生成模型安全（MMP‑Attack）<br>– 迁移学习与元学习的轻量化（Projected Networks、DEFT） | 如何在 **资源受限**、**数据偏斜** 环境下高效调用大模型？<br>如何利用 **LLM / Vision Foundation Model** 进行 **数据增强**、**任务迁移**、**推理加速**？ |
| **图神经网络与图结构学习** | 24 (11,16,30,31,32,34,40,41,45,48,52,54,57,61,75,76,85,90,95,101,105,107,108,115) | – **可解释/因果**图学习（Neural Granger Causal Discovery, Causal Entropy, Causal Graph Discovery with LLM）<br>– **稀疏图训练 & 节点抽取**（Graph Sparse Training、TEDDY、GLT、GLT‑One‑Shot）<br>– **图生成与复合系统**（Compositional Generative Modeling）<br>– **图结构的分布式/联邦**（Efficient Causal Graph Discovery, Distributed Center‑Based Clustering）<br>– **图上的强化学习**（Near‑Optimal MARL under adaptivity, Two‑Timescale Critic‑Actor） | 1️⃣ **大图规模** 与 **稀疏化** 的平衡。<br>2️⃣ **时序/动态图** 的延迟建模（STDDE）。<br>3️⃣ **因果发现** 与 **解释性** 在图数据上的系统化。 |
| **鲁棒性、隐私与安全** | 15 (7,12,14,43,48,56,69,73,78,96,102,104,106,112,122) | – 对抗微调防御（Vaccine）<br>– 标签仅成员推断防御（Double‑Dip）<br>– 通过梯度符号解码的鲁棒聚合（SignSGD‑FD）<br>– 信息论视角的机器学习“忘记”（Information‑Theoretic Unlearning）<br>– 软/硬件层面的隐私（Bi‑CryptoNets、Secure‑Aggregation、Differential Privacy） | 1️⃣ **恶意微调** 与 **嵌入漂移** 的防御<br>2️⃣ **成员推断** 与 **梯度泄漏** 的抑制<br>3️⃣ **可解释鲁棒性** 与 **退化检测**（Robust Counterfactual Explanations） |
| **强化学习、元学习与自监督** | 12 (13,18,45,52,53,58,59,62,69,71,93,116) | – **适应性约束下的多智能体学习**（Near‑Optimal MARL）<br>– **软/硬件友好的强化学习**（ACHQ、Two‑Timescale AC）<br>– **自监督的生成模型**（Neural Language of Thought, SimVAE）<br>– **自监督在非序列表格数据**（Survey on SSL for Tabular Data） | 如何在 **少样本**、**分布漂移** 环境中保持学习效率？ |
| **模型压缩、量化与可解释性** | 13 (5,6,15,27,29,30,71,80,84,93,101,107,111) | – **小型专用语言模型**（Importance‑Sampling Pre‑training、Projected Networks）<br>– **模型证据视角（MSV）** 与模型选择指标<br>– **混合精度/非均匀量化**（Truncated Non‑Uniform Quantization、Improved Quantization for Heavy‑Tailed Gradients）<br>– **神经网络激活稀疏化**（DEFT） | 在 **资源受限**（边缘设备、IR 传感器）和 **高精度** 需求之间找到 **可解释的压缩率**。 |
| **因果、统计学习、理论分析** | 9 (39,44,58,63,71,84,100,104,119) | – **核回归的谱分析**（Eigenspectrum of Ridgeless Kernel）<br>– **因果熵、信息增益的基本性质**（Causal Entropy & Information Gain）<br>– **贝叶斯深度学习的快速推断**（Stein Variational Gradient Descent）<br>– **分布鲁棒公平信用评分**（DRO for Fair Credit Scoring） | 1️⃣ **理论上界** 与 **实际算法** 的差距。<br>2️⃣ **可解释的因果假设** 在高维机器学习中的落地。 |

> **总体趋势**  
> 1. **跨模态 / 多模态 Foundation Model** 正在从“单一模型大而全”向“**组合小模型**”递进（Compositional Generative Modeling、Graph‑Based Prompting）。  
> 2. **联邦学习** 的研究焦点已从“通信压缩”转向 **模型异构、个性化、鲁棒聚合**（FedShift、pFedMoE、FedPFT）。  
> 3. **图结构** 成为 **因果发现、稀疏训练、时序延迟建模** 的集成平台，理论上与 **可解释性** 关联度日益提升。  
> 4. **自监督** 与 **信息论** 的交叉提供了 **统一的表示学习框架**（SimVAE、A Probabilistic Model Behind SSL），在标签稀缺场景表现突出。  
> 5. **安全与隐私** 已进入 **训练后保护（unlearning、vaccine）** 与 **训练中防御（signSGD‑FD、Double‑Dip）** 双轨并行。  

---

## Ⅱ. 代表性工作深度解读  

### 1. **FedShift：面向资源受限环境的混合精度联邦聚合**  
- **任务**：在 **heterogeneous FL** 场景下，客户端因硬件/网络差异采用不同量化位宽。  
- **核心贡献**：提出 **Weight‑Shifting 统计匹配** 机制，使得不同精度模型的权重在服务器端能够对齐，显著降低 **client drift** 与 **quantization‑induced bias**。  
- **实验**：在多个公开 FL 基准（CIFAR‑10/100、FEMNIST）上均取得 **5%–12%** 的准确率提升，且可直接叠加在任何现有 FL 优化器上（FedAvg、FedProx）。  

### 2. **Chameleon：面向少数族群的多模态公平数据增强系统**  
- **任务**：提升 **多模态（图像+文本）** 数据集中少数族群的覆盖率，降低模型下游不公平度。  
- **方法**：利用 **大型语言模型 + 多模态 foundation model** 进行 **合成样本生成**，并通过 **拒绝采样 + 多种引导策略** 确保合成样本分布与真实数据匹配。  
- **结果**：在 CelebA、UTKFace 等数据集上，重训后 **公平性指标（e.g., demographic parity）** 降低 **30%–45%**，同时整体精度略有提升。  

### 3. **DosesGNN：基于图神经网络的自适应剂量‑体积直方图（DVH）预测**  
- **任务**：在放疗计划的 **DVH** 预测中，输入 CT 与目标剂量图像来源、分辨率不统一。  
- **创新**：将传统 CNN/UNet 结构 **plug‑and‑play** 到 **GNN** 框架中，使用 **节点/边特征** 表示不同空间分辨率的体素关系，提升预测的 **R²** 达 **0.92**（比纯 CNN 提升 **6%**）。  

### 4. **Vaccine：面向有害微调攻击的扰动感知对齐技术**  
- **问题**：在 **Finetuning‑as‑a‑Service** 场景，攻击者通过少量有害数据导致模型对齐破裂（embedding drift）。  
- **方案**：在对齐阶段对隐藏层嵌入 **逐步添加 crafted perturbation**，实现 **扰动不变性**；实验在 Llama2、OPT、Vicuna 上显示，对抗 **harmful prompts** 的成功率下降至 **<10%**，而正常推理能力保持不变。  

### 5. **Two‑Head GST（Graph Sparse Training）**  
- **任务**：在 **大规模稀疏图** 上训练 GNN，保持 **拓扑完整性** 与 **语义信息**。  
- **关键**：提出 **Equilibria Sparsification Principle**，利用 **topology‑anchor** 与 **semantic‑anchor** 双层稀疏化，在 **1.7%‑15.9%** 边稀疏度下仍保持 **≤3%** 性能下降，并获得 **1.3‑3.4×** 的推理加速。  

### 6. **DEFT（Density‑Efficient Fine‑Tuning）**  
- **背景**：大模型在硬件加速器上激活稀疏性未被充分利用。  
- **技术**：在常用 **PEFT**（LoRA、Adapter、QLoRA）框架上加入 **density loss**，显式压制 MLP 中的激活密度。  
- **效果**：在 RoBERTa‑Large、Flan‑T5‑XXL 上分别降低 **44.94%** 与 **90.60%** 的激活密度，推理时间下降 **≈9%**，且在 GLUE、SQuAD 上精度不降反升。  

### 7. **Compositional Generative Modeling**  
- **观点**：单一大生成模型虽强大，但 **数据效率低、跨任务迁移差**。  
- **提出**：把 **多个小生成模型** 以 **组合**（Compose‑then‑Sample）方式构建 **层次化生成系统**，实现 **未见分布的零样本生成** 与 **任务级别的快速编程**。在 CIFAR‑10、ImageNet‑subset 上，用 **1/3** 训练样本即可匹配单体大模型的生成质量。  

### 8. **TESSERACT：跨时空的恶意软件分类实验偏差消除框架**  
- **贡献**：系统化识别 **空间偏差（数据分布不均）** 与 **时间偏差（数据时序拆分错误）**，提出 **AUT** 指标衡量模型在真实部署中的鲁棒性。  
- **实验**：在 259k Android 样本、5 年时序上评估 20+ ML/DL 方法，显示多数已有报导的 **F1≈0.99** 结果在实际部署中会 **下降 15%‑30%**，而使用 **TESSERACT** 的调优策略可恢复 **≈10%** 的性能。  

---

## Ⅲ. 细分子领域新颖方法速递  

| 子领域 | 方法名称 | 关键技术亮点 | 实验/数据集 |
|---|---|---|---|
| **混合精度聚合** | FedShift | 统计匹配 + 权重平移 | 多种 FL 基准 |
| **少数族群数据增强** | Chameleon | LLM 引导的多模态合成 + 拒绝采样 | 多模态公平任务 |
| **图稀疏与图彩票** | Graph Sparse Training (GST) | 双锚点稀疏化、Equilibria Principle | 6 大图数据集 |
| **Edge‑One‑Shot Ticket** | TEDDY | 基于 **degree** 的一次性剪枝 + ℓ₀ 投影 | Cora、PubMed、OGB |
| **自适应量化** | Truncated Non‑Uniform Quantization | 截断长尾噪声 + 非均匀量化（闭式最优阈值） | CIFAR‑10、ResNet‑50 分布 |
| **隐私对齐防御** | Vaccine | 嵌入扰动感知 + 渐进噪声注入 | Llama2/Opt/Vicuna |
| **模型融合前置对齐** | TNA‑PFN | 训练时固定神经锚点 → 减少排列不变性 | Vision Transformer / LLM 实验 |
| **贝叶斯深度学习加速** | Stein‑SVGD | Stein Variational Gradient Descent 近似后验 | Turbofan RUL 数据 |
| **自监督统一理论** | SimVAE | 基于潜在变量的生成式 SSL + 证据下界 | CIFAR‑10、CIFAR‑100 |
| **损失函数自动化** | KTO (Prospect‑Theoretic Optimization) | 将 **Prospect Theory** 的价值函数映射为 **HALO** 损失 | 1B‑30B LLM 对齐实验 |
| **适应性 RL 低适应度** | Near‑Optimal MARL with Adaptivity | Policy‑elimination + Batch‑complexity 下界 | 2‑Player 零和马尔科夫博弈 |
| **时序延迟微分方程** | STDDE | 延迟微分方程 + 可学习时延估计 + 连续输出模块 | METR‑L‑A、PEMS‑B |
| **分布鲁棒公平信用评分** | DRO‑Fair | 基于 **Distributionally Robust Optimization** 的公平约束 | UCI Credit 数据 |
| **高效因果图发现** | BFS‑LLM Causal Discovery | 线性查询代替二次，支持观察数据 | 多规模真实因果图 |
| **强化学习的 Max‑Reward** | To‑the‑Max | 最大化单次奖励而非累计奖励，引入 **max‑reward RL** | Gymnasium‑Robotics 环境 |
| **多模态脆弱性** | MMP‑Attack | 文本 + 图像双模态扰动，利用 **Multi‑Modal Priors** | Stable‑Diffusion、Midjourney |
| **自监督对表格数据** | SSL4NS‑TD Survey | 综述：预测‑对比‑混合 三类方法，对比基准 | 多表格公开数据 |
| **图‑自监督 (SSL) 进展** | Survey for Foundation Models in AD | 描述 LLM / Vision FM 在 **自动驾驶** 各子任务的渗透 | 40+ 论文综述 |
| **梯度符号防御** | SignSGD‑FD | 利用 **Adversarial Gradient Sign Decoding** 加权 | 多种攻击场景 |
| **Zero‑Shot 回归** | Target‑Inductive Methods | 相似度聚合
