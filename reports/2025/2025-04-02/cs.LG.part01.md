# 2025-04-02 · cs.LG · Part 1/1

> 论文数：67 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑02  cs.LG 研究动态报告**  
（共 67 篇论文）  

---

## 一、热点方向概览  

| 热点方向 | 主要关注点 | 代表性论文（序号） |
|---|---|---|
| **大模型效率与可控推理** | MoE 并行友好、检索增强生成、模型安全、模型压缩、边缘推理 | 2、4、17、19、57、58 |
| **生成模型加速与压缩** | ODE‑采样加速、随机条件蒸馏、扩散采样误差控制、梯度放大技术 | 32、44、48、55、57 |
| **联邦学习、边缘 AI 与隐私** | 参数冻结、功率控制、去学习、去中心化协同、卫星边缘、客户端调度 | 22、27、35、40、42、45 |
| **时序 / 时空建模** | 自适应归一化、长程记忆、三体轨道、分布自适应、时序 Transformer、分数阶 PDE | 1、13、18、46、10、46 |
| **图神经网络与图聚类** | 可解释图卷积、图核融合、原型学习、跨模态检索 | 3、20、66、56、49 |
| **因果推理与贝叶斯学习** | 触发 vs 原因、先验重要性、参数独立、因果效应建模 | 8、9、59、65 |
| **新型优化与训练理论** | “启蒙期”训练策略、梯度放大、Polyak 步长、随机梯度收敛、激活重塑 | 24、34、37、41、54 |
| **领域应用与工具链** | 医疗实验流水线、故障诊断基础模型、气象/交通预测、自动化数据标注 | 5、6、21、31、63 |

> **趋势解读**  
1. **从“更大”向“更快更省”转变**——大量工作聚焦在 **稀疏激活、检索增强、模型压缩**，力求在不牺牲性能的前提下降低计算、通信和存储成本。  
2. **安全与可解释性同步升级**——LLM 安全（RepBend）与图模型可解释性（shapr、CLaP）等工具化方向快速成熟。  
3. **跨模态、跨域知识复用**——CASCADE 与跨模式检索、Domain Guidance、ProtoGCD 等显露出“知识不再受格式限制”的新思路。  
4. **边缘智能逐步落地**——卫星边缘 AI、IoV GPU 加速、Raspberry‑Pi 量化等展示了 **端侧部署** 的可行路径。  

下面按方向详细展开，每篇论文的核心贡献、方法要点、实验对象以及值得关注的创新点均有阐述。

---

## 二、代表性工作与细分分析  

### 1. 大模型效率与可控推理  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据集 | 关键创新 |
|---|---|---|---|---|
| **[2] Scaling Test‑Time Inference with Policy‑Optimized, Dynamic Retrieval‑Augmented Generation via KV Caching and Decoding** | 提出 **PORAG + ATLAS + CRITIC** 三位一体框架，提升 RAG 系统在知识密集任务中的准确性与推理深度，同时通过 KV‑Cache 压缩解决长上下文记忆瓶颈。 | - **Policy‑Optimized Retrieval‑Augmented Generation (PORAG)**：强化学习策略优化检索使用时机。<br>- **Adaptive Token‑Layer Attention Scoring (ATLAS)**：动态决定何时检索并在层级上加权检索向量。<br>- **CRITIC**：基于 token 重要性压缩 KV 缓存。 | Open‑domain QA、Complex Reasoning 数据集（如 HotpotQA、AmbigQA） | 首次在 **不改模型结构** 前提下实现检索‑生成的 **测试时自适应深度控制**，显著削减幻觉率。 |
| **[4] Advancing MoE Efficiency: A Collaboration‑Constrained Routing (C2R) Strategy** | 解决 MoE 里 **专家协作过度** 导致的通信瓶颈，提出 **C2R** 约束路由，使专家更专门化。 | - 通过分析专家激活的 **协作/专门化** 结构，引入 **路由约束正则**；<br>- 实现 **专门化专家组**，降低 all‑to‑all 通信。 | LLaMA‑MoE、Qwen‑MoE 10 项下游 NLP 基准 | 路由层面的 **高阶视角**（协作 vs 专门化），带来 **20‑30%** 运行时间节省。 |
| **[17] Domain Guidance: A Simple Transfer Approach for a Pre‑trained Diffusion Model** | 将 **classifier‑free guidance** 思想迁移至 **跨域采样**，在不额外微调的情况下提升目标域生成质量。 | - 通过 **目标域特征引导向量** 与噪声解码相结合；<br>- 与传统 fine‑tuning 兼容，无需额外训练。 | 多个图像风格迁移基准（FID、FD_DINOv2） | **轻量级的域适配** 方法，可直接挂在已有 diffusion model 上。 |
| **[19] Representation Bending for Large Language Model Safety** | 引入 **RepBend**：在推理阶段通过 **激活向量算术** 干预模型内部表示，实现安全行为的可扩展控制。 | - 将 **向量 steering** 与 **loss‑based fine‑tuning** 结合；<br>- 在多种 jailbreak 基准上 **降低 95%** 攻击成功率，几乎不损失通用能力。 | 8 大 LLM jailbreak 评测 | 将 **表征层面干预** 提升为系统化安全手段。 |
| **[57] LLMPi: Optimizing LLMs for High‑Throughput on Raspberry Pi** | 针对极限低功耗硬件的 **量化方案**（k‑quantization、ternary QAT）实现 2‑bit‑8‑bit 量化，保持可接受精度。 | - 支持 **BitNet** 2‑bit/4‑bit 量化；<br>- 通过 **后训练量化 (PTQ)** 与 **量化感知训练 (QAT)** 双管齐下。 | 基于 LLaMA、GPT‑2 系列模型的推理基准 | 为 **边缘 LLM** 部署提供了 **量化‑软硬件协同** 的参考实现。 |
| **[58] Efficient Model Selection for Time Series Forecasting via LLMs** | 利用 LLM 内在的 **元推理** 能力直接进行时序模型选型，无需构建性能矩阵。 | - Prompt‑driven 任务描述 → 直接返回模型建议；<br>- 与 Meta‑Learning、手工启发式对比，显著减少算力消耗。 | 多套公开时序数据（M4、Electricity、Traffic） | 展示 **LLM 作为“元学习器”** 的潜力，打开自动化模型选型的新路径。 |

**共性与差异**  
- **共性**：都在 **推理阶段** 或 **前置阶段** 通过轻量化或策略层面的改造，避免大规模再训练。  
- **差异**：PORAG/ATLAS 针对 **检索‑生成**；C2R 聚焦 **模型内部路由**；Domain Guidance、RepBend、LLMPi 则在 **生成/安全/硬件** 维度做 **激活/采样** 层面的调节。  

---

### 2. 生成模型加速与压缩  
| 论文 | 关键技术 | 实验验证 | 创新点 |
|---|---|---|---|
| **[32] Enhanced Diffusion Sampling via Extrapolation with Multiple ODE Solutions (RX‑DPM)** | 基于 **Richardson Extrapolation** 的 ODE 采样，利用 **多轨迹中间解** 进行误差外推。 | 在多种 Diffusion 模型（DDPM、ADM）上提升采样质量，保持 NFEs 不变。 | 将 **可变时间步** 与 **局部截断误差** 融合，提供 **误差上界**。 |
| **[44] Random Conditioning with Distillation for Data‑Efficient Diffusion Model Compression** | **随机文本条件** + **无图像蒸馏**，让学生模型在 **未见概念** 上也能生成。 | 与传统 Conditional Diffusion 蒸馏对比，生成质量提升 1.2‑1.5×。 | 解决 **条件空间稀疏** 的蒸馏难题，开启 “**图像‑自由**” 蒸馏新方向。 |
| **[48] Fast Fourier Correlation (FFC) – Feature Attribution from Control & Game Theory** | 将 **Fourier 频域特征** 与 **Shapley‑style 博弈论** 结合，快速定位模型依赖的频率分量。 | 在 ViT‑ImageNet 上 8% 频率即可保持 80% 预测准确率。 | 首次用 **频域游戏论** 解释视觉模型，展示 **高内在区分度**。 |
| **[55] TiC‑LM: A Web‑Scale Benchmark for Time‑Continual LLM Pre‑training** | 采用 **114 次 Common Crawl Dump** 建立 **时间连续预训练** 基准；提供 **时间分层评估**。 | 对比元学习调度、固定比例 replay，显示 **2.6×** 计算节省且失忘率同等。 | 为 **LLM 持续学习** 提供 **规模级基准**，推动模型寿命管理。 |
| **[57] (已列于大模型章节)** | 同上 | 同上 | 同上 |

**趋势**：从 **采样误差削减**（RX‑DPM）到 **知识蒸馏的条件多样化**（Random Conditioning），再到 **频域解释**（FFC），表现出 **高效生成 + 可解释** 双轮驱动的研究格局。

---

### 3. 联邦学习、边缘 AI 与隐私  
| 论文 | 场景/任务 | 方法核心 | 实验与收益 |
|---|---|---|---|
| **[22] Sky of Unlearning (SoUL)** | IoD 联邦学习中的 **数据撤回**（防止中毒、隐私泄露） | **选择性剪枝**：依据对模型输出贡献度筛选神经元进行删除。 | 与全量重训练相比，保留相近精度，计算/通信量 **下降 60%**。 |
| **[27] A Two‑Timescale Approach for Wireless Federated Learning** | 参数冻结 + 发射功率控制，实现 **能源‑感知** 联邦学习。 | 两层 Lyapunov 优化：① 冻结已收敛参数；② 不稳参数动态调节 transmit power。 | 在 CIFAR‑10/ FEMNIST 上收敛误差下降 30%，总能耗降低 45%。 |
| **[35] CO‑DEFEND** | 跨组织 **DoH 隧道检测**（去中心化联邦） | 将 **SVM/LR/DT/RF** 迁移至去中心化联邦框架；实现 **实时流式学习**。 | 在 CIRA‑CIC‑DoHBrw‑2020 上 **准确率 96%**，通信开销仅 **5%**。 |
| **[40] Client Selection in Federated Learning with Data Heterogeneity and Network Latencies** | 同时考虑 **数据非 IID** 与 **网络时延** 的客户端挑选 | 每轮求解 **最小化理论收敛时间** 的二次规划；理论最优。 | 在 9 个基准（FedAvg、FedProx）上 **收敛速度提升至 20×**。 |
| **[42] Efficient Federated Learning Tiny Language Models for Mobile Network Feature Prediction** | 通过 **NNCodec (NNC 标准)** 对 tiny LMs 进行 **极低比特压缩**，用于移动网络特征预测。 | 将 **tiny LM** 与 **NNC** 合用，实现 **通信占比 <1%**，预测误差几乎不变。 | 在 Berlin V2X 数据集上展示 **实时** 预测能力。 |
| **[45] Instruction‑Guided Autoregressive Neural Network Parameter Generation (IGPG)** | 通过 **VQ‑VAE + Autoregressive** 生成 **跨任务、跨架构** 的网络权重。 | 令权重离散化为 **token 序列**，在指令条件下自回归生成。 | 在多个视觉任务上，生成的模型 **相当或优于** 现有 weight‑transfer 方法。 |
| **[21] Satellite Edge AI with Large Models** | 将 **大模型** 部署至 **卫星边缘**（空间‑计算网络） | **卫星联邦微调** + **微服务化推理**，支持多任务、多模态。 | 在极端天气预报、战场监视任务中 **推理延迟下降 70%**。 |

**共性**：均围绕 **通信压缩、计算分层、隐私保护** 三大瓶颈展开。  
**差异**：SoUL、CO‑DEFEND 侧重 **安全/隐私**；Two‑Timescale 与 Client Selection 注重 **能源与时延**；Satellite Edge 与 Tiny LM 强调 **跨域部署** 与 **硬件抽象**。

---

### 4. 时序 / 时空建模  
| 论文 | 任务 | 关键模型 | 实验结果 |
|---|---|---|---|
| **[1] FLAMES** | 事件驱动长时记忆（HAR‑DVS、Celex‑HAR） | **Spike‑Aware HiPPO (SA‑HiPPO)** + **NPLR** 分解，实现 **O(Nr)** 复杂度。 | Long‑Range Arena +
