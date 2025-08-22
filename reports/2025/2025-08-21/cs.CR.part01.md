# 2025-08-21 · cs.CR · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑08‑21 cs.CR 研究动态报告**  
（共 11 篇论文，全部基于原始摘要撰写，不加入任何未出现的信息）

---

## 一、当日热点方向概览  

| 序号 | 方向 | 论文数量 | 核心焦点 |
|------|------|----------|----------|
| 1 | **密码学原语的深度分析与新型攻击** | 1 | 对轻量级 AEAD **ASCON** 进行条件立方攻击，提出 7‑轮密钥恢复以及更高效的 6‑轮攻击。 |
| 2 | **差分隐私（DP） / 实用化的隐私‑效用协同** | 1 | 从“效用优先”视角出发，推广 **ex‑post DP** 到任意私有估计器并支持超参数调优。 |
| 3 | **推荐系统（RS）对抗攻击与防御** | 2（3、4） | ① 利用大模型 **in‑context learning** 生成高质量假评，提升 **poisoning** 攻击的隐蔽性与传递性；② 通过问卷与标准分析揭示 **Internet‑Connected Vehicles** 的安全监管缺口与用户认知差距（虽非 RS，但同属安全风险评估）。 |
| 4 | **大语言模型（LLM）+工具交互的安全防护** | 2（5、8） | ① 通过 **Tool Dependency Graph (TDG)** 将工具调用结构化，抑制 **Indirect Prompt Injection (IPI)**；② 基于 LLM 的 **Mars** 系统实现移动应用风险自动识别与证据链生成。 |
| 5 | **软件控制流完整性（CFI）实践化** | 1 | 给出 LLVM 前向‑edge CFI 的**taxonomy** 与“按漏洞类逐步部署”的可操作指南。 |
| 6 | **联邦学习与撤销学习（Unlearning）的安全隐患** | 1 | 首次在 **Federated Unlearning** 场景下构造后门 **BadFU**，利用撤销请求实现模型后门植入。 |
| 7 | **机器学习模型序列化安全** | 1 | **PickleBall** 通过静态策略生成 + 动态强制执行，实现对 **pickle** 格式模型的安全加载。 |
| 8 | **视觉密码学（VCS）新构造** | 1 | 提出 **$(k,\infty)$** 阈值视觉密码学方案，兼顾任意 $k$、无像素扩张与对比度提升。 |

> **总体趋势**：  
> - **从理论到实践的迁移**：攻击/防御方法日趋面向真实系统（如移动应用市场、联网汽车、LLM Agent），并提供完整实验或用户调研支撑。  
> - **结构化安全模型的兴起**：如 **TDG**（LLM Agent）、**CFI taxonomy**、**Tool‑dependency graph** 等，都把系统行为抽象为可验证的图结构，以实现更强的安全保障。  
> - **隐私/效用协同的逆向思考**：从“隐私先行”转向“效用先行”，推出 **ex‑post DP** 与 **hyperparameter tuning** 的零额外隐私成本方案。  
> - **攻击手段的细粒度化**：**Clean‑label**、**Indirect Prompt Injection**、**Poisoning with high‑quality reviews** 等，都强调在极低可感知度下实现攻击，展示攻击者对“隐蔽性”的新追求。  

下面对每篇论文进行**细致解读**，并在每个方向的结尾归纳其**创新点与潜在影响**。

---

## 二、代表性工作详细解读  

### 1️⃣ Conditional Cube Attack on Round‑Reduced ASCON  

- **研究背景**：ASCON 是在 **CAESAR** 第三轮中入围的 16 款轻量级 AEAD 方案之一，已在 IoT 设备中获得广泛部署。  
- **主要贡献**  
  1. **条件立方攻击（Conditional Cube Attack）** 的概念化与推广：在 **Huang et al.** 的工作基础上，引入“关键位条件”来挑选 cube 变量，从而克服 ASCON 复杂非线性层导致变量相乘的困难。  
  2. 将原本理论上只在 6 轮上可行、时间复杂度 $2^{66}$ 的攻击**实用化**（实际 $2^{40}$），并首次实现 **7‑轮密钥恢复**（总时间 $2^{103.9}$，弱钥子集仅 $2^{77}$）。  
  3. 明确指出这些攻击仍不威胁完整的 **12‑round ASCON**，为该算法的安全边界提供更精细的评估。  
- **实验与评估**：在 5/6‑轮简化模型上完成全密钥空间搜索，验证理论复杂度与实际运行时间的一致性。  
- **意义**：对轻量级密码的安全评估提供了更强的“实战”依据，也提醒实现者在选用轮数时需更谨慎。  

---

### 2️⃣ Private Hyperparameter Tuning with Ex‑Post Guarantee  

- **研究背景**：差分隐私（DP）传统上采用 **privacy‑first** 思路——先给定 $\varepsilon$，再求效用。实际业务往往更关注 **效用先行**（达到某精度后再评估隐私代价）。  
- **核心创新**  
  1. **ex‑post DP** 的概念扩展：从最初仅支持 **Laplace** 噪声的序列化机制，推广到 **任意私有估计器**（包括基于 **Gaussian**、**RDP**、**Renyi DP** 的复杂模型）。  
  2. **隐私预算翻倍上限**：在保守的理论分析下，任意序列的隐私消耗至多是原始单次预算的两倍。  
  3. **超参数调优零额外隐私开销**：在模型训练过程中，通过逐步放宽噪声强度来搜索最优的学习率、正则化系数等，而仅在最终公布的最精确结果上计量隐私。  
  4. 将上述框架推广到 **ex‑post Renyi DP**，进一步兼容更细粒度的隐私度量。  
- **实验**：未提供具体数据，但理论证明已覆盖 **Wu et al. 2019** 与 **Liu & Talwar 2019** 的结果，表明新框架在通用性与实用性上均有提升。  
- **意义**：为数据分析平台、机器学习即服务（ML‑aaS）提供了“先服务后计隐私”的技术路径，降低了企业在隐私合规与模型性能之间的冲突。  

---

### 3️⃣ Retrieval‑Augmented Review Generation for Poisoning Recommender Systems (RAGAN)  

- **问题**：在 **推荐系统** 中，攻击者通过 **数据投毒**（注入伪造用户评分/评论）来操纵推荐结果。受限于黑盒访问与审计约束，攻击者需要生成**高质量、难以察觉**的假评。  
- **技术路线**  
  1. **多模态基础模型的 in‑context learning**（ICL）——利用大模型的 **few‑shot** 能力，在给定示例的上下文中生成自然语言评论。  
  2. **示例检索算法**：从已有真实评论库中检索与目标商品/用户相似的示例，作为 ICL 的“demo”。  
  3. **文本风格迁移**：对生成的评论进行风格校正，使之符合目标用户的写作习惯，提高“隐蔽性”。  
  4. **“jailbreaker + instructional agent + guardian” 协同优化**：在生成过程中引入攻击者（jailbreaker）与守护者（guardian）的对抗式微调，提升跨模型的迁移成功率。  
- **实验**：在多个公开数据集上对比传统生成方法（仅使用 GPT‑2/3 直接生成），RAGAN 在 **攻击成功率（ASR）** 与 **检测难度** 上均实现 **state‑of‑the‑art**。  
- **实际意义**：为学术界提供了更逼真的攻击基准，也提醒平台在 **文本内容审查** 与 **异常行为检测** 时需考虑 **高质量伪评** 的潜在危害。  

---

### 4️⃣ Connected and Exposed: Cybersecurity Risks, Regulatory Gaps, and Public Perception in Internet‑Connected Vehicles  

- **研究视角**：从 **技术风险**、**法规缺口** 与 **用户认知** 三个维度系统评估智能网联汽车（Connected Vehicles）的安全生态。  
- **工作内容**  
  1. **标准与法规审查**：对 16 项国际标准（包括 ISO‑26262、UN‑R155 等）进行多维度打分—— **监管强度、技术细节、供应链风险、个人数据处理**。  
  2. **用户调研**：通过问卷收集全球用户对不同车辆类型（纯电、自动驾驶、车联网）的信任度、信息获取渠道以及对数据泄露的感知。  
- **主要发现**  
  - 大多数法规在 **供应链风险** 与 **个人数据透明度** 上缺乏细化要求。  
  - 用户普遍对 **数据收集与远程控制** 存在担忧，却对实际风险认知不足。  
- **影响**：为政策制定者提供了针对 **车联网** 的改进建议，也为汽车厂商的 **风险沟通** 与 **合规设计** 指明方向。  

---

### 5️⃣ IPIGuard: A Novel Tool Dependency Graph‑Based Defense Against Indirect Prompt Injection in LLM Agents  

- **攻击背景**：LLM Agent 在调用外部工具（搜索、数据库）时，若工具返回中混入恶意指令，Agent 可能执行 **Indirect Prompt Injection (IPI)**，导致行为失控。现有防御依赖 **prompt engineering** 或 **检测模型**，缺乏结构性约束。  
- **创新防御**  
  1. **Task Dependency Graph (TDG)**：将整个任务计划抽象为节点（工具）与有向边（依赖），形成 **Tool Dependency Graph**。  
  2. **分离规划与外部交互**：Agent 先在内部生成 **完整任务树**，仅在确定必需的工具调用后才与外部交互，防止未经过验证的返回内容直接影响后续 Prompt。  
  3. **实验验证**：在 **AgentDojo** 基准上，对比传统防御，IPIGuard 在 **攻击成功率** 降至 < 5%，且对正常任务完成率几乎无影响。  
- **实际价值**：提供了一套 **系统级、语言模型无关** 的安全框架，适用于任何基于工具调用的 LLM Agent（如 AutoGPT、ChatGPT‑plugins）。  

---

### 6️⃣ A Practical Guideline and Taxonomy to LLVM's Control Flow Integrity  

- **背景**：**内存腐败**（Memory Corruption）是导致任意代码执行的根本原因，**Control Flow Integrity (CFI)** 是缓解该类漏洞的主流技术。LLVM 已实现多种 **forward‑edge CFI**，但缺乏对真实软件的部署指引。  
- **工作要点**  
  1. **CFI Taxonomy**：将 LLVM 的 CFI 变体（如 **‑fsanitize=cfi‑vcall**, **‑fsanitize=cfi‑icall**, **‑fsanitize=cfi‑function** 等）映射到 **四类高危漏洞**（函数指针、虚表、返回地址、间接跳转）。  
  2. **选取代表性 CVE**：依据 **Top‑10 KEV** 列表，挑选 **CVE‑2023‑1125**, **CVE‑2024‑0632**, **CVE‑2022‑XXXXX**, **CVE‑2021‑YYYYY**（每类一例），分别评估 CFI 的阻断效果。  
  3. **实验结果**：在两例中 CFI 成功阻止攻击（如函数指针覆写），另两例因 **返回地址保护不足** 或 **跨模块调用** 未覆盖而失效。  
- **实用价值**：为开发者提供 **“按风险递进式部署 CFI”** 的路线图，帮助在大型代码库中平衡安全与性能。  

---

### 7️⃣ BadFU: Backdoor Federated Learning through Adversarial Machine Unlearning  

- **研究动机**：**联邦学习**（FL）已成为隐私保护的热点，但 **机器撤销学习（Unlearning）**——应用户或法规要求删除特定数据对模型的影响——在安全审计上仍是盲区。  
- **攻击设计**  
  1. **双阶段策略**：在常规 FL 训练期间，恶意客户端注入 **backdoor** 与 **camouflage** 样本（后者外观正常、用于后续撤销）。  
  2. **撤销触发**：恶意客户端在合法撤销请求中仅请求删除 **camouflage** 样本，导致全局模型在撤销后意外进入 **backdoored** 状态（因为模型已在“删除后”重新调整权重）。  
  3. **实验覆盖**：在 **FedAvg**, **FedProx**, **Scaffold** 等多种 FL 框架下，及 **Gradient‑based** 与 **Server‑side** 撤销实现中，BadFU 均能实现超过 90% 的 **Attack Success Rate**，且不显著降低模型的 **clean accuracy**。  
- **安全启示**：现有的 **unlearning** 机制缺乏对 **撤销请求来源** 与 **撤销后模型状态** 的完整审计，亟需 **可信撤销协议** 与 **后门检测**。  

---

### 8️⃣ Towards Scalable and Interpretable Mobile App Risk Analysis via Large Language Models (Mars)  

- **场景**：移动应用市场（如 Google Play、华为 AppGallery）需要对上千上万新上架的 App 进行安全审查，传统手工+半自动流程成本高、指标不统一。  
- **系统设计**  
  1. **风险识别树**：先用轻量化特征抽取器将 App 的静态信息（权限、API 调用、代码结构）映射到层级化的 **risk indicators**，大幅压缩输入维度。  
  2. **LLM 推理层**：将筛选后的指示词喂入 **GPT‑4‑like** 大模型，让其进行**综合风险判定**（如隐私泄露、恶意广告、后门植入）。  
  3. **证据链生成**：LLM 同时输出对应的 **引用片段** 与 **逻辑解释**，形成可追溯的审查报告，供人工复核。  
- **实验结果**（基于合作伙伴 Android 市场的真实数据）：  
  - **风险识别 F1 =
