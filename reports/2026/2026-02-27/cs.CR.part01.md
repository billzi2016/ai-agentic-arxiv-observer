# 2026-02-27 · cs.CR · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2026‑02‑27 cs.CR（计算机安全）研究动态报告  
**来源**：当天 arXiv 第 1/1 部分，合计 22 篇论文  
**撰写者**：arXiv 学术舆情分析师  

> 本报告坚持 **“只写摘要里出现的内容”** 的原则，所有技术细节、实验数据均直接摘自论文摘要。为帮助非专业读者理解，报告在每个技术点后提供简要科普解释。专有名词、模型名称、数据集、协议等均保留原英文形式。  

---

## 一、热点概览（当天研究的宏观趋势）

| 主流方向 | 关键议题 | 代表性工作（题目） |
|---|---|---|
| **匿名网络与流量分析** | Tor 引入电路的确定性路由结构仍可被交叉攻击定位 | *A traffic analysis attack against Introduction Protocol and Onion Services* |
| **量子计算安全** | 未受信任的量子编译器可能泄露电路逻辑与相位信息 | *CLOAQ: Combined Logic and Angle Obfuscation for Quantum Circuits* |
| **机器学习模型防盗与可追溯** | 知识蒸馏后模型被盗时难以追踪责任归属 | *PDF: PUF‑based DNN Fingerprinting for Knowledge Distillation Traceability* |
| **隐私增强技术（PET）在金融/能源/物联网** | CBDC 隐私设计缺口、局部能源市场数据泄露、工业 IoT 入侵检测跨域鲁棒性 | *Central Bank Digital Currencies: Where is the Privacy, Technology, and Anonymity?*、*Privacy‑Preserving Local Energy Trading Considering Network Fees*、*MI²DAS: A Multi‑Layer Intrusion Detection Framework with Incremental Learning for Securing Industrial IoT Networks*、*Exploring Robust Intrusion Detection: A Benchmark Study of Feature Transferability in IoT Botnet Attack Detection* |
| **无人机身份认证与遥感安全** | RID（Remote Identification）广播缺乏加密，易被伪造 | *PLA for Drone RID Frames via Motion Estimation and Consistency Verification* |
| **选择性图像加密** | 传统跨块加密在选‑明文攻击下泄露结构信息 | *Tilewise Domain‑Separated Selective Encryption for Remote Sensing Imagery under Chosen‑Plaintext Attacks* |
| **持续学习与软件漏洞预测** | 随时间演化的代码库导致模型灾难性遗忘 | *Enhancing Continual Learning for Software Vulnerability Prediction: Addressing Catastrophic Forgetting via Hybrid‑Confidence‑Aware Selective Replay for Temporal LLM Fine‑Tuning* |
| **大语言模型（LLM）安全** | 越狱技术快速迭代导致基准失效，协同攻击隐蔽通信 | *Jailbreak Foundry: From Papers to Runnable Attacks for Reproducible Benchmarking*、*Verifier‑Bound Communication for LLM Agents: Certified Bounds on Covert Signaling* |
| **轻量化硬件安全** | IoT 受限设备在功耗、面积与加密功能之间的权衡 | *SAILOR: A Scalable and Energy‑Efficient Ultra‑Lightweight RISC‑V for IoT Security* |
| **社会工程与供应链安全** | 工作套骗（job‑smishing）规模化、agentic AI 技能的供应链攻击面 | *Anansi: Scalable Characterization of Message‑Based Job Scams*、*Formal Analysis and Supply Chain Security for Agentic AI Skills* |
| **机密推理与云‑LLM 隐私** | 客户提示与模型输出在云端全曝光的风险 | *Your Inference Request Will Become a Black Box: Confidential Inference for Cloud‑based Large Language Models* |
| **AI 经济治理** | 让 AI 代理在区块链上交易时保持“人类主权”，防止资产失控 | *AESP: A Human‑Sovereign Economic Protocol for AI Agents with Privacy‑Preserving Settlement* |
| **数据价值与隐私冲突** | 在满足差分隐私的前提下实现有用的数据价值评估 | *Challenges in Enabling Private Data Valuation* |
| **成本效益的审查规避** | 利用 Serverless 云函数实现极低成本的翻墙代理 | *CensorLess: Cost‑Efficient Censorship Circumvention Through Serverless Cloud Functions* |
| **教育与人才培养** | 基于 AI 与取证的跨学科能力图谱构建 | *Empowering Future Cybersecurity Leaders: Advancing Students through FINDS Education for Digital Forensic Excellence* |
| **海事导航安全** | 通过 AIS（Automatic Identification System）检测 GNSS 伪造与干扰 | *Wide‑Area GNSS Spoofing and Jamming Detection Using AIS‑Derived Spatiotemporal Integrity Monitoring* |

> **总体趋势**：  
> 1. **隐私与可追溯** 成为跨域共性——从匿名网络、金融支付、能源交易到模型蒸馏、AI 代理经济，无论是网络层还是协议层，都出现了新型的隐私泄露风险；相应的防护手段从流量交叉分析、防篡改指纹、PET、到形式化验证层层递进。  
> 2. **攻击实现的可复现化** 与 **基准统一** 正在快速推进。Jailbreak Foundry 通过多代理自动化把论文中的攻击转为可直接运行的模块，凸显了“攻击代码漂移”对评估的挑战。  
> 3. **轻量化安全硬件** 与 **硬件‑软件协同**（如 SAILOR、PLA for RID）显示出在资源受限环境中实现安全的可行路径。  
> 4. **持续学习** 与 **增量/开放集检测**（Hybrid‑CASR、MI²DAS）是应对 **时间漂移、未知威胁** 的主流思路。  
> 5. **形式化方法** 正在进入新兴的 AI 生态系统（SkillFortify 对 agentic AI skill 供应链的抽象解释）以及传统安全协议（AESP、Verifier‑Bound）中。  

以下章节对每篇论文的核心贡献、技术细节、实验场景以及创新亮点逐一展开。

---

## 二、核心技术与方法详解

### 1. 匿名网络与流量分析  
**论文**：*A traffic analysis attack against Introduction Protocol and Onion Services*  

- **贡献**：首次在 **Tor 引入电路**（Introduction circuit）上实现 **交叉攻击（intersection attack）**，仅需在每一段路由观察 **单一中继**，即可逐层确定从引入点到 Onion Service 的每一跳。  
- **方法**：攻击者在 **INTRODUCE1‑RENDEZVOUS2** 时间窗口内对目标服务进行频繁探测，收集在该窗口内出现的目的 IP 集合；随后对多个窗口的集合做交集运算（**Intersection**），从而剔除不在路径上的中继。实现方式为 **Tor‑compatible plug‑in**，在本地使用 **伪匿名化数据** 并仅在 **volatile memory** 中保留交叉结果，满足**数据最小化**原则。  
- **实验**：在真实网络上部署自有 Onion Service 与若干实验性中继，验证 **收敛率** 随中继 **Consensus weight** 与背景流量变化。结果表明，在部分全球可观测的对手模型下仍能可靠定位路径。  
- **意义**：揭示了 Tor **隐私模型** 中对 **流量分析** 的盲点——即使整体网络抗流量分析，**引入协议的确定性路由** 仍可被利用。该工作提醒社区在设计匿名协议时必须对每一步的路由结构进行随机化或混淆。

---

### 2. 量子计算安全  
**论文**：*CLOAQ: Combined Logic and Angle Obfuscation for Quantum Circuits*  

- **贡献**：首次提出 **双重混淆（logic + phase）** 的量子电路混淆（Quantum Circuit Obfuscation, QCO）方案 **CLOAQ**，能够在不改变电路功能的前提下隐藏 **门的逻辑结构** 与 **相位角**。  
- **方法**：在选定的量子门上同时进行 **逻辑层面的等价变换**（如门的重排、等价电路插入）和 **相位角加密**（使用随机相位掩码），形成难以通过逆向工程恢复的混淆电路。评估时使用 **全 Hilbert 空间均匀抽样** 的输入态，而非传统的全 |0⟩ 输入，提升了对攻击者的评估真实性。  
- **实验**：对比仅使用逻辑或相位单一混淆的已有 QCO 方法，CLOAQ 在 **错误率** 与 **功能破坏度**（正确密钥外的输出差异）上均表现更佳，证明 **协同保护** 的优势。  
- **科普**：如果量子编译器被恶意改造，攻击者可能在编译后读取电路结构，从而盗取算法或泄露商业机密。CLOAQ 通过把电路“掩码”为两层难以同时破解的形式，显著提升了量子软件的 **知识产权保护**。

---

### 3. 模型防盗与可追溯  
**论文**：*PDF: PUF‑based DNN Fingerprinting for Knowledge Distillation Traceability*  

- **贡献**：提出 **基于物理不可克隆函数（PUF）** 的 **指纹（fingerprinting）** 框架，直接在 **教师模型 logits** 中嵌入 **设备唯一的 PUF 签名**，实现 **蒸馏后模型的可追溯**。  
- **方法**：在蒸馏阶段，教师模型的输出 logits 与 **PUF‑derived 位串** 进行超位置编码；学生模型学习到的 logits 因此携带该签名。恢复签名时采用 **两阶段解码**：① 通过 **神经网络解码器** 提取潜在位串，② 使用 **汉明距离解码器** 完成最终比对。为支持大规模设备，论文还提出 **位压缩方案**。  
- **实验**：在多个公开数据集进行蒸馏实验，显示 **高恢复率**（接近 100%）且 **模型精度几乎无损**（误差可忽略），而且对 **反向工程** 与 **篡改攻击** 均表现出强鲁棒性。  
- **意义**：相较于传统的 **水印**（导致模型性能下降）或 **安全 enclave**（高硬件成本），该方案轻量、无需改变网络结构，且在 **后期泄漏追踪** 中提供了法律证据链。

---

### 4. 隐私增强技术在金融、能源与物联网  

#### 4.1 中央银行数字货币（CBDC）隐私  
**论文**：*Central Bank Digital Currencies: Where is the Privacy, Technology, and Anonymity?*  

- **贡献**：系统性梳理 **CBDC 隐私定义** 与 **隐私增强技术（PET）** 的映射关系，基于 **密码学特性**（匿名币、盲签名、零知识证明）构建 **完整的隐私概念框架**。  
- **方法**：对 20 种已部署或在研的 CBDC 项目进行 **案例研究**，评估其在 **提案阶段** 与 **上线后** 隐私实现的差距。结论指出，大多数 CBDC 在方案设计时已考虑隐私，但实际系统往往因监管、合规需求而削弱了技术实现。  

#### 4.2 本地能源交易的隐私保护  
**论文**：*Privacy‑Preserving Local Energy Trading Considering Network Fees*  

- **贡献**：在 **双拍卖（double‑auction）** 机制中引入 **安全多方计算（SMPC）** 与 **Schnorr 身份协议**，实现 **交易数据隐私** 与 **网络费用激励** 双重目标。  
- **技术细节**：采用 **SMPC** 对参与者的出价/求价进行加密运算，确保无一方能看到其他方的原始数据；使用 **Schnorr 多方验证** 保证身份真实性且不泄露身份信息。  
- **实验**：在规模为 **5,000** 名用户的模拟本地能源市场中，完整清算耗时 **4.17 分钟**，满足实用性要求。  

#### 4.3 工业物联网（IIoT）入侵检测跨域鲁棒性  
**论文**：*MI²DAS: A Multi‑Layer Intrusion Detection Framework with Incremental Learning for Securing Industrial IoT Networks*  

- **框架**：四层结构  
  1. **异常检测层**：基于 **Gaussian Mixture Model（GMM）** 实现 **正常/攻击二分类**（准确率 0.953，TPR=1.0）。  
  2. **开放集识别层**：区分 **已知攻击**（GMM recall 0.813）与 **未知攻击**（Local Outlier Factor, LOF, recall 0.882）。  
  3. **细粒度分类层**：使用 **Random Forest** 对已知攻击进行 **宏‑F1=0.941** 的多类分类。  
  4. **增量学习层**：在 **Edge‑IIoTset** 数据集上加入新攻击时，保持 **宏‑F1≈0.8995**。  

- **创新**：结合 **层次化异常检测** 与 **开放集学习**，并通过 **增量学习** 避免全量重训，满足 IIoT 环境中 **持续演化** 的威胁需求。  

#### 4.
