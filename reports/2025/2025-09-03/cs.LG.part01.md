# 2025-09-03 · cs.LG · Part 1/1

> 论文数：80 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑03 cs.LG 当日研究动态报告  
（共 80 篇论文，约 5 千字）

---

## Ⅰ 热点方向概览  

| 方向 | 涉及篇数 | 研究焦点 | 代表性创新点 |
|------|----------|----------|--------------|
| **联邦学习 & 隐私保护** | 12 | 部分参与、拜占庭容错、差分隐私、无标注客户端、激励机制、层级模型 | **DeMoA**（延迟动量聚合实现拜占庭鲁棒），**DPQuant**（动态量化降低 DP‑SGD 误差），**ZOWarmUp**（零阶预训练让低资源客户端参与），**FedDeCAB**（半中心化客户端选择），**Adaptive Incentive (Stackelberg‑MAMDP)**，**Hierarchical Federated Foundation Models**（多模态‑多任务），**SafeProtein**（模型安全红队），**Meta‑Imputation Balanced**（缺失值集成） |
| **大模型 / 基础模型 (LLM、Tabular、Multimodal)** | 14 | 规模化预训练、指令微调、可解释/安全、低比特部署、跨模态集成 | **Loong**（可验证数据合成框架），**CEHR‑XGPT**（EHR 通用 foundation），**LimiX / TabPFN**（结构化数据通用模型），**TeRA**（高秩 LoRA），**SafeProtein**（蛋白质模型红队），**epiGPTope**（LLM 驱动表位生成），**AdaGO**（Muon 与 AdaGrad 结合），**MSB**（无标定 4‑bit 权重量化） |
| **新型优化器与训练技术** | 9 | 自适应步长、锐度感知、几何度量、梯度归一化 | **AdaGO**（正交动量 + AdaGrad 步长），**LSAM**（异步 SAM），**The Optimiser Hidden in Plain Sight**（损失流形度量），**Gradient Autoscaled Normalisation**（梯度统计归一化），**Differentiable Entropy Regularisation**（几何复杂度正则），**Initialization Schemes for KAN**（KAN 初始化），**AdaGrad Meets Muon**（同上） |
| **不确定性量化 & 物理‑驱动机器学习** | 5 | 后验误差估计、物理约束、生成多模态分布 | **P‑DRUM**（后置 descriptor‑residual 不确定性），**Physics‑informed Symbolic Regression + LLM**（知识自动注入），**Equivariant Flow Matching**（对称破缺分布），**FoMEMO**（多目标优化 foundation），**MIA Vulnerability Gap**（DP‑GAN vs diffusion 隐私） |
| **自监督 RL / 多技能学习** | 4 | 多样化技能、均衡与可解释性、环境复杂度自适应 | **VendiRL**（生态学 Vendi Score 多样性度量），**Population‑aware OMD for MFG**（均值场游戏的在线镜像下降），**Co‑Evolving Complexity**（对抗式环境生成），**Goal‑Conditioned Supervised Learning with Negative Feedback**（成功/失败对比学习） |
| **多模态/跨域数据融合** | 5 | 传感器融合、缺失模态、鲁棒特征、图‑结构学习 | **Multimodal melt‑pool dynamics**（X‑ray + 光电二极管融合），**Robult**（信息冗余‑模态缺失），**Learning Particle Dynamics with GNN**（刚体‑流体耦合），**Graph‑based Offline RL for Sepsis**（异构医疗图），**TopoMap**（特征空间拓扑可视化） |
| **评估方法创新** | 4 | 事件检测容错、归因阈值自由、解释多样性、窗口化 F1 | **StableSleep**（源‑自由 TTA），**Systematic Evaluation of Attribution Methods**（阈值‑自由 AUC‑IoU），**Evaluation of Stress Detection as Time Series Events**（窗口 F1），**Rashomon in the Streets**（解释歧义） |
| **理论分析 & 可解释性** | 6 | ReLU 几何、连续吸引子、图随机特征、离散函数空间 | **Discrete Functional Geometry of ReLU Networks**（RTG），**Continuous Attractors**（微分流形），**Graph Random Features for Scalable GP**（随机特征），**Embedding curvature‑based SNE (EmbedOR)**，**Structure Transfer Calculus**，**Nonnegative Matrix Factorization Meets Common Cause** |
| **行业/应用案例** | 9 | 农业作物、微电网、交通信号、加密异常、供应链、机器人、药物设计等 | **Invariant Features for Global Crop Type Classification**（CropGlobe + CropNet），**AutoGrid AI**（微电网 RL），**EvolveSignal**（LLM 代码合成交通信号），**HyPV‑LEAD**（加密异常早警），**Supply‑Chain‑Financial‑ML**（SCM‑FSCM），**SOLD**（SELFIES‑latent diffusion） |

> **整体趋势**：  
> 1. **隐私与去中心化**继续渗透到各类机器学习任务，尤其是联邦学习的“部分参与+拜占庭鲁棒+差分隐私”组合被系统化。  
> 2. **基础模型向多模态、结构化、低资源**方向扩展，出现了 **Tabular/Structured‑Data Foundation Models**、**LLM‑驱动的生物序列生成**、**无标定低比特量化**等技术。  
> 3. **优化器与训练几何**的研究从经验式改进转向 **基于损失流形、梯度统计、信息论** 的理论驱动方法。  
> 4. **自监督/多技能 RL** 与 **可度量多样性**（Vendi Score）结合，以解决复杂环境的前置技能学习。  
> 5. **可解释性与评估方法** 通过 **阈值‑自由度量**、**拓扑映射** 等手段，对传统指标的偏差进行系统消除。  

---

## Ⅱ 代表性工作深度解读  

### 1. 联邦学习系列  

| 编号 | 标题 | 关键贡献 | 适用场景 | 与同向其他工作区别 |
|------|------|----------|----------|--------------------|
| **[6]** | *Delayed Momentum Aggregation* | 提出 **DeMoA**：在 **partial participation** 场景下，服务器缓存未抽样客户端的动量，使拜占庭客户仍保持少数；理论收敛证明；实验显示在 **20% 拜占庭, 10% 参与** 条件下仍优于现有方法。 | 大规模边缘设备、IoT，参与率低且可能被攻击。 | 与传统拜占庭鲁棒方法（如 **Krum**, **Median**）不同，它不强假设全参与。 |
| **[43]** | *DPQuant* | 动态量化调度：每 epoch 随机抽样层进行量化，结合 **DP‑loss sensitivity** 估计层重要性；显著降低 DP‑SGD 受量化噪声的精度下降（<2% drop），提升 2.2× 计算吞吐。 | 对隐私有严格要求的模型（医疗、金融）且需低功耗训练。 | 首次把 **DP‑loss sensitivity** 融入量化调度，实现 **DP‑保** 与 **低比特** 同时优化。 |
| **[49]** | *Warming Up for Zeroth‑Order Federated Pre‑Training* | 引入 **ZOWarmUp**：在 **MeZO** 思路上加入 **方差抑制** 与 **多客户端协同**，实现 **低资源客户端** 通过 **随机种子** 完成 zeroth‑order 更新；解决了传统 zeroth‑order 只能 fine‑tune的局限。 | 边缘设备内存/算力极低（如嵌入式传感器），仍希望参与全模型预训练。 | 与 **DeMoA** 侧重安全不同，关注 **资源限制**；与 **FedDeCAB**（半中心化）互补。 |
| **[55]** | *Semi‑decentralized Federated Time Series Prediction* | **FedDeCAB**：客户可在离线时通过最近邻获取 **局部模型参数**，实现 **部分离线/重新加入**；在高异构、限通信的出租车/船舶轨迹预测中显著提升。 | 时间序列联邦场景（IoT、智能交通）。 | 与 **DeMoA** 聚焦拜占庭不同，关注 **离线恢复** 与 **局部协同**。 |
| **[62]** | *Hierarchical Federated Foundation Models over Wireless Networks* | 提出 **HF‑FMs**：层级结构将 **M3T（多模态‑多任务）FM** 的 **modality encoder → MoE → adapters → task heads** 与 **边缘/雾计算层次** 对齐；支持 **D2D** 共享模块，实现跨模态/任务的协同训练。 | 大型跨地区数据（卫星、农业、医疗）需要 **多模态** 联邦学习。 | 首次系统化 **模态与任务异构** 的层级联邦框架，区别于传统单模态 FL。 |
| **[71]** | *A Service‑Oriented Adaptive Hierarchical Incentive Mechanism* | 通过 **Stackelberg** 与 **MAMDP** 构建 **TP–LMO–Worker** 三方激励模型，利用 **ASOSA** 稳定策略学习；实验显示能在 **数据稀缺** 情形下提升整体效用。 | 数据采集激励（众包标注、众测）与 FL 结合。 | 与 **ZOWarmUp**、**DeMoA** 侧重技术实现不同，聚焦 **经济激励**。 |

> **趋势**：联邦学习正从“安全/通信”向 “*全链路*（安全 + 资源 + 激励 + 多模态）” 迁移，未来工作可能围绕 **跨层次协同** 与 **统一隐私‑激励框架** 进一步深化。

---  

### 2. 大模型、基础模型与安全  

| 编号 | 标题 | 核心创新 | 评估/实验 | 与同类工作关系 |
|------|------|----------|-----------|----------------|
| **[14]** | *Loong* | **LoongBench**（8 729 经过人审的 CoT 示例）+ **LoongEnv**（可程序化生成 QA‑Code‑CoT 三元组）构建 **RLVR** 环境；实现 **可验证奖励** 的大规模数据合成。 | 对 10+ 开源/专有 LLM 进行基准，展示在数学、编程等多领域的性能瓶颈。 | 与 **SafeProtein** 类似，都提供 **红队/合规** 数据管线，但 Loong 更注 **可验证推理**。 |
| **[46]** | *SafeProtein* | 首个针对 **蛋白质 foundation models** 的 **红队框架**，结合 **多模态 Prompt** 与 **启发式 Beam Search**；构建 **SafeProtein‑Bench**（攻击成功率最高 70% 对 ESM‑3）。 | Demonstrates 潜在生物安全风险，提供 **攻击–防御** 基准。 | 与 **Loong** 同属 **安全评估**，但领域从 **通用语言** 转向 **生物序列**。 |
| **[12]** | *Calibration and Transformation‑Free Weight‑Only LLM Quantization* | **MSB**：通过 **动态分组**（最小化组内部方差）实现 **4‑bit 权重量化**，不依赖校准数据或 GPU 转换；对 Llama 3.2‑3B 达到 8.43 ppl（接近 FP16）。 | 与 **GPTQ**、**AdaQuant** 对比，显示更低的实现复杂度。 | 与 **DPQuant** 的量化目标相似，但 **MSB** 为 **推理** 量化（不涉及 DP、训练），而 **DPQuant** 为 **DP‑训练**
