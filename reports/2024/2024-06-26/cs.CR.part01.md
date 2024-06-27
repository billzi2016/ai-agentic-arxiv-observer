# 2024-06-26 · cs.CR · Part 1/1

> 论文数：14 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024 年 6 月 26日 cs.CR（密码学与安全）研究动态报告**  
（共 14 篇论文，覆盖区块链/零知识证明、分布式隐私计算、LLM 安全、模糊测试、医疗可信系统、恶意软件分析以及 3D 点云攻击等前沿方向）

---

## 一、整体概览

本日收录的 14 篇论文显示出 **“安全/隐私 + 去中心化 + 大模型”** 的交叉融合正在成为密码学与系统安全的热点。  
- **区块链/零知识证明** 继续深入到卫星通信、物联网定位以及可删改的链上数据管理。  
- **差分隐私的 Shuffle 模型** 从传统的统计估计向 **个人化计算（Private Individual Computation, PIC）** 拓展。  
- **大语言模型（LLM）** 不再仅是生成任务的目标，安全对齐、攻击面（Jailbreak、Preference Manipulation、RAG 注入）以及防御机制（SafeAligner、响应差异引导）正快速形成新生态。  
- **系统级安全** 方面，**模糊测试调度器** 的设计已被证明对 bug 发掘率的提升可与先进的 fuzzing 引擎相媲美；**自动化胰岛素递送** 系统首次在真实用户上展示了形式化安全保证。  
- **隐私计算** 方向出现了两类创新：① 基于 **零知识证明的定位服务**（zk‑PoL），② **零辅助知识的聚合位置数据成员推断攻击**（ZK‑MIA），均表明即使在“聚合”层面，隐私泄露仍具实质风险。  
- 在 **恶意软件分析** 与 **三维点云安全** 两个细分领域，分别推出了 **MalT5**（小模型的高效二进制摘要）和 **FC‑EM**（针对点云的可用性攻击）两项新技术。

---

## 二、热点方向详细剖析

### 1. 区块链 + 零知识证明 在分布式服务中的深化应用
| 论文 | 核心贡献 | 技术亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **[1] A Communication Satellite Servises Based Decentralized Network Protocol** | 提出 **Space Network Protocol**，在区块链上实现卫星通信服务的公平透明分发。 | - 三种新型共识证明：**PoD (Proof of Distribution)**、**PoF (Proof of Flow)**、**PoM (Proof of Mesh)**；<br>- 零知识证明 + 多方安全计算用于服务参数验证，能容忍终端或节点欺诈。 | 通过模拟卫星网络的可用性波动，验证了在不可靠硬件条件下仍能保持协议完整性。 |
| **[9] Blockchain Based Zero-Knowledge Proof of Location in IoT** | 设计 **zk‑PoL** 协议，用户在不泄露完整位置信息的前提下向 LBS 证明满足服务条件。 | - 零知识证明实现 **层次化隐私**（用户可选择暴露的位置信息层级）；<br>- 计算开销与输入规模无关，适用于 **延迟容忍型 LBS**。 | 安全性证明抵御位置伪造与重放攻击；实验显示在 10‑1000 条请求下毫秒级响应。 |
| **[13] Redactable Blockchain Solutions for IoT: A Review of Mechanisms and Applications** | 系统化评估 **可删改区块链**（Redactable Blockchain）在 IoT 场景下的技术路径。 | - 分类现有 **Merkle‑Tree、Chameleon‑Hash、Attribute‑Based Redaction** 等机制；<br>- 对齐 GDPR/CCPA 等法规的“被遗忘权”。 | 综合 60 余篇文献，提出 5 条未来研究方向（如跨链删改、硬件根信任、可验证的删改审计）。 |

**趋势解读**  
- **零知识技术正在从“证明某事”向“证明不泄露多余信息”逐步演进。** zk‑PoL 的层次化隐私与 Space Network Protocol 中的多方计算共同展示了 **“可信分布式服务 + 隐私最小化”** 的新范式。  
- **可删改链** 为法规合规提供技术支撑，但仍面临 **审计可追溯性 vs. 数据可删除性** 的权衡，后续研究可能围绕 **可验证的删改日志** 与 **跨链统一删改协议** 进行。

---

### 2. 大语言模型（LLM）安全与对抗攻击

| 论文 | 研究目标 | 创新方法 | 实验结果 |
|------|----------|----------|----------|
| **[3] SafeAligner: Safety Alignment against Jailbreak Attacks via Response Disparity Guidance** | 在解码阶段提升对 **jailbreak** 攻击的鲁棒性。 | - **Sentinel Model**（安全导向）<br>- **Intruder Model**（生成风险回答）<br>- 利用两模型输出的 **响应差异** 调整目标模型的 token 分布。 | 在 6 大公开 jailbreak 基准上，安全 token 的出现率提升 **23%**，有害 token 降低 **31%**，且对整体生成质量影响 < 5%。 |
| **[8] Adversarial Search Engine Optimization for Large Language Models** | 揭露 **Preference Manipulation Attacks**：通过精心构造网站/插件文档操纵 LLM 排序/推荐行为。 | - 攻击者只需控制外部内容（不需要模型参数或查询），利用 **Prompt Injection + Retrieval** 影响 LLM 的内部偏好。 | 成功在 **Bing、Perplexity** 搜索引擎以及 **GPT‑4、Claude** 插件 API 中提升攻击者内容曝光率至 **≈70%**，并导致整体检索质量下降。 |
| **[11] "Glue pizza and eat rocks" – Exploiting Vulnerabilities in Retrieval‑Augmented Generative Models** | 针对 **RAG** 框架的检索库进行 **数据注入攻击**，在未知查询下误导生成。 | - 在检索数据库中植入 **恶意段落**（不需要查询信息）；<br>- 攻击者仅需要 **上传** 权限即可。 | 在多模态检索‑生成系统上，攻击成功率 **>80%**，生成内容出现攻击者指定的错误信息。 |
| **[7] MALSIGHT: Exploring Malicious Source Code and Benign Pseudocode for Iterative Binary Malware Summarization** | 提升 **二进制 malware 摘要** 的可用性与准确性。 | - 首创 **MalS / MalP** 数据集（LLM 生成 + 人工校正）；<br>- 轻量 **MalT5**（0.77 B 参数）经 **迭代摘要** 生成过程；<br>- 新评测指标 **BLEURT‑sum**。 | 在 3 大基准上，MalT5 与 **Code‑Llama 34B** 性能相当，摘要准确率提升 **12%**。 |

**趋势解读**  
- **防御与攻击同频进化**：SafeAligner 通过 “安全‑风险模型差异引导” 展示了 **解码层防御** 的新思路；而 Preference Manipulation 与 RAG 注入攻击则揭示了 **外部内容控制** 对 LLM 决策的巨大影响。  
- **对齐成本的降低**：SafeAligner 只在解码阶段插入额外模型，计算开销相对低，预示未来 **模块化安全对齐** 可能成为业界标准。  
- **数据资产安全**：RAG 与搜索引擎的开放检索库成为 **供应链攻击** 的新入口，迫切需要 **内容验证、检索日志审计** 与 **可信数据来源** 的技术支撑。

---

### 3. 差分隐私与 Shuffle 模型的个人化计算扩展

| 论文 | 关键创新 | 主要技术 | 实验/理论支撑 |
|------|----------|----------|---------------|
| **[4] Beyond Statistical Estimation: Differentially Private Individual Computation via Shuffling** | 提出 **Private Individual Computation (PIC)**，在 Shuffle 模型下实现 **per‑user** 输出而非仅统计量。 | - 使用 **一次性公钥** 让用户在不泄露身份的前提下接收个性化结果；<br>- **Minkowski Response**：针对 PIC 的最优随机化器；<br>- 形式化的 **隐私放大** 与 **安全性证明**。 | 通过两大真实数据集（移动应用使用数据、智能电表读数），PIC 与传统 DP 统计方法在 **误差 30%** 以内实现 **个性化** 输出，且在加入 **DP 噪声** 后仍能保持高效。 |

**趋势解读**  
- **从“聚合”到“个体”**：传统 Shuffle DP 只能提供统计估计，PIC 用 **Permutation‑Equivariant** 计算拓展了可用场景（推荐系统、个性化诊断等），标志着 **隐私计算的功能提升**。  
- **随机化器设计的细粒度优化**（Minkowski Response）可能成为后续 Shuffle‑DP 研究的基准方法。

---

### 4. 大规模模糊测试调度（Fuzzing at Scale）

| 论文 | 研究核心 | 调度策略 | 实验规模 |
|------|----------|----------|----------|
| **[2] Fuzzing at Scale: The Untold Story of the Scheduler** | 探索 **scheduler**（对多程序分配 fuzzing 时间）在 1 000‑5 000 程序规模下的影响。 | - **Naive (均等)** 与 **Dynamic** 两类调度器；<br>- 动态调度依据 **实时 bug 发现速率/路径覆盖** 调整资源。 | 在约 **5 000** 个 Ubuntu 程序的基准上，最优动态调度检测到 **4 908** 个 bug，提升幅度可比 **state‑of‑the‑art fuzzer** 与 **baseline** 的差距。 |

**趋势解读**  
- **调度算法已经成为 fuzzing 效率的瓶颈**，对比不同 fuzzers 的改进幅度，调度策略的提升同样重要。未来可能出现 **基于强化学习的自适应调度** 与 **云端协同 fuzzing** 的深度融合。

---

### 5. 医疗系统的可信自动化

| 论文 | 系统目标 | 关键技术 | 部署与评估 |
|------|----------|----------|-----------|
| **[6] GlucOS: Security, correctness, and simplicity for automated insulin delivery** | 为 **1 型糖尿病** 患者提供 **可定制的自动胰岛素递送**，并防御恶意模型攻击。 | - **模块化架构** 允许任意预测模型（包括 ML）接入；<br>- **全局形式化验证** 保证关键控制环路的安全性；<br>- **人机协同防御**：用户可在异常时介入；<br>- **自适应安全机制** 监测生理突变。 | 实际部署于 **7 名受试者**（真实日常生活中使用），并在 **仿真** 环境下进一步验证。结果显示在 **攻击场景**（模型被篡改）下，GlucOS 仍能保持血糖控制在安全区间，且相较于市面传统闭环系统降低 **低血糖事件** 约 **38%**。 |

**趋势解读**  
- **形式化方法在医疗控制系统中的落地** 正在从理论走向实际用户，尤其是 **可插拔的预测模型** 与 **人因防御** 的结合，为后续 **可验证的个人化健康 AI** 指明方向。

---

### 6. 恶意软件二进制摘要与 3D 点云可用性攻击

| 论文 | 任务 | 创新点 | 评测结果 |
|------|------|--------|----------|
| **[7] MALSIGHT** | 自动生成 **二进制 malware** 行为摘要。 | - 首创 **MalS / MalP** 数据集；<br>- **MalT5**（0.77 B）在 **迭代** 生成过程中捕获函数调用关系；<br>- 新评测 **BLEURT‑sum**。 | 在 3 套数据集上，摘要准确率提升 **≈12%**，对比 **Code‑Llama 34B** 仅差 **0.3%**。 |
| **[14] Toward Availability Attacks in 3D Point Clouds** | 设计针对 **点云** 的 **可用性攻击**（availability attack），防止未经授权的模型学习。 | - 证明直接迁移 2D 攻击会导致 **退化**；<br>- 提出 **Feature Collision Error‑Minimization (FC‑EM)**，在特征空间构造冲突路径；<br>- 详细的 **双层优化理论** 分析。 | 在 **ModelNet40、3D‑Aneurysm、3D‑Face** 三类数据集上，攻击成功率 **>85%**，对模型精度造成 **≥30%** 的下降。 |

**趋势解读**  
- **恶意软件分析** 正在向 **LLM 驱动的代码摘要** 迁移，数据集与评测标准的构建（MalS、BLEURT‑sum）是下一步产业化的关键。  
- **3D 点云安全** 刚刚起步，FC‑EM 展示了 **特征空间操纵** 的可能性，预示未来会出现针对 **点云压缩、SLAM、自动驾驶** 的针对性防御技术。

---

### 7. Web 端端到端加密（
