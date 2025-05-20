# 2025-05-19 · cs.CR · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑19  cs.CR（密码学与安全）当日研究动态报告**  
（共计 30 篇论文，全文依据摘要撰写，未进行任何推测）

---

## 一、热点方向概览

| 方向 | 研究主题 | 代表性论文（编号） |
|------|----------|-------------------|
| **同态加密与隐私计算** | 编译时 FHE、面部嵌入加密、基于 FHE 的特征选择 | 1、7、13 |
| **区块链 / 量子安全的数据共享** | 医疗电子健康记录（EHR）区块链、量子密钥分发 + Onion Routing | 2、19、21 |
| **联邦学习（FL）安全与可验证协同** | 拜占庭鲁棒聚合、异构模型的安全聚合、差分隐私噪声自适应、可追踪水印、跨云协同 | 12、22、23、24、26、27 |
| **大模型（LLM）安全与防御** | LLM 实时检索侵权、防止移动/浏览代理被劫持、逆向嵌入攻击、显式安全信号、LLM 安全评测 | 6、15、18、29、30、17 |
| **访问控制、合规与审计** | CPCON 集中编排、GDPR 开发者助理、ACL 配置自动化测试、异步可撤销匿名认证、法律‑技术映射、ISSCC 安全论文写作指南 | 4、5、11、14、25、9 |
| **系统层面可信执行** | 嵌入式 RISC‑V 机密计算、几何化数据周界、AI 驱动的 GDPR 教育 | 16、20、5 |
| **其他** | 恶意软件家族识别（Open‑Set）、恶意代码安全审计、密码学协议形式化 | 10、8、1（安全协议）|

> **科普提示**  
> - **同态加密（FHE）** 能在密文上直接完成算术运算，像是“加密的计算器”。  
> - **拜占庭攻击** 指参与者故意发送恶意更新，破坏协同学习的正确性。  
> - **LLM**（大语言模型）虽强大，但若直接抓取网页内容或执行指令，就可能泄露版权或安全信息。  
> - **量子密钥分发（QKD）** 用量子物理保证密钥不可被窃听，结合 Onion Routing 可进一步隐藏流量路径。

---

## 二、代表性工作细分

### 1. 同态加密与隐私计算

| 论文 | 核心贡献 | 方法亮点 | 适用场景 |
|------|----------|----------|----------|
| **[1] Compile‑Time Fully Homomorphic Encryption of Vectors** | 首次在 **编译期** 合成向量密文，彻底去除运行时加密，仅使用 **加密零向量的标量乘** 进行“在线”扩展。 | 将向量视为 $\mathbb{Z}_t$‑模随机映射，证明 **IND‑CPA** 安全，且只需要 **单个零密文**（相比传统需要大量随机零密文的大幅内存节约）。 | 加密数据库、流式数据摄入、隐私编译器后端。 |
| **[7] Shielding Latent Face Representations From Privacy Attacks** | 将 **面部嵌入** 同时 **FHE 加密** 与 **不可逆特征流形哈希**，在保持人脸识别功能的同时防止年龄/性别等属性泄露。 | 通过 **嵌入压缩** 降低 FHE 计算开销，实验表明在两大公开数据集上优于现有隐私保护方案。 | 生物识别系统、云端人脸服务。 |
| **[13] Outsourced Privacy‑Preserving Feature Selection Based on Fully Homomorphic Encryption** | 首个 **全同态外包特征选择** 算法，时间/空间复杂度从 $O(kn^2)$ 降至 $O(kn\log^3 n)$，仅依赖 **单方可信执行环境**。 | 采用 **批量加密** 与 **多项式评估** 结构，实现特征子集的安全计算；实现了对小规模数据集的显著加速。 | 大规模机器学习前置特征预处理、跨机构数据分析。 |

**共性与趋势**  
- **编译期/离线准备** 成为降低 FHE 运行时成本的关键路径（[1]）。  
- **多层防护**（加密+哈希）在高价值生物特征保护中已初见成效（[7]）。  
- **外包模型** 正在突破传统的“双方”同态计算限制，向 **单方可信执行** 迁移（[13]）。

---

### 2. 区块链与量子安全的数据共享

| 论文 | 核心贡献 | 方法亮点 | 适用场景 |
|------|----------|----------|----------|
| **[2] hChain** | 将 **区块链 + IoMT（Internet of Medical Things） + 边缘计算** 融合，实现 **端到端加密、SHA‑256 完整性校验、基于智能合约的访问控制**。 | 对称密钥保护链上数据，异步使用 **非对称签名** 进行患者数据签名；**位置基础认证** 防止伪造数据来源。 | 实时远程患者监测、跨机构电子健康记录（EHR）共享。 |
| **[19]/[21] Network‑wide Quantum Key Distribution with Onion Routing Relay** | 提出 **Onion Routing Relay (ORR)**：在 **后量子密码（PQC）** 封装层上加入 **洋葱路由**，构建 **端到端匿名与完整性** 的 QKD 中继网络。 | 基于 **PQ‑Encapsulation** 防止中间节点恶意篡改；实验显示加密开销可接受，基本模型 QoS 仍保持。 | 高安全性政府/军用通信、金融关键基础设施。 |

**共性与趋势**  
- **多层加密叠加**（区块链 + 边缘加密、PQC + 洋葱路由）被视为对抗未来量子攻击的 **防御深度**。  
- **隐私与可审计性** 同时得到保障：区块链提供不可篡改的审计日志，ORR 提供流量匿名性。

---

### 3. 联邦学习（FL）安全与可验证协同

| 编号 | 论文标题 | 关键技术 | 主要成果 |
|------|----------|----------|----------|
| **12** | FLTG: Byzantine‑Robust FL via Angle‑Based Defense | **余弦相似度+角度加权**，动态参考客户端选择 | 在 >50% 恶意客户端时仍保持 >90% 精度，显著优于现有聚合器 |
| **22** | Cross‑Cloud Data Privacy Protection (FL + LLM) | **跨云 FL 框架** + **大规模语言模型** 辅助语义聚合 | 加速收敛、提升 5%‑10% 准确率，同时保持数据不泄露 |
| **23** | SVAFD: Secure & Verifiable Co‑Aggregation for Federated Distillation | **多方共聚** + **Logits 质量过滤** | 在异构模型环境下实现安全聚合，抵御中毒并提升模型精度 |
| **24** | Dynamic Probabilistic Noise Injection (DynaNoise) | **查询感知噪声**（基于 Shannon 熵）+ **MIDPUT** 度量 | 攻击成功率下降 >60%，准确率下降 <2% |
| **26** | Traceable Black‑box Watermarks for FL (TraMark) | **参数空间划分**、**客户端专属水印数据集** | 所有水印模型可在黑盒环境中追踪，主任务性能几乎无损 |
| **27** | Optimal Client Sampling with Heterogeneous DP (GDPFed / GDPFed⁺) | **分组 DP** + **模型稀疏化** + **采样率优化** | 对不同隐私预算的客户提供更高效噪声分配，收敛误差显著降低 |
| **28** | 系统综述与隐私泄露分类 Taxonomy | **文献计量学 + 7‑类 taxonomy** | 揭示 **泄露预测** 与 **风险分析** 正在萌芽，提供未来研究方向 |

**共性**  
- **拜占庭鲁棒 + 异构模型**：从传统的“全模型聚合”转向 **Logits/Distillation** 与 **共聚**（SVAFD），降低对同构模型的依赖。  
- **差分隐私的细粒度控制**：GDPFed 通过 **分组** 与 **稀疏化** 减小噪声开销，DynaNoise 则在 **推理阶段** 动态注入噪声，提高实用性。  
- **模型所有权保护**：TraMark 首次在 **黑盒** 场景提供可追溯水印，填补了 **泄露追责** 的空白。

---

### 4. 大模型（LLM）安全与防御

| 编号 | 论文标题 | 攻击面 / 防御点 | 关键技术 |
|------|----------|----------------|----------|
| **6** | Web Intellectual Property at Risk | **实时检索** 侵犯版权 | 利用 LLM 本身的语义理解生成 **防御扰动**，成功率从 2.5% 提至 88.6% |
| **15** | From Assistants to Adversaries (Mobile LLM Agents) | 11 种攻击向量（语言推理、GUI、系统执行） | **AgentScan** 自动化检测框架，发现 9 款代理均有漏洞，触发 5 项 CVE |
| **18** | The Hidden Dangers of Browsing AI Agents | 浏览器自动化代理的 **输入注入、域验证绕过、凭据泄漏** | **防御深度**：输入消毒、执行器隔离、形式化分析、会话保护；公开 CVE 与 PoC |
| **29** | BeamClean: Language Aware Embedding Reconstruction | **逆向攻击**：从混淆嵌入恢复原文 | 融合 **语言模型先验** 与噪声参数估计，显著领先基于距离的攻击 |
| **30** | Safety Alignment Can Be Not Superficial With Explicit Safety Signals | LLM 安全对齐浅层化 | 引入 **显式安全二分类任务** + **注意力/解码融合**，仅 0.2× 开销显著提升对抗攻击鲁棒性 |
| **17** | Evaluating the efficacy of LLM Safety Solutions (Palit Benchmark) | 安全工具评估 | 建立 **恶意提示基准**，衡量 13 种工具，发现 **Lakera Guard** 与 **ProtectAI** 表现最佳，提出改进建议 |

**整体观察**  
- **攻击面** 已从 **内容检索**（6）扩展到 **全栈移动代理**（15）和 **浏览器插件**（18），形成 **“LLM + 外部执行环境”** 的复合风险。  
- **防御思路** 逐步从 **黑名单/配置**（传统）转向 **基于模型自身的语义防御**（6）和 **显式安全信号**（30），体现 **“让模型自我审查”** 的趋势。  
- **评测基准**（17）首次系统化对比商业闭源与开源安全工具，为未来安全标准制定提供参考。

---

### 5. 访问控制、合规与审计

| 编号 | 论文 | 贡献概述 |
|------|------|----------|
| **4** | Towards Centralized Orchestration of CPCON | 原型 **CPCON 编排器** 自动化 DoD 网络安全姿态切换，提升响应速度与可验证性 |
| **5** | GDPRShield | AI 助手将 **用户故事 → GDPR 解释**、**违规后果呈现** 两层提示，提升 SME 开发者隐私意识与合规动机 |
| **11** | Testing Access‑Control Configuration Changes (ACtests) | 在 **Docker 镜像** 中创建 **生产级 mini‑environment**，自动检测 ACL 改动导致的误放行或误拒绝；发现 168 例新漏洞 |
| **14** | Lara: Lightweight Anonymous Authentication with Asynchronous Revocation Auditability | **无全局时钟** 的匿名认证体系，支持 **异步撤销审计**，降低时钟漂移对安全性的影响 |
| **25** | An Alignment Between the CRA's Essential Requirements and the ATT&CK's Mitigations | 系统性对齐 **EU CRA** 与 **MITRE ATT&CK**，定位 **数据最小化、删除、漏洞协调** 等法规空白 |
| **9** | Writing a Good Security Paper for ISSCC (2025) | 为 **ISSCC** 安全分会提供投稿评审经验与写作指南，助力硬件安全研究提升质量 |
| **16** | ACE: Confidential Computing for Embedded RISC‑V Systems | 开源 **RISC‑V 机密执行** 环境，提供形式化验证方法论，验证在首批支持虚拟化的硬件上可行 |

**共
