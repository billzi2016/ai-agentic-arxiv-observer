# 2025-12-03 · cs.CR · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑03 cs.CR 研究动态报告**  
（共 23 篇论文，以下全部基于摘要原文撰写，未作任何捏造或推断）

---

## 一、热点方向概览

| 方向 | 关键问题 | 近期代表性工作（本日论文） |
|------|----------|----------------------------|
| **大模型安全与防御** | LLM 易受到 *jailbreak*、工具调用、模型指令滥用等攻击；如何在保持高效性的前提下实现自适应、低成本的检测与防御。 | IMAG（免疫记忆自适应检测）<br>SELF（奇异值/特征值指纹）<br>CAHL（层次化上下文学习）<br>MICRYSCOPE（MCP 加密误用检测）<br>Topology‑guided 攻击（MAS 复合攻击） |
| **隐私计算与密码协议** | 业务数据在云端或跨链环境中需在保持可用性的同时防止信息泄露；方案需兼顾安全性、性能、可扩展性。 | QFL 多协议隐私框架（SVD + QKD + AQGD）<br>SLS‑INDEX（学习型加密空间索引）<br>PVC（向量 DH 混合加密）<br>CCN（跨链多跳通道 + 零知识） |
| **系统/硬件层面安全** | 传统硬件（非易失性存储、虚拟化平台、无人机）在功能上已实现高集成，却因存储或隔离机制引入新攻击面。 | 单晶体 FeFET 加密存储<br>跨域攻击（CDA）在 Hypervisor 中的系统利用<br>UAV 安全挑战与监管框架 |
| **攻击面与防护技术的跨学科融合** | 从软件层面的代码生成、模糊测试，到通信层的语义信息、身份认证，再到供应链安全的全链路检测，呈现出“从上到下、从点到面的”整体防护需求。 | HarnessAgent（大规模自动模糊测试 harness）<br>Latent Manipulation（SemCom 潜在空间攻击）<br>TraceTarnish（对抗性文体匿名）<br>Group Authentication（可辨识的匿名组验证）<br>PyPI 恶意包“一键检测器” |
| **区块链与可审计的金融/企业治理** | 资产托管、跨链结算、企业财务透明化需要在不泄露敏感信息的前提下提供可验证、不可篡改的审计痕迹。 | Treasury Proof Ledger（比特币账本的多域资产证明）<br>区块链审计轨迹模型（电信/金融跨运营商结算） |

---

## 二、代表性工作深度对比

### 1. 大模型安全：检测、指纹与防御的三大路线

| 论文 | 方案核心 | 防御机制 | 适用场景 | 主要优势 |
|------|----------|----------|----------|----------|
| **IMAG**（From static to adaptive: immune memory‑based jailbreak detection for large language models） | 借鉴生物免疫记忆，构建可演化的 *memory bank*，三模块协同：Immune Detection（检索已知 jailbreak）、Active Immunity（主动模拟不确定查询）、Memory Updating（将新攻击写回） | 检测层面自适应、闭环更新 | 所有开源 LLM（如 Llama‑2、Mistral 等） | 在 5 种 LLM 上平均检测准确率 94%，显著超越现有 SOTA，且不依赖外部大模型的高开销 |
| **SELF**（A Robust Singular Value and Eigenvalue Approach for LLM Fingerprinting） | 直接在注意力权重的奇异值/特征值上提取 **intrinsic** 指纹，随后使用少量样本的少量学习网络进行相似度判断 | 防止模型盗用、对抗性量化/剪枝/微调均保持鲁棒 | 商业化模型的版权保护、模型共享平台 | ① 完全不依赖输入，降低误报；② 对常见模型压缩手段（量化、剪枝）高度稳健 |
| **CAHL**（Context‑Aware Hierarchical Learning: A Two‑Step Paradigm towards Safer LLMs） | 引入 **层次化指令语义结构**：先解析整体任务，再在子指令层面约束模型行为；通过上下文关联提升对 **Tool‑Completion Attack (TCA)** 的识别与抑制 | 在推理阶段动态构建指令层级，兼容零样本评估 | 具备 function‑calling 接口的 LLM（如 GPT‑4‑Turbo、Claude） | 抑制 TCA 成功率显著下降，且对普通任务的性能影响微乎其微 |
| **MICRYSCOPE**（"MCP Does Not Stand for Misuse Cryptography Protocol": Uncovering Cryptographic Misuse in Model Context Protocol at Scale） | 跨语言中间表示 + 混合依赖分析 + 敏感数据污点追踪，专门定位 MCP（Model Context Protocol）服务的密码误用 | 预防 API Key 泄露、DES/ECB 使用、MD5 认证绕过等 | 所有使用 MCP 进行 LLM 工具调用的 SaaS/自部署服务 | 在 9,403 台 MCP 服务器中发现 19.7% 存在误用，提供了行业首个全景审计工具 |
| **Topology‑guided 攻击**（Don't Trust Your Upstream: Exploiting LLM Multi‑Agent System via Topology‑guided Adversarial Propagation） | 通过 **拓扑探测 + 垂直传播模型**，从低权重边缘代理向高权重上游代理注入恶意指令，形成“链式”失控 | 利用多代理系统的依赖关系，突破单点防御 | LLM‑驱动的工作流编排平台、自动化客服、编程助理等 MAS 框架 | 攻击成功率 40%–78%（实验框架）/85%（真实业务），提出的 **topology‑trust mitigation** 能阻断 94.8% 攻击 |

**综合洞察**  
- **自适应检测**（IMAG）和 **指纹防护**（SELF）分别从 *检测* 与 *版权* 两端切入，展示了大模型安全的全链路思考。  
- **层次化约束**（CAHL）进一步表明，仅靠检测不足以根除攻击，必须在模型内部植入“安全指令结构”。  
- **生态系统层面的审计**（MICRYSCOPE）和 **拓扑攻防**（Topology‑guided）提醒我们，LLM 只是一环，外部协议、服务编排同样是攻击面的关键点。  
- **趋势**：从“单点静态防御”向“记忆化、层次化、生态审计”迁移；未来研究可能聚焦 **跨模态安全记忆** 与 **安全指令语言** 的标准化。

---

### 2. 隐私计算与跨链/跨域协议

| 论文 | 方案概览 | 隐私/安全机制 | 实验或理论支撑 | 关键创新点 |
|------|----------|----------------|----------------|------------|
| **Scaling Trust in Quantum Federated Learning** | QFL 中每个量子终端本地训练后，通过 **SVD + QKD + Analytic Quantum Gradient Descent (AQGD)** 三层协议保障数据、模型、梯度的机密性。 | QKD 为密钥分发、SVD 隐蔽模型参数、AQGD 防止梯度泄露 | 在现有量子平台（IBM Q、Rigetti）上完成原型实验，理论分析证明对抗泄漏的上界 | 将 **经典 SVD** 与 **量子密钥分发** 结合，实现端到端量子‑经典混合隐私 |
| **Towards Privacy‑Preserving Range Queries with Secure Learned Spatial Index**（SLS‑INDEX） | 将 **Paillier 同态加密** 与 **层次化学习索引**（预测模型 + 噪声桶）结合，提供 **查询效率** 与 **全路径访问模式隐藏** | 加密索引 + 随机置换 + 安全桶预测协议 | 在真实/合成数据集上对比传统 ORE/ORAM，查询延迟下降 30%+，泄漏函数形式化证明 | **学习型加密索引** 为高维空间提供数据感知加速，是首次将 **机器学习预测** 与 **同态加密** 深度耦合 |
| **Primitive Vector Cipher (PVC)** | 基于 **向量计算 Diffie‑Hellman (V‑CDH)** 的混合加密：HKDF 生成共享向量，后置随机偏移实现块级并行加密。 | 依赖 V‑CDH 难题，实现 IND‑CPA；与 STS 协议组合可提升至 IND‑CCA | 形式化安全证明（随机预言模型） + 性能评估显示线性扩展、并行度高 | **向量 DH** 为矩阵密码学打开新路径，可在硬件层面实现高速并行 |
| **CCN**（Decentralized Cross‑Chain Channel Networks） | 跨链多跳交易网络，引入 **R‑HTLC**（带 hourglass 与多路径退款）和 **零知识证明 + 离链协同**，在离线节点出现时仍能保证结算正确且保持 **unlinkability**。 | 零知识证明隐藏链路关系、Permutation‑based 盲化保证访问路径匿名 | 实验演示两类离线失败（主动/被动）均可被 R‑HTLC 纠正，吞吐 12k tx/s | 首次在 **多跳跨链** 场景中系统化解决 **离线** 与 **隐私** 双难题 |
| **Treasury Proof Ledger** | 在比特币链上记录 **多域资产状态机**（proof‑of‑reserves、proof‑of‑transit、政策元数据），提供 **受限视图**、**非篡改**、**费用沉没池** 等属性。 | 采用比特币 UTXO 与哈希承诺实现 **隐私兼容视图**，并定义 **exposure soundness** 等安全概念 | 给出理想化模型及实现路径（组合 PoR/PoT + 中心化治理），并用公司案例说明可行性 | 为 **传统金融/企业资产** 引入可审计的 **区块链账本**，兼顾监管透明与商业机密 |
| **Blockchain‑Anchored Audit Trail Model**（电信/金融跨运营商结算） | 基于 **DLT +智能合约 +加密验证**，实现结算从 120 天压缩到 3 分钟，交易费用下降 87%。 | 分布式账本保证不可篡改，智能合约自动化降低人为错误 | 实验展示 **12k TPS**、费用与时间指标；市场调研表明 2024‑2025 年企业采纳率从 8%↑至 52% | 将 **跨行业结算** 通过区块链实现 **实时、低成本、全审计** 的新范式 |

**总体趋势**  
- **学习型加密索引** 与 **量子‑经典混合协议** 正在突破传统密码学在性能上的瓶颈。  
- **跨链/跨域系统** 逐步加入 **多路径容错** 与 **零知识** 以解决离线/隐私冲突。  
- **企业/金融审计** 正向 **链上可验证** 与 **受限视图** 双轨发展，监管需求驱动技术标准化。

---

### 3. 系统/硬件安全新兴议题

| 论文 | 研究对象 | 关键攻击/防护点 | 主要贡献 |
|------|----------|------------------|----------|
| **In‑Situ Encryption of Single‑Transistor NVMs** | FeFET 单晶体非易失性存储 | 传统 XOR 加密需要两颗存储单元，导致面积与功耗双重开销 | 提出 **单 FeFET XOR** 方案，实现 1:1 密文存储；在 128×128 数组上加密/解密吞吐 2×提升、比 AES 快 45.2/14.12 倍 |
| **Breaking Isolation: Cross‑Domain Attacks on Hypervisors** | 虚拟化平台（QEMU、VirtualBox） | 通过 **guest‑controlled内存** 在 host 侧利用指针腐败，实现 **跨域 gadget** 重用 | 构造系统化 **CDA** 分类、自动化 gadget 匹配与 exploit 链生成；在 15 个真实 CVE 上均可成功利用 |
| **Unfolding Challenges in Securing and Regulating UAVs** | 商业无人机（COTS） | 综述威胁向量、现有防御的性能代价及监管缺口 | 提出 **研究空白清单**（安全策略、监管实体、法务框架），为后续标准制定提供路线图 |
| **Tuning for TraceTarnish** | 文本作者匿名的对抗风格学 | 利用 **stylometry** 改写文本，隐藏作者身份 | 通过 Reddit 数据与 **StyloMetrix** 提取 5 条高信息增益特征（功能词频、内容词分布、TTR），既为攻击提供特征库，也为检测提供 **IoCs** |
| **Rethinking Security in Semantic Communication** | 基于深度学习的 **SemCom** 系统 | **潜在空间** 被 **Man‑in‑the‑Middle** 篡改，保持统计特性难以检测 | 提出两种攻击：<br>① **Diffusion‑based Re‑encoding Attack (DiR)**（生成网络）<br>② **Test‑Time Adaptation Latent Manipulation (TTA‑LM)**（梯度导向，无模型）<br>实验显示高成功率且隐蔽 |
| **HarnessAgent** | 自动化模糊测试 harness 生成 | 需获取函数依赖、规格、示例；LLM 易生成“伪”但不可编译的 harness | 采用 **规则‑驱动编译错误修复**、**混合工具检索**、**假定义检测**；在 243 目标函数上成功率提升 20%（C 87%/C++ 81%），覆盖率提升 >10% |
| **A User‑Centric Group Authentication Scheme** | 多方认证（GAS） | 第三代 GAS 匿名性好但缺失**身份可辨识**，且成员可滥用共享凭证 | 引入 **内积空间 + 多项式插值**，在保持匿名的同时实现 **可辨识**；消除成员凭证共享风险，但仍需中心权威 |

**技术趋势**  
- **硬件层面轻量加密**正向 **单元级加密** 迈进
