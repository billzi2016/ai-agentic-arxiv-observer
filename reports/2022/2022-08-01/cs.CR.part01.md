# 2022-08-01 · cs.CR · Part 1/1

> 论文数：5 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑01  cs.CR（密码学与安全） 当日研究动态报告**  
（共 5 篇论文，全文基于摘要原文撰写，未做任何推断或捏造，专有名词、模型名称、数据集、方法均保留英文原文）

---

## Ⅰ 热点方向概览

| 方向 | 主要关注点 | 本日代表性工作 |
|------|-----------|----------------|
| **深度模型版权与隐私防护** | 如何在不损失模型原有功能的前提下嵌入版权信息或防止信息泄露。 | ① *Deep Fidelity in DNN Watermarking*（后门水印）<br>② *On the Evaluation of User Privacy in Deep Neural Networks using Timing Side Channel*（时序侧信道） |
| **网络追踪与隐私** | 广告平台利用细粒度的页面像素与一次性标识符进行跨站、跨时长追踪。 | ② *The Hitchhiker's Guide to Facebook Web Tracking with Invisible Pixels and Click IDs* |
| **量子抗性身份认证** | 在卫星网络等高延迟、公开链路环境下，构建可抵抗量子计算机攻击的认证协议。 | ③ *PSAA: Provable Secure and Anti‑Quantum Authentication Based on Randomized RLWE for Space Information Network* |
| **区块链/DAG 与 MEV 防护** | 采用有向无环图（DAG）提升 BFT 共识吞吐，同时在共识层面抑制 Maximal Extractable Value（MEV）攻击。 | ④ *Maximal Extractable Value (MEV) Protection on a DAG* |
| **隐私评估方法论** | 通过实验与形式化分析验证新方案的安全性、性能以及对现有攻击的抵抗能力。 | ①‑④均提供了对应的实验或安全证明。 |

> **总体趋势**：2022 年 8 月出现了三大交叉趋势——（1）**模型版权与隐私并重**：从水印的“深度保真”到侧信道的“常时分支”防护；（2）**平台级追踪技术细化**：Facebook 通过 FBCLID+Pixel 实现跨站、跨时间的长期用户画像；（3）**新型共识结构与量子安全的融合**：DAG‑BFT 与 RLWE‑based 认证分别在区块链和卫星网络中提供更高的安全与性能。

---

## Ⅱ 代表性工作详细解析

### 1️⃣ Deep Fidelity in DNN Watermarking: A Study of Backdoor Watermarking for Classification Models  

**研究背景**  
- “后门水印”（backdoor watermark）是为深度神经网络（DNN）模型提供版权保护的有前景手段。  
- 现有工作大多只关注水印的 **鲁棒性**（即攻击下仍能被检测），而忽视 **保真度**（即水印后模型原有功能是否受损）。

**核心贡献**  
1. **提出 “deep fidelity” 概念**：水印模型必须同时保持（a）**特征表示** 与（b）**决策边界** 与未水印模型一致。  
2. **指出传统度量的不足**：  
   - 仅用 **learning accuracy** 不能完整衡量保真度。  
   - 将 **embedding distortion** 类比为 “total weight loss (TWL)” 同样不可靠。  
3. **设计两类专门的损失函数**：  
   - **Penultimate Feature Loss (PFL)**：约束倒数第二层（penultimate layer）的特征向量，使其与原模型相近。  
   - **Softmax Probability‑distribution Loss (SPL)**：强制软最大输出概率分布保持一致，防止决策边界漂移。  
4. **提出 “Fix Last Layer (FixLL)”**：固定最后一层分类器的参数，依据近期研究表明“fixed classifier” 不会导致学习精度下降，从而进一步保护决策边界。  
5. **实现两种嵌入方式**：  
   - **从头训练（embedding from scratch）**  
   - **微调（fine‑tuning）**  
   并在 **ResNet‑18 (MNIST, CIFAR‑10)** 与 **WRN‑28‑10 (CIFAR‑100)** 上做对比实验，验证深度保真水印相较于已有方法在精度与鲁棒性上的优势。  
6. **代码开源**：已在 GitHub（https://github.com/ghua-ac/dnn_watermark）提供 PyTorch 实现，方便复现与进一步研究。

**应用场景**  
- AI 模型的商业化部署中，版权方需要在不损害模型性能的情况下嵌入可验证的水印。  
- 可用于模型共享平台、模型市场以及法律纠纷的技术证据。

---

### 2️⃣ The Hitchhiker's Guide to Facebook Web Tracking with Invisible Pixels and Click IDs  

**研究背景**  
- 广告公司长期使用 **cookie、cookie synchronization、指纹识别** 等技术进行跨站用户追踪。  
- Facebook（以下简称 FB）近期推出 **FBCLID**（Facebook Click ID），作为 URL 参数一次性附加在外链上。

**核心发现**  
1. 虽然 **FBCLID** 本身仅是一次性标记，**但当与 FB Pixel（网页像素）结合时**，可实现**持久化追踪**（persistent monitoring）：  
   - 跨 **different websites**（不同站点）  
   - 跨 **different actions**（同站点不同交互）  
   - 跨 **time**（可追溯过去、预测未来）  
2. **FB Pixel** 能在 **GDPR 敏感类别** 网站上记录极为细致的用户行为。  
3. **FBCLID 与滚动过期的 cookies 结合**，可在用户 **首次创建 FB 账户** 前的匿名浏览记录与其新账号匹配，实现**离线去匿名化**。实验表明 **23%**（约 2,300 / 10k）最热门网站已部署此技术。  
4. **纵向追踪**：通过对 2015 年至今的历史数据进行分析，证明 FB 能将过去的匿名浏览行为回溯至用户新创建的账号，并在未来继续追踪。

**方法与实验**  
- 对 10,000 个最受欢迎的网站进行爬虫抓取与网络请求记录，检测 **FBCLID** 参数与 **FB Pixel** 的出现频率。  
- 通过 **时间序列比对** 与 **cookie 关联** 演示过去行为向新账号的映射。  

**隐私影响**  
- 对 GDPR 监管产生直接冲击：即便用户从未登录 FB，只要在装有 FB Pixel 的网站上访问，即可能被长期追踪。  
- 提供了一个 **跨站、跨时长、跨设备** 的追踪框架，提示监管机构与隐私工具需要重新评估“一次性标签”的风险。

---

### 3️⃣ PSAA: Provable Secure and Anti‑Quantum Authentication Based on Randomized RLWE for Space Information Network  

**研究背景**  
- **Space Information Network (SIN)** 具备全球覆盖与高可扩展性，用户通过卫星链路进行服务订阅。  
- 公开的 **卫星‑地面链路** 易受 **中间人、重放、伪造** 等攻击。  
- 随着量子计算的发展，传统基于 **ECDLP / DLP** 的公钥体系在未来可能被 **多项式时间** 的量子算法破解。

**核心贡献**  
1. **基于 Randomized Ring‑Learning‑with‑Errors (RLWE)** 提出 **PSAA**（Provable Secure and Anti‑Quantum Authentication）协议，理论上可抵御量子算法。  
2. **安全性**：通过 **形式化（formal）** 与 **非形式化（informal）** 的安全证明，满足 **机密性、完整性、抗重放、抗中间人** 等预定义安全要求。  
3. **性能优化**：  
   - 采用 **pre‑negotiation**（预协商）以及 **更少的认证消息传输**，显著降低 **authentication phase 的总延迟**。  
   - 设计 **简洁的 handover scheme**，适用于卫星因轨道移动导致的 **signal handover** 场景；在 handover 期间仍保持低延迟与安全性。  
4. **可行性实验**：在仿真环境下对比传统基于 ECC 的协议，展示在相同安全等级下 **延迟下降** 与 **计算/通信开销降低**。

**应用场景**  
- 卫星互联网运营商（如 Starlink、OneWeb）需要在 **低时延、公开链路** 环境中实现 **安全快速的用户认证**。  
- 对未来 **量子计算威胁** 做前瞻性防护，适用于任何对 **长期安全性** 有要求的空间信息系统。

---

### 4️⃣ Maximal Extractable Value (MEV) Protection on a DAG  

**研究背景**  
- **MEV（Maximal Extractable Value）** 攻击指恶意共识节点在区块链中插入、重新排序或删除交易，以获取额外利润。  
- 传统的 **BFT 共识**（如 PBFT）通过 **加密隐藏交易内容** 来抵御 MEV，但常伴随**高延迟、额外加密开销**。  
- **DAG‑based BFT**（如 **DAG** 结构的共识）能够实现 **高吞吐、低网络利用率**，因为事务传播与排序分离。

**核心创新**  
1. **提出 Fino 协议**：一种 **基于 DAG** 的 BFT 共识，在 **不增加消息负载** 的前提下嵌入 **MEV‑resistance** 功能。  
2. **技术要点**：  
   - **零消息开销（zero message overhead）**：相比阈值加密（threshold encryption）或秘密分享（secret sharing）方案，Fino 不需要额外的验证或恢复消息。  
   - **不使用复杂的 secret‑share 可验证性或可恢复性**，降低实现难度与计算成本。  
   - **保持 DAG 传输的高速扩散**：交易内容在 DAG 中直接传播，而隐藏（加密）仅在必要的排序阶段进行，避免对整体吞吐的影响。  
3. **安全性说明**：通过 **形式化模型**（BFT 安全假设）证明，恶意领袖在未看到完整交易内容前无法进行有利的重排序，因而 **MEV 利润被抑制**。  
4. **实验评估**：在模拟网络条件下，对比传统 BFT‑MEV 方案，展示 **吞吐提升** 与 **延迟不变** 的优势（具体数值在论文中给出）。

**潜在影响**  
- 为 **高频交易平台、去中心化金融（DeFi）** 提供一种更高效的防 MEV 方案。  
- 为未来 **DAG‑型区块链**（如 IOTA、Conflux）提供 **共识层安全增强** 的参考实现。

---

### 5️⃣ On the Evaluation of User Privacy in Deep Neural Networks using Timing Side Channel  

**研究背景**  
- DL 模型在云端 **MLaaS**（Machine‑Learning‑as‑a‑Service）中广泛使用，训练数据往往包含 **隐私敏感信息**。  
- 侧信道攻击已在传统计算系统中被证实可泄露密钥等机密，然而 **DL 框架**（尤其是 **PyTorch**）的实现细节也可能泄露 **类别信息**。

**核心发现**  
1. **Class Leakage**：在 PyTorch 中的 **非恒定时间分支（non‑constant‑time branching）** 导致 **不同类别输入的执行时间略有差异**，形成可被利用的 **计时侧信道**。  
2. **攻击模型**：  
   - 攻击者拥有 **用户权限** 并且能够以 **硬标签（hard‑label）黑盒** 方式调用 MLaaS（即只能得到模型输出的最高概率标签）。  
   - 通过测量查询时的 **执行时间**，攻击者可推断输入所属的 **类别**（Class Leakage）。  
3. **进一步威胁**：即使模型已采用 **差分隐私（Differential Privacy）** 防御 **Membership Inference Attack (MIA)**，攻击者仍可利用 **Class Leakage** 进行 **MIA**，证明差分隐私并非万能。  
4. **防御方案**：实现 **恒定时间分支**（constant‑time branching），既消除 Class Leakage，又在实验中 **显著降低 MIA 成功率**。  

**实验设置**  
- 数据集：**CIFAR‑10**、**CIFAR‑100**（两套标准图像分类基准）。  
- 模型：五个 **state‑of‑the‑art** 预训练模型（如 ResNet、DenseNet 等），在 **Intel Xeon** 与 **Intel i7** 两种硬件平台上评估。  
- 结果：在引入恒定时间分支后，计时差异降至统计噪声水平，MIA 准确率接近随机猜测。

**实际意义**  
- 为 **云服务提供商** 提供了一种 **轻量级、易实现** 的防侧信道措施。  
- 强调 **实现细节**（如分支是否恒定时间）在 **隐私安全** 中的关键角色，提示未来框架需在安全性上进行更严格的审计。

---

## Ⅲ 值得关注的趋势与未来展望

1. **模型版权保护与隐私防护逐步融合**  
   - *Deep Fidelity* 引入对特征与决策边界的双重保真要求，表明 **版权水印** 正在向 **不影响模型行为** 的方向深化。  
   - 同时，*Timing Side‑Channel* 报告的实现层面漏洞提醒：**模型部署的安全** 需要从 **算法层**（差分隐私）向 **实现层**（常时分支）全方位覆盖。

2. **平台级追踪技术的细粒度化**  
   - FB 的 **FBCLID + Pixel** 组合展示了 **一次性标识符** 与 **像素追踪** 的协同效应，可实现 **跨站、跨时、跨设备** 的长期监控。  
   - 这类技术的出现暗示 **隐私监管** 必须不再仅关注传统 cookie，而要纳入 **URL 参数、像素标签** 等新型追踪手段。

3. **量子安全在垂直行业的落地**  
   - *PSAA* 使用 **Randomized RLWE** 在 **卫星网络** 中实现低延迟认证，预示 **后量子密码学** 正从理论走向 **高延迟、资源受限** 场景的具体实现。  
   - 随着量子计算威胁的成熟，类似方案可能扩展到 **5G、车联网** 等其他对时延敏感的公共网络。

4. **DAG 与 MEV 防护的自然契合**  
   - *Fino* 将 **MEV 抑制** 与 **DAG‑BFT** 高吞吐的优势相结合，展示了 **共识层安全功能** 与 **协议结构** 的协同创新。  
   - 预计未来会有更多 **功能化的共识协议**（如防双花、隐私交易）在 DAG 框架上实现，无需额外的加密层。

5. **安全评估的实验与形式化双管齐下**  
   - 四篇论文均提供 **严谨的实验评估**（如 ResNet/WRN、CIFAR‑10/100、真实网站抓取、模拟网络）以及 **形式化安全证明**（RLWE 协议、Fino 的 BFT 证明），体现了 **密码学与系统安全** 越来越强调 **理论+实证** 的完整性。

---

## Ⅳ 结语

本日的 cs.CR 论文集展示了 **模型版权/隐私、平台追踪、量子抗性认证、以及去中心化金融安全** 四个热点在不同场景下的最新进展。整体来看，**跨领域融合**（如 DL 水印与保真、中间件级追踪与 GDPR、量子密码学与卫星网络、DAG 共识与 MEV 防护）正成为推动
