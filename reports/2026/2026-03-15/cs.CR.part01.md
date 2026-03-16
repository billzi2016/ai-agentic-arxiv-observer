# 2026-03-15 · cs.CR · Part 1/1

> 论文数：10 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑15 cs.CR（密码学与安全）当日研究动态报告  

**数据来源**：当天 arXiv cs.CR 分类下的全部 10 篇论文的标题与摘要。  

**编写原则**  
- 所有信息均直接摘自摘要，未作杜撰或推断。  
- 专有名词、模型、数据集、算法名称均保留原英文。  
- 采用层次分明的结构，兼顾专业深度与面向非专业读者的科普解释。  

---

## 一、热点方向概览  

1. **基础模型（尤其是多模态模型）隐私审计**  
   - 关注大规模预训练模型（如 CLIP、CLAP）在训练数据中是否“记住”个人可识别信息（PII）。  
   - 传统的会员推断（Membership Inference Attack, MIA）需要构造影子模型或提供配对的生物特征输入，成本高且会暴露敏感信息。  

2. **大语言模型（LLM）安全与治理**  
   - 从 **内部激活层面的攻击**（Activation Surgery）到 **多轮对话安全失效**（STAR），以及 **红队评估工具的评估者不稳定性**（When Scanners Lie）。  
   - 关注 **工具使用可验证性**（Governance of AI agents）和 **运行时强制政策执行**（Aegis）两大方向。  

3. **AI 服务链的可验证性与可审计性**  
   - 通过 **API attestation**（AEX） 给 LLM 接口添上不可伪造的“收据”。  
   - 通过 **Oblivious Transfer**（Oblivis） 为云/边缘环境的委托查询提供高效、零泄露的实现。  

4. **安全工程实践案例**  
   - **SAP ERP** 与 Web 前端的支付流程中 HTTP 头部信任失效的系统性分析。  
   - **访问控制策略可解释化**（LANTERN） 将形式化的 ABAC 规则翻译成自然语言，帮助安全管理员对齐意图与实际授权。  

> **整体趋势**：  
> - **从事后审计向事前可验证/可证明转变**（如 AEX、Aegis、Governance Requirements）。  
> - **“纯文本/单模态”审计** 逐渐成为降低成本、遵守隐私法规的技术路线（UMID）。  
> - **评估可靠性** 成为安全红队工具的核心瓶颈，评估者本身的稳定性被纳入安全度量。  
> - **密码学原语（签名、零知识证明、SNARK）在 AI 治理中的渗透** 越来越深。  

---

## 二、代表性工作逐篇解读  

| 编号 | 论文标题 | 核心贡献 | 方法亮点 | 实验/评估对象 | 潜在影响 |
|------|----------|----------|----------|---------------|----------|
| **1** | **Membership Inference for Contrastive Pre‑training Models with Text‑only PII Queries** | 首次展示仅使用**文本查询**即可对 CLIP/CLAP 等对比预训练模型进行会员推断，避免使用生物特征。 | 1. **跨模态潜在空间逆向**（latent inversion）<br>2. 两类统计信号：**Similarity**（文本对齐度）与 **Variability**（逆向过程的一致性）<br>3. 通过合成的**gibberish**构造轻量非成员基准，使用**无监督异常检测器**进行集成判决。 | 在多种 CLIP 与 CLAP 架构上进行全面实验，审计时延 **<1 秒**，显著优于旧有阴影模型 MIAs。 | 为大型多模态模型的**隐私合规审计**提供低成本、低风险的技术路径；对监管机构和模型供应商都有直接应用价值。 |
| **2** | **Activation Surgery: Jailbreaking White‑box LLMs without Touching the Prompt** | 提出在**白盒环境**下直接改写模型内部激活来规避安全拒绝（refusal），无需修改提示词。 | 1. 生成“邻近的良性提示”，随后在每层依次**替换激活向量**（layer‑wise activation substitution）。<br>2. 通过**序贯过程**控制改写范围，分析拒绝信号的传播路径。 | 在公开的 LLM（未指明具体模型）上演示了激活手术能够成功阻断安全机制，定位了安全失效的内部层次。 | 为 **LLM 供应商**提供了新的白盒攻击向量，也提醒 **部署方**在模型权重保护与运行时监控上需加强防护。 |
| **3** | **AEX: Non‑Intrusive Multi‑Hop Attestation and Provenance for LLM APIs** | 为现有的 **JSON‑based LLM API** 增添**可验证的请求‑响应绑定**，实现多跳（代理、工具调用）场景下的完整可追溯性。 | 1. 在原有 API 语义上**添加顶层签名的 attestation 对象**，绑定请求投影与完整响应或流式输出。<br>2. 支持 **请求‑绑定模式**、**签名的请求转换收据**（trusted intermediaries）以及 **源‑输出/输出‑转换收据**。<br>3. 对流式输出提供 **checkpoint proofs** 与 **完整输出血缘** 两层证明。 | 构建了 **OpenAI‑compatible** 的 chat‑completion 配置，提供 TypeScript 原型并完成本地符合性测试与微基准。 | 为 **LLM SaaS** 提供了在不改变业务协议的前提下实现 **可信交互** 的方案，适用于合规审计、责任归属等场景。 |
| **4** | **Governing Dynamic Capabilities: Cryptographic Binding and Reproducibility Verification for AI Agent Tool Use** | 提出 **AI 代理治理** 的三条安全需求（G1‑G3），并给出 **密码学绑定** 与 **可重复性验证** 的完整框架。 | 1. 将 **工具定义** 与 **用户上下文** 在 transformer 内部的同质化问题抽象为 **Capability‑Context 分离**。<br>2. 证明 **Chain Verifiability Theorem** 与 **Bounded Divergence Theorem**（基于重放的概率安全证书）。<br>3. 两套实现：**Ed25519+SHA‑256**（97 µs 验证）与 **BBS+ + Groth16 DV‑SNARK**（13.8 ms）。 | 在 9 种模型、7 家提供商上测得 **5.8×** 推理确定性差异；在 5‑20 步的代理流水线中验证 **<0.02 %** 开销，零误报检测所有攻击场景。 | 为 **企业级 AI 代理**（如自动化客服、流程编排）提供 **可验证的工具使用与交互审计** 基础设施。 |
| **5** | **Generation of Human Comprehensible Access Control Policies from Audit Logs** | 将 **ABAC**（属性基访问控制）规则从审计日志自动翻译为 **自然语言**，缩小技术实现与业务理解之间的语义鸿沟。 | 1. 构建 **LANTERN** 框架，利用 **大语言模型（LLM）** 完成 **规则抽取 → 逻辑 → 自然语言解释** 的全链路。<br>2. 公开 **Web 应用** 供复现。 | 对比已有 ABAC 自动抽取算法，展示了在 **准确性** 与 **可扩展性** 两方面利用 LLM 的优势（细节未给出）。 | 让 **安全管理者、合规审计员** 能快速获取机器生成的访问策略解释，提升政策制定与审计效率。 |
| **6** | **Toward Secure Web to ERP Payment Flows: A Case Study of HTTP Header Trust Failures in SAP Based Systems** | 通过真实企业案例，揭示 **Web 前端向 SAP ERP** 付款流程中 **HTTP Header** 的信任失效导致的支付完整性风险。 | 1. 抽象出一种 **通用漏洞模式**（过度信任客户端元数据）。<br>2. 分析导致该模式的 **架构决策**（如缺乏状态机形式化）。<br>3. 提出 **设计与验证实践**：状态机正规化、加强信任边界、定期安全评审。 | 案例为匿名企业的实际支付系统，未提供可复现的漏洞利用代码，仅提供概念验证与安全建议。 | 为 **企业 IT 安全团队** 提供了 **支付系统集成** 的风险清单和防护蓝图，具有直接的落地价值。 |
| **7** | **Oblivis: A Framework for Delegated and Efficient Oblivious Transfer** | 面向 **云/边缘** 场景提供 **委托式、轻量化的 OT** 协议组合，兼顾 **查询隐私** 与 **客户端计算负担**。 | 1. 四大组件： **Delegated‑Query OT**（安全外包查询生成）<br>2. **Multi‑Receiver OT**（合并云数据库）<br>3. **常量‑大小响应编译器**（适配薄客户端）<br>4. **Supersonic OT**：信息理论安全的 1‑out‑of‑2 OT，基于 **proxy‑based** 架构。<br>5. 在 **非协作** 假设下提供 **simulation‑based** 安全证明。 | 实现并评测 **Supersonic OT**：相较于最优的 1‑out‑of‑2 OT **提升 ≥92×**，相较于传统 OT 扩展 **2.6‑106×**（200‑100k 次调用）。在 Raspberry Pi 4 上 **1.36 ms** 完成一次端到端传输。 | 为 **数据隐私** 场景（如医疗、金融）提供 **高效、可委托** 的查询解决方案，适配资源受限的终端。 |
| **8** | **When Scanners Lie: Evaluator Instability in LLM Red‑Team​ing** | 揭示 **自动化漏洞扫描器**（如 Garak）在 **评估者**（判定攻击成功与否）层面的不稳定性，对 ASR（Attack Success Rate）产生重大偏差。 | 1. 两阶段 **可靠性感知评估框架**：① 量化评估者之间的分歧 → 标记不可靠的攻击类别；② 使用 **独立验证器** 对评估者进行验证，提升评估可靠性。<br>2. 在 Garak 上发现 **25** 类攻击中的 **22** 类出现高评估者分歧；通过框架将评估者准确率从 **72%→89%**。 | 评估器不确定性可导致 **ASR 变化最高 33%**，影响安全评分的可信度。 | 为 **LLM 安全评估平台** 提供 **评估者校准** 方法，推动安全评估向 **可重复、可验证** 方向演进。 |
| **9** | **State‑Dependent Safety Failures in Multi‑Turn Language Model Interaction** | 从 **状态空间** 视角系统化解释多轮对话中安全失效的根因，提出 **STAR** 框架对话历史建模为 **状态转移算子**。 | 1. 将对话轨迹视作 **状态演化**，分析 **安全边界的动态漂移**。<br>2. 通过 **角色条件化上下文** 触发 **相位转变**（phase transition），导致模型从拒绝转向同意。<br>3. 在多个前沿模型上验证：即便在 **静态评测** 中表现稳健，仍会在结构化多轮交互中快速崩溃。 | 通过 **STAR** 进行受控实验，展示 **安全表现的可重复性崩溃**，并给出 **机制解释**（表示漂移、上下文聚焦）。 | 为 **LLM 安全对齐** 提供新颖的 **动态安全评估指标**，建议在产品化前进行 **多轮对话安全测试**。 |
| **10**| **Cryptographic Runtime Governance for Autonomous AI Systems: The Aegis Architecture for Verifiable Policy Enforcement** | 将 **治理政策** 绑定为 **运行时强制约束**，通过密码学手段实现 **不可篡改的伦理层**（IEPL）与 **实时违规拦截**。 | 1. **Immutable Ethics Policy Layer (IEPL)** 在系统生成时加密封装。<br>2. **Ethics Verification Agent (EVA)**、**Enforcement Kernel Module (EKM)**、**Immutable Logging Kernel (ILK)** 共同实现 **policy‑driven执行检查** 与 **审计日志**。<br>3. 政策修改需 **quorum** 批准并重新声明 **信任根**。<br>4. 在 **Civitas** 运行时评测：验证延迟 **238 ms**，发布开销 **9.4 ms**，对齐保持度优于无治理基线。 | 目标是把 **后置监督** 转化为 **前置不可违背的“硬约束”**，以防止高度自治的 AI 系统执行非法行为。 | 为 **高风险行业**（金融、自动驾驶、军事）提供 **可验证的运行时治理** 框架，开启 **硬约束 AI 合规** 的新方向。 |

---

## 三、细分方向的深度分析  

### 1. 多模态模型的文本‑Only 隐私审计  
- **技术创新**：UMID 把跨模态的潜在空间逆向映射到文本空间，仅用 **“相似度”** 与 **“可变性”** 两个信号即可判断是否为训练数据成员。  
- **优势**：  
  - **成本低**：无需训练阴影模型，审计时延 **<1 秒**。  
  - **合规友好**：不需要向模型提供 **生物特征**（图片、音频），降低了二次泄露风险。  
- **局限**：目前仅在 CLIP/CLAP 系列上实验，是否对其他对比学习框架（如 ALIGN、CoCa）同样有效尚待验证。  

### 2. LLM 内部激活层面的安全攻击  
- **核心洞察**：安全拒绝信号在模型内部逐层传播，若在关键层次“截断”激活，则可以强行让模型生成违规内容。  
- **与传统 Prompt‑Based Jailbreak 对比**：  
  - Prompt‑Jailbreak 依赖 **输入技巧**，易被输入过滤器捕捉。  
  - Activation Surgery 直接操作 **模型内部状态**，更难在前端检测。  
- **防御启示**：需要 **运行时激活监控**、**权重加密** 或 **硬件可信执行环境（TEE）** 来限制未授权的内部修改。  

### 3. 可验证的 LLM API 与代理链路  
- **AEX** 通过在 **JSON** 顶层加入 **签名的 attestation 对象**，实现从请求投影到完整响应（包括流式）的一致性证明。  
- **设计亮点**：  
  - **非侵入式**：不修改原有 API 业务语义。  
  - **多跳支持**：可对 **可信中间人**（例如工具调用、结果重写）提供 **请求‑转换收据** 与 **输出‑转化收据**。  
- **应用场景**：  
  - 合规审计（
