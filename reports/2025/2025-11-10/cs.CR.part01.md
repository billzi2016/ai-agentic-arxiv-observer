# 2025-11-10 · cs.CR · Part 1/1

> 论文数：13 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2025‑11‑10 cs.CR 研究动态报告  
**（共 13 篇论文）**  

> 本报告遵循**仅依据摘要**的原则，对每篇工作进行梳理、归类，并在 **热点方向、代表性工作、新颖方法、值得关注的趋势** 四个层次展开阐述。所有模型、数据集、协议等专有名词均保留原文英文，力求让非专业读者也能捕捉技术核心。

---

### 一、热点方向概览

| 序号 | 大类 | 包含的论文（标题） |
|------|------|-------------------|
| **1** | **分布式学习的安全与隐私** | [2] Adversarial Node Placement in Decentralized FL、[6] Clover、[10] FedRW |
| **2** | **LLM/VLM 对抗与安全对齐** | [3] Differentiated Directional Intervention、[8] JPRO |
| **3** | **差分隐私与成员推断攻击** | [4] Nearly‑Optimal Private Selection、[5] SynPrune、[9] Biologically‑Informed Hybrid MIA |
| **4** | **物理层/网络层安全通信** | [1] Intelligent Jamming for Maritime LAWNs、[11] LSEG |
| **5** | **实时移动传感器隐私** | [7] Predictive Adversarial Transformation Network |
| **6** | **去中心化可信系统（区块链+DAO）** | [12] Decentralized RAG with Blockchain、[13] QOC DAO |

从整体趋势看，**“安全+隐私”仍是密码学与信息安全的核心驱动力**。在分布式学习和大模型领域，**对抗性威胁与差分隐私并行发展**，而 **生成式模型的成员推断攻击** 继续向**语法/生物信息感知**的方向深化。与此同时，**低功耗物联网/智能电网** 与 **实时移动端隐私** 的保护需求提升，促使 **轻量化加密协议** 与 **在线扰动生成** 获得关注。**区块链技术** 亦被引入去中心化检索与 DAO 治理，体现出跨学科融合的趋势。

---

### 二、代表性工作与核心贡献

#### 1. 分布式学习的安全与隐私  
| 论文 | 关键技术 | 场景/任务 | 实验/评估 |
|------|----------|----------|-----------|
| **[2]** “Adversarial Node Placement in Decentralized Federated Learning” | 提出 **MaxSpAN‑FL**：融合最大跨度（maximum span）与网络中心性（centrality）两大策略的混合式节点放置攻击 | 去中心化 FL（无中心服务器）中的模型训练 | 在多种网络拓扑和不同数目的对抗节点下，实验显示 MaxSpAN‑FL 对模型精度的下降幅度最大；理论证明 **特征向量中心性**（eigenvector centrality）攻击次优 |
| **[6]** “Clover: Harnessing Sparsification in Federated Learning” | **Top‑k 梯度稀疏化** + **三服务器分布式安全聚合**（基于 ORAM 改进）+ **轻量分布式噪声生成** 实现差分隐私 | 传统 FL 面临的 **通信瓶颈** 与 **隐私泄露** 双重压力 | 与基线 ORAM 方案相比，服务器通信量与运行时降低数个数量级；在加入 DP 后，模型效用几乎等同于中心化 DP‑FL |
| **[10]** “FedRW: Efficient Privacy‑Preserving Data Reweighting for Federated LLMs” | **频率感知软去重**（重加权而非删减）+ **安全多方计算（SMPC）** 构建的 **隐私保留的全局频率统计** + **并行调度** 提升规模化 | 联邦训练大语言模型时的 **数据重复** 与 **隐私风险** | 预处理速度提升 **28.78×**，模型困惑度（perplexity）降低 **≈11.4%**，且无需可信第三方 |

**共同点**：三篇工作均围绕 **去中心化学习** 的 **通信效率** 与 **隐私安全** 进行系统设计，采用 **稀疏化、重加权、节点布局** 等手段在 **不牺牲模型效用** 的前提下实现 **更低带宽** 与 **更强防篡改**。

**差异亮点**  
- **[2]** 侧重 **攻击模型**（对手如何布局节点）并提供理论分析，属于 **安全性评估**；  
- **[6]** 侧重 **防御系统**（安全聚合 + DP）并在 **实现层面**（ORAM 改进）显著提升效率；  
- **[10]** 引入 **频率感知的软去重**，强调 **数据层面的去重** 与 **隐私协同**，并实现 **大规模 LLM** 的联邦训练。

#### 2. LLM/VLM 对抗与安全对齐  
| 论文 | 新颖方法 | 目标 | 成果 |
|------|----------|------|------|
| **[3]** “Differentiated Directional Intervention” | 将单一的 **Refusal Direction** 拆分为 **Harm Detection Direction** 与 **Refusal Execution Direction**；在关键层使用 **自适应投影归零** 与 **直接 steering** 实现 **DBDI**（白盒） | 精细化 “拒绝机制” 失效，使 LLM 能在不触发检测的情况下执行恶意请求 | 在 Llama‑2 上攻击成功率最高 **97.88%**，显著超越已有 jailbreak 方法 |
| **[8]** “JPRO: Automated Multimodal Jailbreaking via Multi‑Agent Collaboration” | 四个专职 **Agent** 协同工作，核心包括 **Tactic‑Driven Seed Generation** 与 **Adaptive Optimization Loop**；完全 **黑盒**（仅调用模型 API） | 自动生成多样化的 VLM（视觉语言模型）攻击样本 | 在 GPT‑4o 等前沿 VLM 上实现 **>60%** 的攻击成功率，较传统手工/白盒方法提升显著 |

**共性**：两篇论文均指出 **安全对齐的单一向量表示过于粗糙**，通过 **细粒度的内部机制拆解** 或 **多代理协同搜索** 来提升攻击成功率。  

**差异**  
- **[3]** 侧重 **白盒**（可直接访问模型内部激活），提出 **方向性干预**；  
- **[8]** 侧重 **黑盒**（仅通过 API），利用 **多智能体合作** 生成丰富攻击种子，强调 **自动化与规模化**。

#### 3. 差分隐私与成员推断攻击  
| 论文 | 主要贡献 | 方法要点 | 实验亮点 |
|------|----------|----------|----------|
| **[4]** “Nearly‑Optimal Private Selection via Gaussian Mechanism” | 正面解答 **Steinke (2025)** 提出的“仅用 Gaussian 机制实现近最优私选”问题 | 采用 **自适应调用 Gaussian Mechanism** 在低灵敏度查询上实现误差 **\tilde{O}(log|Y|)**，接近 **Exponential Mechanism** 的下界 | 将误差从 **O(log^{3/2}|Y|)** 降至 **\tilde{O}(log|Y|)**，理论上逼近最优 |
| **[5]** “Uncovering Pretraining Code in LLMs: A Syntax‑Aware Attribution Approach” | 首次将 **语法结构** 融入 **代码 Membership Inference Attack**（MIA） | **SynPrune**：在计算成员分数前，剔除 **语法必需的后续 token**，只保留作者特有信息 | 在多种函数长度与语法类别上均超越最先进的 MIA，展示对 **开源代码版权** 的检测潜力 |
| **[9]** “Biologically‑Informed Hybrid Membership Inference Attacks on Generative Genomic Models” | 将 **生物学上下文**（基因突变模式）与传统黑盒 MIA 融合 | **biHMIA**：结合 **基因组学度量**（如等位基因频率）和 **模型输出** 进行混合推断 | 对小型与大型 GPT‑style 基因生成模型均实现更高的攻击成功率，说明 DP 保护在基因数据上仍有缺口 |

**共同点**：三篇工作均围绕 **“在差分隐私约束下的精确推断”** 进行创新：**[4]** 在理论层面提升 **私选误差**；**[5]** 与 **[9]** 在 **实际攻击** 上加入 **领域知识（语法、基因学）**，显著提升攻击效能。

**区别**  
- **[4]** 属于 **机制设计**（DP 机制本身优化），偏理论；  
- **[5]** 与 **[9]** 属于 **攻击实现**，侧重 **特征工程** 与 **跨域信息融合**。

#### 4. 物理层/网络层安全通信  
| 论文 | 场景 | 创新点 | 评估 |
|------|------|--------|------|
| **[1]** “Secure Low‑altitude Maritime Communications via Intelligent Jamming” | 海上低空 UAV 网络（LAWNs） | 将 **智能干扰** 与 **部分可观测马尔可夫决策过程（POMDP）** 结合；提出 **SAC‑CVAE**（Soft Actor‑Critic + Conditional VAE）进行 **多目标（保密率 vs 能耗）** 优化 | 在仿真中实现 **保密率提升** 与 **能耗降低** 的双重效果 |
| **[11]** “LSEG: A Lightweight and Secure Key Exchange Protocol for Smart Grid Communication” | 智能电网 IoT 终端 | 统一使用 **Ed25519 ↔ Curve25519** 双向映射的 **椭圆曲线密钥对**；会话密钥由 **HKDF** 派生，使用 **ECDHE** 达成 **前向保密**；消息加密采用轻量 **ASCON128a** | 在树莓派等嵌入式平台上 **≤5.5 ms** 完成一次完整握手，通信开销仅 **1024 bits**，兼顾安全与低功耗 |

**共性**：两篇论文都针对 **资源受限的物联网** 场景，**在保证强安全属性的同时强调能耗/时延** 的优化。

**差异**  
- **[1]** 关注 **物理层保密**，使用 **深度强化学习** 生成 **动态干扰** 策略；  
- **[11]** 关注 **网络层密钥协商**，通过 **轻量密码原语** 实现 **快速安全握手**。

#### 5. 实时移动传感器隐私保护  
| 论文 | 方法 | 关键特性 | 实验结果 |
|------|------|----------|----------|
| **[7]** “Privacy on the Fly: A Predictive Adversarial Transformation Network” | **PATN**：基于历史传感信号预测并实时生成 **对抗扰动**，在采集点即刻应用 | **实时性**（无需完整序列）+ **低延迟** + **保持活动识别等下游任务的语义完整性** | 在两套数据集上将隐私推断 **ASR** 降至 **≈40%**，同时 **EER** 从 **<8%** 提升至 **≈45%**，相较基线提升 **16‑32%** |

**价值阐释**：PATN 通过 **先行预测 + 对抗扰动** 的方式，实现 **“即采即护”**，填补了传统 GAN／DP 方法在 **实时性** 与 **任务兼容性** 之间的空白。

#### 6. 去中心化可信系统（区块链+DAO）  
| 论文 | 系统构件 | 创新点 | 实验 |
|------|----------|--------|------|
| **[12]** “A Decentralized Retrieval Augmented Generation System with Source Reliabilities Secured on Blockchain” | **去中心化 RAG** + **可信源可靠度评分**（基于响应质量）+ **区块链智能合约** 记录评分 | 通过 **链上合约** 实现 **来源可靠性透明化** 与 **防篡改**；评分机制动态调节检索权重 | 在 Llama‑3B/8B 上相较集中式基线提升 **+10.7%**，成本下降 **≈56%**（批量更新） |
| **[13]** “QOC DAO – Stepwise Development Towards an AI‑Driven Decentralized Autonomous Organization” | **QOC（Question‑Option‑Criteria）模型** + **AI 代理** | 将 **决策拆解为加权标准**，使用 LLM 与 **利益对齐的 AI 代理** 进行 **自动化评估**；加入 **统计防篡改** 机制 | 通过案例展示提升 DAO 投票的 **透明度、可解释性与公平性**（实验细节未披露） |

**共性**：两篇工作都用 **区块链 + AI** 的组合实现 **去中心化治理/检索** 的 **可信与可审计**，并通过 **评价/评分机制** 解决了 **信息可靠性** 与 **决策公平性** 的难题。

---

### 三、创新方法深度解读（精选）

1. **SAC‑CVAE（[1]）**  
   - **软演员‑评论家（Soft Actor‑Critic）**：基于最大熵的离线强化学习框架，兼顾探索与收敛。  
   - **条件变分自编码器（Conditional VAE）**：在策略学习中加入 **优势条件潜在表征（advantage‑conditioned latent）**，实现 **状态空间降维** 与 **策略解耦**。  
   - **优势**：在 **部分可观测**（eavesdropper 位置不确定）环境下，能够同步 **提升保密率** 与 **降低 UAV 能耗**。

2. **MaxSpAN‑FL（[2]）**  
   - **最大跨度（Maximum Span）** 计算：选取网络中跨度最大的两个节点，使对手覆盖范围最大化。  
   - **中心性混合（Hybrid Centrality）**：依据 **节点度、介数、特征向量中心性** 计算放置概率，形成 **概率性布局**。  
   - **理论贡献**：证明 **特征向量中心性** 对去中心化 FL **不具优势**，提供新的安全评估视角。

3. **DBDI（[3]）**  
   - **方向性分解**：将 **安全对齐的单一方向** 划分为 **Harm Detection** 与 **Refusal Execution** 两条正交子空间。  
   - **自适应投影归零**：在 **关键层** 对 **Refusal Execution** 方向做投影归零，保持对 **危害检测** 的敏感性。  
   - **直接 Steering**：对 **Harm Detection** 方向进行 **梯度驱动的方向引导**，确保模型在该方向上不触发拒绝逻辑。

4. **PATN（[7]）**  
   - **预测式扰动生成**：使用 **历史传感序列** 预测即
