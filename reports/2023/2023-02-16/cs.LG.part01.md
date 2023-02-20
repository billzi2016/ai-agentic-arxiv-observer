# 2023-02-16 · cs.LG · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑16 cs.LG 每日研究动态报告  

**数据来源**：本日 arXiv cs.LG（机器学习）类别共 64 篇论文的标题与摘要。  
**报告原则**：全部基于摘要原文，严格不增添未出现的信息；专有名词、模型、数据集、算法名称均保留英文原词。  

---

## 一、热点方向概览  

| 方向 | 涉及论文（编号） | 研究动机 | 主要技术突破 |
|------|-------------------|----------|--------------|
| **1. 公平性、偏差与不确定性** | 4、5、12、19、23、39、20、46 | 传统公平学习假设标签完整、敏感属性已知，实际系统常出现标签审查、属性缺失或概念漂移。 | - 设计 **Individual Fairness under Uncertainty**（4）与 **Group Fairness with Uncertainty**（12）等新公平度量；<br>- **Fair Sampling over Stream (FS²)**（5）在概念漂移的在线流中实现公平重采样；<br>- **Counterfactual Fair Opportunity**（19）与 **Counterfactual Reasoning for Bias Evaluation**（23）用反事实推理检测“未知”偏差；<br>- **Shapley 值不可解释**（20）与 **边际特征归因**（39）对常用解释方法提出理论局限。 |
| **2. 图神经网络（GNN）与鲁棒性** | 7、9、10、29、57、62 | GNN 在社交推荐、网页分类等场景已广泛部署，但面临对抗攻击、缺失特征、跨任务迁移等挑战。 | - **GraphPrompt**（7）提出统一的预训练+prompt 框架，实现一次预训练支持多下游任务；<br>- **Mid‑Pass Filtering GCN (Mid‑GCN)**（9）通过中频滤波提升对抗鲁棒性；<br>- **Graph Adversarial Immunization**（10）从图结构层面“免疫”节点/边；<br>- **SGHFP**（29）利用超图与自监督引导恢复缺失节点特征；<br>- **OTM / discounted WL distance**（57）提供可微分的图距离，可用于图生成与对抗检测；<br>- **Eagle**（62）构建大规模 2D 网格流体数据集并使用 **Mesh Transformer** 推进动态图建模。 |
| **3. 大模型训练效率与系统** | 2、48、43、44、49、55 | 随着模型规模（数百亿参数）激增，训练吞吐、通信开销和能耗成为瓶颈。 | - **Slapo**（2）用调度语言将模型执行与定义解耦，实现 2.9× 单机、1.4× 多机提速；<br>- **Tensor Homomorphic Compression (THC)**（48）实现双向压缩 + in‑network aggregation，训练加速 1.3–1.5×；<br>- **Hardware‑aware (HWA) training for AIMC**（43）在模拟存算加速器上检验噪声敏感性，证明多种 DNN 可保持 iso‑accuracy；<br>- **Counting Carbon**（44）系统性量化 95 种模型的碳排放，提供碳足迹基准；<br>- **Infinite Action Contextual Bandits with Reusable Data Exhaust**（49）为上下文带宽无限的 bandit 场景提供可加权数据输出；<br>- **Quantum RL**（55）利用量子均值估计实现理论上 **O(1)** 级别的 regret，展示量子优势的可能性。 |
| **4. 低精度 / 量化 & 高效推理** | 3、32、45 | 在边缘、移动或专用硬件上，模型大小与算力受限，迫切需要新型数值格式与优化手段。 | - **Block Data Representations (BDR) & shared Microexponents (MX)**（3）提出多层次共享微指数量化，显著领先于 BFP、窄精度 FP；<br>- **ClaPIM**（32）基于混合 cross‑bar / near‑cross‑bar PIM，实现 20× F1 提升、1.8× 吞吐；<br>- **FOSI**（45）在一阶优化器外层加入二阶子空间分解，兼顾计算代价与收敛速度。 |
| **5. 数据生成、蒸馏与模型压缩** | 1、6、14、41、42 | 训练数据稀缺或模型体积过大时，生成式模型与知识蒸馏成为关键技术。 | - **TheraGAN**（1）利用 cGAN 生成 6‑通道 IMU 信号，提升 LSTM 分类器 13.27% ；<br>- **HTSK‑LLM‑DKD**（6）把高阶 TSK 作为教师，以 **Least Learning Machine based Decoupling KD** 把暗知识迁移到低阶 TSK，保持解释性；<br>- **Distillation to Probabilistic Circuits**（14）理论上证明 PC 可超越教师 DGMs，推出更高效的 **latent variable distillation** 流程；<br>- **Marich**（41）基于变分优化的查询‑高效模型抽取，在 1k‑8.5k 查询内恢复 60‑95% 原模型精度；<br>- **LEVER**（42）训练 **execution‑aware verification** 模块，对语言‑代码生成进行二次筛选，提升 4.6‑10.9% 绝对准确率。 |
| **6. 优化算法与理论** | 11、25、33、34、35、46、54、58、64 | 从局部因果发现到非光滑非凸优化，再到贝叶斯采集的二阶改进，算法层面的新颖性持续涌现。 | - **LDECC**（11）利用未遮蔽碰撞器进行局部因果结构辨识，降低对强忠实性的依赖；<br>- **Geometric Optimization Survey**（25）系统化 Riemannian 优化在 CNN、RNN、OT 等中的应用；<br>- **Acquisition Initialization for High‑Dim BO**（33）使用多启发式优化器生成 AF 初始点，显著提升 BO 表现；<br>- **Deterministic Nonsmooth Nonconvex Optimization**（34）证明维度依赖的下界并给出在 ReLU 网络上可行的 **deterministic smoothing**；<br>- **Linear Bandits with Memory**（35）提出窗口‑指数模型，给出 $O(\sqrt d\,(m+1)^{1/2+\max\{\gamma,0\}}T^{3/4})$ 的 regret；<br>- **Multicalibration via Property Elicitation**（46）将可校准性与属性可诱导性等价化，提供批量与在线算法；<br>- **Robust Expected Improvement (REI)**（54）在 BO 框架中融合对抗目标，实现更广阔的吸引域；<br>- **Hybrid Chimp‑GNDA with OBL**（58）将 Chimp 优化、正态分布搜索与对抗学习结合，显著降低聚类误差；<br>- **Gaussian Switch Sampling (GauSS)**（64）通过“遗忘次数”定义二阶信息量，提出 **GauSS** 在各种分布/架构上提升 5% 查询效率。 |
| **7. 应用型跨学科系统** | 13、15、16、17、21、22、24、28、30、31、36、37、38、40、47、50、52、53、56、60、61、63 | 涉及机器人、流体模拟、医疗预测、金融事件发现、可解释性、人机协同等，展示机器学习向垂直行业渗透的趋势。 | - **Emergent Communication of Positional Relationships**（13）让多目标语言在 MDP 中传递空间关系，展示预训练语言的迁移价值；<br>- **Temporal Stencil Modeling (TSM)**（15）将 HiPPO 序列特征与可学习差分核结合，实现 2‑D Navier‑Stokes 误差下降 19.9%；<br>- **Model‑Based Decentralized Policy Optimization (MDPO)**（16）引入潜变量函数提升多智能体协作的单代理单调改进；<br>- **π‑FNO for Hyperbolic PDEs**（17）量化弱解的泛化误差，发现误差随输入复杂度线性增长；<br>- **Singular Value Representation (SVR)**（21）把网络权重 SVD 视作谱神经元图，揭示 BN 产生的自发稀疏化；<br>- **Frugal Day‑Ahead Load Forecasting**（22）通过专家聚合实现千级变电站的低参数转移学习；<br>- **Incremental Financial Event Discovery**（24）结合半监督聚类与异常检测，自动扩展事件类型库；<br>- **Crowded‑Entrance Pushing Detection**（28）云端 EfficientNetV2B0 + 光流管线实现 87% 准确率的实时推挤检测；<br>- **Adversarial Training vs Invariance‑Based Attacks**（30）指出两类对抗训练必须并行进行，防止标签错误；<br>- **Drug Discovery KaGML Survey**（31）系统化知识增强图学习的四大类方法；<br>- **Entity‑Aware Modeling Survey**（36）归纳实体特征可得/不可得两大场景的建模技术；<br>- **Bayesian Determinant Minimization**（37）把结构化矩阵分解视为贝叶斯推断，提供参数选取新视角；<br>- **Contextual Newsvendor Regret Analysis**（38）用最优线搜索精确求解 WERM 下的最坏情形 regret；<br>- **Assistive Document Matching**（40）发现通用黑箱解释会降低用户准确率，定制化辅助信息才有效；<br>- **Federated Learning as Network‑Effects Game**（47）首次用博弈论建模客户端加入动机，给出均衡与激励机制；<br>- **Dual RL**（50）把离线 RL 与模仿学习统一到对偶形式，提出 **ReCOIL** 与 **f‑DVL** 两个新算法；<br>- **CTMC Parameter Estimation via MM**（52）针对 Prism 模型提供基于 MM 的最大似然估计；<br>- **XAI for COVID‑19 Mortality Disparities**（53）通过 SHAP 与 LIME 对比验证特征解释的一致性；<br>- **SplitOut**（56）利用异常检测即插即用检测 Split Learning 中的训练劫持；<br>- **TIP‑GAN**（60）使用多生成器 GAN 探索气候模型参数，成功触发 AMOC 崩溃预测；<br>- **Adaptive Federated Learning (AMA)**（61）通过历史模型混合与特征提取器共享缓解异构数据/网络；<br>- **GLUECons**（63）提供统一的约束学习基准，推动知识‑约束融合的系统评估。 |

---

## 二、代表性工作深度剖析  

### 1. 公平性与不确定性  
- **Individual Fairness under Uncertainty (4)**  
  - **核心贡献**：提出不依赖标签完整性的“个体公平度量”，通过在排序视角下对相似个体施加相似待遇，摆脱传统 Lipschitz 条件。  
  - **方法亮点**：通过 **Monte‑Carlo** 采样估计不确定标签分布，在四个真实数据集上实现更低歧视率且预测性能几乎不受影响。  

- **Group Fairness with Uncertainty (12)**  
  - **核心贡献**：基于 **Gaussian 分析** 构造 **鲁棒二次约束二次规划**，在敏感属性噪声/缺失时仍能保证公平度量（独立性、分离性）。  
  - **实验**：在分类与回归任务上使用 **bootstrap** 采样提升目标公平水平，验证对离散/连续敏感属性均有效。  

- **Fair Sampling over Stream (FS²) (5)**  
  - **核心贡献**：在概念漂移的 **Streaming ML** 环境中，实现 **公平重采样**；首次提出 **Fairness‑Bonded Utility (FBU)** 统一衡量性能‑公平权衡。  
  - **实验**：与现有在线公平方法相比，FBU 指标提升显著，且在概念漂移情形下保持较低延迟。  

- **Counterfactual Fair Opportunity (19) & Counterfactual Reasoning for Bias Evaluation (23)**  
  - **核心贡献**：定义 **counterfactual equal‑opportunity**，通过生成反事实样本并检测敏感属性变化来度量隐藏偏差。  
  - **实验**：在三大公开数据集上均能揭露传统模型与去偏模型的潜在不公平行为。  

- **Shapley 值不适用于解释 (20)** 与 **边际特征归因 (39)**  
  - **理论发现**：构造特例证明 **Shapley** 可能把不相关特征误判为重要；对比 **TreeSHAP** 与 **边际 Shapley** 在同一模型上出现特征排序不一致。  
  - **实际意义**：提示解释工具在实际部署前需进行严格验证，尤其在监管环境下。  

### 2. 图神经网络的统一预训练与对抗鲁棒  
- **GraphPrompt (7)**  
  - **创新点**：引入 **learnable prompt**，将预训练任务和下游任务映射至同一 **task template**，实现 **prompt‑tuning** 替代全模型微调。  
  - **实验**：在 5 公开数据集（包括节点分类、链接预测）上均取得或超过细调基线的表现。  

- **Mid‑
