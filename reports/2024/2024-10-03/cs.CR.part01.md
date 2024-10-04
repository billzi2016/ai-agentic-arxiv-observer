# 2024-10-03 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2024‑10‑03 cs.CR 研究动态报告  
**共计 17 篇论文**，涵盖 **区块链安全、LLM（大语言模型）安全与隐私、工业物联网、硬件侧信道、无人机 GNSS 抗攻击、密码学密钥生成等** 多个前沿方向。以下按研究热点划分，每一子方向先给出整体概览，再逐篇阐释核心贡献、技术要点、实验对象与潜在应用，最后归纳本日值得关注的趋势与未来工作方向。

---

### Ⅰ 热点概览

| 方向 | 论文数量 | 关键技术关键词 | 主要任务/应用 |
|------|----------|----------------|----------------|
| **区块链欺诈检测** | 1 | node2vec、图嵌入、动态嵌入、风险评分 | 实时识别 Ethereum 上的欺诈地址 |
| **LLM 安全（防 jailbreak、watermark、agent）** | 9 | 数据策划、稀疏表征调节、adaptive attack、watermark robustness、Agent Security Bench、安全‑效用平衡 | 防止模型被诱导输出有害内容、检测/规避水印、评估 LLM‑agent 漏洞 |
| **隐私保护 LLM 推理** | 1 | 同态加密 (HE)、LoRA、Gaussian kernel、Transformer 改造 | 在加密态下实现高效个性化微调与推理 |
| **工业物联网边缘安全** | 1 | ARM TrustZone、边缘网关、垂直/水平集成 | 构建安全、低延迟的 Industry 4.0 信息桥梁 |
| **硬件侧信道攻击** | 1 | HDMI/USB 供电侧信道、功率分析 | 通过外设端口被动监测 GPU 计算行为 |
| **无人机 GNSS 抗攻击** | 1 | 两相路径恢复、风场适应 | 在 GNSS 丢失或被欺骗时自救返航 |
| **防伪复制检测 (CDP)** | 1 | 合成物理 Copy‑Detection Pattern、ROC 分析 | 用低成本实体标记提升防伪系统可靠性 |
| **组织层面事件响应成熟度** | 1 | IR‑CMM、优先级排序、组织文化 | 将事件响应能力映射到风险排序的实用框架 |
| **移动用户密钥协商** | 1 | AAA（Accumulative‑Adaptable‑Additive）方法、等价性分析 | 在已有已验证数据上持续生成共享密钥，提升隐私与认证 |

> **整体趋势**：  
> 1. **对抗性思维的逆向迁移**——从防御转向主动评估“攻击者可以如何优化”。如 **Adaptive Watermark Attacks**、**Agent Security Bench**、**AutoDAN‑Turbo**。  
> 2. **实时、轻量化安全调节**——在推理阶段直接调节模型内部表征（**Jailbreak Antidote**）或在硬件层面利用现成端口进行侧信道监测（**HDMI/USB**）。  
> 3. **系统层面的安全闭环**——从 **区块链图嵌入** 到 **组织 Incident‑Response 成熟度**，均强调“动态、持续、可扩展”的安全评估与响应机制。  
> 4. **隐私与可用性的并行优化**——同态加密友好 Transformer、稀疏安全调节、轻量自救无人机等，均在保证安全的同时兼顾计算/能耗约束。

---

### Ⅱ 详细子方向与论文拆解  

#### 1. 区块链欺诈检测  
**[1] RiskSEA : A Scalable Graph Embedding for Detecting On‑chain Fraudulent Activities on the Ethereum Blockchain**  
- **核心贡献**：首次将 **node2vec** 与交易行为特征相结合，构建可在 **整个 Ethereum 地址集合** 上实时更新的风险评分系统。  
- **技术创新**：  
  1. **Node2vec Embedding Propagation**：在图结构保持不变时，仅传播已有嵌入，从而避免全图重新计算。  
  2. **Dynamic Node2vec Embedding**：针对每轮新产生的交易动态更新嵌入，使得模型能够追踪快速演化的链上图。  
- **实验**：在公开的 Ethereum 交易图上对比静态、传播式、动态三类嵌入；结果表明 **行为特征+嵌入** 提升分类准确率显著，且 **动态嵌入** 超越传播式方案。  
- **应用场景**：监管机构、交易所、安全审计公司可直接部署该系统，实现 **秒级** 并行风险打分，提前预警诈骗地址。

#### 2. LLM 安全与对抗（防 jailbreak、watermark、agent）  

##### 2.1 防御与安全‑效用平衡  
| 论文 | 关键技术 | 防御层面 | 实验对象 |
|------|----------|----------|----------|
| **[2] Data to Defense** | Adaptive data curation + 生命周期防御框架 | 训练前–后全流程 | 主流 LLM（未指明） |
| **[4] Jailbreak Antidote** | 稀疏表征调节（约 5% hidden state） | 推理阶段实时安全调节 | 9 种模型（2B‑72B） |
| **[15] LLM Safeguard is a Double‑Edged Sword** | 对抗性短提示（≈30字符）+ 污染微调 | 利用 safeguard 的 **false‑positive** | Llama Guard 3、其它 safeguard |
| **[17] AutoDAN‑Turbo** | 黑盒策略自探索、plug‑and‑play 人工策略 | 完全自动 jailbreak 生成 | GPT‑4‑1106‑turbo 等公共基准 |

- **共性**：均不依赖额外的外部检测模型，而是通过 **数据层面**（[2]）或 **模型内部表征层面**（[4]）直接调节安全性；强调 **无额外推理时延** 或 **无额外 token 开销**。  
- **差异**：  
  - **[2]** 关注 **自定义（fine‑tuning）阶段** 的数据筛选与免疫，提出 **前‑中‑后** 三段防御，实验显示对 jailbreak 攻击的成功率压制至 0%。  
  - **[4]** 通过 **稀疏调节**（5%）实现 **安全‑效用可调**，在 10 种 jailbreak 攻击上均优于 6 种传统防御，且几乎不增加延迟。  
  - **[15]** 揭示 **false‑positive** 也能被滥用，利用极短的对抗性提示即可把安全护栏误触发，导致 **拒绝服务（DoS）**。  
  - **[17]** 采用 **黑箱自探索** 自动寻找 jailbreak 策略，攻击成功率提高 74.3%（在 GPT‑4‑turbo 上达 88.5%），并且可以 **插件式** 融入已有人工策略。

##### 2.2 Watermark（版权标记）防御与攻击  
| 论文 | 贡献 | 方法 | 实验 |
|------|------|------|------|
| **[5] Optimizing Adaptive Attacks against Watermarks** | 将 watermark 鲁棒性正式化为目标函数，使用 **preference‑based optimization** 生成自适应规避攻击 | Adaptive paraphraser (Ada‑WM‑Evasion) | 攻破所有已调研 watermark，跨 watermark 泛化 |
| **[12] Discovering Spoofing Attempts on Language Model Watermarks** | 首次提出 **统计检测** 方法，辨别伪造 watermark；证明现有学习式 spoofing 必留可检测痕迹 | 基于统计检验的后置检测 | 在所有学习式 spoofing 上实现高检验功效 |
| **[14] Theoretically Grounded Framework for LLM Watermarking** | 给出 **联合优化** 的理论框架，推导 **分布自适应 watermark (DAWA)** 的闭式最优解；兼顾 **极低 FPR** 与 **无失真** | 通过 surrogate model 实现模型无关、低开销的水印嵌入 | 在 Llama‑2‑13B、Mistral‑8×7B 上验证 ultra‑low FPR 效果 |

- **共性**：都把 **watermark** 视为 **检测-生成游戏**，既要 **提高检测率**，又要 **控制文本失真 / 误报率**。  
- **创新点**：  
  - **[5]** 引入 **自适应优化**，直接针对特定 watermark 进行攻击，展示了现有 watermark 在 **有针对性** 攻击面前的脆弱性。  
  - **[12]** 逆向提供 **检测** 手段，指出 **学习式 spoofing** 总会留下统计异常，可用于 **事后审计**。  
  - **[14]** 从 **信息论/统计学** 出发，给出 **最优水印** 的闭式解，提出 **分布自适应** 的实现方案 DAWA，显著降低误报并保持文本质量。

##### 2.3 LLM‑Agent 全链路安全基准  
**[11] Agent Security Bench (ASB)**  
- **框架概述**：系统化定义 **LLM‑agent** 的攻击面（system prompt、user prompt、tool 使用、记忆检索），提供 **10 大场景**（电商、自动驾驶、金融等）和 **400+ 工具** 的统一评测平台。  
- **攻击集**：10 种 prompt 注入、1 种 memory poisoning、1 种 **Plan‑of‑Thought** 后门、4 种混合攻击。  
- **防御集**：11 种现有与新提出的防御措施。  
- **评测结果**：平均攻击成功率 **84.30%**，防御效果整体有限；同时提出 **utility‑security 平衡指标**。  
- **意义**：首次提供 **大规模、可重复** 的 LLM‑agent 安全基准，暴露了 **agent 生命周期** 各阶段的薄弱环节，为后续防御设计提供了清晰的目标。

##### 2.4 综合趋势（LLM 安全）  
1. **攻击向适应性、优化化演进**：从固定 “jailbreak prompt” 到 **自适应优化攻击**（[5]、[17]），显示攻击者已可以利用自动搜索、强化学习等手段快速生成高效攻击。  
2. **防御向 **运行时可调** 与 **轻量化** 迁移：**Jailbreak Antidote** 通过稀疏内部状态调节，实现 **安全‑效用平衡** 而几乎不影响吞吐；**Data to Defense** 则把防御嵌入 **模型定制全流程**，避免额外推理模块。  
3. **评测体系化**：**Agent Security Bench** 为 LLM‑agent 的安全评估提供统一基准，促使研究从“单点攻击”转向 **全链路安全**。  
4. **水印的理论化与检测**：**DAWA** 给出 **分布自适应** 水印的最优解，**[12]** 则提供可靠检测手段，两者共同推动 **版权追踪** 从“可用‑可破”向 “可用‑可检” 边缘化。

#### 3. 隐私‑可用并行的 LLM 推理  
**[7] Encryption‑Friendly LLM Architecture**  
- **动机**：在 **同态加密 (HE)** 环境下直接运行 Transformer 太耗时，阻碍隐私敏感场景（如医疗、金融）的 LLM 服务。  
- **方案**：改造 Transformer，使其 **HE‑友好**：① 使用 **LoRA**（低秩适配）进行 **私人微调**，② 引入 **Gaussian kernel** 代替部分非线性运算，提升 HE 下的计算效率。  
- **性能**：在 **私有微调** 阶段提升 **6.94×**，推理阶段提升 **2.3×**，且 **模型性能** 与明文基准相当。  
- **意义**：提供了 **可落地的隐私保护推理路径**，为监管合规环境下的 LLM 商业化奠定技术基础。

#### 4. 工业物联网（IIoT）安全边缘网关  
**[8] An Edge‑Computing based Industrial Gateway for Industry 4.0 using ARM TrustZone Technology**  
- **目标**：实现 **垂直（层级可视化）** 与 **水平（跨工厂协作）** 的信息融合，同时满足 **安全** 与 **实时** 要求。  
- **实现**：在 **ARM TrustZone** 上构建 **边缘计算网关**，将 IT 与 OT 系统桥接；原型在 **远程生产线维护** 场景中演示，突出了 **安全隔离** 与 **本地化计算** 的优势。  
- **潜在部署**：适用于智能制造、供应链协同、关键基础设施的安全数据流转。

#### 5. 硬件侧信道攻击  
**[9] Exploiting HDMI and USB Ports for GPU Side‑Channel Insights**  
- **攻击原理**：通过在 **HDMI/USB** 端口插入自制监测装置，捕获 **高分辨率功率波形**，利用功耗模式推断 GPU 正在执行的任务（如神经网络前向、视频渲染）。  
- **关键点**：攻击不干扰原有数据通道，能够悄无声息地收集信息，且 USB/HDMI 在几乎所有计算设备上均存在。  
- **安全启示**：需要在硬件设计层面加入 **功率噪声** 或 **端口访问控制**，防止此类被动泄密。

#### 6. 无人机 GNSS 抗攻击自救系统  
**[6] Towards a Self‑rescuing System for UAVs Under GNSS Attack**  
- **问题**：GNSS 无加密、无认证，易受 **欺骗 (spoofing)** 与 **干扰 (jamming)**，导致无人机失控。  
- **方案**：**两相（Forward / Backward）** 路径记录与逆向生成机制：  
  1. **Forward Phase** 持续记录飞行轨迹、风向信息。  
  2. **Backward Phase** 基于记录与实时风场，计算返回路径。  
- **优势**：**轻量**、
