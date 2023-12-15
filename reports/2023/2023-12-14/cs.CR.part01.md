# 2023-12-14 · cs.CR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑12‑14 cs.CR（密码学与安全）每日研究动态报告  

**数据来源**：当日 arXiv（cs.CR）共 9 篇论文的标题与摘要。  
**撰写原则**：完全基于摘要内容，严禁捏造；保留所有专有名词、模型、数据集等英文原文；在保证学术准确性的前提下，对非专业读者进行科普解释；信息密度高、结构层次分明。

---

## 一、热点方向概览  

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **分布式学习与联邦学习中的后门安全** | ① *Data and Model Poisoning Backdoor Attacks on Wireless Federated Learning…* ；④ *On the Difficulty of Defending Contrastive Learning against Backdoor Attacks* |
| 2 | **受限设备的远程可信验证** | ③ *Attestation with Constrained Relying Party* |
| 3 | **可信执行环境（TEE）在新平台中的落地** | ⑤ *A Comprehensive Trusted Runtime for WebAssembly with Intel SGX*；⑥ *Puppy: A Publicly Verifiable Watermarking Protocol* |
| 4 | **跨主机攻击关联与威胁狩猎** | ⑦ *OSTINATO: Cross‑host Attack Correlation Through Attack Activity Similarity Detection* |
| 5 | **规格化的安全与合法性审计** | ② *You Can't Trust Your Tag Neither: Privacy Leaks and Potential Legal Violations within the Google Tag Manager*；⑨ *Security layers and related services within the Horizon Europe NEUROPULS project* |
| 6 | **针对投机执行的静态防御** | ⑧ *DECLASSIFLOW: A Static Analysis for Modeling Non‑Speculative Knowledge to Relax Speculative Execution Security Measures* |

> **总体趋势**：在 2023 年底，密码学与安全领域的研究继续向 **“分布式安全+硬件可信 + 自动化安全分析”** 三大主轴聚集。既有针对 **AI/机器学习模型**（尤其是后门攻击）的防御，又有 **物联网/边缘设备**（受限硬件）在可信验证方面的突破；与此同时，**WebAssembly** 与 **水印** 等新兴执行平台的安全实现也进入实用化阶段。  

---

## 二、代表性工作详解  

### 1. 分布式学习（尤其是无线联邦学习）中的后门攻击与防御  

#### 共性概述  
- 两篇论文都聚焦 **后门（backdoor）攻击**——攻击者在模型中植入特定触发器，使模型在检测到该触发器时输出攻击者指定的目标类别，而对正常输入保持正常行为。  
- 研究对象均为 **分布式/对比学习** 场景，强调 **非 IID（non‑IID）数据** 带来的安全弱点。  

#### ① 综述类：*Data and Model Poisoning Backdoor Attacks on Wireless Federated Learning, and the Defense Mechanisms*  
- **贡献**：首次系统性梳理 **无线联邦学习（Wireless Federated Learning, WFL）** 环境中的 **数据投毒** 与 **模型投毒** 两类后门攻击，并对防御手段进行阶段性分类（本地训练、聚合前、聚合期间、聚合后）。  
- **方法**：依据攻击目标（data vs. model）和攻击阶段（数据收集、训练、聚合）构建了 **四叉树式分类框架**；随后对每类攻击的 **优势/局限** 进行对比，并列出 **公开数据集、实验平台**（如 FEMNIST、CIFAR‑10）常见的评估指标。  
- **意义**：为研究者提供 **“全景图”**，明确哪些防御已成熟、哪些仍是 **open challenge**（如跨设备协同防御、隐私保持的攻击检测）。  

#### ④ 对比学习特有的后门难防：*On the Difficulty of Defending Contrastive Learning against Backdoor Attacks*  
- **核心概念**：提出 **TRL（Unified Threat Representation Layer）**，把 **监督学习** 与 **对比学习** 的后门攻击统一在同一数学框架下。  
- **关键发现**：  
  1. **监督学习的后门**：模型在学习 **良性任务** 与 **后门任务** 时相对独立，攻击特征主要局限于输出层。  
  2. **对比学习的后门**：两者在 **特征表征阶段** 就深度交织，导致 **特征空间整体被扭曲**，使得传统的 **输入过滤、模型剪枝** 等防御失效。  
- **实验**：在 **SimCLR、MoCo** 等对比学习框架上植入触发器，展示 **特征相似度** 与 **分类决策** 的双向迁移。  
- **结论**：需要 **专门针对对比学习的防御**（如基于特征分布的异常检测），现有防御 **难以直接迁移**。  

> **科普解释**：对比学习是一种让模型“自行发现相似和不同”的训练方式，而不是依赖标注。攻击者若在这类模型里埋下后门，模型的内部表征（即它如何“看待”数据）会被同步扭曲，导致防御工具很难只在输出层检测异常。  

### 2. 受限设备的远程可信验证  

#### ③ *Attestation with Constrained Relying Party*  
- **问题背景**：在物联网中，**传感器/执行器** 常常只有 **对称密钥** 能力，无法执行传统的基于 **公钥密码** 的远程证明（remote attestation）。  
- **创新点**：设计了一套 **仅需对称密钥**、**单通道**（只能与物理邻近的控制器通信）的 **平台可信验证协议**。  
- **实现细节**：  
  - **代码体积**：仅 6 KB（适配低端 MCU）。  
  - **安全验证**：使用 **ProVerif** 进行形式化模型检查，证明协议在 **机密性、完整性、抗重放** 等属性上满足安全要求。  
- **潜在应用**：可用于 **安全关键的工业控制**、**智能家居** 中的安全感知与执行授权。  

> **科普解释**：想象一把只能用对称钥匙打开的门，传统的远程验证需要复杂的钥匙链（公钥体系），但这里的方案仅用一把对称钥匙就能让“门外的人”确认门后设备的状态是否安全，且实现代码极小，适合微控制器使用。  

### 3. 可信执行环境（TEE）在新平台的实践  

#### ① 综述类：*A Comprehensive Trusted Runtime for WebAssembly with Intel SGX*（Twine）  
- **目标**：让 **WebAssembly（Wasm）** 编译的任意语言程序能够在 **Intel SGX** TEE 中安全运行，形成 **双向沙箱（two‑way sandbox）**。  
- **技术要点**：  
  - 基于 **WASI（WebAssembly System Interface）** 扩展，提供受控的 **I/O** 服务。  
  - 内置 **attestation**，保证运行时和系统调用的完整性。  
  - 性能评估显示 **0.7×~1.17×** 与原生运行相当，部分库优化后可达 **4.1×** 加速。  
- **应用案例**：在 **FinTech** 公司 **Credora** 的真实业务中部署，证明了 **商业可用性**。  
- **意义**：降低了 **语言、平台与硬件可信** 的门槛，使得 **遗留代码** 与 **多语言生态** 能够快速迁移到安全执行环境。  

#### ② 公共验证水印：*Puppy: A Publicly Verifiable Watermarking Protocol*  
- **问题**：传统的 **对称水印** 只能由拥有密钥的主体验证，缺乏 **公开可验证** 的特性。  
- **方案**：提出 **Puppy** 框架，将任何 **对称水印** 转化为 **公开可验证**（publicly verifiable）版本，支持 **任意次数** 的验证，且无需水印所有者在场。  
- **实现**：  
  - **Puppy‑TEE**：利用 **TEE**（如 SGX）完成安全的水印生成与验证。  
  - **Puppy‑2PC**：基于 **两方计算（2‑party computation）** 的 **garbled circuits**，在无 TEE 环境下仍能实现安全。  
- **实验**：对四种现有对称水印方案进行改造，**Puppy‑TEE** 的延迟为 **毫秒级**（3/4 方案），**Puppy‑2PC** 为 **秒级**。通过 **memoization**（记忆化）提升了可扩展性，抵御 **DoS** 攻击。  
- **价值**：为 **数字版权管理（DRM）**、**机器学习模型产权保护** 等场景提供了 **无需信任第三方** 的公开证明机制。  

> **科普解释**：想象给一幅画隐蔽地写上作者的签名，以后任何人都可以用一个特定工具检查是否有签名，而不需要作者在场。Puppy 正是把这种“隐蔽签名”从只能内部验证的形式，变成了公开可查的形式。  

### 4. 跨主机攻击关联与威胁狩猎  

#### ⑦ *OSTINATO: Cross‑host Attack Correlation Through Attack Activity Similarity Detection*  
- **挑战**：企业网络中 **多目标、跨主机** 的攻击往往难以在单台主机的日志中被完整捕获，导致 **告警疲劳**。  
- **核心思路**：  
  - 认为攻击者在每台被侵入主机上只会执行 **少数“任务目标”**（如提权、横向移动），而实现手段（TTP）数量有限。  
  - 通过比较 **操作系统无关（OS‑agnostic）** 的活动序列，计算 **相似度**，将展示相同 **TTP** 的主机聚类为同一攻击链。  
- **实现**：工具 **Ostinato**，无需在每台主机上部署检测器，只需收集统一的 **活动日志**（如 Sysmon、网络流）。  
- **实验**：在 **DARPA 红队演练（500 台主机）** 与另一个真实多主机攻击案例中：  
  - 发现 **21 台** 之前未被检测的被攻主机。  
  - 将原始检测系统产生的告警削减 **>90%**，显著缓解运维人员的告警疲劳。  
- **意义**：提供了 **“横向关联”** 的轻量化方法，可与现有 **主机入侵检测系统（HIDS）** 叠加使用，提升整体威胁感知能力。  

> **科普解释**：就像侦探通过多起案件中相似的作案手法，将不同受害者串联成同一犯罪团伙，Ostinato 把散布在不同服务器的异常行为根据相似的“作案手法”关联起来，帮助安全团队快速定位整个攻击链。  

### 5. 隐私泄露审计与法律合规  

#### ⑧ *You Can't Trust Your Tag Neither: Privacy Leaks and Potential Legal Violations within the Google Tag Manager*  
- **研究对象**：广泛部署在 **42%** 顶级网站的 **Google Tag Manager (GTM)**，一种 **标签管理系统（Tag Management System, TMS）**。  
- **方法**：提出 **“detecting privacy leaks in isolation”** 方法，分别对 **单个 Tag** 的数据收集行为进行隔离检测。  
- **实验规模**：  
  - **深度分析** 6 个常见 Tag。  
  - **自动化分析** 718 个 Tag（覆盖广泛的第三方脚本）。  
  - 对 **Google Consent Mode** 进行专门审查。  
- **发现**：包括 **隐藏数据泄漏**、**声明不完整或相互冲突**、**未披露的第三方及 Cookie**、以及 **未经用户同意的个人数据共享**，其中部分行为可能违反 **欧盟数据保护法（GDPR）**。  
- **影响**：为监管机构、网站运营者提供了 **技术审计模板**，提醒在使用 TMS 时必须对 **隐私声明** 与 **实际行为** 进行严格对比。  

#### ⑨ *Security layers and related services within the Horizon Europe NEUROPULS project*  
- **背景**：利用 **光子技术**（integrated photonics）实现 **物理不可复制函数（PUF）**，为 **低功耗系统** 提供安全基元。  
- **计划内容**：在 **NEUROPULS** 项目中，将基于光子 PUF 的安全层与 **神经形态光子加速器**（neuromorphic photonic accelerator）相结合，提供 **边缘计算** 环境下的 **安全服务**（如身份认证、密钥生成、抗逆向）。  
- **意义**：标志着 **光子学** 正式进入 **安全硬件** 领域，可能在 **功耗极低、抗辐射** 的嵌入式场景（如航空、卫星）中发挥关键作用。  

> **科普解释**：PUF 类似于每块芯片上天然的“指纹”，光子技术让这种指纹在光学器件上实现，既省电又不易被复制，为未来的 **“光子安全芯片”** 铺路。  

### 6. 针对投机执行的静态防护  

#### ⑧ *DECLASSIFLOW: A Static Analysis for Modeling Non‑Speculative Knowledge to Relax Speculative Execution Security Measures*  
- **安全挑战**：**投机执行**（speculative execution）使得 **常量时间（constant‑time）** 编写的加密代码仍可能泄漏秘密。现有防御（如 **Speculative Load Hardening, SLH**）在 **性能上** 代价极高。  
- **核心思想**：构建一种 **“非投机知识模型（non‑speculative knowledge”）**，通过 **静态程序分析** 判断哪些数据在 **正常执行** 已经**泄露**（即已非机密），随后 **有选择地放宽** 对这些数据的投机防护。  
- **实现**：  
  - 通过 **抽象解释** 分析 **数据流** 与 **控制流**，标记 “已泄露” 的变量。  
  - 只在 **真正机密** 的路径上插入 **SLH** 等防护指令，从而 **降低整体开销**。  
- **效果**：在保持 **常量时间安全性** 的前提下，相比全局硬化实现 **更低的性能损失**（具体数值在论文完整版中给出）。  

> **科普解释**：投机执行像是 CPU 在“猜测”接下来要执行哪段代码，若猜错会短暂泄露内部信息。DECLASSIFLOW 先判断哪些信息本来就不保密（如公开的参数），只对真正需要保密的部分加上防护，像在自家房子里只给贵重物品装防盗锁，而不必把每件家具
