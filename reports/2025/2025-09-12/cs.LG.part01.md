# 2025-09-12 · cs.LG · Part 1/1

> 论文数：61 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑12 cs.LG 每日研究动态报告**  
（共 61 篇论文，全文依据摘要撰写，未对未出现的信息进行推断）

---

## 1. 本日热点研究方向概览  

| 序号 | 主题方向 | 关联论文（编号） |
|------|----------|-------------------|
| **A. 长尾/半监督学习与基础模型微调** | LoFT 系列、Tabular Foundation 模型、Tabular 生成、Uncertainty‑aware TabPFN | 1、6、14 |
| **B. 联邦学习、隐私与通信压缩** | FedRP、FedBiF、Fed‑BiF、Cost‑Free Personalization、Federated GestaltMatcher、Fed‑RP、Fed‑BiF、Fed‑BiF、Fed‑RP、Federated Multi‑Agent RL、Randomness & Signal Propagation (PINNs) 相关的隐私讨论 | 13、18、16、44、19 |
| **C. 高效 Transformer 与 Edge 场景** | Adaptive Token Merging、Multipole Semantic Attention、MuSe、Run‑time监控、Scalify、Kalman Bayesian Transformer、Local SGD 外部优化 | 5、37、38、50、51、39 |
| **D. 组合/多臂带约束的在线学习** | Multi‑Play Combinatorial Semi‑Bandit、CDQAC（离线调度 RL）、Goal‑Reaching Multi‑Agent、Inpainting‑Guided Policy Optimization | 2、28、46、36 |
| **E. 科学机器学习 / 物理仿真** | SciML Agents、Neural Scaling Laws for Deep Regression、IDEA、PFA Symbolic Network、ARMA Block、P3D、Functional Rectified Flow、Physics‑informed Sensor Coverage、Randomness & Signal Propagation (PINNs) | 3、8、9、12、30、22、34、31、61 |
| **F. 多模态 / 语言模型新方法** | DyKen‑Hyena、Test‑Time Warmup、HalluField、Multipole Semantic Attention、IGPO、LLM Agents for ODEs、LLM Fusion for Activity Recognition、CrunchLLM、LLM Hallucination Detection | 4、45、55、37、36、3、53、52、55 |
| **G. 可解释性、符号回归与结构学习** | SMoE‑VAE、Symbolic Feedforward PFA、Sparse Coding 2‑Way、Intrinsic Dimension Autoencoder、KAN‑SR、Interpretable System ID、GraphCSVAE、Dataset Condensation (Discrepancy view) | 10、12、11、9、15、43、29、32 |
| **H. 领域应用驱动的模型** | 服务器能耗估计、疲劳寿命预测、离子液体属性、糖尿病诊断、欺诈检测、地铁客流预测、能源交易（Proof of AutoML）等 | 7、24、26、44、59、60、27 |
| **I. 统计/优化理论** | Hidden Width of ResNets、Margin‑Variance Ensemble、Optimal Multimarginal Schrödinger Bridge、Bid Shading、Vendi Information Gain、Least‑Ambiguous Multi‑Label、Bid Shading、Ensemble Margin‑Variance、Outer Optimizer in Local SGD、Hadamard‑Riemannian Optimization | 21、23、42、49、35、48、49、23、39、21 |

> **总体趋势**：  
> 1. **基础模型微调**已成为长尾/半监督学习、表格数据、医药预测等任务的主流手段。  
> 2. **联邦学习与隐私保护**在不同层面（随机投影、位冻结、贝叶斯投影、跨域特征）持续深化，且兼顾通信压缩。  
> 3. **高效 Transformer**技术（自适应 token 合并、稀疏/聚类注意力）显著降低边缘推理成本，并在安全/隐私审计场景表现出额外优势。  
> 4. **科学机器学习**转向“让 LLM 写求解器”或“让神经网络模拟符号系统”，凸显数值算法与深度学习的协同。  
> 5. **LLM 可信性**（Hallucination Detection、Prompt Injection、Test‑time Warmup）和 **多模态融合**（DyKen‑Hyena、IGPO）仍是热点。  

---

## 2. 代表性工作深度解读（按方向）

### 2.1 长尾/半监督学习与基础模型微调  
| 论文 | 核心贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **1 LoFT**（LoFT / LoFT‑OW） | ① 通过**理论**证明使用 foundation model 能显著降低假设复杂度、紧束泛化上限，进而最小化 Balanced Posterior Error (BPE)。 ② 提出 **参数高效微调** 框架 LoFT，支持 **开放世界**（含 OOD 样本）场景的 LT‑SSL。 | - 利用 foundation model 的 **特征紧凑性** 压缩 outlier 接受区（几何鲁棒性）。  - LoFT‑OW 通过 **判别增强** 处理 OOD 样本。  - 参数高效微调采用 **Adapter / LoRA** 类技术（细节未在摘要中给出）。 | 在多个公开 LT‑SSL 基准（未列出具体数据集）上 **表现领先**，代码已开源。 |
| **6 ReFine** | 在 **极少参考数据**（低数据量）情形下实现高质量 Tabular 数据生成。 | - 从可解释模型中抽取 **if‑then 规则**，嵌入 LLM Prompt，引导生成符合领域特征的样本。  - 双粒度过滤：抑制过采样、保留稀有但信息量大的样本。 | 在若干回归和分类基准上，实现 **R² 提升 0.44**、**F1 提升 10%**（相对） 的显著增益。 |
| **14 Uncertainty‑Aware Tabular Prediction** | 将 **Variational Bayesian Last Layers (VBLL)** 与 **TabPFN**（tabular foundation transformer）结合，评估 **不确定性校准** 在医疗数据上的表现。 | - VBLL 为轻量级变分层，理论上提升不确定性估计。  - 实验对比原始 TabPFN 与 VBLL‑增强版。 | 在 3 个医学表格基准上，**原始 TabPFN 仍在不确定性校准上更优**（出乎意料），提示 VBLL 在此类 foundation model 中的局限。 |

**共性**：均围绕 **“少数据+高质量生成/推断”** 展开，分别从 **微调、Prompt‑引导、后验层** 三个角度出发，体现出 **基础模型 + 轻量适配** 的趋势。

### 2.2 联邦学习、隐私与通信压缩  
| 论文 | 核心贡献 | 方法要点 | 实验 |
|------|----------|----------|------|
| **13 FedRP** | 将 **随机投影** 与 **ADMM** 结合，实现 **差分隐私**（$(\epsilon,\delta)$）且 **通信成本** 极低的联邦学习。 | - 客户端在发送参数前先做随机投影降维，既减噪又压缩通信。  - ADMM 负责在投影空间上进行全局优化。 | 与传统差分隐私 FL 与 FedADMM 对比，在 **模型精度、隐私、通信** 三方面均占优。 |
| **18 FedBiF** | **位冻结**（Bits Freezing）机制，在本地训练期间直接学习 **量化** 参数。 | - 服务器下发 **多位量化** 参数；每轮客户端只更新 **单个位**，其余位冻结。  - 只需 **1 bpp**（上行）和 **3 bpp**（下行）即可接近 FedAvg 精度。 | 5 个常用数据集（IID / Non‑IID）实验表明 **通信极度压缩** 且 **模型稀疏化**。 |
| **16 Cost‑Free Personalization** | 在 **贝叶斯联邦学习** 中，引入 **信息几何投影** 将全局模型投影到局部模型邻域，实现 **无额外成本** 的个性化。 | - 投影等价于在统计流形上求 **Barycenter**，可得封闭解。  - 与 **IVON** 优化器配合，实现高效变分推断。 | 在数据分布异构的实验中，展示 **全局/局部性能平衡**，计算开销几乎不增加。 |
| **44 Federated GestaltMatcher** | 将 **跨机构水平联邦学习** 应用于 **罕见遗传综合征** 面部图像诊断，保持 **>90 %** 的中心化性能。 | - 横向联邦框架共享 **特征提取器**，不共享原始图像。  - **隐私保护的核矩阵** 计算实现症候推断。 | 在真实医院数据集上验证，抗 **数据分片** 与 **分布不均** 的鲁棒性。 |
| **19 Fed‑MARL (6G Edge)** | 将 **联邦多智能体强化学习** 与 **隐私安全聚合**（椭圆曲线 Diffie‑Hellman）相结合，面向 **能源感知、时延敏感** 的 6G 边缘资源管理。 | - 每个边缘设备运行 **Deep Recurrent Q‑Network** 学习任务卸载、频谱接入等决策。  - 多目标奖励融合 **延迟、能效、频谱效率、 fairness**。 | 与中心化 MARL、启发式基准对比，显著提升 **任务成功率、延迟、能效**，并保证隐私。 |
| **27 Proof of AutoML** | 将 **AutoML 选出的回归模型**（如 Random Forest、Extra Trees）用于 **区块链能源交易** 中 **随机 nonce** 生成，提升 **不可预测性**。 | - 评估 5 种 AutoML 模型在 **随机性指标**（依赖度、熵）上的表现。  - 随机性最高的模型可直接作为 **nonce** 产生器。 | 在 9 k 样本数据上，树模型几乎 **100 %** 随机性，证明其在 **灾后区块链** 中的实用性。 |
| **50 Scalify** | 为 **大规模分布式机器学习框架**（如 Llama‑3.1‑405B）提供 **计算图等价验证**，揭露 **silent bugs**。 | - 基于 **等价饱和（equality saturation）**、**Datalog** 推理。  - 采用 **并行重写、层记忆** 等技术实现 **分钟级** 验证。 | 在 Amazon 生产框架中发现 **5 起未知 bug**，验证了该方法的实用价值。 |

**共性**：**压缩 + 隐私** 是核心驱动力，使用 **随机投影、位冻结、几何投影、模型噪声** 等手段实现 **通信/计算效率提升** 与 **差分隐私/安全聚合** 的双赢。

### 2.3 高效 Transformer 与边缘推理  
| 论文 | 亮点 | 方法 | 关键实验 |
|------|------|------|----------|
| **5 Adaptive Token Merging** | **训练‑无**、**数据‑自适应** 的 token 合并机制，对每层相似度阈值做决策。 | - 将 **多目标贝叶斯优化** 用于寻找 **准确率、计算、通信** 的 Pareto 前沿。  - 依据输入冗余动态决定合并比例。 | 在 ImageNet 上 **准确率不降**，FLOPs 减少 30 %，通信降至 20 %；VQA 任务亦保持 **LLaVA** 的效果，仅 1/3 计算、1/10 带宽。 |
| **37 Multipole Semantic Attention (MuSe)** | 为 **64k 长序列** 预训练提供 **36 % 加速**，且 **无结构改动**。 | - **查询‑键聚类**，为每个查询生成 **特定摘要**（相当于稀疏表示）。  - 与 **Llama 3.1‑8B / 3.2‑1B** 兼容，无需重新训练。 | 在代码与科学文档预训练任务中，保持基线 loss，验证了 **长上下文利用** 的可行性。 |
| **38 Run‑time Monitoring of ERTMS/ETCS** | 将 **过程挖掘** 用于 **铁路系统控制流** 的在线异常检测与定位。 | - 从执行轨迹学习 **控制流模型**，在线 **一致性检查**。  - 使用 **无监督学习** 将异常映射到关键组件。 | 在 RBC/Handover 场景实验显示 **高精度、低延时、可解释性**。 |
| **39 Understanding Outer Optimizers in Local SGD** | 解析 **外部优化器**（学习率、动量、加速）在 **Local SGD** 中的角色，给出 **收敛上界** 与 **数据依赖性** 的新分析。
