# 2025-08-01 · cs.CR · Part 1/1

> 论文数：17 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑01 计算机安全（cs.CR）每日研究动态报告**  
**共计 17 篇论文（第 1/1 部分）**  

---

## Ⅰ、整体概览与热点主题

本日提交的 17 篇稿件覆盖了 **大模型安全与对抗、主动欺骗与实时防御、分布式学习与容错、隐私与加密、以及跨域系统安全** 四大热点方向。以下是各方向的核心趋势：

| 热点方向 | 关键技术/思路 | 代表性工作 |
|----------|----------------|-----------|
| **大模型安全与对抗** | LLM 越狱、提示注入、数据泄露、检索增强生成（RAG）安全、跨模态模型逆向 | AGILE、LeakSealer、LeakyCLIP、SAG、Foundation‑Sec‑8B‑Instruct、GPT‑4o 自动渗透 |
| **主动欺骗与实时防御** | 主动网络欺骗、攻击阶段不确定性建模、游戏论防御、实时恶意软件识别 | ranDecepter、CyGATE、Evidential Deep Learning（EDL）攻击阶段分类 |
| **分布式学习与容错** | Byzantine‑robust 联邦学习、成员推断检测、不同攻击类型的统一防御 | FedGuard |
| **隐私与加密** | 量子货币同构攻击、无条件安全加密、协同感知时延攻击 | Cryptanalysis of Isogeny‑Based Quantum Money、CP‑FREEZER、IoBT Unconditionally Secure Encryption |
| **跨域系统安全** | 动态二进制插装、生成式隐写、服务条款自然语言查询 | DBI 调研、CIF、TOSense |

> **总体趋势**：  
> 1. **LLM 正渗透到攻击与防御的全链路**：从攻击（AGILE、GPT‑4o）到防御（LeakSealer、CyGATE、Foundation‑Sec‑8B‑Instruct）再到系统级安全保证（SAG）。  
> 2. **主动欺骗与不确定性建模** 正成为实时防御的关键手段，跑在实时检测、资源耗尽以及 OOD 检测前线。  
> 3. **形式化安全与信息论安全**（SAG、IoBT 加密）开始与经验型防御并行，提供可验证的安全边界。  
> 4. **跨模态与跨域攻击面扩展**（LeakyCLIP、CP‑FREEZER、CIF）提示了未来安全评估必须覆盖图像、点云、网络时延等多模态信息流。

下面按主题对每篇论文进行深入梳理，先概括同类工作的共性，再逐篇指出创新点与实验亮点。

---

## Ⅱ、主题一 – 大模型安全、对抗与防御  

### 1. 共性概述
- **攻击侧**：多数工作通过细粒度的提示改写或逆向技术，实现对 LLM、跨模态模型（CLIP）或检索增强生成（RAG）系统的越狱、数据泄露或隐私逆向。  
- **防御侧**：采用 **半监督+人机交互**（LeakSealer）、**检索-增强生成的全加密**（SAG）以及 **专用安全对话模型**（Foundation‑Sec‑8B‑Instruct）提供更高的检测/过滤能力，并通过 **证据自动化**（LeakSealer）或 **形式化证明**（SAG）增强可解释性与可验证性。  
- **实验基准**：使用 **ToxicChat、PII 数据集、LAION‑2B 子集、CIFAR‑100** 等公开基准，对成功率、SSIM、AUPRC 等指标进行量化验证。

### 2. 代表性工作细节

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[6] AGILE** | **Activation‑Guided Local Editing for Jailbreaking Attacks** | 提出两阶段攻击框架，将场景化生成与隐藏层编辑相结合，实现对大型语言模型的高效越狱。 | ① 场景式重构原始恶意查询，使其语义被隐藏；② 利用模型隐藏状态（activation）进行细粒度编辑，直接把内部表示从“恶意”推向“良性”。 | 在多种黑盒模型上攻击成功率提升 **最高 37.74%**，对现有防御（如安全微调）保持强鲁棒性。 |
| **[7] LeakSealer** | **Semisupervised Defense for LLMs Against Prompt Injection and Leakage** | 结合静态使用映射分析与动态 Human‑In‑The‑Loop（HITL）管线，提供对 Prompt Injection 与 PII 泄露的双向防御。 | - 自动构建按主题的“使用地图”；<br>- 通过半监督学习识别异常话题；<br>- 人工审查触发动态防御。 | 在 **ToxicChat** 上取得最高 Precision/Recall；PII 泄露检测 **AUPRC=0.97**，显著优于 Llama Guard。 |
| **[11] LeakyCLIP** | **Extracting Training Data from CLIP** | 首次系统化地从 CLIP 的嵌入向量逆向重建训练图像，揭示跨模态模型的记忆泄露风险。 | ① 对抗微调提升优化平滑度；<br>② 线性变换对齐嵌入；<br>③ 使用 Stable Diffusion 对生成图像进行细化。 | 对 ViT‑B‑16，在 **SSIM** 上提升 **258%**，并证明即使低保真度 重建也能推断会员关系。 |
| **[15] SAG** | **Provably Secure Retrieval‑Augmented Generation** | 为 RAG 系统提供首个 **可证明的安全框架**，在检索与生成两阶段均实现端到端加密。 | - 预存全加密存储方案覆盖文本与向量；<br>- 形式化安全证明（机密性、完整性）满足计算安全模型。 | 在多个 RAG 基准上抵御 **最新的数据泄露与中毒攻击**，且系统吞吐率下降不超过 12%。 |
| **[12] Autonomous Penetration Testing** | **Solving CTF Challenges with LLMs** | 评估 GPT‑4o 在 “Bandit” CTF 环境中的自动化渗透能力。 | - 单指令 SSH 接口直接将模型输出映射为系统命令；<br>- 通过少量提示实现部分多步骤任务。 | 在 25 关卡中 **80%**（18 直接解决 + 2 提示后）成功；失败多因需持久化工作目录或非标准交互。 |
| **[13] Foundation‑Sec‑8B‑Instruct** | **Technical Report on a Cybersecurity‑Focused LLM** | 在原有 Foundation‑Sec‑8B 基础上进行指令微调，形成面向安全对话的专用模型。 | - 融入安全语料库与对话式指令；<br>- 对齐训练以匹配人类偏好；<br>- 开放模型权重供社区复现。 | 在多项网络威胁情报、漏洞分析任务上 **超越 Llama 3.1‑8B‑Instruct**，在部分任务与 **GPT‑4o‑mini** 相当。 |

### 3. 新颖方法亮点
- **隐藏层激活引导编辑（AGILE）**：首次将模型内部状态作为编辑目标，实现对语言模型的“内部修正”，突破了仅靠提示词的局限。  
- **半监督+HITL（LeakSealer）**：将 **使用地图** 与 **实时人工审查** 结合，使防御具备自适应学习与即时响应两大特性。  
- **全加密 RAG（SAG）**：在向量检索阶段直接对向量进行密文存储，突破了传统仅加密文本的做法，实现 **端到端机密**。  
- **跨模态逆向（LeakyCLIP）**：把 **Stable Diffusion** 用作后处理提升图像质量，形成了**多阶段逆向**的典型范式。

### 4. 趋势与展望
- **从防御到主动欺骗的融合**：如 CyGATE 中利用 LLM 进行攻击策略推演，说明防御系统将逐步引入 **对手模型** 进行预测与对抗。  
- **形式化安全将成为高价值**：SAG 的安全证明为 RAG 与 LLM 应用提供了可审计的信任根基，后续可能在法律合规（GDPR、AI Act）中获得更多关注。  
- **跨模态泄露风险上升**：LeakyCLIP 暗示图像-文本配对模型在训练数据隐私方面同样脆弱，未来需要 **多模态脱敏** 与 **差分隐私** 技术的系统化研究。  

---

## Ⅲ、主题二 – 主动欺骗、实时检测与游戏论防御  

### 1. 共性概述
- **实时检测**：ranDecepter 在 1134 份真实勒索软件样本上实现 **100%** 识别率，且 **零误报**，展示了主动欺骗与实时分析的结合可达业界最高水平。  
- **攻击阶段不确定性**：使用 **Evidential Deep Learning（EDL）** 为每个攻击阶段输出 Dirichlet 参数，能够在 OOD 场景下给出“不确定”提示，提升响应的可靠性。  
- **游戏论决策**：CyGATE 将 **LLM+RAG** 嵌入到 **部分可观测随机博弈（POSG）** 中，实现攻击者与防御者的信念更新与动态补丁优先级调度。  

### 2. 代表性工作细节

| 编号 | 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[1] ranDecepter** | **Real‑time Identification and Deterrence of Ransomware Attacks** | 将主动网络欺骗与实时恶意软件分析融合，实现勒索软件的 **资源枯竭**。 | - 自动定位 ransomware 关键代码并构建循环机制；<br>- 向攻击者回传伪造的加密密钥/信息，使其在每个受害者上都要保存无用数据。 | 在 1134 真实样本中 **100%** 检测、**0%**
