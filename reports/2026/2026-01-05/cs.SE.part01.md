# 2026-01-05 · cs.SE · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑05 cs.SE 研究动态报告**  
（共 21 篇论文，涵盖 LLM 应用、软件工程过程、可复现性、工具平台以及绿色计算等多个子方向）

---

## Ⅰ. 报告概览  

1. **整体规模**：本日共收录 21 篇论文，约 70% 直接或间接围绕 **大语言模型（LLM）** 在软件工程（SE）全链路的应用展开，显示 LLM 已从“代码生成”向 **需求分析、缺陷预测、测试、维护、能耗优化、伦理反思** 等更宽广的场景渗透。  
2. **方法趋势**：从 **单模型微调**（如 LIA）到 **人机协同**（Human‑LLM Collaboration）再到 **多代理闭环**（Agentic Testing）以及 **任务感知的跨模态融合**（TaCCS‑DFA），技术层次在逐步提升。  
3. **实验侧重点**：大多数工作提供 **大幅度的定量提升**（Hit@1、F1、准确率、能耗降低等），并且 **真实工业数据**（如 157.7k OSS 仓库、Ciena 多版本文档、Schuberg Philis 聊天机器人）成为重要验证基石。  
4. **非技术热点**：关于 **项目成功因素**（Machine Learning Canvas）和 **开源科学可复现性**（ICSE Artifacts）等过程治理的实证研究，同样受到关注，暗示软件工程社区正从“技术创新”向 “组织与方法论” 双轮驱动转型。

下面按照主题对这些工作进行系统梳理，并针对每一主题给出 **共性概括、代表性工作、创新亮点及未来关注点**。

---

## Ⅱ. 热点方向一：LLM 在软件工程全链路的深入渗透  

### 1. 共同特征  
| 特征 | 说明 |
|------|------|
| **利用 LLM 的语义理解** | 从 issue 标题/描述、需求文档、错误日志到多版本技术文档，LLM 通过“预训练知识”提供自然语言到代码/结构的映射。 |
| **细粒度微调或少量示例适配** | 如 LIA 对 DeepSeek‑R1‑Distill‑Llama‑8B 进行 **监督微调**；HLC 采用 **few‑shot Chain‑of‑Thought** 让模型快速适应项目特定缺陷概念。 |
| **对可解释性/可追溯性的关注** | Prompt Guideline 明确要报告 **prompt 版本、理由、威胁**；PerspectiveCoach 以对话形式让开发者“可审视”自己决策的伦理影响。 |
| **能耗、绿色计算成为评价维度** | 两篇文章分别从 **行业聊天机器人**（Schuberg Philis）和 **RAG 系统**（Software Improvement Group）层面评估 **能耗‑准确率‑响应时延** 的权衡。 |
| **真实工业数据或大规模公开数据集** | 例如 **157.7k OSS 项目**、**Ciena 多发布系统文档**、**BigVul/Devign/ReVeal** 漏洞数据、**WebCoderBench** 真实需求等。 |

### 2. 代表性工作与创新点  

| 编号 | 工作名称 | 任务场景 | 方法核心 | 实验亮点 |
|------|----------|----------|----------|----------|
| **[1] LIA** | 自动 Issue 分配 | 大型开源项目的缺陷指派 | 对 **DeepSeek‑R1‑Distill‑Llama‑8B** 进行 **监督微调**，直接生成开发者排序 | Hit@1 提升 **+187.8 %**（相较基模型）; 超越四种现有方法 **+211.2 %** |
| **[5] Context‑Adaptive Requirements Defect Prediction** | 需求缺陷预测（上下文自适应） | 需求文档的“弱词味道”检测 | **Human‑LLM Collaboration (HLC)**：用户给出 **标签＋解释**，模型通过 **Few‑Shot + Chain‑of‑Thought** 进行自适应学习 | 仅 **20** 条验证示例即可显著提升；在 **QuRE** 基准上 **召回率高**、超越 **BERT**|
| **[6] Reporting LLM Prompting** | Prompt 报告规范 | LLM 驱动的 SE 研究 | 两阶段实证：**文献计量**（≈300篇）+ **审稿人调研**（105人） | 发现 **版本披露、prompt 说明、威胁有效性** 三项严重缺失；提出 **必备/可选/卓越** 三层级指南 |
| **[16] AI‑Powered Debugging Assistant** | 实时调试辅助 | 编程教育 & 实际开发 | 在 IDE 中集成 **RAG + 程序切片 + 自定义启发式**，降低 LLM 调用次数，提升答案精度 | 通过 **技术评估、用户体验、课堂实验** 三层验证，展现教学潜力 |
| **[9] LLM‑Empowered Functional Safety & Security** | SDV（Software Defined Vehicle）安全/功能安全 | 自动驾驶、ADAS 系统 | 结合 **事件链模型、MDE、OCL 规则**，利用 LLM 辅助拓扑设计与事件代码分析 | 在 **CAN/VSS** 消息语义验证上提供可部署方案 |
| **[19] PerspectiveCoach** | 开发者伦理反思 | 前端 UI 设计中的边缘用户 | 对话式 LLM（可能是 GPT‑4/5）引导 **结构化视角‑Taking** 练习 | 18 位被试提升自我意识、观点广度；文本相似度显示 **多轮改写** 带来语义深度提升 |
| **[15] The Rise of Agentic Testing** | 自动化软件测试 | 微服务系统 CI/CD | **三代理闭环**：Test Generation → Execution & Analysis → Review & Optimization，使用沙箱反馈进行 **强化学习式** 迭代 | 相比单模型基线 **无效测试 ↓60 %**，覆盖率 ↑30 % |
| **[12] Question Answering for Multi‑Release Systems (QAMR)** | 多版本文档问答 | Ciena 运营环境 | 改进 **RAG**：预处理+查询改写+上下文选择 + 双 Chunking（检索/生成不同粒度） | 在公开和真实数据集上 **答案正确率 88.5 %**、检索准确率 90 %，较基线提升 **12‑16 %** |
| **[13] WebCoderBench** | Web 应用生成基准 | LLM 生成 Web 前端/后端代码 | 1,572 条真实用户需求 + **24** 细粒度指标（规则＋LLM‑as‑judge）+ **人类偏好权重** | 12 种 LLM+2种代理模型的评测显示 **无模型在所有维度均优**，为精准调优提供方向 |
| **[8] Code for Machines, Not Just Humans** | AI‑Friendly 代码度量 | 竞争编程 Python 代码库 | 采用 **LLM‑based 重构** 检测语义保持，关联 **CodeHealth**（面向人类的可维护性指标） | 发现 **CodeHealth 与 AI 重构保持率正相关**，可为组织定位 AI 低风险改动点 |
| **[17] Green LLM Techniques in Action** | LLM 能耗优化（工业聊天机器人） | 大规模客服系统 | 四种技术组合：**Small‑Large Model Collaboration（NPCC）/Prompt 优化/Quantization/Batching**，8 种变体实验 | **Prompt 优化、2‑bit 量化** 能降低至 **90 %** 能耗但牺牲精度；唯一兼顾能耗与精度的是 **模型协作 + NPCC** |
| **[18] Effectiveness of Energy‑Reduction Techniques in RAG** | RAG 系统绿色化 | 软件改进集团内部 RAG 产品 | 五种实用手段：检索阈值、嵌入维度、向量索引、BM25 S 重排等，200 h 实验 | **阈值提升 + 嵌入压缩** 在不损失准确率的前提下实现 **≤60 %** 能耗降低；其他技术虽省能但精度下降 >30 % |
| **[20] Compressed code** | 量化/蒸馏对代码令牌的影响 | LLM 代码生成的模型压缩 | **Cold‑Start 概率分析**、词表/关键字覆盖度统计、不同压缩（量化、蒸馏、规模化、微调）对 **Token 表示** 的系统评估 | 给出 **保持生成质量的压缩指南**，帮助部署资源受限的生产环境 |
| **[14] Fisher‑Guided Adaptive Multimodal Fusion** | 漏洞检测（跨模态） | 二分类代码安全 检测 | 将 **Fisher 信息** 用作任务相关性度量，构建 **TaCCS‑DFA**：在线低秩子空间估计 + **自适应门控** 融合 NCS 与 CPG | 在 **BigVul / Devign / ReVeal** 上 F1 提升 **6.3 点**，推理时延仅增 **3.4 %** |
| **[10] NQC2** | 嵌入式代码覆盖 | 裸机（bare‑metal）程序 | QEMU 插件在 **host 端** 直接抓取执行路径，无需目标代码插桩 | 与 Xilinx 方案比 **8.5×** 速度提升，兼容定制 QEMU 版本 |
| **[11] Automatic Assertion Mining** | 硬件 ABV 断言自动生成 | ASIC/FPGA 设计验证 | 综合最新 **断言矿工** 方法并进行对比评估，提出未来改进方向 | 为硬件验证社区提供 **方法全景图** 与 **研究空白** 指引 |

### 3. 趋势解读  

| 趋势 | 说明 |
|------|------|
| **从单模型到人‑机/多代理协同** | HLC、Agentic Testing、Prompt Guideline 等展示 **闭环反馈** 与 **小样本适配** 的必要性。 |
| **绿色 AI 成为实践必选** | 两篇独立能耗实验显示 **能耗‑精度平衡** 是当前部署的关键瓶颈，模型协作（Small‑Large）可能是最具商业可行性的方案。 |
| **跨模态信息融合向任务敏感化** | TaCCS‑DFA 把 **Fisher 信息** 引入融合过程，避免无效噪声的“盲目拼接”。 |
| **可解释/可审计的 Prompt 报告** | Prompt Guideline 指出当前报告缺失，未来会议/期刊可能强制要求 **Prompt 版本、理由、威胁分析**。 |
| **代码质量度量从“人类友好”延伸到 “AI 友好”** | CodeHealth 与 AI 重构保持率的关联，提示 **代码写作规范** 将兼顾机器可编辑性。 |
| **真实需求驱动基准建设** | WebCoderBench、QAMR、AI‑Friendly Code 等基准均基于 **真实业务需求**，表明研究正在摆脱“toy‑problem”‑阶段。 |

---

## Ⅲ. 热点方向二：软件工程过程、可复现性与组织因素  

| 编号 | 工作标题 | 研究对象 | 核心结论 |
|------|----------|----------|----------|
| **[2] The Machine Learning Canvas** | ML 项目成功因素框架 | 150 位数据科学家调查 | 四大因素 **Strategy → Process → Ecosystem → Support** 相互强化；AI 编码工具只能加速 “how”，但 **“why” 与 “what”**（即战略）才决定项目价值。 |
| **[4] The Invisible Hand of AI Libraries** | AI 库对 OSS 项目与社区的影响 | 157.7k Python/Java 开源仓库 | 采用 AI 库的项目在 **活跃度、社区互动、代码复杂度** 等指标上出现显著差异，提示 AI 正在重塑 OSS 生态。 |
| **[7] The State of Open Science in Software Engineering Research** | ICSE 复制包可执行性与可复现性 | 100 份 2015‑2024 年 ICSE 论文的 artifact | 仅 **40%** 完全可执行；执行成功的 32.5% **无需修改**；但 **可执行 <=> 可复现** 的转化率仅 35%。提出 **三条改进指南**（准备、文档、评审）。 |
| **[21] State of the Quantum Software Engineering Ecosystem** | QSE 生态现状 | 通过 **GPT‑5** 辅助的文献/融资爬取 | 盘点活跃机构/企业、科研成果与风险投资，提供 **量化的生态地图**，为后续政策与投资决策提供依据。 |
| **[11] Automatic Assertion Mining** | 硬件 ABV 断言自动化 | 最近的断言矿工技术 | 系统综述并对比了 **技术路线**，指出现有矿工在 **覆盖率、噪声控制、可解释性** 上仍有提升空间。 |

### 共同洞察  

1. **组织与战略的决定性**：机器学习项目即便拥有最先进的编码助手，也
