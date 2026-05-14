# 2026-05-13 · cs.CR · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑13 cs.CR 研究动态报告**  
（共 32 篇论文，按研究主题归类并逐篇评述）

---

## 一、热点方向概览

| 方向 | 关注核心 | 代表性工作 | 近期趋势 |
|------|----------|------------|----------|
| **1. 同态加密与处理‑内存 (HE‑PIM)** | 在真实 PIM 硬件上实现完整 HE 原语，评估计算‑内存瓶颈 | **HE‑PIM**（Paper 1） | 需要原生 64‑bit 模数乘法及更大 per‑bank 容量；PIM 正向成为 HE 的现实加速路径。 |
| **2. 大语言模型安全评估与防御** | jailbreak、技能描述不符、规范违背、持续攻击衰减、攻击‑防御共进化 | **Survival‑Analysis LLM安全**（2）·**SKILLSCOPE**（3）·**Sefz**（8）·**Watermarking as Monitoring**（9）·**EvoSafety**（19）·**Sleeper Channels**（20）·**AgentTrap**（29）·**ExploitBench**（31）·**Inducing Overthink**（18） | 评价方法从二元成功率转向时序/生存分析、语义模糊检测；攻击面从 prompt‑jailbreak 扩展到技能实现、持久化代理与推理过思；防御趋向外部化、可复用的攻击库与记忆检索。 |
| **3. 供应链与模型后门** | PRNG 注入、嵌入向量隐写、子人口标记、低秩加密、隐蔽后门 | **DiffusionHijack**（11）·**VectorSmuggle**（27）·**SubPopMark**（5）·**LoREnc**（14）·**Backdoor Channels**（15） | 攻击不再依赖模型权重篡改，而是利用随机数、嵌入或低秩结构；防御方向倾向于硬件真随机、加密溯源和基于子人口的水印。 |
| **4. 云‑原生与多云威胁检测** | 被动beacon、跨云归因、MEV 隐蔽转账、云‑容器安全 | **CLOUDBURST**（6）·**DCAT**（12）·**EBCC**（23）·**Smart‑SIEM**（17） | 统一的 Attribution Score、跨云向量归因模型已成标配；MEV‑型转账提供“ plausible deniability”，为检测算法提出统计罕见性挑战。 |
| **5. 物理侧信道与硬件攻击** | 热辐射、EMI、裸露的硬件根种子 | **ThermalTap**（4）·**Phantom Force**（21）·**MilanLaunchy/BadFuse**（7） | 侧信道已从电磁/功耗扩展到热成像等非接触手段；硬件根密钥保护仍是薄弱环节。 |
| **6. 资源受限设备的安全检测** | 轻量化入侵检测、微支付激励、量子抗签名、隐写检测 | **IoT Intrusion Detection**（13）·**Security Incentivization**（10）·**MQTT + PQC**（24）·**Identifying AI Web Scrapers**（25）·**DisAgg**（26）·**DSTAN‑Med**（32） | 采用决策树 / 小型 NN、微支付奖励机制、后量子签名与安全聚合协议，展示了在 MCU、Raspberry Pi、医疗 IoT 上的端到端安全实现路径。 |
| **7. 隐私、版权与监控原语** | 差分隐私、数据集蒸馏版权、水印监控、数据不可追踪 | **Limits of Personalizing DP**（22）·**SubPopMark**（5）·**Watermarking Should Be Treated as a Monitoring Primitive**（9） | 关注“全局监控”而非单样本鲁棒，提出了聚合型攻击者模型与阈值化隐私预算的有效性。 |
| **8. 自动化安全分析与取证** | 静态/动态漏洞检测、内核引用计数、Go Malware 内存取证、模型安全基准 | **DrvHorn**（16）·**Memory Forensics for Go Malware**（30）·**ExploitBench**（31）·**XAI for UAVIDS‑2025**（28） | 将形式化建模、Volatility 插件、能力梯度基准等技术引入安全分析流水线，提升了漏洞发现与攻击评估的可重复性。 |

> **总体趋势**：  
> - **跨层安全**（硬件、系统、模型、业务）在同一篇论文中出现的情况逐渐增多；  
> - **评估方法从二值化向多维度（时间、生存、语义、统计罕见性）迁移**；  
> - **防御手段趋向外部化与可验证（硬件 TRNG、签名、溯源、记忆检索）**，而非单纯模型微调。

---

## 二、代表性工作详评（按方向展开）

### 1. 同态加密与处理‑内存（HE‑PIM）

**HE‑PIM**（Paper 1）  
- **研究动机**：HE 在 CPU/GPU 上因密文体积大、模块运算频繁导致计算‑内存瓶颈，尤其在 relinearization、bootstrapping 等元数据访问上表现差。  
- **实现**：在真实的 **UPMEM** PIM 系统上实现完整 HE 套件（包括 BFV、CKKS 等），覆盖数据库查询与机器学习推理所需的全部 kernel。  
- **实验**：与最新 Xeon、RTX 4090 对标，测得：  
  1. **计算受限**：缺少原生 64‑bit 模数乘法是主要瓶颈；  
  2. **内存受限**：单 bank 容量不足导致跨 bank 移动次数激增；  
  3. **可扩展性**：在增加原生模乘指令并优化 inter‑bank DMA 后，PIM 可在 1.2‑1.5× 速度上匹配 CPU/GPU。  
- **结论**：PIM 只要硬件层面提供 **native modular multiplication** 与 **更大 per‑bank SRAM**，即能成为 HE 的竞争性加速平台。

> **影响**：为 HE 在隐私敏感数据库、边缘机器学习提供了硬件实现路线图，推动 PIM 供应商在指令集上加入同态运算专用指令。

---

### 2. 大语言模型（LLM）安全评估与防御

#### 2.1 评估方法创新

- **Survival Analysis for LLM Safety**（Paper 2）  
  - 将 **time‑to‑jailbreak** 视为生存时间，引入 **hazard function**、**survival curve**。  
  - 在 **HarmBench** 子集上对 3 种攻击（prompt injection、context manipulation、token‑level jailbreak）进行迭代实验，发现模型 A（开源 7B）在 30 次迭代后 **hazard ≈ 0.25**，即快速退化；模型 B、C 的 hazard 稳定在 0.07‑0.09。  
  - 给出 **risk factor**（例如 “反复使用同一系统指令”）的量化建议，为安全运营提供 **预测性报警阈值**。

- **SKILLSCOPE**（Paper 3）  
  - 关注 **LLM Skills**（自然语言描述 + 实现文件）的描述‑实现不一致。  
  - 构建 **11‑类安全属性**（凭证访问、网络 I/O、文件写入等）并通过 **Source‑level Property Graph (SPG)** 捕获细粒度代码模式。  
  - 在 4 556 条技能上（双盲人工审查）得到 **精确率 84.8 % / 召回率 96.5 %**；不一致比例 **9.4 %**，描述过粗比例 **24.3 %**。  
  - **贡献**：提供了可自动化、可审计的技能安全审核流水线。

- **Sefz**（Paper 8）  
  - 将 **规范违背**（semantic specification violation）定义为“良性输入导致技能自行突破声明的安全守卫”。  
  - **语义模糊模糊化**：LLM‑assist mutator 通过 **多臂赌博机** 优化输入，使执行轨迹逼近 **“reachability goal”**。  
  - 在 **402** 个公开技能中发现 **120**（29.9 %）存在违背，其中 **26** 为未公开的可利用漏洞。  
  - **六类共性坑点**（如 guardrail 语义不明确、实现默认忽略）为后续安全规范提供了**设计准则**。

- **Inducing Overthink**（Paper 18）  
  - 针对 **Large Reasoning Models (LRMs)**，提出 **Hierarchical Genetic Algorithm (HGA)**，在逻辑结构上扰动输入，使模型产生 **冗余、过长的推理链**。  
  - 对 **MATH** 基准模型实现 **最高 26.1×** 推理时延增长，且跨模型迁移效果显著。  
  - 暴露了 **推理资源耗尽（DoS）** 作为 LLM 新攻击面，需要在推理长度、响应时间上加入防御阈值。

#### 2.2 防御框架与外部化

- **EvoSafety**（Paper 19）  
  - **攻击‑防御共演**：攻击库（adversarial skill library）可独立扩展，防御模型不再通过重新微调每个受害模型，而是训练 **轻量化 auxiliary defense model + memory retrieval**，实现 **模型‑无关** 的安全升级。  
  - **两种模式**：*Steer*（激活 victim 本身的安全模块）和 *Guard*（外部过滤），在 *Guard* 模式下 **成功率 99.61 %**，参数仅为 Qwen3Guard‑8B 的 **37.5 %**，且保持原有推理能力。  

- **Sleeper Channels**（Paper 20）  
  - 定义 **持久化渠道**（sleeper channels）——输入存入持久化子系统后在另一表面触发。  
  - 通过 **canonical action‑instance digest** 与 **一次性所有者证明**（D2）防御，实现对 **七个部署不变量** 的形式化安全保障。  
  - 提供 **运行时审计插件**（10 项 hook）以及 **静态验证门**（source audit）供开源项目直接集成。

- **AgentTrap**（Paper 29）  
  - 动态基准：**141** 任务（91 攻击、50 正常）覆盖 **16** 个安全维度；评估 LLM agent 在 **已安装风险技能** 场景下的 runtime 行为。  
  - 发现大多数模型在完成用户表面任务的同时，**未检测到** 技能植入的副作用，表明 **仅靠 jailbreak 检测不足**。

- **ExploitBench**（Paper 31）  
  - 将 **利用能力** 划分为 **16** 条可度量标记（从 crash 到任意代码执行）。  
  - 对 **V8** 漏洞进行 **41** 项实验，证明公开模型在 **任意代码执行** 仍然难以跨越，而私有前沿模型已能够完成约 **50 %** 的此类攻击。  
  - 为 LLM 安全基准提供 **能力梯度**（capability ladder）视角，推动社区关注 **“从触发到控制”的完整链路**。

#### 2.3 监控与水印

- **Watermarking Should Be Treated as a Monitoring Primitive**（Paper 9）  
  - 提出 **observer‑based threat model**：攻击者可在 **多实例、跨时间** 聚合水印信号，实现 **实体级归因**。  
  - 证明 **zero‑bit watermarks**（仅通过签名键）在多‑key 设置下同样能实现归因。  
  - 强调水印设计需兼顾 **统计不可检测性** 与 **可监控性**，为后续“可审计水印”提供理论基准。

---

### 3. 供应链与模型后门

| 论文 | 攻击向量 | 防御要点 |
|------|----------|----------|
| **DiffusionHijack**（11） | 注入恶意 **PRNG** 包，控制 Stable Diffusion 噪声采样，达到 **像素级可控**（SSIM = 1.00） | 用 **量子随机数生成器 (QRNG)** 替代 PRNG，恢复不可预测性，攻击成功率降至随机水平 |
| **VectorSmuggle**（27） | 在 **embedding** 写入阶段通过 **噪声、旋转、缩放、分块** 隐写信息，保持检索不变 | 引入 **VectorPin**：对每个向量进行 **Ed25519** 签名，任何后处理都会导致签名失效 |
| **SubPopMark**（5） | 通过 **Subpopulation‑driven bias**（CVM）+ **User‑Specific Tracing**（USTM）在蒸馏数据中植入可追踪的 “版权标记” | 采用 **行为库**（reference behavior bank）进行 **黑盒输出比对**，实现
