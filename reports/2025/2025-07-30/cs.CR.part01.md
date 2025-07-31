# 2025-07-30 · cs.CR · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑30 cs.CR 每日研究动态报告  

**文献总览**：本日共收录 11 篇计算机安全（cs.CR）方向的预印本，涉及 **多模态模型安全、物理侧信道、隐私保护、区块链安全、恶意代码/软件检测** 等多个热点子领域。下面按研究主题对这些工作进行归纳、比较与趋势解读，并对每篇论文的核心贡献、技术路线、实验设置与关键结果作详细说明，力求让非专业读者也能把握其意义。

---

## 一、热点方向概览  

| 方向 | 包含论文 | 关键技术/概念 | 主要应用场景 |
|------|----------|--------------|--------------|
| **1. 多模态模型（Vision‑Language Model, VLM）安全与对抗** | 1️⃣ *Invisible Injections*、7️⃣ *Hate in Plain Sight*、11️⃣ *Universally Unfiltered and Unseen* | 隐写式 Prompt 注入、光学幻觉（hateful illusion）、跨模态 jailbreak（U3‑Attack） | 内容审查、生成式 AI 安全、平台防护 |
| **2. 区块链与智能合约安全** | 4️⃣ *SAEL*、5️⃣ *DeCoda*（JS 检测关联）、6️⃣ *DoS Attacks and Defense*、8️⃣ *Cryptanalysis of LC‑MUME* | LLM‑驱动漏洞检测、适配 Mixture‑of‑Experts、图结构学习、DoS 攻击分层模型、轻量化认证加密 | 智能合约审计、去中心化应用防护、共识层 DoS 监测 |
| **3. 物理侧信道 & 能耗分析** | 2️⃣ *SleepWalk* | 利用 kernel sleep 产生的功率尖峰进行侧信道攻击 | 密码实现（AES、SIKE）安全评估 |
| **4. 隐私保护（差分隐私、PPML）** | 3️⃣ *Benchmarking Fraud Detectors on Private Graph Data*、10️⃣ *Agentic Privacy‑Preserving Machine Learning* | DP 评估、DP‑synthetic 图、Agentic‑PPML 框架、意图解析与加密推理分离 | 金融/反欺诈图数据共享、LLM 推理的隐私保护 |
| **5. 恶意软件/代码检测与概念漂移** | 9️⃣ *Empirical Evaluation of Concept Drift in ML‑Based Android Malware Detection* | 概念漂移评估、静态/动态/语义/图像特征、LLM Few‑Shot 检测 | Android 恶意软件检测、模型寿命管理 |

> **整体趋势**：2025 年安全研究正从**单一模型**向**多模态、跨层**系统迁移；**LLM 继续渗透到漏洞检测、代码去混淆、隐私保护等传统安全任务**，但随之也暴露出新型攻击面（如隐写 Prompt、光学幻觉、功率尖峰）。与此同时，**差分隐私在图数据评测、PPML 在大模型环境下的可用性**仍然是未解难题。

---

## 二、代表性工作详解  

### 1️⃣ Invisible Injections: Exploiting Vision‑Language Models Through Steganographic Prompt Embedding  

- **核心贡献**  
  - 首次系统性探讨 **在图像中隐写（steganographic）嵌入恶意指令**，实现对 VLM（如 GPT‑4V、Claude、LLaVA）的“隐形注入”。  
  - 设计 **多域嵌入框架**，融合空间、频域及神经网络隐写三类技术。  
  - 提出 **针对 VLM 的防御机制**（如输入过滤、特征正则化），并通过 12 份数据集、8 种模型的实验验证漏洞程度。  

- **技术要点**  
  1. **空间隐写**：直接在像素级别微调，保持 PSNR > 38 dB。  
  2. **频域隐写**：利用离散余弦变换（DCT）在高频系数植入信息，提升不可感知性。  
  3. **神经隐写**：通过对抗生成网络（GAN）学习嵌入策略，攻击成功率最高达 **31.8 %**。  

- **实验结果**  
  - 综合成功率 **24.3 % ± 3.2 %（95% CI）**。  
  - 在视觉质量上保持 **SSIM > 0.94**，即普通肉眼难以辨别。  

- **安全意义**  
  - 说明 VLM 在 **图像‑文本联合推理** 时会解码并执行潜在文本指令，提示部署阶段需加入 **多模态安全审查**（如对输入图像的隐写检测）。  

---

### 7️⃣ Hate in Plain Sight: On the Risks of Moderating AI‑Generated Hateful Illusions  

- **核心贡献**  
  - 开辟 **“ hateful illusion ”**（带有隐藏仇恨信息的光学幻觉）研究方向；构建 **Hateful Illusion 数据集**（1 860 张图，包含 62 条仇恨信息）。  
  - 系统评估 6 种文本审查模型与 9 种 VLM，对该类幻觉的识别能力进行对比。  

- **关键发现**  
  - 传统 **内容审查分类器** 检测准确率 **< 0.245**，VLM **< 0.102**，说明 **隐藏层信息几乎被忽视**。  
  - 视觉编码器主要关注 **表层像素**，缺乏对 **二层（隐藏文字/信息）** 的感知。  

- **缓解措施**  
  - 实验了 **图像变换**（如高斯模糊、频域扰动）和 **训练层面增强**（加入幻觉样本）两类防御，辨识率得到一定提升。  

- **应用场景**  
  - 对社交平台、内容分发网络（CDN）等需要 **自动审查生成式图像** 的系统提出警示。  

---

### 11️⃣ Universally Unfiltered and Unseen (U3‑Attack)  

- **核心贡献**  
  - 提出 **U3‑Attack**：通过 **背景对抗补丁**（image‑wide patch）和 **安全同义词集**（safe paraphrase）实现 **输入不可感知的通用 jailbreak**。  
  - 与现有 **MMA‑Diffusion** 相比，在商业 **Runway‑inpainting** 上实现约 **4 倍** 成功率提升。  

- **技术细节**  
  - **图像端**：一次优化得到的全局补丁可迁移到任意输入图像，省去每张图的单独求解。  
  - **文本端**：构建同义词库，使敏感词在不同语义表述下仍能绕过 **prompt filter**。  

- **实验场景**  
  - 同时攻击 **开源**（Stable Diffusion）和 **商业**（Runway‑inpainting）模型，验证 **跨模型、跨平台通用性**。  

- **安全启示**  
  - 传统的 **单一输入特化防御** 已难以应对 **通用化** 的对抗手段，提示需要 **多模态、跨模态联合防护**（如对图像背景与文本语义统一审计）。  

---

### 小结：多模态模型安全的 **三大攻击面**  

| 攻击手段 | 触发媒介 | 目标模型 | 成功率/影响 |
|----------|----------|----------|------------|
| 隐写 Prompt 注入 | 图像（空间/频域/神经） | VLM（GPT‑4V、Claude、LLaVA） | 24–32 % |
| Hateful Illusion | 生成的光学幻觉图像 | 内容审查模型、VLM | 检测率 < 10 % |
| 通用 Multimodal Jailbreak (U3) | 背景对抗补丁 + 同义词 | 各类 T2I（开源/商业） | 成功率提升 ~4× |

> **科普解释**：这些攻击背后共同的思路是**在普通用户或审查系统“看不见”的地方藏匿恶意指令或信息**，而模型在多模态推理时会潜在地把这些隐藏信息“解码”，导致行为被操控。防御需要**在模型的输入预处理层**加入 **隐写检测、隐层语义分析** 以及 **跨模态一致性校验**。

---

## 三、区块链与智能合约安全  

### 4️⃣ SAEL: Leveraging Large Language Models with Adaptive Mixture‑of‑Experts for Smart Contract Vulnerability Detection  

- **创新点**  
  1. **Prompt‑Driven LLM 检测**：为 CodeT5、T5 设计专门的提示，诱导模型输出 **漏洞定位 + 解释**。  
  2. **解释特征化**：将 LLM 生成的解释视作 **细粒度特征**，与代码特征共同送入模型。  
  3. **Adaptive Mixture‑of‑Experts (MoE)**：通过 **Gating Network** + **TopK** 过滤，动态加权不同特征；加入 **Multi‑Head Self‑Attention** 强化跨特征交互。  
  4. **联合损失函数**：兼顾单特征检测准确率与整体加权预测。  

- **实验表现**  
  - 在多个公开智能合约漏洞基准（如 **SmartBugs、EtherClue**）上均 **超越** 现有静态分析和专用预训练模型。  

- **意义**  
  - 展示 **通用 LLM** 在专业安全任务上可以通过 **提示工程 + 专家融合** 达到或超过专用模型的水平，提供 **可解释的检测结果**（解释即为安全审计报告的雏形）。  

---

### 5️⃣ Breaking Obfuscation: Cluster‑Aware Graph with LLM‑Aided Recovery for Malicious JavaScript Detection  

- **目标**：克服 **JavaScript 代码混淆**（多层闭包、动态类型）导致的检测困难。  
- **两段式框架**  
  1. **LLM‑驱动去混淆**：多轮 Prompt 把混淆代码 **逐步恢复** 为可读代码，并生成 **标准化 AST**。  
  2. **Cluster‑wise Graph 学习**：在 AST 上构建 **层次图结构**，通过 **Graph Transformer + 节点聚类 + Node‑to‑Cluster Attention** 同时捕获局部语义与全局结构。  

- **实验结果**  
  - 在 **两大基准**（未公布名称）上分别达到 **F1=94.64 %、97.71 %**，相较于最优基线提升 **10.74 % / 13.85 %**。  
  - 在固定 **FPR**（0.0001~0.01）下的 **TPR** 均显著领先（提升 2.5‑5.9%）。  

- **安全价值**  
  - 说明 **LLM 与图学习的结合** 能够有效破解高级混淆，提升 **Web 前端安全扫描** 的准确性。  

---

### 6️⃣ DoS Attacks and Defense Technologies in Blockchain Systems: A Hierarchical Analysis  

- **研究视角**：从 **区块链体系结构层次**（网络层 → 共识层 → 合约层）梳理 **DoS 攻击** 的手段与防御。  
- **主要内容**  
  - **合约层 DoS**：利用高 gas 消耗、递归调用等手段耗尽执行资源。  
  - **共识层 DoS**：针对 P2P 网络、广播机制的流量放大攻击。  
  - **检测/防御比较**：归纳 **异常流量检测、资源限制、经济惩罚** 等主流方案，评估其 **实时性、误报率**。  

- **贡献**：提供一次 **结构化的攻击/防御全景图**，为后续 **层级化安全机制** 设计提供理论依据。  

---

### 8️⃣ Cryptanalysis of LC‑MUME: A Lightweight Certificateless Multi‑User Matchmaking Encryption for Mobile Devices  

- **背景**：LC‑MUME 宣称在 **移动端** 提供 **轻量化、免证书的多用户匹配加密**，并在 TIFS 发表。  
- **安全缺陷**  
  - **Type‑I 对手**（未持有完整私钥）能够 **伪造有效密文**，破坏 **EUF‑CMA** 安全属性。  
  - 攻击仅需 **少量计算**，实践中已成功复现。  

- **修正建议**  
  - 提出 **结构化的修改方案**（未细化），旨在防止密文伪造并提升抗攻击性。  

- **意义**  
  - 为 **移动端轻量化密码方案** 敲响警钟，提醒 **安全证明** 必须在 **实际模型与实现层面** 双重验证。  

---

### 小结：区块链安全的 **四大趋势**  

| 趋势 | 代表工作 | 关键点 |
|------|----------|--------|
| **LLM 赋能漏洞检测** | SAEL | Prompt‑驱动、解释特征、MoE 动态融合 |
| **LLM＋图结构破混淆** | DeCoda | 多轮去混淆 → AST → Cluster‑wise Graph |
| **层级化 DoS 理论框架** | DoS Hierarchical Analysis | 把网络/共识/合约层攻击统一视图 |
| **轻量密码审计** | LC‑MUME 破译 | 现场攻击验证、实用性修补建议 |

> **科普解释**：在区块链系统中，**智能合约**是公开的代码，攻击者常利用代码漏洞或网络流量压垮系统。LLM 能帮助安全团队**快速定位**这些漏洞，同时也被用于**恢复混淆代码**，但与此同时，传统轻量密码方案仍可能在细节上出现 **可被构造伪造的缺陷**，需要在设计阶段加入更严格的安全证明。

---

## 四、物理侧信道攻击  

### 2️⃣ SleepWalk: Exploiting Context Switching and Residual Power for Physical Side‑Channel Attacks  

- **核心概念**：操作系统在 **上下文切换（context switch）** 时会产生 **功率尖峰**，该尖峰幅度与切换本身的能耗及前一个程序的残余功耗呈线性关系。  
- **攻击流程**  
  1. 触发 **kernel sleep**（内核休眠）导致一次可预测的上下文切换。  
  2. 通过 **单次功率尖峰幅度**（无需完整功率波形）直接推断出 **前置程序的功率特征**。  
  3. 结合 **功率模型**，对 **AES** 与 **SIKE** 的密钥进行恢复。  

- **实验平台**：基于 **Broadcom BCM2711**（常见于树莓派）实现端到端攻击。  
- **结果**：成功恢复 AES 与 SIKE 密钥，证明 **单点功率采样** 已足以泄露高价值信息。  

- **安全提示**  
  - 传统防御（如噪声注入、功率平滑）往往针对 **连续功率轨迹**，对 **瞬时尖峰** 防护不足。  
  - 建议 **调度层面引入随机化**（如随机延迟、统一化 sleep 触发频率）降低可预测性。  

---

##
