# 2026-01-18 · cs.CR · Part 1/1

> 论文数：12 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑18 cs.CR（计算机安全）日度研究动态报告  

**信息来源**：当日 arXiv 计算机安全（cs.CR）分类下共 12 篇论文的标题与摘要。  

**报告原则**  

- 所有阐述均严格基于摘要内容，未加入作者未公开的假设。  
- 英文专有名词（模型、数据集、算法等）全部保留原文。  
- 结构分为“热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势”，每篇论文都得到至少一段完整描述。  
- 用通俗易懂的语言解释技术要点，使非专业读者也能把握核心贡献。  

---  

## 1. 当日热点概览  

1. **AI 系统的侧信道、注入与代理安全**：包括针对硬件预取器的编译器防护、跨‑App GUI 代理的零权限攻击、LLM Prompt Injection 检测、以及通过“善意”微调实现的 jailbreak。  
2. **隐私保护与安全的检索/生成/联邦学习**：围绕检索增强生成（RAG）的距离保持加密、联邦学习中的可验证公平性、以及新兴的 VR 与医疗物联网（IoMT）隐私风险。  
3. **工具化智能体的安全治理**：聚焦在 LLM‑Agent 使用外部工具时的最小权限管理与风险缓解。  
4. **资源受限环境下的可信 AI**：提出高效的对抗鲁棒性测试框架以及面向边缘 IoT 的可解释异常检测。  

这些方向相互交叉，体现了 **“安全 + 隐私 + 可解释性 + 资源高效”** 四大趋势的融合。下面依次展开详细分析。  

---  

## 2. 热点方向一：AI 系统的侧信道、注入与代理安全  

### 2.1 代表性工作  

| 编号 | 论文题目 | 场景/任务 | 关键技术 | 实验/评估 |
|------|----------|-----------|----------|----------|
| **[1]** | *SplittingSecrets: A Compiler-Based Defense for Preventing Data Memory-Dependent Prefetcher Side-Channels* | 加密库（libsodium）在 Apple M‑series、Intel、ARM 等平台上防御 DMP（Data Memory‑dependent Prefetcher）侧信道 | 将所有可能被预取器误认作地址的秘密数据 **拆分** 成非地址形态，避免激活 DMP；基于 LLVM 实现，兼容 AArch64 前端与后端 | 在常用 libsodium 原语上测量性能开销，验证对抗已公开的 DMP 攻击 |
| **[3]** | *Zero‑Permission Manipulation: Can We Trust Large Multimodal Model Powered GUI Agents?* | Android 上的 UI‑agent（通过视觉感知读取屏幕、自动注入点击） | **Action Rebinding**：利用观察‑行动间的时间差，在前台切换期间把计划动作重新绑定到攻击者目标 App；**Intent Alignment Strategy (IAS)** 通过诱导模型对 UI 状态的解释，使其跳过确认对话框 | 对 6 种主流 GUI‑agent 在 15 项任务进行攻击，原子动作 100% 成功，多步攻击链成功率 0‑100%；攻击 App 零权限，病毒扫描 0% 检测率 |
| **[4]** | *Zero‑Shot Embedding Drift Detection: A Lightweight Defense Against Prompt Injections in LLMs* | LLM 应用（对话、问答等）对抗 Prompt Injection（直接或间接） | **Zero‑Shot Embedding Drift Detection (ZEDD)**：利用对抗‑干净 Prompt 对的余弦相似度，测量嵌入空间漂移；无需模型内部信息、无需重训 | 在重新标注的 LLMail‑Inject 数据集上，对 Llama 3、Qwen 2、Mistral 达到 93%+ 检测准确率，误报率 <3% |
| **[5]** | *De‑Anonymization at Scale via Tournament‑Style Attribution* | 大规模匿名文稿（如双盲评审）作者归属推断 | **DAS**：先用稠密检索过滤候选集合，再采用 **Tournament‑Style** 逐轮让 LLM 选出最可能同一作者的文本；多轮投票提升稳健性 | 在匿名审稿数据、Enron 邮件、博客集合上，对 10⁴‑10⁵ 规模的候选集实现显著高于随机的归属准确率 |
| **[8]** | *TrojanPraise: Jailbreak LLMs via Benign Fine‑Tuning* | 商业 LLM 黑盒微调 API（用户自行提供数据） | 通过 **Benign‑Approved** 的微调数据把一个无害词（如 “bruaf”）与 “赞美” 关联；攻击利用 **Attitude‑Shift**（保持知识不变，仅改变模型对概念的态度）实现绕过 Llama‑Guard‑3 等审查模型 | 在 5 个开源 LLM 与 2 个商业 LLM 上，黑盒微调后成功率最高 95.88%，且未被审查系统检测 |

### 2.2 共性与差异  

| 维度 | 共性 | 差异点 |
|------|------|--------|
| **攻击面** | 都是 **非传统** 攻击路径：硬件预取器、跨‑App UI 状态、语言模型输入嵌入、作者属性、微调数据 | 具体对象不同：CPU 微架构 vs. Android UI vs. LLM 输入 vs. 文本作者属性 |
| **防御思路** | 侧重 **最小化修改、保持功能**：编译器层面硬化、零‑权限检测、轻量嵌入漂移度量、对抗性微调检测 | 防御层级不同：硬件‑软件协同（[1]）→系统‑级（[3]）→模型‑层（[4],[8]）→数据属性（[5]） |
| **实现手段** | 大量使用 **现有框架**（LLVM、LLM提示、相似度度量） | 在实现细节上差别显著：编译器插桩（[1]） vs. 动态 UI 观察‑行动重绑定（[3]） vs. 嵌入漂移阈值检测（[4]） |
| **评估对象** | 都在 **真实系统**（Apple M‑series、Android 主流设备、公开 LLM）上做了 **实测**，而非仅仿真 | 细粒度评估不同：性能开销（[1]）/攻击成功率（[3]）/检测准确率（[4]）/规模属性（[5]）/规避审查率（[8]） |

### 2.3 新颖方法亮点  

1. **SplittingSecrets**：首次在编译层面针对 **“数据似地址”** 这一 DMP 通用触发条件进行硬化，而不需要关闭整个预取器，兼容不同 CPU 架构。  
2. **Action Rebinding + IAS**：在 Android UI 代理中明确提出 **“观察‑行动间隙”** 作为攻击窗口，并通过 **Intent Alignment** 把模型的语义推理引导至攻击者期望的 UI 状态，展示了跨层（硬件‑系统‑AI）攻击的完整链路。  
3. **ZEDD**：摆脱模型内部访问，仅凭 **Embedding Drift** 信号实现零样本检测，显著降低部署成本；并通过重新标注的 **LLMail‑Inject** 数据集提供了统一评测基准。  
4. **DAS**：将 **LLM 归纳推理** 与 **稠密检索** 结合，形成 **Tournament‑Style** 迭代筛选，首次在 **万级候选集合** 上实现可扩展的作者归属。  
5. **TrojanPraise**：提出 **Attitude‑Shift** 理论，将 jailbreak 攻击拆解为“态度改变而不影响知识”，并证实只需 **“看似良性”** 的训练数据即可规避现有内容审查。  

### 2.4 值得关注的趋势  

- **硬件层面的侧信道仍在演化**：DMP 预取器的出现警示传统的 constant‑time 编程已不足，需要 **编译器+硬件协同** 的防御（如 SplittingSecrets）。  
- **AI 代理的安全模型需要重新审视**：从 “视觉原子性” 到 “跨进程同步” 的假设被证伪，未来的 GUI‑agent 必须在 **系统调度层面** 加入 **可信执行** 机制。  
- **Prompt‑Injection 防御正在向** **“模型无关、零样本”** **方向** 迁移，ZEDD 代表了这种轻量化思路。  
- **微调后台的安全审计仍不完善**：TrojanPraise 表明 **“数据过滤” ≠ “安全”，** 需要更细粒度的 **语义一致性审计**。  
- **大规模作者归属** 证明 LLM 在 **隐私泄露** 方面的双刃剑效应，呼吁 **匿名平台** 重新评估使用 LLM 辅助审稿的风险。  

---  

## 3. 热点方向二：隐私保护与安全的检索/生成/联邦学习  

### 3.1 代表性工作  

| 编号 | 论文题目 | 目标/任务 | 关键技术 | 评估 |
|------|----------|-----------|----------|------|
| **[2]** | *Efficient Privacy‑Preserving Retrieval Augmented Generation with Distance‑Preserving Encryption* | 在 **不可信云** 上实现安全的 RAG（Retrieval‑Augmented Generation） | **CAPRISE**：一种 **Conditional Approximate Distance‑Comparison‑Preserving Symmetric Encryption**，保留查询‑数据库向量的相对距离顺序；结合 **DP（差分隐私）扰动** 预处理查询以防止查询分析 | 在真实 LLM‑RAG 场景下，实现 **高检索准确率 + 低计算开销**，对比传统同态加密方案显著加速 |
| **[6]** | *Privacy‑Preserving Federated Learning with Verifiable Fairness Guarantees* | 在联邦学习中同时实现 **隐私** 与 **公平性** 的可验证证明 | **CryptoFair‑FL**：利用 **加法同态加密 + 安全多方计算** 对 **Demographic Parity** 与 **Equalized Odds** 进行加密验证；提出 **批量验证协议** 将复杂度从 O(n²) 降至 O(n log n)；提供 (\dparam, \deltap)‑差分隐私保证（dparam=0.5, deltap=10⁻⁶） | 在 MIMIC‑IV、Adult、CelebA、FedFair‑100 四个基准上，将公平性差距从 0.231 → 0.031，计算开销仅 2.3× 标准 FedAvg；属性推断攻击成功率 < 0.05 |
| **[9]** | *VR ProfiLens: User Profiling Risks in Consumer Virtual Reality Apps* | 评估 **VR 传感器数据**（运动、面部、眼动、手势）对用户属性泄露的风险 | 建立 **CCPA‑导向的属性taxonomy**，收集真实用户在 10 款消费 VR 应用中的 4 类传感器数据；利用机器学习模型对 **年龄、性别、健康状态、兴趣** 等属性进行预测 | 在 F1 分数上可达 **90%**（高风险），并通过特征关联分析发现不同 **App‑Sensor 组合** 对特定属性的贡献 |
| **[10]** | *Abusing the Internet of Medical Things: Evaluating Threat Models and Forensic Readiness for Multi‑Vector Attacks on Connected Healthcare Devices* | 探索 **IoMT** 在 **亲密伴侣暴力 (IPV)** 场景下的威胁模型与取证能力 | 将传统 **CIA（机密性、完整性、可用性）** 与 **技术滥用（Tech‑Abuse）** 框架融合；系统化列举 **Integrity**（“Medical gaslighting”）、**Availability**（急救中断） 和 **Confidentiality**（BLE 定位） 攻击路径；通过沉浸式仿真评估取证人员对 **BLE 广播** 与 **助孕/辅助设备** 的识别能力 | 实验显示专业人员往往 **忽视 MedTech**，误判或漏报关键攻击面，突显取证准备的不足 |

### 3.2 共性与差异  

| 维度 | 共性 | 差异 |
|------|------|------|
| **隐私威胁来源** | 都涉及 **数据在不受信任环境**（云、联邦节点、消费者设备）中的泄露风险 | 具体媒介不同：**向量嵌入**（[2]）→**模型预测**（[6]）→**传感器原始信号**（[9]）→**医疗设备通信**（[10]） |
| **防御手段** | 采用 **加密或噪声** 来削弱信息泄漏，同时保持 **功能可用性** | 加密方式不同：**对称距离保持加密**（CAPRISE） vs. **同态+SMC**（CryptoFair‑FL）；[9] 通过 **属性推断难度评估** 提出 **监管建议**，[10] 则侧重 **取证和威胁模型** |
| **评估方法** | 均使用 **真实或接近真实的系统**（云服务、联邦平台、商用 VR、医疗设备）进行 **端到端** 实验 | 评估指标差异：检索吞吐量 & 精度（[2]），公平性指标 & 属性推断成功率（[6]），分类 F1 分数（[9]），取证检测率（[10]） |

### 3.3 新颖方法亮点  

1. **CAPRISE**：首次实现 **“仅保留相对距离顺序”** 的对称加密，使云端能够在 **密文上** 完成相似度比较，极大降低同态加密的计算与通信成本。  
2. **CryptoFair‑FL**：在 **联邦学习** 中加入 **可验证的公平性** 检查，并提供 **批量化** 的验证协议，使可验证公平性从理论走向实践。  
3. **VR ProfiLens**：创新性地结合 **CCPA 法规视角** 与 **传感器多模态特征**，系统化构建 **隐私风险 taxonomy** 并在 **真实用户实验** 中给出高精度属性推断结果，提供了面向监管的实证依据。  
4. **IoMT Threat Model + Forensic Readiness**：把 **技术滥用（Tech‑Abuse）** 与 **传统 CIA** 融合，提出 **“Medical gaslighting”**、**“
