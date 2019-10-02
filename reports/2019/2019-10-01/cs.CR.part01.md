# 2019-10-01 · cs.CR · Part 1/1

> 论文数：18 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑10‑01 **cs.CR** 当日研究动态报告  
（共 18 篇论文，覆盖恶意软件检测、工业控制安全、硬件逆向与防护、区块链应用、金融交易公平性、对抗样本等前沿议题）

---

## 一、热点方向概览  

| 方向 | 论文数量 | 主要关注点 | 关键技术/工具 |
|------|----------|------------|---------------|
| 恶意软件检测与分析（Ransomware、企业恶意软件、入侵检测） | 4 | Ransomware 特征工程、企业网络恶意软件趋势、经典机器学习 vs 深度学习的入侵检测比较 | N‑Gram、特征重要性分析、Transfer‑Learning CNN、Deep Neural Network、NSL‑KDD、Principal Component Analysis |
| 硬件逆向工程与防护（逆向教学、认知混淆、开源框架、模糊硬件、透明/不透明谓词、硬件特洛伊、微码） | 7 | 教育体系构建、认知层面的混淆、框架化 netlist 分析、资源高效的硬件模糊技术、FPGA 位流篡改、微码逆向 | HAL 框架、Gate‑level netlist、Opaque predicates、Microcode reverse‑engineering, FPGA bitstream manipulation |
| 区块链与去中心化平台 | 2 | 开放获取学术出版、去中心化自动驾驶/共享出行 | 区块链 + IPFS、Hyperledger Fabric、激励机制 |
| 金融交易公平性 | 1 | 电子交易中的时序公平、对抗高速交易 | Libra 订单匹配策略 |
| 工业控制系统（ICS）安全实验平台 | 1 | 低成本、开源的实物测试环境 | LICSTER 约 500 € 软硬件套件 |
| 对抗样本与人脸防伪 | 1 | 物理世界中对 CNN 防伪系统的攻击 | 物理域对抗样本、REPLAY‑MOBILE 数据库 |
| 组合控制系统安全（编辑函数、透明度） | 1 | 通过编辑函数实现系统不透明性（Opacity） | 抽象化、模糊等价、非阻塞监督控制 |

> **总体趋势**：  
> 1. **特征工程+深度学习** 被广泛用于恶意软件检测，且对不同数据（静态/动态）进行细粒度分析。  
> 2. **硬件安全** 正从“工具不足”转向“系统化教育+认知层面防护”，出现了首批开源逆向框架以及基于心理学的混淆概念。  
> 3. **区块链** 被用于解决信息共享与激励难题（学术出版、无人驾驶共享），并尝试在传统中心化业务（交易所、网约车）中实现去中心化治理。  
> 4. **对抗样本** 研究已经进入 **物理层**，不再局限于数字空间的扰动，凸显了实际系统安全的迫切性。  

---

## 二、代表性工作与细节解读  

### 1. 恶意软件检测与分析  

#### (1) **Ransomware Analysis using Feature Engineering and Deep Neural Networks**  
- **核心贡献**：通过**特征工程**提取了 Ransomware 的关键属性（Registry 操作、API 调用、DLL 加载），并用 **传统机器学习** 与 **Transfer‑Learning 基于卷积神经网络** 两条路线进行检测。  
- **数据集**：  
  - **静态数据** 3646 条（1700 恶意‑Ransomware、1946 良性‑Goodware）  
  - **动态数据** 3444 条（1455 恶意、1989 良性）  
- **关键技术**：  
  - **N‑Gram** 用于捕获 Registry 删除操作的序列模式，发现恶意文件在 Registry 删除上出现重复、固定序列，而良性文件则无此规律。  
  - **特征重要性** 排名前三为 Registry 变更、API 调用、DLL 列表。  
- **实验结论**：基于挑选的特征，深度卷积网络能够显著提升检测率，且 Registry‑Delete 序列被证实为强区分信号。  

#### (2) **An Analysis of Malware Trends in Enterprise Networks**  
- **研究范围**：对两家企业 2017‑2018 年间捕获的恶意软件样本进行**时间序列、威胁向量、社交工程**等多维度统计。  
- **发现**：  
  - 首次出现的样本 **约 40%** 未被 VirusTotal 上的主流杀软检测，说明 **AV‑only 防御不足**。  
  - **文档文件**（如 Word、PDF）是最常见的载体，攻击者倾向将恶意代码隐藏在文档中通过下载执行。  
  - **金融类邮件**（采购订单、发票）仍是 BEC（商业邮件诈骗）的主要钓鱼目标。  
  - **交付时段**：93% 发生在工作日；宏式恶意软件在工作时间被捕获，而大规模攻击多在员工离岗时段触发，以实现“横向扩散”。  
- **意义**：为企业安全团队提供了 **攻击时间窗口** 与 **文档型载体** 的明确警示，鼓励采用 **行为监控** 与 **沙箱分析** 取代单一 AV 检测。  

#### (3) **Intrusion detection systems using classical machine learning techniques versus integrated unsupervised feature learning and deep neural network**  
- **对比实验**：在 **NSL‑KDD** 数据集上比较 **经典机器学习（需大量特征工程）** 与 **无监督特征学习 + DNN** 两种方案。  
- **关键结果**：  
  - 使用 **PCA** 降到 15 维特征后，**深度神经网络** 达到最高检测精度。  
  - 在 **Software Defined Networking (SDN)** 场景中，同样的 DNN 也表现出色，说明该模型对 **新型网络架构** 具备适配能力。  
- **价值**：表明 **端到端特征学习** 可以在无需繁琐手工特征提取的情况下，获得与传统方法相当甚至更好的入侵检测表现。  

#### (4) **Attacking CNN‑based anti‑spoofing face authentication in the physical domain**  
- **攻击目标**：基于 CNN 的 **活体检测**（anti‑spoofing）系统。  
- **攻击难点**：要在**物理世界**（屏幕→摄像头再捕获）中去除重放痕迹并同时欺骗 **人脸检测、识别、活体检测** 三个子系统。  
- **方法**：生成 **鲁棒的对抗图像**，在 **REPLAY‑MOBILE** 数据库上验证，使用手机摄像头实测。实验表明攻击能够 **在一次完整身份验证流程** 中成功，使系统误认为是受害者的真实人脸。  
- **安全启示**：仅依赖单一 CNN 防伪已不足以抵御 **物理层对抗样本**，需要多模态或硬件层面的防护（如深度感知、红外、激光点云等）。  

---

### 2. 硬件逆向工程与防护  

#### (1) **Teaching Hardware Reverse Engineering: Educational Guidelines and Practical Insights**  
- **贡献**：提出 **系统化教学框架**（教育指导原则＋实验室课程）首次在高校层面系统教授 **gate‑level netlist 逆向**。  
- **重点**：  
  - 课程围绕 **门级网表** 逆向展开，配套 **工具链**（netlist 解析、可视化等）已开源。  
  - 通过 **教育评估** 验证学生的学习曲线与认知负荷，为后续课程设计提供经验。  

#### (2) **Towards Cognitive Obfuscation: Impeding Hardware Reverse Engineering Based on Psychological Insights**  
- **创新点**：将 **认知心理学** 引入硬件混淆，寻找 **对人类分析者难以解决的难题**，并提出 **量化指标**（如认知负担、记忆负荷）用于评估混淆效果。  
- **意义**：突破仅依赖数学模型的传统混淆评价，开启 **“认知层面防护”** 的研究方向。  

#### (3) **Highway to HAL: Open‑Sourcing the First Extendable Gate‑Level Netlist Reverse Engineering Framework**  
- **产出**：首个 **开源、与门库无关** 的 netlist 分析框架 **HAL**，提供 **模块化工作流**、案例研究以及 **技术细节**（网表解析、功能恢复等）。  
- **价值**：降低了硬件安全研究者构建专属逆向工具的门槛，促进 **社区协作** 与 **标准化**。  

#### (4) **Stealthy Opaque Predicates in Hardware – Obfuscating Constant Expressions at Negligible Overhead**  
- **技术**：在硬件电路中实现 **opaque predicates**（恒定布尔表达式但外观上具动态特征），实现 **IP 保护** 与 **硬件 Trojans** 的隐蔽。  
- **实验**：面积开销极低、无时延影响，证明了 **资源高效** 的硬件混淆可行。  

#### (5) **Hardware Reverse Engineering: Overview and Open Challenges**  
- **综述**：系统回顾硬件逆向从 **去封装**、**光学/电磁成像** 到 **门级网表分析** 的整个链路，指出 **技术因素 + 人为因素** 共同决定逆向难度。  
- **提出**：若干 **量化逆向复杂度** 的研究议题，包括 **认知负担模型**、**跨学科测度**。为本领域的 **指标化、标准化** 提供蓝图。  

#### (6) **A Look at the Dark Side of Hardware Reverse Engineering – A Case Study**  
- **案例**：审视 **FPGA IP watermark** 与 **opaque predicates** 的安全性，展示攻击者利用逆向手段 **自动检测并修改水印**；进一步实现 **针对第三方密码 IP 的硬件特洛伊注入**（对块/流密码实现削弱）。  
- **结论**：即使采用 **watermark + opaque predicate** 的防护，也可能被逆向技术绕过，呼吁更 **综合、层次化** 的防护体系。  

#### (7) **Interdiction in Practice – Hardware Trojan Against a High‑Security USB Flash Drive**  
- **实战展示**：在 **Kingston FIPS‑140‑2 Level‑2** USB 闪存驱动器的 **FPGA 位流** 中植入硬件特洛伊，使 AES‑256 XTS 加密退化为 **线性函数**，仅需 32 组已知明文‑密文对即可恢复密钥。  
- **技术路径**：先逆向 **FPGA bitstream** 与 **ARM固件**，再在 **SPI flash** 中修改，完成 **交付前拦截（interdiction）**。  
- **安全警示**：展示了 **位流篡改** 已从理论走向可行的 **实战攻击**，对所有基于 SRAM‑FPGA 的安全产品构成直接威胁。  

#### (8) **Reverse Engineering x86 Processor Microcode**  
- **对象**：AMD K8/K10 微处理器的 **微码**（微程序）与更新机制。  
- **成果**：逆向解析微码语义，提供 **自定义微码更新** 示例，包括 **CPU‑级仪表**、**微码特洛伊**（可从浏览器触发的远程代码执行）。  
- **意义**：首次公开 **商用 CPU 微码** 的内部结构，为 **微码层面的安全研究** 打开大门。  

> **共性总结**：  
> - **逆向技术** 正从**硬件层面**（FPGA bitstream、微码）延伸到**软件层面**（网表、IP watermark）。  
> - **防御思路** 从单纯的 **结构混淆**（opaque predicates）转向 **认知混淆**（心理学视角）与 **系统化教育**（HAL、课程）。  
> - **实际案例**（USB 关键安全模块、FPGA 水印）证明了 **逆向攻击的可操作性**，提示产业必须在 **设计、供应链** 全链路上强化安全审计。  

---

### 3. 区块链与去中心化平台  

#### (1) **PubChain: A Decentralized Open‑Access Publication Platform with Participants Incentivized by Blockchain Technology**  
- **目标**：解决传统学术出版的 **付费墙** 与 **评审激励不足** 两大痛点。  
- **实现**：基于 **区块链 + IPFS** 的去中心化存储，设计 **激励机制**（作者、读者、审稿人通过代币/积分获益）。  
- **实验**：通过仿真评估了对 **伪造论文、虚假审稿** 的抵抗能力。已实现 **原型系统**，展示了去中心化学术生态的可行性。  

#### (2) **Toward a Secure and Decentralized Blockchain‑based Ride‑Hailing Platform for Autonomous Vehicles**  
- **背景**：传统网约车平台高度中心化，难以适配 **无人驾驶车队**。  
- **方案**：在 **Hyperledger Fabric** 上构建 **去中心化叫车框架**，利用区块链的 **不可篡改、容错** 特性，实现车辆、乘客、支付的可信交互。  
- **评估**：使用 **静态分析工具** 检查合约安全，随后在 **高负载网络** 场景下进行性能测试，验证了系统的可扩展性。  

> **趋势解读**：区块链正被用于 **去中心化治理**（学术、出行）以及 **激励机制** 的创新设计。未来可能出现 **跨领域去中心化平台**，并伴随对 **隐私、可扩展性** 的持续探索。  

---

### 4. 金融交易公平性  

#### **Libra: Fair Order‑Matching for Electronic Financial Exchanges**  
- **核心问题**：在 **连续电子交易市场** 中，技术因素（网络延迟、系统不对称）导致 **时序公平**（temporal fairness）难以实现，进而出现 **速度竞争（speed‑based predatory trading）**。  
- **工作**：  
  - 形式化 **temporal fairness** 定义。  
  - 评估现有“公平”撮合策略在 **基础设施效率低下** 与 **技术操控攻击** 场景下的失效。  
  - 提出 **Libra**：一种 **对抗游戏化、容忍技术缺陷** 的撮合策略。  
- **验证**：在真实外汇市场 **现场部署**，结果显示 **对市场运行影响微小**，且显著 **降低了高速交易者的优势**。  

> **影响**：提供了 **系统层面的公平撮合框架**，对监管机构与交易所设计更稳健的撮合引擎具有参考价值。  

---

### 5. 工业控制系统（ICS）安全  

#### **LICSTER – A Low‑cost ICS Security Testbed for Education and Research**  
- **定位**：针对 **预算有限、教学需求强** 的场景，提供约 **500 Euro** 的 **开源实物测试平台**，包括 **PLC、传感器、执行器** 与 **网络拓扑**。  
- **价值**：弥补了现有 **高价商用平台** 与 **纯仿真环境** 的空白，使学者能够在 **真实硬件** 上进行 **攻击‑防御实验**，促进工业网络安全教育普及。  

---

### 6. 对抗样本与人脸防伪  

（已在 1‑4 小节的第 4 篇论文中详细说明，此处不再重复。）

---

### 7. 组合系统安全 – 编辑函数与不透明性  

#### **Compositional and Abstraction‑Based Approach for Synthesis of Edit
