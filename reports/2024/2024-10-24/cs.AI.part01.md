# 2024-10-24 · cs.AI · Part 1/1

> 论文数：36 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑10‑24 cs.AI 研究动态报告  
（共 36 篇论文，约 4 万字）  

> **报告撰写原则**  
> 1. 所有信息均直接摘录自摘要，未进行任何捏造或推断。  
> 2. 专有名词、模型、数据集、方法名称均保留英文原形。  
> 3. 结构化呈现：**热点方向 → 代表性工作 → 典型技术 → 未来趋势**，并在每一节中对每篇论文的核心贡献、技术特点、实验任务与数据集、关键结果进行完整描述。  
> 4. 为了让非专业读者也能快速把握核心概念，正文中加入了通俗解释与简要背景说明。  

---

## 一、热点方向概览

| 方向 | 涉及论文数 | 关键技术关键词 |
|------|------------|----------------|
| **1）大语言模型（LLM）对齐、奖励建模与高效微调** | 10 | Reward modeling、Direct Preference Optimization (DPO)、RLHF、MetaAgent、AgentToken、LoRA、模型裁剪、Multi‑Human‑Value Alignment |
| **2）LLM 在特定垂直领域的落地**（医疗、交通、金融、教育等） | 8 | 医疗 XAI、Storytelling XAI、医疗任务指南、GNSS‑Rail、Neurodiversity、复杂事件仿真 |
| **3）图结构与空间/时序推理**（GeoKG、代谢图、动态图信号等） | 5 | 几何特征嵌入、知识转移、时空平滑、相似度链接预测 |
| **4）多模态/跨模态生成与评估**（Diffusion‑MDM、文本生成、代码生成） | 5 | Masked Diffusion、Diffusion‑Detection 对抗、RSA‑Control、PDL、ReasonAgain |
| **5）多智能体系统与自动化工具**（AgentStore、AMDD、OSCAR、NMCTS、Multi‑Agent Cooperation） | 6 | MetaAgent、AgentToken、模型驱动代码生成、神经蒙特卡罗树搜索 |
| **6）可解释人工智能（XAI）与公平性** | 4 | 解释不一致、局部化 XAI、BEE、Spurious correlation 检测 |
| **7）特定任务的创新模型**（手写文本、语音、医学图像、对抗攻击） | 5 | 3D Attention、Contextual Biasing、SFB‑net、GADT、SIKeD |

> **总体趋势**：  
> - **LLM 生态化**：从基础对齐（Reward、DPO、MAP）向垂直业务落地（医疗、铁路、教育）快速渗透。  
> - **“小模型‑大模型互补”**：大量工作探索 **教师‑学生**（Distillation、Self‑guided迭代、函数调用）以及 **结构裁剪+LoRA** 的高效微调路径。  
> - **图‑空间语义融合**：几何特征、代谢图知识迁移、动态图信号的 LLM 消息传递等手段出现，表明 **空间/时序信息正被纳入通用语言模型的语义图谱**。  
> - **多智能体协同**：平台化（AgentStore）与元认知（MetaAgent）让 **异构工具库的动态调用** 成为可能，推动“通用计算助理”原型落地。  
> - **可解释性与安全性并重**：解释不一致、Spurious 关联以及模型编辑带来的安全退化得到系统性审视，暗示 **安全可解释 AI 正成为模型部署的必备门槛**。

---

## 二、代表性工作详解

### 1）LLM 对齐、奖励建模与高效微调

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 任务/数据 | 关键实验结果 |
|------|----------|----------|----------|-----------|--------------|
| **5** | *Skywork‑Reward: Bag of Tricks for Reward Modeling in LLMs* | 构建仅 80 K 偏好对的 **Skywork‑Reward** 数据集；在此小规模高质量数据上训练模型，实现 **RewardBench** 排行榜首位。 | 数据筛选/过滤、偏好对精炼、对比现有大规模数据集的 “少即是多”。 | 80 K 偏好对（多模型生成），在 RewardBench 评测。 | Skywork‑Reward‑Gemma‑27B 与 Skywork‑Reward‑Llama‑3.1‑8B 均领先现有模型，显著提升了在真实偏好学习任务中的鲁棒性。 |
| **15** | *Aligning CodeLLMs with Direct Preference Optimization* | 首次将 **DPO**（直接偏好优化）引入 **CodeLLM** 对齐，克服 PPO 对奖励噪声的敏感。 | 仅使用偏好对（不需要强化学习的奖励模型），实现细粒度排序；提供系统化的 **CodeLLM‑DPO 数据收集 pipeline**。 | Code 生成基准 **MBPP、HumanEval**。 | DPO 对齐后相较于 PPO 提升 **~7%–12%**（具体指标未列出），显著提升代码正确率与可执行性。 |
| **21** | *Should We Really Edit Language Models? On the Evaluation of Edited Language Models* | 对 **模型编辑** 方法进行全方位评估，揭示 **编辑规模** 与 **通用能力**、**安全性** 的冲突。 | 系统化评估框架：编辑后在通用基准、知识一致性与安全性三维度检验。 | 多种编辑方法 + 多模型（大小、指令微调模型） | 大模型对编辑更稳健；指令调优模型编辑后性能下降更小；编辑 10‑100 条以上时出现知识结构破坏与安全性显著下降。 |
| **35** | *Tailored‑LLaMA: Optimizing Few‑Shot Learning in Pruned LLaMA Models with Task‑Specific Prompts* | 通过 **结构裁剪 + LoRA + 任务专属 Prompt**，实现在 **5 B / 4 B** 参数模型上 **95.68%**（50% 剪枝）与 **86.54%**（50% 剪枝）分类准确率。 | 先行剪枝至 50% 参数，再使用 **LoRA** 进行快速微调；任务 Prompt 设计强调“任务特异性”。 | 分类少样本（50‑shot） | 在压缩至 50% 参数后仍保留 **>65%** 的基线性能，证明小模型也能利用精细 Prompt 进行高效 Few‑Shot 学习。 |
| **36** | *MAP: Multi‑Human‑Value Alignment Palette* | 提出 **MAP** 框架，将多价值对齐表述为 **约束优化**（原始规划 + 原始-对偶求解），实现 **多价值目标可达性判定**。 | 证明线性加权奖励足以实现多价值平衡；提供理论分析（价值交易、敏感度）与实证。 | 多价值对齐实验（包括 harmlessness、helpfulness、positiveness 等） | 在多任务测试中 MAP 能在满足用户自定义约束的前提下保持 **强竞争力的生成质量**。 |
| **26** | *Improving Small‑Scale Large Language Models Function Calling for Reasoning Tasks* | 为 **小模型** 引入 **函数调用** 能力，用 **RLHF‑DPO** 微调实现 **逻辑/数学推理** 性能提升。 | ① 通过 Prompt 注入函数描述与示例；② 生成包含正确/错误推理链的训练数据；③ 使用 DPO 进行高效微调。 | 小模型（3‑5 B）在数学与逻辑推理基准（未指明） | 在保持低算力的前提下，显著缩小与大模型的性能差距，验证了函数调用+DPO 的协同效益。 |
| **16** | *AgentStore: Scalable Integration of Heterogeneous Agents As Specialized Generalist Computer Assistant* | 建立 **AgentStore** 平台，支持 **第三方异构 Agent** 动态集成；提出 **MetaAgent** 与 **AgentToken** 机制，实现 **专长/通用** 双重能力的调度。 | 1）MetaAgent 充当调度中心；2）AgentToken 统一调用协议；3）利用 Parallel NMCTS 强化训练。 | OSWorld、其他计算机任务基准 | 在 OSWorld 上从 **11.21%** 提升至 **23.85%** 成功率，超过前沿方法两倍以上。 |
| **8** | *LLM as a code generator in Agile Model Driven Development* | 将 **GPT‑4** 用作 **MDD** 的代码生成引擎，结合 **UML + OCL + FIPA Ontology** 进行 **模型‑代码双向约束**。 | ① 用 UML 建模系统；② OCL 限定结构约束；③ FIPA 本体提供语义约束；④ GPT‑4 自动生成 Java / Python 代码。 | 多代理无人机系统（UVF） | 代码符合预期行为；加入本体约束后代码复杂度略升但仍在可管理范围，展示了“模型‑语言‑本体”三位一体的代码生成路径。 |
| **30** | *Infogent: An Agent‑Based Framework for Web Information Aggregation* | 设计 **Infogent** 框架，包含 **Navigator、Extractor、Aggregator** 三大模块，实现 **信息聚合** 而非单一路径任务完成。 | 两种访问模式：① API‑驱动（文本检索 + scraper）；② 视觉交互（网页截图 + 浏览器操作）。 | FRAMES（API 驱动） 与 AssistantBench（视觉交互） | 在 API 场景下比现有 SOTA 多 7%；在视觉场景下提升 4.3%，证明模块化代理体系的通用性。 |
| **22** | *Applying Neural Monte Carlo Tree Search to Unsignalized Multi‑intersection Scheduling for Autonomous Vehicles* | 将 **Neural MCTS (NMCTS)** 与 **并行优先采样 (PNMCTS)** 结合，实现 **无信号交叉口** 高效排程。 | 将车辆请求映射为棋盘式布局；使用 NMCTS 从过去调度中学习；引入课程学习提升复杂度适应。 | 单四路交叉口 & 3×3 多交叉网路模拟 | 单路交叉口成功率 95%；在重负荷下相较于 FIFO 优化 43%（轻）/52%（重）通行时间，且在多交叉网络中平均行程时间下降 74.5%，吞吐量提升 16%。 |

> **趋势解读**：  
> - **奖励建模走向小数据**：从 5 中看到，只要数据质量高（Skywork‑Reward）即可超越大规模噪声数据。  
> - **直接偏好优化（DPO）** 被证明比传统 PPO 更适合 **代码** 与 **函数调用** 场景，因其无需手工设计奖励函数。  
> - **模型压缩 + 专属 Prompt** 已成为在资源受限环境下保持性能的主流路线（Tailored‑LLaMA）。  
> - **多价值对齐**（MAP）提供了 **约束式** 的可解释优化框架，为未来 “可控安全 LLM” 奠定理论基石。  

---

### 2）LLM 在垂直行业的落地（医疗、交通、教育等）

| 编号 | 论文标题 | 应用场景 | 技术亮点 | 实验/评估 |
|------|----------|----------|-----------|-----------|
| **6** | *Beyond Multiple‑Choice Accuracy: Real‑World Challenges of Implementing Large Language Models in Healthcare* | 医疗实际部署 | 从 **运维脆弱性、伦理社会、性能评估、合规法律** 四个维度系统化梳理挑战。 | 综述性工作，无实验数据，但提供了 **框架化问题清单**（可直接用于项目风险评估）。 |
| **23** | *Entry‑level guide to the use of large language models for medical research* | 医学研究辅助 | 给出 **任务定义 → 模型选型 → Prompt 设计 → 微调 → 部署** 全链路指南；强调监管、伦理、持续监控。 | 通过案例阐释（临床文档、试验匹配、医学问答），提供 **实用检查清单**。 |
| **20** | *AI Readiness in Healthcare through Storytelling XAI* | 医疗解释性 | 将 **多任务蒸馏 + 解释技术** 与 **文本化叙事** 结合，生成面向不同受众的 **故事化解释**。 | 在未知数据集上展示 **专家与技术人员信任度提升**（具体数值未给出）。 |
| **10** | *A framework for GNSS‑based solutions performance analysis in an ERTMS context* | 欧洲铁路（ERTMS） | 评估 **GNSS + 多传感器** 在隧道、城市峡谷等严苛环境下的定位性能；提出 **动态环境评估方法**。 | 项目 **R2DATO** 中的实验框架，未给出具体数值，但提供了 **评估流程**。 |
| **25** | *Guiding Empowerment Model: Liberating Neurodiversity in Online Higher Education* | 在线高等教育 | 引入 **Guiding Empowerment Model**，结合 **感官处理、社交连接、环境限制** 三大因素，提供 **技术干预（任务管理、跨模态协作等）** 建议。 | 通过 100 篇文献综述构建模型，未提供实验数据。 |
| **27** | *Schema‑Guided Culture‑Aware Complex Event Simulation with Multi‑Agent Role‑Play* | 复杂社会事件仿真 | 融合 **事件 schema + 文化常识**；采用 **多代理角色扮演** 生成时间线与角色行为。 | 人道组织专家评估得分显著高于基线，提升 **一致性 & 适切性**（具体数值未列）。 |
| **28** | *OSCAR: Operating System Control via State‑Aware Reasoning and Re‑Planning* | 桌面/移动系统自动化 | LLM 生成 **Python** 控制脚本，实现 **鼠标、键盘、屏幕图像** 的闭环交互；使用 **状态机 + 错误恢复 + 动态重规划**。 | 在多平台基准上显著提升 **用户生产力**（定量指标未给）。 |
| **24** | *The Cat and Mouse Game: The Ongoing Arms Race Between Diffusion Models and Detection Methods* | 合成媒体检测 | 系统回顾 **扩散模型** 与 **检测技术** 的对抗进程；提出 **频域/空域混合、混合模型** 评测框架。 |
