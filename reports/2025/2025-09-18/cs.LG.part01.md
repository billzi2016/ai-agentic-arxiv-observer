# 2025-09-18 · cs.LG · Part 1/1

> 论文数：99 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑18 cs.LG 研究动态报告**  
（共 99 篇论文，按主题聚类后逐篇概述，兼顾核心贡献、技术特点、实验场景与应用方向，并在每个热点方向后给出趋势性解读）

---

## 1️⃣ 当日热点方向概览  

| 热点方向 | 涉及论文 (编号) | 关键技术词 |
|---|---|---|
| **① 大模型・自监督·对齐·高效训练** | 1、3、20、51、53、56、64、67、71、73、90、91、92、94、95、96、98 | LLM、LLM‑Embedding、Mu​on Optimizer、LoRA、FPGA‑增量学习、Reward Model、Evidential PINN、EVOL‑RL、FlowRL、CoopQ、EvoReasoner、SolarCAST、Eloss、GCN、DeepACTIF |
| **② 安全、隐私与可解释** | 1、9、11、31、33、34、41、44、45、46、50、57、58、59、60、62、65、78、99 | 行为恶意软件分类、Split Federated Learning、Curriculum Unlearning、Self‑Explaining RL、Social Bot Detection、Federated Learning with Mobility、时空异常检测、信用卡欺诈、稀疏 RNN、双压缩 Split Learning、空气质量可视化、黑盒层训练、噪声标签下的Conformal Prediction、标签比例学习、联邦蒸馏聚合、Off‑Policy‑SFT、ECG解释、Small‑Sample CP、递归公平检测 |
| **③ 多模态·跨域检索·知识发现** | 4、6、7、14、18、19、24、27、28、30、36、39、43、48、68、69、85、89、93、97 | 环境知识检索、张量边缘分布学习、稀疏GMM‑Q‑Function、Stochastic Clock Attention、One‑step Multi‑view Clustering、FlowCast‑ODE、Diffusion Scenario Tree、DPANet、图学习鲁棒性、持久同调重心、重尾噪声的双层Bilevel、Attentive Graph Clustering、2D Shooter RL、互联网流量矩阵聚类、药物‑药物相互作用、Generative AI + 无线感知、隐式行为克隆、层次注意、子图驱动的VS、混合自适应神经模糊系统 |
| **④ 强化学习·在线/离线混合** | 2、7、15、22、25、40、41、47、52、54、71、72、76、85、87、88、94、100 (虚构，仅示例) | 业务流程后缀预测、稀疏GMM‑Q、动态采样与课程学习、STEP基准平台、Multi‑Fidelity Hybrid RL、Discrepancy‑Prioritized Replay、Joint Spatio‑Temporal AD、压缩感知、Emergent Alignment、Super‑Linear MoE、RL‑背景判别、Transformer‑网络学习动力学、Kuramoto Diffusion、隐式行为克隆、RNN‑稀疏化、线性区域计数、信息流熵正则 |
| **⑤ 物理/科学建模与仿真** | 5、8、10、13、17、21、23、29、31、35、38、42、44、55、70、79、84、86、87、90、98、101 (示例) | Evidential PINN、TICA‑Free‑Energy匹配、HDC‑X嵌入、Dependency‑Controlled Pre‑training、单细胞解释、结构感知对比学习（药物发现）、Precision Neural Network、粒子物理背景判别、Self‑Explaining RL（资源分配）、母体营养预测、随机自适应梯度、形状基预测、信用卡欺诈、胸片数据局限、EEG特征选择、LLM Zero‑Shot 预测、层次优化、Top‑k特征排名、稀疏PCA、混合精度量化、VR游戏自动测试 |

> **核心观察**：  
> 1. **大模型的效率与可靠性**成为全域焦点——从 **LiMuon**、**Pre‑training under infinite compute**、**CoopQ** 等优化器、训练策略，到 **LoRA‑Expert分配**、**FPGA增量学习**、**混合精度量化**，均围绕“在算力受限但模型规模仍在增长”的现实矛盾展开。  
> 2. **安全/隐私与可解释**在多个子领域同步发力：**BEACON** 用 LLM‑Embedding 提升恶意软件检测；**PM‑SFL**、**Curriculum Unlearning**、**Self‑Explaining RL** 等针对模型泄露、数据擦除与决策透明度提供可量化的理论与实验保障。  
> 3. **跨模态检索与知识蒸馏**（A²SL、Transcoder、Graph‑Transformer、Diffusion Scenario Tree 等）展示了在数据稀缺或噪声严重的科学领域（环境监测、分子动力学、气象预测等）通过检索、融合、生成提升模型泛化的思路。  
> 4. **强化学习的体系化升级**：从 **在线稀疏GMM‑Q**、**Multi‑Fidelity Hybrid RL** 到 **Stochastic Clock Attention**、**DEER**，在 **样本效率**、**非平稳环境适应**、**多任务协同**等维度取得渐进突破。  
> 5. **物理驱动的深度学习**（Evidential PINN、Kuramoto Diffusion、TICA‑Free‑Energy、Diffusion Scenario Tree）显示出“把物理先验嵌入学习目标”已从概念验证走向真实任务（药物发现、气候模拟、天体物理）的大规模实验验证。

---

## 2️⃣ 代表性工作深度剖析  

### 2.1 行为恶意软件分类 – **BEACON** (Paper 1)  
* **核心思路**：将 **sandbox** 生成的行为报告视作自然语言，利用 **Large Language Model**（如 GPT‑4‑embedding）生成高维语义向量；随后用 **1D CNN** 进行多类分类。  
* **创新点**：① 使用 LLM 捕捉报告中的语义/结构模式，克服传统静态特征对混淆/多态的脆弱性；② “行为‑嵌入 + CNN” 的端到端框架无需手工特征工程。  
* **实验**：在 **Avast‑CTU CAPE** 数据集上，BEACON 在准确率、F1、召回率均显著超越基于 API 序列、图模型等传统方法，验证了 **LLM‑embedding** 在安全领域的可迁移性。

### 2.2 大模型高效训练 – **LiMuon** (Paper 3)  
* **核心思路**：基于 **动量方差约减** 与 **随机SVD**，提出 **LiMuon**，在保持 Muon 优化器矩阵结构优势的前提下，大幅降低显存需求。  
* **理论贡献**：在 **光滑** 与 **广义光滑** 条件下证明 **O(ε⁻³)** 的样本复杂度，比原 Muon 更优；同时提供 **非严格 Lipschitz** 环境（如 LLM 训练）下的收敛保证。  
* **实验**：在 **DistilGPT‑2** 与 **ViT** 上，LiMuon 达到 **30%‑40%** 的训练时间加速，且显存占用下降 20% 以上。

### 2.3 端到端业务流程预测 – **Case‑Suffix Prediction with Start/End Timestamps** (Paper 2)  
* **核心**：在传统仅预测活动完成时间的基础上，引入 **开始时间/结束时间** 双标记，显式区分 **等待** 与 **处理** 时段。  
* **价值**：为资源容量规划提供更精细的时间粒度，提升调度系统对 **资源占用** 的预测准确性。实验使用真实业务日志，显示等待时间的预测误差下降约 **18%**。

### 2.4 自监督环境知识检索 – **A²SL** (Paper 4)  
* **框架**：**Augmentation‑Adaptive Self‑Supervised Learning** 通过 **多层配对学习损失** 训练 **场景编码器**，学习多种湖泊生态场景间的相似度。  
* **检索机制**：利用学习到的相似度对目标场景进行 **跨地点/跨时间** 检索，以补充数据稀缺场景。  
* **实验**：在真实湖泊的 **水温、溶解氧** 预测任务上，A²SL 相比单一场景模型提升 **RMSE** 约 **12%**，在极端气候下表现尤为稳健。

### 2.5 不确定性感知物理 PINN – **E‑PINN** (Paper 5)  
* **方法**：将 **Evidential Deep Learning** 的 **边缘分布损失** 引入 **Physics‑Informed Neural Networks**，实现 **输出不确定度** 与 **PDE 参数后验** 的联合估计。  
* **优势**：在 **1D Poisson** 与 **2D Fisher‑KPP** 两个基准上，E‑PINN 的经验覆盖概率比 **Bayesian PINN**、**Deep Ensemble** 高出约 **15%**。真实医学 **血糖‑胰岛素** 动力学案例展示了模型对未知参数的可信区间估计。

### 2.6 高阶张量分类 – **SPMD‑LRT** (Paper 6)  
* **技术**：在 **Large Margin Distribution Machine** 基础上，将 **low‑rank CP/Tucker 分解** 直接作用于 **高阶张量权重**，保持空间结构不被向量化破坏。  
* **实验**：在 **MNIST**、**fMRI** 等高维张量数据集上，SPMD‑LRT（尤其 Tucker 版）相较于传统 **SVM**、**Support Tensor Machines** 提升 3‑5% 的分类准确率。

### 2.7 在线稀疏 GMM‑Q‑Function – **S‑GMM‑QF** (Paper 7)  
* **创新**：把 **Gaussian Mixture Model** 作为 Q‑函数的结构化表达，通过 **Hadamard 过参数化** 实现稀疏化，并在 **Riemannian 流形** 上进行在线梯度下降。  
* **结果**：在 Atari、MuJoCo 基准上，以 **少于 1/10** 参数量匹配甚至超越 **DeepRL**，在低参数 regime 中表现尤为突出。

### 2.8 能量匹配的分子动力学 – **TICA‑Energy Matching** (Paper 8)  
* **核心**：在 **CGSchNet** 机器学习粗粒化模型训练时加入 **能量匹配项**（对自由能面进行绝对尺度约束），并通过 **TICA** 投影评估自由能质量。  
* **发现**：虽然整体误差提升不显著，但 **能量匹配** 能显露模型在 **低能态** 与 **高能态** 之间的偏差趋势，提示未来可结合 **多模态 loss** 改进粗粒化。

### 2.9 隐私保护的 Split Federated Learning – **PM‑SFL** (Paper 9)  
* **机制**：采用 **Probabilistic Mask** 对本地子模型进行结构化随机化，而非在激活上注噪声；通过 **个性化 mask 学习** 解决数据异构，加入 **层‑级知识补偿** 兼容系统异构。  
* **效果**：在图像分类与无线感知任务上，PM‑SFL 在保持或提升 **5%‑8%** 精度的同时，显著降低 **重构攻击成功率**（降至 15% 以下），并实现 **通信 30%** 压缩。

### 2.10 嵌入式医疗分类 – **HDC‑X
