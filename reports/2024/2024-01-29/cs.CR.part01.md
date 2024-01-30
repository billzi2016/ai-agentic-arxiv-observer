# 2024-01-29 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑29 cs.CR（密码学与安全）每日研究动态报告**  
*共计 18 篇论文（第 1/1 部分），覆盖网络架构、量子安全、差分隐私、同态加密、机器学习安全、硬件模糊测试、区块链等多条前沿方向。以下报告按研究热点进行分类归纳，并在每个热点下逐篇阐述核心贡献、技术要点、实验设置与评估结果，以帮助非专业读者快速把握该日的技术走向。*  

---

## 1. 隐私计算与加密技术的交叉创新  

### 1.1 热点概述  
近一年，**隐私计算**正从单纯的密码学实现（同态加密、零知识证明）向 **系统层面、硬件加速、低精度量化** 等方向深度耦合。本文收录的 6 篇工作展示了三条主线：  
1. **同态加密 + 量化**（HEQuant）——在保证安全的前提下降低通信开销；  
2. **全同态加密（TFHE）下的模型训练**——实现端到端加密学习；  
3. **基于零知识证明的密钥分发**（QRNG + zk‑SNARK）；  
4. **差分隐私的场景化优化**（时空 IoT 均值、记录级个性化 DP）；  
5. **后量子密码的结构改进**（基于 McEliece 的新方案）。  

这些工作共同体现了 **“安全‑效率‑可部署”** 的三位一体趋势。

### 1.2 论文细节  

| 编号 | 题目 | 关键技术 | 任务场景 | 实验/评估 | 主要结论 |
|------|------|----------|----------|----------|----------|
| **[8] HEQuant** | 将 **Homomorphic Encryption** 与 **Quantization** 结合，实现通信高效的私有推断 | - 低位‑量化感知的 HE 协议<br>- **Intra‑coefficient Packing**、**Quantization‑aware Tiling** 两大优化 | 评估对象为多种神经网络（CNN、MLP）在 **CrypTFlow2、Cheetah、Iron** 基准上 | 与前沿 HE‑based 推断框架相比，通信量降低 **3.5×–23.4×**，延迟降低 **3.0×–9.3×**；对比传统网络压缩框架（SENet、SNL）亦实现 **3.1×–3.6×** 的通信削减 | 证实 **量化感知** 能显著缓解 HE 的高通信成本，开启低精度 HE 推断的新路径 |
| **[10] Neural Network Training on Encrypted Data with TFHE** | 基于 **TFHE** 完全同态加密实现 **加密数据下的神经网络训练**，支持水平/垂直数据切分的多方协作 | - 统一的 FHE 训练流程<br>- 支持 **Logistic Regression** 与 **MLP** 的 **量化网络**  | 多个公开数据集（UCI、MNIST等）上进行实验，评估训练时间、模型精度与加密开销 | 在 8‑bit 量化网络上，模型精度几乎不受影响；整体训练时间比明文约 10‑30 倍，仍在可接受范围 | 为 **加密机器学习** 提供了一个 **端到端、可组合** 的实现原型，证明了 FHE 在训练阶段的可行性 |
| **[11] A Privacy‑preserving key transmission protocol to distribute QRNG keys using zk‑SNARKs** | 通过 **zk‑SNARK** 实现 **QRNG** 生成密钥的匿名、不可伪造分发 | - 零知识证明保证 **Anonymity、Unforgeability、Confidentiality**<br>- 使用 **NFC** 作为物理传输通道 | 原型实现展示了在 10‑20 ms 内完成一次密钥分发，且服务器无法关联用户身份 | 证明 **高熵量子随机数** 能在不信任的服务模型下安全交付，为 **Entropy‑as‑a‑Service** 方向提供了密码学基础 |
| **[5] Mean Estimation with User‑Level Privacy for Spatio‑Temporal IoT Datasets** | 为 **时空 IoT**（如交通速度）数据提供 **用户层面的** **(ε,δ)**‑差分隐私均值发布 | - 采用 **pseudo‑user** 创建与 **minimax** 分析相结合的算法框架<br>- 详细调参指导降低估计误差 | 在印度城市 **ITMS** 实际交通数据以及基于该数据的合成大规模数据集上测试 | 在真实数据上实现 **≤ 0.05** 的均值误差（相对误差 < 5%），并给出最优伪用户生成流程 | 为 **非 i.i.d.、样本量不均** 的 IoT 场景提供了实用的 **DP 均值** 方案 |
| **[14] Cross‑silo Federated Learning with Record‑level Personalized Differential Privacy** | 在 **跨组织联邦学习** 中实现 **记录级别** 的差分隐私个性化 | - 两阶段 **Hybrid Sampling**（客户端统一采样 + 记录非均匀采样）<br>- **Simulation‑CurveFitting** 方法推导 **q(ε)** 的非线性关系 | 在标准联邦学习基准（EMNIST、CIFAR‑10）上对比 **Uniform‑DP** 与本方法 | 在相同全局隐私预算下，模型准确率提升 **≈ 3‑5%**，且对不同记录的隐私需求可灵活满足 | 首次系统化解决 **记录级** 隐私预算分配，拓宽了差分隐私在实际 FL 场景的适用性 |
| **[15] Quantum‑safe Encryption: A New Method to Reduce Complexity and/or Improve Security Level** | 在 **McEliece** 体系结构上加入 **遮蔽矩阵、随机公钥、重复码** 等技术，降低密钥生成/解码复杂度 | - 通过 **concatenation of a repetition code (length 3)** 实现低复杂度纠错<br>- 引入 **error‑sequence memory** 增强攻击难度 | 通过理论复杂度分析和实验对比（对比经典 Classic McEliece）展示 **密钥长度提升 2‑3 倍**，且 **解码复杂度下降 30%‑50%** | 为 **后量子加密** 提供了 **更大密钥空间 + 更低计算成本** 的实用改进方案 |

### 1.3 趋势解读  
- **量化感知的同态加密** 已不再是概念验证，HEQuant 通过系统化的位宽与打包优化，使得 **通信瓶颈** 成为可控因素。  
- **完全同态加密的训练** 虽仍受性能限制，但 TFHE 体系的实现表明 **端到端加密机器学习** 正在从推断向训练迁移。  
- **零知识证明在密钥分发**（QRNG + zk‑SNARK）展示了 **匿名服务** 的实际可行性，预示未来 “信任即服务” 将向 **零信任** 方向演进。  
- **差分隐私的细粒度化**（记录级、用户级）已从理论走向系统实现，尤其在 **IoT 联邦学习** 场景中显示出显著的实用价值。  

---

## 2. 机器学习模型与供应链安全  

### 2.1 热点概述  
随着 **预训练模型（PTM）** 成为 AI 开发的基石，**模型供应链** 成为攻击者的新入口。此类攻击已从 **软件层面（后门）** 向 **硬件层面（GPU 内存泄露）**、**对抗性注入（FDIA）**、**LLM 推理安全** 等多维度渗透。本文收录的 4 篇工作分别从 **后门持久化、对抗性多标签攻击、LLM 漏洞评估、GPU 侧信道泄露** 四个角度展开。

### 2.2 细节展开  

| 编号 | 题目 | 攻击/防御目标 | 关键技术 | 实验对象 | 结果亮点 |
|------|------|----------------|----------|----------|----------|
| **[4] Model Supply Chain Poisoning: Backdooring Pre‑trained Models via Embedding Indistinguishability** | 通过 **Embedding Indistinguishability** 在 PTM 中植入持久化后门（TransTroj） | - 任务无关且在 **微调** 后仍保持高成功率<br>- 目标是 **embedding space** 的前后不可区分 | 两阶段优化：① 触发器优化 → ② 受害 PTM 参数微调；分别实现 **pre‑** 与 **post‑ indistinguishability** | 四个流行 PTM（BERT、RoBERTa、ViT、GPT‑2）在 **六个下游任务**（文本分类、情感分析等）上评测 | 在多数任务上 **近 100%** 的攻击成功率；对比 SOTA 任务无关后门提升 **10%‑30%**，且在微调后仍保持高效 | 强调 **供应链安全** 需要关注 **embedding 层** 的不可见差异 |
| **[9] LESSON: Multi‑Label Adversarial False Data Injection Attack for Deep Learning Locational Detection** | 针对 **多标签** 电网 **FDIA 定位检测** 系统的对抗性攻击 | - 通过 **Perturbing State Variables**、**Tailored Loss**、**Change of Variables** 生成物理可行的扰动 | 四种 LESSON 攻击模式，分别针对 **检测（BDD）** 与 **定位（NAL）** 两大子任务 | 在 IEEE 14‑bus、30‑bus 等 **智能电网** 仿真平台上进行 | 成功躲避 **BDD** 与 **NAL** 检测，误报率降低 **> 90%**，并实现 **多标签** （即同时攻击多个受损节点） | 揭示 **深度学习电网监控** 在多标签场景下的 **鲁棒性缺失**，对防御提出新挑战 |
| **[12] LLM4Vuln: A Unified Evaluation Framework for Decoupling and Enhancing LLMs' Vulnerability Reasoning** | 评估 **LLM** 在 **漏洞推理** 上的真实性能，剥离外部工具影响 | - 构建 **UniVul** 基准：可检索知识 + 可补充上下文的代码库（Solidity、Java、C/C++）<br>- 设计 **LLM4Vuln** 框架对 **知识、上下文、Prompt** 三要素进行消融 | 对 **GPT‑4.1、Phi‑3、Llama‑3、o4‑mini、DeepSeek‑R1、QwQ‑32B** 共 6 种模型进行 **147** 漏洞 / **147** 非漏洞实例的 **3,528** 场景评估 | 发现 **知识增强** 与 **上下文补充** 对部分模型提升 **> 15%** 正确率；识别出 **14** 零日漏洞并获得 **$3,576** 奖金 | 为 **LLM 安全评估** 提供了 **系统化基准**，并表明仅凭模型内部知识难以实现高水平漏洞检测 |
| **[18] LeftoverLocals: Listening to LLM Responses Through Leaked GPU Local Memory** | 揭露 **GPU 本地内存残留** 可被跨进程/容器窃取，针对 **LLM 推理** 造成信息泄露 | - 对 **Apple、Qualcomm、AMD** GPU 实现 **残余局部内存**（LeftoverLocals）泄露检测<br>- 构建 **LLM 会话窃听 PoC**（llama.cpp） | 在三大 GPU 平台上，分别运行 **GPT‑style** 大模型推理，随后读取未释放的局部内存 | 成功恢复 **数千字节** 的对话片段，攻击者可在 **同机容器** 或 **共享 GPU** 环境中监听 | 把 **GPU 共享** 与 **LLM** 关联的风险提升至 **侧信道** 层面，呼吁硬件厂商与云服务提升 **内存清理** 机制 |

### 2.3 趋势解读  
1. **后门持久化** 已从 “任务特定” 向 **embedding‑层不可区分** 迁移，意味着 **微调** 过程不再是后门清除的可靠防线。  
2. **多标签对抗** 在电网、智能系统等多目标检测场景中出现，传统的单标签对抗方法难以覆盖此类需求。  
3. **LLM 漏洞评估** 开始形成 **基准化、可复现** 的体系（UniVul、LLM4Vuln），但仍受 **外部知识** 的强影响，说明 **模型本身的漏洞推理能力有限**。  
4. **GPU 内存侧信道** 揭示了 **AI 推理** 在共享硬件环境中的 **新型泄露向量**，对云服务与边缘计算的安全设计提出了紧迫需求。

---

## 3. 硬件层面的安全测试
