# 2025-01-16 · cs.CR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑01‑16 cs.CR 研究动态报告  

**本报告仅依据当天 9 篇论文的标题与摘要撰写，未加入任何外部信息或推测。**  
所有专有名词、模型名称、数据集、算法等均保留英文原文，不作翻译。

---

## Ⅰ 热点方向概览  

| 大类 | 涉及论文（编号） | 研究核心 |
|------|----------------|----------|
| **低功耗物联网（IoT）运行时安全** | ① | 在资源极其受限的设备上实现实时控制流完整性（CFI）监测。 |
| **卫星导航系统（GNSS）安全** | ② | 揭露 Galileo OSNMA 协议的两大漏洞并提出可实践的欺骗攻击。 |
| **人工智能模型版权与防御** | ③、⑦ | ③ 提出无需再训练的模型水印（Neural Honeytrace）；⑦ 通过细调接口的损失信息实现优化式 Prompt Injection。 |
| **安全的分布式数据处理** | ④、⑥ | ④ 设计面向多服务器的 oblivious join（Jodes）；⑥ 用全同态加密（FHE）在不泄露轨道数据的前提下进行 LEO 卫星碰撞风险分析。 |
| **传统密码学构造** | ⑤ | 利用 5‑变量 cellular automata 规则迭代构造 9‑变量加密布尔函数并系统分析其密码学属性。 |
| **量子抗性数字身份** | ⑧ | 提出面向 Web 3.0 与数字孪生的量子安全身份体系（W3ID），并在哈希层面加以强化。 |
| **网络入侵检测规则工程** | ⑨ | 从 SOC（Security Operations Center）实务出发，总结 NIDS 规则设计的六大原则并验证其对误报/漏报的影响。 |

> **总趋势**  
> 1. **“安全即服务”向 **“可验证的实时防御”** 演进**：从传统的事后检测（远程校验、签名）转向在设备/系统内部实时监控（EILID、Jodes）。  
> 2. **隐私/保密计算技术的落地**：全同态加密（CKKS）与安全多方计算思路正被用于实际业务场景（LEO 碰撞风险、分布式 Join）。  
> 3. **AI 安全边界的细化**：在模型所有权保护（Watermark）和模型误用（Prompt Injection）两端，各自出现了“无需再训练的轻量化水印”和“利用细调服务泄露的梯度/损失信息”两类新攻击/防御手段。  
> 4. **新兴硬件/协议安全审计**：GNSS（Galileo）与量子安全（W3ID）都体现了对基础设施安全的深度审视，尤其是对未来量子冲击的前瞻性布局。  

下面分主题展开，先概述同类论文的共性，再逐篇说明各自的创新点与实验/实现细节。

---

## Ⅱ 低功耗物联网运行时完整性  

### 共同背景  
* 在 **low‑end IoT** 设备上，传统的 **remote attestation** 只能在启动或特定时点检查代码完整性，无法阻止 **run‑time**（运行时）攻击。  
* **Control‑flow integrity (CFI)** 是防止攻击者劫持程序执行的关键技术，但对资源受限的 MCU 来说实现代价极高。  
* 现有的 **Control‑flow attestation (CFA)** 仍依赖与外部验证者的通信，导致 **实时性** 与 **安全性** 的权衡不佳。

### 论文 ① – **EILID: Execution Integrity for Low‑end IoT Devices**  
1. **核心贡献**  
   * 在 **CASU**（一种基于预防的 hybrid Root‑of‑Trust）之上，构建 **EILID**，实现 **fine‑grained backward‑edge** 与 **function‑level forward‑edge** CFI。  
   * 引入 **semi‑automatic code instrumentation** 与 **secure shadow stack**，在保持极低硬件开销的前提下实时监控控制流违例。  
2. **技术要点**  
   * **代码插桩**：编译阶段自动在每个函数入口/返回点插入检查指令，避免人工逐函数标记。  
   * **影子栈**：在受保护的只读/只写区域维护真实调用栈的镜像，任何异常弹栈都会被检测到。  
   * **Hybrid RoT**：CASU 提供的不可变代码基座与 EILID 的动态监控相结合，实现“预防 + 监测”双重保障。  
3. **实验与评估**  
   * 在典型的 **ARM Cortex‑M0/M3** 微控制器上实现，测量了 **运行时开销**（约 5% CPU）与 **内存占用**（< 2 KB），满足低功耗设备的资源约束。  
   * 对比已有 CFA 方案，EILID 可在攻击发生的瞬间本地阻断，避免了依赖网络往返的延迟。  

> **对非专业读者的说明**：  
> 想象你的智能灯泡内部装了一个“安全守卫”，它不停检查灯泡内部的程序是否按预定的“路线”走。一旦发现有人偷偷改写了指令，让灯泡做不该做的事（比如发射无线信号），守卫会立即把它停下来，而不需要把灯泡信息发回云端等回应。EILID 就是把这种守卫装进了最简陋的芯片里。

---

## III 卫星导航系统安全（GNSS）  

### 共同背景  
* **Galileo** 是欧盟的全球导航卫星系统（GNSS），其 **Open Service Navigation Message Authentication (OSNMA)** 旨在为公开服务提供防篡改的认证。  
* 现有研究多聚焦于 **密钥管理** 与 **加密强度**，对协议实现细节的攻击尚少。

### 论文 ② – **Practical Spoofing Attacks on Galileo Open Service Navigation Message Authentication**  
1. **发现的漏洞**  
   * **Artificially‑manipulated Time Synchronization (ATS)**：攻击者可伪造信号或本地参考时间（LRT），仍满足协议要求的 **time synchronization (TS)** 条件。  
   * **Interruptible Message Authentication (IMA)**：在接收破损消息（可能由攻击导致）时，认证过程会被中断，随后恢复后仍能成功验证。  
2. **攻击原型**  
   * **TS‑comply Replay (TSR) Attack**：分为 **real‑time** 与 **non‑real‑time** 两种变体，攻击者在严格遵守 TS 规则的前提下重放旧信号。  
   * **TS‑comply Forgery (TSF) Attack**：利用已泄露的密钥伪造符合 OSNMA 格式的消息，同时篡改受害者的 LRT，使其仍满足 TS 规则，最终实现位置伪造。  
   * **Concatenating Replay (CR) Attack**：基于 IMA 漏洞，攻击者将多段重放信号拼接，使接收方仍能通过导航数据的完整性校验。  
3. **实验验证**  
   * 使用 **Septentrio** 商业 Galileo 接收机、两部 **Software‑Defined Radio (SDR)** 设备、开源 **Galileo‑SDR‑SIM** 与 **OSNMA‑lib** 软件进行 **现场实验**。  
   * 结果表明：所有三类攻击均成功绕过 OSNMA 验证，尤其 **TSF** 能将受害者定位到任意坐标。  

> **通俗解释**：  
> 想象你在使用手机 GPS 导航，系统会核对卫星发来的“这条路是安全的”信息。论文展示了两种“作弊手段”：一种是把旧的卫星信号重新播放，但仍让手机认为时间是对的；另一种是直接造假信号，让手机误以为自己在别的地方。作者用真实的卫星接收机演示了这些手段的可行性，提醒我们现有认证还不够安全。

---

## IV AI 模型版权与 Prompt Injection  

### 共同背景  
* **Model extraction**（模型盗取）与 **prompt injection**（提示注入）是当前大模型（LLM）部署后最常见的两类安全威胁。  
* 前者关注 **所有权证据**（watermark），后者关注 **模型误用**（利用 API 返回的损失信息进行攻击）。  

### 论文 ③ – **Neural Honeytrace: Plug&Play Watermarking Framework against Model Extraction Attacks**  
1. **创新点**  
   * **Plug‑and‑Play**：不需要对已有模型进行再训练（training‑free），直接在模型推理阶段植入水印。  
   * **信息论视角**：把水印视为信息传输，采用 **multi‑step transmission**，利用 **backdoor learning** 的长尾效应（少数触发样本产生显著响应）实现低成本嵌入。  
2. **性能优势**  
   * **查询次数**：在最坏情况下，仅需 **2 %** 的查询量即可完成基于 **t‑test** 的所有权验证，相比已有方法大幅降低成本。  
   * **零训练成本**：无需额外的梯度更新或数据标注，直接在推理服务中开启。  
3. **实验设置**  
   * 在多个公开的 **image classification** 与 **text generation** 模型上评估，验证了 **robustness**（对模型裁剪、蒸馏等常见提取手段的抵抗）以及 **stealthiness**（普通查询不易察觉水印触发）。  

### 论文 ⑦ – **Fun‑tuning: Characterizing the Vulnerability of Proprietary LLMs to Optimization‑based Prompt Injection Attacks via the Fine‑Tuning Interface**  
1. **攻击思路**  
   * 利用 **Fine‑tuning API**（如 **Google Gemini**）在返回的 **loss‑like values**（近似损失）上进行离散优化，搜索可以诱导模型产生恶意输出的 **adversarial prompts**。  
   * 采用 **greedy search** 在 **PurpleLlama** 基准集上进行实验。  
2. **实验结果**  
   * 在 **Gemini** 系列模型上，攻击成功率在 **65 %–82 %** 之间，显示即使是闭源、权重不可见的 LLM，也能因细调接口泄露的梯度/损失信息而被精准攻击。  
3. **安全启示**  
   * 细调接口在提供 **utility**（让用户自定义模型）时，隐式泄露了 **optimization signal**，形成经典的 **utility‑security trade‑off**。  

> **通俗解释**：  
> - **Neural Honeytrace** 相当于在模型里埋了一个“蜜罐”，只要攻击者在特定的输入上查询，就会触发独特的响应，帮助模型拥有者证明“这模型是我的”。  
> - **Fun‑tuning** 则像是黑客利用模型调教时系统给出的 “错误程度” 线索，像玩“猜数字游戏”一样不断调整提问，最终找到能让模型输出危险信息的提问方式。  

---

## V 安全的分布式数据处理  

### 共同背景  
* **Trusted Execution Environment (TEE)** 为云端分析提供了硬件隔离，但 **side‑channel** 可通过 **access pattern**（访问模式）泄露敏感信息。  
* 为防止 **oblivious computation** 带来的巨大开销，业界尝试在 **多服务器** 环境中分摊计算与通信成本，同时限制网络侧的流量泄密。  

### 论文 ④ – **Jodes: Efficient Oblivious Join in the Distributed Setting**  
1. **目标**：在 **distributed TEE** 环境中实现 **equi‑join**（等值连接）时，既要隐藏 **enclave** 内部的访问模式，又要防止 **network adversary** 通过传输量推断数据。  
2. **安全模型**：仅公开 **输入规模** 与 **输出规模**（即 **size‑leakage**），不泄露具体内容或中间统计。  
3. **算法优势**  
   * **通信成本** 与 **计算成本** 均实现 **渐进上优**（asymptotically superior）于现有最优方案。  
   * 在 **16 台服务器** 的实验环境中，**性能提升** 达到 **6 倍**。  
4. **实现细节**  
   * 利用 **oblivious sorting** 与 **masked hash partitioning** 结合，确保每台服务器在处理时看到的流量模式统一且不可关联。  

### 论文 ⑥ – **Collision Risk Analysis for LEO Satellites with Confidential Orbital Data**  
1. **挑战**：LEO 卫星碰撞风险评估需要 **精确轨道数据**，但运营商出于商业和安全原因不愿公开。  
2. **方案**：基于 **Fully Homomorphic Encryption (FHE)**，选用 **CKKS** 同态加密方案，实现 **加密域内** 的碰撞概率计算。  
3. **实现要点**  
   * 对 **轨道状态向量** 进行 **复数数值编码**，利用 CKKS 的 **近似算术** 支持高精度运算。  
   * 评估 **precision**（误差在 10⁻⁶ 量级）与 **运行时**（单次风险评估约数分钟），展示了在 **安全性** 与 **实用性** 之间的可接受平衡。  
4. **实验**  
   * 采用公开的 **LEO 星座** 数据集（如 **Starlink**），模拟多颗卫星的相对轨道并在加密状态下完成 **碰撞概率** 的统计。  

> **通俗解释**：  
> - **Jodes** 像是一套在不同仓库之间搬运货物的加密快递系统，快递员只能看到每箱子有多少件，而看不到箱子里具体装了什么。这样即使窃贼在路上拦截，也只能得到“箱子数量”的信息。  
> - **Collision Risk with FHE** 则是把卫星的轨道“锁进保密盒子”，让合作方在不打开盒子的情况下直接算出两颗卫星相撞的概率，避免了真正的轨道数据泄露。  

---

## VI 传统密码学构造：Cellular Automata 与 Boolean Functions  

### 论文 ⑤ – **Testing a cellular automata construction method to obtain 9‑variable cryptographic Boolean functions**  
1. **研究目标**：从 **5‑variable cellular automata (CA)** 规则的迭代构造 **9‑variable** 加密布尔函数，以期获得更高的非线性、抗线性逼近等密码学属性。  
2. **方法概述**  
   * 选取 **5‑variable CA** 规则（共 2⁵⁰ 种），对其进行 **迭代**（多轮更新）得到 **9‑variable** 输出函数。  
   * 将所有 **5‑variable** 规则划分为 **48** 条 **affine 等价类**，分别分析每类规则在属性扩展后的保持率。  
3. **密码学属性分析**  
   * **非线性 (non‑linearity)**、**代数度 (algebraic degree)**、**平衡性 (balancedness)**、**抗差分攻击性 (propagation criteria)** 等关键指标。  
   * 统计每类规则在扩展至 9‑变量后仍保留这些属性的比例，提供了 **规则挑选指南**。  
4. **实验结果**  
   * 部分 **CA 规则** 在迭代后仍保持 **高非线性** 与
