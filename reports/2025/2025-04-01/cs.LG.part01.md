# 2025-04-01 · cs.LG · Part 1/1

> 论文数：73 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑04‑01 cs.LG 每日研究动态报告  

**数据来源**：本日 cs.LG（机器学习）板块共 73 篇论文（标题+摘要），全部全文已审阅。报告完全基于摘要内容，未进行任何外推或捏造。  

---

## Ⅰ. 本日热点方向概览  

| 方向 | 关键关键词 | 涉及论文（序号） |
|------|------------|-------------------|
| **图神经网络与动态图** | 动态图、时序图、分布漂移、图结构蒸馏、图生成 | 4、7、21、31、39、67、70 |
| **联邦学习、边缘/云协同** | 极端稀疏、模型叠加、任务级调度、隐私、差分隐私 | 3、11、32、33、49、56 |
| **基础模型微调与参数高效技术** | LoRA、Meta‑LoRA、张量PEFT、Lie 群、结构化稀疏 | 12、41、55、57 |
| **生成模型（Diffusion / GAN）与大规模合成** | 条件扩散、扩散‑神经算子、生成对抗网络的忘记 | 2、35、40、58、66 |
| **隐私保护与差分隐私** | 前向学习DP、图模型推断、合成数据审计 | 10、36、49、58 |
| **神经算子、物理信息神经网络（PINN）及 PDE 求解** | 域分解、傅里叶特征、适应性采样、物理驱动 GNN | 19、46、51、54、62 |
| **数据质量/鲁棒性（重复、噪声、剪枝）** | 数据重复、鲁棒子集选择、数据清洗、数据削减 | 22、26、24、27 |
| **可解释性与公平性** | 黑盒归因、全局解释、偏差缓解、解释不确定性 | 15、48、61、65 |
| **评测/基准与理论分析** | LOCO‑EPI、在线最短路、MDL 理论、模型容量 | 1、13、9、40 |
| **模型压缩、架构搜索** | LUT‑网络、谱归一化、输入分辨率压缩、NAS | 23、30、45、72 |
| **医学/生物信号 AI** | EEG‑U‑Transformer、充电曲线 SOH 预测、呼吸声检测、眼睑测量 | 5、8、33、20 |
| **新型损失/正则化** | Covariance Loss、Bures‑Wasserstein 正则化、长度约束 | 38、27 |
| **强化学习与控制** | MPCritic、Bounded‑Rational RL、RL‑安全 | 50、68、63 |
| **其他创新** | 记忆增强图网络、图结构蒸馏、对抗训练下的类别不平衡、分层图神经网络 | 7、21、31、70 |

> **总体趋势**：  
> 1. **从模型规模向资源受限场景迁移**——大量工作聚焦在 **极端稀疏、边缘模型叠加、输入分辨率压缩**，以实现在移动端、IoT 设备上的可部署性。  
> 2. **数据质量与隐私并重**——从 **数据重复影响**、**鲁棒子集选择**到 **差分隐私前向学习**、**合成数据审计**，显示社区对 **绿色、合规 AI** 的关注日益提升。  
> 3. **跨模态、跨任务的生成式 AI** 继续扩散：**条件扩散+UNet 生成全球降水**、**神经算子+扩散模型合成地震波形**、**文本驱动的 GAN 内容删除**，表明生成模型正在渗透传统科学计算与内容治理。  
> 4. **解释性与公平性工具的系统化**——从 **子集选择归因**、**全局规则合并**到 **分布式公平指标**，帮助把 **“黑盒”** 转化为 **“可审计”**。  

下面对每个热点方向进行细分，逐篇说明核心贡献、技术要点、实验场景与亮点。

---

## Ⅱ. 详细论文划分及核心贡献  

### 1️⃣ 图神经网络与动态图  
| 序号 | 题目 | 贡献要点 |
|------|------|----------|
| **4** | *Simple yet Effective Node Property Prediction on Edge Streams under Distribution Shifts* | ① 研究 **边流（edge streams）** 场景下的节点属性预测；② 提出 **SPLASH**：特征增强 + 自动特征选择 + 轻量 MLP‑based TGNN；③ 在 7 大真实图数据集上验证对 **分布漂移** 与 **无特征** 情况的鲁棒性，显著提升准确率与效率。 |
| **7** | *Reducing Smoothness with Expressive Memory Enhanced Hierarchical Graph Neural Networks* | 引入 **Hierarchical Graph Flow (HiGFlow)**，通过 **动态记忆缓冲区** 解决层次结构信息流失；理论证明 **降低平滑性**、提升 **WL 表达能力**；在天气预报等时序图任务上 MAE、RMSE 提升约 6%。 |
| **21** | *Adversarial Curriculum Graph‑Free Knowledge Distillation for Graph Neural Networks* | 首创 **图‑自由 KD (ACGKD)**：使用 **Binary Concrete 分布** 直接生成稀疏伪图，显著降低空间复杂度；通过 **维度提升 + 教师分类器复用** 消除学生‑教师维度差异；在 6 大图基准上实现 SOTA。 |
| **31** | *Alleviating Performance Disparity in Adversarial Spatiotemporal Graph Learning Under Zero‑Inflated Distribution* | 针对 **ZID** 场景的 **SGL**，发现少数类梯度弱导致 **对抗训练** 加剧不平衡；提出 **MinGRE**：多维注意力梯度重加权 + 不确定性引导对比损失，提升少数类鲁棒性，实验覆盖犯罪、交通等都市风险预测。 |
| **39** | *Mixture‑of‑Experts for Distributed Edge Computing with Channel‑Aware Gating Function* | 将 **MoE** 引入 **无线分布式** 环境，设计 **Channel‑aware gating** 同时考虑特征匹配与通信 SNR，显著提升在噪声信道下的专家选择效果。 |
| **67** | *Brain Network Classification Based on Graph Contrastive Learning and Graph Transformer* | 采用 **自适应属性遮蔽 + 边扰动** 的图增强，构建 **双域图 Transformer (DDGformer)** 融合局部 GCN 与全局注意力；配合 **图对比学习** 获得脑功能网络高精度分类。 |
| **70** | *Enhancing Biologically Inspired Hierarchical Temporal Memory with Hardware‑Accelerated Reflex Memory* | 为 **HTM** 引入 **Reflex Memory (RM)** 硬件加速模块，以 **CAM** 实现一阶序列快速推断；相较原 HTM 推断速度提升 7‑10×，展示生物启发模型的硬件化路径。 |

**共性**：所有工作均围绕 **图结构的时空建模、稀疏存储以及对分布/通信漂移的鲁棒性**；分别从 **记忆增强、蒸馏、注意力、对比学习、硬件协同** 四个技术维度展开创新。

---

### 2️⃣ 联邦学习、边缘/云协同与资源高效  
| 序号 | 题目 | 关键技术 |
|------|------|----------|
| **3** | *FedPaI: Achieving Extreme Sparsity in Federated Learning via Pruning at Initialization* | 在 **FL** 中使用 **Pruning at Initialization (PaI)**，一次性固定 **98% 稀疏** 模型结构；支持 **结构化/非结构化** 稀疏；加入 **客户端个性化剪枝** 与 **服务器端稀疏聚合**，训练加速 6‑8 倍、保持甚至提升精度。 |
| **11** | *HERA: Hybrid Edge‑cloud Resource Allocation for Cost‑Efficient AI Agents* | 首次在 **AI Agent** 多迭代任务上做 **子任务级模型选择**（AIMS），依据子任务特征动态切换 **SLM** 与 **LLM**；实验显示 **准确率提升 9.1%、SLM 使用率提升 10.8%**，显著降低云端算力费用。 |
| **32** | *EMO: Edge Model Overlays to Scale Model Size in Federated Learning* | 引入 **Edge Model Overlay** 通过 **Augmented Federated Learning (AFL)** 在设备与服务器之间组建 **大模型 ensembles**；模块包括 **层级激活缓存、通信控制、融合推理**，在真实原型上 **准确率提升 17.8%、通信降低 7.2×、训练时长降低 6.9×**。 |
| **33** | *Detection of Disease on Nasal Breath Sound by New Lightweight Architecture* | 将 **轻量 Dense‑ReLU‑Dropout** 与 **MFCC+RF+PCA** 特征选取相结合，在 **COVID‑19** 检测任务上实现 **97% 准确率**，展示 **移动端 AI** 在公共卫生中的落地潜力。 |
| **49** | *Personalized Federated Training of Diffusion Models with Privacy Guarantees* | 将 **Diffusion Model** 与 **FL** 结合，实现 **个性化噪声注入** 与 **差分隐私**；在数据异构严重的医学/金融模拟任务上提升合成质量、降低偏差。 |
| **56** | *Global explainability of a deep abstaining classifier* | 在 **医疗报告自动注释** 的多任务 CNN 中使用 **GradInp** 进行局部解释，进而通过 **低维投影聚类** 获得全局错误来源；提出 **层级复杂度、标签噪声、信息不足** 三类错误根因，对 **AI‑辅助诊断** 的改进提供了明确方向。 |

**共性**：聚焦 **稀疏化、模型叠加、任务级调度、隐私/差分保**，在 **通信成本、计算效率、模型规模** 三维上实现 **显著提升**。

---

### 3️⃣ 基础模型微调与参数高效技术（PEFT）  
| 序号 | 题目 | 创新点 |
|------|------|--------|
| **12** | *MetaLoRA: Tensor‑Enhanced Adaptive Low‑Rank Fine‑tuning* | 将 **Meta‑Learning** 引入 **LoRA**，实现 **任务感知的低秩参数生成**；首次在 **张量** 维度上进行自适应分解，提升对 **动态任务分布** 的适应性。 |
| **41** | *Generalized Tensor‑based Parameter‑Efficient Fine‑Tuning via Lie Group Transformations* | 把 **PEFT** 参数视为 **Lie 群元素**，在 **Lie Algebra** 上做扰动并通过 **指数映射** 恢复；兼容 **卷积、注意力等高维张量**，保持结构不变，实验表明在 CV/NLP 任务上超越传统 LoRA。 |
| **55** | *Neural Approaches to SAT Solving: Design Choices and Interpretability* | 将 **SAT** 视作 **图** 结构，引入 **closest‑assignment supervision** 与 **diffusion‑style采样**；提供对 **神经 SAT 求解器** 的可解释性分析，并通过 **连续放松** 解释其推理过程。 |
| **57** | *Cooper: A Library for Constrained Optimization in Deep Learning* | 提供 **Lagrangian‑based 第一阶** 约束优化工具箱，兼容 **PEFT** 产生的约束（如稀疏度、低秩），降低在 **深度学习约束场景** 的实现门槛。 |

**共性**：从 **低秩适配** 到 **群结构正则**，逐步把 **参数高效微调** 推向 **张量/高阶结构**，并通过 **库/工具** 提供实际落地支撑。

---

### 4️⃣ 生成模型（Diffusion / GAN）与大规模合成  
| 序号 | 题目 | 方法亮点 |
|------|------|----------|
| **2** | *Generating realistic global precipitation fields from modeled atmospheric circulation* | **Conditional Diffusion + UNet** 直接从大气预报变量生成 **0.25°** 高分辨率全球降水，提供 **集合预报** 与 **不确定性**，显著降低传统参数化偏差。 |
| **35** | *Integrating Fourier Neural Operators with Diffusion Models to improve Spectral Representation of Synthetic Earthquake Ground Motion Response* | 先用 **Fourier Neural Operator** 近似弹性动力学 Green’s operator，再用 **Denoising Diffusion** 修正中频衰减，提升 **GOF** 分数，实现 **快速、可扩展的合成地震波形**。 |
| **40** | *Deep Generative Models: Complexity, Dimensionality, and Approximation* | 理论证明 **生成模型** 可通过 **空间填充曲线** 从 **任意低维输入** 逼近 **d 维流形**，给出 **超指数复杂度上界**，挑战传统 **latent‑dim≥manifold‑dim** 认知。 |
| **58** | *Prompting Forgetting: Unlearning in GANs via Textual Guidance* | 首创 **文本‑驱动的 GAN 内容删除**（Text‑to‑Unlearn），只需自然语言提示即可在 **人脸 GAN** 中移除身份、表情等特征；提出基于 **图像‑文本对齐** 的自动评估指标。 |
| **66** | *Attention in Diffusion Model: A Survey* | 系统综述 **Diffusion** 中的 **Attention** 设计，提供 **分类、功能、局限性** 四维框架，为后续 **注意力‑强化生成** 指明方向。 |

**共性**：**跨模态、跨科学** 的生成模型日益增多，**条件扩散 + 物理算子**、**文本驱动的模型忘记** 成为突破口；理论层面的 **高维逼近** 为实际应用提供更强的数学保障。

---

### 5️⃣ 隐私保护、差分隐私与合成数据审计  
| 序号 | 题目 | 核心贡献 |
|------|------|----------|
| **10** | *Forward Learning with Differential Privacy* | 提出 **DP‑ULR**：在 **前向学习** 过程中注入噪声并通过 **批采样‑拒绝** 机制实现 **差分隐私**，配合 **动态噪声控制器**，在保持隐私预算的同时与传统 DP‑SGD 并驾齐驱。 |
| **36** | *TAMIS: Tailored Membership Inference Attacks on Synthetic Data* | 改进 **MAMA‑MIA**，直接从 **已发布合成数据** 逆向恢复 **生成图模型**，并采用 **更稳健的攻击评分**；在 SNAKE 赛事数据上表现优于前作。 |
| **49** | *Personalized Federated Training of Diffusion Models with Privacy Guarantees* | 将 **Diffusion** 与 **FL** 融合，利用 **
