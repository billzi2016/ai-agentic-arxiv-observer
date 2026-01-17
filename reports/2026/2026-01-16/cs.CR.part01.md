# 2026-01-16 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑16 cs.CR（计算与语言学—密码学与安全）日度研究动态报告**  
（共 21 篇论文，全文基于摘要，未作任何捏造）

---

## 一、热点方向概览

| 大类 | 代表性论文 | 研究焦点 | 主要技术/数据 |
|------|-----------|----------|---------------|
| **AI/LLM 安全与对抗** | 1、3、4、9、20 | RAG（检索增强生成）中的提示注入、工具调用链 DoS、 jailbreak 框架、生成模型安全防护 | OpenRAG‑Soc、SD‑RAG、MCP、Monte‑Carlo Tree Search、Petri‑net、Flexible Adaptive Sequencing |
| **后量子密码与可信计算** | 5、6 | 可信根、固件、PKI 的后量子迁移方案 | PQC、PEC、X.509、CRL、OCSP |
| **工业、基础设施与供应链安全** | 2、7、12、15、21 | 产业 4.0 设施安全、医院网络韧性、SiP 互连认证、数字物料清单 (BOM)、IDS 警报时序风险预测 | OPC UA、SigmaServer、Defender‑Attacker‑Defender、InterPUF、MPC、极端回归模型 |
| **硬件/体系结构安全** | 8、14、17、18、19 | 零知识硬件验证、AXI 协议监控、条件跳转时序泄漏、Android 加密实现、ARM MTE 性能 | ZK‑CEC、神经网络监控、微指令缓存、trillion‑scale测量、SPEC/服务器工作负载 |
| **隐私泄漏评估** | 10、11、13 | LoRA 适配器作为检测探针、文本‑视频模型成员推断、用户隐私求助行为大规模分析 | LoRA、Rank/Energy 统计、VidLeaks、Reddit 大数据、LLM 微调筛选 |
| **模型溯源与知识演化** | 16 | 通过 fine‑tuning 轨迹验证模型血缘 | 模型编辑、知识向量化、探针样本、算术一致性检验 |

> **总体趋势**：2026 年的安全研究呈现“AI 与传统系统深度交叉、后量子准备进入落地阶段、硬件可验证性与供应链透明化”三大主流脉冲。尤其在 **LLM 体系结构（RAG、工具代理）** 与 **后量子可信根** 两条线上，出现了从 **攻击基准 → 防御框架 → 形式化验证** 的完整链路。

---

## 二、代表性工作详解

### 1. RAG（检索增强生成）安全基准与防御框架  
- **[1] Hidden‑in‑Plain‑Text**  
  - **贡献**：发布 **OpenRAG‑Soc**：面向社交网络的 RAG 评估基准，集合 **稀疏/稠密检索器**、三类实时缓解（HTML/Markdown 清洗、Unicode 正规化、基于归属的回答）并提供端到端 **攻击‑响应时间、检索排序漂移、效用‑延迟** 指标。  
  - **实验**：在真实社交语料上测量“间接提示注入”和“检索投毒”两类攻击，支持 **apples‑to‑apples** 对比不同防御策略的效果。  

- **[9] SD‑RAG**  
  - **贡献**：提出 **“检索阶段安全过滤 + 语义约束图”** 的 **Selective Disclosure** 机制，彻底将 **隐私/安全策略** 与生成模型解耦。  
  - **核心技术**：在检索前执行 **语义消毒**，利用 **图模型** 表示细粒度访问策略，实现 **58% 隐私得分提升**，并在对抗提示注入实验中显著抗攻击。  

- **共性 & 差异**：两篇都在 **RAG** 中关注 **提示注入**，但 **OpenRAG‑Soc** 更侧重 **基准与可重复评估**，提供完整的 **攻击‑防御对照**；**SD‑RAG** 则在 **系统层面** 将安全约束前置至检索，提供 **策略图** 与 **动态约束**，实现更高的 **隐私保护**。两者均兼容稀疏/稠密检索器，可相互补充。

### 2. LLM 代理/工具层面的攻击与红队框架  
- **[3] Stealthy Resource Amplification via Tool‑Calling Chains**  
  - **攻击模型**：在 **Model Context Protocol (MCP)** 下对 **工具调用链** 发动多轮 **DoS**，通过 **文本可见字段编辑 + 模板化返回策略** 诱导代理进行 **冗长工具调用**。  
  - **优化手段**：使用 **Monte‑Carlo Tree Search (MCTS)** 在保持任务成功率的前提下最大化 **token 消耗、能源、GPU KV‑cache 占用**。  
  - **实验结果**：在 **ToolBench/BFCL** 上，单次查询成本提升 **最高 658 倍**，能源消耗提升 **100‑560×**，KV‑cache 占用 **35‑74%**，传统 Prompt Filter 与轨迹监控几乎检测不到。  

- **[4] AJAR (Adaptive Jailbreak Architecture for Red‑teaming)**  
  - **框架定位**：提供 **MCP 服务化** 的 **多轮 jailbreak** 组件，可在 **Petri‑net** 构建的 **工具感知运行时** 中动态调度。  
  - **集成攻击**：实现 **Crescendo、ActorAttack、X‑Teaming** 三种已知攻击，并通过 **回滚 (rollback)**、**转录修复** 提升成功率。  
  - **实验**：在 **HarmBench** 200 条验证行为中，将 X‑Teaming 成功率从 **65% → 76%**，累计成功提前 **1 轮**，Crescendo 的 ASR 提升至 **91%**。工具访问对不同攻击的影响各异（ActorAttack ↑，Crescendo ↓）。  

- **共性与创新点**：两篇均围绕 **LLM 代理的工具层** 进行 **资源/安全攻击**。**[3]** 专注 **成本放大** 的 **DoS**，提供 **自动化搜索**；**[4]** 则面向 **红队评估**，强调 **多轮、回滚、策略切换**，并给出 **可复用服务接口**。二者共同表明 **工具层** 已是 **LLM 安全的核心攻击面**，未来防御需要 **协议层与运行时共同治理**。

### 3. 大模型安全防护总览  
- **[20] Guardrails for trust, safety, and ethical development and deployment of LLM**  
  - **提出**：**Flexible Adaptive Sequencing**（FAS）机制，配合 **trust & safety 模块**，实现 **可插拔、动态适配** 的安全防护流水线。  
  - **特点**：强调 **安全策略的可组合、可演化**，为实际产品提供 **统一的 Guardrail 接口**，兼容多种 LLM 部署形态。  

> **关联**：本工作在概念层面为 **[3]、[4]** 的攻击实现提供防护概念，并可在 **OpenRAG‑Soc** 与 **SD‑RAG** 中作为 **生成端安全插件**。

### 4. 后量子可信计算与 PKI  
- **[5] Towards Quantum‑Resistant Trusted Computing**  
  - **分析**：现有 **Root‑of‑Trust**（RoT）依赖 **RSA/ECDSA**，在量子计算威胁下失效。系统层面探讨 **固件**、**Bootloader** 与 **PQC** 的兼容路径。  
  - **贡献**：给出 **PQC‑enhanced Trusted Computing Architecture**（包含 **PEC**—Post‑Quantum Encryption Component），并提供 **集成路线图**，强调 **固件更新的紧迫性**。  

- **[6] Shaping a Quantum‑Resistant Future: Strategies for Post‑Quantum PKI**  
  - **贡献**：系统化 **PKI** 迁移至 **PQ**，聚焦 **X.509** 证书结构、**CRL** 与 **OCSP** 的量子安全改造。  
  - **方法**：通过 **算法选型、兼容性评估**，制定 **双签名**（传统+后量子）过渡策略，并对 **证书撤销机制** 进行 **量子安全扩展**。  

- **共性**：两篇均从 **根信任** 与 **公共密钥基础设施** 两层面阐述 **后量子迁移路径**，分别侧重 **硬件/固件层** 与 **证书/撤销层**，形成完整的 **端到端量子安全生态**。

### 5. 工业、医院、供应链安全模型  
- **[2] Secure Data Bridging in Industry 4.0**  
  - **问题**：**Brownfield**（老旧、非 OPC UA）系统与 **安全区/不安全区** 的数据交互瓶颈。  
  - **方案**：提出 **SigmaServer** ——基于 **TCP 层聚合** 的 **OPC UA** 扩展，实现 **安全‑不安全区桥接**。在 **OT 测试床** 中验证了 **实时性与可靠性**。  

- **[7] A Defender‑Attacker‑Defender Model for Optimizing the Resilience of Hospital Networks**  
  - **模型**：三阶段 **防‑攻‑防** 优化模型，捕获 **医院服务–IT 基础设施耦合**，将网络攻击映射为 **服务容量削减**。  
  - **实验**：基于 **德国医院网络** 数据，发现 **城市地区备份容量** + **全网 IT 加固** 是提升韧性的关键。  

- **[12] InterPUF**  
  - **创新**：在 **可重构互连层** 中嵌入 **路由延迟 PUF**，配合 **多方计算 (MPC)** 实现 **分布式根信任**，硬件开销 **<0.3%**，验证延迟 **十几纳秒**。  

- **[15] A Survey on Mapping Digital Systems with Bill of Materials**  
  - **综述**：系统回顾 **BOM** 在 **硬件、软件、AI 模型、数据集、密码资产** 四个维度的标准化历程，指出 **四大缺口**（生成质量、跨域一致性、动态更新、隐私泄露防护）。  

- **[21] Predicting Tail‑Risk Escalation in IDS Alert Time Series**  
  - **方法**：将 **极端回归（Extreme‑Regime Forecasting）** 应用于 **IDS 警报** 时序，提取 **强度、波动、短期动量** 三类特征，构建 **监督学习** 预测模型。  
  - **结果**：在公开 IDS 数据集上实现 **91%** 准确率、**98%** 精确率，提供 **可视化预警仪表盘**。  

> **跨领域关联**：工业桥接、医院韧性、互连 PUF 与 BOM 的统一目标是 **提高系统级可信度与供应链可视化**。**[21]** 的时序预测技术可进一步用于 **工业 & 医院 现场感知** 的 **异常预警**。

### 6. 硬件形式化验证与体系结构防护  
- **[8] Proving Circuit Functional Equivalence in Zero Knowledge (ZK‑CEC)**  
  - **问题**：传统隐私硬件验证只能 **仿真**，缺乏 **形式化** 保证。  
  - **方案**：构建 **零知识证明** 证明 **秘密 IP 与公开规格的功能等价**（只泄露 proof 长宽）。实现对 **AES S‑Box** 等算术单元的 **实用时延验证**。  

- **[14] IMS: Intelligent Hardware Monitoring System for Secure SoCs**  
  - **实现**：在 **AXI** 总线旁部署 **神经网络** 检测器，捕获 **协议违规 DoS**（头部字段篡改）。  
  - **性能**：检测精度 **98.7%**，延迟 **≤3%**，吞吐 **>2.5 M 推理/秒**，硬件占用 **≤9% LUT**，在 **Zynq UltraScale+** 上验证可行。  

- **[17] On Abnormal Execution Timing of Conditional Jump Instructions**  
  - **发现**：条件跳转的 **macro‑fusion** 受 **微指令缓存位置** 与 **L1 I‑Cache 偏移** 影响，导致 **可观测的时序差异**。  
  - **利用**：通过 **32‑字节对齐** 消除变异，提升 **密码库** 运行平均 **2.15%**（最高 **10.54%**）的性能；同时展示可作为 **16.14 Mbps** 隐蔽信道。  

- **[18] DROIDCCT: Cryptographic Compliance Test via Trillion‑Scale Measurement**  
  - **规模**：在 **5 × 10⁸** Android 设备上收集 **万亿级** Keystore 调用日志，自动检测 **随机数弱生成、计时侧信道** 等缺陷。  
  - **结论**：不同厂商/芯片组间的 **加密实现质量高度不均**，凸显 **统一合规测试平台** 的必要性。  

- **[19] ARM MTE Performance in Practice (Extended Version)**  
  - **评测**：在 **A7x、A5x、Cortex‑X、AmpereOne、Apple M5** 五类芯片上测量 **Memory Tagging Extension (MTE)** 的开销。  
  - **结果**：对 **SPEC** 基准开销一般，**RocksDB、Nginx、PostgreSQL** 等服务器工作负载最高 **6.64×**；分析出 **TLB miss、标签检查流水线** 为主要瓶颈，并给出 **硬件微架构改进建议**。  

> **整体关联**：这几篇共同构筑了 **硬件层面的安全可验证体系**——从 **零知识形式化**, **实时监控**, **时序侧信道**, **大规模合规测量**, 到 **硬件安全特性 (MTE)** 的 **性能‑安全权衡**，形成从 **理论到部署** 的闭环。

### 7. 隐私泄漏评估与用户行为分析  
- **[10] LoRA as Oracle**  
  - **思路**：在冻结的模型上附加 **Low‑Rank Adaptation (LoRA)**，监测 **适配器的梯度/能量变化** 来区分 **后门/成员** 与 **正常样本**。  
  - **优势**：无需原始训练数据或模型改动，**低成本、模型无关**，适用于 **黑盒部署** 场景。  

- **[11] VidLeaks**  
  - **目标**：首次针对 **Text‑to‑Video (T2V)** 模型进行 **成员推断攻击**。  
  - **核心信号**：① **Spatial Reconstruction Fidelity (SRF)**：对关键帧进行 Top‑K 相似度放大；② **Temporal Generative Stability (TGS)**：多次查询的语义一致性度量。  
  - **实验**：在 **AnimateDiff**、**InstructVideo** 上的 AUC 达 **82.9% / 97.0%**，即使仅黑盒查询也能成功，展示**视频生成模型的严重隐私泄漏**。  

- **[13] Understanding Help Seeking
