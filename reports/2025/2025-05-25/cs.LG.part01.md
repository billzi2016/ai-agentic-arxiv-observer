# 2025-05-25 · cs.LG · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑25 cs.LG 每日研究动态报告**  
（共 66 篇论文，全文基于摘要原文，未加入任何推断或虚构信息）

---

## Ⅰ. 本日热点主题概览  

| 主题 | 关键关键词 | 涉及论文（编号） |
|------|------------|-------------------|
| **大模型 RL‑后训练 & 对齐** | RL‑finetuning、行为注入、奖励引导、偏好优化、链式思考、循环 Transformer | 1、5、6、30、41、46 |
| **图神经网络（GNN）新范式** | 异构图异常检测、Chi‑Square 过滤、无弦结构、元路径、图对比学习、噪声增强 | 4、18、36、38、43 |
| **神经算子 / PDE 求解** | DeepONet、FNO、图注意力、Mamba、LaMO、S²GPT‑PINN | 2、29、66、31、19、33 |
| **高效训练、量化、稀疏化** | FP4 完全量化、GraSS 梯度稀疏、AmorLIP 预计算、自动稀疏化、结构化 ODE | 31、8、11、13、32、34 |
| **联邦学习与分布式协同** | 非 IID、结构知识协作、鲁棒异步、差分隐私、层次带宽| 10、35、51、58、24 |
| **多模态生成与安全** | 文本‑图像 jailbreak、文本‑图像渲染基准、概念可达性、图像‑文本交叉推理 | 9、12、54、53、28、57 |
| **生物/化学智能** | 蛋白质设计、蛋白‑配体电子云、药物协同、结构可解释、AI‑药物发现 | 7、16、33、60、65 |
| **数据归因 / Influence 函数** | 在线 RL 数据归因、梯度查询压缩、影响函数平坦性 | 28、52、17、25 |
| **强化学习（RL）理论与安全** | 半悲观 RL、约束 MDP、鲁棒 RL、价值估计改进 | 14、44、47、45、24 |
| **优化、泛化与理论** | 计算惯性、温度与泛化、梯度/符号下降标度、循环 vs. CoT、泛化边界 | 34、26、42、46、50 |
| **自动机器学习 (AutoML) 与超参数** | 多智能体 HPO、主动偏好优化、元学习搜索 | 40、45、57 |
| **应用层面** | 流体交互仿真、液体控制、时序预测、负荷填补、降雨预报、机器人步态、硬件加速 | 3、19、27、32、49、22、58、59 |

> **总体趋势**：  
> 1. **RL‑后训练正成为大模型提升推理、可解释性和安全性的主流手段**（行为注入、奖励引导、半悲观 RL、RL‑对齐的高效变体）。  
> 2. **图神经网络向“结构感知”和“频域过滤”演进**：Chi‑Square 滤波、无弦结构、噪声驱动增强等方法在异构图异常检测与对比学习中显著提升鲁棒性。  
> 3. **神经算子跨越离散/连续、规则/不规则网格**：GOLA 与 LaMO 通过图/频域编码把算子学习扩展至稀疏采样和高维物理场景。  
> 4. **极端低位宽量化（FP4）和梯度稀疏化技术实现 7B 规模模型的高效训练**，标志着大模型训练成本进入“硬件友好”阶段。  
> 5. **联邦学习聚焦结构知识协作与鲁棒性（拜占庭、差分隐私）**，并探索通信‑高效的多设备推理（ASTRA、CoreMatching）。  
> 6. **多模态安全与可控生成成为热点**：从文本‑图像 jailbreak 到概念可达性、从文‑图混合推理到安全指示注入，均揭示当前防御的系统性短板。  
> 7. **生物信息学利用“结构化前馈”和“电子云 token 化”提升蛋白质/药物设计的可折叠性与预测精度**。  

下面对每篇论文的核心贡献、技术要点、任务场景与实验亮点进行逐一阐释，随后给出**代表性工作**、**新颖方法概括**以及**值得关注的未来方向**。

---

## Ⅱ. 论文逐条解读  

### 1. **Behavior Injection: Preparing Language Models for Reinforcement Learning**  
- **核心贡献**：提出 *behavior injection*，一种在 RL 之前的任务无关数据增广方式，向 SFT 数据中注入探索‑利用行为，使模型更易受 RL 微调收益。  
- **技术要点**：理论上定义 *RL‑informative rollout accuracy* 与 *data co‑influence* 两大条件；使用基于现有 SFT 数据的行为生成器进行增广。  
- **实验**：在两套推理基准（多个基模型）上验证，增广后模型在 RL 微调后的性能提升显著高于未增广的基线。  

### 2. **Graph‑Based Operator Learning from Limited Data on Irregular Domains (GOLA)**  
- **贡献**：面向不规则空间的算子学习框架，构建稀疏空间点的图结构并引入 **Attention‑enhanced GNN** 与 **Fourier‑based 编码器**。  
- **实验**：在 Darcy Flow、Advection、Eikonal、非线性扩散等 2D PDE 上，多采样密度下均超过 DeepONet、FNO 等基线，尤其在数据稀缺时表现更佳。  

### 3. **Hybrid Neural‑MPM for Interactive Fluid Simulations in Real‑Time**  
- **贡献**：融合数值模拟、神经物理模型与生成式控制的混合系统，实现 2D/3D 实时流体交互（延迟 11~29%）。  
- **关键技术**：使用 *fallback* 机制在必要时回到传统数值求解；引入 **diffusion‑based 控制器**（逆向建模）生成用户自由绘制的外部力场。  

### 4. **Chi‑Square Wavelet Graph Neural Networks for Heterogeneous Graph Anomaly Detection (ChiGAD)**  
- **贡献**：针对异构图异常检测引入 **Chi‑Square Filter**（受小波启发），并设计 **多图 Chi‑Square 过滤**、**交互式元图卷积** 与 **Contribution‑Informed Cross‑Entropy Loss**。  
- **实验**：在公共与工业数据集上均显著优于 SOTA，且其同构变体 **ChiGNN** 在 7 大 GAD 数据集上也表现领先。  

### 5. **Exact Expressive Power of Transformers with Padding**  
- **理论贡献**：证明带 **padding** 的 Transformer（平均硬注意力、masked‑pre‑norm）正好识别 **FO‑uniform TC⁰**；当配合 **循环深度（looping）** 时，可扩展到 **TCᵈ**，进一步到 **NC**。  
- **意义**：为 **Chain‑of‑Thought** 提供并行化可替代方案，展示 **padding + looping** 的计算复杂度提升路径。  

### 6. **Online Knowledge Distillation with Reward Guidance**  
- **贡献**：将 **偏好优化** 融入 **序列化 KD**，形成教师‑学生策略的 **min‑max** 框架，奖励模型受 **置信集约束**。  
- **细节**：奖励函数用 **Q‑value** 重写，支持 **白盒 KD**（可访问教师概率）。理论与实验均证实提升学生性能。  

### 7. **Protein Design with Dynamic Protein Vocabulary (ProDVa)**  
- **创新**：利用 **fragment encoder** 动态检索天然蛋白片段，结合 **文本编码器** 与 **蛋白语言模型**，实现 **功能描述 → 结构可折叠蛋白** 的双重约束。  
- **实验**：相比 SOTA，仅使用 0.04% 训练数据即可保持功能对齐，同时 **pLDDT>70** 的比例提升 7.38%， **PAE<10** 提升 9.6%。  

### 8. **GraSS: Scalable Data Attribution with Gradient Sparsification and Sparse Projection**  
- **贡献**：提出 **GraSS**（及其线性层专用变体 FactGraSS）通过 **梯度稀疏化** 与 **稀疏投影** 将每样本梯度存储压至 **子线性** 空间，保持影响度量的准确性。  
- **实验**：在十亿规模模型上实现最高 165% 的吞吐提升，显著降低内存开销。  

### 9. **Dynamic Optimization and Safety Indicator Injection for Jailbreaking Text‑to‑Image Models (OptJail)**  
- **贡献**：结合 **动态 Prompt 优化** 与 **多模态安全指示注入**（把 benign 视觉线索视为 RL 动作），实现对 **ShieldLM‑7B** 的 99% 绕过率。  
- **分析**：攻击通过把 prompt 投射到滤波器的 “安全区域”，但在生成模型语义空间保持不变；安全指示重定向图像检测注意力。  

### 10. **FedSKC: Federated Learning with Non‑IID Data via Structural Knowledge Collaboration**  
- **贡献**：把 **类间结构知识**（每客户端的类‑级偏好）抽取并共享，形成 **本地对比学习 + 全局偏差聚合 + 全局周期审查** 三段式框架。  
- **理论**：在非凸目标下给出收敛上界；实验显示在标签偏斜严重的联邦设定中显著提升收敛速度与全局精度。  

### 11. **AmorLIP: Efficient Language‑Image Pretraining via Amortization**  
- **创新**：对 CLIP 的 **对比学习** 计算进行 **amortization**：使用轻量网络近似昂贵的负样本构造，配合 **谱分解** 的能量模型解释。  
- **实验**：在 38 项下游任务上，零样本分类/检索均取得最高 12.24% 的相对提升，且训练成本大幅下降。  

### 12. **STRICT: Stress Test of Rendering Images Containing Text**  
- **贡献**：构建 **STRICT** 基准，系统评估扩散模型在生成可读、指令对齐文本图像时的 **最长可读长度、正确率、指令遵从率**。  
- **发现**：即使是最先进的开放/私有模型仍在长距离依赖和指令遵守上表现不足，指出 diffusion 架构的 **局部性偏置** 为根本瓶颈。  

### 13. **Automatic and Structure‑Aware Sparsification of Hybrid Neural ODEs**  
- **贡献**：提出结合 **领域图改造** 与 **数据驱动正则化** 的自动 **状态选择 + 结构优化** 流程，稀疏化混合神经 ODE（机械模型 + 神经 ODE）。  
- **实验**：在合成与真实医疗数据上，同等预测精度下实现更高稀疏度与数值稳定性，减轻过拟合风险。  

### 14. **Semi‑pessimistic Reinforcement Learning**  
- **创新**：利用大量 **未标记** 数据的 **下界奖励估计**（而非 Q‑函数下界），与任意 **模型‑自由/模型‑基** RL 方法兼容。  
- **优势**：理论上只需较宽松的假设即可保证利用未标记数据提升策略；在 **深脑刺激** 任务上展示显著优势。  

### 15. **Faithful Group Shapley Value (FGSV)**  
- **贡献**：针对 **Group Data Shapley** 的 **Shell‑company 攻击**（恶意拆分提升价值）提出防御性 **FGSV**，并给出 **近似快速算法**。  
- **实验**：在多数据集上比最新方法在计算速度与逼近误差上均领先，保证了群体层面的公平估值。  

### 16. **Tokenizing Electron Cloud in Protein‑Ligand Interaction Learning (ECBind)**  
- **创新**：把 **电子云密度** 量化为离散 **token**，通过 **结构感知 Transformer + 层次码本** 编码 3D 结合位点，随后进行 **知识蒸馏** 生成 **电子云无关** 的轻量预测模型。  
- **结果**：在多任务上 Pearson 提升 6.42%，Spearman 提升 15.58%，显著超越仅原子级特征的基线。  

### 17. **Querying Kernel Methods Suffices for Reconstructing their Training Data**  
- **理论**：证明对 **kernel regression / SVM / KDE** 等核方法的查询（不需要参数）即可在多点上重构训练数据，揭示了 **隐私泄露风险**。  

### 18. **Learn Beneficial Noise as Graph Augmentation (PiNGDA)**  
- **贡献**：从 **信息论** 视角解析噪声在 GCL 中的正向作用，设计 **Gaussian 辅助变量** 将损失转化为信息熵并学习 **pi‑noise**（拓扑 + 特征）生成器。  
- **实验**：在多图对比学习基准上相比随机边删实现更稳定、更高的表征质量。  

### 19. **Turb‑L1: Achieving Long‑term Turbulence Tracing By Tackling Spectral Bias**  
- **创新**：针对深度模型的 **光谱偏置**（倾向学习低频）提出 **Hierarchical Dynamics Synthesis** 与 **多网格** 结构，有效捕获高频涡流特征。  
- **性能**：在 2D turbulence 基准上，MSE 降低 80.3%，SSIM 提升 >9×，完整保留 **enstrophy** 谱。  

### 20. **Offline Clustering of Linear Bandits (Off‑ClusBand)**  
- **贡献**：在仅有离线、有限用户数据的情形下，提出 **Off‑C2LUB** 与 **Off‑CLUB** 两种聚类‑加速算法，解析 **数据不足导致的聚类可靠性**。  
- **实验**：在真实与合成数据上均证明在稀疏离线样本环境下仍能有效利用用户相似性提升臂选择效率。  

### 21. **Structured Reinforcement Learning for Combinatorial Decision‑Making (SRL)**  
- **创新**：在 Actor 中嵌入 **组合优化层**，采用 **Fenchel‑Young 损失** 进行端到端训练，使 Actor 实际优化 **对偶 (moment polytope) 的原始‑对偶**。  
- **实验**：在 6 种静态与动态环境（路由、排程等）中相较无结构 RL 与模仿学习提升最高 92%，收敛更快、稳定性更好。  

### 22. **RANDPOL: Parameter‑Efficient End‑to‑End Quadruped Locomotion via Randomized Policy Learning**  
- **贡献**：仅训练 **最后线性读出层**，隐藏层随机固定（基于 **随机函数近似**），大幅降低可训练参数。  
- **结果**：在 Unitree Go2 上实现与 PPO 相当的行走性能，训练时间与计算量显著下降，并成功零样本 Sim‑to‑Real 转移。  

### 23. **Distributionally Robust Deep Q‑Learning**  
- **创新**：针对 **连续状态 MDP** 的模型不确定性，将 **最坏转移** 用 **Sinkhorn 正则
