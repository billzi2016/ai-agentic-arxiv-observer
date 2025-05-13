# 2025-05-12 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑05‑12 cs.CR（计算与密码学）研究动态报告  
**数据来源**：当天 arXiv 收录的 17 篇论文（标题＋摘要）  

### 一、热点方向概览  

| 方向 | 关键主题 | 论文数量 | 代表性关键词 |
|------|----------|----------|--------------|
| **高效加密与隐私保护** | 实时视频加密、后量子随机数、同态加密微调、私有推理、基因数据联邦学习安全 | 5 | “bit‑level encryption”“post‑quantum DRNG”“Homomorphic Encryption”“MPC”“Gradient‑Based MIA” |
| **大语言模型（LLM）安全与可控性** | jailbreak 防御、私有推理、微调隐私、评估基准、跨代理（IoA）安全 | 5 | “D‑STT”“Comet”“LoRA”“SecReEvalBench”“Internet of Agents” |
| **恶意软件检测、后门与可解释性** | 可视化检测、后门攻击、基于不变式的密码学、解释质量评估 | 4 | “visualization”“MixBridge”“Invariant‑based cryptography”“feature‑alignment metrics” |
| **网络与系统安全评估** | 浏览器安全姿态、Wi‑Fi 室内定位防御、VANET DDoS 检测 | 3 | “Browser Security Posture Analysis”“malicious AP detection”“DDoS detection in VANET” |
| **面向 zk 与后量子密码学的底层技术** | zk‑VM 指令集、基于格的随机数生成、代数不变量加密 | 3 | “Valida ISA”“PVSS”“shifted polynomial roots” |

> **整体趋势**：2025 年 5 月，密码学与系统安全的研究继续向 *“高并行、低开销、可验证”* 方向收敛。视频加密、私有推理、后量子随机数等核心技术正争取在 **GPU/TPU 异构平台** 上实现 **毫秒级** 甚至 **无延迟** 的安全服务；与此同时，LLM 的安全治理从 **单轮防御** 跨向 **多轮、多场景评估**，并与 **隐私计算**（同态加密、MPC）深度融合。可解释性与可视化继续成为 **安全运维** 与 **攻击分析** 的重要支撑点。

---

### 二、代表性工作与详细点评  

#### 1. 高效加密与隐私保护  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 任务场景 | 实验/性能 |
|------|----------|----------|----------|----------|-----------|
| **[1]** | *Real-Time Bit-Level Encryption of Full High-Definition Video Without Diffusion* | 首次在 **无扩散（diffusion）** 的前提下实现 1080p@30 FPS 的比特级实时加密。 | - 采用 **SHA‑256** 哈希值作为极强的输入敏感源<br>- **CPU 多线程** 生成密钥流，**GPU 大规模线程** 并行 XOR 加密<br>- 只用一次 **confusion + XOR**，省去多轮扩散 | 高分辨率视频流（HD 1920×1080）实时传输，如直播、远程监控 | 平均加密时延 **25.84 ms**（Xeon Gold 6226R + RTX 3090），统计属性符合加密安全标准 |
| **[3]** | *Securing Genomic Data Against Inference Attacks in Federated Learning Environments* | 系统性评估 **FL** 环境下基因数据的三类推断攻击，指出 **梯度泄露** 是最致命的风险。 | - 用合成基因数据搭建 FL 框架<br>- 实验对比 **Membership Inference Attack (MIA)**、**Gradient‑Based MIA**、**Label Inference Attack (LIA)**<br>- 通过雷达图可视化攻击强度 | 跨医院、跨机构的基因模型协同训练 | Gradient‑Based MIA 精度 **0.79**、F1 **0.87**；展示裸露梯度的高泄露性 |
| **[6]** | *Post-Quantum Secure Decentralized Random Number Generation Protocol with Two Rounds of Communication in the Standard Model* | 首个在 **标准模型**（不依赖随机预言模型）下、基于 **格** 的 **去中心化 RNG**，并具 **后量子安全** 与 **两轮通信** 的特性。 | - 利用 **lattice‑based PVSS**（公开可验证秘密共享）<br>- 可容忍 < t < n/2 的恶意参与者 | 区块链共识、分布式抽签、密码协议的随机源 | 理论证明安全，通信轮数最少（2 round） |
| **[5]** | *Private LoRA Fine-tuning of Open-Source LLMs with Homomorphic Encryption* | 将 **Low‑Rank Adaptation (LoRA)** 与 **全同态加密 (HE)** 结合，实现 **远程安全微调**，客户端只需极少算力。 | - 训练数据、梯度经 HE 加密后在云端计算基模型权重<br>- 客户端负责 LoRA 参数更新与解密<br>- 采用 **HE‑compatible 量化** 降低计算量 | 敏感领域的 LLM 微调（法律、医疗、企业内部文档） | 在 **Llama‑3.2‑1B** 上成功收敛，展示 GPU 上 HE 计算的可行性 |
| **[4]** | *Comet: Accelerating Private Inference for Large Language Model by Predicting Activation Sparsity* | 通过 **激活稀疏性预测** ，在 **MPC** 私有推理中跳过零值计算，显著降低通信与计算开销。 | - 快速稀疏度预测器预测激活分布<br>- 新的私有推理协议利用 **空间局部性** 进行 **零值跳过**<br>- **缓存填充+预取** 机制缓解 KV‑Cache 连续性破坏 | 云端 LLM 推理（ChatGPT 类）需要保护用户查询隐私 | 对 4 种 LLM，**1.87–2.63×** 加速，通信降低 **1.94–2.64×** |
| **[2]**（归入 LLM 安全，后面详述） |  |  |  |  |  |

> **科普解释**：  
> - **扩散（diffusion）** 是传统图像加密里把每个像素与其他像素关联的步骤，虽安全但难并行。第 1 篇直接用 **SHA‑256** 的强输入敏感性，省去扩散，从而让每个像素在 **GPU** 上独立加密，实现毫秒级实时加密。  
> - **同态加密** 让加密数据还能直接参与运算，像在云端“算数”而不泄露原始信息，第 5 篇把它和 LoRA 结合，使得企业可以在不泄露内部文档的前提下微调开源 LLM。  
> - **格基 PVSS** 是一种基于数学“格”的密钥共享方案，理论上在量子计算机面前仍安全，第 6 篇把它用于去中心化随机数生成，只需两轮信息交换，极其高效。  

#### 2. 大语言模型（LLM）安全与可控性  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 任务场景 | 实验结果 |
|------|----------|----------|----------|----------|----------|
| **[2]** | *One Trigger Token Is Enough: A Defense Strategy for Balancing Safety and Usability in Large Language Models* | 揭示 **安全触发词（safety trigger token）** 在现有对齐 LLM 中的普遍存在，并提出 **D‑STT** 只使用单 Token 激活安全模式的防御。 | - 通过 **解码安全触发词** 触发模型内部已学习的安全机制<br>- 对所有输入只插入 **一个 token**，保持生成流畅性 | 防止 **jailbreak** 攻击（诱导 LLM 输出有害内容） | 在多种 jailbreak 攻击下显著降低有害输出，响应时延几乎不增，优于 10 种基线 |
| **[4]** | *Comet: Accelerating Private Inference for Large Language Model by Predicting Activation Sparsity* | 同时兼顾 **效率** 与 **隐私**，为云端 LLM 推理提供 **MPC** 加速方案（见上表）。 |  |  |  |
| **[5]** | *Private LoRA Fine-tuning of Open-Source LLMs with Homomorphic Encryption* | 为 LLM **微调阶段** 提供端到端 **隐私保护**（见上表）。 |  |  |  |
| **[8]** | *SecReEvalBench: A Multi-turned Security Resilience Evaluation Benchmark for Large Language Models* | 首个 **多轮** 对话式安全评估基准，定义 **四大评测指标** 与 **六种攻击序列**，系统化测评 LLM 抗攻击能力。 | - 数据集覆盖 7 大安全领域、16 种攻击技术<br>- 评估对象包括 **Llama 3.1、Gemma 2、Mistral v0.3、DeepSeek‑R1、Qwen 3** | 为安全对齐提供 **可重复、可对标** 的测试平台 | 评测结果揭示不同模型在 **链式攻击**、**拒绝时间** 等维度的差异，为改进安全对齐指明方向 |
| **[14]** | *Security of Internet of Agents: Attacks and Countermeasures* | 系统化阐释 **IoA（Agent Internet）** 的安全风险——身份认证、跨‑agent 信任、嵌入式安全、隐私泄露——并梳理防御技术。 | - 综述层次从 **网络层** 到 **感知‑决策层**<br>- 提出 **身份凭证、零信任、差分隐私** 等关键技术 | 未来 AI 代理的大规模协作（如多模态 Agent、自动化运营） | 通过对比现有方案，指出 **标准化信任框架** 与 **跨域隐私协议** 为迫切需求 |

> **科普解释**：  
> - **jailbreak** 攻击类似于“骗话术”，让 LLM 越过安全防线说出禁忌内容。第 2 篇发现这类防线常常只需要插入 **一个特定的 token** 就会被触发，提出 **D‑STT** 通过自动检测并插入该 token，既能阻止攻击，又不会破坏模型的正常对话。  
> - **SecReEvalBench** 对 LLM 的安全性进行 **多轮对话式** 压测，类似于渗透测试的 **连续攻击链**，帮助研究者衡量模型在真实攻击场景下的防御持续性。  

#### 3. 恶意软件检测、后门与可解释性  

| 编号 | 论文题目 | 核心贡献 | 方法亮点 | 任务场景 | 关键实验 |
|------|----------|----------|----------|----------|----------|
| **[7]** | *Security through the Eyes of AI: How Visualization is Shaping Malware Detection* | 首个 **100+ 论文** 的系统综述，提出统一 **可视化‑检测框架**，并分析可视化在 **静态/动态/混合** 检测中的优势与挑战。 | - 框架覆盖 **数据预处理 → 可视化映射 → 模型融合 → 结果解释** 四阶段<br>- 对比 **热图、时序图、网络图** 等可视化手段的可解释性与检测效果 | 多平台（桌面、移动、IoT）恶意软件检测 | 通过对已有工作进行元分析，指出 **可视化 + 深度学习** 能显著提升攻击行为的可解释度 |
| **[15]** | *MixBridge: Heterogeneous Image-to-Image Backdoor Attack through Mixture of Schrödinger Bridges* | 首次在 **扩散式桥模型（Diffusion Schrödinger Bridge, DSB）** 中植入 **多异构后门**，并提出 **Divide‑and‑Merge** 与 **Weight Reallocation Scheme** 避免冲突。 | - 直接用 **poisoned image pairs** 训练，不改 SDE<br>- 通过 **几何均值冲突** 理论说明单模型难以容纳多后门<br>- **Divide‑and‑Merge**：独立预训练‑融合，解耦冲突 | 复杂图像‑to‑图像任务（如风格迁移、图像修复） | 实验表明在多个生成任务上成功植入 **隐蔽、可触发** 的后门，且在 **多后门** 场景下保持高效 |
| **[13]** | *Invariant-Based Cryptography: Toward a General Framework* | 引入 **代数不变式**（如多项式根、判别式、对称多线性身份） 作为 **对称加密** 的核心安全假设，提供比传统单向函数更紧凑的结构。 | - 从 **四点不变式** 推广至 **移位根、函数方程** 等族<br>- 安全性分析表明 **可恢复性、完整性绑定、抗伪造** 与传统方案等价 | 理论密码学、轻量级协议、硬件实现 | 构造若干新型对称加密原语，证明安全等级可达 **原始振荡模型** 同等水平 |
| **[10]** | *Evaluating Explanation Quality in X-IDS Using Feature Alignment Metrics* | 为 **可解释入侵检测系统（X‑IDS）** 提出 **特征对齐度量**，衡量解释是否与领域知识库中的关键特征相吻合。 | - 通过 **预定义特征集合**（来自安全 Knowledge Base）对解释进行对齐评分<br>- 兼顾 **忠实度、简洁度** 之外的 **业务可用性** | 实际安全分析师使用的 IDS 报警解释 | 在多个 X‑IDS 与攻击类型上实验，展示该指标能区分解释质量，帮助提升分析师信任度 |
| **[17]** | *Self-Supervised Transformer-based Contrastive Learning for Intrusion Detection Systems* | 首个基于 **自监督对比学习 + Transformer** 的 IDS，直接在原始 **数据包序列** 上学习特征，显著提升跨数据集鲁棒性。 | - 包层级 **数据增强**（包级抖动、截断、噪声）<br>- **Transformer 编码器** 捕获时序依赖<br>- 对比学习预训练后可在少量标注数据上微调 | 零日攻击检测、跨网络环境的 IDS | 在 **同域** 提升 AUC ≈ **+3%**，跨域提升 **+20%**；微调后比传统 NetFlow 自监督模型高 **1.5%** AUC |

> **科普解释**：  
> - **后门攻击** 在机器学习模型中类似于“隐藏的开关”，只有特定触发输入时才会产生恶
