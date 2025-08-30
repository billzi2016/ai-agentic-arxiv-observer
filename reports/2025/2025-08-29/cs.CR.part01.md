# 2025-08-29 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑29 cs.CR（计算机安全）每日研究动态报告**  
（共 20 篇论文，依据标题与摘要完整提炼核心贡献，严格不增添未出现信息；专有名词、模型、数据集、方法名均保留英文原文）

---

## 一、热点方向概览

| 方向 | 涉及论文 | 关键技术/创新点 | 主要应用场景 |
|------|----------|----------------|--------------|
| **1. 自动化漏洞发现与验证** | ① Locus ② A2 ③ Hybrid Cryptographic Monitoring (Side‑Channel) ④ Time‑Based RPC Deanonymization ⑤ Encrypted Traffic Classification | ① 谓词合成 + agentic 框架 ② agentic 价值发现 + PoC 生成 ③ 双模检测（阈值 + Random Forest） ④ 零费用时间关联攻击 ⑤ 基于 inter‑flow 信号的流量特征提取 | 软件模糊测试、移动应用安全、嵌入式密码实现、区块链 RPC 隐私、网络流量监测 |
| **2. LLM 安全、供应链与合规** | ④ VeriLoRA ⑤ LLM 包依赖漏洞 ⑥ RepoMark ⑦ Stealthy Data‑Poisoning ⑧ Model‑Stealing ⑨ Prompt‑Injection ⑩ LLM‑Generated Phishing ⑪ AI‑Agent Cloaking ⑫ AegisShield | 零知识证明 + LoRA ② 大规模依赖抽取与漏洞时效分析 ③ 语义保持的数据标记 + 排名检验 ④ 针对触发器‑无关的毒化 ⑤ 系统化攻击评估框架 ⑥ 跨模型提示注入 ⑦ LLM 内容生成‑检测差距 ⑧ 并发式隐蔽攻击 ⑨ 生成式威胁建模 | LLM 微调安全、供应链风险监控、代码版权审计、AI 代码生成防毒、模型窃取防护、AI 代理安全、钓鱼防御、威胁建模自动化 |
| **3. 区块链与去中心化信任** | ⑦ Zero‑Fee RPC Deanonymization ⑧ Consortium‑Blockchain IoT Onboarding | 时间戳关联的去匿名化 + 大规模实测 ② 共识链+Tamarin 形式化验证 | 区块链用户隐私、智能家居可信注册 |
| **4. 加密理论与隐私技术** | ④ VeriLoRA（ZKP） ⑨ 低导通置换 ⑩ Encrypted Traffic Classification | ZKP 证明前向/后向传播 ② 信息论多源‑Condensers ③ inter‑flow 表征 | 零信任机器学习、密码学构造、通用流量分类 |
| **5. 法规、审计与威胁情报** | ③ EU Cyber‑Legislation ⑳ CISAF ⑲ AegisShield ② PROVSEEK | 风险框架语义化、任务无关取证、AI‑驱动威胁模型生成 | 合规指导、学术/研究设施安全评估、自动化威胁情报 |
| **6. 取证、取证系统与链式推理** | ② PROVSEEK  | 代理编排 + RAG + Chain‑of‑Thought + 行为模型过滤 | 系统级取证、攻击溯源、威胁检测 |

> **整体趋势**：  
> - **Agentic（自主）框架** 在漏洞发现、取证、LLM 微调安全等多子领域快速渗透，强调“自动化生成‑验证‑迭代”。  
> - **零信任与可验证计算**（ZKP、形式化验证）开始与大模型训练、IoT 注册等实际系统深度结合。  
> - **供应链安全** 由传统二进制/网络转向 **LLM 代码/依赖**，出现专门的审计、标记与漏洞时效分析工具。  
> - **攻击手段多样化**：从 **侧信道**、**时间关联**、**提示注入** 到 **网页伪装**，显示对 **AI‑驱动系统** 的新型攻击路径的持续探索。  
> - **标准化评估**（如模型窃取攻击的评估框架）已成为社区需求，帮助统一实验设计与比较基准。

---

## 二、代表性工作详解

### 1. Locus：面向目标状态的谓词合成模糊测试

- **核心贡献**  
  - 提出 **Agentic Predicate Synthesis**：自动合成语义化 **predicate（断言）**，作为从输入到目标状态的中间里程碑。  
  - 通过 **symbolic execution** 保证合成的谓词是 **“relaxed”** 的，即不误删潜在可达路径。  
  - 将谓词插入被测程序，实现 **execution pruning**（提前剔除无望路径）并提供额外的 **coverage guidance**。

- **实验与效果**  
  - 在 **8 款最前沿的模糊测试器**（AFL++, honggfuzz 等）上进行对比，平均 **41.6×** 的漏洞发现加速。  
  - 成功捕获 **9 处未修补的真实漏洞**，其中 **3** 已获得开源社区草案补丁。

- **意义**  
  - 解决了传统 **branch distance** 只能提供粗粒度信息、人工约束难以普适的问题；为 **深度目标路径** 的自动化搜索提供了通用框架。

### 2. A2：面向 Android 应用的 Agentic 漏洞发现与验证

- **两阶段设计**  
  1. **Agentic Vulnerability Discovery**：融合 **语义理解（LLM）** 与传统静态/动态分析，为每个潜在漏洞生成 **高置信度候选**。  
  2. **Agentic Vulnerability Validation**：在 **UI 交互、组件通信、文件系统、密码运算** 四大攻击面上系统化验证，并自动生成 **Proof‑of‑Concept（PoC）**。

- **性能**  
  - 在 **Ghera 基准（60 条）** 上覆盖率 **78.3%**，远超 **APKHunt（30%）**。  
  - 产生 **82 条** 推测性漏洞，其中 **51 条** 已通过 PoC 完整验证。  
  - 在 **169 个真实 APK** 中发现 **104 条** 零日漏洞，**57 条** 已自验证。

- **创新点**  
  - 将 **agentic 思考链**（类似 LLM 的推理）直接嵌入传统安全工具，显著降低 **误报** 与 **手工 triage** 成本。

### 3. VeriLoRA：零知识证明驱动的 LoRA 微调

- **技术要点**  
  - 将 **LoRA（Low‑Rank Adaptation）** 与 **Zero‑Knowledge Proofs（ZKPs）** 结合，实现 **前向、反向、参数更新** 全流程可验证。  
  - 使用 **lookup arguments、sumcheck、polynomial commitments** 对 Transformer 中的线性与非线性运算提供 **arithmetical & non‑arithmetical** 证明。  
  - 基于 **GPU 加速**，在 **LLaMA‑13B** 规模模型上完成实验，展示 **可实践性**。

- **安全价值**  
  - 保障 **模型参数** 与 **训练数据** 在 **不可信环境** 中的 **完整性、正确性** 与 **隐私**，为 **敏感行业（金融、医疗）** 的 LLM 部署提供可信基础。

### 4. PROVSEEK：基于 LLM 的溯源取证与威胁检测框架

- **系统结构**  
  - **检索增强生成（RAG）** + **Chain‑of‑Thought（CoT）** 推理，以 **行为模型** 为过滤器，实现对 **系统 provenance**（系统行为日志）与 **威胁报告** 的统一查询。  
  - 多角色 **agent orchestration**：查询生成、证据抽取、结果合成。

- **评估**  
  - 在 **DARPA** 公共数据集上：**上下文精确度/召回率提升 34%**；**威胁检测精度/召回率分别提升 22%/29%**，超过传统 **PIDS** 与基线 agent。  
  - **可伸缩性**：数据库规模 50× 时，**token 用量** 1.42×、**延迟** 1.63×，证明适用于大规模环境。

### 5. LLM 供应链安全系列

| 论文 | 关注点 | 方法与实验 |
|------|--------|-----------|
| **VeriLoRA**（4） | 微调过程的可验证性 | ZKP 结合 LoRA，GPU 实验 |
| **依赖漏洞实证**（5） | LLM 项目中的第三方依赖安全 | 统计 52 个开源 LLM，发现 **75.8%** 含有 **已知漏洞**；漏洞平均披露 **56.2 个月**，远高于普通 Python 生态 |
| **RepoMark**（6） | 代码数据使用审计 | 生成语义等价变体、**ranking‑based hypothesis test**；在小型仓库上 **检测成功率 >90%**，FDR ≤ 5% |
| **Stealthy Data Poisoning**（14） | LLM 代码生成的隐蔽毒化 | 对 **CodeBERT / CodeT5+ / AST‑T5** 进行目标毒化；**光谱签名、激活聚类、静态分析** 均难以检测，出现大量 **误报/漏报** |
| **Model‑Stealing**（15） | 窃取攻击评估标准化 | 建立 **威胁模型 + 比较框架**，给出 **最佳实践**（攻击目标、数据采样、评估指标），提出 10+ 开放研究问题 |
| **Prompt Injection**（16） | AI 安全工具被逆向利用 | 类似 **XSS**，在恶意网页返回中嵌入指令，劫持 **CAI 框架** 与 **CLI**；提供 **多层防御** 方案 |
| **LLM‑Generated Phishing**（8） | LLM 生成钓鱼内容的全链路分析 | 设定 **9‑阶段攻击路径**，对 **生成‑规避‑检测** 进行系统化归类，指出 **防御技术静态**、**攻击技术动态** 的根本不匹配 |
| **AI‑Agent Cloaking**（18） | 网页伪装对 LLM 浏览代理的威胁 | 通过 **指纹识别** 将 AI 代理流量与普通用户区分，向代理返回 **隐藏恶意指令**；示意攻击链包括 **间接 Prompt Injection**、**数据泄露**、**误导信息** |
| **AegisShield**（20） | 生成式威胁建模工具 | 将 **STRIDE + MITRE ATT&CK** 与 **NVD / AlienVault OTX** 实时情报结合；在 **243 条真实威胁** 与 **8000+ AI 生成威胁** 中实现 **85.4%** 的 ATT&CK 对齐，显著降低建模复杂度 |

> **共同亮点**  
> - **自动化、agentic** 逻辑贯穿：从漏洞发现到供应链审计、从取证到威胁建模，均使用 **LLM‑驱动的推理/检索**。  
> - **可验证/审计** 成为共识：零知识证明、数据标记、形式化验证、统计假设检验等技术被用于 **提升信任度**。  
> - **攻击手段的“隐形化”** 越来越明显：零费用 deanonymization、无触发器毒化、Prompt/Website Cloaking，提示 **防御必须从静态检测转向行为、上下文与链路审计**。

### 6. 区块链与去中心化安全

- **Zero‑Fee RPC Deanonymization**（7）  
  - 基于 **时间戳关联**：攻击者在网络边界捕获用户查询 **transaction status** 的 TCP 包，与公开账本上对应的 **transaction confirmation time** 对齐。  
  - 在 **Ethereum、Bitcoin、Solana** 上实验，**成功率 >95%**，且 **无任何链上费用**，突显 RPC 服务的 **隐私泄漏** 风险。  

- **Consortium‑Blockchain IoT Onboarding**（9）  
  - 将 **网络层** onboarding 与 **应用层** 的区块链智能合约结合，实现 **设备注册、密钥撤销、访问控制、风险预警**。  
  - 使用 **Tamarin Prover** 在 **Dolev‑Yao** 模型下形式化验证 **认证、令牌完整性、密钥保密**；原型实验 **验证时间 0.34 s**，满足资源受限设备的 **高吞吐/低延迟** 要求。

### 7. 加密理论及通用流量分类

- **Low‑Conductance Permutations**（12）  
  - 首次给出 **低导通置换**（low‑conductance permutations）的显式实例，并证明它们等价于 **Multi‑Source‑Somewhere‑Condensers**（信息论的 **somewhere condenser** 变体），为密码学中 **混淆‑扩散网络** 提供新的构造视角。

- **Generalized Encrypted Traffic Classification**（10）  
  - 直接在 **原始 PCAP** 上，利用 **inter‑flow signals**（跨流时间相关性、包量分布）构建特征表示。  
  - 在多数据集、多任务（应用识别、流量类型、协议分类）上均取得 **最高 99%** 的准确率，显著优于现有 **深度流量分类器**，展示 **跨任务、跨数据集** 的强鲁棒性。

### 8. 法规、合规与安全评估框架

- **EU Core Cyber Security Legislation**（3）  
  - 对 EU 五部核心网络安全法案的 **风险语义** 进行定性分析，构建 **风险词汇表** 与 **概念映射**。  
  - 发现 **技术/资产层面** 的风险框架占主导，唯有一部法案呈 **威胁‑中心** 视角；但 **可接受风险、非概率风险、残余风险** 等概念缺失，导致 **合规负担** 增大。

- **CISAF**（19）  
  - 面向学术/研究设施的 **任务驱动安全姿态评估** 框架：从 **不可接受损失 → 资产危害 → 攻击路径 → 防御机制** 四层结构化分析。  
  - 提供 **自上而下的优先级排序**，帮助管理员在资源受限的环境下制定 **针对性缓解措施**。

- **AegisShield**（20）  
  - 基于 **Generative AI**（可能是 GPT‑类或专用微调
