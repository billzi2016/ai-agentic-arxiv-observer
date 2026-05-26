# 2026-05-26 · cs.AI · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑26  cs.AI 研究动态报告  

（本报告严格依据 79 篇论文的标题与摘要撰写，所有专有名词、模型/数据集/方法名称均保持原文英文，未作任何捏造或推断。为帮助非专业读者，报告在每个技术块后均加入简要的科普说明。）  

---

## 一、当日热点方向概览  

| 热点方向 | 关键技术／方法 | 代表性论文（编号） |
|----------|----------------|-------------------|
| **① 交互式 LLM 代理与强化学习** | Calibrated Interactive RL、统一的多智能体 RL 框架、步骤感知的在线偏好蒸馏、噪声环境下的鲁棒训练 | 1、11、41、46、57、67 |
| **② 大规模 Mixture‑of‑Experts（MoE）语言模型** | MiniMax‑M2 系列、Laguna 系列、零/低激活量化、窗口‑FIFO 调度 | 3、65 |
| **③ 法律/合规 AI 的可信推理** | 法律‑relevance‑sensitive 评估、LexGuard 对抗多智能体框架、N2I‑RAG 法律指标计算、Maat 竞争法研究助理 | 4、27、50 |
| **④ 多模态/专业领域大模型** | Polymer‑Fusion 多模态基座、BatteryMFormer 电池衰减预测、KG‑增强的实体链接（LELA）、KG‑负采样（KMAS） | 5、34、30、33 |
| **⑤ 移动端 GUI 代理与视觉‑语言模型** | MobileExplorer 在线探索、HyperTrack 大规模 GUI 任务集、FAST‑GOAL 长文本对齐、Scaling‑Benchmark for VLM agents | 6、39、9、40 |
| **⑥ 检索增强生成（RAG）与记忆体系** | MemFail 失效模式诊断、LexGuard 形式化约束、DualGraph 语义＋符号检索、CRM 归因盲点、ICL‑style 记忆评估 | 13、44、19、18、14 |
| **⑦ 模型安全、可控性与对齐漏洞** | Alignment‑tampering、AF（Alignment‑Faking）解析、拒绝控制‑CoT 交叉、可控性基准 ControlBench、工具协同鲁棒性 | 52、68、18、38、64 |
| **⑧ 评估基准与数据集建设** | LiveK12Bench、VitaBench 2.0、SCQA 供应链查询基准、DynaSchedBench 动态调度基准、ICCU 持续机器忘记 | 20、42、23、56、40 |
| **⑨ 任务规划、工具协同与自动化** | AGORA 代理‑无推理压缩、LexGuard 形式化求解、GRPO‑based 工具协同学习、MUSE‑Autoskill 技能循环、PEAM 参数化记忆 | 8、14、41、54、76 |
| **⑩ 低比特量化与高效推理** | Tail‑Aware HiFloat4、W4A4 量化、LaneRoPE 多序列协同生成 | 10、59 |

上述方向之间往往交叉，例如 **RL + 工具**、**多模态 + 实体链接**、**安全 + 可控性**，形成了当日研究的主线。

---

## 二、代表性工作细分（按方向组织）

### 1️⃣ 交互式 LLM 代理与强化学习  

| 编号 | 论文标题 | 主要贡献 / 方法 | 任务场景 |
|------|----------|----------------|----------|
| **1** | *From Static Context to Calibrated Interactive RL* | 理论证明“上下文分布漂移”在多轮对话中呈二次叠加；提出 **Calibrated Interactive RL**，通过 **simulator alignment** 将模拟器校准至真实对话行为，显著缓解漂移；实验覆盖多任务对话，达到 SOTA。 | 多轮对话机器人 |
| **11** | *UnityMAS‑O* | 为 **LLM‑based 多智能体系统** 构建统一的 RL 优化框架，抽象 **角色、轨迹、奖励、模型映射** 四大对象；实现 **Ray‑based star‑topology** 分布式 PPO，支持角色共享/分离、细粒度奖励。 | 检索增强 QA、迭代搜索、代码生成 |
| **41** | *StepOPSD* | 设计 **step‑aware 在线偏好蒸馏**：将轨迹切分为步骤级片段，以 Hindsight‑rich teacher 重新打分，转化为优势信号进行 GRPO 更新；在 ALFWorld、Search‑QA 等任务上提升 2‑5% 并降低延迟。 | 多轮交互式代理（导航、问答） |
| **46** | *Learning to Act under Noise* | 将 **用户噪声** 与 **工具噪声** 注入训练 Rollout，采用 **噪声递增**  curriculum；在真实手机、机器人等噪声环境下显著提升鲁棒性。 | 通用交互式代理 |
| **57** | *Why LLMs Fail at Causal Discovery and How Interventional Agents Escape* | 证明 **监督/偏好学习** 无法区分因果图（kernel obstruction）；提出 **A‑CBO**：冻结 LLM 充当干预查询的 oracle，外部贝叶斯循环进行因果搜索，保留 LLM 参数不变。 | 因果发现（结构推理） |
| **67** | *Intelligence as Managed Autonomy* | 构建 **SMARt 四层模型**（Stable→Meta‑cognitive→Assisted→Regulated），使用受控 Petri Net 实现 **漂移检测 → 暂停 → 恢复 → 交出控制** 的完整治理框架。 | 泛化的智能体安全治理 |
| **69** | *Cross‑Entropy Games and Frost Training* | 将 **Cross‑Entropy Games**（LLM‑as‑judge）奖励的梯度信息用于 **Frost Training**，在 GRPO 中加入 embedding‑space 梯度，提升 best‑of‑k 分数并加速收敛。 | 对话/生成对抗任务 |

> **科普**：强化学习（RL）让模型在与环境交互时通过试错获得更好策略。这里的“交互式 RL”指的是在对话或工具使用等真实交互过程中训练模型，而不是仅在离线日志上学习。通过引入噪声、步骤级奖励或因果干预等手段，科研者正努力让模型在复杂、连续的现实任务中更加稳健和可控。

---

### 2️⃣ 大规模 Mixture‑of‑Experts（MoE）语言模型  

| 编号 | 论文标题 | 关键创新点 |
|------|----------|------------|
| **3** | *The MiniMax‑M2 Series* | MoE 结构 **仅激活 9.8B 参数**（总 229.9B），采用 **agent‑driven 数据管线、Forge RL 系统、窗口‑FIFO 调度、前缀‑树合并**，实现 **自进化调试（M2.7）**；在编码、搜索、办公任务上达到前沿水平。 |
| **65** | *Laguna M.1/XS.2 Technical Report* | 透露 **两套 MoE 模型**（M.1：225.8B / 23.4B 激活；XS.2：33.4B / 3B 激活），并系统化 **Model Factory**（数据‑训练‑评估‑量化流水线），在 SWE‑bench、Terminal‑Bench 等代理编码基准上与同等级开源模型竞争。 |
| **10** | *Tail‑Aware HiFloat4* | 将 **HiFloat4** W4A4 低位量化与 **activation‑tail‑aware** 百分位校准相结合，在 **Wan2.2** 文本‑视频生成模型上实现高效部署。 |

> **科普**：MoE 通过“专家网络”只激活部分子模型，能够在保持极高容量的同时降低推理算力。MiniMax‑M2 与 Laguna 系列展示了 **“小激活‑大能力”** 的可行路径，并配套了专用的训练/调度系统。

---

### 3️⃣ 法律与合规 AI  

| 编号 | 论文标题 | 贡献要点 |
|------|----------|----------|
| **4** | *Which Changes Matter? Towards Trustworthy Legal AI* | 提出 **legal‑relevance‑sensitive evaluation**（应变/不应变），发现现有法律 LLM 对不相关扰动过度敏感；构建 **LexGuard**：多智能体对抗框架，将法规形式化为 SMT 约束，利用对抗代理抽取冲突事实‑法规对，显著提升法律推理稳健性。 |
| **27** | *From Norms to Indicators (N2I‑RAG)* | 研发 **N2I‑RAG**：检索‑增强‑生成管线，把规范文本转化为可执行约束，自动产出 **法律指标** 并提供可追溯解释；在法国海洋环境法语料上表现领先。 |
| **50** | *Maat: The Agentic Legal Research Assistant for Competition Protection* | 基于 **ReAct** 框架的多工具代理，专注 **竞争法** 研究；实现 **RAG+官方引用+网页补充**，在案例任务上超越所有基线。 |
| **31** | *Generating Robust Portfolios of Optimization Models using Large Language Models* | 虽非法律，但提供 **LLM‑生成多模型组合** 的理论保证，可用于 **法律模型** 的多方案选取与风险控制。 |

> **科普**：法律 AI 要求 **“只对重要变动做出反应”**。上述工作通过 **形式化法规、对抗抽取、指标化输出**，让模型在判例检索、法规解释甚至监管指标生成时更可靠、可审计。

---

### 4️⃣ 多模态/专业领域大模型  

| 编号 | 论文标题 | 主要技术 |
|------|----------|----------|
| **5** | *PolyFusionAgent* | **PolyFusion** 多模态聚合（序列、拓扑、3D、指纹），统一潜在空间，实现 **聚合属性预测** 与 **属性条件生成**；配套 **PolyAgent** 自动检索文献、闭环设计。 |
| **34** | *BatteryMFormer* | **多层 Transformer**：条件感知解码器、元衰减模式记忆、双视图编码器，专门捕捉 **SOC‑局部变动**，在四大电池数据集上显著提升全寿命预测。 |
| **33** | *Boosting Knowledge Graph Foundation Models via Enhanced Negative Sampling* | **KMAS** 动态负采样，根据实时关系嵌入生成硬负例，并对硬负比例进行线性递增‑递减调度，提升多种 KG‑FM 的零样本补全能力。 |
| **45** | *The Compressive Knowledge Graph Hypothesis* | 系统实验表明 **紧凑子图**（top‑k）即可提供与全 KG 相近的科研假设生成信息，验证 **KG 冗余可压缩** 的假设。 |
| **30** | *LELA* | 基于 LLM 的 **实体链接** 框架，加入 **零 shot NER**，实现端到端可跨域使用的 Python 库。 |
| **35** | *Traceable Knowledge Graph Reasoning for Industrial VOCs* | 构建 **Neo4j** 知识图谱（27k 节点），结合 **Chat‑ISV** 多智能体检索‑生成系统，实现高精度、可追溯的钢铁行业 VOC 决策支持。 |

> **科普**：这些工作把
