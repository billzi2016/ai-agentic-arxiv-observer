# 2024-12-08 · cs.CR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑08 cs.CR（密码学与安全）研究动态报告**  
（共收录 9 篇论文，覆盖图神经网络安全、开源软件资助、LLM 多模态越狱、密码学算法、区块链层级资产管理以及量子威胁等热点）  

---

## 一、当日热点方向概览  

| 方向 | 关键议题 | 代表性论文（标题） |
|------|----------|-------------------|
| **LLM 与多模态模型安全** | 越狱（jailbreak）与 Prompt Injection 攻击、跨模态风险分布、黑盒攻击效率提升 | ① *PBI‑Attack*、② *HIMRD*、③ *Trust No AI*、④ *Large Language Models Merging for Enhancing the Link Stealing Attack on Graph Neural Networks*（跨模态结合） |
| **隐私与版权保护技术的逆向风险** | 感知哈希逆向、图链接泄露、模糊提取中的最近向量问题 | ① *Perceptual Hash Inversion Attacks on Image‑Based Sexual Abuse Removal Tools*、② *Large Language Models Merging for Enhancing the Link Stealing Attack on Graph Neural Networks*、③ *A Linear‑Time Algorithm for the Closest Vector Problem of Triangular Lattices* |
| **关键基础设施的安全与可持续性** | 开源软件（OSS）安全资助、量子计算对医疗物联网的威胁、区块链层级资产管理 | ① *An Overview of Cyber Security Funding for Open Source Software*、② *Quantum Threat in Healthcare IoT*、③ *A Dynamic Tree Structure for Hierarchical On‑Chain Asset Management* |
| **密码学算法与效率改进** | 三角格点最近向量（CVP）线性时间求解、模糊提取/签名的高效实现 | ① *A Linear‑Time Algorithm for the Closest Vector Problem of Triangular Lattices* |

> **科普提示**：  
> - **越狱（jailbreak）**指攻击者通过特制的输入（文本/图像）让模型绕过安全过滤，生成本不应出现的有害内容。  
> - **Prompt Injection** 则是把恶意指令注入到模型的提示（prompt）中，使其在后续交互里泄露或篡改信息。  
> - **感知哈希（perceptual hash）**是一种对图像内容进行模糊指纹化的技术，常用于快速相似图检测。  

---

## 二、细分方向及代表性工作  

### 1. 多模态大模型的越狱与 Prompt Injection  
#### （1）共性挑战  
- **黑盒限制**：大多数实际部署环境不提供梯度或内部参数，攻击只能通过输入‑输出交互进行。  
- **跨模态防护不足**：现有防御多针对单一文本或单一图像通道，忽视“文字+图片”共同作用的风险。  
- **攻击成功率仍高**：即使在封闭模型（如 OpenAI、Anthropic）的约束下，攻击成功率仍能超过 60%。  

#### （2）代表性工作  

| 编号 | 论文标题 | 关键创新 | 实验与结果 |
|------|----------|----------|------------|
| 3 | **PBI‑Attack: Prior‑Guided Bimodal Interactive Black‑Box Jailbreak Attack for Toxicity Maximization** | - 先用另一本 LVLM 在有害语料上提取「恶意特征」并嵌入到无害图像，形成**先验信息**；<br>- 采用 **双向跨模态交互优化**（交替的贪婪搜索）不断加强图‑文扰动；<br>- 通过训练好的毒性评估模型对攻击效果量化。 | 在 3 种开源 LVLM 上平均 **92.5%** 攻击成功率，在 3 种闭源 LVLM 上约 **67.3%**。 |
| 5 | **Heuristic‑Induced Multimodal Risk Distribution Jailbreak Attack (HIMRD)** | - **多模态风险分配策略**：将恶意语义分散到文本、图像等多个模态，规避单模态防御；<br>- **启发式搜索**：两类 Prompt（理解增强 Prompt 与诱导 Prompt）协同工作，提高模型输出有害内容的概率。 | 在 7 种开源 MLLM 上平均 **90%** 成功率，闭源模型上约 **68%**。代码已公开。 |
| 8 | **Trust No AI: Prompt Injection Along The CIA Security Triad** | - 汇总真实世界的 **Prompt Injection** 案例（OpenAI、Microsoft、Anthropic、Google 等），从 **保密性、完整性、可用性** 三角视角系统化风险；<br>- 提出基于攻击链的防御思路（输入过滤、执行监控、模型隔离等）。 | 通过对公开漏洞的归纳，展示 Prompt Injection 可导致机密泄露、输出篡改及服务拒绝，强调该威胁在 LLM 应用中的普遍性。 |

#### （3）细节对比与亮点  
- **攻击方式**：PBI‑Attack 侧重 **“先验特征+交互优化”**，而 HIMRD 更强调 **“风险跨模态分布+启发式 Prompt”**。二者均在 **黑盒** 环境下取得了接近 90% 的成功率，说明跨模态搜索是提升攻击效能的关键。  
- **防御建议**：Trust No AI 对两类攻击提供了 **CIA‑视角** 的系统防御建议，提醒业界仅靠单一的黑名单或内容过滤难以阻止多模态越狱。  

### 2. 利用大语言模型进行跨数据集的图链接窃取  
- **论文**：*Large Language Models Merging for Enhancing the Link Stealing Attack on Graph Neural Networks*（编号 1）  
- **核心贡献**：首次将 **LLM** 融入 **图链接窃取（link stealing）** 场景，提出 **跨数据集攻击**：不同攻击者各自基于自身图数据微调 LLM，随后通过 **模型参数合并** 形成一个具备更好 **跨域泛化** 能力的统一攻击模型。  
- **实验**：在 4 个公开 GNN 数据集上、并使用 3 种 GNN 与 3 种 LLM 架构进行对比，验证了合并模型在 **未见数据集** 上同样可高效恢复隐藏边。  
- **应用场景**：学术网络、金融交易图、社交网络等敏感关系图谱的隐私泄露风险。  

### 3. 开源软件安全资助的宏观分析  
- **论文**：*An Overview of Cyber Security Funding for Open Source Software*（编号 2）  
- **研究方法**：对两个专注于 **OSS 安全** 的资助机构进行 **定性主题分析**，梳理其资助项目的技术领域。  
- **主要发现**：受资助的重点集中在 **OSS 供应链、网络与密码学库、编程语言底层实现、操作系统及其低层组件**，这些被视作国家关键基础设施的软硬件基石。  
- **宏观意义**：将 **关键基础设施** 与 **OSS 项目可持续性** 联系起来，指出单纯的安全或可持续性论点不足以解释资助决策，暗示政府/组织正通过 **政策与法规**（如《网络安全法》）推动安全与生态共生。  

### 4. 量子计算对医疗物联网的威胁与对策  
- **论文**：*Quantum Threat in Healthcare IoT: Challenges and Mitigation Strategies*（编号 4）  
- **背景**：量子计算有能力破解当前主流的 **RSA、ECC** 等公钥体系，直接威胁嵌入在 **心脏起搏器、远程监测仪、远程会诊系统** 中的加密保护。  
- **解决方案**：介绍 **后量子密码（PQC）** 原语及 **量子密钥分发（QKD）**，并评估其在 **资源受限（算力、功耗）** 的医疗 IoT 设备上的可行性。  
- **挑战**：硬件实现成本、标准化不足、监管合规与跨国数据流动的法律冲突。对 **各类 PQC 原语（如 NTRU、Lattice‑based、Hash‑based）** 在不同用例（数据隐私、设备身份认证）上的适配提供了参考表。  

### 5. 区块链层级资产管理的新结构  
- **论文**：*A Dynamic Tree Structure for Hierarchical On‑Chain Asset Management*（编号 6）  
- **创新点**：提出 **Sarv**——基于 **Algorand Standard Assets（ASA）** 的 **树形链上数据结构**，可在链上表示产品与子部件的层级关系。  
- **特性**：  
  - **紧凑非单体（non‑monolithic）** 架构，避免全链复制导致的存储膨胀；  
  - **可变性**（修改、拆解、借用、翻新）通过智能合约实现，支持真实世界的循环经济模型；  
  - **两层授权**：根节点与叶节点分别拥有独立的操作权限，提升安全与委托管理。  
- **应用场景**：供应链溯源、资产租赁、循环经济平台、制造业部件追踪。  

### 6. 感知哈希在性虐图像过滤中的逆向风险  
- **论文**：*Perceptual Hash Inversion Attacks on Image‑Based Sexual Abuse Removal Tools*（编号 7）  
- **攻击思路**：利用 **生成式 AI**（如扩散模型）在低成本下逆向恢复经感知哈希匹配后被删除的图像，暴露了 **IBSA（Image‑Based Sexual Abuse）** 删除工具的隐私泄露风险。  
- **建议**：在实际部署中应采用 **安全哈希匹配**（如加盐+模糊匹配、同态加密）以防止逆向重建。  

### 7. 三角格点最近向量（CVP）线性时间算法  
- **论文**：*A Linear‑Time Algorithm for the Closest Vector Problem of Triangular Lattices*（编号 9）  
- **技术背景**：在 **模糊提取（Fuzzy Extractor）** 与 **模糊签名（Fuzzy Signature）** 中，需要在高维格点（128‑512 维）上求解 **最近向量问题（CVP）**，传统 O(n²) 时间在大维度下不可接受。  
- **贡献**：提出 **O(n log n)** 再到 **O(n)** 的两阶段改进算法，显著加速 CVP 求解，使得 **实时** 生成/恢复生物特征密钥成为可能。  
- **潜在影响**：可提升指纹、虹膜、人脸特征等生物识别系统的 **密钥生成效率**，对基于生物特征的密码学协议（如匿名凭证、零知识证明）有直接促进作用。  

---

## 三、创新方法亮点（跨论文共性与独特性）  

| 方法类别 | 创新点 | 受益场景 |
|----------|--------|----------|
| **跨模态/跨数据集模型合并** | - 将 **LLM** 用作跨数据集特征抽取器（论文 1）；<br>- 在攻击模型间进行 **参数合并**，实现更广泛的泛化能力。 | 图链接窃取、跨组织情报收集、跨域攻击模拟。 |
| **先验特征驱动的双向交互优化** | - 把有害语料的特征嵌入无害图像作为 **先验**（PBI‑Attack），随后通过 **交叉模态贪婪搜索** 完成优化。 | LVLM 越狱、内容过滤系统的攻击评估。 |
| **风险分布式多模态策略** | - 将攻击语义分散至文本、图像、甚至音频等多模态，规避单通道防御（HIMRD）。 | MLLM（如 GPT‑4V、LLaVA）安全评估、模型审计。 |
| **Prompt‑Injection 的 CIA 框架化** | - 用 **保密性、完整性、可用性** 结构化描述 Prompt Injection，对每一维提供对应防御思路。 | 企业 LLM 部署安全策略、法规合规审查。 |
| **后量子密码在资源受限 IoT 中的适配** | - 通过对比不同 **PQC** 原语的计算、能耗、存储需求，为 **医疗 IoT** 选型提供实证依据。 | 远程监护设备、可穿戴医疗硬件的加密升级。 |
| **树形链上资产管理（Sarv）** | - **非单体、可变、两层授权** 的链上树结构，使得资产的拆装、借用、翻新全过程可追溯且安全。 | 供应链、循环经济、数字资产分层管理。 |
| **线性时间 CVP 求解** | - 将原本 O(n²) 的格点最近向量求解降至 O(n)，极大降低 **模糊提取** 的计算成本。 | 生物特征密钥、模式识别、隐私保护密码协议。 |
| **感知哈希逆向防御建议** | - 强调 **安全哈希匹配**（如盐化、同态加密）在 **IBSA** 清除工具中的必要性。 | 社交平台、内容审查系统、法律合规工具。 |

---

## 四、值得关注的趋势与未来研究方向  

1. **多模态攻击组合化**  
   - 越狱和 Prompt Injection 正在从单一文本向 **文本+图像+音频** 多模态融合发展；攻击者利用跨模态“风险分配”能够规避大多数基于单模态规则的过滤系统。  
   - 未来防御可能需要 **跨模态一致性检测**（例如统一语义图网络），以及 **多模态对齐审计** 机制。  

2. **LLM 作为攻击工具的双刃剑**  
   - 论文 1 表明 LLM 本身可以被细化为 **跨数据集的攻击生成器**，而非仅是被攻击的对象。  
   - 研究社区需要探索 **LLM 安全微调**、**使用 LLM 进行红队/蓝队自动化** 的伦理框架与监管规范。  

3. **后量子密码在极端受限环境的实现难题**  
   - 虽然 PQC 已有标准（NIST），但在 **低功耗医疗 IoT** 中仍面临 **存储/计算/能耗** 四大瓶颈。  
   - 预计会出现 **轻量级 PQC**（如基于 **模块化 Lattice** 的压缩方案）以及 **硬件加速**（FPGA、专用安全元件）在医疗设备中的专项落地。  

4. **区块链层级结构的实用化**  
   - Sarv 为 **供应链数字孪生** 提供了可变的链上模型，标志着区块链从“不可更改”向 “可变且受控” 的方向演进。  
   - 随着监管机构对 **可追溯性** 与 **循环经济** 的要求提升，类似结构可能成为 **政府或行业标准** 的底层技术。  

5. **密码学算法的硬件友好化**  
   - 线性时间 CVP 的突破为 **高维格点密码**（如 Lattice‑based NIST PQC）在移动端、嵌入式系统上的落地提供了 **算法
