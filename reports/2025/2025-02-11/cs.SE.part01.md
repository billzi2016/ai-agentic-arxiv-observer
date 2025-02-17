# 2025-02-11 · cs.SE · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑02‑11  软件工程（cs.SE）日度研究动态报告**  
（共 19 篇论文，全部基于提供的标题与摘要撰写，未加入任何推断或捏造信息）

---

## 一、整体热点概览

| 方向 | 涉及篇数 | 主要关注点 |
|------|----------|------------|
| **LLM 与代码质量/验证/自动化** | 6 (【4】、【10】、【12】、【15】、【17】、【18】) | 利用大语言模型（LLM）进行代码评估、自动化重构、形式化验证、需求逆向生成及安全/风险分析。 |
| **新兴系统的测试与安全** | 5 (【2】、【3】、【8】、【9】、【10】) | IoT 平台、深度学习程序、ADAS 场景的测试方法；开源安全漏洞报告机制；LLM 生成代码的形式化验证。 |
| **人机价值观、心理因素与教育** | 5 (【6】、【11】、【14】、【16】、【19】) | CPS 中的人类监控价值取向；多样化问题求解者的对话式 AI 个性化；软件工程师的 Impostor Phenomenon；Hackathon 软技能培养；游戏化 OSS 贡献引导。 |
| **工具与数据质量** | 3 (【5】、【7】、【13】) | 基于 EVL 的 HTML/Bootstrap 验证器；代码‑注释一致性过滤以优化代码摘要数据集；情感分析工具的系统映射研究。 |
| **方法论回顾** | 1 (【1】) | 软件工程实证研究中定性方法的历史回顾与未来展望。 |

> **总体趋势**：  
> 1. **LLM 正向渗透**——从代码质量评估（CodeQUEST）到形式化验证（Marmaragan），再到需求逆向生成（SBC）和多代理重构（Haskell），LLM 已成为支撑自动化软件工程的核心技术。  
> 2. **测试场景多样化**——针对 IoT、ADAS、深度学习等“新兴‑嵌入式”系统的测试实践与工具（如 KUnit、OpenCat）逐步显现，且对测试覆盖率、可复用性提出更高要求。  
> 3. **人‑机协同价值观与心理安全**——在 CPS、OSS 社区、新手入门等情境下，价值取向、偏见消除、心理健康（Impostor Phenomenon）被纳入系统设计与教育方案。  
> 4. **数据质量与评估工具的系统化**——通过对代码‑注释一致性、情感分析工具性能的系统性梳理，社区开始关注“数据清洗”和“评估基准”的标准化。

---

## 二、主题一：LLM 在软件工程中的多维应用

### 1. 代表性工作概述

| 编号 | 论文标题 | 核心贡献 | 方法与技术要点 | 实验数据/平台 |
|------|----------|----------|----------------|----------------|
| 【4】 | **On Iterative Evaluation and Enhancement of Code Quality Using GPT‑4o** | 提出 **CodeQUEST** 框架，实现对代码可读性、可维护性、效率、安全等 10 维度的自动评估与迭代改进。 | 两大组件：**Evaluator**（基于 GPT‑4o 给出量化分数 + 文字总结）和 **Optimizer**（依据反馈自动重写代码）。评估使用 Pylint、Radon Maintainability Index、Bandit 作为代理指标。 | Python & JavaScript 代码样本（公开数据集），实现已开源 `https://github.com/jpmorganchase/CodeQuest`。 |
| 【10】 | **Verifying LLM‑Generated Code in the Context of Software Verification with Ada/SPARK** | 将 **Marmaragan** 与 **SPARK** 形式化框架相结合，实现自动为已有 Ada 程序生成 SPARK 注解，从而完成形式化验证。 | 利用 GPT‑4o 自动推断并生成 SPARK 注解；对 50% 的基准案例成功产生可验证的注解。 | SPARK 程序基准集合（人工挑选），注解被有选择性去除后再交由工具恢复。 |
| 【12】 | **Bridging LLM‑Generated Code and Requirements: Reverse Generation technique and SBC Metric for Developer Insights** | 设计 **SBC**（**S**ummary‑Based **C**omparison）评分，通过“逆向生成”把 LLM 代码重新翻译成自然语言需求，再与原始需求比对，以量化代码生成质量。 | 结合语义相似度、BLEU 与完整性分析；解决传统 token‑based 指标与人为评价不匹配的问题。 | 公开 GitHub 数据集（代码+需求），提供实现与数据。 |
| 【15】 | **Distributed Approach to Haskell Based Applications Refactoring with LLMs Based Multi‑Agent Systems** | 构建基于 LLM 的 **多代理系统**（context analysis、refactoring、validation、testing 四类代理），实现对 Haskell 项目的自动化重构。 | 各代理协同工作，使用 LLM 生成改进代码；评估指标包括环路复杂度、运行时、内存占用。 | 两个 Haskell 代码库，环路复杂度下降 13.64%–47.06%，内存占用最高下降 41.73%，运行时提升至 50%。 |
| 【17】 | **Bridging HCI and AI Research for the Evaluation of Conversational SE Assistants** | 提出将 **HCI** 与 **AI** 研究成果结合的 **人‑中心自动评估框架**，用于大规模评估面向开发者的对话式 LLM 助手。 | 界定评估需求、挑战；构想框架包括用户任务模型、交互日志分析、自动化指标生成。 | 仍为概念性工作，未给出实验实现。 |
| 【18】 | **From Hazard Identification to Controller Design: Proactive and LLM‑Supported Safety Engineering for ML‑Powered Systems** | 提议使用 LLM 辅助 **STPA**（系统理论过程分析）进行 ML 系统的前置安全分析，降低对安全专家的依赖并压缩工作量。 | LLM 自动化生成危害、控制结构草案；关键步骤仍需人工审查。 | 通过一个示例案例展示可提前识别潜在危险，未给出大规模实验数据。 |

### 2. 新颖方法与技术亮点

| 方法 | 关键创新点 | 与传统方法的区别 |
|------|-----------|-------------------|
| **迭代评估‑优化回路（CodeQUEST）** | 将 **LLM 反馈** 与 **多维质量度量** 结合，形成闭环改进；不只是生成代码，而是持续提升已有代码。 | 传统代码审查依赖人工或规则引擎，缺乏自动化闭环。 |
| **自动注解生成（Marmaragan）** | LLM 为 **Ada/SPARK** 程序自动补全形式化注解，直接进入 **SPARK** 验证流程。 | 传统注解需要专家手工编写，成本高，错误率大。 |
| **逆向生成需求比对（SBC）** | 从代码逆向生成自然语言需求，再与原始需求对齐，综合语义相似度、BLEU、完整性三维评价。 | 传统评估只看代码‑文本相似度（BLEU/ROUGE），与实际功能匹配度低。 |
| **LLM‑驱动多代理系统（Haskell Refactoring）** | 将 **LLM** 分配给不同职责的 **Agent**，实现分布式、并行的代码重构与验证。 | 单一 LLM 直接生成改动，缺乏层次化职责划分与验证环节。 |
| **HCI‑AI 融合评估框架** | 从 **用户体验** 与 **自动化度量** 两端同步捕获对话式助手的有效性与可用性。 | 仅靠 AI 自动指标或仅靠人工用户研究，难兼顾规模与深度。 |
| **LLM‑辅助 STPA** | 使用自然语言生成的 **危害描述** 与 **控制策略**，让安全分析更易上手。 | 传统 STPA 完全手工，耗时且受限于分析师经验。 |

### 3. 对非专业读者的科普说明

- **LLM（大语言模型）**：类似 ChatGPT 的人工智能，可以理解自然语言并生成代码或文档。  
- **代码质量评估**：涉及代码是否易读、易维护、运行高效、没有安全漏洞。  
- **形式化验证（SPARK）**：使用数学方法严格证明程序符合规范，常用于安全关键系统。  
- **STPA**：系统层面的风险分析方法，帮助找出潜在的事故情景。  

这些工作共同展示：**LLM 正从“写代码”向“评估、改进、验证、保障安全”全链路覆盖迈进**。

---

## 三、主题二：新兴系统的测试与安全实践

| 编号 | 论文标题 | 核心发现/贡献 | 方法与数据来源 |
|------|----------|----------------|----------------|
| 【2】 | **Testing Practices, Challenges, and Developer Perspectives in Open‑Source IoT Platforms** | 首次系统化揭示 **OpenHab**（测试比例 0.04）与 **HomeAssistant**（测试比例 0.42）的测试现状；通过 **焦点方法（focal method）** 抽取测试代码；调查 80 位开发者得出 10 条关键发现，显示自动化单元测试占主导，手动测试缺失，IoT 特有的协议、设备多样性带来额外挑战。 | 代码仓库数据挖掘 + 开发者问卷调查。 |
| 【3】 | **On Categorizing Open Source Software Security Vulnerability Reporting Mechanisms on GitHub** | 对 679 个开源项目的安全报告渠道进行分类，发现 **email** 仍是主流；缺少 **SECURITY.md** 文件的项目在 **OpenSSF** 安全评分上显著偏低；部分维护者虽倡导私下报告，却仍有公开披露行为。 | 大规模项目元数据抓取、OpenSSF 评分比较、邮件/公开报告统计。 |
| 【8】 | **Mock Deep Testing: Toward Separate Development of Data and Models for Deep Learning** | 提出 **KUnit** 框架，用 **mock objects** 对 Keras 工作流的 **数据准备** 与 **模型设计** 两阶段进行单元测试。实验证明在 50 个 DL 程序中检测到 10 条数据准备缺陷、53 条模型设计缺陷；用户实验（36 人）表明使用 KUnit 能显著提升问题定位与修复效率。 | 构建 Mock 设计范式 + 实际 DL 程序缺陷定位实验 + 用户使用感受调研。 |
| 【9】 | **OpenCat: Improving Interoperability of ADS Testing** | 开发 **OpenCat** 转换器，将 **OpenDRIVE** 格式的道路场景转为 **Catmull‑Rom 螺线**，实现跨仿真平台的 **ADAS** 基准复用；在 **Udacity** 模拟器中对车道保持模型进行评估，验证了转换的准确性与平台无关性。 | 对 SensoDat 基准进行格式转换、在 Udacity 模拟器上跑实验。 |
| 【10】 | **Verifying LLM‑Generated Code with Ada/SPARK**（已在主题一出现） | 将 LLM 生成的代码注解与形式化验证结合，提供对 **LLM‑generated** 代码正确性的可验证保障。 | 同主题一表格所示。 |

### 共同特征与差异

- **共同特征**：均围绕 **测试覆盖率不足** 与 **安全/可靠性风险** 展开，强调 **自动化、工具支撑** 与 **开发者认知** 的重要性。  
- **差异**  
  -【2】聚焦 **IoT 平台** 的多协议、多设备组合，使用 **焦点方法** 与 **大规模问卷** 双重手段。  
  -【3】专注 **漏洞报告流程**，提出 **SECURITY.md** 重要性与报告渠道的实时统计。  
  -【8】针对 **深度学习** 的 **数据‑模型耦合**，创新 **mock** 概念实现 **单元测试**，填补 DL 测试缺口。  
  -【9】解决 **ADAS** 场景的 **格式互通** 问题，侧重 **跨平台可复用**。  
  -【10】把 **形式化验证** 与 **LLM** 结合，提供 **安全关键系统** 的代码可信度保障。

### 对非专业读者的解释

- **测试比例（test ratio）**：指代码中标记为测试的函数数量占全部功能函数的比例。0.04 代表每 100 行功能代码只有 4 行对应的测试代码，说明测试非常薄弱。  
- **SECURITY.md**：在 GitHub 项目根目录放置的安全响应指南文件，帮助报告安全漏洞。  
- **Mock 对象**：在软件测试中，用来“假装”真实的依赖对象，以便单独测试某一模块的行为，类似于课堂实验的“模型”。  
- **OpenDRIVE 与 Catmull‑Rom**：都是描述道路几何形状的文件格式，前者常用于特定汽车仿真平台，后者更通用，便于不同仿真工具共享场景。

---

## 四、主题三：人机价值、心理安全与教育创新

| 编号 | 论文标题 | 研究对象/场景 | 关键贡献 |
|------|----------|----------------|----------|
| 【6】 | **Towards a Value‑Complemented Framework for Enabling Human Monitoring
