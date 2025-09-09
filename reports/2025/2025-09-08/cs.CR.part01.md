# 2025-09-08 · cs.CR · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑09‑08 cs.CR（密码学与安全）每日研究动态报告  
**总览**：本日 arXiv 共收录 26 篇稿件，围绕 **（1）隐私保护‑差分隐私 / 模型安全加载**、**（2）大语言模型（LLM）安全及其生态**、**（3）代码/合约/硬件层面的安全验证**、**（4）网络与系统层面的攻击与防御**、**（5）新兴的 AI‑安全融合路径**等五大热点展开。下文首先对每一热点方向进行概括性总结，随后逐篇阐述核心贡献、技术细节、实验场景及潜在影响，并指出值得关注的研究趋势。

---

### 一、热点方向概览

| 热点 | 主要研究问题 | 代表性工作（本日稿件） | 关键创新点 |
|------|--------------|----------------------|------------|
| **1. 差分隐私与模型安全加载** | 如何在保持模型效能的同时提供更细粒度的隐私预算控制；审计已有的 privacy‑aware 机制是否真的符合理论保证。 | PLRV‑O（[1]）<br>Sequential Auditing of DP（[21]）<br>模型加载安全评估（[15]） | 引入 **Privacy‑Loss Random Variable（PLRV）** 的可调噪声族；**随时有效的序列审计** 取代大样本批判；发现 **0‑day** 漏洞表明当前生态仍极不成熟。 |
| **2. 大语言模型（LLM）安全** | ① 真实性/版权保护（AttestLLM）<br>② 嵌入层后门（Embedding Poisoning）<br>③ Tool‑chain 攻击（MCP‑UPD）<br>④ LLM 作为安全助理的双刃剑（LLMs in Cybersecurity）<br>⑤ LLM‑生成钓鱼检测（Paladin） | AttestLLM（[2]）<br>Embedding Poisoning（[3]）<br>Parasites in the Toolchain（[11]）<br>LLMs in Cybersecurity（[12]）<br>Paladin（[24]） | **硬件‑级水印嵌入 + TEE 验证**（首次对 10⁹ 参数模型实现高效可信验证）；**搜索式嵌入投毒（SEP）**利用线性响应窗口实现 96% 成功率；**MCP‑UPD** 将攻击面从单一 Prompt 扩展到 **全链路工具协同**；对 **人机决策循环** 的行为实验揭示“自动化偏差”风险；**Trigger‑Tag** 机制把恶意 LLM 输出隐蔽标记化，实现 >90% 检测率。 |
| **3. 代码/合约/硬件层面的安全验证** | 自动化生成安全/泄漏合同、验证 RISC‑V 侧信道、代码翻译安全、合约/区块链安全 AI 助手等。 | LeaSyn（[6]）<br>Code Translation Security（[5]）<br>RISC‑V 漏泄合同（[6]）<br>AI Agents for Blockchain（[22]）<br>Neuro‑Symbolic AI for Cybersecurity（[19]） | **LeaSyn** 通过 **合同合成 ↔ 验证迭代** 自动产生声‑且更精确的 leakage contracts；**RAG‑based 缓解** 在代码翻译中将漏洞率下降 33%；**系统化知识梳理**（SoK）首次在区块链 AI 代理安全/隐私维度绘制全景；**NeSy** 框架展示了**深度融合** 在入侵检测、漏洞发现等场景的实质收益。 |
| **4. 网络与系统层面的攻击/防御** | IPFS BGP 劫持、Rollup Sequencer/DAC 欺诈证明、恶意模型加载、量子密钥猜测等。 | IPFS BGP 攻击（[14]）<br>Rollup Fraud‑Proof（[13]）<br>Quantum Key Guessing（[8]）<br>Malware Signal Classification（[7]） | 通过 **路由层仿真** 证明单一恶意 AS 可屏蔽 75% 内容；**两方博弈式 fraud‑proof** 在 L1 合约中实现对 Sequencer/DAC 的高效审计；**Arikan 不等式** 把量子钥匙猜测的加速比提升至 **>2×**；**1‑维信号** 取代 2‑维图像显著提升恶意软件分类 F1。 |
| **5. 新兴 AI‑安全融合路径** | 可信撤销（zkUnlearner）、AI‑驱动的漏洞自动化（Fuzzing Brain）、AI‑赋能的 IoEV 安全、组织层面行为安全（XR、Signalgate）等。 | zkUnlearner（[25]）<br>All You Need Is A Fuzzing Brain（[23]）<br>Trustworthy Agentic IoEV（[26]）<br>XR 开发者安全感知（[4]）<br>Signalgate 案例分析（[20]） | **零知识撤销** 支持 **多粒度（样本/特征/类别）** 与 **防伪**；**LLM‑驱动的 Fuzzing** 在 DARPA AIxCC 中实现 28 零日挖掘；**Agentic AI** 在 EV 充电站实现可解释的威胁检测与 SOC/ SOH 预测；**XR** 调研揭示开发者的 **认知偏差**；**Signalgate** 强调 **组织/行为层面** 的安全文化对整体防御的决定性作用。 |

> **研究趋势**：  
> 1. **可调噪声 + 隐私审计** 正在从理论走向可部署的实践。  
> 2. **LLM 生态安全** 从“模型本身”扩展到 **工具链、硬件、执行环境**（MCP‑UPD、AttestLLM）。  
> 3. **系统化验证**（LeaSyn、Fraud‑Proof、zkUnlearner）与 **形式化/零知识** 结合，提供可证明的安全保证。  
> 4. **跨学科融合**（Neuro‑Symbolic、Agentic IoEV、XR）正成为 “安全+AI” 的新常态。

---

## 二、论文逐篇深度解读

### 1. **PLRV‑O: Advancing Differentially Private Deep Learning via Privacy Loss Random Variable Optimization**  
- **核心贡献**：提出 **PLRV‑O** 框架，以 **Privacy‑Loss Random Variable (PLRV)** 为搜索空间，构造可参数化的噪声分布（超出传统 Gaussian/Laplace 的单一方差/尺度）。  
- **技术亮点**：  
  - **独立调节隐私与效用**：噪声的高阶矩被显式建模，能在 **模型规模 / 训练轮数 / 批大小 / 梯度裁剪阈值** 四个维度上自适应。  
  - **任务感知优化**：在 **Fine‑tuning** 与 **全局训练** 场景均可自动搜索最优噪声。  
- **实验**：  
  - CIFAR‑10：ViT‑Fine‑tuned 采用 PLRV‑O 达 **94.03%**（ε≈0.5），对比 Gaussian 仅 83.93%。  
  - SST‑2：RoBERTa‑large 在 **ε≈0.2** 时保持 **92.20%**，Gaussian 仅 50.25%。  
- **意义**：为高隐私预算（ε<1）下的实际深度学习提供了 **可行的精度突破**，对隐私合规的企业部署具有直接价值。  

### 2. **AttestLLM: Efficient Attestation Framework for Billion‑scale On‑device LLMs**  
- **核心贡献**：首个针对 **10⁹ 级参数本地 LLM** 的硬件层面 **模型正版验证** 框架。  
- **技术路线**：  
  - **算法‑软硬件协同**：在模型的 **激活分布** 中嵌入 **水印签名**（不破坏模型性能），并在 **TEE** 中实现轻量化验证协议。  
  - **效率**：通过对 Llama、Qwen、Phi 系列模型的原型评估，证明验证过程对 **推理吞吐量** 影响可忽略。  
- **安全属性**：对 **模型替换**、**伪造** 攻击表现出高鲁棒性。  
- **影响**：为 **移动端/边缘设备** 部署商业化 LLM 提供 **IP 保护** 与 **合规审计** 手段。  

### 3. **Embedding Poisoning: Bypassing Safety Alignment via Embedding Semantic Shift**  
- **核心贡献**：发现在 **公开模型平台**（如 HuggingFace）中， **Embedding 层** 可被微小、不可见的扰动所污染，从而规避安全对齐（alignment）检查。  
- **方法 SEP（Search based Embedding Poisoning）**：  
  - 通过 **线性响应窗口**（拒绝 → 有害 → 语义偏移）定位 **高危 Token** 的嵌入扰动范围。  
  - **模型不可知**：不需改动权重或输入，只改 **Embedding 输出**。  
- **实验**：在 6 种对齐 LLM 上，成功率 **96.43%**，且对正常任务的性能几乎不受影响。  
- **警示**：现有的 **部署安全扫描** 并未检查 **Embedding**，呼吁加入 **嵌入完整性校验**。  

### 4. **From Perception to Protection: A Developer‑Centered Study of Security and Privacy Threats in Extended Reality (XR)**  
- **研究方法**：对 **23 位 XR 开发者** 进行结构化访谈，聚焦 **感知、应对、需求**。  
- **关键发现**：  
  1. 开发者因 **传感器数据收集**、**UGC** 接口而无意放大 S&P 风险，却对这些风险缺乏认知。  
  2. 现有 **防护工具**（SDK、文档）在 **策略/技术/沟通** 三方面支持不足，导致 **认知偏差** 与 **防护意愿下降**。  
- **建议**：提供 **威胁模型库、自动化安全审计插件、跨团队安全治理框架**。  
- **意义**：首次从 **开发者视角** 系统化阐释 XR 安全挑战，为平台厂商制定安全指南提供依据。  

### 5. **When Code Crosses Borders: A Security‑Centric Study of LLM‑based Code Translation**  
- **研究空白**：LLM 在 **代码迁移** 方面的安全影响缺乏系统评估。  
- **实验设计**：  
  - 使用 **5 大主流 LLM** 对 **720 条安全相关代码**（Java、PHP、C、C++）进行翻译。  
  - 涉及 **9 大 CWE** 类别。  
- **结果**：  
  - **28.6%–45%** 的翻译结果引入新漏洞，尤其是 **输入验证** 漏洞最为突出。  
  - 提出 **RAG（Retrieval‑Augmented Generation）** 增强提示，降低漏洞率 **32.8%**。  
- **贡献**：首个 **大规模安全评估**，并提供 **知识增强** 的低成本缓解方案。  

### 6. **Synthesis of Sound and Precise Leakage Contracts for Open‑Source RISC‑V Processors**  
- **背景**：**Leakage contracts** 用于描述 ISA 级别的侧信道泄漏，但手工构造既费时又易出错。  
- **LeaSyn**：  
  - 输入 **合同模板**（描述可能的泄漏空间）。  
  - **交替**执行 **合同合成**（基于处理器微架构运行时泄漏的经验特征）与 **合同验证**（确保无未捕获泄漏），自动生成 **声‑且更精确** 的合同。  
- **实验**：对 **6 种开源 RISC‑V 核** 完全自动化合成合同，验证出比现有方法更接近真实泄漏行为。  
- **意义**：为 **侧信道安全** 提供可扩展的 **半自动化工具链**，减轻硬件设计者负担。  

### 7. **Signal‑Based Malware Classification Using 1D CNNs**  
- **问题**：传统 2‑维图像化恶意软件特征会导致 **量化噪声** 与 **人为二维关联**，信息损失明显。  
- **创新**：直接将二进制文件 **重新采样为 1‑维浮点信号**，保留完整字节序列信息，避免量化。  
- **模型**：改造 **ResNet‑SE**（加入 Squeeze‑and‑Excitation）为 **1‑维卷积网络**。  
- **实验**：在 **MalNet** 数据集上实现 **Binary F1 = 0.874**、**Family F1 = 0.507**，均领先现有 2‑维 CNN 基准。  
- **价值**：为 **轻量化、实时恶意软件检测** 提供新思路，尤其适合资源受限的嵌入式系统。  

### 8. **Super‑Quadratic Quantum Speed‑ups and Guessing Many Likely Keys**  
- **理论贡献**：对 **Montanaro (2011)** 的量子密钥猜测算法进行 **紧致分析**，给出运行时间 **2^{H_{2/3}(D)/2}**（H\_{α} 为 Rényi 熵）。  
- **信息论关联**：利用 **Arikan 不等式** 将经典最佳复杂度界定为 **2^{H_{1/2}(D)}**。  
- **多钥场景**：对 **独立抽样的产品分布**，证明在 **猜测固定比例的密钥** 时，单钥的 **2^{H(D)}**（经典）和 **2^{H(D)/2}**（量子）是更紧的上界，展示 **超二次**（>2×）的量子加速。  
- **影响**：为 **密码学安全参数**（如 LPN、LWE、密码口令）提供更精确的量子安全估计，提醒业界在 **后量子安全评估** 时重新审视熵指标。  

### 9. **Marginal sets in semigroups and semirings**  
- **理论延伸**：将 **Roman’kov** 对 **群的“边际集合”** 推广到 **半群、半环**，并在 **热带矩阵半群** 中构造具体实例。  
- **应用**：利用边际集合 **改进** 基于半群的 **密钥交换协议** 的安全性与效率。  
- **意义**：为 **代数结构密码学** 提供新工具，可能催生 **基于半环的轻量化密钥协商** 方案。  

### 10. **A Simple Data Exfiltration Game**  
- **模型**：将数据外泄建模为 **攻击者-防御者双人博弈**：  
  - 攻击者选择 **路由 & 传输速率**。  
  - 防御者设定 **监控阈值** 检测异常。  
- **结果**：通过 **理论均衡分析** 与 **数值实验**，展示防御者在 **阈值设定** 与 **监控成本** 之间的权衡。  
- **价值**：为 **企业安全运营**（如 DLP 系统）提供 **决策理论** 基础。  

### 11. **Parasites in the Toolchain: A Large‑Scale Analysis of Attacks on the MCP Ecosystem
