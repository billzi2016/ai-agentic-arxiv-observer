# 2025-05-03 · cs.CR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑05‑03 cs.CR 研究动态报告  

## 1. 当日热点方向概览  

| 方向 | 关键技术/概念 | 代表论文 | 研究动机 |
|------|---------------|----------|----------|
| **后量子密码 (PQC) + 硬件实现** | Kyber 采样、ECC 标量乘、ML‑DSA‑65 签名、FPGA/ASIC 能耗优化 | [2] Energy‑Efficient NTT Sampler for Kyber、[5] M‑ary Precomputation‑based Scalar Multiplication、[6] PQS‑BFL | NIST 后量子标准已敲定，真实系统（IoT、智能卡、区块链）必须在功耗、面积、延迟上满足极限需求。 |
| **神经网络模型安全（后门/对抗）** | Mixture‑of‑Experts、Vision‑Transformer、路由感知触发、O‑RAN xApp、LSTM‑AE 检测 | [3] BadPatches、[4] Rogue Cell | 模型压缩/分布式推理带来 **路由** 可控性，攻击者可利用此特性植入更隐蔽的后门或扰动。 |
| **跨媒体隐写 (Steganography) + 隐式神经表示 (INR)** | INR 网络参数、私钥驱动的位点选择 | [1] Unified Steganography via Implicit Neural Representation (U‑INR) | 传统隐写需要为每种媒体单独设计，难以实现“一次实现、处处使用”。 |
| **ECC 计算加速** | M‑ary 预计算、时间/空间复杂度降低 | [5] M‑ary Precomputation‑based Scalar Multiplication | 随着区块链与 IoT 对高吞吐 ECC 的需求日增，提升标量乘效率直接影响系统整体性能。 |
| **联邦学习安全的后量子化 & 区块链审计** | ML‑DSA‑65、智能合约、签名大小、交易延迟 | [6] PQS‑BFL | 在医疗等高度敏感领域，既要防范量子攻击，又要保证模型更新的不可篡改性。 |
| **属性访问控制 (ABAC) 策略挖掘** | 缺失属性预测、上下文聚类 | [7] Handling Missing Attribute Values in ABAC Policy Mining | 企业迁移到 ABAC 时常面临 **数据不完整**，自动化补全可以降低迁移成本。 |
| **金融社媒风险分析** | Finfluencer 内容分类、情感趋势、免责声明分析 | [8] UK Finfluencers | 虽然偏离传统密码学，但涉及 **信息安全** 与 **误导风险**，体现 CS.CR 对社会信息安全的关注扩展。 |

> **整体趋势**：2025 年的安全研究仍围绕 **后量子**、**硬件功耗**、**模型可解释/防御** 与 **跨域隐私保护** 四大主题展开。多篇工作尝试 **“安全+效率”** 的协同设计，即在不牺牲性能的前提下提升抗攻击能力。

---

## 2. 代表性工作深入解读  

### 2.1 后量子密码实现与优化  

#### 2.1.1 《Energy‑Efficient NTT Sampler for Kyber Benchmarked on FPGA》  
- **核心贡献**：提出 **Modified SampleNTT**，在生成 Kyber 所需的均匀多项式时，仅需 **两次 SHAKE‑128 squeeze**（而非传统的三次），平均比特消耗下降约 **33 %**。  
- **技术要点**：通过重新组织 NTT 采样过程，使得大部分随机位能够被直接用于多项式系数，保持原有的拒绝率不变；在 FPGA 上实现时，利用 Artix‑7 的并行结构实现 **33.14 % 能耗降低** 与 **33.32 % 延迟缩短**，硬件占用仅下降 **0.28 %**。  
- **实验验证**：在多套件测试（包括 256‑bit、768‑bit 参数集）上均通过 NIST SP800‑22 随机性测试，且成功率 99.16 % 达到两次 SHAKE‑128 完成完整多项式生成。  

#### 2.1.2 《M‑ary Precomputation‑Based Accelerated Scalar Multiplication Algorithms for Enhanced Elliptic Curve Cryptography》  
- **核心贡献**：提出 **M‑ary 预计算** 方案，将标量乘的时间复杂度从 **Θ(Q log p)** 降至 **Θ(Q log p / log Q)**，并相应降低空间消耗。  
- **实现细节**：对标量 Q 进行 **log Q** 进制划分，预先计算并缓存对应的基点倍数；利用 **二进制优化** 变体在 NS‑3 网络仿真中验证了在 **secp256k1** 上的 **59 % 加密时间缩短** 与 **30 % 内存节省**。  
- **应用场景**：适用于需要大规模并行加密的区块链节点、嵌入式支付终端以及需要实时密钥协商的车联网。  

#### 2.1.3 《PQS‑BFL: A Post‑Quantum Secure Blockchain‑based Federated Learning Framework》  
- **核心贡献**：将 **ML‑DSA‑65**（FIPS 204 候选）签名与 **区块链智能合约** 结合，构建了 **量子抗性 + 不可篡改** 的联邦学习平台。  
- **系统架构**：  
  1. 客户端使用 **ML‑DSA‑65** 对本轮模型更新进行签名（签名时间 0.65 ms，大小 3309 Bytes）。  
  2. 签名上传至区块链，由 *verifier* 合约在链上验证后写入区块。  
  3. 合约通过 **gas** 消耗（≈ 1.72 × 10⁶）控制更新频率，实现 **去中心化的真实性校验**。  
- **性能评估**：在 MNIST、SVHN、HAR 三个公开数据集上，模型精度几乎不受 PQC 开销影响（MNIST accuracy > 98.8 %），事务平均提交时间 **≈ 4.8 s**，其中 **≈ 0.02 %** 为 PQC 签名的时间成本。  
- **意义**：证明在实际分布式学习场景中，后量子密码学可以与区块链无缝融合，不会成为系统瓶颈。  

> **综合评述**：三篇工作共同展示了 **后量子密码学从理论标准到硬件实现、从单点加解密到系统级安全服务（区块链+FL）** 的完整链路。未来研究可关注 **统一的硬件加速库**，将 Kyber 采样、ECC 标量乘、ML‑DSA‑65 等算法统一在同一 ASIC / SoC 上部署，进一步压缩功耗与面积。

---

### 2.2 神经网络模型安全（后门与对抗）  

#### 2.2.1 《BadPatches: Routing‑aware Backdoor Attacks on Vision Mixture of Experts》  
- **攻击目标**：针对 **视觉 Mixture‑of‑Experts (MoE)**，尤其是 **patch‑based MoE (pMoE)** 与 **MoE‑based Vision‑Transformer**。  
- **创新点**：提出 **routing‑aware trigger**——在图像局部 **patch** 上植入触发器，而非整幅图像，利用 MoE 的 **路由机制**（仅激活少数 expert）确保触发器正好落在被激活的 expert 处理的 patch 上。  
- **实验结果**：在 **0.01 %** 的污染率下，pMoE 的 **攻击成功率 (ASR)** 超过 **80 %**；相较于传统全图触发，仅需更低的污染率即可达到同等效果。即使攻击者不完整了解路由配置，仍能保持高 ASR。  
- **防御探索**：对 **fine‑pruning** 进行细粒度分析，发现仅在 **微调（fine‑tuning）** 阶段才能有效去除后门，说明路由感知后门在模型压缩阶段更为隐蔽。  

#### 2.2.2 《Rogue Cell: Adversarial Attack and Defense in Untrusted O‑RAN Setup – Exploiting the Traffic Steering xApp》  
- **系统背景**：O‑RAN 引入了 **多厂商、AI‑驱动的 RIC（RAN Intelligent Controller）**，其中 **Traffic Steering xApp** 负责依据各基站上报的 KPI 动态分配用户设备（UE）。  
- **攻击模型 (APATE)**：恶意基站 **伪造 KPI**（如制造虚假负载、误报时延），诱导 Traffic Steering 将更多 UE 分配给自己，实质获取 **248.5 %** 的额外 UE 资源。  
- **防御方案 (MARRS)**：基于 **LSTM autoencoder** 学习跨基站 KPI 的时序关联特征，实时检测异常报告。实验显示 **99.2 %** 准确率、**F1 = 0.978** 的检测效果。  
- **测试平台**：自建的 **open‑access testbed**（无线网络仿真 + OSC 官方 RIC 集群），实现了真实的二层/三层 KPI 采集并验证攻击/防御回路。  

> **综合评述**：两篇论文都围绕 **“模型/系统的路由/调度机制”** 展开攻击，说明 **AI‑驱动的资源分配或模型路由** 正成为新型攻击面。防御侧的 **时序异常检测（LSTM‑AE）** 与 **fine‑tuning 搭配的后门清除** 代表了当前的主流思路——**利用模型内在的学习能力进行自适应防御**。

---

### 2.3 跨媒体隐写的统一框架  

#### 《Unified Steganography via Implicit Neural Representation (U‑INR)》  
- **问题陈述**：传统隐写必须为 **图像、视频、音频、SDF、NeRF** 等每种媒介分别设计嵌入/提取算法，导致 **通用性差**。  
- **核心思路**：将 **隐式神经表示 (INR)** 网络的权重本身视为 **信息载体**。发送端与接收端共享 **私钥**，该钥匙决定 **哪些网络参数 (neurons)** 用来存储秘密信息。  
- **关键技术**：  
  - **Key‑based selection strategy**：依据私钥在 INR 参数空间中挑选高熵、低敏感度的权重位点，实现 **高容量、低失真**。  
  - **多模态实验**：在 **图像、视频、音频**、以及 **SDF（Signed Distance Function）** 与 **NeRF（Neural Radiance Fields）** 上均取得 **PSNR > 38 dB**（图像/视频）和 **BER < 10⁻⁴**（音频）等指标，表明信息嵌入对原始媒体质量影响微弱。  
- **安全性评估**：对常见的统计检测（StegDetect、SPAM）以及基于机器学习的检测器均未触发，证明 **隐蔽性** 达到或超过传统手段。  

> **科普解释**：想象把一幅画（或一段音乐）用一个“神经网络画家”重新绘制出来，画家的每一笔（网络权重）都可以偷偷写下隐秘信息。只要知道密钥，就能在同一网络中找回这些“笔迹”。这样，无论是图片、视频还是三维场景，都可以使用同一套“画家”完成隐写，免去了为每种格式单独写隐写算法的繁琐。  

---

### 2.4 ABAC 策略挖掘的缺失属性处理  

#### 《An Approach for Handling Missing Attribute Values in Attribute‑Based Access Control Policy Mining》  
- **研究动机**：在从传统访问控制系统迁移到 **ABAC** 时，往往只能获取部分属性信息，缺失值会导致 **策略挖掘误差**。  
- **提出方法**：  
  1. **上下文聚类**：依据已有属性对实体进行多维聚类，形成相似子群。  
  2. **属性值预测**：利用同一簇内的已知属性值，对缺失属性进行 **统计/机器学习推断**（如 K‑最近邻或基于高斯混合模型）。  
  3. **策略迭代精炼**：在推断后重新执行 ABAC 策略挖掘，循环直至策略的 **授权错误率** 收敛。  
- **实验结果**：在两套真实企业访问日志中，缺失率从 **30 %** 降至 **5 %**，最终挖掘出的 ABAC 策略与手工制定的策略 **相似度提升 18 %**。  
- **实际意义**：帮助安全管理员在 **数据不完整** 的情况下仍能自动化完成 **策略迁移**，降低人工审计成本。  

---

### 2.5 金融社交媒体风险的社会科学视角  

#### 《UK Finfluencers: Exploring Content, Reach, and Responsibility》  
- **研究范围**：针对 **TikTok** 上的英国金融类网红（finfluencer），分析其 **内容类型、情感倾向、披露声明** 与 **受众互动**。  
- **主要发现**：  
  - **内容分层**：教育类（≈ 42 %）> 推广/营销类（≈ 35 %）> 经验分享（≈ 23 %）。  
  - **情感趋势**：整体情感偏正面（平均 sentiment score = 0.31），但在 **高风险投资（如加密货币）** 视频中负面情绪占比提升至 18 %。  
  - **免责声明缺失**：仅 **12 %** 的视频出现明确的合规免责声明，且这些免责声明往往字数不足、位置不显眼。  
- **建议**：提出 **三层监管框架**：平台层（强制标签与阈值审查）、行业层（行业协会制定
