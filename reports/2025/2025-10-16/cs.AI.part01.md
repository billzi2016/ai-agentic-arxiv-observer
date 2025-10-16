# 2025-10-16 · cs.AI · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑10‑16 cs.AI 日度研究动态报告  

**数据来源**：本报告基于 arXiv 当日（2025‑10‑16）cs.AI 分类下的 49 篇论文标题与摘要，严格按原文信息撰写、未加入任何推测或捏造。  

---

## Ⅰ 热点方向概览  

| 序号 | 主题 | 涉及论文（标题） |
|------|------|-------------------|
| 1 | **LLM Agent 体系的安全、对齐与自我改进** | 4、8、9、10、11、14、16、17、20、21、28、30、31、33、35、36、37、40 |
| 2 | **评测基准与可靠性度量** | 5、7、20、31、40、42、45、48 |
| 3 | **多模态 / 领域特化的 LLM 应用** | 1、3、12、13、18、22、23、24、27、38、49 |
| 4 | **奖励函数、强化学习与自监督训练** | 2、6、29、32、33、34、41 |
| 5 | **模型合并与参数空间治理** | 12、26、31 |
| 6 | **系统化的安全/隐私/伦理防护** | 8、9、18、21、24、28、35 |
| 7 | **工业/工程化任务的 AI 化** | 15、46、47、48、49 |

> **总体趋势**  
1. **“LLM → Agent”** 正在从单一模型调用工具向**多代理协同、闭环自我改进**演进；同时，**安全/对齐** 仍是最迫切的制约点。  
2. **评测基准** 正在从单一静态题库向**实时、动态、多任务、层次化**的方向迁移，以捕捉真实系统的复杂度。  
3. **安全防护技术** 从“后置过滤”向**权重子空间分解、子空间投影、黑板/灰箱框架**等更细粒度的机制渗透。  
4. **模型合并** 与 **跨模态知识迁移**（如 Math LLM → MLLM）正尝试 **无调参、子空间映射** 的轻量化路径。  
5. **工业落地**（医疗、金融、制造、建筑）呈现**数据质量、治理、可解释性**的三大瓶颈，研究多聚焦**系统化治理框架**与**端到端机器学习流水线**的可部署化。

下面对每个主题进行深入解读，并逐篇给出核心贡献、方法要点、实验设置与关键发现。

---

## Ⅱ 代表性工作与细分分析  

### 1️⃣ LLM Agent 体系的安全、对齐与自我改进  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务场景/实验 | 关键结论 |
|------|----------|----------|----------|----------------|----------|
| **[4]** | *Echoes of Human Malice in Agents: Benchmarking LLMs for Multi‑Turn Online Harassment Attacks* | 首个**多轮**网络骚扰攻击基准（Online Harassment Agentic Benchmark），并给出三类 **jailbreak** 方法（记忆、规划、微调） | 基于重复博弈的多代理（harasser / victim）模拟；混合定量‑定性评估 | LLaMA‑3.1‑8B‑Instruct 与 Gemini‑2.0‑flash 两大模型；攻击成功率 95‑99%，拒答率降至 1‑2% | 多轮、理论驱动的攻击极易突破现有安全防护，尤其在 **Insult/Flaming** 类别表现最差；提示安全对齐需兼顾长期对话记忆。 |
| **[8]** | *A Guardrail for Safety Preservation: When Safety‑Sensitive Subspace Meets Harmful‑Resistant Null‑Space* | 提出 **GuardSpace**：在微调时将权重分解为安全子空间（冻结）与有害子空间（低秩适配），并使用 **null‑space 投影** 防止有害生成 | 协方差预处理的奇异值分解 + 低秩适配器；安全子空间锁定原有拒绝行为 | Llama‑2‑7B‑Chat 在 GSM8K 微调后，安全得分从 14.4% 降至 3.6%，准确率提升 2% | 子空间分离能够在不牺牲下游性能的前提下显著抑制有害输出。 |
| **[9]** | *Terrarium: Revisiting the Blackboard for Multi‑Agent Safety, Privacy, and Security Studies* | 将 **黑板（Blackboard）** 架构复活，用于**LLM‑MAS**的安全/隐私/攻击评测平台 | 可配置的模块化黑板、攻击向量（误配、恶意代理、通信劫持、数据投毒） | 三种协作场景 + 四种攻击示例，展示框架可快速原型化 | 为后续 **多代理安全** 研究提供统一实验基准与复现工具。 |
| **[10]** | *Metacognitive Self‑Correction for Multi‑Agent System via Prototype‑Guided Next‑Execution Reconstruction* | **MASC**：在多代理执行链中实时检测异常步骤并触发纠正 | 两阶段异常得分：① 预测下一个步骤嵌入的 **Next‑Execution Reconstruction**；② **Prototype‑Guided** 正常步嵌入先验 | Who&When 基准上 AUC‑ROC 提升 8.47%；在多种 MAS 框架中均有端到端提升 | 元认知监控＋原型引导能显著降低错误传播，开辟 **内部自检** 的新方向。 |
| **[11]** | *AI for Service: Proactive Assistance with AI Glasses* | 将 **AI Agent** 迁移至 **AI 眼镜**，实现 **主动服务**（Proactive） | Alpha‑Service 五层架构（感知、调度、算术逻辑、记忆、输出）；基于 egocentric 视频的服务机会检测 | 案例：Blackjack 辅助、博物馆导览、购物试穿 | 证明在边缘硬件上实现 **感知‑推理‑执行** 的闭环是可行的，开启 **可穿戴主动 AI** 的实践路径。 |
| **[13]** | *Hi‑Agent: Hierarchical Vision‑Language Agents for Mobile Device Control* | **层级 V‑L 代理**：高层推理 → 低层动作，联合优化 | 将多步决策分解为 **子目标**，提出 **foresight advantage** 反馈低层执行信息 | Android‑in‑the‑Wild (AitW) 上 87.9% 成功率，远超 AppAgent/Filtered BC/DigiRL；在 ScreenSpot‑v2 上零样本表现亦佳 | 层级结构与 **critic‑free** 联合训练显著缓解路径爆炸问题，是移动端任务的标杆。 |
| **[14]** | *IMAGINE: Integrating Multi‑Agent System into One Model for Complex Reasoning and Planning* | **MAS→单模型** 的统一框架，使用 **端到端** 训练把 MAS 的结构化推理压缩进一个小模型 | 通过 **模拟 MAS 交互轨迹** 生成训练数据，单模型（Qwen3‑8B‑Instruct）在 TravelPlanner 上从 40% 提升至 82.7% | 证明 **小模型** 只要得到 MAS 轨迹的“压缩”，即可超越原始 MAS。 |
| **[16]** | *Helmsman: Autonomous Synthesis of Federated Learning Systems via Collaborative LLM Agents* | 用 **多代理** 自动从高层需求生成 **联邦学习（FL）系统** 完整代码与配置 | 三阶段：人‑机规划 → 模块化代码生成 → 沙箱评估/迭代；新增 **AgentFL‑Bench** 评测 16 项 FL 任务 | 生成的系统在多数任务上优于手工基准，验证了 **LLM‑驱动系统工程** 的可行性。 |
| **[17]** | *JSPLIT: A Taxonomy‑based Solution for Prompt Bloating in Model Context Protocol* | 解决 **MCP**（Model Context Protocol）中 **工具列表膨胀** 的问题 | 将工具组织为层次 taxonomy，依据用户查询动态筛选子集 | 实验显示在工具数大幅增长时，prompt 长度显著下降且任务成功率提升 | 为 **大规模工具调用** 场景提供 **轻量化 prompt 管理** 方案。 |
| **[20]** | *ColorBench: Benchmarking Mobile Agents with Graph‑Structured Framework for Complex Long‑Horizon Tasks* | 用 **图结构** 捕获真实设备交互的有限状态，提供 **静态仿真** 的动态测试 | 175 项跨 App 长任务（平均 13 步），每任务至少两条正确路径与若干错误路径 | 对现有移动代理进行细粒度错误分析，提出改进方向 | 把 **多解** 与 **子任务完成率** 纳入评测，弥补传统单路径基准的不足。 |
| **[21]** | *Beyond “Hallucinations”: A Framework for Stable Human‑AI Reasoning* | 提出 **Rose‑Frame** 认知‑哲学框架，定位 **人‑机器交互** 中的系统性误区（地图‑实物、直觉‑推理、冲突‑确认） | 通过 **解释性提示**、**反思式 prompt**、**结构化分歧** 抑制错误传播 | 在多个对话任务中验证：加入 Rose‑Frame 指导后，错误率显著下降 | 强调 **交互层面** 的安全/可靠性，超越单纯模型对齐。 |
| **[28]** | *ToolPRM: Fine‑Grained Inference Scaling of Structured Outputs for Function Calling* | 为 **LLM 的函数调用** 提出 **细粒度 beam search + 过程奖励模型（ToolPRM）** | 构建 **函数遮蔽 → 步内标注** 数据集，用奖励模型评估每一步函数名称/参数 | 在多项函数调用基准上提升生成准确率，并证明 “早期 JSON 错误不可恢复”。 | 为 **结构化输出** 的可伸缩推理提供新思路。 |
| **[30]** | *Agentic NL2SQL to Reduce Computational Costs* | **Datalake Agent**：通过交互循环让 LLM 只请求必要的元信息，显著压缩 NL2SQL 的 token 用量 | 循环式 **查询‑信息检索‑答案生成** 框架 | 在 23 个数据库 100 任务上，token 使用率最高降 87%，性能保持竞争力 | 为 **大规模数据库查询** 场景提供成本‑效率平衡方案。 |
| **[31]** | *RoboGPT‑R1: Enhancing Robot Planning with Reinforcement Learning* | 机器人指令规划的两阶段微调：先 **监督学习** 获得基础知识，再 **RL** 解决长视角、空间推理缺陷 | 采用基于 **Qwen2.5‑VL‑3B** 的视觉‑语言模型，设计规则奖励兼顾长程与动作约束 | 在 EmbodiedBench 上相对 GPT‑4o‑mini 提升 21.33%，对比 Qwen2.5‑VL‑7B 超 20% | 证明 **小规模 VL‑LLM + RL** 足以在真实机器人任务中超越更大模型。 |
| **[33]** | *Where to Search: Measure the Prior‑Structured Search Space of LLM Agents* | 给出 **LLM‑驱动迭代搜索** 的形式化理论，提出 **可达性困难度（reachability difficulty）** 衡量 | 将代理视为模糊关系算子，构建 **覆盖生成函数**；提供可检验推论 | 用两种实例验证理论可操作性 | 为 **搜索空间度量** 提供第一套系统化工具，帮助评估**先验‑引导搜索** 的有效性。 |
| **[35]** | *The Gatekeeper Knows Enough* | **Gatekeeper Protocol**：把代理的状态抽象为 **低保真 latent state**，仅在需要时请求高保真上下文，统一 JSON 交互协议 | 在 **Sage**（代码开发）中实现，显著降低 token 消耗、提升可靠性 | 在软件开发任务中对比传统 LLM 交互，模型失误率下降，计算效率提升 | 为 **大型系统（代码、文档）** 的 **状态同步** 提供通用、可扩展的协议框架。 |
| **[36]** | *Mapping Smarter, Not Harder: A Test‑Time Reinforcement Learning Agent That Improves Without Labels or Model Updates* | **RL‑agent** 在推理阶段自我迭代：先检测低置信度映射，再通过 **网络搜索** 获得外部证据，循环提升映射准确率 | 在 Microsoft Defender for Endpoint 日志映射实验中，3 轮后准确率从 56.4% → 93.94% | 证实 **零标注、零模型更新** 的 RL 循环能显著提升工业级 schema mapping。 |
| **[37]** | *Budget‑aware Test‑time Scaling via Discriminative Verification* | 引入 **判别式验证**（discriminative verifier）+ **自一致性** 的混合方案，提升 **测试时放大** 效率 | 在固定算力预算下，在 AIME2025 上比生成式验证高 15.3% 准确率 | 证明 **判别式+自一致** 能在算力受限场景下实现更好 **质量‑成本** 平衡。 |
| **[40]** | *GroundedPRM: Tree‑Guided and Fidelity‑Aware Process Reward Modeling for Step‑Level Reasoning* | **GroundedPRM**：使用 **蒙特卡罗树搜索 (
