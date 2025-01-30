# 2025-01-23 · cs.SE · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑01‑23 cs.SE（软件工程）每日研究动态报告**  
（基于当日 arXiv 收录的 10 篇论文标题与摘要，严格依据原文信息编写，所有英文专有名词均保留原文）

---

## 一、热点方向概览  

| 方向 | 代表性论文 | 关键技术／方法 | 主要应用场景 |
|------|------------|----------------|--------------|
| **AI 辅助软件开发与维护** | 1‑GitHub Copilot 部署评估、7‑检索增强代码生成、10‑Dockerfile 自动重构 | 大模型代码补全（Copilot）、检索增强生成（CodeGen/UniXcoder/CodeT5 + BM25、Sequential Integration Fusion、Sketch Filling Fusion）、In‑Context Learning（ICL）+示例选择 | 企业内部开发效率提升、代码生成质量提升、容器镜像体积与构建时长优化 |
| **LLM 在安全测试与漏洞检测中的新范式** | 2‑DL 漏洞检测特征评估框架、3‑VulnBot 多代理渗透测试、4‑LLM 应用自适应测试 | 特征保持/消除扰动（FPP / FEP）、多代理协作框架（PTG‑驱动的 Recon‑Scan‑Exploit 三阶段）、基于多样性的 Adaptive Random Testing（ART） | 漏洞检测模型鲁棒性评估、全自动渗透测试、LLM 系统 Prompt 测试 |
| **软件体系结构度量新视角** | 5‑网络中心性用于微服务架构评估 | 各类 **network centrality**（比率中心性、子图中心性等）与传统 **software metrics**（规模、复杂度）相关性分析 | 微服务反模式（Nano/Mega/Hub）检测、架构质量诊断 |
| **软件供应链透明与可追溯** | 8‑Maven Central SBOM 挖掘 | 基于 **Goblin** 框架的依赖图与 **Weaver** 增强、批量收集 SBOM（14 071 份） | 供应链安全审计、SBOM 生成与发布行为研究 |
| **跨学科数据集与艺术** | 6‑Myriad People 开源软件数据集 | 通过公开征集、策展 9 件新媒体艺术作品，收录 124 项开源项目及其贡献者 | 软件与艺术交叉研究、数字创作工作流分析 |
| **生成式 AI 与计算机教育协作** | 9‑Generative AI 在软件学生协作中的角色 | 概念性 **position paper**，描绘 AI 代理在团队角色、活动、动力学中的潜在介入 | 计算机教育教学设计、AI‑augmented 学生合作模式 |

> **总体趋势**：  
> 1. **大模型从“辅助工具”向“自主代理”演进**——从 Copilot 的建议采纳率评估（企业内部）到 VulnBot 的全链路渗透测试，再到针对 LLM Prompt 的自适应测试，显示了 LLM 在软件工程全流程中的渗透。  
> 2. **评估框架的系统化**——针对漏洞检测、代码生成、Prompt 测试等均出现基于**扰动**、**多样性**或**检索质量**的统一评估方法，强调可重复性与鲁棒性。  
> 3. **软件供应链数据化**——首次在公开包仓（Maven Central）层面系统采集 SBOM，标志着学术界开始关注 **SBOM 发布行为** 而非仅关注生成工具的准确性。  
> 4. **跨界数据与教育视角**——除技术创新外，数据集（Myriad People）与教育（Generative AI 协作）也在拓展软件工程的社会影响力。

---

## 二、代表性工作详述  

### 1. AI 辅助开发与维护  

#### 1.1 《Experience with GitHub Copilot for Developer Productivity at Zoominfo》  
- **研究对象**：Zoominfo（GTM Intelligence Platform）内部 400+ 开发者。  
- **评估流程**：四阶段系统化部署 → 量化指标（建议接受率、代码行接受率）+ 质性调查（满意度）。  
- **核心结果**：  
  - 建议接受率 **33 %**，代码行接受率 **20 %**。  
  - 开发者满意度平均 **72 %**。  
  - 发现语言（Go、Java 等）间表现差异，提出部署局限与经验教训。  
- **意义**：提供企业级 **AI‑assisted 编程** 的首批大规模实证数据，为后续工具评估提供基准。

#### 1.2 《An Empirical Study of Retrieval‑Augmented Code Generation: Challenges and Opportunities》  
- **模型**：CodeGen、UniXcoder、CodeT5（均为预训练代码生成模型）。  
- **检索模块**：评估 **BM25**、**Sequential Integration Fusion**（顺序融合）以及 **Sketch Filling Fusion**（提取代码骨架后填充）。  
- **实验发现**：  
  - 检索增强框架整体提升生成性能。  
  - BM25 与 Sequential Integration Fusion 在 **便利性 + 性能** 上最优。  
  - Sketch Filling Fusion 能进一步提升，但计算成本更高。  
- **贡献**：首次对 **检索质量‑生成质量** 的权衡进行系统实验，提供选择检索策略的实用指南。

#### 1.3 《Refactoring for Dockerfile Quality: A Dive into Developer Practices and Automation Potential》  
- **数据集**：600 份 Dockerfile（358 项开源项目）。  
- **方法**：**In‑Context Learning (ICL)** + **基于分数的示例选择**，实现自动化重构。  
- **效果**：  
  - 镜像体积平均 **32 %** 缩小，构建时长 **6 %** 降低。  
  - 可读性提升 **77 %**，可维护性提升 **91 %**。  
  - 与手动重构相比，自动化能把体积压缩 **2×**，比传统嗅探工具（PARFUM） **10×**。  
- **价值**：验证 **LLM‑驱动的代码重构** 在 IaC 场景的可行性，为 CI/CD 自动化提供新思路。

> **共性**：三篇工作均围绕 **LLM/大模型** 在实际代码层面的应用，分别侧重 **智能补全**、**检索增强生成**、**自动重构**。差异在于评估对象（企业开发者 vs. 通用代码生成模型 vs. Dockerfile 业务），以及实验度量（接受率/满意度、BLEU/CodeBLEU 等生成指标、镜像体积与构建时长）。

---

### 2. LLM 与安全：漏洞检测、渗透测试、测试方法  

#### 2.1 《Are We Learning the Right Features? A Framework for Evaluating DL‑Based Software Vulnerability Detection Solutions》  
- **问题意识**：跨数据集、对未见样本的 **可复现性** 极差。  
- **创新点**：  
  - 统一表示 **漏洞特征** 与 **伪特征**。  
  - 两类代码扰动：  
    - **Feature‑Preserving Perturbation (FPP)** —— 保留真正漏洞特征。  
    - **Feature‑Eliminating Perturbation (FEP)** —— 移除漏洞特征。  
- **实验规模**：5 种最先进的 DL 漏洞检测器。  
- **关键发现**：  
  - 对于 **漏洞特征**，仅约 **2 %** 的 FPP 会导致预测改变（说明模型对核心特征相对稳健）。  
  - 对于 **FEP**，约 **84 %** 仍保持原有漏洞预测（模型对特征消失不敏感）。  
  - 对 **伪特征**，FPP 可使图模型召回率下降至 **‑29 %**。  
- **输出**：提供公开的 **perturbation‑based 评估框架**，为后续研究提供可重复基准。

#### 2.2 《VulnBot: Autonomous Penetration Testing for A Multi‑Agent Collaborative Framework》  
- **背景**：传统渗透测试人工成本高、上下文理解不足。  
- **系统设计**：  
  - **多代理**（role specialization）+ **Penetration Task Graph (PTG)** 引导 **Recon → Scan → Exploit** 三阶段。  
  - 关键特性：路径规划、跨代理通信、生成式渗透行为。  
- **实验结果**：相较于 **GPT‑4**、**Llama3** 基线，VulnBot 在 **全自动渗透测试** 上表现更佳，尤其在真实机器环境中展现可行性。  
- **贡献**：首次将 **LLM** 与 **多代理协同** 结合，用于 **端到端渗透测试** 的完整工作流。

#### 2.3 《Adaptive Testing for LLM‑Based Applications: A Diversity‑based Approach》  
- **问题**：LLM‑驱动系统的 **Prompt** 测试成本高，缺少优化的测试套件选择机制。  
- **方法**：将 **Adaptive Random Testing (ART)** 与 **字符串距离度量**（多种实现）相结合，依据已有测试输入及其标注结果动态选取新输入。  
- **结果**：在多种实现中，**多样性导向**的测试能在更小预算下发现错误，提升输出多样性。  
- **意义**：为 **LLM 应用**（尤其是 Prompt‑层面）提供 **经济高效** 的测试策略。

> **共性**：三篇论文均聚焦 **LLM 在安全领域的可靠性**，但侧重点不同——2 关注 **漏洞检测模型特征鲁棒性**，3 关注 **自动化渗透执行**，4 关注 **Prompt 测试的预算优化**。共同点是引入 **系统化扰动/多样性** 以评估或提升模型安全性。

---

### 3. 微服务架构度量的网络中心性视角  

#### 《Network Centrality as a New Perspective on Microservice Architecture》  
- **研究对象**：24 个开源微服务项目（共 53 个微服务），构建 **Service Dependency Graph (SDG)**。  
- **度量体系**：  
  - **传统软件度量（SMs）**：规模、复杂度、质量等。  
  - **图中心性度量（CMs）**：比率中心性、子图中心性等共计 53 项。  
- **关联分析**：902 对度量相关性中，**282 对**表现出弱至中等相关性，说明 **CM** 能提供 **SM** 未覆盖的信息。  
- **实用价值**：  
  - **比率中心性** 对检测 **Nano/Mega/Hub** 等反模式尤为有效。  
  - **子图中心性** 仍需进一步研究。  
- **结论**：网络中心性提供 **全局结构洞察**，可作为微服务质量评估的补充指标。

---

### 4. 软件供应链透明度——SBOM 在 Maven Central 的实践  

#### 《Software Bills of Materials in Maven Central》  
- **目标**：揭示 **开发者** 是否随制品一起发布 **SBOM**，以及发布行为的特征。  
- **技术实现**：基于 **Goblin**（Maven Central 依赖图）和 **Weaver**（图增添外部数据）框架。  
- **数据规模**：抽样 10 % 的发布节点，收集 **14 071** 份 SBOM，涉及 **7 290** 个包发布。  
- **成果**：  
  - 首个从 **包注册中心** 批量抓取的 SBOM 数据集，已公开供后续研究使用。  
  - 给出 SBOM 发布的 **分布特征** 与 **趋势洞察**（具体细节需查阅数据集）。  
- **影响**：为 **软件供应链安全审计**、**SBOM 生成工具评估**、以及 **法规合规性研究** 提供了真实、规模化的基线。

---

### 5. 跨学科数据集与艺术创作  

#### 《Myriad People Open Source Software for New Media Arts》  
- **动机**：新媒体艺术作品往往依赖多个软件层（代码、灯光、声音），但这些软件与其贡献者常被忽视。  
- **数据收集**：公开征集艺术家，策展 9 件艺术装置（2024 10 在斯德哥尔摩展出“Myriad”），最终形成 **124** 个开源项目与 **全部贡献者** 的联动数据集。  
- **提供**：完整的数据集描述与潜在使用场景（软件研究、艺术交叉分析、创作工作流可视化等）。  
- **意义**：填补了 **艺术‑技术** 交叉数据的空白，为后续 **数字艺术** 与 **软件工程** 的共同研究提供资源。

---

### 6. 生成式 AI 在计算机教育协作中的角色  

#### 《The Role of Generative AI in Software Student CollaborAItion》  
- **论文性质**：立场论文（position paper），不提供实验数据。  
- **核心议题**：设想 **AI 代理** 在学生团队协作中的 **全角色**（如需求分析、代码审查、测试、项目管理）可能承担的职责。  
- **方法**：通过 **情景设想** 与 **设计虚构**（design fictions）对比，阐释 **AI 融入** 协作的 **潜在机会** 与 **挑战**（如公平性、依赖风险、评估机制）。  
- **价值**：为 **计算机教育** 里 **AI‑augmented 学习** 提供概念框架，呼吁社区提前思考伦理与教学设计。

---

## 三、创新方法与技术细节解读  

1. **特征扰动评估（FPP / FEP）**（论文 2）  
   - 通过在代码层面保留或移除 **漏洞相关特征**，直接测量模型对 **因果特征** 的敏感度。  
   - 结果显示模型对 **真实漏洞特征** 仍较稳健，但对 **伪特征** 极为敏感，提示需在训练数据中剔除噪声特征。

2. **多代理渗透框架（VulnBot）**（论文 3）  
   - 将渗透过程抽象为 **Penetration Task Graph (PTG)**，每个节点对应 **Recon / Scan / Exploit** 子任务。  
   - 多代理分工（信息收集、漏洞扫描、利用）通过 **LLM 生成的指令** 实现协同，显著提升自动化深度。

3. **自适应随机测试（ART）在 Prompt 测试中的改造**（论文 4）  
   - 传统 ART 通过最大化输入之间的 **欧氏距离** 或 **曼哈顿距离** 来保证多样性；在本工作中改用 **字符串距离**（如 Levenshtein、Jaccard）来衡量 Prompt 的差异性。  
   - 动态评分机制根据已有测试结果挑选 **最具探索价值** 的新 Prompt，降低了 **测试预算**（执行次数/人工标注成本）。

4. **检索增强生成框架的融合策略**
