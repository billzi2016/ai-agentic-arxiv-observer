# 2024-03-05 · cs.LG · Part 1/1

> 论文数：55 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑03‑05 cs.LG 研究动态报告  

**全文中文撰写，专有名词、模型、数据集、方法名称保持原文（英文）不翻译。**  
本报告依据55篇论文摘要，围绕**热点方向、代表性工作、新颖方法、值得关注的趋势**四大板块展开，兼顾科研深度与科普可读性，力求覆盖每篇论文的核心贡献、方法特点、任务场景及实验验证。

---  

## Ⅰ. 当日热点方向概览  

| 序号 | 方向 | 关键关键词（出现频次） |
|------|------|------------------------|
| 1 | **隐私安全 & 鲁棒学习** | differential privacy (DP)、byzantine、reward hacking、privacy‑budget、federated learning、cross‑domain recommendation |
| 2 | **联邦学习 & 边缘计算** | federated learning、edge learning、federated cross‑domain recommendation、FLGuard、Floco、MeanCache、privacy‑preserving |
| 3 | **新型优化算法** | Sharpness‑aware minimization (SAM)、partial Hessian、regularized Fisher information、Tsallis‑INF、Taylor‑Shift、level‑set teleportation |
| 4 | **时序预测 / 生成** | traffic forecasting、TIME WEAVER、InjectTST、MAD‑Transformer、adaptive hydropower management、dynamic Gaussian graph operator |
| 5 | **图神经网络 & 结构化学习** | Kronecker‑sum, graph learning, G4‑attention, semi‑supervised GNN, data‑collaboration, orthonormal basis, explainable geospatial ML |
| 6 | **分布转移 & 可靠性** | covariate shift, group robustness, spurious correlation, learning‑augmented online algorithm, controllable prompt tuning |
| 7 | **模型压缩 & 高效推理** | semantic cache (MeanCache)、deep‑learned compression (HQARF)、linear‑time attention (Taylor‑Shift)、KATE (AdaGrad variant) |
| 8 | **生成模型 & 扩散** | diffusion‑based generation (TIME WEAVER)、MSE‑optimal diffusion denoiser、VQ‑BeT、behaviour generation |
| 9 | **强化学习 & 机器人** | zero‑shot guidewire navigation、meta‑reinforcement learning (SplAgger)、continual learning with generative meta‑model |
|10| **跨学科应用（生物/医疗/环境）** | CRISPR ensemble, G4‑attention, rehabilitation exercise assessment, fatty‑liver GNN, radiative transfer auto‑encoder, gene‑regulatory pruning (DASH) |

> **总体趋势**：  
> 1️⃣ **“隐私+性能”** 正在突破传统的安全‑效能权衡，出现了 **DPAdapter**、**FedHCDR**、**FLGuard** 等方法，在不牺牲数据保密的前提下显著提升模型效果。  
> 2️⃣ **联邦学习** 与 **边缘学习** 越来越向 **系统化、标准化** 发展：从 **Survey**（第 7 篇）到 **Floco**、**MeanCache**，出现了统一的评估框架与实现工具链。  
> 3️⃣ **优化算法** 趋向 **“二阶信息＋可扩展性”**：**SGD‑PH**、**SOFIM**、**Taylor‑Shift** 用更精细的 Hessian／Fisher 信息提升收敛速度，同时保持一阶方法的计算预算。  
> 4️⃣ **时序生成与预测** 进入 **多模态、条件式** 阶段：**TIME WEAVER** 用 **diffusion + heterogeneous metadata**，**InjectTST** 用 **global‑info injection**，实现了对天气/位置等外部因素的精准建模。  
> 5️⃣ **图/结构化学习** 正在从 **单一图网络** 向 **跨域、协作、解释** 跨学科迁移：**DNNLasso**、**ODC**、**G4‑attention**、**Semi‑supervised GNN for fatty‑liver** 等均展示了在医学、生物、地理等领域的落地潜力。  
> 6️⃣ **鲁棒性** 与 **公平性** 研究步入 **理论＋实证** 双轨：从 **reward‑hacking 定义**、**spurious‑correlation 动力学** 到 **controllable prompt tuning**，提供了新的评价指标与算法调节手段。  

---  

## Ⅱ. 代表性工作详解  

下面按热点方向逐个展开，先给出该方向的共性认识，再列出每篇论文的具体贡献与亮点。

### 1. 隐私安全 & 鲁棒学习  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **[1]** | **DPAdapter: Improving Differentially Private Deep Learning through Noise Tolerance Pre‑training** | 在 **Sharpness‑Aware Minimization (SAM)** 基础上加入 **两批次噪声估计**，提升模型参数对 DP 注入噪声的鲁棒性。实验表明在 **ε=4** 时，平均准确率从 **72.92% → 77.09%**，可直接作为 “plug‑and‑play” 组件与现有 DP‑ML 算法结合。 |
| **[10]** | **FedHCDR: Federated Cross‑Domain Recommendation with Hypergraph Signal Decoupling** | 使用 **高通/低通超图滤波** 将用户特征分解为 **domain‑exclusive** 与 **domain‑shared** 两类，配合 **本地‑全局双向传递** 与 **超图对比学习 (HCL)**，显著提升跨域推荐的精度并遵守 GDPR。 |
| **[29]** | **FLGuard: Byzantine‑Robust Federated Learning via Ensemble of Contrastive Models** | 利用 **对比学习** 训练多个子模型，构造 **ensemble** 检测并剔除恶意客户端更新；在 **非IID** 环境下仍保持全球模型的高准确率。 |
| **[43]** | **Correlated Proxies: A New Definition and Improved Mitigation for Reward Hacking** | 给出 **reward‑hacking** 的 **相关系数** 定义，证明 **χ²‑divergence** 正则化比传统 KL 更能抑制代理奖励偏离真实奖励；在 **RLHF** 等四个真实场景中实验验证。 |
| **[44]** | **The WMDP Benchmark: Measuring and Reducing Malicious Use With Unlearning** | 首个公开 **Weapons of Mass Destruction Proxy (WMDP)** 数据集（3 668 题），并推出 **RMU**（基于模型表示控制的**unlearning** 方法），在不损失生物/计算能力的前提下削弱 LLM 对危险知识的掌握。 |
| **[51]** | **Leveraging Federated Learning for Automatic Detection of Clopidogrel Treatment Failures** | 在 **UK Biobank** 上使用 **联邦学习** 训练抗血小板药物失效预测模型，展示了 **隐私保护** 与 **医疗预测** 的兼容性。 |
| **[23]** | **Data Collaboration Analysis with Orthonormal Basis Selection and Alignment** | 通过 **正交基** 与 **Orthogonal Procrustes** 解法，实现 **一次通信** 且 **隐私不泄露** 的跨机构线性投影对齐，提升协同学习的数值稳定性与速度（最高 100× 加速）。 |

**共性认识**  
- **“噪声/对抗” → “结构化鲁棒化”**：从 **DPAdapter**（噪声容忍）到 **FLGuard**（对比学习检测）均通过 **额外的结构或正则化** 来抵消隐私/攻击带来的噪声。  
- **跨域/跨机构协作** 越来越依赖 **图/超图** 表示与 **正交对齐**，既满足 **GDPR** 要求，又保持模型效能（如 **FedHCDR**、**ODC**）。  

### 2. 联邦学习 & 边缘计算  

| 编号 | 论文标题 | 关键贡献 |
|------|----------|----------|
| **[7]** | **Training Machine Learning models at the Edge: A Survey** | 系统梳理 **edge learning** 的研究脉络，重点对 **联邦学习、分布式学习** 的算法、框架、仿真工具进行归类；指出 **数据异构、通信瓶颈、资源调度** 为主要挑战。 |
| **[10]** | **FedHCDR**（已列） | 引入 **超图信号解耦** 与 **双向传递**，突破跨域数据异构带来的性能下降。 |
| **[29]** | **FLGuard**（已列） | 对抗 **byzantine** 攻击的同时保持 **高效的对比学习** 训练流程。 |
| **[49]** | **Federated Learning over Connected Modes (Floco)** | 利用 **线性模式连接 (linear mode connectivity)** 在参数空间构造 **solution simplex**，实现 **本地子区域个性化** 与 **全局一致收敛**；在 **cross‑silo** 场景显著加速训练。 |
| **[16]** | **MeanCache: User‑Centric Semantic Caching for LLM Web Services** | 把 **联邦学习** 引入 **语义相似性模型** 训练，使每个用户设备本地拥有 **语义缓存**；在 **LLM 查询** 场景下实现 **~17% F‑score、20% precision** 提升，并将存储需求降低 83%。 |
| **[51]** | **Leveraging Federated Learning for Automatic Detection of Clopidogrel Treatment Failures**（已列） | 展示 **医疗联邦学习** 在真实大规模基因组数据上的可行性。 |

**共性认识**  
-
