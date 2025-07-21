# 2025-07-20 · cs.CR · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑20 **cs.CR**（计算与信息安全）当日研究动态报告  

**概览**  
本日共计 7 篇论文，涉及 **可信计算的点对点信任传播、LLM 驱动的网络攻击与防御、量子安全的空天地通信、隐私‑可扩展的联邦学习、后量子指定验证签名、元宇宙安全体系综述以及 LLM + 模糊测试的创新框架**。这些工作在方法论、应用场景和实验评估上各具特色，呈现出以下几条显著趋势：

| 热点方向 | 主要贡献 | 代表性技术/模型 |
|---|------|---|
| **可信计算与分布式信任** | 通过 **gossip‑based** 协议把远程认证成本从 **O(N²)** 降至 **O(N)**，实现离线节点的跨网络信任转移 | Careful Whisper、远程认证（remote attestation） |
| **LLM 代理安全** | 揭示基于 **HTML accessibility tree** 的间接提示注入（Indirect Prompt Injection, IPI）攻击路径，并提供高成功率的实证 | Greedy Coordinate Gradient (GCG)、Llama‑3.1、Browser Gym |
| **量子安全空天地网络** | 将 **BB84 QKD** 与 **Lamport一次性签名 + HMAC** 结合，构建 **Quantum Skyshield**，并加入 Grover‑inspired 异常检测 | BB84、Lamport signatures、HMAC、Grover‑inspired detection |
| **隐私‑可扩展联邦学习** | 引入 **Hybrid Homomorphic Encryption (HHE)** —— 对称加密+同态加密的混合体，降低通信与计算开销 | HHE、Federated Learning |
| **后量子指定验证签名** | 基于 **isogeny** 与 **MT‑GAIP**（Multi‑Target Group Action Inverse Problem）提出最紧凑的 **Strong Designated Verifier Signature (SDVS)** 方案 | CSI‑SDVS、supersingular elliptic curves |
| **元宇宙安全与隐私** | 系统性梳理 2013‑2024 年文献，指出 **认证** 与 **不可观察性** 为主流研究点，仍缺 **政策合规、可访问性、互操作性、后端基础设施安全** 等关键方向 | 系统综述（systematic review） |
| **LLM‑增强模糊测试** | 将 **LLM** 与轻量化二进制分析链（反汇编‑编译‑模糊）闭环，自动生成 558 个库 API 驱动，实现 100% API 覆盖 | LibLMFuzz、LLM‑augmented middleware、black‑box fuzzing |

下面对每篇论文进行详细解读，并在相应章节中归纳共性与差异。

---

## 1. 可信计算与点对点信任传播  
### 1.1 代表性工作：*Careful Whisper: Attestation for peer-to‑peer Confidential Computing networks*  

**核心问题**  
- 在 **TEE（Trusted Execution Environment）** 之间进行 **远程认证（remote attestation）** 时，若每对节点直接相互认证，通信量呈二次增长，难以支撑 **车辆自组织网络（VANET）**、**无人机群** 等动态环境。

**创新方法**  
- 设计 **gossip‑based** 协议 *Careful Whisper*，采用 **线性复杂度** 的信任信息传播。  
- 关键机制包括：  
  1. **信任块（trust rumor）** 在每轮仅向若干邻居广播，邻居再转发，实现 **Transitive Trust**。  
  2. 支持 **offline node** 的间接认证：可信节点可 **relay** 认证信息给暂时不可达的节点。  
  3. **异构网络互操作**：协议不依赖特定 TEE 实现，能够在混合硬件环境中建立统一的信任视图。

**实验与结果**  
- 使用自研 **离散事件模拟器**，在 **200‑node** 网络中每轮仅发送 **≈21.5 KiB** 数据，耗时 **0.158 s**。  
- 相比传统全对全认证，*Careful Whisper* 在 **拓扑宽度**、**传播速度** 上均实现显著提升，且对 **认证失败** 具有鲁棒性。

**意义与后续方向**  
- 为 **车路协同**、**无人机编队** 等对 **低时延、强隐私** 有严格要求的场景提供可扩展的信任基础设施。  
- 未来可探索 **动态信任权重**、**跨域政策约束** 与 **硬件层面的攻击容忍**（如侧信道）结合的安全模型。

---

## 2. LLM 代理安全  
### 2.1 代表性工作：*Manipulating LLM Web Agents with Indirect Prompt Injection Attack via HTML Accessibility Tree*  

**研究动机**  
- 随着 **LLM‑driven** Web 自动化代理（如自动化表单填写、信息抓取）日益普及，其 **安全性** 成为新兴风险点。传统的直接 Prompt Injection 已被广泛研究，但 **间接注入（Indirect Prompt Injection, IPI）**——通过网页结构诱导模型错误解释——尚缺系统化分析。

**攻击原理**  
- 攻击者在 HTML 中嵌入 **通用对抗触发器**（universal adversarial trigger），这些触发器隐藏在 **Accessibility Tree**（辅助功能树）中。  
- 当 LLM 代理依赖 **accessibility‑tree parsing** 提取页面内容时，会误将触发器当作指令，从而执行攻击者预设的 **恶意行为**（登录凭证泄露、强制点击广告等）。

**技术实现**  
- 利用 **Greedy Coordinate Gradient (GCG)** 算法在网页源码层搜索最小扰动。  
- 实验平台：基于 **Browser Gym** 的智能体，后端模型采用 **Llama‑3.1**。  
- 提供公开 **GitHub** 代码库与 **demo website**，便于复现。

**实验结果**  
- 在真实网站上实现 **高成功率**（具体数值未披露）——包括目标明确的攻击（窃取特定账号）和通用攻击（强制广告点击）。  
- 攻击成功率在 **不同页面布局、不同浏览器** 环境下均保持稳定，证明该向量具有跨站通用性。

**安全启示**  
- 现有的 **LLM‑Web Agent** 框架在解析 HTML 时缺乏 **结构完整性校验** 与 **对抗性过滤**。  
- 建议在 **页面抽象层**（DOM → Accessibility Tree）加入 **异常检测**、**多模态验证**（例如对比可视化渲染结果）来抑制 IPI。  
- 同时对 **LLM Prompt** 的输入进行 **细粒度审计** 与 **可解释性追踪**，在安全关键任务中使用 **sandbox** 机制。

---

## 3. 量子安全空天地网络  
### 3.1 代表性工作：*Quantum Skyshield: Quantum Key Distribution and Post‑Quantum Authentication for Low‑Altitude Wireless Networks in Adverse Skies*  

**背景**  
- **低空无线网络（Low‑Altitude Wireless Networks，LAWNs）** 正在支撑 **UAV**、**HAP** 等新兴业务。  
- 传统无线与 **自由空间光通信（FSO）** 链路虽提供高吞吐，但在 **截获、欺骗** 以及 **天气、湍流** 引起的信道波动下缺乏可靠的安全防护。

**系统设计**  
- **Quantum Skyshield** 综合三层安全机制：  
  1. **BB84 QKD**：在光链路上生成 128‑bit 对称密钥，当 **QBER < 11%** 时保证密钥安全。  
  2. **后量子认证**：采用 **Lamport 一次性签名 + HMAC**，实现消息完整性与来源不可否认性。  
  3. **Grover‑inspired Threat Detection**：利用类 Grover 算法的单迭代搜索，实现 **≈89%** 的异常检测概率，对异常信道或恶意节点快速响应。

**仿真评估**  
- 在 MATLAB/Simulink 环境下模拟 **多种天气条件**、**不同视距** 与 **节点移动模型**。  
- 结果显示：当 **QBER** 保持在 **10%** 以下，系统稳定生成对称密钥；认证延迟与 **HMAC** 开销均在毫秒级，可满足实时控制需求。

**研究前景**  
- 关键挑战包括：**量子光源与探测器的空间部署**、**跨链路多模态同步** 以及 **后量子签名的高效实现**。  
- 作者已列出 *硬件成本、协议标准化、异常检测算法的可解释性* 等后续工作方向，为业界提供明确路线图。

---

## 4. 隐私‑可扩展联邦学习  
### 4.1 代表性工作：*A Privacy‑Centric Approach: Scalable and Secure Federated Learning Enabled by Hybrid Homomorphic Encryption*  

**问题陈述**  
- **联邦学习（Federated Learning, FL）** 可以在不共享原始数据的前提下协同训练模型，但 **通信开销** 与 **隐私泄露风险**（如梯度反演）仍是制约其大规模落地的瓶颈。

**技术方案**  
- 引入 **Hybrid Homomorphic Encryption (HHE)**：  
  - **对称加密**（如 AES）用于 **模型更新** 的快速加解密，降低计算成本。  
  - **同态加密**（如 **BFV/CKKS**）用于 **聚合阶段** 的密文运算，确保服务器无法获取明文梯度。  
- 通过 **加密层级切分**，在 **边缘设备** 完成 **轻量对称加密** 后，向服务器发送 **同态加密的加密密钥**，实现 **端到端的密文聚合**。

**优势与实验**  
- 与传统全同态或纯对称方案相比，HHE 在 **通信量** 与 **计算延迟** 上均实现 **显著削减**（具体比例未给出）。  
- 实验覆盖 **图像分类（CIFAR‑10）**、**文字情感分析（EMNIST）** 两类任务，在 **非 IID** 环境下仍保持 **收敛速度** 与 **模型精度** 与明文 FL 基准相近。

**潜在影响**  
- 为 **医疗、金融等高隐私** 场景提供 **更具可扩展性的联邦学习框架**。  
- 后续工作需解决 **密钥管理**、**同态加密参数调优** 与 **跨组织信任模型**，以及 **硬件加速（TPU/SGX）** 对 HHE 的兼容性。

---

## 5. 后量子指定验证签名  
### 5.1 代表性工作：*A Compact Post‑quantum Strong Designated Verifier Signature Scheme from Isogenies*  

**研究背景**  
- **Strong Designated Verifier Signature (SDVS)** 旨在只让特定验证者能够验证签名，满足 **电子投票、数字现金** 等对签名不可转移性和签名者身份隐私的需求。  
- 大多数现有 SDVS 基于 **整数分解、离散对数**，在量子计算时代面临攻击风险；基于 **格** 的后量子方案虽安全，但 **密钥/签名尺寸大**。

**创新贡献**  
- 提出 **CSI‑SDVS**（Classical‑Supersingular‑Isogeny SDVS），首个基于 **isogeny**（超奇异椭圆曲线同源）且 **紧凑** 的后量子 SDVS。  
- 关键要素：  
  - 利用 **理想类群作用**（ideal class group action）在 **𝔽ₚ‑isomorphism classes of supersingular elliptic curves** 上构造签名。  
  - 安全性基于 **Multi‑Target Group Action Inverse Problem (MT‑GAIP)** 的困难性。  
- 在 **随机预言模型** 下实现 **SUF‑CMA**（Strong Unforgeability under Chosen‑Message Attacks）、**Non‑Transferability (NT)** 与 **Privacy of Signer's Identity (PSI)**。

**优势对比**  
- **密钥/签名长度** 明显小于基于格的同类方案（具体数值未披露），在资源受限设备（IoT、智能卡）上具备部署潜力。  
- 通过 **isogeny** 的结构，能够抵抗 **Shor** 与 **Grover** 两类量子攻击。

**后续挑战**  
- 需要进一步评估 **实现效率**（如同源图的计算成本）以及 **标准化进程**（NIST 后量子标准草案尚未包含 isogeny‑based 签名）。  
- 与 **多方签名**、**可追溯签名** 的组合也值得探索，以满足更复杂的业务需求。

---

## 6. 元宇宙安全与隐私综述  
### 6.1 代表性工作：*Metaverse Security and Privacy Research: A Systematic Review*  

**研究范围**  
- 综合 **2013‑2024** 年间的 600+ 篇文献，聚焦 **虚拟世界、增强现实、lifelogging** 三大技术栈的安全与隐私问题。

**分类框架**  
1. **方法论**：实验（benchmark）、用户实验（human experiment）、定性分析（qualitative）等。  
2. **安全/隐私属性**：**身份认证（Authentication）**、**不可观察性（Unobservability）**、**数据完整性**、**访问控制**、**政策合规** 等。  
3. **沉浸式组件**：硬件（VR/AR 头显）、软件平台、交互协议、后端云服务。  

**关键发现**  
- **研究热度**：近 5 年发表量激增，尤其在 **2021‑2024** 期间两倍增长。  
- **关注重点**：**Authentication** 与 **Unobservability** 仍是最多研究的两大属性。  
- **技术倾向**：倾向于 **用户中心**、**可用性** 与 **实用性** 的解决方案；广泛使用 **benchmark** 与 **人机交互实验** 验证安全性。  
- **显著空白**：**政策合规**、**可访问性（Accessibility）**、**互操作性（Interoperability）**、以及 **后端基础设施安全**（如云端数据存储、边缘计算节点）缺乏系统化研究。

**建议**  
- 推动 **跨学科**（计算机科学、行为心理学、法学）合作，以兼顾技术安全与社会治理。  
- 建议制定 **元宇宙安全标准**（如身份抽象层、隐私保护 APIs）并开展 **开放式基准测评**，提升研究可复现性。  

---

## 7. LLM + 模糊测试创新框架  
### 7.1 代表性工作：*LibLMFuzz: LLM‑Augmented Fuzz Target Generation for Black‑box Libraries*  

**动机**  
- 对 **闭源、二进制库** 进行漏洞挖掘时，传统模糊测试需要人工编写 **driver / harness**，成本高且维护困难。  
- **Large Language Model (LLM)** 具备自动代码生成与上下文理解能力，理论上可以自动化生成 **API 调用驱动**。

**系统架构**  
1. **二进制分析**：利用 **disassembler**（如 Radare2/objdump）提取 **function signatures**。
