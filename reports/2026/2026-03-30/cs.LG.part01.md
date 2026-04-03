# 2026-03-30 · cs.LG · Part 1/1

> 论文数：96 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑30 cs.LG 每日研究动态报告  
（共 96 篇论文，全文基于标题与摘要，未增添任何未出现的信息）

## 1. 当日热点方向概览
| 热点方向 | 关键关键词 | 代表性论文（篇号） |
|---|---|---|
| **模型压缩、量化与高效推理** | 3‑bit ternary quant、KV‑Cache压缩、光学在网计算、正交化优化、硬件‑对齐旋转 | ① ITQ3_S、49 IsoQuant、31 MuonEq、35 OptINC、53 Continued AI Scaling、76 OneComp |
| **物理驱动机器学习 / Physics‑Informed 方法** | PINN、热核注意力、流体超分辨率、Koopman surrogate、氢吸附 PINN、复合材料冲击辨识 | ② PGT、15 SIMR‑NO、16 Koopman‑surrogate、40 Hydrogen‑Sorption‑PINN、59 Phy‑ID、57 Corruption‑robust MARLHF、21 LivestockFL（间接涉及物理约束） |
| **联邦学习、个性化与公平** | 动态集成选择、二阶鲁棒优化、图‑Condensation公平、隐私‑密钥嵌入、任务‑中心个性化 | 9 FedDES、38 FedRCO、39 FairGC、41 INFL、50 FeDMRA、64 FedBBA、65 AMIGO（多模型联邦） |
| **可解释性、稳健性与安全** | Backdoor 攻击、Lipschitz 证实、解释型 AI、差分隐私、模型复现、攻击可检测性 | 17 InkDrop、19 Demystifying Lipschitz、22 ORACAL、27 ERPO、44 Malware Detection、55 CirrusBench、63 Info‑theoretic Safety‑Verification、81 ReproMIA |
| **大模型训练与推理新方法** | 变分神经元、熵‑调度、Token‑层优势、稀疏注意、梯度‑调度、Meta‑学习、混合初始化 | 28 Variational Neurons、27 ERPO、45 Mixture‑Model Preference Learning、46 Evolutionary RL‑Algorithm、52 Next‑Token Regret、58 ChemCLIP、70 VeoPlace、93 CSAttention、94 FluidFlow |
| **生成模型与离散结构学习** | 简单化 simplex denoising、相关扩散、Flow‑Matching、自动电路生成、图生成、对抗式数据压缩 | 8 Correlated Diffusion、56 Unrestrained Simplex Denoising、69 Stepwise‑Flow‑GRPO、89 ARCS、57 PLCQL、90 Mirage‑of‑Long‑Range‑Dependency、94 FluidFlow |
| **任务‑导向的跨域应用** | 蛋白质束缚设计、自动船舶场景、局部天气耦合、结构化医学预测、足球战术分析、金融交易影响建模 | 3 Proteina‑Complexa、14 Ship‑Scenario Gen、24 ScaleMixer、54 ECGPD‑LEF、77 Structural Pass Analysis、91 Realistic Market‑Impact、98 AD‑Foot  (structural)  (actually 95 Fairboard), 79 Neural Tension Operator、84 Spectral‑Edge Dynamics |

> **总体趋势**  
1. **硬件‑感知压缩** 正向突破：从 **ITQ3_S** 的 3‑bit 并行 ternary 量化 + Fast Walsh‑Hadamard 预旋转，到 **IsoQuant** 的四维等旋转块，直至 **OptINC** 把光学 MZI 用于原位梯度聚合，显示“压缩+硬件协同”已进入成熟阶段。  
2. **物理约束深度融合**：从 **PGT** 将热核先验写入 Transformer 注意力，到 **SIMR‑NO** 通过傅里叶门控实现流体谱保真，再到 **Hydrogen‑Sorption‑PINN** 的多尺度热力学约束，表明 “Physics‑in‑the‑Loop” 正从软约束向结构化、可微分的深层嵌入演进。  
3. **联邦学习的个性化与公平**：**FedDES** 引入基于 GNN 的动态集成选择实现实例级个性化；**FedRCO** 用二阶曲率保持与异常梯度监控相结合；**FairGC** 把公平正则化直接嵌入图凝练过程，充分体现 **“隐私+公平+效率”** 三位一体的设计理念。  
4. **解释性安全化的系统化**：**InkDrop** 通过边界不确定性实现隐形后门；**Demystifying Lipschitz** 证明 NP‑hard 可达性是 Lipschitz 证实的根本瓶颈；**ORACAL** 通过 RAG‑增强的因果注意力生成可解释的漏洞路径，标志着 **“安全+可解释+对抗”** 正在形成闭环。  
5. **生成模型的结构化突破**：**Correlated Diffusion** 把 MCMC 交互耦合进噪声核；**Simplex Denoising** 通过非马尔可夫噪声实现离散图生成；**ARCS** 用混合 VAE+Flow‑Matching 加速模拟电路自动化，说明 **“生成+结构约束+高效推理”** 正成为新常态。  

下面逐篇阐述每篇论文的核心贡献、方法要点、实验任务与评测结果，兼顾同一方向的比较。

---

## 2. 代表性工作逐篇拆解

### 2.1 量化与硬件‑感知压缩
| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/实验 | 突出亮点 |
|---|---|---|---|---|---|
| **①** | **ITQ3_S: High‑Fidelity 3‑bit LLM Inference via Interleaved Ternary Quantization with Rotation‑Domain Smoothing** | 首个结合 **TurboQuant** 与 **Fast Walsh‑Hadamard Transform (FWHT)** 的 3‑bit 量化方案，理论上保证误差仅来源于三值格点。 | - 在 CUDA 加载阶段嵌入 256‑点逆 FWHT，形成统一 **IQ3_S** 流水线。 <br> - 通过预旋转把重尾权重变为近高斯分布，极大降低量化误差。 | LLM（GPT‑类）在 **NVIDIA RTX 5090 (Blackwell)** 上的推理，比较 3‑bit、4‑bit、FP16 基线。 | 在保持 FP16 接近 perplexity 的同时，吞吐量提升 **1.5×**，并成功利用 DP4A 与 Tensor Core 调度。 |
| **49** | **IsoQuant: Hardware‑Aligned SO(4) Isoclinic Rotations for LLM KV Cache Compression** | 使用四维四元数等旋转实现块状正交变换，显著降低 **O(d²)** 的存储/计算开销。 | - **IsoQuant‑Full** 完全 SO(4) 旋转；<br> - **IsoQuant‑Fast** 只保留单一等倾因子，进一步压缩成本。 | 在 **d=128,256,512**、2‑4 位量化以及 FP16/FP32 环境中对 KV‑Cache 进行 **量化‑去量化** 路径评估。 | **4.5‑4.7×** 块级加速，峰值 **>6×**，实现了硬件友好、误差保持不变的压缩。 |
| **31** | **MuonEq: Balancing Before Orthogonalization with Lightweight Equilibration** | 为 **Muon** 正交化优化器提供 **预正交化均衡**（RC、R、C）三种轻量方案，提升收敛速度与验证困扰。 | - 在正交化前对动量矩阵进行行/列归一化，降低谱条件数。<br> - 证明有限步 Newton‑Schulz 正交化的收敛与 **stable‑rank** 关联。 | 在 **LLaMA‑2 130M/350M/1B** 规模模型的 **C4** 预训练实验。 | 与原 Muon 相比，**训练收敛更快、验证 perplexity 更低**；实现了 **低成本、可插拔** 的预处理层。 |
| **35** | **OptINC: Optical In‑Network‑Computing for Scalable Distributed Learning** | 将 **Mach‑Zehnder Interferometers (MZIs)** 集成至光纤互连，实现 **梯度聚合与量化** 的光学端到端计算。 | - 将 All‑Reduce 计算映射到光学神经网络（ONN）中；<br> - 通过单位矩阵 & 对角矩阵近似降低硬件成本。 | 在 **ResNet‑50/CIFAR‑100** 与 **LLaMA‑based** 网络（Wikipedia‑1B）上评测。 | **保持精度** 的同时 **消除通信开销**，为大规模分布式训练提供光学层面的新范式。 |
| **53** | **Continued AI Scaling Requires Repeated Efficiency Doublings** | 通过 “**逻辑计算**” 与 **实际硬件效率** 的分离，提出 AI 规模化必须依赖 **效率倍增**（类 Moore 定律） 的论证框架。 | - 将算力视为逻辑层面变量，强调硬件、算法、系统三维协同提升。 | 定性论述，辅以近期 AI 训练实例的效率趋势。 | 为 **ITQ3_S、IsoQuant、OptINC** 等压缩技术提供宏观理论支撑。 |
| **76** | **OneComp: One‑Line Revolution for Generative AI Model Compression** | 将 **压缩流程自动化**，一次性生成 **硬件‑感知混合精度** 量化方案，且每一步都有 **可部署检查点**。 | - 自动检测模型结构、硬件特性 → 规划 mixed‑precision；<br> - 采用 **层级‑块‑全局** 三阶段量化，支持增量计算资源投入。 | 对多种 **Transformer、LLaMA、ViT** 进行实测，报告 **压缩后精度几乎不降**。 | 极大降低了 **工程落地门槛**，与 **ITQ3_S** 的硬件‑后端联合优化形成互补。 |

### 2.2 物理驱动机器学习 / Physics‑Informed 方法
| 编号
