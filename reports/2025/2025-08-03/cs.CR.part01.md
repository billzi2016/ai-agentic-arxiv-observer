# 2025-08-03 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑03 cs.CR（密码学与安全）日度研究动态报告  

> 本报告基于当日 arXiv 上 17 篇论文的标题与摘要，严格遵循原文信息，仅在必要时对技术细节进行解释说明，未做任何推断或补充。报告分主题展开，旨在帮助专业人士快速把握前沿进展，也为非专业读者提供可读的科普说明。

---

## Ⅰ 热点方向概览

| 主题 | 代表论文 | 关注要点 |
|------|----------|----------|
| **供应链与二进制等价性** | DALEQ – Explainable Equivalence for Java Bytecode | 用 “datalog” 证明二进制等价，降低人工审计成本 |
| **IoT 安全 & 机器学习检测** | Leveraging Machine Learning for Botnet Attack Detection…; Analyzing The Mirai IoT Botnet… | 对大规模 IoT 网络进行 botnet 检测与变种攻击分析 |
| **后门攻击/防御（文本、模型）** | BeDKD; Practical, Generalizable and Robust Backdoor Attacks…; DUP | 新的防御‑知识蒸馏、方向映射；跨模型的后门攻击框架 |
| **大语言模型（LLM）隐私与安全** | Semantic Encryption; LLM‑Assisted Model‑Based Fuzzing; “Energon”… | 输入语义加密、利用 LLM 自动生成协议 fuzz 测试、GPU 侧信道泄露 |
| **模型合并与知识产权** | RouteMark | 为 MoE（Mixture‑of‑Experts）模型的专家路由生成指纹，以实现 IP 归属 |
| **后量子密码性能** | Performance and Storage Analysis of CRYSTALS Kyber | 在普通 CPU 加速特性下评估 Kyber 的实际可用性 |
| **匿名通信协议** | A Provably Secure Network Protocol for Private Communication… | 去中心化匿名路由，提供形式化的不可追踪性证明 |
| **代码/游戏盗版检测** | JSidentify‑V2 | 通过运行时内存指纹捕获深度混淆代码的相似性 |
| **AI 检测规避** | Complete Evasion, Zero Modification: PDF Attacks on AI Text Detection | 利用 PDF 排版差异对抗 AI 文本检测器 |
| **Zero‑Trust 访问控制** | Hard‑Earned Lessons in Access Control at Scale… | 逆向代理 + mTLS 的企业级 Zero‑Trust 实践 |
| **汽车领域隐私计算** | A Survey on Privacy‑Preserving Computing in the Automotive Domain | MPC 与同态加密在车联网中的应用综述 |
| **学术出版伦理** | A Decentralized Framework for Ethical Authorship Validation… | 用 SSI + 区块链实现作者身份、贡献与冲突‑of‑interest 的可验证记录 |

> **总体趋势**：  
> 1. **可解释/可验证安全** 成为主流，从二进制等价证明到匿名路由的数学安全证明，安全工具正向“可审计”迁移。  
> 2. **跨模态后门攻防**（文本 → 图像 → 语言模型）呈现“实用‑通用‑鲁棒”三位一体的研究思路。  
> 3. **硬件侧信道（GPU）与云端模型交互的隐私** 逐渐受到关注，侧信道攻击与语义加密相互映衬。  
> 4. **后量子算法的工程落地** 仍以兼容现有硬件（AES‑NI、ASIMD）为目标，强调“性能‑安全‑成本”三元平衡。  
> 5. **治理层面的安全**（Zero‑Trust、区块链 SSI）正从理论走向企业实践和学术制度设计。

---

## Ⅱ 主题深度剖析

### 1. 软件供应链安全与二进制等价性  
**代表工作**：*DALEQ – Explainable Equivalence for Java Bytecode*  

- **核心贡献**  
  - 将 Java 字节码反汇编后保存为 **关系型数据库**，并用 **datalog 规则** 对数据库进行归一化。  
  - 通过数据库之间的归一化过程生成 **可读的等价证明**（datalog proof），解决传统工具缺乏可追溯性的痛点。  
- **技术亮点**  
  - **归一化策略**：通过一套可定制的 datalog 规则消除因编译器、链接器、平台差异导致的无意义差别。  
  - **等价判定**：在 2,714 对 JAR 包（总计 265,690 类对）中，DALEQ 能识别更多“功能等价”但 **非位相等** 的二进制。  
- **实验与评估**  
  - 与两款现有字节码转换工具对比：DALEQ 在等价识别数目上领先，且**手动审计工作量显著下降**（无需大量人工比对）。  
- **意义**  
  - 为大型组织（如 Oracle、Google）在**安全重建**的开源二进制对比中提供了自动化、可解释的审计手段，降低供应链攻击的潜在风险。

---

### 2. 物联网（IoT）安全与机器学习检测  
**代表工作**：  
- *Leveraging Machine Learning for Botnet Attack Detection in Edge‑Computing Assisted IoT Networks*  
- *Analyzing The Mirai IoT Botnet and Its Recent Variants*  

#### 2.1 Botnet 检测（机器学习）  
- **任务场景**：在 Edge Computing 环境下，大量 IoT 设备产生海量流量，单点被攻破可能导致全网被劫持。  
- **方法**：对公开的 IoT 流量数据集进行 **Random Forest、XGBoost、LightGBM** 三种 **集成学习** 算法的对比实验。  
- **关键发现**：  
  - 三种模型均可在资源受限的边缘/IoT 设备上部署，说明 **轻量级模型** 已具备实际可行性。  
  - 实验结果显示 **高准确率**（摘要未给出具体数字）并证实 ML 在**动态、复杂的 botnet** 场景下的有效性。  
- **趋势解读**：随着边缘算力提升，**模型压缩** 与 **边缘推理** 将成为 IoT 安全的标配。

#### 2.2 Mirai 及其变种分析  
- **工作内容**：系统梳理了 Mirai 原始源代码及衍生的 **Satori、Mukashi、Moobot、Sonic** 四大变种。  
- **攻击面**：覆盖 **2014‑2021** 之间披露的 15+ 漏洞，涵盖“输入验证缺失、命令注入、凭证保护不足、越界写”等。  
- **影响评估**：  
  - Satori 在发布首 12 小时内感染 **25 万+** 设备，峰值 **≈70 万**。  
  - Mukashi 使 **1 亿+** Zyxel NAS 设备暴露。  
- **防御思路**：提供了 **漏洞分布图谱** 与 **针对性补丁/监控** 的建议，帮助安全团队聚焦高危 CVE。  

**综合意义**：在 **机器学习检测** 与 **变种行为分析** 双轨并进的格局下，未来安全治理将更强调 **实时流量特征学习** 与 **快速漏洞情报更新** 的闭环。

---

### 3. 后门攻击与防御（跨模态）  
**代表工作**：  
- *BeDKD: Backdoor Defense Based on Directional Mapping Module and Adversarial Knowledge Distillation*  
- *Practical, Generalizable and Robust Backdoor Attacks on Text‑to‑Image Diffusion Models*  
- *DUP: Detection‑guided Unlearning for Backdoor Purification in Language Models*  

#### 3.1 防御技术：BeDKD  
- **思路**：利用 **方向映射 (Directional Mapping) 模块** 将**中毒样本**与 **干净样本** 区分；随后通过 **对抗性知识蒸馏 (Adversarial Knowledge Distillation, AKD)** 在 **trust / punish** 两个蒸馏循环中强化干净映射、抑制后门映射。  
- **数据需求**：只需 **少量干净 + 少量中毒** 样本即可进行防御。  
- **实验结果**：在三个公开数据集上，ASR 降低 **98 %**，且 **分类准确率 (CACC)** 下降幅度不显著，领先现有最先进防御。  

#### 3.2 攻击技术：文本‑图像 Diffusion Model 后门  
- **挑战**：此前攻击依赖 **不自然的 adversarial prompts** 与 **大规模中毒数据**，难以迁移。  
- **创新点**：  
  1. **实用性**：仅需 **10 条精心构造的后门样本**，即可在任意文本‑图像扩散模型上实现攻击。  
  2. **通用性**：攻击不需针对特定模型进行改造，可跨 **Stable Diffusion、DALL·E‑2** 等多种 T2I DM。  
  3. **鲁棒性**：即使面对最新的后门检测/缓解技术及 **自适应防御**，仍保持 **>90 %** 的攻击成功率，且对正常生成质量几乎无影响。  
- **评估**：通过 **人类评估** 与 **客观指标** 双重验证攻击效能。  

#### 3.3 检测‑净化一体化：DUP  
- **检测层**：结合 **类无关距离 (class‑agnostic distance)** 与 **层间转移特征**，加权后得到 **细粒度的异常样本标记**。  
- **净化层**：使用 **参数高效的无学习 (unlearning) 机制**，通过 **知识蒸馏** 让学生模型在 **中毒样本** 上输出与教师模型 **高度不一致**，实现“忘记”后门。  
- **优势**：不需要 **完整再训练**、不依赖 **外部干净模型**，在多种后门攻击与语言模型结构上表现出色。  

**趋势解读**：后门攻防正在从 **模型内部改造** 向 **数据层/知识蒸馏层** 双向渗透，**小样本防御** 与 **跨模型攻击** 成为热点。未来防御体系可能会融合 **异常检测 + 无学习** 的闭环机制。

---

### 4. 大语言模型（LLM）交互的隐私与安全  
**代表工作**：  
- *Semantic Encryption: Secure and Effective Interaction with Cloud‑based Large Language Models via Semantic Transformation*  
- *LLM‑Assisted Model‑Based Fuzzing of Protocol Implementations*  
- *“Energon”: Unveiling Transformers from GPU Power and Thermal Side‑Channels*  

#### 4.1 语义加密 (Semantic Encryption, SE)  
- **问题**：传统加密只保护“字面”敏感信息，忽略 **输入的逻辑结构**，导致云端 LLM 的有效性下降。  
- **方案**：在本地部署轻量模型进行 **语义编码**，把原始输入转换为 **结构相同、敏感信息被混淆** 的文本；云端 LLM 按照该“伪语义”进行推理，随后本地 **语义解码** 将响应恢复至原始语义。  
- **实验**：在多个数据集上，SE 在 **隐私保护** 与 **任务性能** 上均显著优于最新的 InferDPT。  
- **意义**：提供了 **即插即用** 的隐私层，兼顾 **数据安全** 与 **模型效能**，为企业 SaaS LLM 场景奠定基础。  

#### 4.2 LLM 辅助协议模糊测试  
- **流程**：  
  1. **状态集合** 由研究者手动定义（所有可能的协议状态）。  
  2. LLM 负责 **从全状态中抽取子集**，并生成 **基于状态的代码**（序列生成器）。  
  3. 该生成器产生 **协议输入序列**，喂给目标协议实现进行 fuzz 测试。  
- **成果**：在 **三款主流网络协议实现** 中发现 **12 处未公开的漏洞**，已向对应厂商上报。  
- **价值**：显著降低了 **手工建模** 的门槛，展示了 **LLM 在安全自动化** 中的实用性。  

#### 4.3 GPU 侧信道 (Energon)  
- **攻击向**：在共享 GPU 环境下，仅凭 **用户权限** 监测 **功耗、温度** 变化，即可推断出 **Transformer 结构细节**（层数、注意力头数、隐藏维度等）。  
- **精度**：模型家族识别 **>89 %**，超参数分类 **100 %**（单进程与噪声多进程均有效）。  
- **后续攻击**：利用泄露的结构信息，发动 **黑盒迁移对抗攻击**，成功率 **>93 %**。  
- **启示**：即使模型本身加密，**硬件侧信道** 仍能泄露关键信息，提示云服务提供商需要在 **功耗/热噪声** 上加入 **防泄漏扰动**。  

**整体趋势**：从 **数据层面（语义加密）** → **测试层面（LLM‑fuzz）** → **硬件层面（GPU 侧信道）**，LLM 与硬件、网络协议的安全交叉点日益增多，安全防护必须覆盖 **全栈**。

---

### 5. 模型合并与知识产权保护  
**代表工作**：*RouteMark: A Fingerprint for Intellectual Property Attribution in Routing‑based Model Merging*  

- **背景**：MoE（Mixture‑of‑Experts）模型通过 **任务专属专家** 合并成 **稀疏统一模型**，提升多任务学习效率，却产生 **专家 IP 归属难** 的问题。  
- **核心思路**：利用 **专家路由行为** 生成两类指纹  
  1. **Routing Score Fingerprint (RSF)**：量化每个专家的 **激活强度**。  
  2. **Routing Preference Fingerprint (RPF)**：统计 **倾向激活的输入分布**。  
- **属性**：指纹 **可复制、任务可区分、轻量**。  
- **匹配机制**：基于 **相似度** 判断待检测模型与参考模型的专家是否相同。  
- **实验**：在多任务数据集与 **CLIP‑based MoE** 架构上，能够在 **结构篡改（增删专家）**
