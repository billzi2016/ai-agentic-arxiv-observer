# 2025-07-07 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑07  cs.CR（计算与信息安全）日度研究动态报告**  
（共 20 篇论文，全文基于摘要撰写，未进行任何捏造或推断）

---

## 一、整体热点概览

| 方向 | 论文数量 | 关键技术/概念 |
|------|----------|----------------|
| **大模型（LLM）在安全中的双刃剑** | 5（[1],[7],[9],[17],[19]） | LLM‑驱动的网络入侵检测、符号执行优化、RAG 数据加载器攻击、音频 LLM 对抗、前沿模型安全评估 |
| **联邦学习（FL）安全与隐私** | 5（[2],[5],[16],[18],[20]） | 高效可验证的机器“忘记”、后门攻击基准、原型共享的入侵检测、子群投毒、量子‑古典混合检测 |
| **模糊测试 / 符号执行提升** | 3（[4],[13],[7]） | 目标导向模糊测试+符号执行混合、结构感知输入变形、LLM‑辅助 IR 优化 |
| **密码学与隐私实现** | 3（[3],[6],[15]） | GPU 加速同态加密 CKKS、卡片密码学-循环等价、代码水印对抗模糊/混淆 |
| **系统/协议性能** | 2（[8],[10]） | DAG‑BFT 共识实现解析、IoMT 端侧 DDoS 检测轻量化 |
| **合规 & 威胁情报** | 2（[11],[12]） | 早期流量发现度量、美国银行多层隐私政策分析 |
| **其它** | 0 | — |

可以看到 **LLM 与联邦学习** 成为当日最热的两大交叉方向，分别聚焦 **“模型安全”** 与 **“分布式协同学习的隐私/对抗”**；与此同时，**模糊测试+符号执行的协同** 仍是提升实际漏洞挖掘效率的关键技术；在**密码学实现层面**，GPU 加速同态加密与卡片密码学的组合展现了对“后量子安全”和“可解释性”需求的关注。

---

## 二、代表性工作细分

### 1. 大模型在安全中的新角色与风险

| 论文 | 核心贡献 | 方法/技术亮点 | 任务场景 / 实验 |
|------|----------|----------------|------------------|
| **[1] Large Language Models for Network Intrusion Detection Systems** | 首次系统化阐释 LLM 在 **网络入侵检测系统（NIDS）** 中的 **认知** 与 **解释** 能力，提出 **Intelligent NIDS → Cognitive NIDS** 的演进路线。 | - 将 LLM 设为 **Processor / Detector / Explainer** 三位一体的管线组件。<br>- 引入 **LLM‑centered Controller** 负责工作流调度、工具协同与性能优化。 | 描述了传统机器学习/深度学习 NIDS 缺乏上下文与可解释性的问题，并用案例说明 LLM 能在结构化与非结构化安全日志上进行语义推理与自动化响应。 |
| **[7] LIFT: Automating Symbolic Execution Optimization with Large Language Models for AI Networks** | 将 **LLM** 直接用于 **IR（中间表示）** 的自动化简化，显著提升 **分布式 AI 系统** 中动态符号执行的可扩展性。 | - 两阶段框架：**IR 分析 & 优化**（LLM 生成等价但更紧凑的 IR）+ **符号执行 & 验证**。<br>- 在 **bigtest** 与 **random** 基准上分别实现 **53.5%** 与 **10.24%** 的执行时间缩减。 | 实验覆盖真实二进制文件，统计了 IR 语句、指令、临时变量的削减量，验证了功能等价性（语义检查）而未牺牲检测覆盖率。 |
| **[9] The Hidden Threat in Plain Text: Attacking RAG Data Loaders** | 揭露 **检索增强生成（RAG）** 流水线在 **文档加载阶段** 的 **隐蔽投毒** 风险，提供 **9 类攻击** 与 **19 种注入手段**。 | - 设计 **Content Obfuscation** 与 **Content Injection** 两类新攻击向量（针对 DOCX、HTML、PDF）。<br>- 自动化工具在 **5 大流行数据加载器** 上实现 **74.4%** 成功率。 | 在六个端到端 RAG 系统（包括 NotebookLM、OpenAI Assistants）上验证，攻击能够绕过常规过滤，导致生成内容被恶意篡改。 |
| **[17] Attacker's Noise Can Manipulate Your Audio‑based LLM in the Real World** | 实证 **音频大模型（ALLM）**（如 **Qwen2‑Audio**）对 **对抗性噪声** 的极端脆弱性：可诱导唤醒词、触发错误指令或降低响应质量。 | - 通过 **隐蔽音频扰动** 实现目标行为触发；<br>- 噪声可在 **空中** 传播，影响旁听用户。 | 攻击在真实房间环境中得到验证，并探讨了 **可迁移性** 与潜在防御方向（噪声检测、声学指纹等）。 |
| **[19] Evaluating the Critical Risks of Amazon's Nova Premier under the Frontier Model Safety Framework** | 首次对 **Amazon Nova Premier**（多模态、1M‑token 上下文）进行 **Frontier Model Safety Framework** 的系统化评估，覆盖 **CBRN、网络攻击、AI 研发** 三大高危场景。 | - 结合 **自动化基准、专家红队、提升实验** 三管齐下的评估方法。<br>- 结论认为模型符合 **2025 Paris AI Safety Summit** 的公开发布阈值。 | 实验使用大量真实与合成危害案例，给出安全风险量化指标，为后续模型治理提供基准。 |

**统一解读**：LLM 正从 “工具” 逐步演化为 “安全主体”。一方面（[1],[7]），它们被用于提升检测系统的 **认知推理** 与 **执行效率**；另一方面（[9],[17],[19]），LLM 本身或其上下游组件暴露出 **输入链路**、**音频信号**、**多模态推理** 的新型攻击面。整体趋势是 **“模型即攻击面”** 与 **“模型即防御工具”** 的并行发展。

---

### 2. 联邦学习（FL）中的隐私、后门与投毒

| 论文 | 核心贡献 | 方法/技术亮点 | 实验/评估 |
|------|----------|----------------|----------|
| **[2] Efficient Unlearning with Privacy Guarantees (EUPG)** | 提出 **EUPG** 框架，使 **机器忘记**（unlearning）在 **k‑匿名** 与 **ε‑差分隐私** 保护下既 **高效** 又 **可证明**。 | - 预训练阶段使用已有隐私模型；<br>- “高效忘记” 直接继承隐私模型的忘记保证，无需完整再训练。 | 四个异构数据集实验表明，EUPG 在 **效用** 与 **忘记效果** 上接近 **精确忘记** 方法，同时显著降低计算/存储开销。 |
| **[5] BackFed: An Efficient & Standardized Benchmark Suite for Backdoor Attacks in Federated Learning** | 构建 **BackFed** 基准，统一 **攻击/防御** 评测流程并逼近真实 FL 部署。 | - 统一 **威胁模型**、**数据集/模型**、**时间/计算约束**。<br>- 揭露多篇公开代码存在的 **语义 bug**，导致性能被人为夸大。 | 在三类数据集（视觉、文本、时序）与三种网络结构上评测，发现多数现有后门攻击在 **时间约束** 下难以实现，防御往往导致 **显著准确率下降** 或 **聚合开销**。 |
| **[16] PROTEAN: Federated Intrusion Detection in Non‑IID Environments through Prototype‑Based Knowledge Sharing** | 通过 **原型学习（Prototype Learning）** 在 FL 环境中共享 **攻击类原型**，缓解 **非独立同分布（non‑IID）** 带来的检测性能退化。 | - 参与方仅交换 **类原型向量** 而非完整模型，降低泄露风险。<br>- 兼容 **IIoT** 与 **5G** 安全数据。 | 在两个真实的 **工业物联网** 与 **5G** 入侵检测数据集上，验证了在高度非 IID 情形下 **检测精度提升 4‑9%**，且隐私泄露可控。 |
| **[18] Spattack: Subgroup Poisoning Attacks on Federated Recommender Systems** | 首次针对 **联邦推荐系统** 中的 **子群体** 进行 **投毒**（subgroup poisoning），实现对特定用户群的精准推荐操控。 | - **Approximate‑and‑Promote** 流程：用 **对比学习** 拉开子群嵌入距离；<br>- **聚类扩充** 与 **自适应权重** 平衡目标/非目标影响。 | 在三大真实推荐数据集上，使用 **0.1%** 恶意用户即可显著提升目标子群对目标商品的点击率，且对整体推荐性能影响微乎其微。 |
| **[20] Q‑Detection: A Quantum‑Classical Hybrid Poisoning Attack Detection Method** | 将 **量子计算** 引入 **数据投毒检测**，提出 **Q‑Detection** 与 **Q‑WAN**（量子加速的加权邻接网络）组合，实现 **20%+** 的理论加速。 | - **量子模拟**（Qiskit、Cirq 等）完成特征映射与相似度计算。<br>- 与经典基线比较，在 **标签篡改** 与 **后门** 两类攻击上均取得 **显著精度提升**。 | 实验在多种模拟平台上验证，量子‑经典混合方案在 **检测速率** 与 **资源消耗** 上均优于最先进的纯经典方法。 |

**统一解读**：该方向的趋势是 **“安全与隐私的算法同构”**——通过 **隐私模型**（差分隐私、k‑匿名）实现 **可验证删除**，通过 **原型共享** 与 **子群投毒** 刻画 **非 IID 场景** 的真实威胁；同时 **量子计算** 被尝试用于提升 **检测效率**，预示未来 **硬件层面的安全加速** 可能成为新方向。

---

### 3. 模糊测试 / 符号执行的协同提升

| 论文 | 核心贡献 | 方法亮点 | 实验结果 |
|------|----------|----------|----------|
| **[4] Hybrid Approach to Directed Fuzzing** | 将 **目标导向灰盒模糊测试** 与 **动态符号执行** 融合，提出 **Sydr‑Fuzz** 框架并实现 **种子调度** 与 **目标相关兴趣度** 的新算法。 | - 基于 **目标相关覆盖度 + 有趣度** 的种子排序；<br>- 在 **LibAFL‑DiFuzz** 与 **Sydr** 上实现混合。 | 与 **AFLGo、BEACON、WAFLGo、WindRanger、FishFuzz、Prospector** 对比，3/7 示例提升 **最高 1.86×**，对比纯 LibAFL‑DiFuzz 也有显著增益。 |
| **[13] FrameShift: Learning to Resize Fuzzer Inputs Without Breaking Them** | 通过 **结构感知的字段关联检测** 防止 **frameshift（帧移）变异**，显著提升覆盖率。 | - 轻量级实现，无需额外插桩，只依据 **coverage feedback** 推断字段关系。<br>- 集成至 **AFL++** 与 **LibAFL**。 | 12+ CPU‑year 大规模评估显示，覆盖率提升 **最高 >50%**，且在 **Rust、Python** 目标上同样有效。 |
| **[7] LIFT** (已在 LLM 部分列出) | 用 **LLM** 自动优化 **IR**，间接提升 **符号执行** 的规模和速度。 | - LLM 直接生成功能等价的 **更紧凑 IR**，减少符号执行路径数。 | 在真实二进制上实现 **最多 53.5%** 的执行时间缩减。 |

**统一解读**：**“结构感知 + 智能优化”** 成为提升模糊测试/符号执行效率的两大关键手段。**Hybrid** 方法通过 **symbolic‑guided seed selection** 解决硬约束难题，**FrameShift** 通过 **自动化结构学习** 防止无效变异，而 **LLM** 则在 **IR 级别** 提供了 **语义等价压缩**，三者形成互补生态。

---

### 4. 密码学实现与代码安全

| 论文 | 核心贡献 | 技术亮点 | 评测 |
|------|----------|----------|------|
| **[3] FIDESlib: A Fully‑Fledged Open‑Source FHE Library for Efficient CKKS on GPUs** | 首个 **GPU‑加速 CKKS** 开源库，兼容 **OpenFHE** 客户端，提供 **全套 CKKS 原语（包括 bootstrapping）** 的高效实现。 | - 重度优化的 **GPU kernels**；<br>- 支持 **多 GPU** 扩展；<br>- 完整基准与测试套件。 | 在多类 GPU 上相较于 **AVX‑Optimized OpenFHE** 提升 **≥70×**（bootstrapping），整体吞吐量与伸缩性均优于现有 **Phantom**。 |
| **[6] Cyclic Equalizability of Words and Its Application to Card‑Based Cryptography** | 将 **循环等价（cyclic equalizability）** 与 **卡片密码学** 联系，证明 **等长、等 Hamming weight 的二元词必能循环等价**。 | - 给出 **simultaneous insertion** 操作的形式化；<br>- 将该性质用于 **信息擦除** 与 **单切全开协议**。 | 通过理论证明展示了在 **物理卡片** 环境下实现 **无信息泄露** 的新路径，对 **硬件密码学** 有潜
