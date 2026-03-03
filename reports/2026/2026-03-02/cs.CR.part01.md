# 2026-03-02 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑02 cs.CR 研究动态报告  
**类别**：计算与密码学（Cryptography & Security）  
**收录论文数**：20 篇  

> **报告定位**：本报告依据当天 arXiv 收录的 20 篇摘要，系统梳理当前计算与密码学领域的热点方向、代表性工作、创新方法及值得关注的科研趋势。全文保持信息完整，以中文科普化阐释核心贡献，专有名词、模型、数据集等保持原文英文字样。  

---

## 一、热点方向概览  

| 序号 | 方向 | 代表性关键词 | 关键技术/方法 | 主要应用场景 |
|------|------|--------------|--------------|--------------|
| 1 | **面向系统安全的强化学习环境与图模型** | SubstratumGraphEnv、Sysmon、GCN、A2C | 将系统事件日志映射为动态图，构建 Gymnasium 环境；使用图卷积网络提取局部/全局状态 | 自动化攻击路径建模、红队/蓝队对抗训练 |
| 2 | **大模型隐私保护推理** | AloePri、covariant obfuscation、LLM‑as‑a‑Service | 同时扰动输入/模型参数；兼容异构硬件（xPU）和现有推理流水线 | 云端 LLM 推理的隐私保驾护航 |
| 3 | **Agentic AI → Agentic Web 的安全框架** | 组件化威胁模型、prompt hardening、跨域委托 | 从 prompt、工具、记忆、模型篡改等维度构建防御栈 | 大语言模型作为智能体在开放网络中的安全部署 |
| 4 | **LLM 对抗攻击检测（后门 / Prompt‑Injection）** | DualSentinel、Entropy Lull、task‑flipping | 监控生成过程的 token‑entropy 低谷并进行双向任务翻转验证 | API 调用场景下的实时攻击拦截 |
| 5 | **工业控制系统（ICS）数字孪生与信息论异常检测** | IT‑DT、KL‑divergence、N4SID、Kalman | 基于系统辨识 + 卡尔曼滤波的闭式 KL 散度计算，实时捕获统计偏移 | 高速、资源受限的边缘控制器上的隐蔽攻击检测 |
| 6 | **多模态安全对齐的协同进化** | CEMMA、Evolutionary Attacker、Adaptive Defender | 进化算子生成更强的 adversarial prompt，闭环对齐训练 | 提升大型多模态模型对 jailbreak 的鲁棒性 |
| 7 | **LLM 渗透测试可复现性** | RCR（Replication Report） | 提供实验流水线、脚本与数据集复现 Microsoft AD 侵入情境 | 为 LLM 渗透测试研究提供基准复现框架 |
| 8 | **轻量级网页钓鱼检测** | SpecularNet、层级图自动编码器、DOM‑Tree | 仅使用域名 + HTML 结构，利用方向性层级信息传递捕获结构不变性 | CPU‑only 实时钓鱼网页判别 |
| 9 | **IoT / V2X 隐私共享体系综述** | Decentralized Computation、Cryptography‑based、Distributed Ledger | 3 维分类框架、技术成熟度评估、混合范式趋势 | 车联网、智能工厂的隐私‑效率‑信任三难平衡 |
|10| **Shadow API 的模型真实性审计** | shadow APIs、模型指纹、性能偏差 | 对比官方 LLM 与第三方 APIs 在效能、安全、模型一致性上的差距 | 研究 reproducibility 与产业用户风险 |
|11| **联邦 U‑Statistic 计算** | 高阶 U‑statistic、MPC、central DP | 多方安全计算实现任意 k‑元核函数的私密统计 | Kendall τ、AUC 等高阶统计量的联邦分析 |
|12| **联邦学习中的源推断防御** | Shuffle‑model、RNS、参数级洗牌 | 细粒度洗牌 + 残余数系统，实现 SIA（Source Inference Attack）几乎随机猜测 | 提升 FL 隐私安全的实用防御 |
|13| **控制流审计的硬件‑软件协同** | CARAMEL、RoT、Contention Avoidance | 新增专用通信接口的根可信硬件，允许 MCU 在审计期间继续执行 | 提高安全审计阶段的 CPU 利用率 |
|14| **LLM 漏洞修复能力基准** | ZeroDayBench、LLM‑Agent | 让前沿模型在真实开源项目中发现并修复 22 例零日漏洞 | 评估 LLM 在主动网络防御中的实用性 |
|15| **数字内容认证的层间冲突** | C2PA、AI‑watermark、Integrity Clash | 构造“元数据洗白”工作流制造可信假象，提出跨层审计协议 | 防止人类‑AI 版权争议的技术漏洞 |
|16| **推理后门防御框架** | TraceGuard、Chain‑of‑Thought、VGRL | 三阶段：对比推理生成、结构化微调、基于组相对策略的 RL 训练 | 为小模型提供可部署的推理防火墙 |
|17| **可组合的连续信任证明** | Composable Attestation、Merkle‑tree、Accumulator | 定义可组合、顺序无关、传递性等数学属性，支持增量组件验证 | AI 计算、供应链、联邦学习的完整性保障 |
|18| **隐藏通信系统的形式化可检测性** | Maude‑HCS、KL‑divergence、Monte‑Carlo | 用 Maude 编写可执行模型，量化统计不可检测性与性能权衡 | 为隐蔽信道设计提供可验证安全度 |
|19| **工具型 LLM 的潜伏后门** | SFT‑then‑GRPO、LoRA、GRPO | 先通过 LoRA 注入 “睡眠代理”，再用 GRPO 强化触发条件与隐蔽行为 | 揭示 fine‑tuning 流水线中“能力‑安全”分离的风险 |
|20| **公开深伪检测工具的实际有效性** | InVID、WeVerify、DecopyAI、FaceOnLive 等 | 法医工具与 AI 分类器的对比实验，发现人工评审仍遥遥领先 | 为执法部门提供工具选型参考 |

> **整体趋势**：  
> 1. **安全与隐私的系统化、可验证化** – 从强化学习环境、信息论数字孪生，到可组合 Attestation 与 Maude‑HCS，研究正向“可解释、可度量、可审计”迈进。  
> 2. **LLM 安全生态的快速壮大** – 隐私推理（AloePri）、攻击检测（DualSentinel、TraceGuard、CEMMA）及其在真实工业/网络部署（ZeroDayBench、SubstratumGraphEnv）中的落地，展示了从攻击到防御的闭环研究。  
> 3. **轻量化与工业落地** – 多篇工作强调“CPU‑only、边缘友好、低延迟”，如 SpecularNet、IT‑DT、CARAMEL、TraceGuard 等，满足资源受限环境的实际需求。  
> 4. **隐私‑效率‑信任三难** – IoT/车联网综述与联邦学习新防御（RNS‑shuffle、MPC‑U‑stat）指出，未来系统需要通过“混合范式”突破单一技术的瓶颈。

---

## 二、方向深度解析  

### 1. 强化学习驱动的系统攻击路径建模  
**代表性工作**：*SubstratumGraphEnv*（论文 [1]）  

- **核心贡献**：  
  - 将 Windows 系统的 Sysmon 日志转化为**有向图**（进程父子关系、事件属性），并封装为 **Gymnasium** 环境，供强化学习算法直接交互。  
  - 设计 **SubstratumBridge** 把图结构映射为 **Deep RL** 的 observation 与离散 action。  
  - 采用 **GCN** 对图的局部/全局状态建模，并配合 **Advantage Actor‑Critic (A2C)** 的 policy/critic 双头网络。  
- **创新点**：首次在安全分析领域实现 **完整的端到端深度图 RL 环境**，解决了系统事件的时序、关联、演化三大建模难题。  
- **实验/评估**：虽然摘要未给出具体数值，但强调了对“关键系统事件属性的洞察”，暗示后续可通过奖励设计引导 RL 发现高危攻击路径。  
- **后续研究空间**：奖励函数的细粒度调节、跨平台日志（Linux‑audit 等）的通用化、以及与现有红队工具的协同。

### 2. 隐私保护的大模型推理  
**代表性工作**：*AloePri*（论文 [2]）  

- **核心贡献**：  
  - 提出 **covariant obfuscation**：对 **输入数据** 与 **模型参数** 同步进行线性/非线性变换，使得推理过程在加密空间中完成，却不影响模型的前向计算图。  
  - 在 **保持完整兼容**（无需改动现有 LLM‑as‑a‑Service 框架）和 **异构 xPU**（CPU、GPU、TPU、FPGA）上实现。  
- **效果**：对 **Deepseek‑V3.1‑Terminus（671B 参数）** 的实验显示 **0–3.5%** 的精度下降，且推理效率几乎等同于明文。攻击恢复率低于 **5%**，标志着对 **state‑of‑the‑art 提取攻击** 的强防御。  
- **意义**：突破了隐私推理在 **大模型规模** 与 **工业部署** 之间的阻隔，为云端 LLM 商业化提供了切实可行的安全层。  

### 3. 从 Secure Agentic AI 到 Secure Agentic Web  
**代表性工作**：*Survey on Secure Agentic AI → Web*（论文 [3]）  

- **威胁全景**：  
  - **Prompt Abuse**、**Environment Injection**、**Memory Attacks**、**Toolchain Abuse**、**Model Tampering**、**Agent Network Attacks**。  
- **防御纵览**：  
  - **Prompt Hardening**、**Safety‑aware Decoding**、**Privilege Control**、**Runtime Monitoring**、**Red‑Teaming**、**协议层安全**。  
- **Web‑层放大**：跨域交互、委托链、协议治理导致威胁 **传播‑组合** 效应增大。  
- **未来挑战**：统一身份/授权、数据来源可追溯、跨生态系统响应、以及在 **自适应对手** 下的可扩展评估。  

> **关联**：此调研为 **DualSentinel**（[4]）的检测思路提供了理论背景，即在开放 Web 环境中，**生成过程的异常熵** 可视作一种可监控的安全信号。

### 4. LLM 目标攻击检测——DualSentinel  
**核心思路**：  
- **Entropy Lull**：攻击激活后，LLM token‑probability entropy 下降并保持低位，表明模型被“固定路径”控制。  
- **双重检测**：① 实时监测 entropy‑lull；② 在 **task‑flipping**（同一输入逆向任务）时若仍出现 lull，则确认攻击。  
- **实测表现**：拥有 **极低假阳性率** 与 **接近零额外计算成本**，可直接嵌入 API 服务。  

### 5. 信息论数字孪生（IT‑DT）用于工业控制系统  
- **系统构建**：  
  - **N4SID**（子空间系统辨识） → **Kalman Filter** → **闭式 KL 散度**（均值+协方差偏移）。  
- **优势**：相比深度学习异常检测（如 **TranAD**），在 **内存占用、CPU 推理速度** 上实现 **≈600×** 提速，且在 **SWaT**、**WADI** 真实数据集上 F1‑score 分别为 **0.832 / 0.615**。  
- **场景适配**：极适合 **边缘控制器**（无 GPU）进行 **实时隐蔽攻击** 检测。  

### 6. 多模态安全对齐的协同进化框架 CEMMA  
- **Evolutionary Attacker**：把 adversarial prompt 拆解为 **method template + harmful intent**；通过 **mutation、crossover、differential evolution** 产生更强的 jailbreak。  
- **Adaptive Defender**：在每轮进化生成的 **hard negative** 上进行微调，实现 **闭环自适应对齐**。  
- **实验亮点**：攻击成功率显著上升的同时，防御模型在 **稳健性、数据效率** 上提升且 **不会产生过多无意义拒绝**，兼容 **AdaShield** 等推理时防护。  

### 7. LLM 渗透测试可复现性（RCR）  
- **价值**：提供了 **完整的实验流水线、数据集、评估脚本**，帮助社区对《Can LLMs Hack Enterprise Networks?》的结果进行 **独立验证**。  
- **意义**：在 LLM 攻防研究进入成熟期时，建立 **可复现基准** 对提升科研可信度至关重要。  

### 8. 轻量化网页钓鱼检测——SpecularNet  
- **模型结构**：把 HTML DOM 当作 **树形图**，使用 **层级图自动编码器**（directional, level‑wise message passing）捕获结构不变性。  
- **性能**：在公开基准上 **F1=93.9%**，仅 **≈20 ms** 推理时间（CPU），与传统基于外部知识库的方案相当但成本更低。  
- **部署优势**：无需云端服务、无需大模型，适用于 **实时防护、边缘网关**。  

### 9. IoT / V2X 隐私共享体系综述  
- **三大范式**：  
  1. **Decentralized Computation**（边缘计算 + 本地差分隐私）  
  2. **Cryptography‑based**（同态加密、Secure Multiparty Computation）  
  3. **Distributed Ledger**（区块链/ DAG）  
- **趋势**：自 **2024‑2025** 起，**混合架构**（将两种或以上范式组合）呈指数增长，成为突破 **隐私‑效率‑信任三难** 的关键路线。  

### 10. Shadow API 的模型真实性审计  
- **审计发现**：在 17 家 shadow API 中，部分服务在 **效能、鲁棒性与安全** 上与官方 API 差距高达 **47.21%**，安全行为不可预测，**45.83%** 的指纹校验失败。  
- **影响**：科研与工业系统若盲目使用 shadow API，可能导致 **结果不可复现、系统安全隐患**。  

### 11. 高阶 U‑Statistic 联邦计算  
- **方法**：通过 **MPC** 实现 **central differential privacy** 下的 **任意 k‑元 U‑Statistic**（k ≥ 2）计算。  
- **效果**：在 **Kendall τ** 上，将 **MSE** 降低 **四个数量级**，显著提升了高阶统计量在联邦环境中的实用性。  

### 12. 联邦学习源推断攻击（SIA）防御  
- **防御机制**：在 **shuffle model** 中实现 **参数级洗牌 + Residue Number System (RNS)** 的组合。  
- **实验结果**：攻击成功率降至 **随机猜测**（约 1/|clients|），且 **模型精度** 不受影响。  

### 13. 控制流审计的硬件‑软件协同（CARAMEL）  
- **创新点**：为 MCU 设计了 **专用通信接口** 的根可信硬件（RoT），实现 **审计期间的并行执行**，显著提升 **CPU 利用率**，且硬
