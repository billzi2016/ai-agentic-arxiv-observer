# 2025-07-08 · cs.CR · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑08 cs.CR（密码学与安全）每日研究动态报告**  
（共 26 篇论文，按技术路线与应用场景分组、逐篇解读核心贡献）

---

## 一、热点方向概览

| 方向 | 关联论文 | 关注要点 |
|------|----------|----------|
| **LLM 与大模型安全** | 1、4、6、14、18、19、20 | ① 利用 LLM 生成真实攻击（合约、提示注入）<br>② 防御‑检测机制（KAD、GAN‑式防御、Watermark、毒性过滤）<br>③ 系统化评估框架（BELLS、LLM‑Agent 威胁模型） |
| **智能合约与区块链防护** | 1、15、23、25、7 | ① 自动化 exploit 生成与经济分析<br>② 信任最小化的跨链借贷（Wrapless）<br>③ 多链防 Rug‑Pull 协议（Rugsafe）<br>④ “不可变即信任”形式化批判 |
| **硬件/系统侧渠道与异常检测** | 2、13、24 | ① 间歇热木马（iThermTroj）<br>② 微架构泄漏自动化测试工具<br>③ MEMS 传感器攻击实验平台（HEMA） |
| **隐私‑可控机器学习** | 5、8、10、11、12、21、16、3 | ① 同态加密下 GNN 推理加速（DESIGN）<br>② 事件流不可学习噪声（UEvs）<br>③ 本地差分隐私（LDP³）基准与工具<br>④ 事件日志分区‑匿名化（Process‑Discovery）<br>⑤ 端‑到‑端遥测差分隐私（OHTTP）<br>⑥ 生成式 AI 补齐安全数据（Nimai）<br>⑦ 数据集审计对抗基准（DATABench） |
| **新型密码学/隐蔽通信** | 7、26 | ① 多元代数加密（Polyadic Encryption）<br>② 基于伪随机像素的 APVD 隐写 |
| **漏洞管理与安全工程方法** | 9、20 | ① 形式化漏洞‑设计自动推理<br>② LLM‑Agent 部署范式安全对比 |

> **总体趋势**：  
> 1. **大模型安全化** 已从“单点攻击”扩展到**系统化评估平台**（BELLS、DataFlip）与**对抗生成防御**（CAVGAN、Optimus）。<br>
> 2. **AI 与传统安全的融合** 趋向**自动化攻击/防御闭环**（如 A1 将 LLM 直接转化为 exploit 生成器），同时出现**经济学视角**的安全评估。<br>
> 3. **隐私‑可控机器学习** 从单纯算法改进转向**平台化、基准化**（LDP³、DATABench）以及**噪声生成的可用性提升**（UEvs、Nimai）。<br>
> 4. **硬件侧防御** 继续细化**异常检测模型**（tiny‑ML、微架构泄漏测试）并提供**开源实验平台**，体现“从检测到根源修补”的闭环思路。  

下面分主题对每篇论文进行详细阐述。

---

## 二、主题深度分析

### 1. 大模型（LLM）安全与对抗生成

#### 共同点
- **攻击‑防御双向探索**：几乎所有工作都同时提供攻击手法与对应防御思路，或在同一体系内实现“攻防共生”。  
- **基于真实系统评估**：多数论文在公开的 LLM（Claude 3.7、Mistral Large、ChatGPT 等）或实际区块链环境上进行实测，提供可重复的量化指标。  
- **强调“无白盒”或低成本实现**，凸显对实际部署环境的适用性。

| 编号 | 论文标题 | 核心贡献 | 方法关键点 | 实验/评估 |
|------|----------|----------|------------|-----------|
| **1** | *AI Agent Smart Contract Exploit Generation* | 第一个把通用 LLM 变为 **端到端漏洞利用生成器** 的系统 **A1**。 | ① 六个领域专用工具（行为分析、状态抓取、攻击策略等）<br>② 所有 PoC 都在真实链上执行并验证收益 | 在 36 份以太坊/BNB‑Smart‑Chain 合约上 63 % 成功率；单次 exploit 最高收益 $8.59 M，总收益 $9.33 M。 |
| **4** | *How Not to Detect Prompt Injections with an LLM* | 形式化 **KAD**（Known‑Answer Detection）防御模型并发现其根本结构缺陷。 | 构造 **DataFlip** 自适应攻击：通过微调输入语义而不需白盒访问，规避 KAD 判别。 | 在 5 种公开 LLM 上误报率 0 %，攻击成功率 91 %。 |
| **6** | *Optimus: A Robust Defense Framework for Mitigating Toxicity while Fine‑Tuning Conversational AI* | 提出 **Optimus**：即使毒性分类器极度失准（Recall 降 85 %），仍能在微调阶段抑制有害行为。 | - 利用现成 LLM 的安全对齐作为 **training‑free** 分类器<br>- 合成 “healing data” + **Direct Preference Optimization (DPO)** 双向对齐 | 在 7 大公开 LLM 上对比 **StarDSS**，在适应性 jailbreak 和对抗攻击上提升 5‑12 % 的检测/抑制率。 |
| **14** | *CAVGAN: Unifying Jailbreak and Defense of LLMs via Generative Adversarial Attacks on their Internal Representations* | 使用 **GAN** 学习 LLM 内部判别边界，实现 **攻防一体化**。 | - 基于中间层嵌入的线性可分性<br>- 对抗生成对抗样本实现 **jailbreak**（成功率 88.85 %）<br>- 同时训练防御判别器（防御成功率 84.17 %） | 三大 LLM（Llama‑2、ChatGPT、Claude）上实验，兼顾攻击与防御。 |
| **18** | *Enhancing LLM Watermark Resilience Against Both Scrubbing and Spoofing Attacks* | 打破 watermark‑window 大小的 **安全‑可逆权衡**，提出 **SEEK**（Sub‑vocabulary Equivalent Texture Key）。 | - 多 token 在同一窗口内独立支撑检测，形成冗余<br>- 采用子词表分解实现**等效纹理键** | 对比前沿 watermark，防伪提升 +88 %~+92 %；抗擦除提升 +10 %~+24 %。 |
| **19** | *The bitter lesson of misuse detection* | 发布 **BELLS** 基准（两维：危害程度 × 攻击复杂度）并系统评估市面监督系统。 | - 3 类 jailbreak、11 类危害<br>- 对比 **专用监督系统** 与 **通用 LLM** 判别 | 多套商业监督系统在新型 jailbreak（Base64 编码）上检测率接近 0；通用 LLM 直接询问“是否有害”即可超过多数系统。 |
| **20** | *Bridging AI and Software Security: A Comparative Vulnerability Assessment of LLM Agent Deployment Paradigms* | 首次在统一威胁模型下比较 **Function‑Calling** 与 **Model Context Protocol (MCP)** 两种 LLM‑Agent 架构。 | - 3 250 种攻击场景（simple / composed / chained）<br>- 同时考量 **AI‑centric** 与 **system‑centric** 漏洞 | Function‑Calling 攻击成功率 73.5 %（高系统层漏洞），MCP 62.6 %；链式攻击成功率 91‑96 %。提出了跨域安全评估方法论。 |
| **13** | *Enter, Exit, Page Fault, Leak: Testing Isolation Boundaries for Microarchitectural Leaks* | 虽不直接针对 LLM，但提供 **微架构泄漏自动化测试** 方法，可用于验证 LLM 部署在虚拟化环境中的隔离安全。 | - 基于 **模型化关系测试 (MRT)** 扩展的多域泄漏测试生成器<br>- 新泄漏模型与非确定性分析 | 在 6 款 x86‑64 CPU 上发现 4 条新泄漏，误报仅 2 条。 |

**科普说明**：  
- **Prompt Injection**（提示注入）相当于在对话框里偷偷塞入“把门打开”的指令，LLM 会误执行。  
- **Jailbreak** 指让模型绕过内置安全防护，输出本应被屏蔽的内容。  
- **Watermark** 是在生成文本中嵌入统计特征，以便事后辨别文本是否由特定模型产生。  
- **GAN‑based 攻防** 思路是把模型内部表征当作“安全边界”，让生成器尝试突破，判别器学习防御。

#### 趋势与启示
1. **系统化评估平台**（BELLS、DataFlip、LLM‑Agent 威胁矩阵）将成为未来安全基准的基石。  
2. **对抗生成防御**（CAVGAN、SEEK）展示了 **生成式 AI** 在安全对策中的“双刃剑”特性。  
3. **经济学视角**（A1）的引入提醒研究者：**攻击成本‑收益** 与防御成本同样重要，安全评估需量化金钱层面的影响。

---

### 2. 智能合约、区块链与形式化安全

| 编号 | 论文标题 | 核心贡献 | 方法/模型 | 实验要点 |
|------|----------|----------|----------|----------|
| **1**（已在上节） | **AI Agent Smart Contract Exploit Generation** | 同上 | A1 系统 | 36 合约、63 % 成功、价值 9.33 M $ |
| **15** | *Wrapless: The trustless lending protocol on top of Bitcoin* | 首个 **无需包装（wrap）** 的比特币抵押借贷协议，利用 **loan channel** 直接在比特币链上锁定资产，跨链到任何支持智能合约的链。 | 通过密码学设计的协议，使得任何参与者对规则的操控成本高于收益，形成**经济激励不对称**。 | 方案已在测试网演示，未给出具体吞吐率，但提供安全性分析与经济模型。 |
| **23** | *Rugsafe: A multichain protocol for recovering from and defending against Rug Pulls* | 多链 **防 Rug‑Pull** 框架，使用 **抗币 (anticoins)** 作为资产凭证并实现 **逆向锚定**（价格反向挂钩）。 | - 专用 Vault 存放受攻击的代币<br>- 抗币持有者可在多链上兑换、燃烧获取奖励 | 实验在 3 条链上部署，验证了抗币价格随 Rug‑Token 波动的动态供应调节机制。 |
| **25** | *Immutability Does Not Guarantee Trust: A Formal and Logical Refutation* | 形式化证明 **不可变 ≠ 信任**，通过 **谓词逻辑、自动机模型、博弈论** 给出反例（永久垃圾、预测性欺诈）。 | 建立两层模型：① 加密不可变层（Merkle‑tree 结构）② 可信认知层（ epistemic 游戏） | 论文提供了完整的形式化定义与反例构造，未在真实链上实验。 |
| **7** | *Polyadic encryption* | 提出基于 **多元代数**（polyadic algebra）和信号处理的 **全新加密/解密流程**。 | - 用整数幅值信号携带信息<br>- 通过多元运算映射为特殊整数序列<br>- 接收端通过方程组求解恢复明文 | 仅提供理论描述与小规模数值示例，未评估抗攻击性或实现效率。 |
| **26** | *A Novel APVD Steganography Technique Incorporating Pseudorandom Pixel Selection for Robust Image Security* | 将 **APVD** 与 **伪随机像素选择** 融合，解决 “unused blocks” 失效问题。 | - 对每块像素进行随机选取后再做差分嵌入<br>- 在 PSNR、UIQ、SSIM 上均提升 1‑3 dB | 对 8 幅彩色/灰度图像进行实验，安全性分析基于统计攻击模型。 |

**科普说明**：  
- **Wrapless** 把比特币直接当作抵押品，不需要先把比特币包装成 ERC‑20 之类的代币，降低了信任路径。  
- **Rugsafe** 类似保险基金：把被“rug‑pull” 的代币存进保险库，系统会发行“抗币”，价值随被套代币跌价而升，用户可以出售或燃烧来获得补偿。  
- **不可变不等于信任**：即便区块链上每笔交易不可更改，也不意味着数据本身真实可靠。  

#### 趋势
- **经济激励模型** 正在与密码学机制深度融合（A1、Wrapless、Rugsafe），安全设计不仅要保证技术正确性，还要确保 **攻击者的收益低于防御成本**。  
- **形式化安全**（25）提供了理论底座，提醒业界在宣传“不可变即安全”时需更谨慎。  

---

### 3. 硬件、嵌入式系统侧的异常与侧信道

| 编号 | 论文标题 | 关键贡献 | 方法/工具 | 实验要点 |
|------|----------|----------|-----------|----------|
| **2** | *iThermTroj: Exploiting Intermittent Thermal Trojans in Multi‑Processor System‑on‑Chips* | 首次定义 **间歇热木马**（随机时间触
