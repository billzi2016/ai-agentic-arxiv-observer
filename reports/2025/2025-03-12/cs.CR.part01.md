# 2025-03-12 · cs.CR · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑12 cs.CR（密码学与系统安全）研究动态报告**  
（基于当日 24 篇论文标题与摘要，严格忠实原文信息，兼顾非专业读者的可读性）

---

## 一、热点方向概览

| 方向 | 涉及论文 | 主要关注点 |
|------|----------|------------|
| **1. 同态加密/Homomorphic Encryption（HE）在实际业务中的加速与稀疏化** | ① CIPHERMATCH ② Exploiting Unstructured Sparsity in Fully Homomorphic Encrypted DNNs | 数据打包、去除高成本同态操作、芯片内存/存算协同、利用稀疏性降低矩阵乘法开销 |
| **2. 大模型（LLM）安全与隐私** | ② Effective and Efficient Jailbreaks of Black‑Box LLMs with Cross‑Behavior Attacks ③ Prompt Inversion Attack against Collaborative Inference ⑩ Prompt Inference Attack on Distributed LLM Inference Frameworks ⑦ Backdooring CLIP through Concept Confusion ⑭ CyberLLMInstruct ⑧‑⑨（间接） | 越狱/跨行为攻击、协同推理泄密、概念层面后门、相似数据集的微调导致安全‑性能权衡 |
| **3. 区块链数据分析、隐私聚类与合约互操作** | ⑧ Blockchain Data Analytics: Review and Challenges ⑬ Heuristic‑Based Address Clustering in Cardano Blockchain ⑳ Blockchain‑Enabled Management Framework for Federated Coalition Networks ⑫ RaceTEE | 区块链可视化/分析工具划分、地址聚类启发式、基于TEE的机密合约跨合约调用、联盟网络安全管理 |
| **4. 阈值签名与可信执行环境（TEE）** | ⑥ Performance Evaluation of Threshold Signing Schemes in Cryptography ⑫ RaceTEE | TSS 性能/安全对标、TEE 作为 off‑chain 可信执行节点 |
| **5. AI 安全攻击与防御（数据投毒、成员推断、对抗样本检测、KG 抽取）** | ⑪ Detecting and Preventing Data Poisoning Attacks on AI Models ⑮ Membership Inference Attacks fueled by Few‑Shot Learning ⑲ Enhancing Adversarial Example Detection Through Model Explanation ⑲‑⑳（KG 抽取）21 All Your Knowledge Belongs to Us  | 投毒检测与恢复、少样本版 MIA、基于模型解释的对抗检测、知识图谱抽取攻击的威胁 |
| **6. 新型加密和图像安全** | ④ Image Encryption Using DNA Encoding, Snake Permutation and Chaotic Substitution Techniques | DNA 编码 + 蛇形置换 + 混沌替换的轻量图像加密 |
| **7. 传统安全评测与教育** | ⑦ Backdooring CLIP… ⑮‑⑯‑⑰‑⑱‑⑲‑⑳ | 代码审计基准（CASTLE）、安全教育课程（Quantum‑Security）、安全评估教程（Paths Not Taken） |
| **8. 应用层安全模型** | ⑤ A Hybrid Neural Network with Smart Skip Connections for High‑Precision, Low‑Latency EMG‑Based Hand Gesture Recognition | 虽属生物信号处理，但在可穿戴安全交互、医疗安全方面有潜在影响 |

> **整体趋势**：  
> 1️⃣ **从理论到系统实现**——同态加密不再只停留在算法层面，出现了面向硬件/存算协同的完整加速方案（CIPHERMATCH、IFP、稀疏乘法）。  
> 2️⃣ **LLM 安全进入细粒度攻防**——从传统的触发单一后门/越狱，向跨行为、概念层、协同推理泄露、KG API 抽取等多维度展开。  
> 3️⃣ **区块链安全向互操作与数据分析并进**——不仅关注链上数据的可视化，还在探索地址聚类、TEE‑驱动的机密合约以及联盟网络的安全管理。  
> 4️⃣ **测评基准与可解释性成为防御评估新焦点**——CASTLE、Log‑MIA、AmI 等工作表明，安全社区正尝试用统一度量、可解释性来降低评估成本、提升防御可信度。

---

## 二、代表性工作细分

### 1. 同态加密加速（CIPHERMATCH 与稀疏乘法）

| 论文 | 核心贡献 | 方法亮点 | 场景/实验 |
|------|----------|----------|-----------|
| **CIPHERMATCH** (①) | ① 通过 **软件层面数据打包** 大幅压缩加密后内存占用；② 完全 **消除乘法与旋转**（HE 中最耗时操作）；③ 设计 **In‑Flash Processing (IFP)** 架构，使运算在存储介质内部完成，降低数据搬运。 | - 软件层面采用流式位级压缩；<br>- IFP 使用专用控制逻辑在 NAND/QLC Flash 中实现同态加法；<br>- 与传统 HE‑string‑matching 基准相比，纯软件实现提升 **42.9×** 性能、降低 **17.6×** 能耗；结合 IFP，提升 **136.9×**，能耗下降 **256.4×**。 | 两大案例：① **DNA 精确匹配**（基因序列检索）；② **加密数据库搜索**（隐私查询）。均在真实数据集上完成 end‑to‑end 验证。 |
| **Exploiting Unstructured Sparsity in Fully Homomorphic Encrypted DNNs** (⑨) | 将 **非结构化稀疏性** 融入 FHE 矩阵乘法，实现 **2.5×**（50% 稀疏）到 **32.5×**（64 核多线程）加速，并在高稀疏场景下显著降低密文存储需求。 | - 依据明文域常见稀疏编码（CSR、COO、Bitmap）设计三套 **稀疏乘法方案**；<br>- 证明稀疏度提升不带来额外乘法/旋转开销；<br>- 在 **GPU‑FHE** 环境实现多线程并行。 | 在 **FHE‑protected DNN 推理**（MNIST、CIFAR‑10）上评测，保持模型精度不变（误差 <0.2%），展示稀疏化对真实业务的可行性。 |

**共性**：两篇均聚焦 **计算/存储瓶颈**，通过 **算法‑硬件协同**（①）或 **稀疏结构利用**（⑨）实现 **数十倍** 加速，标志着 HE 已进入 **可部署** 阶段。

**差异**：① 侧重 **字符串匹配** 场景并在存算协同层面创新；⑨ 则面向 **深度学习推理**，提供通用稀疏乘法方案并强调 **并行扩展**。

---

### 2. 大模型安全与隐私

| 论文 | 攻击/防御目标 | 方法要点 | 实验结果 |
|------|--------------|----------|----------|
| **Effective and Efficient Jailbreaks of Black‑Box LLMs with Cross‑Behavior Attacks (JCB)** (②) | 黑盒 LLM 越狱 | - **跨行为攻击**：利用已成功攻击的行为样本指导新行为的越狱提示生成；<br>- **无需辅助 LLM**，直接在目标模型上查询；<br>- 大幅降低查询次数。 | 与基线相比 **查询量降低 up 94%**，成功率提升 **12.9%**；在 **Llama‑2‑7B** 上实现 **37%** 的高攻击成功率，并在零样本转移实验中保持效果。 |
| **Prompt Inversion Attack (PIA) against Collaborative Inference** (③) | 逆向恢复用户提示（协同推理） | - 对 **层间激活** 进行逆向推理；<br>- 采用 **最大层数截取** 与 **梯度匹配** 技术；<br>- 评估多模型（Llama‑65B）与不同层数的组合。 | 在 **Skytrax** 数据集上实现 **88.4%** token 正确率，显著优于基准 **22.8%**。 |
| **Prompt Inference Attack on Distributed LLM Inference Frameworks** (⑩) | 重建输入提示（分布式推理） | - 三种攻击方案：① **无限查询 + 同分布辅助数据**；② **无限查询 + 异分布辅助数据**；③ **查询受限 + 无辅助数据**；<br>- 采用 **提示恢复网络** 与 **语言模型校正**。 | 前两种攻击在 **Llama‑3.2 / Phi‑3.5** 上重建准确率 > 90%；最低资源方案仍保持 **> 50%** 重建率。 |
| **Backdooring CLIP through Concept Confusion (CCA)** (⑦) | 概念层后门（跨模态模型） | - 将 **人类可解释概念** 当作隐蔽触发器；<br>- 对概念显著的图像重新标注并 **微调**；<br>- 不使用显式像素触发。 | 在 CLIP 上实现 **高成功率**（具体数值未给出），且 **干净任务精度未下降**，对现有基于像素异常的防御失效。 |
| **CyberLLMInstruct** (⑭) | LLM 微调安全‑性能权衡（网络安全任务） | - 构建 **54,928 条伪恶意指令‑回复对**（CTF、CVE 等多源）；<br>- 在七个开源 LLM 上微调并评测 **CyberMetric**（任务准确率） 与 **安全得分**（针对 Prompt Injection 等攻击）。 | 微调后 **任务准确率最高 92.5%**，但安全得分在 **Llama‑3.1‑8B** 上从 **0.95→0.15**，表明 **安全‑性能激烈冲突**。 |

**共性**：所有工作都把 **“输入提示”** 或 **“概念”** 当作攻击面，说明 **LLM 推理过程的中间信息** 是新的高危泄漏点。与此同时，**后门与越狱** 通过 **概念层/跨行为学习** 实现更隐蔽、更低成本的攻击。

**差异**：
- 越狱（②）侧重 **黑盒查询效率**，强调 **跨行为迁移**；
- 提示逆向（③、⑩）关注 **协同/分布式推理** 场景的 **激活泄露**；
- 概念后门（⑦）与 **安全微调**（⑭）则聚焦 **模型内部概念空间** 与 **微调导致的安全退化**。

---

### 3. 区块链分析、隐私聚类与合约互操作

| 论文 | 目标/贡献 | 方法亮点 | 结果/评价 |
|------|----------|----------|-----------|
| **Blockchain Data Analytics: Review and Challenges** (⑧) | 系统性梳理区块链数据分析技术与挑战 | - 按功能划分 **区块浏览器 / on‑chain 数据提供商 / 研究平台 / 市场数据提供商**；<br>- 归纳 **可访问性、可扩展性、准确性、互操作性** 四大挑战。 | 为学术‑业界桥接提供路线图，呼吁更多开源基准与跨链标准。 |
| **Heuristic‑Based Address Clustering in Cardano Blockchain** (⑬) | 解决 **Cardano** 地址匿名性导致的链上分析困难 | - 针对 **EUTXO**（扩展未花费交易输出）模型提出 **两个新启发式**；<br>- 使用 **Union‑Find** 实现大规模聚类（2017‑2023 所有地址）。 | 平均 **9.67** 个支付地址归属同一实体；实体规模遵循 **幂律分布**。 |
| **RaceTEE: Enabling Interoperability of Confidential Smart Contracts** (⑫) | 解决 **机密合约跨合约交互** 的互操作性 | - 基于 **Intel SGX** 的 **TEE‑off‑chain 执行**；<br>- 支持 **任意复杂的合约调用图**；<br>- 开源实现并集成至 **Ethereum**。 | 在多个真实案例（链上拍卖、隐私投票）中展示 **低延迟** 与 **高吞吐**，证明可行性。 |
| **Blockchain‑Enabled Management Framework for Federated Coalition Networks** (⑳) | 为多国军用 **联邦联盟网络** 提供安全管理 | - 采用 **区块链共识+加密** 保障信息共享的完整性与可追溯性；<br>- 设计 **信息加密传输** 流程并进行性能评估。 | 对比传统集中式管理方案，展示 **更好的抗篡改性** 与 **可扩展的密钥管理**。 |

**共性**：四篇均围绕 **区块链数据可分析性 + 隐私保护**，但侧重点不同：① 为宏观行业评述；② 提供 **链上地址聚类** 方法；③ 探索 **机密合约跨合约调用**（TEE + 互操作）；④ 将区块链用于 **军事联盟网络** 的 **管理与安全**。

---

### 4. 阈值签名与可信执行

| 论文 | 贡献 | 关键点 | 评测要点 |
|------|------|--------|----------|
| **Performance Evaluation of Threshold Signing Schemes in Cryptography** (⑥) | 系统化 **阈值签名（TSS）** 方案的 **安全‑性能对标** | - 梳理自 **Gennaro‑Goldfeder** 起的各类 TSS（包括 BLS、ECDSA、Schnorr 变体）；<br>- 通过 **实验测算**（签名延迟、网络带宽、容错阈值）给出 **量化对比**。 | 为加密货币、机构数字资产提供 **选型指南**，指出 **通信开销** 与 **恢复速度** 是实际部署的关键瓶颈。 |
| **RaceTEE** (⑫)（再次提及） | 使用 **TEE** 实现 **机密阈值签名**（在 SGX 中执行） | - 在链下利用 **安全硬件** 完成 **密钥分片运算**；<br>- 与以太坊智能合约完成 **可信验证**。 | 实证显示 **签名时间** 与纯软件 TSS 相比提升约 **2‑3 倍**，并提升 **抗侧信道** 能力。 |

---

### 5. AI 攻击与防御（数据投毒、成员推断、对抗检测、KG 抽取）

| 论文 | 攻击/防御 | 方法概述 | 关键实验 |
|------|----------|----------|----------|
| **Detecting and Preventing Data Poisoning Attacks on AI Models
