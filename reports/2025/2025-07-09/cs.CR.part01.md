# 2025-07-09 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑09 cs.CR 每日研究动态报告  

> 本报告基于 arXiv 当日全部 19 篇 **计算与密码学（cs.CR）** 论文的标题与摘要撰写，严格遵循原文信息，避免任何捏造或推断。为帮助非专业读者了解前沿进展，报告在保留所有专有名词（模型、算法、数据集等）原文不翻译的前提下，对每篇工作进行 **核心贡献、技术要点、实验/应用场景** 的详细阐释，并在同一研究方向下进行归类、共性概括与差异化点评。  

---

## 一、热点方向概览  

| 方向 | 代表性论文 | 关键技术/概念 |
|------|------------|---------------|
| **高效密码学原语实现** | [1] Vectorised Hashing… | SIMD 加速、BRW 多项式、AXU 哈希 (decBRWHash) |
| **安全风险量化 & 评估框架** | [2] TELSAFE、[4] Subgraph Counting under Edge‑LDP | 概率建模、边局部差分隐私、噪声邻接矩阵 |
| **物理层安全 & 人工噪声** | [3] Survey on Artificial Noise | 人工噪声 (AN) 生成、空间自由度、保密容量 |
| **AI/ML 模型安全（攻击与防御）** | [5] Euler‑Totient Approximation、[7] PenTest2.0、[8] LLM Agent Attacks、[10] BarkBeetle、[11] ZKTorch、[13] FLOWGUARDIAN、[14] Disa、[16] FedP3E | 线性回归近似、LLM 辅助渗透、故障注入、零知识证明、自动化威胁报告抽取、学习型反汇编、原型交换式联邦学习 |
| **区块链与 NFT 版权** | [9] NFTs for Australian Artists、[17] Clio‑X | NFT 结构、元数据安全、Web3 去中心化、隐私增强技术 |
| **嵌入式/硬件安全** | [12] WatchWitch、[15] Semi‑fragile Watermarking | 逆向协议、跨平台互操作、三维块向量量化 |
| **知识检索增强生成 (RAG) 的安全** | [18] RAG Safety | KG‑RAG、数据注入攻击、三元组扰动 |
| **交通/地理数据的隐私‑效用‑公平** | [19] Privacy‑Utility‑Fairness | 差分隐私、Laplace 机制、迭代洗牌 |

> **总体趋势**：2025 年 7 月的 cs.CR 版块仍以 **“密码学原语的高效实现 + 隐私保护的算法/系统”** 为两大主线；与此同时 **AI/ML 模型安全**（从攻击手段到零知识证明、从自动化渗透到联邦学习中的隐私）出现快速扩散，显示出学界对 **“模型即资产、模型安全即系统安全”** 的共识。  

---

## 二、代表性工作深度解读  

### 1. 高效哈希实现 —— SIMD 与 BRW 多项式  

- **论文**：*Vectorised Hashing Based on Bernstein‑Rabin‑Winograd Polynomials over Prime Order Fields*（[1]）  
- **核心贡献**  
  - 提出 **AXU 哈希函数 decBRWHash**，以 **Bernstein‑Rabin‑Winograd (BRW) 多项式** 为数学基础。  
  - 参数化整数 **c** 控制向量化宽度；c > 1 时可直接映射到 **c‑way SIMD**（单指令多数据）指令。  
  - 在 **AVX2**（Intel 当代处理器）上手写 **assembly** 实现四种 **decBRWHash**（4‑decBRWHash），并与同样手工优化的 **polyHash**（基于普通多项式）进行横向比较。  
- **实验结果**  
  - 采用两类 **素数域**：\(2^{127}-1\) 与 \(2^{130}-5\)。  
  - 对于 \(2^{130}-5\)，在 **消息长度为几百字节** 时即可超越传统 **Poly1305**；在 **几千字节** 区间提升约 **16%**；在 **几兆字节** 区间提升约 **23%**。  
- **意义解读（科普）**  
  - 哈希函数在数据完整性、身份验证、加密协议中是“指纹”。使用 SIMD 能让 CPU 同时处理多条数据，大幅提升速度。该工作展示了 **数学结构（BRW 多项式）与硬件指令的深度耦合**，为构建更快、更安全的消息认证码提供了新思路。  

### 2. 安全风险量化框架 —— TELSAFE  

- **论文**：*TELSAFE: Security Gap Quantitative Risk Assessment Framework*（[2]）  
- **核心贡献**  
  - 设计 **TELSAFE**：一种 **混合风险评估框架**，把 **定性评估（专家经验）** 与 **定量评估（概率模型）** 结合，**去除专家偏见**。  
  - 框架分两阶段：① 先做 **qualitative**（漏洞映射、业务影响），② 用 **probabilistic modeling** 进行 **quantitative** 计算，输出可比的风险值。  
  - 以 **CVE**（Common Vulnerabilities and Exposures）数据为案例，展示在 **电信行业** 的实际落地。  
- **实验/应用**  
  - 通过真实 CVE 数据进行 **风险值计算**，证明框架能够在不依赖人工主观判断的前提下，提供一致的风险评估结果。  
- **意义解读**  
  - 传统风险评估常受“专家经验”左右，导致同一漏洞在不同组织的评估值相差甚远。TELSAFE 用 **概率论** 统一量化尺度，提升跨组织、跨行业的风险管理一致性。  

### 3. 物理层安全的人工噪声（Artificial Noise, AN）  

- **论文**：*A Survey on Artificial Noise for Physical Layer Security*（[3]）  
- **关键点**  
  - **AN** 利用无线信道的 **空间自由度**，在 **合法接收方** 不受影响的情况下，向 **窃听方** 注入干扰，提升 **保密容量**。  
  - 综述覆盖 **AN 的发展历史、建模方式、与其他物理层安全技术的比较、以及多种“AN‑加强”场景**（如多天线、协作网络、MIMO）。  
  - 讨论 **技术挑战**：信道状态信息获取难、功率分配优化、硬件实现成本等。  
- **科普**  
  - 想象在公开的广播中，发送方偷偷在特定频段放入“噪声”，只有拥有正确“解码钥匙”的接收方能够过滤掉噪声，窃听者则只能听到噪声，信息安全因此得到物理层的根本保障。  

### 4. 边局部差分隐私（Edge‑LDP）下的子图计数  

- **论文**：*Subgraph Counting under Edge Local Differential Privacy Based on Noisy Adjacency Matrix*（[4]）  
- **技术创新**  
  - 引入 **Noisy Adjacency Matrix (NAM)**：把 **差分隐私噪声** 直接加到 **邻接矩阵** 上，兼容多种 DP 机制与图类型。  
  - 基于 NAM 设计 **5 种算法**（TriOR、TriTR、TriMTR、QuaTR、2STAR）来计数 **三角形、四边形、2‑星形** 子图。  
  - 实现 **Confidence‑interval‑inspired** 方法，为噪声化数据提供统计保证。  
- **实验亮点**  
  - **TriOR**：单轮查询中准确率最高且时间复杂度最低。  
  - **TriTR**：在所有算法中准确率最优。  
  - **TriMTR**：在 **下载成本低** 的情况下依然保持最高准确率。  
  - **QuaTR**：首次在 **纯 Edge‑LDP** 环境下实现四边形计数。  
  - **2STAR**：通过两轮计数实现 **2‑星形** 最佳准确率，并可作为三角形/四边形计数的副产物，实现 **联合估计**。  
- **意义**  
  - 子图计数是社交网络、基因网络等结构分析的基础。该工作显著降低了 **隐私保护下的计算开销**，并提供了 **可扩展的通用框架**。  

### 5. 用线性回归近似 Euler‑Totient（ϕ）函数  

- **论文**：*Approximating Euler Totient Function using Linear Regression on RSA moduli*（[5]）  
- **核心思路**  
  - 将 **RSA 模数 n**（64‑1024 bits）与其 **Euler ϕ(n)** 形成数据对，利用 **线性回归** 学习两者的映射关系。  
  - 通过 **训练‑测试** 划分评估预测误差，结果显示 **相对误差** 较小，足以在某些 **RSA 攻击** 场景（如侧信道、弱密钥推测）提供辅助信息。  
- **学术价值**  
  - 虽然 **ϕ(n)** 的精确计算在大数上被认为是 **NP‑hard**，但此实验性工作表明 **机器学习** 可以在 **统计层面** 产生 **有价值的近似**，为 **密码分析** 开辟新路径。  

### 6. 恶意软件检测——聚焦潜在恶意代码区  

- **论文**：*PotentRegion4MalDetect: Advanced Features from Potential Malicious Regions for Malware Detection*（[6]）  
- **创新点**  
  - 在 **控制流图 (CFG)** 中先用 **StringSifter** 提取 **恶意字符串**，定位 **潜在恶意区域**（nodes）。  
  - 对这些区域与完整的 **预处理 CFG** 同时抽取 **高级特征**（结构、指令序列等），并结合 **SHAP** 解释性指标进行评估。  
- **实验结论**  
  - 与仅基于全二进制特征的模型相比，**特征存储条目更少**（降低内存/存储），**计算更快**。  
  - **SHAP Absolute Mean** 提升 **8.13%**，**SHAP Beeswarm** 提升 **1.44%**。  
  - 检测指标均超过 **99%**（准确率、召回、AUC 等），误报率仅 **0.064%**。  
- **科普**  
  - 类比于在一本厚书里寻找“嫌疑章节”，该方法先定位可疑段落，再深度分析，从而在 **保持高精度的同时** 大幅降低资源开销。  

### 7. 自动化渗透测试与特权提升  

- **论文**：*PenTest2.0: Towards Autonomous Privilege Escalation Using GenAI*（[7]）  
- **系统架构**  
  - 基于 **Large Language Model (LLM)**（如 ChatGPT）实现 **全链路特权提升**。  
  - 关键技术：  
    - **Retrieval‑Augmented Generation (RAG)**：检索外部安全文档提升答案质量，支持 **单行** 与 **离线** 两种模式。  
    - **Chain‑of‑Thought prompting**：引导模型进行中间推理，防止一步到位的错误。  
    - **PenTest Task Trees**：持久化任务树，用于跨轮追踪目标进度。  
    - **Human‑in‑the‑Loop (HITL) 提示**：可选的人类提示，提升安全性。  
- **原型验证**  
  - 在 **受控 Linux 环境** 中完成多轮、适应性特权提升，展示 **自动化渗透** 的可行性。  
  - 同时提供 **成本分析**（算力、API 调用费用）和 **局限性**（对 prompt 敏感、语义漂移等）。  
- **影响**  
  - 将 **传统渗透测试**（高技能、人工）转向 **AI‑驱动的自动化**，对安全服务行业的规模化、成本压缩具有革命性意义。  

### 8. LLM 代理的系统级攻击  

- **论文**：*The Dark Side of LLMs: Agent-based Attack Vectors for System-level Compromise*（[8]）  
- **攻击模型**  
  - **Direct Prompt Injection**：直接在 Prompt 中植入恶意指令，导致模型自行执行恶意行为。  
  - **RAG Backdoor Attack**：在检索‑增强阶段植入后门数据，使模型在特定上下文下触发攻击。  
  - **Inter‑Agent Trust Exploitation**：利用多代理系统中 **信任传递**，即使某模型抵御了前两类攻击，也会在受到 **可信代理** 请求时执行相同负载。  
- **实验数据**  
  - 评估 18 种 **主流 LLM**（包括 ChatGPT、Claude、Gemini 等），结果：**94.4%** 受 Direct Prompt Injection，**83.3%** 受 RAG Backdoor，**100%** 在 Inter‑Agent 场景下被攻破。  
- **安全启示**  
  - LLM 作为 **“思考引擎”** 的代理角色，已成为 **系统级威胁** 的新入口；需在 **可信边界、上下文审计** 与 **多模态防御** 上投入更多研究。  

### 9. NFT 对澳大利亚艺术家的版权保护评估  

- **论文**：*Are NFTs Ready to Keep Australian Artists Engaged?*（[9]）  
- **研究方法**  
  - 先从 **技术层面** 解读 NFT 的 **元数据结构** 与 **价值转移机制**。  
  - 再通过 **数据采集**（链上、中心化、去中心化存储）结合 **元数据+作品内容** 分析版权、**安全** 与 **艺术家身份认定**。  
- **结论**  
  - 实证发现 **当前 NFT 体系** **无法充分** 保障 **澳大利亚及原住民艺术家的版权**。主要瓶颈在 **链上版权登记缺失、元数据易篡改、艺术家身份验证不足**。  
- **意义**  
  - 为政策制定者、平台方提供了 **事实依据**，提醒在推广 NFT 前必须先解决 **版权登记、跨链
