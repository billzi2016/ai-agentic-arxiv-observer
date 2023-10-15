# 2023-10-11 · cs.LG · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑11 cs.LG 每日研究动态报告  

**数据来源**：本日 cs.LG（机器学习）板块的 80 篇技术预印本（标题 + 摘要）。  
**撰写原则**：全部依据摘要原文，仅在必要时对技术细节进行澄清解释；所有模型、数据集、方法名称均保留英文原词；尽量覆盖每篇论文的核心贡献、方法特点、实验场景和应用方向；同一研究方向的论文先归纳共性，再逐篇点出差异和亮点；报告面向科研人员，也兼顾非专业读者的可读性。

---

## Ⅰ. 本日热点研究方向概览  

| 方向 | 关键技术/概念 | 主要挑战 | 代表性新颖点 |
|------|----------------|----------|--------------|
| **强化学习（RL）与安全/离线评估** | Off‑Policy Evaluation (OPE)、Robust Safe RL、Policy‑Iteration‑Newton 等 | 1）人类反馈稀疏且受多因素影响，传统 OPE 难以估计；2）外部扰动导致安全约束难以保证；3）正则化策略迭代的收敛理论缺失 | • OPEHF 用“即时人类奖励 (IHR) 重构”+潜在状态动态空间正则化；<br>• 通过零和博弈把 Hamilton‑Jacobi 可达性引入安全 RL，给出最大全局稳健不变集的单调收敛证明；<br>• 将正则化策略迭代等价于 Newton‑Raphson 方法，首次给出全局线性和局部二次收敛率的精确分析。 |
| **联邦学习（FL）与分布式学习** | 非 IID 客户、非参与客户端、长尾分布、车联网、医学影像隐私 | 1）训练数据分布差异导致模型在未参与或弱网络的客户端上泛化差；2）长尾类别与隐私约束使梯度聚合难以平衡；3）通信成本与能耗在实时感知场景中成为瓶颈 | • 基于信息熵的理论框架量化非参与客户端的泛化误差，并提出加权聚合 + 客户端选择策略；<br>• RaftFed 通过轻量化的分层聚合和鲁棒的非 IID 处理提升车联网协同感知；<br>• Fed‑GraB 引入 Self‑adjusting Gradient Balancer（SGB）+ Direct Prior Analyzer，实现联邦长尾学习的梯度自适应重加权；<br>• SCFL 将采样时间纳入能耗‑精度‑泛化的多目标优化，采用软 Actor‑Critic (A2C‑EI) 实现 85% 能耗削减。 |
| **生成模型与扩散（Diffusion）** | Riemannian Diffusion、Phase‑Space Bridge、Efficient Samplers、Diffusion‑行为正则化 | 1）在非欧几里得流形上进行高效生成仍需昂贵的热核近似；2）传统扩散采样步骤多（几十‑上百），导致实时推理受限；3）离线 RL 中行为分布的高维建模需要兼顾采样速度与分布忠实度 | • Riemannian Diffusion Mixture 通过在流形上构造桥过程混合，实现无需热核估计的可微分生成；<br>• Phase‑Space Stochastic Bridges 结合位置+速度的相空间动力学，在极少 NFEs 条件下即可生成高质量图像；<br>• Conjugate 与 Splitting 两类积分器提供“逼近逆扩散”的高速采样框架，混合方案在 CIFAR‑10 只用 100 NFE 达到 FID≈2.1 的记录；<br>• Score‑Regularized Policy Optimization 通过行为模型的得分函数在离线 RL 中实现 25× 采样加速。 |
| **大模型（LLM / Foundation Models）安全、风险与新任务** | 社会技术风险、风险感知的统计检验、In‑Context Unlearning、Tabular 生成、时间序列零样本预测 | 1）大模型在指令偏离、毒性输出等方面的风险缺乏量化框架；2）“被遗忘”要求在仅查询访问的情况下实现；3）如何把 LLM 的强大语言能力迁移到结构化 Tabular、时间序列等非语言任务 | • 用“第一/二阶随机占优”构建风险度量的相对检验框架，借鉴金融组合优化实现 LLM 风险感知与模型选取；<br>• In‑Context Unlearning 通过在推理时给出错误标签的上下文来擦除特定训练实例，无需参数更新；<br>• GTL 将 LLM 预训练的提示、原位学习能力直接迁移到大规模 Tabular 任务，实现 0‑shot、in‑context 学习并在部分任务上媲美 GPT‑4；<br>• Large Language Models 作为零样本时间序列预测器（Zero‑Shot TSF），利用数字化 tokenization 与多模态 side‑information 实现与专用模型竞争的预测质量。 |
| **图神经网络（GNN）与结构化学习** | GAT 梯度平衡、非回溯消息传递、表达能力分析、图 Transformer、跨域迁移 | 1）深层 GAT 参数更新缓慢导致性能退化；2）传统消息传递会产生回溯冗余，限制长程依赖捕获；3）跨域图属性差异导致预训练模型迁移困难 | • 提出 GAT 梯度守恒律，并给出平衡初始化方案，使深层 GAT 可训练且收敛更快；<br>• NBA‑GNN 通过“非回溯”更新削弱信息重复，理论上缓解 over‑squashing 并在长程基准上取得领先；<br>• GraphControl 以 ControlNet 思想为灵感，加入条件输入实现通用图预训练模型的领域转移，提升 1.4‑3× 性能；<br>• 通过对随机特征的正交矩阵形式进行显式误差分析，证明 Orthogonal Random Features 实际近似的是 Bessel kernel，而非 Gaussian kernel。 |
| **可解释性、隐私与安全攻击** | Membership Inference, Data Poisoning, Model‑Based Explainability | 1）隐私攻击在语言分类、医疗图像等场景仍能显著削弱模型准确性；2）现有解释技术多聚焦模型评估，缺少对决策过程的系统解释 | • 使用集成攻击框架在不同数据子集上训练多个专用攻击模型，实现对语言分类模型的更高成功率；<br>• AOC 通过离线数据语料库构建“决策语料”并在低数据情境下给出可审计的控制策略；<br>• 直接 Logit Attribution 在 4‑层 Transformer 中暴露“记忆管理”导致的特征抹除现象，提醒解释方法需考虑层间信息消除。 |
| **其他新兴方向** | 软硬件协同优化（TinyML NAS）、神经排序网络、医学图像局部分割、蛋白质口袋预训练、时间序列极端事件建模等 | 1）边缘设备对模型体积、延迟、功耗的严格限制；2）排序、分割等传统算法在高维、视觉输入下需要可微分实现；3）极端值（如暴雨）在时间序列中极少出现，需专门建模 | • 多约束 NAS 在单次搜索中同时满足内存 87.4% 与延迟 54.2% 的压缩目标；<br>• Generalized Neural Sorting Networks 引入误差‑自由可微分 swap 函数并配合 permutation‑equivariant Transformer，实现对图像碎片等抽象输入的排序；<br>• SAM‑OCTA 通过 LoRA 微调 Segment‑Anything，使用点提示实现 OCTA 局部血管、动脉‑静脉分割，取得 RV/FAZ 任务的 SOTA；<br>• ProFSA 通过对蛋白质结构进行 5M+ 伪配体‑口袋对的对比预训练，大幅提升药物口袋可药性、匹配与亲和力预测；<br>• DEMMA 将 Hurdle‑GP 混合分布与 Attention‑LSTM Auto‑Encoder 结合，对极端降雨进行专门建模，显著提升极值预测。 |

---

## Ⅱ. 代表性工作深度解读  

### 1. **Off‑Policy Evaluation for Human Feedback（OPEHF）**  
- **问题**：在医疗等高风险领域仅能离线收集有限的“人类反馈” (HF) 数据，传统 OPE 专注于环境奖励，难以估计稀疏且多因子的 HF。  
- **核心创新**：提出 **Immediate Human Reward (IHR) 重构**：先使用环境动力学的潜在空间（通过状态转移的隐变量）正则化人类奖励的估计；随后在该潜在空间中恢复稀疏 HF。  
- **实验**：在 **适应性体内神经刺激**、**智能辅导系统**、以及 **视觉问答 (Visual Q&A)** 三个真实或模拟环境上均显著提升 HF 估计精度，优于直接套用现有 OPE 变体。  
- **实际意义**：为离线安全评估提供了一套可复用的框架，降低了在临床、教育等场景中在线实验的风险。  

### 2. **Risk‑Aware Benchmarking of Large Language Models**  
- **问题**：当前 LLM 评估多聚焦于准确性，缺少系统的 **风险**（指令漂移、毒性输出）度量与统计显著性。  
- **方法**：构建 **分布式相对检验**，基于 **一阶、二阶随机占优**，将模型的多指标表现视作金融资产组合，利用 **均值‑风险模型** 进行排序。  
- **理论支撑**：通过中心极限定理与 bootstrap 方差估计，证明检验的显著性可在大样本极限下得到保证。  
- **结果**：对若干主流 LLM（包括 GPT‑3、LLaMA‑2）在指令漂移和毒性指标上进行量化比较，提供了可复现且可扩展的风险评估基准。  

### 3. **Imitation Learning from Purified Demonstrations**  
- **背景**：真实世界的演示往往不完美，传统模仿学习需要一定比例的最优演示才能保证性能。  
- **技术路线**：借鉴 **Diffusion Model**，先对不完美演示施加 **正向噪声扩散**（平滑噪声），再通过 **逆向生成过程** 恢复潜在的最优轨迹。提供理论上 **purified 与最优示例的距离上界**。  
- **实验平台**：MuJoCo、RoboSuite——在多任务、不同噪声水平下均显著提升了模仿学习的成功率。  

### 4. **Robust Safe Reinforcement Learning under Adversarial Disturbances**  
- **核心**：在 **Hamilton‑Jacobi 可达性** 框架下，将安全价值函数转化为 **两人零和博弈**：控制器 (protagonist) 与外部扰动 (adversary)。  
- **算法**：**政策迭代** 求解 **稳健不变集合 (robust invariant set)**，并将该集合嵌入约束 RL 中，实现 **安全约束的硬约束**。  
- **理论**：证明该迭代对最大稳健不变集合 **单调收敛**。  
- **实验**：在经典控制任务（CartPole、MountainCar 等）中，在最坏扰动下实现 **零约束违例**，且在无扰动情形下性能与基线持平。  

### 5. **Bridging the Gap between Newton‑Raphson Method and Regularized Policy Iteration**  
- **发现**：当正则化的 Bellman 方程使用 **强凸函数** 平滑时，**正则化策略迭代 (RPI)** 与 **Newton‑Raphson** 完全等价。  
- **收敛分析**：① 全局线性收敛速率为折扣因子 \(\gamma\)；② 进入最优值局部区域后实现 **二次收敛**。  
- **扩展**：对 **有限步策略评估** 的 RPI 给出 **不完整 Newton** 的等价性，收敛速率提升为 \(\gamma^{M}\)（\(M\) 为评估步数）。  
- **意义**：为正则化 RL（如 Soft‑Actor‑Critic）提供了统一的收敛理论，指明了调节评价步数的实用指南。  

### 6. **Generative Modeling on Manifolds Through Mixture of Riemannian Diffusion Processes**  
- **挑战**：在 **Riemannian 流形** 上的生成模型往往依赖 **热核** 近似或高昂的散度计算，难以扩展。  
- **方案**：构建 **Riemannian Diffusion Mixture**：直接在流形上定义若干 **桥过程 (bridge process)** 的混合，不需要显式热核。  
- **几何解释**：漂移方向为数据点切向量的加权均值，引导扩散向真实数据分布靠拢。  
- **实验**：在多种非欧几何空间（如球面、超球面、SPD 矩阵空间）上，显著降低 **训练模拟步数**，并取得 **领先的生成质量**。  

### 7. **NAS for TinyIoT Devices with Multiple Hardware Constraints**  
- **目标**：在一次 **可微分 NAS** 中同时满足 **内存** 与 **延迟** 两大约束，适配低功耗 IoT 端。  
- **创新**：在微分搜索目标中加入 **双约束正则化**（memory、latency），使用 **单轮搜索** 即可得到满足两约束的网络。  
- **结果**：在 **MLPerf Tiny**、**Tiny ImageNet** 等基准上，实现 **87.4%** 的内存压缩、**54.2%** 的延迟压缩，同时保持与手工调优模型相当的准确率。  

### 8. **Sharpness‑Aware Minimization (SAM) 解释**  
- **理论突破**：针对两层卷积 ReLU 网络和特定数据模型，证明 **SAM** 能在 **噪声学习的早期阶段** 抑制噪声特征的学习，从而提升泛化。  
- **实验**：在合成与真实数据集上验证理论预测，显示 SAM 在有标签噪声时仍保持较高的测试性能。  

### 9. **Graph Neural Network 结构与训练动力学**  
- **GAT 失衡现象**：通过梯度流守恒律发现 **标准初始化** 的 GAT 大量参数在训练期间几乎不变化，深层
