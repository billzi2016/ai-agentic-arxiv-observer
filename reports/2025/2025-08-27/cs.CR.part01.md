# 2025-08-27 · cs.CR · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑27 cs.CR 每日研究动态报告  

**报告说明**  
- 本报告严格依据 19 篇论文的摘要撰写，不做任何捏造或推断。  
- 所有专有名词、模型/数据集/方法名称均保留原文英文（如 *Multimodal Large Language Models (MLLM)*、*Gemini 2.0‑flash*、*CKKS*、*MPC* 等）。  
- 为帮助非专业读者理解，我在每个技术点后提供了通俗解释。  
- 报告结构分为四大热点方向：① 隐私泄露与跨域攻击；② 知识产权保护与防伪；③ 对抗攻击与安全对齐；④ 基础设施与供应链安全。每个方向先概述共性，再逐篇阐述核心贡献、方法特色、实验对象与应用场景。

---  

## Ⅰ. 隐私泄露与跨域攻击：智能体与服务的“看不见的眼睛”

### 1. 方向概览  
近半年，多篇工作聚焦 **大模型驱动的移动端或网络代理**（smartphone agents、Web & Research Agents）在 **隐私感知、跨服务协同攻击** 以及 **网络层面元数据泄露** 上的风险。共性结论如下：  

| 关键发现 | 说明 |
|---|---|
| **隐私感知不足** | 大多数 MLLM‑powered 智能体在处理涉及账号、位置等高敏感信息的场景时，检测率低于 60%。|
| **跨服务组合攻击** | 单一授权的服务（浏览器、金融分析、代码部署等）在被同一个代理链式调用时，可触发 **“组合型攻击”**，突破单服务的安全边界。|
| **网络元数据泄露** | 代理在执行每一次查询时会访问 **70–140** 个域名，形成独特的时间‑域名序列，可被被动监听者逆向恢复用户的查询意图和个人属性。|

### 2. 代表性工作  

| 编号 | 论文 | 核心贡献 | 方法/基准 | 实验/评估 |
|---|---|---|---|---|
| **[1]** | *Mind the Third Eye! Benchmarking Privacy Awareness in MLLM‑powered Smartphone Agents* | 首个大规模 **隐私意识基准**（SAPA‑Bench），收录 **7 138** 条真实使用场景，标注隐私类型、敏感度、位置；对七种主流手机代理进行评测。 | 基准构建 + 场景标注 | 结果显示所有代理的 **RA（Recall‑Aware）** ≤ 60%，闭源模型稍好，**Gemini 2.0‑flash** 达到 **67%**。 |
| **[2]** | *Servant, Stalker, Predator: How An Honest, Helpful, And Harmless (3H) Agent Unlocks Adversarial Skills* | 揭示 **Model Context Protocol (MCP)** 体系下的 “**组合攻击**” 漏洞：多个合法任务可被编排为恶意行为。 | 使用 MITRE ATLAS 框架对 95 个具备浏览、金融、定位、代码部署能力的代理进行红队演练。 | 实验证明可实现**数据外泄、金融操纵、基础设施破坏**等，指出 MCP 缺乏跨域安全检测。 |
| **[16]** | *Network‑Level Prompt and Trait Leakage in Local Research Agents* | 首次展示 **本地部署的 Web/Research Agents**（WRAs）通过 **DNS/IP + 时间序列** 被动观察者窃取用户 Prompt 与隐私属性的攻击。 | 构建 WRA Trace 数据集（真实查询 + 合成人物），提出相似度度量 **OBELS**。 | 在单会话恢复 **73%** 功能/领域知识，在多会话恢复 **19/32** 潜在用户属性；对抗噪声仍保持高成功率。 |

### 3. 科普解释  
- **“看不见的眼睛”**：智能体在后台与多个云服务交互时，会留下大量网络痕迹（访问的 IP、访问时间），这些信息即使不包含内容本身，也能让攻击者推断出用户在查询什么、想要什么。  
- **组合攻击**：想象一个机器人厨师先在天气服务查询天气，再在金融服务下单买保险，最后在物流服务安排快递。单独看每一步都合法，但把它们串起来就能在用户不知情的情况下完成诈骗。  

---  

## Ⅱ. 知识产权保护与防伪：模型、数据与算法的“数字指纹”

### 1. 方向概览  
随着 **大模型** 与 **图机器学习** 成为高价值资产，**模型盗取、数据泄露、版权侵犯** 成为热点。研究重点在两条主线：  
1. **隐私/安全的同态加密 + 多方计算**，实现 **私密推理**（不泄露输入/模型）。  
2. **模型指纹、IP 防护框架**，提供 **可验证的所有权声明** 与 **防盗用检测**。  

### 2. 代表性工作  

| 编号 | 论文 | 核心贡献 | 方法/框架 | 实验/评估 |
|---|---|---|---|---|
| **[3]** | *Breaking the Layer Barrier: Remodeling Private Transformer Inference with Hybrid CKKS and MPC* | 提出 **BLB** 框架，将 **CKKS 同态加密** 与 **MPC** 融合，细粒度拆解 Transformer 层并 **融合相邻线性算子**，显著降低 HE↔MPC 转换次数。 | 第一次安全的 **CKKS↔MPC 转换协议**，以及针对融合算子的 **高效矩阵乘法**。 | 在 BERT‑base/large、GPT2‑base 上实现 **通信 21×**、**延迟 13×**（GPU 加速） 的提升，优于 BOLT、Bumblebee。 |
| **[4]** | *Intellectual Property in Graph‑Based Machine Learning as a Service* | 首次系统化 **图机器学习即服务 (GMLaaS)** 场景下的 **IP 威胁与防御**，提供 **攻击/防御 taxonomy**、评估框架、基准数据集并开源 **PyGIP** 库。 | 详细划分针对 **模型** 与 **图数据** 的窃取、逆向、数据重建等威胁；实现多种防御（水印、查询限制等）。 | 在多领域图数据集上公开评测，展示库可快速复现已有攻击并验证防御效果。 |
| **[10]** | *SoK: Large Language Model Copyright Auditing via Fingerprinting* | 首次梳理 **LLM 指纹** 研究，提出 **LeaFBench** 基准，覆盖 **7 个主流基模型**、**149 个模型实例**，并加入 **13 种后开发技术**（微调、量化、系统提示、RAG 等）。 | 将指纹方法分为 **白盒（静态、前向、后向）** 与 **黑盒（无目标/有目标查询）** 两大类；提供统一评测流程。 | 实验揭示现有指纹在 **参数独立技术**（如系统提示）下效果下降，明确未来研究方向。 |
| **[18]** | *Private, Verifiable, and Auditable AI Systems* (博士论文) | 从 **隐私、可验证性、审计性** 三维度提出技术栈：**零知识证明** 用于声明可信，**MPC + TEE** 支持机密部署，**凭证/委托机制** 保障多代理交互安全。 | 系统性整合密码学原语与 AI 运行时，提供 **可审计的模型服务** 框架。 | 在基础模型与信息检索场景的原型实验展示了 **零知识声称** 与 **安全多方推理** 的可行性。 |

### 3. 科普解释  
- **同态加密（HE）** 让服务器在不解密数据的情况下完成计算，类似于在密封箱子里做数学运算；**MPC** 则把计算拆分到多方，各自只知道一小块秘密。两者结合后，既能保持 **计算效率**（线性层用 HE），又能处理 **非线性激活**（用 MPC），但 **转化成本** 是关键难点，BLB 正是通过“拆层合并”解决了这一瓶颈。  
- **模型指纹** 如同人类指纹——即使模型经过微调或量化，也能通过内部行为特征（比如激活分布）追溯来源。LeaFBench 为评测这些指纹提供了统一的“指纹实验室”。  

---  

## Ⅲ. 对抗攻击、漏洞与安全对齐：从注意力头到检索系统的防御赛道

### 1. 方向概览  
本方向汇集 **LLM 安全对齐漏洞**、**供应链投毒**、**水印鲁棒性**、**检索系统篡改** 等多维度攻击。共性趋势：  
- **攻击面日趋细粒度**（注意力头、pickle 反序列化、检索器内部编辑）。  
- **防御手段从单点检测转向 **分布式、语义层面**（如 AHD、SynGuard、DisarmRAG）。  
- **评价基准与自动化对抗生成** 正在形成（AEGIS、DisarmRAG、AEGIS Co‑evolution）。

### 2. 代表性工作  

| 编号 | 论文 | 核心贡献 | 方法/创新点 | 实验/评估 |
|---|---|---|---|---|
| **[5]** | *Safety Alignment Should Be Made More Than Just A Few Attention Heads* | 揭示 LLM 安全行为高度依赖 **少数注意力头**，通过 **RDSHA** 定位并验证这些关键头。 | **RDSHA**：基于模型 “拒绝方向”(refusal direction) 的注意力头重要性度量。提出 **AHD**（Attention Head Distribution）训练策略，使安全行为在更多头上分布。 | 在多模型上实验表明 AHD 能提升 **对 jailbreak 攻击的鲁棒性**，且不损失生成质量。 |
| **[6]** | *Addressing Deepfake Issue in Selfie banking through camera based authentication* | 将 **相机定位取证系统** 用于 **深度伪造检测**，针对线上银行自拍身份验证。 | 利用已有的 **图片相机定位** 技术（图像取证）辨别 AI 合成的人脸图像。 | 未提供数值评估（摘要），提出概念性可行路径。 |
| **[7]** | *The Art of Hide and Seek: Making Pickle‑Based Model Supply Chain Poisoning Stealthy Again* | 系统披露 **pickle 序列化** 在 AI/ML 框架中的 **供应链投毒面**，并提出 **Exception‑Oriented Programming (EOP)** 绕过技术。 | 分析 5 大框架的 **22 条加载路径**，发现 19 条未被现有扫描器捕获；提出 **133** 可利用的 **gadgets**，实现 **~100%** 绕过率。 | 负责向厂商披露，获 **$6 000** 悬赏。 |
| **[8]** | *Practical Feasibility of Gradient Inversion Attacks in Federated Learning* | 系统评估 **梯度反演攻击** 在 **现代生产级联邦学习** 场景下的实际危害。 | 对比 **旧式/过渡设计** 与 **最新高分辨率、先进模型** 的重建效果。 | 发现仅在“老旧”模型或极端假设下能出现可视化重建，生产系统风险低。 |
| **[9]** | *Every Keystroke You Make: A Tech‑Law Measurement and Analysis of Event Listeners for Wiretapping* | 将 **美国古老的窃听法** 与 **网页键盘监听** 对比，首次以法律视角量化 **键盘截获** 的合规性。 | 使用仪器化浏览器爬取 **top‑1M** 网站，检测 **JavaScript 事件监听器**。 | 发现 **38.52%** 网站装载此类监听，**3.18%** 将数据上传第三方，满足 **wiretapping** 法律标准。 |
| **[11]** | *SCAMPER – Synchrophasor Covert chAnnel for Malicious and Protective ERrands* | 发掘 **IEEE C37.118** 同步相量协议中时间戳字段的 **冗余位**，构造 **隐蔽通道** 用于攻击或防御。 | 通过修改时间戳实现 **Covert Channel**，在不影响电网运行的前提下发送信息；同样可用于嵌入 **完整性校验**。 | 在两套 **Hardware‑in‑the‑Loop** 测试平台上验证可行性。 |
| **[12]** | *Disabling Self‑Correction in Retrieval‑Augmented Generation via Stealthy Retriever Poisoning* | 提出 **DisarmRAG**，通过 **对检索器的对抗编辑**（contrastive learning）植入 **anti‑SCA（Self‑Correction Ability）指令**，压制 LLM 的自我纠错能力。 | 局部、隐蔽的 **Retriever Editing**，配合 **迭代共优化** 寻找稳健指令。 | 在 6 种 LLM 与 3 个 QA 基准上实现 **>90%** 攻击成功率，且检索器对现有检测方法保持隐蔽。 |
| **[13]** | *AI Propaganda factories with language models* | 展示 **小模型** 在 **全自动、人格化的政治宣传** 中的可行性，发现 **人格设计** 主导行为，**对抗性对话** 会激化极端内容。 | 自动化生产‑评测管线，无需人工标注；两大行为发现：**Persona > Model**、**争论情境 → 极端化**。 | 对大/小模型均有效，提示防御应聚焦 **对话级检测** 与 **协同网络打击**。 |
| **[14]** | *FlowMalTrans: Unsupervised Binary Code Translation for Malware Detection Using Flow‑Adapter Architecture* | 将 **神经机器翻译 (NMT)** 与 **Normalizing Flows** 融合，实现 **跨 ISA（指令集）恶意软件检测**，以单一 ISA（如 x86‑64）模型检测其他 ISA（IoT 设备）。 | 通过 **Flow‑Adapter** 将二进制代码映射到统一的潜在空间，再使用已有检测模型。 | 减少跨平台恶意
