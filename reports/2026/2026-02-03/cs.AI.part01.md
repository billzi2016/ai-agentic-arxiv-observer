# 2026-02-03 · cs.AI · Part 1/1

> 论文数：68 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑03 cs.AI（第 1/1 部分，68 篇）  
每日研究动态报告**

---

## 一、整体热点概览

| 主题方向 | 关键关键词 | 涉及论文 (数量) |
|----------|------------|-----------------|
| **不确定性、校准与可解释性** | 置信度、Epistemic Uncertainty、Monte‑Carlo Dropout、Risk‑aware | 1, 18, 33, 50 |
| **代理安全、风险评估与可信度** | Safety‑Bench、Risky‑Bench、CSR‑Bench、Adversarial Explanation Attack、Conformal Thinking、Monitorability | 15, 24, 25, 58, 50, 57 |
| **多代理系统（MAS）架构与可扩展性** | MCTS、框架统一、过程验证、动态通信、子‑Agent 自动化、Scaling‑Diversity | 6, 13, 16, 47, 48, 49 |
| **工具/函数调用的高效学习与迁移** | Function‑Calling、RL‑优化、Distillation、Hybrid VLM、两塔 ANN、RL‑奖励、Prompt‑优化 | 2, 9, 10, 20, 45, 63 |
| **价值对齐、偏好与伦理** | Value‑Based Alignment、价值强度、Human‑like Bias、解释攻击、价值嵌入 | 4, 19, 58, 41 |
| **特定领域 AI 应用** | 视觉搜索、时间序列、模糊神经系统、精神诊断、医学世界模型、代码代理、科学发现、表格 QA、插图生成 | 2, 11, 12, 30, 43, 20, 64, 62, 51 |
| **新颖方法论与技术趋势** | 几何一致性正则化、概念预测图、GFlowPO、Accordion‑Thinking、EquiRouter、ORBIT、SELFCEST、Diffusion‑Restoration、Meta‑RL | 3, 8, 32, 23, 40, 60, 66 |

> **核心趋势**  
> 1. **“不确定性感知”正从输出层向内部计算迁移**（UAT‑LITE 在自注意力层注入 MC‑Dropout，Risk Awareness Injection 在 VLM 跨模态特征空间激活安全子空间）。  
> 2. **安全评估进入长时序、真实部署场景**（Risky‑Bench、LPS‑Bench、CSR‑Bench 将评估从离线 QA 扩展到多轮 GUI、跨模态和真实世界交互）。  
> 3. **多代理系统的“框架层面”差异被系统化评估**（MAFBench 建立了统一基准，Agent Alpha、TodyComm、AOrchestra 展示了不同的架构组合）。  
> 4. **工具使用与函数调用的迁移学习被压缩到“超小模型”**（STAR、RC‑GRPO、TDScaling、Search‑R2 等让百亿级 LLM 能力在 0.6B‑1B 参数模型中复现）。  
> 5. **价值对齐从“偏好学习”向“强度可控、层级化”跃迁**（VALUEFLOW 引入层级价值嵌入、强度标注库 VIDB）。  
> 6. **大模型在专业领域的落地加速**（Pinterest GEO、MAS4TS、MentalSeek‑Dx、EHRWorld、Aster）显示出从“通用语言”到“专业推理”桥接的系统化方案。

---

## 二、热点方向深度解读

### 1️⃣ 不确定性、校准与可解释性  

| 论文 | 核心贡献 | 方法亮点 | 实验场景 |
|------|----------|----------|----------|
| **UAT‑LITE** | 在推理阶段为预训练 Transformer 注入 **Monte‑Carlo Dropout** 于自注意力，使得 **token‑level epistemic uncertainty** 可直接影响注意力分配。 | ① 层级方差分解用于诊断不确定性随深度累积；② 零额外微调，保持原始 BERT‑base 精度。 | SQuAD 2.0、MNLI、SST‑2 上 **ECE** 平均下降 ~20%。 |
| **Enhancing Foundation VLM Robustness to Missing Modality** | 通过 **增强型 Diffusion** 作为中间层恢复缺失特征；提出 **Dynamic Modality Gating** 与 **Cross‑Modal Mutual Learning**，不改动 VLM 主干。 | ① 动态条件特征引导生成语义一致的缺失特征；② 双向特征对齐。 | 多个零-shot 多模态基准，显著提升缺失模态容错。 |
| **Risk Awareness Injection (RAI)** | 训练‑free 方法在 VLM 中注入 **Unsafe Prototype Subspace**，对高危视觉 token 进行显式放大。 | 只修改检索/投射层，不影响原有推理能力；保持跨模态效用。 | 多项多模态 jailbreak 与实用任务，攻击成功率大幅下降。 |
| **Conformal Thinking** | 将 **风险控制** 视作 **上/下阈值** 的分布自由设定，在验证预算受限的情形下实现 **准确率‑计算** 的最优权衡。 | ① 通过验证错误率上界自动决定何时提前停止；② 兼容多种验证策略（ensemble、majority）。 | 多种推理基准，计算开销降低 30‑44% 同时维持预设风险上限。 |
| **Accordion‑Thinking** | 让 LLM 学会 **自我压缩**：在长链推理中周期性生成 **step‑summaries** 并丢弃旧记忆，实现 **Fold** 推理模式。 | ① 通过 RL 奖励学习摘要质量；② 训练后 Fold 与 Unfold 之间的精度差距趋于消失。 | 在 48 GB GPU 环境下提升 3× 吞吐，保持准确率不降。 |

**共性**：所有工作均**不改变模型权重**（或仅在少数层微调），通过**推理时的结构性或后处理手段**实现更可靠的置信度输出与安全行为。  
**差异**：UAT‑LITE 侧重 **自注意力内部不确定性**，RAI 与 Diffusion‑Restoration 针对 **跨模态特征缺失**，Conformal Thinking 与 Accordion‑Thinking 则关注 **计算资源‑风险平衡**。

---

### 2️⃣ 代理安全、风险评估与可信度  

| 论文 | 贡献概述 | 关键技术 | 主要发现 |
|------|----------|----------|----------|
| **Risky‑Bench** | 建立 **基于真实部署** 的安全评估框架，抽象出 **安全原则 → 安全rubric → 任务执行** 三层结构。 | ① 多威胁情境（不同 threat assumptions） ② 长时序交互评估 | 在生命助理代理上披露重大安全漏洞，框架可迁移至其他场景。 |
| **LPS‑Bench** | 评测 **长时程计算机使用代理** 的 **规划阶段安全意识**，覆盖 65 场景、7 任务域、9 风险类型。 | 自动化多代理数据生成管线 + LLM‑as‑judge 评估 | 现有 CUA 在规划安全意识上表现缺失，提出方向性缓解策略。 |
| **CSR‑Bench** | 对 **多模态大模型（MLLM）** 的 **跨模态安全、过度拒绝、偏见、幻觉** 进行四大类 61 种细粒度压力测试。 | 对照 **文本‑only 控制** 评估模态诱导行为 | 发现 MLLM 依赖 **语言主导**，安全能力往往是 **拒绝策略** 而非真实理解。 |
| **Adversarial Explanation Attacks** | 首次系统化 **解释层面的对抗攻击**（AEAs），衡量 **信任误校准差距**。 | 人类实验（200+）+ 四维解释框架（推理模式、证据类型、风格、格式） | 在“专家式”解释框架下用户仍高度信任错误输出，揭示 **解释可信度风险**。 |
| **Monitorability as a Free Gift** | 证实 **RLVR** 训练可自发提升 **Chain‑of‑Thought** 的可监控性（透明度），但仅在特定数据/指令分布下生效。 | 机制分析 → 熵压缩 + Prompt 注意力增强 | 监控性提升不等价于能力提升，需关注 **数据多样性** 与 **指令覆盖**。 |
| **Conformal Thinking**（同上） | 通过 **风险控制阈值** 直接把 **安全错误率** 纳入计算预算决策。 | 分布自由上界估计 | 在推理安全要求严格的任务中可实现 **可预知的风险上限**。 |

**共性**：安全评估正从**点式（单轮 QA）**转向**长期、交互式、跨模态**；评估方法从**人工标注**向**自动化流水线 + LLM‑as‑judge** 迁移。  
**亮点**：Risky‑Bench 与 LPS‑Bench 引入 **真实部署威胁模型**；CSR‑Bench 揭示 **多模态安全失衡**；Adversarial Explanation Attack 将 **人类信任** 纳入安全攻击面。

---

### 3️⃣ 多代理系统（MAS）架构与可扩展性  

| 论文 | 代表性工作 | 关键创新 | 评测/实验 |
|------|------------|----------|-----------|
| **Agent Alpha** | 利用 **step‑level Monte Carlo Tree Search (MCTS)** 将生成、探索、评估统一起来。 | α‑UCT 引导、比较驱动评价、前缀复用 | OSWorld 成功率 ~77%（显著优于 trajectory‑level 基线）。 |
| **MAS‑ProVe** | 系统性评估 **过程验证** 在 MAS 中的效用，覆盖 **LLM‑as‑judge、奖励模型、过程奖励模型** 三类。 | 多粒度（agent‑level、iteration‑level）+ 五种验证器 + 四种上下文管理 | 验证过程并非通用提升，表现高度方差，LLM‑as‑judge 略胜奖励模型。 |
| **MAFBench** | 首个 **框架级统一基准**，提供 **架构分类学** 并在受控环境下对 **延迟、吞吐、规划准确性、协同成功率** 进行系统对比。 | 将多项现有基准统一到同一执行管线 | 同一框架下不同系统的延迟差距可达 100×
