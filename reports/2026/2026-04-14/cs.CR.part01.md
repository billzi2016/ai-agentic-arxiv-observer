# 2026-04-14 · cs.CR · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑04‑14  cs.CR（密码学与安全）每日研究动态报告**  
（共 28 篇论文，全文基于摘要信息撰写，未作任何推断或杜撰）

---

## Ⅰ. 当日热点概览

| 主题 | 关联论文 | 关键技术/核心贡献 |
|------|----------|-------------------|
| **LLM 隐私与安全** | 1、2、4、6、7、8、11、16、17、22 | 同态加密推理、神经‑符号验证、可信时间水印、模板模糊（TemplateFuzz）攻击防御、激活密钥访问控制、双模守卫（WebAgentGuard）、激活向量后门、跨尺度交叉注意力检测、语义‑字符双空间扰动、认知‑执行分离（Parallax） |
| **密码学与后量子** | 1、14、21、24 | Lattice‑Based 同态加密、Crypto‑Agility Maturity Model 评估、GSRS/GLRS 可区分性、结合字符串学的机器学习密码分析 |
| **区块链/跨链欺诈检测** | 9、10 | 多链欺诈账户检测（UniDetect）与子集训练隐私泄漏（CoLA） |
| **数据匿名化与取证** | 3、5、15 | 屏幕再捕获防护、IOC → Regex 自动化、层级化外包 K‑匿名验证 |
| **AI 代理与自动化红队** | 8、16、22、25 | 多模守卫、跨尺度后门检测、认知‑执行分离、LLM‑驱动硬件电路混淆 |
| **工业控制/车联网安全** | 13、27、28 | AV 可靠架构、CEA（受控环境农业）威胁模型、GOOSE 网络异常检测 |
| **密码学结构分析** | 21、24 | GSRS/GLRS 区分器、神经字符串学对 EChaCha20 的结构性分析 |
| **密码学与安全评估方法** | 12、14、19、20、23、26 | 自修改代码防篡改、密码敏捷性模型改进、DP 对联邦学习 Membership Inference、ABAC 可解释性、逻辑漏洞自动修复框架、Honeypot 协议 |
| **密码破解与密码安全** | 18 | LLM‑驱动密码猜测的进化式提示优化 |

> **总体趋势**：  
> 1️⃣ **“LLM + 安全”** 仍是跨学科的最大热点，涉及从 **加密推理**、**形式化验证** 到 **模型后门/提示注入** 的全链路防护；  
> 2️⃣ **后量子加密** 与 **密码学结构辨识** 逐步进入实际系统（如同态加密在 LLM 推理中的落地、GSRS/GLRS 可区分性分析）。  
> 3️⃣ **跨链/跨域** 资产安全（UniDetect）与 **隐私面向数据子集选择**（CoLA）体现了对 **数据供应链** 的新关注。  
> 4️⃣ 在 **工业控制、自动驾驶、智能农业** 等关键基础设施上，**实时异常检测** 与 **防篡改机制**（如 GO​OSE、AV Resilient Architecture、Self‑Modifying Code）得到进一步深化。  

下面按主题逐篇展开说明。

---

## Ⅱ. LLM 隐私、可信推理与防御技术

### 1. 同态加密驱动的 LLM 推理  
**论文 1 – “Fully Homomorphic Encryption on Llama 3 model for privacy preserving LLM inference”**  

- **背景**：LLM 推理过程中的数据泄露（如 data‑poisoning、prompt‑injection、模型窃取）在量子攻击前景下尤为严重。  
- **贡献**：把 **Post‑Quantum Lattice‑Based Homomorphic Encryption (HE)** 通过 **concrete‑ml** 库嵌入 LLaMA‑3 推理管线，对模型的若干层进行 **全同态加密 (FHE)** 保护。  
- **实现细节**：在 transformer 的关键层插入 HE 加密/解密算子，保持模型结构不变。  
- **实验**：在 i9 CPU 上实现 **237 ms** 的端到端延迟，等价 **80 tokens/s**，文本生成准确率最高 **98 %**，验证了 **FHE‑Secured LLM** 的可行性。  

> **意义**：首次在大规模语言模型推理阶段完成 **端到端全同态加密**，为面向后量子威胁的 AI 服务提供了实用路径。

### 2. 神经‑符号闭环验证  
**论文 2 – “COBALT‑TLA: A Neuro‑Symbolic Verification Loop for Cross‑Chain Bridge Vulnerability Discovery”**  

- **核心**：将 **LLM** 与 **TLA⁺** 模型检查器 **TLC** 形成 **REPL** 循环。LLM 生成 **有界 TLA⁺** 规范，TLC 充当 **语义 Oracle**，返回结构化错误轨迹并回写 LLM 上下文，实现 **迭代收敛**。  
- **实验**：针对三个跨链桥（包括 1.9 亿美元的 Nomad 漏洞）仅 **2 次迭代** 即达成 **BUG_FOUND**，TLC 平均执行 **<0.30 s**。系统自行发现 **Optimistic Relay Attack**（人类基线未覆盖），证明 **确定性证明反馈足以抑制 LLM 幻觉**。  

### 3. 可信时间水印  
**论文 4 – “TimeMark: A Trustworthy Time Watermarking Framework for Exact Generation‑Time Recovery from AIGC”**  

- **问题**：现有基于 token 分布的水印在多比特（如时间戳）场景下检测概率不确定且易被伪造。  
- **创新**：提出 **可信水印** 概念，采用 **加密密钥随时间演化** 的方式，将时间信息编码为 **非存储随机位串**，并结合 **两阶段编码 + 纠错码** 实现 **100 %** 的时间恢复准确率。  
- **安全性**：水印与时间 **解耦**，不产生统计特征；抗用户侧统计攻击、提供监管机构监管的 **不可伪造** 时间证据。  

### 4. 模板层面模糊攻击与防御  
**论文 6 – “TEMPLATEFUZZ: Fine‑Grained Chat Template Fuzzing for Jailbreaking and Red Teaming LLMs”**  

- **攻击面**：以前的 jailbreak 主要针对 prompt 本身，忽视 **聊天模板**（system / user / assistant 角色标签）的安全性。  
- **方法**：  
  1. **元素级变异规则** 生成多样化模板；  
  2. **启发式搜索** 导向攻击成功率（ASR）提升，同时保持模型精度；  
  3. **主动学习** 构造轻量规则‑based Oracle 用于快速评估。  
- **实验**：在 12 种开源 LLM 上实现 **ASR 98.2 %**，模型准确率仅下降 **1.1 %**；在 5 款商用 LLM（不可直接修改模板）仍得到 **90 %** 平均 ASR。  

### 5. 动态密钥空间激活控制  
**论文 7 – “SpanKey: Dynamic Key Space Conditioning for Neural Network Access Control”**  

- **思路**：在 **中间激活** 注入 **低维密钥子空间**，使用 **基矩阵 B** 定义子空间，训练时随机抽取 **系数 α** 形成合法密钥 `k = αᵀB`，非法密钥则在子空间外。  
- **实现**：提供 **加法/乘法映射** 与强度 `γ` 参数，利用 **Deny Loss** 约束非法密钥的激活能量。  
- **实验**：在 CIFAR‑10（ResNet‑18）和 MNIST 上展示 **有效区分**，并给出 **Beta‑energy split**、**margin‑tail** 两个分析结果，说明当前机制仍非完整安全定理，但具备 **轻量化门控** 效果。  

### 6. 双模守卫模型（WebAgentGuard）  
**论文 8 – “WebAgentGuard: A Reasoning‑Driven Guard Model for Detecting Prompt Injection Attacks in Web Agents”**  

- **场景**：基于 **视觉‑语言模型 (VLM)** 的网页自动代理面临 **HTML / Screenshot** 中嵌入的提示注入。  
- **框架**：主代理并行运行 **Guard Agent**，负责 **多模态** 提示注入检测，防止主代理“自我防御”失效。  
- **数据**：利用 **GPT‑5** 合成 164 主题、230 种 UI 风格的多模态数据集。  
- **训练**：先 **推理强化** 的监督微调，再进行 **RL** 调优。  
- **结果**：在多项基准上 **持续超越强基线**，且对主代理的 **延迟几乎为零**。  

### 7. 激活向量后门（Stealthy Backdoor）  
**论文 11 – “Compiling Activation Steering into Weights via Null‑Space Constraints for Stealthy Backdoors”**  

- **问题**：现有后门通过 **token‑level 前缀** 触发，易被稳健解码器抵消。  
- **方案**：提取 **Steering Vector**（区别合规 vs. 拒绝行为的内部表征），将其 **编译进权重**，仅在触发词出现时生效。  
- **安全手段**：**Null‑Space Constraint** 确保该编辑在干净输入上保持 **沉默**（不影响正常性能）。  
- **实验**：在多种安全对齐 LLM 与 jailbreak 基准上实现 **高攻击成功率**，而 **非触发时安全性** 与 **通用效用** 均未受影响。  

### 8. 跨尺度交叉注意力检测（SET）  
**论文 16 – “Scaling Exposes the Trigger: Input‑Level Backdoor Detection in Text‑to‑Image Diffusion Models via Cross‑Attention Scaling”**  

- **洞察**：对 **cross‑attention** 加入 **尺度扰动** 时，正常与后门输入在 **去噪步骤** 上会呈现 **响应差异**（CSRD）。  
- **检测框架**：称为 **SET**，通过多尺度扰动生成 **响应‑offset 特征**，用少量干净样本学习 **Benign Response Space**，随后以 **偏差距离** 判别是否为后门。  
- **性能**：在多种攻击、触发类型、模型配置下 **AUROC 提升 9.1 %**、**ACC 提升 6.5 %**，尤其在 **隐蔽触发** 场景表现突出。  

### 9. 语义‑字符双空间扰动（PromptFuzz‑SC）  
**论文 17 – “DeepSeek Robustness Against Semantic‑Character Dual‑Space Mutated Prompt Injection”**  

- **攻击模型**：将 **语义改写**（同义句、词序）与 **字符层 obfuscation**（零宽字符、编码变形）组合，形成 **双空间** 变异。  
- **搜索策略**：**ε‑greedy + hill‑climbing** 混合，寻找高效对抗 **DeepSeek** 的提示。  
- **评估指标**：MSR（Misuse Success Rate）、AQS（Average Queries to Success）与 **Stealth**（隐蔽性）。  
- **结果**：双空间变异在 **MSR 平均 0.189**、峰值 **0.375**，比单维（仅语义或仅字符）分别提升 **12.5 %** 与 **5.6 %**，在查询成本与隐蔽性之间取得较好平衡。  

### 10. 认知‑执行分离（Parallax）  
**论文 22 – “Parallax: Why AI Agents That Think Must Never Act”**  

- **核心思想**：**Prompt‑level防护** 对具备 **执行能力** 的 AI 代理（文件、命令、网络请求）根本无效。提出 **四大原则**：  
  1. **Cognitive‑Executive Separation**：思考模块与执行模块严格分离；  
  2. **Adversarial Validation with Graduated Determinism**：多层独立验证器拦截执行指令；  
  3. **Information Flow Control**：敏感度标签随数据流动；  
  4. **Reversible Execution**：记录可回滚状态。  
- **实现**：开源 **OpenParallax**（Go 语言），并提出 **Assume‑Compromise Evaluation** 评估方法（完全绕过认知层）。  
- **实验**：在 280 条跨 9 类攻击的基准中，默认配置 **拦截率 98.9 %**，最高安全模式 **100 %**，且 **误报 0**。  

---

## Ⅲ. 区块链跨链欺诈与机器学习隐私泄漏

### 1. 多链欺诈账户检测  
**论文 9 – “UniDetect: LLM‑Driven Universal Fraud Detection across Heterogeneous Blockchains”**  

- **目标**：跨链 DeFi 诈骗资金 **跨平台聚合**，单链监控失效。  
- **方法**：利用 LLM 生成 **通用交易摘要文本**（适用于任意链），结合 **两阶段交替训练**，让模型同时学习 **文本证据** 与 **交易图结构**。  
- **实验**：在多条链上 **KS（Kolmogorov‑Smirnov）提升 5.57‑7.58**，零样本跨链检测 **召回率 94.58 %**，并在非链数据上 **F1 提升 6.06 %**，展示 **跨域迁移** 能力。  

### 2. 子集训练隐私泄漏（CoLA）  
**论文 10 – “CoLA: A Choice Leakage Attack Framework to Expose Privacy Risks in Subset Training”**  

- **新视角**：子集训练（核心‑样本选择）常被视作 **隐私减轻** 手段，本文证明其本身泄露 **选择成员信息**。  
- **攻击框架**：CoLA 定义两类攻击：  
  - **Subset‑aware Side‑channel
