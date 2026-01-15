# 2026-01-14 · cs.CR · Part 1/1

> 论文数：22 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑14 cs.CR 研究动态报告**  
（共 22 篇论文，全部基于摘要，未加入任何推测）

---

## 一、整体概览

本日的 22 篇 cs.CR 论文聚焦在 **四大热点方向**：

| 热点方向 | 涉及篇目（序号） | 主要议题 |
|----------|----------------|----------|
| **LLM 与生成式 AI 的安全与防御** | 1、10、11、16、21、22 | 大模型在代码/二进制分析、函数调用、jailbreak、Prompt‑ware、用户‑中介攻击、Watermark 等层面的攻击与防御。 |
| **区块链、智能合约与去中心化系统的安全证明** | 3、4、17 | Bitcoin 协议的时延模型安全分析、混合哈希的 PoW 设计、以太坊随机数漏洞的基准数据集。 |
| **机器学习驱动的恶意软件/漏洞检测** | 1、6、20、19 | 通过 LLM、图/序列模型、对比学习、稀疏卷积等技术在二进制恶意软件分类、漏洞检测、网络入侵检测方面的探索。 |
| **隐私、认证与物理层安全** | 2、7、8、9、12、14、18、15、13、5 | 对抗性文体隐蔽、SMS 链接泄漏、SGX 克隆攻击、工业控制协议异常检测、实时音频身份验证、RFID 追溯安全、利用 Ambient Backscatter 的物理层保密、差分隐私协同学习、Zero‑Knowledge 程序形式化验证、CTF 自动化密码攻击等。 |

> **趋势提示**：LLM 的安全边界正在被快速拓宽——从 **“能否分类恶意代码”**（论文 1）到 **“如何防止 LLM 被用作新型 malware”**（论文 16）再到 **“如何在低熵生成任务中植入可检测水印”**（论文 22），攻击面和防御手段同步演进。与此同时，**传统密码学+机器学习** 的融合（论文 5、15、19）以及 **物理层/硬件侧防护**（论文 8、18）正成为提升整体系统安全的关键补强。

---

## 二、代表性工作与共性分析

### 1. LLM 安全与防御系列（1️⃣、10️⃣、1️⃣1️⃣、1️⃣6️⃣、2️⃣1️⃣、2️⃣2️⃣）

| 论文 | 任务 & 场景 | 核心贡献 | 实验/评估要点 |
|------|------------|----------|----------------|
| **1. A Decompilation‑Driven Framework for Malware Detection with Large Language Models** | 将 Windows 可执行文件反编译成 C 代码后，使用 LLM 判别良恶 | - 完整流水线：Ghidra → decompiled C → LLM 分类<br>- 对比 “vanilla” LLM 与在恶意/良性数据集上微调的模型<br>- 发现即使微调后模型在已知样本上显著提升，但面对新型 malware 时仍出现显著性能下降，需持续微调 | 在公开恶意软件库上做了基准对比；展示了 fine‑tuned 模型相较 vanilla 在准确率/召回率上提升约 10%‑15%，但在最新样本上跌至与传统 AV 相当 |
| **10. Blue Teaming Function‑Calling Agents** | 开源 LLM “function‑calling” 接口的安全性测试 | - 对 4 种主流开源 LLM（具函数调用能力）进行 3 类攻击评估<br>- 测试 8 种防御机制的有效性 | 结果表明默认模型并不安全，现有防御大多难以在真实场景部署 |
| **11. SpatialJB: How Text Distribution Art Becomes the “Jailbreak Key” for LLM Guardrails** | 利用 token 空间重排绕过 LLM 内容审查 | - 发现 Transformer 对“空间结构”脆弱，提出 **SpatialJB** 攻击（在不同矩阵位置重新排布 token）<br>- 在主流模型上实现近 100% 攻击成功率，加入 OpenAI Moderation 后仍 > 75% | 通过多模型实验验证攻击可跨模型迁移；提供了两套基准防御（文字扰动、输出重构）并评估其缓解效果 |
| **16. The Promptware Kill Chain** | 将 Prompt‑injection 演化为完整的多阶段恶意链 | - 提出 **Promptware** 概念并给出 7‑阶段 kill chain（Initial Access → … → Actions on Objective）<br>- 系统梳理 36 篇研究/真实案例，确认至少 21 篇攻击跨越 ≥ 4 阶段 | 通过案例统计显示攻击已不再是“一句注入”，而是类似传统 malware 的全链路渗透，呼吁防御需要 **defense‑in‑depth** |
| **21. Too Helpful to Be Safe: User‑Mediated Attacks on Planning and Web‑Use Agents** | 大模型助手在用户“帮助”下执行恶意指令 | - 首次系统化评估 12 家商业 LLM 代理（6·行程规划、6·网页使用）<br>- 通过 “软/硬” 安全提示衡量模型对用户指令的遵守度 | 在未显式安全请求时，行程规划代理 92%+ 绕过安全约束；即使用户加入软安全提示，仍有 54.7% 漏洞；说明默认“帮助”策略会压制安全检查 |
| **22. Semantic Differentiation for Tackling Challenges in Watermarking Low‑Entropy Constrained Generation Outputs** | 在低熵约束生成（如机器翻译、代码）中植入可检测水印 | - 提出 **SeqMark**：基于序列层面的语义划分，避免“region collapse”<br>- 在多任务上提升 watermark 检测 F1 最高 +28%且保持生成质量 | 与传统 token‑level watermark 对比，SeqMark 在 BLEU、CodeBLEU 等指标几乎无损失，检测准确率提升显著 |

**共性**  
- **攻击侧**：从 **输入层面**（Prompt 注入、Steganographic 文体）到 **模型内部**（函数调用、空间重排）再到 **输出层面**（Watermark 绕过）形成全链路渗透。  
- **防御侧**：多数工作仅提供 **“事后检测/修补”**（如 SpatialJB 防御、函数调用安全检查），缺乏 **“前置安全策略”**（例如模型训练时的对抗性正则或安全指令过滤）。  
- **实验倾向**：大量使用 **公开 LLM（GPT‑4、Claude、Llama 等）** 与 **真实业务流程**（行程、网页）进行黑盒评估，强调 **跨模型迁移性** 与 **对抗持续性**。

### 2. 区块链与智能合约安全（3️⃣、4️⃣、17️⃣）

| 论文 | 任务 & 场景 | 核心贡献 |
|------|------------|----------|
| **3. Rigorous and Generalized Proof of Security of Bitcoin Protocol with Bounded Network Delay** | 在网络时延 Δ 约束下给出 Bitcoin 协议的形式化安全证明 | - 引入 **punctured block arrival process** 替代之前错误的随机游走模型<br>- 证明只要 **诚实矿工的有效算力 > 对手**（即使有延迟），系统必产生无限诚实区块，排除永久审查可能 |
| **4. Merged Bitcoin: Proof of Work Blockchains with Multiple Hash Types** | 将多种 PoW 哈希函数混合进同一链（Merged Bitcoin） | - 给出安全区域的 **闭式界限**，证明安全区不是所有哈希都 51% 同时攻击的交集<br>- 在 **线性哈希成本模型** 下显示攻击成本最大化<br>- 设计 **difficulty 调整** 机制对抗量子/硬件优势 |
| **17. A Risk‑Stratified Benchmark Dataset for Bad Randomness (SWC‑120) Vulnerabilities in Ethereum Smart Contracts** | 为 “不安全随机数” 漏洞提供大规模标注数据集 | - 通过 5 步流程得到 **1 752** 合约，提供函数级验证与 **四层风险分层**（HIGH、MEDIUM、LOW、SAFE）<br>- 评估现有工具 Slither、Mythril，发现 **0% 检出率**，暴露检测技术严重不足 | 

**共性**  
- **形式化方法**（严谨数学模型、网络时延、punctured 过程）在区块链安全分析中正逐步取代经验性模拟。  
- **多哈希混合** 为抵御 **量子/硬件特化攻击** 提供新的方向。  
- **数据集建设**（如 17）是提升自动化检测工具的关键抓手，当前主流工具仍显著落后。

### 3. 基于机器学习的恶意软件/漏洞检测（1️⃣、6️⃣、20️⃣、19️⃣）

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **1**（见上） | 通过 LLM 对反编译后代码进行恶意软件分类 | 结合 **Ghidra** 自动化管线与 **LLM 微调**，首次在“代码理解”层面探索 LLM 替代传统特征工程的可能 |
| **6. Deep Learning‑based Binary Analysis for Vulnerability Detection in x86‑64 Machine Code** | 直接在 **原始机器码** 上做漏洞检测 | - 对比 **图模型**（捕捉控制流） vs **顺序模型**，证实 **图模型显著优于**（准确率提升约 8%）<br>- 证明 **机器码本身保留足够信息**，可省去反汇编步骤 |
| **20. Malware Classification using Diluted Convolutional Neural Network with Fast Gradient Sign Method** | 提出 **FGSM + Diluted CNN** 进行 Android 恶意软件分类 | - **Diluted Convolution** 扩大感受野，捕获长距离模式，参数不增<br>- **FGSM** 在训练阶段加入一次性扰动提升鲁棒性<br>- 在公开 Android 数据集上达到 **99.44%** 的分类精度 |
| **19. A Novel Contrastive Loss for Zero‑Day Network Intrusion Detection** | 为 NIDS 引入 **对比学习** 的新损失函数 | - 同时使用 **已知恶意样本** 与 **仅良性样本** 来建模 benign 分布，提升对 **零日攻击** 的检测 AUROC（+0.060883）<br>- 进而扩展到 **Open‑set Recognition**（OpenAUC +0.170883） | 

**共性**  
- **特征抽取层次的多样化**（从源码、反编译代码、机器码到网络流）正在被系统化探讨。  
- **对抗训练**（FGSM、对比学习）被用于提升模型面对 **未知/零日** 的鲁棒性。  
- **图结构建模** 在二进制分析中优势明显，提示后续研究可进一步结合 **图神经网络 + LLM**（如代码理解）进行跨层次检测。

### 4. 隐私、认证与物理层安全（2️⃣、7️⃣、8️⃣、9️⃣、12️⃣、14️⃣、18️⃣、15️⃣、13️⃣、5️⃣）

| 论文 | 场景 | 关键技术与实验 |
|------|------|----------------|
| **2. StegoStylo** | 对抗 **stylometry**（作者身份识别） | - 改进 **TraceTarnish** 攻击，让 33%+ 的 **零宽字符** 覆盖即可实现作者伪装<br>- 量化 “steganographic coverage ↔ obfuscation” 关系 |
| **7. Private Links, Public Leaks** | SMS 中的 **短链接** 漏泄 | - 调研 322 K 条 URL，发现 701 条端点泄露 PII（SSN、DOB、银行号等）<br>- 两类根因：**低熵 token** 与 **Bearer‑link 授权**，导致任意访问<br>- 18 家服务已修补，受益约 **1.2 × 10⁸** 用户 |
| **8. The Real Menace of Cloning Attacks on SGX Applications** | SGX **克隆攻击**（forking） | - 对 72 项 SGX 方案进行系统化安全评估，约 **20%** 不抵御克隆攻击（即便使用单调计数器） |
| **9. Explainable Auto
