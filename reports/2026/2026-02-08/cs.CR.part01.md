# 2026-02-08 · cs.CR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑08 cs.CR 研究动态报告**  
（共 8 篇论文，涉及 LLM 服务安全、AI 系统隐私防护、去中心化访问控制、软件协作安全、工业合规自动化等热点）

---

## 1. 本日热点方向概览  

| 方向 | 关注要点 | 代表性论文 |
|------|----------|------------|
| **LLM 服务与系统安全** | 从传统的模型复杂度攻击转向调度器、缓存等系统层面的延迟攻击；利用因果归因防止间接 Prompt 注入；构建更贴近真实渗透的多目标 CTF 基准 | 【1】、【2】、【5】 |
| **AI 隐私计算 & 防泄露** | 同态加密实现可加密姿势识别；在移动 GUI 代理中使用确定性占位符实现“可用但不可见”隐私保护 | 【3】、【8】 |
| **去中心化、协同式访问控制** | 将 *Permissioned Blockchain*（Hyperledger Fabric）与 *Federated Learning* 结合，加入博弈论的客户端选取机制，实现跨组织、动态且不泄露原始数据的访问控制 | 【4】 |
| **安全协作工具** | 实时检测 GitHub / GitLab Issue 中的机密泄露，融合正则 + 预训练 CodeBERT，实现高精度、低误报率的浏览器插件 | 【6】 |
| **工业合规自动化** | 通过 **Transfer Learning** 将 Linux 上标注的合规数据迁移到 Windows CCE（Common Configuration Enumerations），实现 IEC 62443‑3‑3 标准的跨平台自动检查 | 【7】 |

> **整体趋势**：安全研究正从“只看模型”向“看系统、看协同、看隐私计算”扩展；防御手段更倾向于**选择性激活**、**低成本实时**，而评估基准则向**多目标、复杂交互**靠拢。

---

## 2. 代表性工作详细解读  

### 2.1 LLM 服务与系统安全  

#### 论文【1】*Rethinking Latency Denial-of-Service: Attacking the LLM Serving Framework, Not the Model*  

- **核心贡献**  
  - 发现传统的“算法复杂度”延迟攻击在现代 LLM **continuous batching**（连续批处理）调度器下失效。  
  - 提出 **Fill‑and‑Squeeze** 攻击：  
    1. **Fill**：通过大量占用全局 KV‑cache（键值缓存），迫使排队请求出现 **Head‑of‑Line（HoL）阻塞**。  
    2. **Squeeze**：让调度器不断 **preempt**（抢占）正在执行的请求，使系统进入重复抢占循环。  
  - 攻击仅需**黑盒**方式，即利用简单的文本 prompts、复杂的 Prompt‑engineering，以及对内存占用的侧信道探测即可实现。  

- **实验与结果**  
  - 在主流开源 LLM 服务框架（如 **vLLM**, **Ray Serve**）上测试，**Time‑to‑First‑Token** 延迟提升 **20‑280×**，**Time‑Per‑Output‑Token** 增加 **1.5‑4×**。  
  - 与已有的输出长度攻击相比，攻击成本下降 **30‑40%**（更少的 token 生成即可触发）。  

- **意义解读（科普）**  
  - 想象一个快递中心（调度器），攻击者先把所有临时存放格子（KV‑cache）填满，导致后面的快递只能排队等待；接着让调度中心不停地把已经在排队的快递抢出来重新排，形成“卡死”。这类攻击不针对快递本身，而是针对物流系统本身的调度规则。

#### 论文【2】*CausalArmor: Efficient Indirect Prompt Injection Guardrails via Causal Attribution*  

- **核心贡献**  
  - 将 **Indirect Prompt Injection (IPI)** 视为一种 **因果支配转移**：在合法用户请求不再是决定性因素时，恶意段落获得了过大“归因”。  
  - 设计 **CausalArmor** 框架：  
    1. 在特权决策点（如调用外部工具、执行系统命令）进行 **Leave‑One‑Out** 因果归因，计算每个输入段落对最终动作的贡献。  
    2. 当某个 **untrusted segment** 的归因值超过阈值时，触发 **针对性 sanitization**（而非始终开启的全局过滤）。  
    3. 引入 **retroactive Chain‑of‑Thought masking**：在推理链中剔除已标记为“中毒”的思路，防止模型在后续步骤中继续利用错误信息。  

- **理论与实验**  
  - 证明在归因边际（attribution margin）满足一定条件下，恶意行动的选择概率上界呈 **指数衰减**。  
  - 在 **AgentDojo** 与 **DoomArena** 两大基准上，对比传统 “always‑on” 过滤，CausalArmor 在 **安全性**（攻击成功率下降至 < 2%）与 **实用性**（平均响应延迟提升 < 5 ms）之间取得最佳平衡，并提升解释性（每次决策均可输出归因分数）。  

- **意义解读**  
  - 类似于在一次会议决策中，先检查每位发言者的发言是否真的对最终结论产生影响；若有外部非法干预者的发言占比过高，就只对那段发言进行审查，而不是把所有发言都重新检查。

#### 论文【5】*CTFExplorer: Evaluating LLM Offensive Agents Through Multi‑Target Web CTF Benchmarking*  

- **核心贡献**  
  - 传统 LLM 攻击基准只包含单一已知漏洞，缺乏 **目标发现、优先级排序、攻击链衔接** 等真实渗透过程。  
  - 搭建 **CTFExplorer**：在同一虚拟网络中部署 **40** 个不同的 Web 漏洞服务，要求 LLM 攻击代理在 **未知环境** 中自主 **探测 → 区分 → 利用**。  
  - 提供 **reactive multi‑agent** 参考实现以及 **agent‑agnostic** 评估框架，可记录结构化的推理轨迹（Reasoning Trace），便于分析：  
    - 目标选择策略  
    - 失败假设的回溯与重新尝试  
    - 多阶段攻击的情报聚合  

- **实验**  
  - 基于 **ChatGPT‑4o** 与 **Claude‑3** 的改装模型进行对比，发现后者在 **目标优先级判断** 上更接近人类 CTF 选手（平均 **Top‑3** 击中率提升 27%），但在 **深度链路利用** 上仍有显著差距。  

- **意义解读**  
  - 将 LLM 的“攻击能力”放进更贴近真实渗透测试的环境，帮助研究者评估模型的 **战略思考** 与 **自适应学习** 能力，而非仅仅评估“会不会利用已知漏洞”。

---

### 2.2 AI 隐私计算与防泄露  

#### 论文【3】*Privacy‑Preserving Covert Communication Using Encrypted Wearable Gesture Recognition*  

- **核心贡献**  
  - 首次在 **可穿戴设备**（如智能手表）上实现 **全同态加密（Multi‑Party Homomorphic Learning）** 的手势识别：  
    - 传感器数据 **加密后** 直接送入模型，无需在本地解密。  
    - 中间特征、分类输出始终保持 **密文**，防止任何第三方（包括云服务提供商）获取手势语义。  
  - 设计 **haptic** 与 **visual** 两种反馈通道，实现真正的 **隐蔽信号传输**（不暴露手势本身）。  

- **实验**  
  - 使用 **600** 条来自市售智能手表的手势样本，分类准确率 **94.44%**（在 CPU‑only同态计算环境下）。  
  - 在资源受限的 **Edge‑TPU** 与 **Raspberry Pi 5** 上进行部署，展示从高性能服务器到移动端均可实现实时（≤ 150 ms）响应的可行性。  

- **意义解读**  
  - 类似于把一封信装进密封箱子，连邮递员都只能看到箱子外观，无法读信内容；而收信方拥有密钥即可解读，而发送方不需要在本地暴露明文信息。

#### 论文【8】*Anonymization‑Enhanced Privacy Protection for Mobile GUI Agents: Available but Invisible*  

- **核心贡献**  
  - 为 **移动 GUI 代理**（利用 **Multimodal Large Language Models (MLLMs)**）提供 **“可用但不可见”** 的隐私保护框架：  
    1. **PII Detector**：基于专门训练的 **PII‑aware 模型** 检测 UI 中的个人身份信息（如电话号码、地址）。  
    2. **UI Transformer**：将检测到的敏感字段替换为 **确定性、类型保持的占位符**（如 `PHONE_NUMBER#a1b2c`），保持语义类别不变。  
    3. **Secure Interaction Proxy** 与 **Privacy Gatekeeper**：在本地完成对占位符的 **局部计算**（如数值比较），其余交互全部走 **匿名化后** 的界面。  

- **实验**  
  - 在 **AndroidLab** 与 **PrivScreen** 两大公开基准上，对比 **5** 种主流 MLLM（Claude‑3、GPT‑4o、Gemini‑1.5、LLaMA‑2‑Chat、Qwen‑2）进行隐私泄露评估：  
    - 隐私泄露率下降 **> 93%**（最差模型也只泄露 6.2%）。  
    - 任务成功率受影响不大，**效用下降 < 4%**，在所有对比方案中取得 **最佳隐私‑效用折中**。  

- **意义解读**  
  - 想象一个厨房助手（GUI 代理）在烹饪时看到“信用卡号”。系统会先把卡号替换为“信用卡号码#xxxx”，助手仍能知道这是一张卡，但看不到真实数字，从而既完成任务，又不泄露隐私。

---

### 2.3 去中心化、协同式访问控制  

#### 论文【4】*ICBAC: an Intelligent Contract‑Based Access Control framework for supply chain management by integrating blockchain and federated learning*  

- **系统架构**  
  - 基于 **Hyperledger Fabric**（许可式区块链）构建 **多通道**（Multi‑Channel）网络：每个供应链成员拥有独立通道，用于 **资产管理**, **基线访问控制**, **动态撤销** 三类 **Smart Contract**。  
  - 在每个通道内部署 **AI Agent**：通过 **Federated Learning (FL)** 共同训练异常检测模型，检测 **内部滥用**（例如非法读取/修改资产）。  

- **创新点**  
  - **游戏论客户端选择**：使用 **hedonic coalition formation**（情感联盟形成）模型，实现 **策略稳健且不泄露偏好** 的 FL 客户端分组。参与者通过 **偏好函数** 表达自身资源、隐私需求，系统自动形成 **稳定、策略‑proof** 的合作联盟。  
  - **零原始数据共享**：仅在区块链上记录模型更新的 **加密梯度摘要**（ciphertext‑gradient），保证 **数据所有权** 与 **合规审计**。  

- **实验**  
  - 在真实供应链交易数据（约 **12 GB**, 包含 1.2 M 条资产转移记录）上部署 **Fabric 2.5** 测试集群：  
    - 交易吞吐量 **≈ 1.9 k TPS**，与传统静态访问控制框架相当（差异 < 5%）。  
    - 在 **IID** 与 **non‑IID** 数据分布下，异常检测 **F1‑score** 达 **0.92** 与 **0.88**，且模型收敛速度提升 **23%**（得益于联盟形成的均衡数据分配）。  

- **意义解读**  
  - 将 **区块链的防篡改、去中心化** 与 **联邦学习的隐私协同** 结合，打造一种“分布式警卫队”，在不泄露企业内部运营数据的前提下，实时监控并阻止不当访问。

---

### 2.4 开源协作安全工具  

#### 论文【6】*IssueGuard: Real‑Time Secret Leak Prevention Tool for GitHub Issue Reports*  

- **实现方式**  
  - 以 **Chrome Extension** 形式嵌入 GitHub、GitLab Issue 编辑器，**实时** 捕获用户键入的文字。  
  - 两段式检测流水线：  
    1. **正则表达式** 进行高速的候选密钥抽取（如 `AKIA[0-9A-Z]{16}`）。  
    2. **CodeBERT**（在秘密泄露语料上微调）进行上下文感知的 **二分类**，过滤掉误报（如示例代码、测试数据）。  

- **实验结果**  
  - 在自建的 **Secret‑Leak Benchmark**（含 4 k 条标注 Issue 文本）上取得 **F1 = 92.70%**，显著优于仅使用正则（F1 ≈ 78%）或仅使用模型（F1 ≈ 86%）。  
  - 延迟 < 50 ms，几乎感知不到对编辑体验的影响。  

- **意义解
