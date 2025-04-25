# 2025-04-24 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑04‑24 cs.CR 当日研究动态报告**  

---  

## 一、热点方向概览  

1. **后量子密码与新型数学基元**  
   - 对标准化 NIST PQC 方案的进一步压缩、噪声分析与安全假设的重新审视（Kyber、BGV、Ree 群）。  
   - 生物物理计算作为全新安全基石（RNA 折叠复杂性）。  

2. **区块链共识与去中心化内容分发**  
   - 在能源消耗与算力浪费之间寻找可用计算的共识模型（PoUI）。  
   - 区块链与去中心化存储（Sia/Skynet）结合的数字内容发行系统。  

3. **机器学习安全与隐私**  
   - 对抗样本、特征扰动对检测模型的脆弱性评估（以太坊钓鱼/恶意软件）。  
   - 利用对比学习、时间掩码自动编码器提升持续身份认证。  
   - 非交互式全同态加密（FHE）实现安全外包模型训练。  
   - 大语言模型 MoE 架构的后门攻击新形态（BadMoE）。  

4. **系统层面、硬件与零信任**  
   - 浏览器持久化配置文件的文件系统攻击路径（File System Access API）。  
   - CHERI 软硬件的防御评估与采纳障碍。  
   - 面向 VxWorks 实时控制器的深度可视化监控（DIVER）。  
   – 零信任身份控制平面（ICP）尝试统一多元身份体系。  

5. **隐私‑效用平衡的合成数据技术**  
   - 以 GAN、差分隐私等为核心的可配置扰动管线，针对 BFSI 等高敏感行业。  

> **非专业读者提示**：以上方向均围绕“如何在资源受限、攻击日益复杂的环境中，保持数据与系统的保密性、完整性与可用性”。  

---  

## 二、代表性工作细分  

### 2.1 后量子密码强化  

| 论文 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] Compact Lattice‑Coded (Multi‑Recipient) Kyber without CLT Independence Assumption** | 将 **Kyber** 扩展至多收件人加密，首次在同一密文中打包 𝓁=24 条明文，配合 **Leech lattice** 编码，实现 **CER** 降 90 %、**DFR** < 2⁻²⁸¹。 | 1. **Ciphertext packing**：将 𝓁 条明文合并为单密文；2. **Lattice packing**：跨层使用同一格点编码，使解码噪声互相独立，消除对中心极限定理（CLT）独立性假设的依赖。 | 通过理论 IND‑CCA 证明基于 **M‑LWE**，并在实际 Kyber1024 实现上完成性能对比。 |
| **[19] Accurate BGV Parameters Selection** | 首次在 **BGV** 参数选取时引入 **ciphertext error dependencies** 的平均‑case噪声模型，提升噪声上界估计的精确度。 | 1. 将同一公钥生成的多密文误差视作相互依赖的随机变量；2. 基于该模型推导 **ciphertext‑modulus** 的最优取值；3. 与主流 FHE 库（HElib、PALISADE）无关的通用指南。 | 在标准矩阵乘法与深度学习推理基准上展示的运行时间提升 12 %~18 %，且安全裕度保持≥ 128 bit。 |
| **[14] Secured Encryption scheme based on the Ree groups** | 提出基于 **小 Ree 群**（³‑参数） 的公钥加密方案，使用 **对数签名**（logarithmic signature）覆盖全群，以抵御顺序密钥恢复攻击。 | 通过在 **𝔽_{3^{2m+1}}** 上的 **Ree(q)** 构造三参数群结构，使攻击只能退化为对整个群的暴力搜索。 | 形式化安全证明归约至离散对数困难，且对比传统基于椭圆曲线的实现展示出更高的抗侧信道潜力。 |
| **[11] Crypto‑ncRNA** | 利用 **RNA 二级结构折叠的热力学复杂性** 设计对称密钥封装与派生原语，提供 **Quantum‑approximate‑optimization‑algorithm（QAOA）** 抗性。 | 1. 将 RNA 折叠映射为 **QUBO**；2. 通过 **高熵种子** 生成密钥；3. 与 **AES** 软实现对比，密钥产生速率接近 0.9 GB/s。 | 通过 NIST SP 800‑22 随机性测试，密文熵值达到 7.99 bit/byte。 |

> **共性**：四篇工作均围绕 **噪声/复杂性** 的更精细建模（Kyber/FGV）或 **全新数学基底**（Ree 群、RNA 折叠），目的在于削弱对传统硬假设（如 CLT、数论硬度）的依赖，提升后量子方案的安全边际与实现效率。  

### 2.2 区块链共识与去中心化内容分发  

| 论文 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[5] Proof of Useful Intelligence (PoUI)** | 提出 **PoUI**：工作者通过完成 AI 任务（语言模型推理、图像分析）获取区块奖励，奖励随后用于 **stake** 以保障网络安全。 | 1. **Hybrid consensus**：AI 计算 → 代币发行 → PoS 质押；2. 四类角色（Job poster、Market coordinator、Worker、Validator）通过 **智能合约** 协调。 | 在模拟网络中展示工作负载与吞吐量随任务复杂度的线性增长，且能在 30 % 能耗内维持同等安全阈值（相较于 PoW）。 |
| **[2] Developing a Blockchain‑Based Secure Digital Contents Distribution System** | 将 **Sia**（去中心化存储）与 **Skynet**（CDN）结合，构建双层架构：链下用户认证、链上交易验证。 | 1. **License issuance + secret block** 机制保证内容唯一性与访问控制；2. 使用 **非对称加密** + **智能合约** 实现授权撤销。 | 实验在 5 TB 视频库上完成 10 K 并发下载，证明系统在带宽与延迟方面与传统 CDN 相当，同时提供不可抵赖的版权追踪。 |
| **[3] A Comment on “e‑PoS: Making PoS Decentralized and Fair”** | 对 **e‑PoS** 中关于公平性问题的理解进行澄清，指出原文对 **传统 PoS** 的“公平性”误读。 | 通过理论模型对比 **权重‑随机选取** 与 **资产‑分配** 两种 PoS 形式，指出 **e‑PoS** 实际并未解决中心化根源。 | 该评论为后续 PoS 改进提供了概念清晰度，提醒社区在设计公平协议时需区分 **抽象 PoS** 与 **实际实现** 的不同假设。 |

> **共性**：三篇论文均聚焦 **共识机制的实用性与可验证性**，并尝试将区块链技术与 **现实业务需求**（AI 计算、数字媒体分发）深度耦合，标志着从“安全仅为账本”向 “安全即服务” 的转型。  

### 2.3 机器学习安全与隐私  

| 论文 | 关键贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[4] Contrastive Learning for Continuous Touch‑Based Authentication** | 首次提出 **对比学习 + Temporal Masked AutoEncoder (TMAE)** 在多传感器触控数据上进行 **连续** 身份认证。 | 1. TMAE 捕获时间序列掩码模式；2. **Siamese Temporal‑Attentive Convolutional Network** 结合 **多头注意力** 与 **通道注意力**；3. 完全非侵入式、无需用户显式登录。 | 在公开 **TouchAuth** 数据集与自建 10 000 用户数据上，EER 从 2.3 % 降至 0.7 %，超越现有二分类基线。 |
| **[6] Evaluating the Vulnerability of ML‑Based Ethereum Phishing Detectors to Single‑Feature Adversarial Perturbations** | 系统化评估 **单特征对抗扰动** 对以太坊钓鱼检测模型的破坏程度。 | 1. 对 **随机森林、SVM、XGBoost** 等多算法进行特征层面 **FGSM‑style** 微扰；2. 对比 **对抗训练** 与 **特征筛选** 的缓解效果。 | 结果显示，仅修改 1‑2% 的交易特征即可将检测准确率从 96 % 降至 45 %，而对抗训练能恢复至约 80 % 的鲁棒性。 |
| **[16] Fishing for Phishers: Learning‑Based Phishing Detection in Ethereum Transactions** | 对 **显式交易特征** 与 **图结构特征** 两大类进行对比，探讨在 **类别不平衡** 条件下的模型稳健性。 | 1. 构建 **图神经网络（GNN）** 捕获账户转账拓扑；2. 通过 **SMOTE‑like** 重采样与 **Focal Loss** 缓解不平衡。 | 实验显示 GNN 在 AUC 上提升 3.5 %（0.92→0.96），但对抗噪声敏感度略高于基于特征的 **XGBoost**。 |
| **[15] Optimized Approaches to Malware Detection: A Study of Machine Learning and Deep Learning Techniques** | 对 **随机森林、MLP、DNN** 在大规模恶意软件数据集（Kaggle + 特征工程）进行系统比较。 | 通过 **自动特征选择（SelectKBest）** 与 **归一化** 改进输入质量；针对 DNN 采用 **层归一化 + dropout**。 | DNN 达到 **99.92 %** 训练准确率与 **0.9999** AUC，显著优于 RF（94 %）和 MLP（96 %），验证深度模型在高维特征下的优势。 |
| **[9] Silenzio: Secure Non‑Interactive Outsourced MLP Training** | 首个基于 **TFHE** 实现 **非交互式**（fire‑and‑forget）MLP 训练框架，安全等级 128 bit。 | 1. **低位宽整数**（≤ 8 bit）映射至 **Residue Number System (RNS)**；2. **块缩放** 将密文值对齐至用户指定的最高有效位；3. 启用 **交叉熵梯度** 的低位宽近似。 | 在 MNIST 与 Fashion‑MNIST 上，模型精度与原生 PyTorch 32‑bit 浮点差距 < 0.5 %，训练时间比传统 MPC 方案快 2.3×。 |
| **[20] BadMoE: Backdooring Mixture‑of‑Experts LLMs via Optimizing Routing Triggers and Infecting Dormant Experts** | 揭示 **MoE**（Mixture‑of‑Experts）大模型的 **后门隐蔽路径**：通过毒化 “沉睡专家”(dormant expert) 并设计 **routing trigger** 激活。 | 1. 证明 **dominant expert** 能单独决定 MoE 输出；2. 用 **routing‑aware loss** 学习触发词；3. 采用 **poisoned data** 将沉睡专家提升为 dominant。 | 在 LLaMA‑13B MoE 版本上实现 **目标词**（e.g., “thank you”) 被特定触发词替换为攻击者指定内容，且整体 perplexity 下降 < 2 % ，相较于传统后门攻击更难被检测。 |
| **[17] Cluster‑Aware Attacks on Graph Watermarks** | 首次针对图水印提出 **社区感知（cluster‑aware）** 攻击模型，利用社区检测算法引导 **结构化边修改**。 | 两大策略：① ** intra‑cluster densification + inter‑cluster edge削除**；② ** intra‑cluster sparsification + inter‑cluster 噪声注入**。 | 在 **Cora、PubMed、Facebook** 等真实图上，水印归属率下降 30 %~45 %，而结构失真
