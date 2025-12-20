# 2025-12-19 · cs.CR · Part 1/1

> 论文数：16 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑19 cs.CR（计算与社会）每日研究动态报告  
**共计 16 篇论文**（第 1/1 部分）  

本报告遵循 **“严格依据摘要，不捏造、不推断”** 的原则，对每篇工作进行完整梳理，先按研究主题聚类，后逐篇阐释核心贡献、技术要点、实验设置以及潜在应用。报告的结构层次分明，力求让 **非专业读者也能把握关键创新**，同时保留所有英文专有名词、模型名称与数据集名称。

---

## 一、热点主题概览

| 主题 | 涉及论文 | 共同关注点 |
|------|----------|------------|
| **1. 基础模型（Genomic / 大语言模型）安全与隐私审计** | 1、2、3、4、7、14 | 对大型预训练模型的攻击面进行系统化测评（软提示、差分隐私、过滤、访问控制），并提出自动化审计或防护框架。 |
| **2. 区块链与加密货币生态的敏感内容与行为分析** | 5、6、9 | 检测、追踪以及评估区块链上潜在的非法/敏感信息、版权水印以及 MEV（最大化可提取价值）攻击的行为模式。 |
| **3. 恶意软件与异常检测的统计/深度学习方法** | 8 | 利用聚类与统计边界解决 OOD（分布外）恶意软件检测难题。 |
| **4. 网络流量指纹与隐私泄露** | 11 | 将网站指纹识别重新定义为跨模态检索，探索“语义‑流量对齐”。 |
| **5. 法医工具与模型透明化** | 12 | 建立面向数字/网络法医学的统一模型卡（Model Card）标准化框架。 |
| **6. 后量子安全的投票与云计算** | 10、13 | 基于多元多项式（MQ）与同态加密在量子抵抗环境下实现电子投票与安全量子云。 |
| **7. 边缘 AI 硬件侧信道防护** | 15 | 在 RISC‑V 处理器层面引入随机执行置换，以抵御电磁侧信道攻击。 |
| **8. 社会工程学（人因）系统化** | 16 | 从人、组织、攻击者三个维度构建 SEA（Social Engineering Attacks）的系统化知识图谱。 |

> **总体趋势**：2025 年的安全研究正从“单点防御”向 **跨层、多维、自动化审计** 迁移；同时 **后量子、隐私强化（DP、DP‑FL）** 与 **AI 代理化** （agentic AI）成为新热点。  

---

## 二、主题详解与代表性工作

### 1. 基础模型安全与隐私审计

| 编号 | 论文 | 主要贡献 | 方法核心 | 评价实验 |
|------|------|----------|----------|-----------|
| **[1]** | *Biosecurity‑Aware AI: Agentic Risk Auditing of Soft Prompt Attacks on ESM‑Based Variant Predictors* | 首次提出 **SAGE**（Secure Agentic Genomic Evaluator），在不修改模型本体的前提下，对 **ESM 系列基因组基础模型** 的软提示（soft prompt）攻击进行系统审计。 | - 通过 **软提示扰动注入** → 监控模型在不同训练检查点的输出；<br>- 自动计算 **AUROC / AUPR** 等风险指标；<br>- 使用大语言模型生成结构化审计报告。 | 在 **ESM2** 上发现针对特定变体的软提示可显著降低预测准确率，揭示出 **医学临床变体解释** 场景的潜在安全隐患。 |
| **[2]** | *AlignDP: Hybrid Differential Privacy with Rarity‑Aware Protection for LLMs* | 提出 **两层隐私锁**，针对 **稀有字段** 与 **常见字段** 采用不同 DP 机制，实现 **局部 DP（Local DP）** 与 **PAC‑不可区分** 的组合保护。 | - 稀有字段：**PAC indistinguishability** → 几乎为 **ε≈0** 的本地 DP。<br>- 常见字段：**RAPPOR**（随机响应）提供无偏频率估计。<br>- 全局聚合器统一预算与组合规则。 | 通过玩具模拟验证：稀有类别隐藏成功，常见类别的频率估计误差极小。理论上给出 **PAC‑global‑aggregation 上限** 与 **RAPPOR 估计方差**。 |
| **[3]** | *Practical Framework for Privacy‑Preserving and Byzantine‑robust Federated Learning* | 首次将 **降维** 与 **向量过滤** 结合，构建 **ABBR** 框架，实现 **拜占庭鲁棒** 与 **隐私保护** 双重目标，且通信/计算开销显著低于现有方案。 | - 在 **低维空间** 对客户端模型进行 **向量过滤**（基于距离/梯度分布的规则）。<br>- 动态调节阈值以 **自适应** 抑制恶意模型的影响。<br>- 与现有 **拜占庭聚合**（如 Krum、Median）兼容。 | 在公开数据集（CIFAR‑10、 FEMNIST 等）上实验，训练时间 **加速 ≥30%**，通信开销 **几乎不增**，鲁棒性与基线持平。 |
| **[4]** | *An Iconic Heavy Hitter Algorithm Made Private* | 将 **SpaceSaving**（业界实用的 heavy‑hitter 算法）私有化，首次实现 **差分隐私**（DP）版本且保持其 **实用优势**。 | - 对非私有 **SpaceSaving** 摘要后置 **噪声注入**（符合 DP 的拉普拉斯/高斯噪声）。<br>- 通过 **选择规则** 抑制噪声导致的“标签不稳”。<br>- 提出 **通用的 DP 频率oracle → heavy‑hitter 抽取** 方法，仅需 **O(k)** 额外内存。 | 在合成与真实数据流（网络流量、点击日志）上对比 **Misra‑Gries DP**，在相同 ε 下 **准确率提升 10‑20%**，验证 SpaceSaving 的优势在 DP 环境下仍然显著。 |
| **[7]** | *Key‑Conditioned Orthonormal Transform Gating (K‑OTG): Multi‑Key Access Control with Hidden‑State Scrambling for LoRA‑Tuned Models* | 提出 **K‑OTG**，一种 **PEFT（Parameter‑Efficient Fine‑Tuning）** 兼容的 **密钥访问控制** 机制，能够在 **LoRA** 微调模型上实现 **零敲碎打的权限划分**。 | - 训练时使用 **双路径语料**：合法示例附“角色密钥” → 学习正常任务；非法示例输出 **BLOCK** token。<br>- 推理时在 **pre‑lm_head** 挂钩中对隐藏状态做 **正交变换**：若提供正确密钥则逆变换恢复；否则随机置换/符号翻转使 logits **不可解释**。<br>- 与 **4‑bit LoRA** 完全兼容。 | 在 **Llama 3.2**、**Qwen2.5‑1.5B** 上评测：合法用户 **ROUGE/BLEU** 与基线几乎持平，未授权用户 **PPL 爆炸、序列质量≈0**。运行时 **吞吐量下降约 40%**（Python hook 开销）。 |
| **[14]** | *Securing Agentic AI Systems – A Multilayer Security Framework* | 基于 **Design Science Research（DSR）** 方法，构建 **MAAIS**（Multi‑layer Agentic AI Security）框架，提出 **AI‑CIAA**（Confidentiality‑Integrity‑Availability‑Accountability）概念，针对 **自主、决策型 AI** 的全生命周期提供 **分层防御**。 | - 将 **MITRE ATLAS**（AI 攻击面库）映射到每一安全层（输入、模型、决策、交互）。<br>- 每层提供 **检测‑防御‑审计** 三位一体的安全措施。<br>- 框架以 **可操作的步骤清单** 形式面向企业 CISO、AI 平台和工程团队。 | 框架在 **案例研究**（金融风控、医疗诊断）中与现有 AI 安全基准对比，展示了 **覆盖漏洞率提升 25%**，并提供了 **可追溯的责任链**。 |

#### 小结（主题 1）  
- **安全审计** 正在从 **“后置检测”** 向 **“主动、可解释的审计循环”**（如 SAGE）转变。  
- **差分隐私** 与 **稀有/常规字段区分**（AlignDP）以及 **降维过滤**（ABBR）显示出 **在保持模型效能的同时提升隐私/鲁棒性的潜路**。  
- **访问控制** 正在探索 **模型内部状态的加密/混淆**（K‑OTG），而 **Agentic AI** 则需要 **全生命周期的多层防御**（MAAIS）。  

---

### 2. 区块链与加密货币生态的安全分析

| 编号 | 论文 | 主要贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[5]** | *Cryptanalysis of Pseudorandom Error‑Correcting Codes* | 首次对 **PRC**（Pseudorandom Error‑Correcting Codes）进行系统 **密码学攻击**，挑战其在 AI 内容水印中的安全性。 | - **三类攻击**：两类区分（检测水印存在）和一类解码破坏。<br>- 复杂度 **2^22** 操作即可在 **DeepSeek / Stable Diffusion** 上检测水印。<br>- 提出 **改进的密钥生成** 与实现建议，以缓解弱密钥问题。 | 在真实生成模型上验证攻击成功率 **≈100%**，建议的防御仍无法在 **128‑bit 安全** 目标下满足大型语言模型的输出长度限制。 |
| **[6]** | *Detection and Analysis of Sensitive and Illegal Content on the Ethereum Blockchain Using Machine Learning Techniques* | 通过 **机器学习** （FastText、NSFWJS）在 **Ethereum** 上恢复并分类 **敏感/非法内容**，提供了 **全链路数据恢复** 与 **内容审计** 的完整流程。 | - 数据恢复：提取 175 份常规文件、296 张图片、91 206 条文本。<br>- **FastText** 进行情感分类（0.9 准确率），区分 neutral/positive/negative；<br>- **NSFWJS** 检测 7 张不雅图片（100% 正确率）。 | 发现大量 **个人信息、种族歧视、针对中国官员的敏感内容**；提出 **监管与预防措施**，为公共部门提供了 **区块链数据治理参考**。 |
| **[9]** | *Sandwiched and Silent: Behavioral Adaptation and Private Channel Exploitation in Ethereum MEV* | 系统量化 **MEV（最大化可提取价值）** 攻击后用户行为的适应性，特别是 **私有路由**（private routing）的迁移与恢复情况。 | - 收集 2024‑11 ~ 2025‑02 期间的交易、mempool、ZeroMEV 标记数据。<br>- 定义 **reactivation**（60 天内再交易）与 **private routing adoption** 两个指标。<br>- 统计 **多次 sandwich** 用户的行为变化。 | - 首次 sandwich 受害者 **40%** 在 60 天内转向私有路由，复曝后升至 **54%**。<br>- 私有 sandwich 攻击集中在少数 DEX 池，单一 bot 贡献约 **2/3** 的前置攻击收益。 |

#### 小结（主题 2）  
- **PRC** 现有的 **水印安全假设被实证破坏**，提示在 **AI 内容归属** 领域仍缺乏可靠的 **密码学基石**。  
- **Ethereum** 上的 **敏感信息泄露** 与 **MEV 行为适应** 均显示出：**技术手段可以恢复链上隐藏内容**，但 **监管与防护策略仍需同步提升**。  

---

### 3. 恶意软件与异常检测（统计/深度学习）

| 编号 | 论文 | 核心创新 | 方法概览 | 关键实验 |
|------|------|----------|----------|----------|
| **[8]** | *MAD‑OOD: A Deep Learning Cluster‑Driven Framework for an Out‑of‑Distribution Malware Detection and Classification* | 首创 **两阶段** 框架：**聚类驱动的统计边界** + **深度融合分类器**，在 **无 OOD 训练样本** 的前提下实现高效 OOD 检测。 | 1️⃣ **GDA（Gaussian Discriminant Analysis）** 为每个已知家族构建 **球面决策边界**；2️⃣ 采用 **Z‑score** 距离度量检测异常；3️⃣ 第二阶段网络融合 **聚类预测、精细嵌入、监督分类**。 | 在包含 **25 个已知家族 + 多个新 OOD 变体** 的基准数据集上，AUC 达 **0.911**，明显超越现有 OOD 检测基线。模型解释性好，聚类可视化帮助安全分析师定位新家族。 |

#### 小结（主题 3）  
- **统计模型 + 深度学习的组合** 能够在 **缺乏 OOD 标注** 的真实环境中仍保持 **高检出率**，为 **实际安全运营** 提供了可落地的方案。  

---

### 4. HTTPS 网站指纹与流量隐私

| 编号 | 论文 | 贡献摘要 | 方法核心 | 实验亮点 |
|------|------|----------|----------|----------|
| **[11]** | *STAR: Semantic‑Traffic Alignment and Retrieval for Zero‑Shot HTTPS Website Fingerprinting* | 将网站指纹定位为 **零样本跨模态检索**，提出 **STAR**，在不需要目标站点流
