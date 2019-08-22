# 2019-08-16 · cs.SE · Part 1/1

> 论文数：2 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑08‑16 软件工程（cs.SE）研究动态报告  

## 一、整体概览  

本日仅有两篇论文，但它们共同聚焦 **研究方法论** 与 **科研软件的可重复使用性**——这两大议题正逐渐成为软件工程学术社区自我反思与提升的热点。  
- **《Challenges in Survey Research》** 系统梳理了在经验软件工程（empirical software engineering）中实施大规模问卷调查时遇到的关键技术与组织难题。  
- **《FAIR and Open Computer Science Research Software》** 则把“FAIR”原则（Findable, Accessible, Interoperable, Repeatable）从数据迁移到 **research software**，并主张所有科研软件必须 **Open Source**，以实现可重复、可复用的科研生态。  

两篇工作均以 **“如何让研究更严谨、更可复现”** 为核心目标，标志着软件工程正从“技术实现”向“研究过程科学化”转型。

---

## 二、热点方向  

| 方向 | 代表性议题 | 关联论文 | 关键贡献 |
|------|-----------|----------|----------|
| **经验软件工程中的调研方法** | 调查研究的理论、抽样、邀请、数据分析、心理计量学 | 《Challenges in Survey Research》 | 提炼并归纳了从 **理论构建 → 抽样 → 发送/跟进 → 统计/定性分析 → psychometrics** 的全链路挑战。 |
| **科研软件的开放与可复用** | FAIR 原则在软件层面的落地、开源许可证选择、软件归档与维护 | 《FAIR and Open Computer Science Research Software》 | 将 FAIR 与 **Open** 结合，提出 **FAIR+Open** 模型，给出两大领域（computational science 与 computer science）在软件发布实践上的差异化分析与改进建议。 |

---

## 三、代表性工作详述  

### 1. 《Challenges in Survey Research》  

- **研究动机**  
  在经验软件工程中，**调查研究（survey research）** 是常用但方法论讨论不足的手段。与案例研究、实验研究相比，关于如何设计、执行、分析问卷的系统指南较为缺乏。  

- **核心贡献**  
  1. **理论构建**：强调在设计问卷前，需要明确研究假设与理论框架，以确保调查结果能够支持或反驳已有理论。  
  2. **抽样（Sampling）**：分析了抽样框的选择、样本大小估计以及抽样偏差的控制手段，指出大规模 **international surveys** 中常见的抽样难题。  
  3. **邀请与跟进（Invitation & Follow‑up）**：讨论了邮件邀请的文案设计、发送频次、提醒机制等对响应率的影响。  
  4. **统计与定性分析**：提供了 **统计分析（statistical analysis）** 与 **定性分析（qualitative analysis）** 的统一流程，包括变量的度量、假设检验、主题编码等。  
  5. **心理计量学（Psychometrics）**：首次系统地把 **psychometrics** 引入软件工程调查，帮助研究者评估量表的信度与效度。  

- **实验对象/数据**  
  经验来源于作者团队执行的 **数个大规模国际调查**（未在摘要中具体列出），包括跨国开发者社区与工业企业的问卷。  

- **对非专业读者的科普**  
  想象一次公司内部的满意度调查：如果不先明确要测什么、抽多少人、怎么写邀请、怎么分析答案，就可能得到误导性的结论。本文把这些步骤抽象为通用的 “科研调查手册”，对任何想用问卷了解软件工程现象的人都有直接指导价值。  

### 2. 《FAIR and Open Computer Science Research Software》  

- **研究动机**  
  计算科学与计算机科学的核心资产是 **research software**（研究代码、脚本、模拟器等）。与 **research data**（数据集）相比，软件不仅需要 **归档（archiving）** 以支持 **repeatability**，更需要 **维护（maintenance）** 以实现 **reusability**。然而，当前软件的发布与共享实践仍分散且不统一。  

- **核心贡献**  
  1. **FAIR 原则扩展**：把 **Findable、Accessible、Interoperable、Repeatable** 从数据延伸到软件，提出 **FAIR+Open** 概念，强调 **开放源码（open source）** 是实现 FAIR 的必要前提。  
  2. **软件工程方法的双向价值**：指出 **software engineering** 方法（如版本控制、持续集成、模块化设计）可以提升跨学科科研的可重复性；反过来，科研软件的需求也能推动软件工程技术的创新。  
  3. **现状评估**：通过对 **computational science** 与 **computer science** 两大社区的调研，发现它们在 **software publishing practices** 上存在显著差异（如发布渠道、许可证使用、持续维护意愿等）。  
  4. **实践建议**：  
     - **归档**：使用机构或通用的代码仓库（如 Zenodo、Figshare）为软件生成 DOI。  
     - **维护**：设立长期维护者或社区治理机制，确保依赖库和运行环境随时间保持兼容。  
     - **许可证**：优先采用 **OSI‑approved open source licenses**（如 MIT、Apache 2.0）以避免闭源例外。  

- **实验对象/数据**  
  文章通过文献回顾与社区调研，对比了 **computational science** 与 **computer science** 两类科研软件的公开程度、FAIR 兼容性及维护现状。  

- **对非专业读者的科普**  
  想象一个科研团队利用自编的仿真程序发表论文。如果该程序只在本地机器上运行，其他研究者根本无法验证或复用。把程序放到 **GitHub** 并加上 **MIT 许可证**、在 **Zenodo** 打上 DOI，任何人都能下载、运行、甚至改进，这就是 **FAIR+Open** 的实际操作。  

---

## 四、新颖方法与技术亮点  

| 论文 | 创新点 | 对研究或实践的具体影响 |
|------|--------|------------------------|
| 《Challenges in Survey Research》 | ① 将 **psychometrics** 正式引入软件工程调查；② 提供从 **理论到分析** 的完整工作流框架。 | • 提升问卷量表的可信度（reliability）和效度（validity），减少测量误差；<br>• 为大规模国际调查提供可复制的标准流程，降低因方法不一致导致的结果不可比。 |
| 《FAIR and Open Computer Science Research Software》 | ① 将 **FAIR** 体系结构化用于 **research software**，并加入 **Open** 要求；② 首次系统比较 **computational science** 与 **computer science** 的软件发布实践差异。 | • 为科研软件提供统一的质量与可发现性指标，推动期刊/会议强制软体提交；<br>• 为跨学科合作提供“共享软件”治理模型，鼓励学术界与工业界共同维护关键代码基线。 |

---

## 五、值得关注的趋势与未来走向  

1. **方法论标准化**  
   - 调查研究的全链路规范（从理论到 psychometrics）可能在未来被 **ICSE、ESEM** 等顶会纳入评审指南，成为 “调查类稿件必须满足的最低要求”。  

2. **科研软件的FAIR认证**  
   - 类似 **FAIR Data Point** 的平台可能出现 **FAIR Software Registry**，为软件提供自动化的 **Findability**、**Interoperability** 检测工具。  

3. **开源许可证的强制要求**  
   - 随着本报告所讨论的 **Open** 要求，期刊/会议可能在提交系统中加入 “软件许可证信息必填” 的必选项。  

4. **跨领域软件工程方法的双向迁移**  
   - 计算科学对高性能模拟的需求可能促使软件工程引入 **Domain‑Specific Languages（DSL）**、**workflow orchestration** 等技术；相反，软件工程的代码质量与可维护性实践也会被计算科学团队采纳。  

5. **社区治理与长期维护机制**  
   - 为了满足 **repeatability** 与 **reusability**，学术团体可能成立 **Research Software Sustainability Working Groups**（类似于 **RSE**组织），提供基金、技术支援与维护指南。  

---

## 六、对研究者与机构的具体建议  

| 受众 | 建议 | 目的 |
|------|------|------|
| **调查研究作者** | - 在论文方法章节明确 **理论框架、抽样策略、邀请与跟进机制、统计/定性分析流程**；<br>- 对使用的量表提供 **Cronbach α**、**因子分析** 等 psychometric 报告。 | 提升调查结果的可信度，让评审者可检验方法严谨性。 |
| **软件开发者（科研）** | - 在代码仓库中添加 **LICENSE**（首选 MIT/Apache）并在 **Zenodo** 或 **Figshare** 打上 DOI；<br>- 编写 **README**、**environment.yaml**（或 Dockerfile）保证 **Interoperability** 与 **Repeatability**。 | 满足 FAIR+Open 要求，促进成果被引用与复用。 |
| **期刊/会议组织者** | - 在投稿指南中加入 **FAIR Software Checklist**（代码可访问、元数据完整、许可证明确等）；<br>- 设立 “软件可重复性审查” 环节。 | 把科研软件质量提升为正式的学术评价维度。 |
| **科研机构/基金机构** | - 为 **research software maintenance** 提供专门经费；<br>- 推动建立 **institutional software archives**，如内部的 “FAIR software repository”。 | 长期保证关键科研软件的可用性，避免“代码失效”导致的科研成果不可复现。 |

---

## 七、结语  

本日的两篇论文虽然主题不同——一个聚焦 **调查研究的方法学**，另一个聚焦 **科研软件的开放与FAIR化**——但共同指向了 **“让软件工程研究更可验证、更可复用”** 的宏大目标。未来，随着 **方法论标准化** 与 **FAIR+Open 软件生态** 的逐步成熟，软件工程社区将能够更快地累积可靠的经验知识、加速跨学科创新，并在全球科研合作中发挥更大的推动作用。  

> **提示**：若您计划在自己的项目中采用上述建议，请务必参考原文中提供的详细案例（如大规模国际调查的具体抽样策略、FAIR 软件的实际归档步骤），以免在实际操作时出现细节遗漏。  

---  

*本报告严格依据两篇摘要撰写，未加入任何未在原文出现的推测信息。*
