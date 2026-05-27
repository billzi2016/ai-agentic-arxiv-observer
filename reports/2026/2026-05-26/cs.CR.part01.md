# 2026-05-26 · cs.CR · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑26 **cs.CR**（计算机安全）每日研究动态报告  

**总览**：本日共收录 **36 篇** 论文，涵盖 **生成式模型安全、LLM Agent 防御、路由与网络基础设施安全、隐私保护协议、机器学习防御组合、模糊优化与存储匿名、以及安全评估方法论** 等多个子方向。下面按研究主题进行系统梳理，先概括共性趋势，再逐篇展开核心贡献、技术要点、实验场景与评估结果。

---

## Ⅰ. 生成式模型与大语言模型（LLM）安全

### 1）热点概览  
- **攻击向**：Jailbreak、后门/隐蔽控制、数据投毒、提示注入等多样化手段，已从单一触发词演化为**基于模型行为几何、信息隐藏、语义关联**的高级攻击。  
- **防御向**：从**行为几何迁移防御**、**双图对齐**、**能力衰减（ChainCaps）**、**信息流控制（Cordon‑MAS）**、**eBPF+attested channel（Grimlock）** 等结构化、系统级手段，到**梯度谱熵过滤（GradSentry）**的细粒度样本筛选。  
- **评估趋势**：提出 **SEC‑bench Pro**、**AgenticVBench**、**HARP** 等大型、真实场景基准，以捕捉 **长时程、跨工具、跨模型的危害放大**。  

### 2）代表性工作与技术细节  

| 编号 | 题目 | 关键创新 | 适用场景 | 实验/评估 |
|------|------|----------|----------|-----------|
| **[1]** | *Jailbreak susceptibility prediction and mitigation via the behavioral geometry of models* | 将 **模型行为几何** 用于 **快速预测** jailbreak 易感性，并在 **模型族** 中进行 **防御迁移**；利用已有评估/防御模型构建几何空间，AUPRC = 0.94，探针数下降≈98% | 79 种模型（24 家供应商）+单基模型的 100 种配置 | 与全评估对比，显著降低探测成本；防御迁移在同供应商基准上提升 2%（p = 0.03），仅需挑选 3 模型即可覆盖全族 |
| **[6]** | *GradSentry: Gradient Spectral Entropy for Backdoor Sample Filtering in Large Language Model Fine‑Tuning* | 通过 **梯度谱熵** 区分 poisoned 与 clean 样本；不依赖聚类，适用于 **LoRA** 与全参数微调 | 大语言模型微调（7B） | 在 4 种 QA 数据集、4 种攻击上，保持 20‑50 ms/样本的低开销，覆盖 1%‑90% 污染率均有效 |
| **[7]** | *Cordyceps: Covert Control Attacks on LLMs via Data Poisoning* | 提出 **信息隐藏式投毒**：利用共享知识与攻击者自定义短语形成隐蔽控制协议；可在 **极小比例** 数据中植入任意恶意指令 | 5 种 LLM、3 种后门防御、4 种提示注入防御 | 在相同的 poisoned fraction 下，攻击成功率比传统 prompt‑injection 高 ~40%；在 3 种后门防御后仍保持 93% 成功，在提示注入防御后仍保持 98% |
| **[19]** | *BAIT: Boundary‑Guided Disclosure Escalation via Self‑Conditioned Reasoning* | **三步泄露链**：先让模型定位安全边界 → 微调该边界 → 要求完整示例；利用模型自身的 **推理一致性** 进行披露 | 主流 LLM（包括 GPT‑4o、Claude） | 在四大 Jailbreak 基准上显著领先传统 jailbreak，且仅前两步即可触发轻度有害内容而不触发过滤 |
| **[30]** | *Poison with Style: A Practical Poisoning Attack on Code Large Language Models* | 将 **开发者代码风格** 作为隐蔽触发；通过两阶段数据收集+微调，使模型在出现特定风格时生成 **CWE‑20 漏洞代码**，而在其他风格保持正常 | Python 代码补全（HumanEval、MBPP） | 攻击成功率 95%，对 pass@1 影响 < 5%；对现有防御（检测、微调）表现出强鲁棒性 |
| **[20]** | *Do Modern Post‑Hoc Watermarking Methods Beat Broken‑Arrows?* | 对比 **现代神经后置水印** 与 **经典水印** 在 **安全性 vs. 鲁棒性** 之间的权衡 | 生成式图像（diffusion） | 实验显示在真实攻击与多种数据增强下，经典水印在 **安全性**（对抗攻击成功率）上优于现代方法，且保持相似鲁棒性 |
| **[21]** | *Landseer: Exploring the Machine Learning Defense Landscape* | **模块化防御组合框架**：把防御封装为容器化模块，可组合评估多防御的 **兼容性、性能、复现性** | 35 种 SOTA 防御（经筛选后可复现） | 通过统一评测发现防御间复现率低、组合效应不确定，为后续防御集成提供基准 |
| **[24]** | *Grimlock: Guarding High‑Agency Systems with eBPF and Attested Channels* | 将 **eBPF 流量拦截** + **TLS 1.3 绑定的范围令牌** 融入 **agent sandbox**，实现 **身份、授权、委托** 的底层强制 | 高度自治的 AI agents（跨云、多机器） | 实现透明、审计友好的通信防护，无需修改用户层代码，利用 kTLS 保持高效数据平面 |
| **[25]** | *HARP: Measuring Harm Amplification in Multi‑Agent LLM Systems* | **Trace‑first** 方法量化 **局部扰动 → 全局危害放大**（H_global/H_local），并提供 **多防御基准**（Pre‑tool、IntegrityGuard 等） | 金融工作流的 7‑agent 系统 | 实验证明单一 specialist 被攻破时放大最严重；共享上下文污染导致最高攻击成功率；Defense‑IntegrityGuard 降低全局危害但引入延迟 |
| **[26]** | *Grounded Cache Routing for Retrieval‑Augmented Generation* | 让 **答案缓存** 的安全判定转化为四路 **轻量门**（相似度、证据重叠、版本、词法/判官支持），以 **安全重用** 为核心 | 大规模 RAG（HotpotQA、mtRAG） | 在 12 000 条真实生成上将 **unsafe‑served rate** 从 15‑35% 降至 0%（HotpotQA）/1.5%（mtRAG），且延迟几乎不增 |

### 3）新颖方法的技术要点  
- **行为几何**（[1]）利用 **模型输出嵌入** 形成高维几何空间，基于最近邻或簇中心的距离实现 **快速易感性预测**，并通过几何相似性选择防御迁移的源模型。  
- **双图对齐**（[3]）构建 **注入推理图** 与 **授权图**，通过结构同构性检查捕获 **参数来源层级的偏差**，实现细粒度注入检测。  
- **能力衰减（ChainCaps）**（[4]）为每个值分配 **sink‑specific capability budget**，在工具链中采用 **交叉取交** 的方式传播，保证 **不可增权**。  
- **梯度谱熵**（[6]）对每条样本的 **梯度频谱** 进行离散傅里叶变换，计算 **信息熵**；化简后直接阈值筛选，无需聚类。  
- **信息隐藏投毒**（[7]）通过 **共享事实‑短语映射** 学习隐式编码，形成 **covert control channel**，避免固定触发词的可检测性。  
- **Cordon‑MAS**（[12]）提出 **信息流控制** 视角，将 **Evidence Extraction → Cross‑Source Audit → Synthesis** 分为 **不同记忆特权的 agents**，阻断未经审计的自然语言证据。  

### 4）趋势与展望  
- **从单点防御向系统化防御迁移**：行为几何、双图对齐、能力衰减等方法均试图在 **模型族 / 代理全链路** 级别提供一次性防御，而不是针对单个模型的补丁。  
- **安全基准化**：SEC‑bench Pro、AgenticVBench、HARP 等基准将 **长时程、多工具、真实漏洞** 纳入评测，推动社区从 “能否生成 PoC” 向 “能否在真实工作流中持续危害” 转变。  
- **防御与性能的权衡仍是核心议题**：ChainCaps、GroundedCache 等在保证 **几乎不影响 benign 运行率** 的前提下实现安全；但仍需注意 **部署成本（如 Manifest 质量）** 成为实际落地的瓶颈。  

---

## Ⅱ. 路由、网络与基础设施安全

| 编号 | 题目 | 关键贡献 | 场景 | 评估 |
|------|------|----------|------|------|
| **[9]** | *Batch Me If You Can: Coverage‑guided RPKI Fuzzing at Scale* | **连续抽样 + per‑object 覆盖侧信道** 解决 RPKI 多对象依赖的模糊测试难题；实现 66×吞吐提升、24‑47% 代码路径增加 | RPKI 验证器（多厂商） | 发现 21 项新漏洞（8 CVE，CVSS 7.5‑9.8），包括缓冲区溢出、DoS、仓库投毒 | 
| **[10]** | *Resolving the Correct Library: A Loader‑Level Defense Solution Against Shared Object Hijacking* | 将 **动态链接器解析过程** 视为 **身份验证** 问题，提出 **路径‑bound / Build‑ID‑based** 方案结合 **加密哈希** 的 loader‑centric 验证框架 | Linux（通用+嵌入式）动态链接 | 在 Ubuntu 与 Buildroot 环境下成功阻止已知 hijacking 攻击 | 
| **[11]** | *Certified Causal Attribution for Real‑Time Attack Forensics in 6G Network Slicing* | 引入 **资源条件化 Granger 因果** 与 **资源争用模型（RCM）**，提供 **形式化认证** 的因果归因框架 DA‑GC；保证 < 100 ms 响应 | 6G 切片网络（15‑slice 仿真） | 89.2% 正确率，延迟 87 ms，较最优基线提升 7.9 pp、速度提升 2.7×；提供严密的安全性、隐私噪声界限证明 |
| **[14]** | *Secure UAV Swarms in Low‑Altitude Wireless Networks* | 三层 **云‑边‑端协作防御**：① GPS‑spoofing 抵抗的交互博弈感知；② 基于行为的内部威胁认证与信任评估；③ 多代理攻击取证框架 | 低空 UAV 群体网络 | 实验验证各机制在模拟攻击下的有效性，提出进一步研究方向 |
| **[17]** | *The Fault in Our Drafts: Vulnerabilities in RPKI Specification and Software* | 首次 **从 RFC 规格缺陷到实现漏洞** 的因果追踪：通过差分模糊与 Internet‑wide 爬取，发现 61 处不一致、23 直接归因于 RFC 错误、2 新 CVE | RPKI 全栈（规范‑实现‑部署） | 开源数据、工具及实时警报服务，提供系统化整改建议 |
| **[20]** | *Do Modern Post‑Hoc Watermarking Methods Beat Broken‑Arrows?* | 虽非网络基础设施，却对 **图像生成安全** 的 **对抗鲁棒性** 做了系统比较，指出 **经典水印** 在安全性上仍具优势 | AI 生成图像 | 实验显示在真实攻击与多样化增强下，经典方案安全性更高 |

### 综合分析  
- **RPKI** 成为安全焦点：两篇论文分别从 **模糊测试**（[9]）和 **规范缺陷**（[17]）两条路径揭示系统级漏洞，同时 **行为几何**（[1]）等方法为 **跨模型防御迁移** 提供思路，可借鉴至 RPKI 生态的 **防御迁移**。  
- **动态链接器安全**（[10]）把 **加载过程本身的完整性** 作为防御切入点，填补了传统基于文件签名的空白，适用于 **嵌入式 Linux** 场景。  
- **6G 切片因果归因**（[11]）体现了 **实时、可验证的因果推断** 对于高风险网络的必要性，提供了 **形式化安全证书**，将来可与 **网络监控平台**（如 TM‑Forum 方案）深度集成。  
- **UAV Swarm**（[14]）展示了 **多层协同防御模型**，尤其是 **博弈式感知** 与 **行为驱动认证**，为 **移动边缘计算** 的安全奠定框架。  

---

## Ⅲ. 隐私保护与数据链接技术

| 编号 | 题目 | 创新点 | 适用场景 | 实验 |
|------|------|--------|----------|------|
| **[2]** | *Beyond Epsilon: A Principled QIF Framework for Local Differential Privacy* | 使用 **Quantitative Information Flow (QIF)** 与 **Blackwell ordering** 为 LDP 协议提供 **全对手模型** 的可比性；对七种 SOTA LDP 频率估计协议进行理论与实验比较 | 大规模本地隐私采集（频率估计） | 发现部分“最优”协议在 QIF 视角下不可比较，甚至被其他协议严格支配 |
| **[15]** | *Privacy‑Preserving Screening for Record Linkage* | **Screening‑then‑Linkage** 框架：在重链接前先轻量 **Screening**，后用 **Appraisal**（基于 circuit‑PSI）完成安全、有效的 PPRS | 两方记录链接（PPRL） | 通过 Oblivious Attribute/Feature Alignment，实现通信成本 14×下降、可容纳 850× 记录，速度提升 165× |
| **[16]** | *Practical Anonymous Two‑Party Gradient Boosting Decision Tree* | 首次在 GBDT 训练中实现 **匿名化**：双 circuit‑PSI + 可编程伪随机函数，实现 **ID 隐蔽聚合**，且在密文打包层面减半开销 | 金融/医疗垂直行业的垂直联邦学习 | 与泄露 ID 的“leaky”方案在效率上相当，保持竞争力 |
| **[22]** | *Risk Averse Alert Prioritization for IDS Using Subnormal Gaussian Fuzzy Models* | 使用 **子正态高斯模糊数** 同时建模威胁严重度、检测置信度、组织风险偏好；基于模糊排名实现 **风险感知的告警排序** | 入侵检测系统（CIC‑IDS2017、NSL‑KDD） | 在探测器降级情形下 NDCG rel@100 达 0.9963，显著优于基线（0.8215） |
| **[23]
