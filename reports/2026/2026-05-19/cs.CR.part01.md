# 2026-05-19 · cs.CR · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑05‑19 cs.CR 当日研究动态报告**  
*共 28 篇论文，覆盖后门攻击、联邦学习安全、量子/混合机器学习、无线与区块链网络防护、隐私保护原语、工业控制系统安全、基准与评估框架、社会技术影响等多个热点。以下按研究方向组织，力求对每篇论文的核心贡献、技术要点、实验设置与关键结论进行完整、可读的阐述。*

---

## 一、热点概览

| 方向 | 关键议题 | 代表性工作 |
|------|----------|------------|
| 多模态/文本‑图像生成模型的后门安全 | 同时控制文本与视觉输出的跨模态后门、动态 Prompt 结构的隐蔽攻击、累计概念后门的稳定注入 | **ToBAC**（[1]）、**VIPER**（[11]）、**Hydra**（[14]） |
| 联邦学习与分布式入侵检测 | OTA‑FL 参数聚合的盲区、利用 SHAP 提供可解释的分布式 IDS | **两阶段鲁棒聚合**（[4]）、**XAI FL‑IDS**（[10]） |
| 量子/混合 ML 在网络安全中的探索 | 利用 NISQ 量子电路提升 UAV 异常检测的鲁棒性 | **Quantum ML for UAV anomaly detection**（[3]） |
| 无线基站、区块链、匿名网络的底层攻击模型 | 真实商业假基站（C‑FBS）盲点、比特币 V2 传输层的降级/日蚀攻击、Tor 结构异常监测 | **Devilray**（[2]）、**Bitcoin V2 transport**（[15]）、**Latent Geometry for Tor**（[27]） |
| 隐私保护与差分隐私在生成式 AI 中的挑战 | 多租户 RAG 的账户协作泄露、知识图谱嵌入的属性推断、基于 Draft Model 的前置安全守卫 | **MultiBallot**（[5]）、**Auditing Privacy in Multi‑Tenant RAG**（[17]）、**Draft‑Model Guard**（[6]）、**KG‑Embedding Privacy**（[12]） |
| 工业控制系统与嵌入式安全 | 无源码工业软件的自动修复、语音流隐写检测、近存计算加速密码算法、AI 基础设施漏洞变体的度量与检测 | **SCARA**（[13]）、**DASM**（[19]）、**Taking Cryptography Out of the Data Path**（[20]）、**INFRASCOPE**（[21]） |
| 基准、评估框架与可解释性标准化 | 机器人嵌入式模型的对抗基准、RAG 双向排序防御、声明性验证协议、代码 LLM 拒绝评估的系统综述 | **RoboJailBench**（[7]）、**BiRD**（[22]）、**Pramana**（[24]）、**Refusal Evaluation Survey**（[25]） |
| 社会技术与教育安全 | 国际合作学生在严苛校园安全体系下的可用性危机 | **Locked Out at 8,000 Miles**（[8]） |
| 新兴密码学原语 | 高率公钥伪随机码在编辑错误信道下的构造 | **High‑Rate Public‑Key Pseudorandom Codes**（[9]） |
| 安全对齐与自主安全代理的系统层评估 | 对齐对自主安全代理行为的真实影响 | **Measuring Safety Alignment Effects in Autonomous Security Agents**（[16]） |
| 攻击技术的自适应提升 | 基于对比激活统计的自适应 Prompt‑Steering | **Adaptive Probe‑based Steering**（[23]） |
| 实用工具与威胁情报收集 | 自动化 OSINT 搜索的命令行工具 | **reconCTI**（[18]） |

---

## 二、细分方向及论文详解

### 1. 多模态/文本‑图像生成模型的后门安全

| 论文 | 核心贡献 | 方法要点 | 实验与结论 |
|------|----------|----------|------------|
| **Token by Token, Compromised: Backdoor Vulnerabilities in Unified Autoregressive Models**（[1]） | 首次系统性展示统一自回归模型（UAM）在跨模态（文本 + 图像）中的后门攻击可能性。提出 **Token‑by‑Token Backdoor Attack (ToBAC)**，可在模型有/无访问权限两种情形下实施。 | 两大策略：<br>1) **数据中毒**：在训练语料中注入细粒度触发词/字符；<br>2) **模型中毒**：直接修改参数，使特定词（如 “cool”）触发视觉与文本的协同误导。利用 **Liquid** 与 **JanusPro** 两大公开 UAM 进行攻击验证。 | 在 **Liquid**（可访问模型）上，单词 “cool” 触发 55% 的生成内容出现品牌宣传/意识形态倾向；在 **JanusPro**（仅数据访问）上，通过数据中毒实现 63.1% 的成功率。攻击能够同步操纵图像与对应文字，提升伪造内容的可信度。 |
| **Exposing Functional Fusion: A New Class of Strategic Backdoor in Dynamic Prompt Architectures**（[11]） | 揭露动态视觉 Prompt（VPT）在 **Visual Parameter‑Efficient Fine‑Tuning (PEFT)** 框架下的新型后门 **Functional Fusion**。提出 **VIPER** 攻击，实现高 ASR 且在极端剪枝（90% VPG）下仍保持近 100% 成功率。 | 设计轻量 **Visual Prompt Generator (VPG)**，在训练阶段把恶意逻辑与任务效能融合在同一稀疏高幅度参数块中；通过层级稀疏度分析证明剪枝基本只破坏普通功能而不影响后门。 | 在 **ViT‑B/16** 与 **Swin‑T** 等模型上，VIPER 在保持干净准确率的同时，实现 <0.06 ms（1.16%）的额外推理开销。对比 LoRA‑类后门在 90% 剪枝时失效，显示 **Functional Fusion** 的“人质”困境。 |
| **Awakening the Hydra: Stabilizing Multi‑Concept Backdoor Injection in Text‑to‑Image Diffusion Models**（[14]） | 研究在 **Text‑to‑Image Diffusion** 环境中多概念后门的相互干扰与失稳问题，提出 **Hydra** 框架实现 **大规模、多概念** 稳定注入。 | ① **进化式触发词搜索**：在文本编码器空间里寻找 **语义对齐且跨概念稳定** 的触发动词；② **多任务微调 + 触发‑清洁正则化**，在同一模型中并行注入数十对概念‑触发关联；③ 通过 **交叉任务协同约束** 防止概念冲突导致质量下降。 | 在 **Stable‑Diffusion‑2.1** 与 **Imagen‑3** 等主流扩散模型上，针对 8 位攻击者、500 对概念，Hydra 获得约 **95%** 的攻击成功率（ASR），且干净生成的 FID/LPIPS 与基线差距不足 2%。证明多概念后门可以在去中心化、持续迭代的开源生态中保持可靠。 |

**趋势观察**  
- **跨模态后门** 正从单一文本/图像向**统一自回归**、**动态 Prompt**、**多概念扩散**扩展，攻击面更宽，防御难度更大。  
- **功能融合**（Functional Fusion）与 **语义约束**（Hydra）成为新型攻击手段的关键技术点，提示未来防御需关注 **参数稀疏结构** 与 **触发语义一致性** 两个维度的异常检测。

---

### 2. 联邦学习与分布式入侵检测

| 论文 | 核心贡献 | 方法要点 | 实验与结论 |
|------|----------|----------|------------|
| **Detecting and Mitigating Backdoor Attacks in OTA‑FL Systems: A Two‑Stage Robust Aggregation Scheme**（[4]） | 针对 **Over‑the‑Air Federated Learning (OTA‑FL)** 的后门防御提出 **两阶段鲁棒聚合**：基于模态感知的多指示器信任分数 → Trust‑Based Multiple Access (TBMA) → 端侧层级检查与声誉追踪。 | - **模态感知多指标**（波形、文本、图像）针对不同数据模态挑选最能区分后门的指标（如梯度幅度、频谱特征等）。<br>- **TBMA** 将客户端划分为可信、可疑、恶意三类，实现对可疑客户端的进一步 **层级审计** 与 **长期声誉** 更新。 | 在 **CIFAR‑10**, **FEMNIST**, **SpeechCommands** 等非 i.i.d. 数据集上，对 **Bounded‑Scaling**, **Euclidean‑Constrained**, **Cosine‑Constrained**, **Neurotoxin** 四类后门攻击，成功抑制攻击成功率至 <5%，且主任务准确率下降 <1.2%。 |
| **XAI FL‑IDS: A Federated Learning and SHAP‑Based Explainable Framework for Distributed Intrusion Detection Systems**（[10]） | 将 **联邦学习** 与 **可解释 AI (XAI)** 相结合，为 **IoT/IIoT** 场景提供 **隐私保护 + 决策可解释性** 的入侵检测系统。 | - 每个客户端本地训练 **XGBoost**，仅转发模型更新。<br>- 使用 **SHAP** 在本地与中心节点对每一次检测输出提供 **特征贡献解释**，实现对攻击特征的可追溯性。<br>- 实验采用 **Edge‑IIoTset**，在 10 客户端、类别平衡的设置下评估。 | 达到 **99%+** 的检测准确率（部分实验 100%），且 **SHAP** 解释能够定位关键网络流特征（例如异常端口、流时长），为运维人员提供直观的威胁根因。 |

**趋势观察**  
- OTA‑FL 由于 **叠加信道特性** 难以获取单独梯度，**多指示器+信任分层** 成为有效防御思路。  
- **联邦 XAI** 正逐步从“仅隐私”向 “隐私+可解释” 迁移，**SHAP** 等后置解释技术在分布式 IDS 中的可行性已被实证。

---

### 3. 量子/混合机器学习在网络安全中的探索

| 论文 | 核心贡献 | 方法要点 | 实验与结论 |
|------|----------|----------|------------|
| **Quantum Machine Learning for Cyber‑Physical Anomaly Detection in Unmanned Aerial Vehicles**（[3]） | 首次在 **NISQ** 时代对 **UAV 多传感器异常检测** 进行 **量子‑机器学习** 的“泄漏‑自由”评估。 | 1) **B2 协议**：将数据划分为 10 个相邻 **TimeUS** 块，十次随机种子交叉验证，避免相邻样本混合导致的过度乐观。<br>2) **三模特征审计**（full/loose/strict）区分原始物理信号与代理特征的贡献。<br>3) **Hybrid XGBoost + Data Reuploading (DRU) classifier**：将经典 XGBoost 输出喂入量子 **Data Reuploading** 电路进行二次学习。 | 在 **TLM:UAV** 基准上，单独 **DRU** 并未系统性超越最强的经典基线；但 **XGBoost + DRU** 在 **strict**（最少代理特征）评估下 **F1‑macro** 提升 0.05，且 **误报率** 最低。结果表明量子层面可以在 **特征去噪** 场景带来可重复的微小增益。代码开源于 **Qiskit 2.x**。 |

**趋势观察**  
- 量子‑ML 在 **边缘** 与 **实时** 安全监测中的优势仍然局部且依赖 **特征审计**；但提供了一条 **可复现、泄漏‑自由** 的评估范式，为后续更大规模 **NISQ** 应用奠定基础。

---

### 4. 无线基站、区块链与匿名网络的底层攻击模型

| 论文 | 核心贡献 | 方法要点 | 实验与结论 |
|------|----------|----------|------------|
| **Devilray: A Systematic Adversarial Model Revealing
