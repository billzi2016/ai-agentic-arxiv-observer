# 2026-01-21 · cs.SE · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑21 cs.SE 当日研究动态报告**  
（共 19 篇论文，报告依据全部摘要，未进行任何捏造或推断）

---

## 一、热点方向概览

| 热点方向 | 关键技术/方法 | 代表性论文（编号） |
|----------|--------------|-------------------|
| **LLM 在软件工程全链路的深度嵌入** | 大语言模型（LLM）结合结构化表示、编译器反馈、参数高效微调、多任务学习 | 1、2、3、7、10、13、16 |
| **Agentic（自治）系统在 SE 中的落地** | 多子代理协作、自动化差分测试、完整代码生成、Bug 标注 | 8、14、15、18 |
| **安全/漏洞检测的语义+LLM 融合** | 静态切面分析、循环漏洞 Prompt、差分模糊测试 | 8、12、16 |
| **可靠性与测试的自动化提升** | 故障注入搜索优化、日志压缩模式合成、神经符号约束学习、测试‑证明互补 | 4、9、11、17、19 |
| **软件工程实践与生态的实证研究** | 开放平台元数据、解释有效性、软件工程作为数字基础设施的定位 | 5、6、11 |
| **跨语言/跨平台的逆向与编译** | 控制流层次抽象、二进制反编译、ABAP 代码生成 | 1、13 |

> **总体趋势**：  
> 1. **LLM 逐渐从“语言生成”转向“结构化推理”。** 通过把控制流图、编译器错误、程序规范等显式注入 LLM，显著提升了生成代码的可编译性和功能正确性（如 HELIOS、FastFI、ARISE）。  
> 2. **自治代理体系成为 SE 工作流的关键组织方式。** 多子代理分工（证据收集‑推理‑决策）已经在差分模糊测试、Bug 标注、系统软件生成等场景实现显著提效。  
> 3. **本地化 LLM 与隐私/成本顾虑同步兴起。** 针对代码漏洞、日志压缩等敏感任务，研究倾向于在本机部署小模型（LLaMA‑3.2、Phi‑3.5）并通过精心 Prompt 控制 hallucination。  
> 4. **多任务、参数高效微调（PEFT）与跨项目迁移成为工业落地的实用路径。** QLoRA 与 Transformer‑级相互依赖建模在跨项目老化 Bug 预测、代码多任务微调上表现出可观的提升。  
> 5. **测试‑证明互补的思路进入主流。** 通过 SMT‑驱动的神经符号学习、Design‑by‑Contract 的反例生成，测试和形式化验证逐步融合，形成了更全面的质量保障体系。

---

## 二、代表性工作详解（按方向归类）

### 1. LLM‑驱动的代码/二进制逆向与生成

| 编号 | 题目 | 核心贡献 & 方法 | 任务场景 | 实验/效果 |
|------|------|----------------|----------|-----------|
| **1** | **HELIOS: Hierarchical Graph Abstraction for Structure‑Aware LLM Decompilation** | 将二进制的控制流图（CFG）抽象为层次化文本（基本块、后继、循环/条件模式），与原始反编译器输出一起喂给通用 LLM；可选“编译器‑in‑the‑loop”从编译错误获取反馈。 | x86‑64、ARM、MIPS 等多架构二进制的可编译逆向。 | HumanEval‑Decompile 测试中，编译成功率从 45%→85.2%（Gemini 2.0）和 71.4%→89.6%（GPT‑4.1 Mini），加入编译器反馈后 >94%；功能正确率提升 5.6%。无须微调，适用于安全逆向工作流。 |
| **13** | **Benchmarking Large Language Models for ABAP Code Generation** | 建立 180 任务的 ABAP 基准（HumanEval＋真实 SAP 场景），评估 LLM 在编译器迭代纠错下的生成能力。 | SAP 开发者需要快速生成/修复 ABAP 代码。 | 强模型在多轮迭代后成功率约 75%；编译器反馈显著提升生成质量；小模型表现差距明显。 |
| **7** | **LLM‑Based Repair of C++ Implicit Data Loss Compiler Warnings** | 结合 LSP 获取上下文、Tree‑sitter 抽取代码片段、LLM 自动生成修复；评估范围检查对性能的影响。 | 大型 C++ 项目中大量隐式数据丢失警告的自动化处理。 | 在真实项目中 92.73% 的修复被代码审查通过；相比基线减少 39.09% 的额外指令；与人为最优方案仅差 13.56%。 |
| **10** | **Parameter‑Efficient Multi‑Task Fine‑Tuning in Code‑Related Tasks** | 将 QLoRA（参数高效微调）与多任务学习结合，分别在代码生成、翻译、摘要三任务上微调同一模型；系统评估功能正确性与代码质量。 | 需要在多种代码任务上共享模型的工业/学术团队。 | 多任务 QLoRA 与单任务 QLoRA、全模型微调相比，保持或超出性能；大模型在正确性‑质量平衡上更稳， 小模型功能保持但质量问题略增。 |

**共性**：  
- **结构化提示**（HELIOS 的层次化 CFG、ARISE 的 Scenic 脚本）与 **编译器/执行反馈循环** 成为提升生成代码可编译、功能正确的关键。  
- **参数高效微调**（QLoRA）在资源受限情况下仍能支撑多任务，展示了 LLM 迁移学习的商业可行性。  

**差异亮点**：  
- HELIOS 强调 **跨架构图抽象**，不依赖微调；  
- ARISE 重在 **自然语言到模拟脚本的迭代验证**，解决一次性解码的可执行性缺陷；  
- LLM‑Repair（7）与 **IDE 环境集成**（LSP、Tree‑sitter）紧耦合，展示了“工具链嵌入”式的实用化路径；  
- Multi‑Task QLoRA（10）则关注 **资源经济性** 与 **任务间正向迁移**，提供了在同一模型上统一服务的方案。

### 2. 跨项目/跨域的缺陷与老化预测

| 编号 | 题目 | 方法亮点 | 解决的痛点 | 实验结果 |
|------|------|----------|------------|----------|
| **2** | **ARFT‑Transformer: Modeling Metric Dependencies for Cross‑Project Aging‑Related Bug Prediction** | 引入 **Metric‑Level Multi‑Head Attention** 捕获指标间依赖；使用 **Focal Loss** 处理严重类别不平衡；Transformer 架构适配跨项目迁移。 | 跨项目老化 Bug 预测面临分布差异与样本稀缺。 | 在三大开源项目上，单源/多源场景下 Balance 提升最多 **29.54%**（单源）和 **19.92%**（多源），显著优于已有方法。 |

**趋势**：从单一特征向 **指标依赖图** 迁移，说明未来缺陷预测会更注重 **特征交互建模** 与 **不平衡感知的损失函数**。

### 3. 自动化场景/脚本生成（交通模拟）

| 编号 | 题目 | 创新点 | 工作流 | 成果 |
|------|------|--------|--------|------|
| **3** | **ARISE – Adaptive Refinement and Iterative Scenario Engineering** | 多轮 **LLM‑Guided 迭代**，每轮生成后在真实模拟器中执行，可执行性诊断回馈给 LLM 进行修正；显式分离 **语义准确性** 与 **可执行性** 检查。 | 将自然语言描述转为 **Scenic** 脚本，用于自动驾驶仿真数据生成。 | 相比基线，生成的交通场景在语义准确性和可执行性上均有显著提升，减少人工干预。 |

### 4. 微服务可靠性与故障注入

| 编号 | 题目 | 方法核心 | 解决的问题 | 实验 |
|------|------|----------|------------|------|
| **4** | **FastFI: Enhancing API Call‑Site Robustness in Microservice‑Based Systems with Fault Injection** | 基于 **DFS‑驱动的 SAT 求解器**，动态扩展故障大小上限，遍历全部可行组合；利用注入结果识别 **关键 API** 并提供硬化建议。 | 传统 SAT 求解器在组合故障空间中效率低，后置指导不足。 | 在四个微服务基准上，注入时间降低 **76.12%**，准确定位高危 API，提供可执行的硬化方案。 |

### 5. 日志压缩与模式聚合

| 编号 | 题目 | 关键问题 | 方法 | 结果 |
|------|------|----------|------|------|
| **9** | **DeLog: An Efficient Log Compression Framework with Pattern Signature Synthesis** | 传统日志压缩依赖 **解析准确率**，但解析高不一定压缩好。 | 通过 **Pattern Signature Synthesis** 实现高效的 **低熵 token 分组**，不直接依赖解析精度。 | 在 16+10（公开+生产）数据集上，压缩率与速度均领先现有方法，验证了“解析准确率 ≠ 压缩率”的新认识。 |

### 6. 安全/漏洞检测的 LLM 与静态分析融合

| 编号 | 题目 | 方法 | 检测目标 | 实验 |
|------|------|------|----------|------|
| **8** | **SmartOracle – An Agentic Approach to Mitigate Noise in Differential Oracles** | 将手动差分 Oracle 的三步流程拆分为 **LLM 子代理**（证据收集、规范查询、最终判定），实现 **证据驱动的决策**。 | JavaScript 引擎差分模糊测试的误报/漏报 | 在历史基准上 **召回 0.84**，误报率 18%；比 Gemini 2.5 Pro 快 4×、成本降低 10×；在活跃 fuzzing 中发现多起 V8、JavaScriptCore、GraalJS 新漏洞。 |
| **12** | **SAGA: Detecting Security Vulnerabilities Using Static Aspect Analysis** | 采用 **Domain‑Specific Language** 描述 **静态切面**，配合 **符号控制流图**，可灵活定义完整性、保密性等安全属性。 | Python 项目多类安全漏洞（108 条） | 灵敏度 100%，特异度 99.15%，仅 1 例误报；分析时间 <31 s，快 2.5‑512 倍于对标工具。 |
| **16** | **A Prompt‑Based Framework for Loop Vulnerability Detection Using Local LLMs** | 两个本地模型（LLaMA‑3.2‑3B、Phi‑3.5‑4B）配合 **迭代 Prompt**，加入 **语言感知、代码接地、版本敏感、幻觉抑制** 机制。 | Python 3.7+ 循环中的控制/逻辑错误、资源管理缺陷、安全风险 | 在人工标注基线上，Phi‑3.5 在精确率、召回率、F1 均优于 LLaMA，验证了 **Prompt 设计** 对本地 LLM 漏洞检测的决定性作用。 |

**共同点**：纷纷将 **LLM** 视作 **语义分析/证据集合** 的“软引擎”，并在 **安全** 场景中配合 **硬约束（静态切面、模式签名）** 形成 **软硬结合** 的检测体系。

### 7. Agentic 编程与自动化 Bug 标注

| 编号 | 题目 | 体系结构 | 研究焦点 | 关键发现 |
|------|------|----------|----------|----------|
| **14** | **Where Do AI Coding Agents Fail? An Empirical Study of Failed Agentic Pull Requests in GitHub** | 大规模收集 33k 机器人 PR，依据 **任务类型、代码变更量、CI 结果、审查动态** 四维度进行量化；并对 600 条 PR 进行 **层次化拒绝模式** 归纳。 | 机器人 PR 合并成功率低的根因。 | 文档/CI/构建更新 PR 合并率最高；性能/缺陷修复类最差；未通过 CI、改动大、文件多是主要失败因素；质量因素（缺少评审、重复 PR、特性不对齐）在定性分析中占显著比例。 |
| **15** | **When Agents Fail: A Comprehensive Study of Bugs in LLM Agents with Automated Labeling** | 收集 1,187 条与 LLM 代理相关的 bug 报告；构建 **BugReAct**（基于 ReAct 框架）并配备 **Gemini 2.5 Flash** 进行自动标注；评估标注成本与准确度。 | LLM 代理调试难、缺少统一 bug taxonomy。 | BugReAct 能以约 **0.01 USD/条** 的成本完成 bug 特征标注，展示了自动化 Bug 报告的可行性。 |
| **18** | **VibeTensor: System Software for Deep Learning, Fully Generated by AI Agents** | 完全 **AI‑Agent‑Generated** 的深度学习系统栈：C++20 核心、Python nanobind、Node.js 接口；所有代码改动都是 **agent‑proposed diff**，仅由自动化构建/测试验证。 | 验证 LLM 代理在 **系统层级**（硬件管理、调度、Autograd）上能否产生可工作的完整软件。 | 在 H100、Blackwell GPU 上完成小规模训练工作负载的端到端跑通；报告了 “Frankenstein” 效应（局部正确但全局性能欠佳），为后续 **agent‑system 可靠性** 研究指明方向。 |

**趋势解读**：  
- **自治代理正从“单一任务”向“完整工作流”迁移**：从差分 Oracle（8）到完整系统软件（18），再到 GitHub PR、Bug 标注（14、15）。  
- **评估与调试基础设施仍然薄弱**，如 PR 失败主要归因于缺乏人机协同、重复或目标不匹配；BugReAct 的自动标注尝试展示了 **工具化的第一步**。  

### 8
