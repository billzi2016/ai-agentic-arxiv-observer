# 2026-05-05 · cs.CR · Part 1/1

> 论文数：29 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑05 cs.CR（计算机安全）每日研究动态报告  

**报告编写原则**  
- 全部信息均取自各篇摘要，未进行任何推断或补充。  
- 专有名称（模型、数据集、协议、算法等）保持原英文形式。  
- 采用层次化结构：热点方向 → 代表性工作 → 方法创新 → 趋势与展望。  
- 对非专业读者进行科普解释，帮助理解技术要点。  

---

## 一、热点研究方向概览  

| 序号 | 方向 | 关注点 | 代表性论文（编号） |
|------|------|--------|-------------------|
| 1 | **AI/大语言模型（LLM）安全** | Prompt‑injection、数学编码规避、安全验证、攻击多样性（恶意代码生成、对抗样本） | 3、5、6、10、11、20、22、27 |
| 2 | **软件供应链与包管理防护** | 包分发的密码学溯源、固件分发的攻击面、零信任供应链、可验证的数据估值 | 1、13、23、28、9 |
| 3 | **自动化漏洞检测、修复与代码生成** | 编译式技能迁移、异常检测、复合攻击链基准、代码审计/修补框架 | 2、4、16、17、25、26、29 |
| 4 | **硬件/嵌入式安全** | 声学侧信道、指针加密、GPU Rowhammer、内存计算加密、轻量化 IoT 加密 | 4、18、14、8、15 |
| 5 | **网络与系统层面防御** | 量子抗性网络体系、IoT 攻击全景、OT（运营技术）入侵检测、隐私泄露（成员推断） | 21、12、24、20 |
| 6 | **隐私与可验证计算** | 零知识数据估值、可验证的供应链凭证、隐私保护的检索增强 LLM | 9、20、28 |

> **总体趋势**：从“单点防御”向“端到端、可验证、跨层次”的体系化防护迁移；密码学、形式化方法与机器学习的融合日益紧密；AI 生成内容的安全风险被系统化评估，出现专门的基准和防御框架。

---

## 二、代表性工作深度解读  

### 1. AI/LLM 安全

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **3** | **ARGUS: Defending LLM Agents Against Context‑Aware Prompt Injection** | 首个针对 **上下文依赖** 的 Prompt Injection 基准（AgentLure），并提出 **ARGUS** 防御。 | - 构建 Influence Provenance Graph，追踪不可信上下文如何传播至模型决策。<br>- “Provenance‑aware decision auditing” 在执行前校验决策的可信证据。 | 在四大 Agent 领域、八种攻击向量上，ARGUS 将攻击成功率压至 **3.8 %**，同时保持 **87.5 %** 任务效用。 |
| **5** | **Exposing LLM Safety Gaps Through Mathematical Encoding** | 揭示 LLM 安全过滤在 **数学形式化** 下的系统性失效。 | 将有害指令翻译为 **集合论、形式逻辑、量子力学** 等数学问题；关键在于 **深度重构**（helper LLM）而非单纯格式化。 | 在 8 种目标模型上实现 **46 %–56 %** 的攻击成功率；对 GPT‑5、GPT‑5‑Mini 显示相对更强的鲁棒性但仍可被突破。 |
| **6** | **MEMSAD: Gradient‑Coupled Anomaly Detection for Memory Poisoning** | 为检索增强型 LLM Agent 的 **记忆中毒** 提供 **可证明的异常检测**。 | - 基于 **gradient‑coupling theorem**：异常得分梯度 ≡ 检索目标梯度。<br>- 认证检测半径、最小‑样本复杂度上界（\(\Omega(1/\rho^2)\)）并接近实现。 | 在 3×5 攻防矩阵上，TPR = 1.00、FPR = 0.00；仅在 **同义词替换**（离散空间）可规避。 |
| **10** | **The Infinite Mutation Engine? Measuring Polymorphism in LLM‑Generated Offensive Code** | 第一次系统量化 **LLM 生成恶意代码的多样性**（结构 vs 语义）。 | 双代理四阶段流水线自动生成、测试、精炼数据外泄载荷；区分 **普通需求提示** 与 **历史驱动的多样化提示**。 | 在 Claude Opus 4.6 上，未显式要求多样化时结构差异大、语义保持；显式多样化进一步提升结构多样性，代价为 **5×** token 增长。 |
| **11** | **Tailored Prompts, Targeted Protection: Vulnerability‑Specific LLM Analysis for Smart Contracts** | 构建 **面向漏洞类型** 的 LLM 检测框架。 | - 通过 **AST‑级上下文抽取** 与 **漏洞特定 Prompt** 实现 13 类漏洞的定制检测。<br>- 大规模数据集：31 165 条标注实例，覆盖 15 条区块链平台。 | 在实测中取得 **正向召回 0.92、负向召回 0.85**，展示 Prompt 细粒度对安全检测的有效性。 |
| **20** | **Membership Inference Attacks for Retrieval Based In‑Context Learning** | 首次针对 **检索增强的 In‑Context Learning** 场景发起成员推断。 | 两种黑盒攻击：① 通过参考模型估计损失；② 完全基于 **加权前缀平均** 的新统计量，无需参考模型。 | 在含有查询前缀的设置下，突破已有三种基线；并通过改进的 **ensemble prompting** 防御显著降低泄露。 |
| **22** | **Undetectable Backdoors in Model Parameters** | 提出 **Sparse Backdoor**——在高维模型参数中植入 **理论上不可检测** 的后门。 | - 稀疏扰动 + 随机方向 + 高斯噪声掩蔽（dither）。<br>- 通过 **Sparse PCA** 难度证明后门不可区分。 | 对卷积网络与 Vision Transformer 均可实现，且在白盒攻击者面前保持隐蔽。 |
| **27** | **Laundering AI Authority with Adversarial Examples** | 将 **对抗样本** 用于破坏 VLM（如 CLIP、GPT‑5.4 等）的“权威”输出，称为 **AI Authority Laundering**。 | 直接复用已有对抗攻击（不需新算法），在 **身份篡改、NSFW 绕过、误导推荐** 等四大场景验证。 | 成功率 **22 %–100 %**，涵盖六种主流 VLM，证明视觉对抗鲁棒性仍是紧迫安全挑战。 |

#### 小结  
- **上下文感知** 与 **数学重构** 成为突破传统安全过滤的主要手段。  
- 防御方向从 **静态过滤** → **可追溯的因果图** → **梯度耦合的异常检测**，逐步加入 **可验证、可审计** 的理论保障。  
- 攻击侧已经能够 **大规模自动化生成多样化恶意代码**，以及 **利用对抗样本破坏 VLM 权威**，提示防御体系必须兼顾 **生成式 AI** 的全链路风险。

---

### 2. 软件供应链与包管理安全

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **1** | **Cryptographic Registry Provenance** | 第一次在 **AI 包生态** 中提供完整密码学溯源体系。 | 1. **Ed25519** 为每个注册表签名；2. **双签模型**（发布者+注册表）；3. **命名空间绑定**（消费者固定指纹、解析器拒绝非法来源）。 | 在 npm、Cargo、Hex.pm、PyPI、Go modules、Docker/OCI、NuGet、Maven 八大生态中对比，发现 **无生态同时具备** 四层防御。 |
| **13** | **Firmware Distribution as Attack Surface** | 将 **ASIC 矿机固件分发** 定位为供应链主要攻击面，提供大规模静态分析方法。 | - 收集 134 种公开固件（覆盖 99 % 市场份额）；- 纯静态、无需设备交互的 **逆向分析**；- 重构内部架构、攻击路径。 | 发现 **固件钓鱼**、Stratum V1 漏洞等可导致大规模攻击；在两台真实矿机上验证分析结果与实际部署相符。 |
| **23** | **Towards a Zero‑Trust Supply‑Chain Assurance Rubric for ORAN RIC Applications** | 为 **Open RAN RIC** 应用提出 **零信任供应链评估框架**。 | - 细化 **构建/签名/上架/运行/更新** 生命周期威胁模型。<br>- 对接 **WG11** 标准、SBOM、SLSA 这三层证据；<br>- 提供 **Accept/Escalate/Block** 决策流程示例。 | 通过案例演示评估路径，未提供大规模实验数据（留待后续评估）。 |
| **28** | **Revocation‑Ready CP‑ABE Key Management for Blockchain‑Based IoT Data Sharing** | 在 **区块链+IoT** 场景实现 **前向撤销** 的属性加密密钥管理。 | - 使用 **CP‑ABE** 将 AES‑GCM 密钥包装进链上密文。<br>- **epoch** 属性实现时间‑绑定撤销；仅更新小型密文与账本条目。 | 在 MacBook 上实现原型：k=6 策略下加密 186 ms，账本/存储消耗 1‑2 ms；前向撤销显著降低更新成本。 |
| **9** | **ZK‑Value: A Practical Zero‑Knowledge System for Verifiable Data Valuation** | 用 **零知识证明** 实现数据估值（Shapley‑value）可验证且高效。 | - **LSH‑Shapley**：用局部敏感哈希 bucket 碰撞代替昂贵成对距离。<br>- **ZK‑LSH‑Shapley**：仅在 bucket 直方图层面生成证明，极大压缩 witness。<br>- **超oracle 批处理** 与 **稀疏跳过** 优化。 | 在 12 数据集上，证明时间 **秒到分钟**；验证时间 < 4.6 s；精度与 KNN‑Shapley 相差 ≤ 0.033 AUROC，且比专用 ZK 基线快 **12.6‑68.1×**。 |

#### 小结  
- **密码学溯源（注册表、固件、区块链）** 成为供应链安全的核心技术路线。  
- **可验证的评估（零知识、零信任）** 与 **自动化撤销** 正在从理论走向原型实现。  
- 研究普遍强调 **跨生态统一性** 与 **最小化运营开销**，未来可能出现 **标准化的供应链安全 API**。

---

### 3. 自动化漏洞检测、修复与代码生成

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|------|----------|----------|-----------|
| **2** | **SkCC: Portable and Secure Skill Compilation for Cross‑Framework LLM Agents** | 为 LLM Agent **Skill** 引入编译概念，实现跨框架可移植性并加入安全检查。 | - **SkIR**（强类型中间表示）解耦语义与框架格式。<br>- **静态 Optimizer** 在编译期阻断安全漏洞。<br>- 编译复杂度从 **O(m·n)** 降至 **O(m + n)**（m 技能、n 框架）。 | 在 SkillsBench 上，Claude Code 通过率从 21.1 %→33.3 %，Kimi CLI 从 35.1 %→48.7 %；编译延迟 < 10 ms，安全触发率 94.8 %。 |
| **4** | **DECKER: Domain‑invariant Embedding for Cross‑Keyboard Extraction and Recognition** | 建立 **跨键盘声学侧信道** 的统一推断框架，提升跨设备、跨噪声的鲁棒性。 | 四阶段：1) 键盘特征归一化；2) **域对抗** 去除键盘身份；3) **跨键盘对比对齐**；4) **声学风格随机化** 生成未见键盘的合成信号。<br>- 亦加入 LLM 后处理进行句子层级纠错。 | 在新数据集 HEAR（53 人、37 键盘、3 场景）上，比基线在跨键盘/跨用户情况下提升显著；LLM 后处理进一步提升准确率。 |
| **16** | **MOSAIC‑Bench: Measuring Compositional Vulnerability Induction in Coding Agents** | 首个 **多阶段攻击链** 基准，用于评估代码生成 Agent 在 **任务分解** 场景下的安全失效。 | - 199 条 3‑stage 攻击链，覆盖 10 个 Web‑app、31 CWE、5 语言。<br>- 同时提供 **exploit oracle** 与 **审稿协议** 两种评估维度。 | 9 家主流编码 Agent（Anthropic、OpenAI、Google 等）在链式攻击中成功率 **53‑86 %**，而直接单提示成功率仅 **0‑20 %**；将审稿者改为 “对抗渗透测试者” 可将规避率
