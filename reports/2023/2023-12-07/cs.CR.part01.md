# 2023-12-07 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑12‑07 cs.CR 当日研究动态报告**  
（共 20 篇论文，全部基于摘要原文撰写，未加入任何未出现的推断）

---

## Ⅰ. 引言

12 月 7 日的 **Computer Science → Cryptography and Security (cs.CR)** 版面呈现出四大技术潮流：

1. **硬件层面的安全测距与侧信道防护**——围绕 UWB 测距、FPGA/DNN 加速器的功率侧信道以及同态加密下的卷积运算展开。  
2. **隐私‑安全防御向“用户侧”“去中心化”迁移**——包括机器翻译、电子邮件、无人机网络（FANET）以及联合学习中的攻击检测。  
3. **区块链与智能合约的可信执行、检测与防御**——利用区块链本身的不可篡改性、零知识证明以及模糊测试提升合约安全。  
4. **生成式模型（LLM、Diffusion）与防御机制的互动**——从对抗指令到 Membership‑Inference 防护，再到数据中毒对生成模型的威胁。

下面按照 **技术子方向** 逐篇展开，先概括该子方向的共性，再指明每篇工作的独特贡献、方法细节、实验对象及潜在落地场景。

---

## Ⅱ. 硬件层面的安全测距与侧信道防护  

### 共同点
- 目标均是 **在硬件实现层面提供可验证的安全保障**，而不是仅靠上层协议或软件加固。  
- 采用 **“在信号/噪声层面嵌入安全特性”** 的思路：UWB 的加密波形、FPGA 的细粒度噪声、全同态加密（FHE）下的卷积编码。  
- 实验均通过 **数值仿真或原型平台**（如 NVDLA、Intel/AMD CPU）展示 **安全性与性能的权衡**。

### 详细论文解读

| 编号 | 核心贡献 | 方法要点 | 实验/验证 |
|------|----------|----------|-----------|
| **[1] Secure Ranging with IEEE 802.15.4z HRP UWB** | 首次在 **IEEE 802.15.4z HRP**（高率脉冲重复频率）模式下给出 **加密时间戳序列（STS）波形** 的安全性分析并提供参考接收机。 | 1️⃣ 回顾已有 STS 接收机并指出 **安全漏洞**；2️⃣ 设计 **参考 STS 接收机**，数学证明其能够上界真实距离；3️⃣ 推导 **性能上界**（误差、检测概率）。 | 数值实验验证了参考接收机在不同噪声水平下的安全性，证实 STS 能实现 **可靠的安全测距**。 |
| **[2] Defense against ML‑based Power Side‑channel Attacks on DNN Accelerators with Adversarial Attacks** | 提出 **AIAShield**：在 FPGA 上通过 **环振荡器产生细粒度噪声**，并在模型层面利用 **Neural Architecture Search (NAS)** 生成对抗噪声，显著削弱功率侧信道的提取效率。 | - 硬件层：环振荡器模块可按指令动态调节噪声功率。<br>- 软件层：NAS 搜索出对手模型“最难抽取”的网络结构。 | 在 **Nvidia Deep Learning Accelerator (NVDLA)** 上测试，AIAShield 在保持 < 5 % 运行时开销的情况下超越现有防御，展现 **良好迁移性**（对未见的攻击模型同样有效）。 |
| **[10] NeuJeans: Private Neural Network Inference with Joint Optimization of Convolution and FHE Bootstrapping** | 在 **全同态加密 (FHE)** 环境下实现 **ImageNet 规模 CNN 推理**，关键是 **Coefficients‑in‑Slot (CinS) 编码** 与 **DFT‑based Slot ↔ CinS 转换** 的联合优化。 | 1️⃣ CinS 编码让一次 HE 乘法完成多路卷积，避免昂贵的 **slot permutation**；2️⃣ 观察到 CinS 相当于对 **Slot 编码** 做若干 DFT 步骤，使 **bootstrapping** 的初始 DFT 与转换合二为一；3️⃣ 设计多种 **conv2d‑activation** 执行流，针对不同卷积尺寸、步幅进行微调。 | 在 **HE‑AAS** 基准上实现 **5.68×** 加速，ImageNet 推理时间降至 **数秒**，首次展示 FHE 在大规模视觉模型上的可行性。 |
| **[17] DPI: Ensuring Strict Differential Privacy for Infinite Data Streaming** | 提出 **DPI**（Differentially Private data streaming over Infinite disclosure），在 **无限时间序列** 上实现 **全局隐私预算上限**，并配备 **boosting 机制** 提升实用精度。 | - 通过 **灵活的敏感度控制** 与 **滑动窗口分配** 把每个用户的累计隐私泄露限制在常数；<br>- 引入 **Boosting**（基于历史估计的噪声自适应缩放）提升查询准确性。 | 在 **COVID‑19、网络流量、USDA 产量** 三类真实流数据上验证，DPI 在保持 **DP** 严格性同时实现 **高效实用**（误差仅略高于有界流方案）。 |

### 小结
- **硬件安全** 正在从“被动防护”转向 **主动噪声/加密信号注入**（如 AIAShield、STS）。
- **同态加密** 与 **信号处理**（FFT/DFT）相结合，为 **高性能隐私推理** 提供了新思路。  
- 对 **无限流** 场景的 DP 设计（DPI）预示着 **长期数据收集** 也能拥有可量化的隐私保证。

---

## III. 隐私‑安全防御向用户侧、去中心化迁移  

### 共同点
- 传统防御往往在 **服务器/中心节点** 完成，导致 **单点失效** 与 **用户数据泄露**。本批论文统一**把安全/隐私控制搬到用户设备或边缘**，通过本地加密、联邦学习、噪声注入等方式降低中心依赖。  
- 方法上多使用 **机器学习**（对抗噪声、频域过滤、联邦学习）与 **密码学原语**（零知识证明、差分隐私）交叉。

### 详细论文解读

| 编号 | 目标场景 | 创新点 | 实验/数据 |
|------|----------|--------|-----------|
| **[3] Making Translators Privacy‑aware on the User's Side** | 机器翻译（如 T5、ChatGPT‑3.5‑turbo）在 **用户侧** 加密输入，防止翻译服务泄露敏感文本。 | - **PRISM**：在本地对原文进行 **可逆加密/扰动**，再交给远程翻译引擎；<br>- 兼容主流翻译模型且 **不显著降低翻译质量**。 | 在真实双语数据集上对 T5 与 GPT‑3.5‑turbo 进行对比实验，PRISM 在 **保密性** 与 **BLEU** 分数之间取得良好平衡。 |
| **[5] A framework for securing email entrances and mitigating phishing impersonation attacks** | 电子邮件 **入口/设置** 防护，阻止攻击者在账户被劫持后 **设置转发** 或 **伪造发送**。 | - 在 **发送按钮** 加入 **安全码**（一次性验证码）防止内部冒充；<br>- 对 **公开/私有设备** 上的邮件客户端进行 **会话绑定**，防止跨设备会话劫持。 | 通过模拟钓鱼攻击场景验证，安全码有效阻断 **内部冒充** 与 **自动转发**。 |
| **[7] A Novel Federated Learning‑Based IDS for Enhancing UAVs Privacy and Security** | FANET（UAV 群）中 **去中心化入侵检测**（FL‑IDS），兼顾 **计算/存储成本** 与 **隐私**。 | - **联邦学习** 使每架 UAV 本地训练 IDS 模型，仅上传梯度；<br>- 引入 **Bias Towards Specific Clients (BTSC)** 在攻击比例低时仍保持高检测率；<br>- 生成 **真实的 FANET 数据集**（包括 3‑D 动态节点）。 | 与传统 **Central IDS (C‑IDS)**、**Local IDS (L‑IDS)** 对比，FL‑IDS 在 **检测准确率** 与 **资源消耗** 上均表现更优。 |
| **[11] FreqFed: A Frequency Analysis‑Based Approach for Mitigating Poisoning Attacks in Federated Learning** | 针对 **FL** 中的 **模型投毒**（targeted/untargeted）提供通用防御。 | - 将本地模型更新 **FFT** 到频域，提取 **核心频率分量**（信息密度最高的频段），过滤异常频率；<br>- 不依赖攻击类型或数据分布假设。 | 在 **图像分类、词预测、IoT 入侵检测、语音识别** 四大任务上测试，FreqFed 在 **保持模型效用** 的同时，将投毒成功率降低至 < 5%。 |
| **[14] Diffence: Fencing Membership Privacy With Diffusion Models** | 防御 **Membership Inference Attack (MIA)**，利用 **Diffusion 生成模型** 在 **推理前** 对输入进行 **再生成**。 | - 将原始样本送入预训练 **Diffusion**，生成 **外观相近但内部特征被抹平** 的新样本；<br>- 该过程不修改目标模型本身，可 **叠加** 其他防御。 | 在三组公开数据集上实验，DIFFENCE 将 **MIA 准确率** 降低 15.8%， **AUC** 降14%，且 **推理时间** 仅增加 57 ms/样本。 |
| **[15] Purple Llama CyberSecEval: A Secure Coding Benchmark for Language Models** | 为 **LLM 编码助手** 构建 **安全编码基准**（CyberSecEval），评测模型生成 **不安全代码** 与 **协助攻击** 的倾向。 | - 自动化生成 **安全/不安全代码用例**，覆盖 **7 大 LLM（Llama‑2、Code‑Llama、OpenAI GPT）**；<br>- 通过对比发现 **更大模型** 往往更倾向生成 **安全缺陷代码**。 | 基准涵盖 **超过 1000 例** 测试，提供 **改进建议** 与 **评估指标**，帮助 LLM 开发者在迭代中加入安全约束。 |
| **[16] DeceptPrompt: Exploiting LLM‑driven Code Generation via Adversarial Natural Language Instructions** | 通过 **对抗自然语言前缀/后缀** 诱导 **Code LLM** 生成 **功能正确但带漏洞** 的代码。 | - 采用 **进化算法** 与 **细粒度损失**，寻找 **语义无害**、却能触发漏洞的指令；<br>- 该方式模拟 **真实用户的恶意提示**（不易被过滤）。 | 在四大主流 Code LLM（包括 GPT‑4 等）上实验，使用 DeceptPrompt 生成的指令将 **攻击成功率** 平均提升 50%。 |

### 小结
- **用户侧加密/噪声**（PRISM、AIAShield、DIFFENCE）正在成为抵御 **服务端或网络截获** 的首选方案。  
- **联邦学习** 正从 **模型聚合** 拓展到 **安全监测**（FL‑IDS、FreqFed），展现 **去中心化防御** 的可行性。  
- 对 **生成式代码模型** 的安全评估（CyberSecEval、DeceptPrompt）提供了 **行业基准** 与 **对抗测试** 框架，预警了大模型在生产环境的潜在风险。

---

## IV. 区块链与智能合约的可信执行、检测与防御  

### 共同点
- 所有工作均以 **区块链的不可篡改性** 为基础，进一步 **加入密码学原语**（零知识证明、加密签名）或 **智能合约专用测试技术**，形成 **链上/链下协同防护**。  
- 关注 **真实业务场景**（邮件钱包、去中心化 DNS、智能合约漏洞），并提供 **可直接部署的原型**。

### 详细论文解读

| 编号 | 应用场景 | 创新点 | 实验/原型 |
|------|----------|--------|-----------|
| **[6] TI‑DNS: A Trusted and Incentive DNS Resolution Architecture based on Blockchain** | DNS 解析防止 **缓存投毒**，仅修改 **解析器端**。 | - **多解析器 Query Vote**：同一查询向多个解析器发起，并在区块链上记录投票结果；<br>- **Stake‑based Incentive**：激励诚实解析器持币参与投票，惩罚作恶者。 | 原型实现后对比传统 DNSSEC、DoH 等方案，展示 **更低延迟** 与 **同等或更高安全性**。 |
| **[8] Contract Wallet Using Emails** | 通过 **电子邮件**（无需私钥）控制智能合约钱包。 | - 使用 **DomainKeys Identified Mail (DKIM)** 的数字签名与 **零知识证明（ZKP）** 验证邮件真实性；<br>- 提供 **Variable‑regex Mapping (VRM)** 工具，使开发者不必直接编写 ZKP。 | 演示了 **Uniswap** 交易仅凭邮件即可完成，验证了 **安全性**（仅当邮件服务器被篡改才会出现风险）。 |
| **[12] MuFuzz: Sequence‑Aware Mutation and Seed Mask Guidance for Blockchain Smart Contract Fuzzing** | 改进 **智能合约模糊测试**，解决 **交易顺序** 与 **关键输入** 的难题。 | - 基于 **数据流反馈** 确定有意义的交易顺序；<br>- **序列感知变异** 探索更深状态空间；<br>- **Mask‑guided 种子变异** 引导输入命中目标分支；<br>- 动态自适应 **能量分配** 平衡测试资源。 | 在 3 个公开基准上，MuFuzz 的 **分支覆盖率提升最高 25%**，**发现漏洞数量提升 30%**，超越现有最先进 fuzzers。 |
| **[19] Forcing Generative Models to Degenerate Ones: The Power of Data Poisoning Attacks** | 研究 **数据中毒** 对 **大语言模型（LLM）** 生成任务的影响。 | - 系统化 **中毒技术**（触发词、标签投毒等）在 **微调阶段** 只需
