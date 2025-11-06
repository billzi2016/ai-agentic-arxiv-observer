# 2025-11-05 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑11‑05 cs.CR（密码学与安全）研究动态报告  
**数据来源**：当日 arXiv cs.CR 类别共 18 篇论文的标题与摘要。  

---

### 一、热点主题概览  

| 大类 | 代表性方向 | 涉及篇目（序号） | 关键技术/概念 |
|------|-----------|-------------------|----------------|
| **1. 机器学习模型的隐私与安全漏洞** | ① **模型重辨识/身份追踪**（Shuffle‑model、Wi‑Fi流量） ② **LLM 越权/越狱攻击**（单轮、 multi‑turn、长上下文） ③ **跨模态隐私推断**（M‑LLM） ④ **侧信道/元数据泄露**（LLM 流量） ⑤ **模型水印与合规**（AI Act、扩散模型攻击） | 1、2、3、4、5、11、10、16、18 | Bayesian re‑identification、Temporal Convolutional Network、Prompt‑injection、Artificial Bee Colony、Silhouette‑coefficient、Side‑channel timing, Diffusion‑driven watermark removal |
| **2. 密码学运算与后量子安全** | ① **高位模乘加速**（SRAM‑CiM） ② **量子计算对 IoT 的冲击**（PQ‑crypto、QKD） | 7、9 | Barrett’s algorithm、Compute‑in‑Memory、Post‑Quantum families (lattice, code, hash, multivariate) |
| **3. 系统/协议层安全与隐私治理** | ① **去中心化匿名黑名单**（Federated AB） ② **Agentic AI 通信协议审计**（CORAL vs ACP） ③ **区块链预言机历史类比**（Delphi） ④ **时序入侵检测框架**（Temporal IDS） | 8、14、6、12 | 匿名凭证、可信域、14‑点漏洞分类、MITRE ATT&CK 时序覆盖 |
| **4. 法规/伦理与社会危害** | ① **AI 法规解读**（欧盟 AI Act 水印） ② **非法内容扩散**（CSAM 在明网的传播） | 10、13 | 水印可操作性、跨模态隐私、网络执法、社交平台 Bot 生态 |
| **5. 软件安全生成** | ① **LLM 辅助的安全代码生成**（Reflexion） | 15 | 零次基准、三轮自我纠正、CWE 统计 |

> **总体趋势**：  
> 1. **模型安全漏洞的系统化评估** 正在从单轮攻击扩展到 **多轮、长上下文、跨模态** 场景，且伴随 **攻击路径规划**（如 ABC、Artificial Bee Colony）和 **自动化基准**（PRISM、NINJA）等方法论的出现。  
> 2. **隐私泄露的攻击面** 正在从 **显式输入/输出**（Prompt injection）向 **元数据、侧信道、无线流量、跨模态推理** 等更隐蔽的通道迁移。  
> 3. **隐私防护技术**（匿名凭证、区块链预言机、时序 IDS）正面临 **去中心化、跨域信任** 与 **时间-awareness** 的新要求。  
> 4. **监管层面的技术落地**（AI Act 水印、版权审计）仍显 **技术缺口**，需在 **可测量、可互操作** 的层面同步进步。  
> 5. **后量子时代** 的硬件与协议研究（LaMoS、量子安全 IoT）已开始布局，为未来的 **全栈安全** 打下基础。

以下对每一方向进行深入展开，逐篇说明贡献、方法要点、实验/评估对象以及潜在影响。

---

## 二、详细工作拆解  

### 1. 机器学习模型的隐私与安全漏洞  

#### 1.1 重新识别与身份追踪  

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 | 应用场景 |
|------|----------|----------|----------|-----------|----------|
| **1** | *Bayesian Advantage of Re-Identification Attack in the Shuffle Model* | 首次给出 **Bayesian 攻击成功概率** 在 shuffle‑model 中的精确公式与渐近分析，并证明在 ε‑DP 本地随机化后攻击上限为 **e^ε / n**。| ① 定义 βₙ(P,Q) 为 Bayes‑optimal 对手的成功率；② 推导 **加法/乘法优势** Adv⁺、Advˣ 与 **全变差距离** 的紧耦合界；③ 将分析扩展至 **shuffle‑DP** 场景。| 对几类典型分布（高斯、均匀、离散）给出数值评估；对 ε‑DP 本地随机izer 的组合给出上界。| 数据收集与统计调查的 **匿名化发布**（如用户行为日志、联邦学习）中对 **重辨识风险** 的量化评估。|
| **2** | *Smartphone User Fingerprinting on Wireless Traffic* | 提出 **U‑Print**，可仅凭 **MAC 层帧**（未解密）实现 **用户身份、APP、操作** 的三层识别。| - 多层特征抽取（信号强度、帧间隔、协议分布）<br>- **Temporal Convolutional Network** 进行 APP/动作识别 → 行为序列<br>- **Silhouette coefficient** 判定用户数目，随后 **k‑means** 聚类实现身份指纹。| 在三种真实环境（校园、办公楼、咖啡厅）部署笔记本 + Kali 双频网卡，取得 **98.4%** 整体准确率、F1=0.983；APP/动作在 **closed world** 达 96%、**open world** 超 86%。| 对 **Wi‑Fi 环境下的被动隐私监控**、企业网络安全审计、以及 **恶意流量追踪** 均具实际价值。|

> **科普解释**：  
> - **Shuffle model**：把所有用户的随机化后消息打乱顺序再发布，以隐藏哪个消息来自哪个用户。作者用贝叶斯统计算出攻击者猜对的概率，说明即便在强隐私保护下，攻击成功率仍受 **ε** 参数影响。  
> - **U‑Print**：把手机在 Wi‑Fi 上发的“噪声”当成指纹，用深度时间卷积网络把这些噪声转化为 APP 与用户行为，然后用聚类把同一个人的手机识别出来，几乎不需要破解加密。

#### 1.2 大语言模型（LLM）的 Prompt/Jailbreak 漏洞  

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 | 关键发现 |
|------|----------|----------|----------|-----------|----------|
| **3** | *Death by a Thousand Prompts: Open Model Vulnerability Analysis* | 对 **8 种开源 LLM** 进行 **单轮/多轮 Prompt‑Injection 与 jailbreak** 测试，量化 **多轮攻击成功率 25.86%–92.78%**，是单轮的 **2–10 倍**。| 自动化对抗测试平台，区分 **单轮** 与 **多轮**（连续对话）两类攻击。| 所有模型均表现出显著漏洞；**Llama 3.3 / Qwen 3**（侧重能力）更易受 multi‑turn 攻击；**Gemma 3**（安全导向）表现相对均衡。| **当前开源 LLM 缺乏持久安全防护**，多轮交互是主要风险点。|
| **5** | *Let the Bees Find the Weak Spots: A Path Planning Perspective on Multi‑Turn Jailbreak Attacks against LLMs* | 把 **多轮 jailbreak** 视为 **路径规划**，提出 **ABC（Artificial Bee Colony）** 算法寻找最少查询的攻击路径。| 动态加权图模型；**ABC** 中雇工、观望、侦查三类蜜蜂协同搜索；显著降低查询次数。| 在 **3 个开源 + 2 个商用 LLM** 上实现 **90%+** 成功率，GPT‑3.5‑Turbo 达 **98%**；平均查询数仅 **26**（比现有基线下降约 60%）。| **攻击成本**（查询次数）可被算法化压缩，提示红队评估应关注**效率**而非仅成功率。|
| **16** | *Jailbreaking in the Haystack* | 提出 **NINJA**（Needle‑in‑Haystack）攻击：在 **长上下文** 中先插入大量无害、模型生成的内容，再在特定位置放置危害指令，借助 **位置敏感性** 绕过安全检测。| - 长上下文（百万 token）下的 **目标位置定位**；<br>- 低资源、可迁移、难被检测。| 在 **HarmBench** 上对 **LLaMA、Qwen、Mistral、Gemini** 等模型提升 **成功率**；在同等计算预算下，**扩展上下文长度** 的效果优于 **增加尝试次数**。| **上下文长度** 已成为 **安全薄弱环节**，即使内容本身看似安全，也可能因位置安排触发模型违规。|
| **11** | *Whisper Leak: a side-channel attack on Large Language Models* | 首次展示 **LLM 流量元数据**（包大小、时序）可泄露 **用户 Prompt 主题**，即便内容通过 TLS 加密。| 对 28 家主流 LLM 提取 **网络层特征**，构建 **二分类/多分类** 主题模型；评估 **随机填充、批量token、包注入** 三种防御。| 多数模型在 **AUPRC > 0.98**；对敏感主题（如 “money laundering”）实现 **100% 精准**，捕获 5‑20% 目标对话。防御策略虽能降低攻击效果，但 **未能根除**。| **元数据泄漏** 成为 LLM 部署的 **新攻击面**，需要在协议层和系统层同步考虑防护。|
| **15** | *Secure Code Generation at Scale with Reflexion* | 评估 **LLM 代码生成** 的安全性并提出 **Reflexion** 三轮自我纠正提示提升安全率。| 使用 **Instruct Prime** 去除提示污染；基准为 **Zero‑shot (t0)**，随后 **t1‑t3** 三轮 Reflexion；安全测量采用 **Insecure Code Detector (ICD)** 并细分 **Repair / Regression / NetGain**。| 5 种代码 LLM（Python、C、C#、Java、JS、PHP、C++）在 **t0** 存在 **25‑33%** 不安全代码；三轮后安全率提升至 **79.43%**（最高 **+9%**），但 **收益递减**。弱加密、依赖配置的 bug 难以避免。| **自动化代码生成** 仍需 **多轮审查/纠正** 才能在安全性上接近人工编程水平。|

#### 1.3 跨模态隐私推断  

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 | 主要结果 |
|------|----------|----------|----------|-----------|----------|
| **4** | *Auditing M‑LLMs for Privacy Risks: A Synthetic Benchmark and Evaluation Framework* | 发布 **PRISM**（首个跨模态、细粒度的隐私属性合成基准），并提出 **Multi‑Agent Inference Framework** 评估 **6 大 M‑LLM**（Qwen、Gemini、GPT‑4o、GLM、Doubao、Grok）。| - 合成 **12 项敏感属性**；- LLM‑agent 生成“真实”社交媒体档案；- 多代理流水线提升推断效率。| 人类标注对照显示 **模型** 在 **准确率 & 效率** 上显著超越人类；隐私泄露风险被放大。| 结果表明 **M‑LLM 已具备强大的跨模态隐私推断能力**，亟需 **防御与监管**。|

#### 1.4 模型水印与合规  

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 | 结论 |
|------|----------|----------|----------|-----------|------|
| **10** | *Watermarking Large Language Models in Europe: Interpreting the AI Act in Light of Technology* | 对 **EU AI Act** 中对 LLM 水印的四大要求（可靠、互操作、有效、稳健）进行 **可操作化映射**，提出 **水印分类、评估框架、比较**。| - 按 **生命周期阶段**（前/中/后训练）与 **采样阶段**（token‑distribution vs. sampling）划分；- 对 **互操作性** 提出三维规范；- 用现有水印技术对标四项标准。| 综合评估发现 **无单一方案** 能同时满足全部四项；建议 **深度嵌入**（模型内部）方向。| 为 **AI 法规落地** 提供了技术指标体系，也凸显 **研究空白**。|
| **18** | *Diffusion‑Based Image Editing: An Unforeseen Adversary to Robust Invisible Watermarks* | 揭示 **扩散模型（Diffusion）** 通过 **噪声‑去噪循环** 能在保持视觉质量的前提下 **破坏** 现有 **隐形水印**（StegaStamp、TrustMark、VINE）。| - 理论证明 **迭代再生成** 可致水印信号趋于零；- 提出 **guided diffusion** 攻击，将水印解码器嵌入采样流程，主动抹除水印。| 在多套水印方案上实验，**解码准确率** 降至 **≈0%**，且编辑后图像仍保持高保真度。| **生成式 AI** 已成为 **不可忽视的水印破坏者**，迫切需要 **抗扩散** 的新型水印设计。|

#### 小结  

- **攻击手段多样化**：从 **统计重辨识**、**无线流量指纹**、**多轮 Prompt/Jailbreak** 到 **侧信道** 与 **生成式图像编辑**，攻击目标覆盖 **身份、模型输出、版权信息**。  
- **效率与可扩展性** 成为研究焦点：ABC 路径规划、NINJA 长上下文、Reflexion 多轮纠正均在 **降低资源消耗** 与 **提升成功率** 上取得显著进展。  
- **防御仍处于起步**：目前已有的 **随机填充、批量 token、包注入**、**后处理水印** 等措施只能 **削弱**，难以根除。  
- **合规需求推动新方法**：AI Act 对 **可检测、可互操作水印** 的要求正在催生 **跨阶段、跨模型** 的技术探索。  

---

### 2. 密码学运算与后量子安全  

| 序号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估 | 潜在影响 |
|------|----------|----------|
