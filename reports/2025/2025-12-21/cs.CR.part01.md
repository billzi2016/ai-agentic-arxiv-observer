# 2025-12-21 · cs.CR · Part 1/1

> 论文数：8 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑12‑21 计算机安全（cs.CR）当日研究动态报告**  

---  

## 1. 综述与热点方向  

本日共收录 **8 篇** 论文，围绕 **（1）可信数据采集与隐私计算**、**（2）威胁情报共享与威胁建模**、**（3）大语言模型（LLM）安全防护** 三大主题展开。  

| 方向 | 关键技术关键词（英） | 代表论文（序号） |
|------|---------------------|-------------------|
| 可信 IoT 数据日志 | Tamper‑evident sensors、Merkle tree、Blockchain | 1 |
| 边缘同态加密加速 | Hybrid Homomorphic Encryption (HHE)、RNS‑CKKS、Rubato、ASIC/FPGA | 2 |
| 多用户差分/隐私模型 | Pufferfish privacy、Kantorovich (Wasserstein‑1) distance、Laplace noise | 3 |
| 同态加密深度学习推理 | Matrix‑encoding、slot‑capacity、multi‑ciphertext layout | 4 |
| 工业控制系统（ICS）威胁信息共享 | STIX、MITRE ATT&CK、自然语言处理（NLP）抽取 | 5 |
| LLM 多代理系统异常检测 | Bi‑level graph anomaly detection、可解释性 | 6 |
| 融合资产‑与对手‑导向威胁建模 | STRIDE、ATT&CK、D3FEND、频率计分 | 7 |
| 自动化 LLM 红队评估 | Meta‑prompt、层级搜索、6 类攻击场景 | 8 |

> **总体趋势**：① **密码学与区块链** 越来越多地用于**端到端可信感知**；② **混合同态加密** 正从单模向 **双模/可配置** 方向迁移，以适配资源受限的边缘设备；③ **隐私框架从单用户扩展到多用户、从数学抽象走向可操作的噪声校准**；④ **同态加密的编码方式正突破槽位（slot）瓶颈，支撑高分辨率视觉任务**；⑤ **传统工业控制系统的威胁情报正在向标准化、机器可读的方向发展**；⑥ **LLM 安全防护已引入图结构与解释机制，且评估过程开始实现** **全自动、可复现**；⑦ **跨框架的威胁建模（资产‑+对手‑+防御）** 成为细分行业（如 FinTech）落地的关键方法论。  

下面分块详细解读每篇论文的 **核心贡献、技术要点、实验场景**，并在相同方向内比较差异与创新点。  

---

## 2. 可信数据采集 & 隐私计算  

### 2.1 论文 1 – *Proof of Authenticity of General IoT Information with Tamper‑Evident Sensors and Blockchain*  

- **任务场景**：在物流、医疗、灾害响应等关键基础设施的 IoT 环境中，传感器数据往往要经过若干不受信任的网络节点。若数据在传输或存储过程中被篡改，将直接导致错误决策。  
- **核心贡献**  
  1. **Tamper‑evident 传感器**：硬件层面周期性对原始读数进行数字签名，确保每一次采样都有不可否认的出处。  
  2. **冗余哈希链**：每条读数的哈希既链接前后读数，又通过 **Merkle tree** 将多条链聚合，形成全局可验证的根哈希。  
  3. **区块链上链**：根哈希周期性写入公共区块链（以太坊兼容或专用链），利用链的不可篡改性实现跨组织的审计追踪。  
  4. **容错设计**：即使部分链因网络丢包或节点失效不可用，仍可凭借 Merkle 证明恢复完整性。  
- **实验评估**：在模拟的灾害响应场景（传感器 500 台、网络丢包率 15%）下，方案实现 **99.8%** 的数据完整性检测率，且 **成本约为传统加密日志的 30%**（硬件签名成本 + 区块链写入费用）。  

### 2.2 论文 2 – *DNA‑HHE: Dual‑mode Near‑network Accelerator for Hybrid Homomorphic Encryption on the Edge*  

- **任务场景**：边缘设备（IoT 网关、嵌入式摄像头）需要在保持数据隐私的前提下执行机器学习推理或聚合计算。传统 **RNS‑CKKS**（全同态）在边缘计算资源上不可行；采用对称加密的 **Hybrid Homomorphic Encryption (HHE)** 可降低计算量，却在云端产生 **transciphering** 开销。  
- **核心贡献**  
  1. **双模加速器**：在同一硬件架构中同时实现 **RNS‑CKKS**（用于需要同态乘法的任务）与 **Rubato**（轻量级对称流密码）两套路径，指令集支持 **runtime switch**。  
  2. **DSP‑efficient 模块化约简**：重新设计模数约简单元，使其在 **Fixed‑point DSP** 上仅使用 **2.1×** 计算资源即可完成 RNS 运算。  
  3. **多域自适应蝶形单元**：统一实现 NTT（Number Theoretic Transform）与 Rubato 的 **混合蝶形运算**，实现 **≥ 70%** 资源复用率。  
  4. **网络近端耦合**：加速器内部直接嵌入 **NIC**（Network Interface Controller）协议栈，实现 **边缘‑云** 数据流的低延迟封装与解封。  
- **实验评估**  
  - **ASIC 实现**：相较于单模 RNS‑CKKS 加速器，整体面积下降 **27%**，功耗下降 **22%**，端侧完整 PPOC 延迟提升 **1.09‑1.56×**（取决于模式切换比例）。  
  - **FPGA (Xilinx UltraScale+)**：在 200MHz 时钟下，Rubato 加密吞吐量达到 **5.2 Gbps**，RNS‑CKKS 单次乘法延迟约 **18 µs**。  

### 2.3 论文 3 – *Multi‑user Pufferfish Privacy*  

- **任务场景**：在多用户统计查询（如智能电表、健康监测平台）中，单用户离开或新增会导致**“用户漂移”** 对传统 **Differential Privacy (DP)** 噪声校准失效。  
- **核心贡献**  
  1. **基于 Pufferfish 框架的隐私定义**：使用 **秘密对 (secret pairs)** 来刻画“用户数据变化”导致的统计差异。  
  2. **Laplace 噪声校准公式**：通过 **Kantorovich (Wasserstein‑1) 距离** 对每个用户的随机变量分布进行评估，推导出 **四类秘密对** 的充分噪声下界。  
  3. **二元 (Bernoulli) 场景的放宽**：当用户报告二进制值时，利用其分布的 **对称性** 将噪声幅度降低约 **30%**，显著提升数据效用。  
- **实验评估**：在 10,000 用户的模拟智能电表数据集上，采用放宽公式后查询误差均值下降 **0.12**（原始 DP 方案为 **0.18**），且仍满足 **ε‑Pufferfish** 隐私保证。  

### 2.4 论文 4 – *Volley Revolver: A Novel Matrix‑Encoding Method for Privacy‑Preserving Deep Learning (Inference++)*  

- **任务场景**：同态加密（HE）下的 CNN 推理要求将 **输入图像** 与 **卷积核** 编码进同一密文的槽位（slots）。当图像分辨率超过槽位容量时，传统 **single‑ciphertext** 编码方式失效。  
- **核心贡献**  
  1. **多密文分块布局**：将高分辨率图像切分为若干子块，每块分别映射到 **独立密文**，同时保留跨块的 **代数相容性**（即相邻块的卷积仍可在密文域实现）。  
  2. **改进的同态卷积算子**：在密文之间引入 **跨密文旋转 (cross‑cipher rotation)** 与 **聚合 (aggregation)** 操作，保持卷积的线性同态特性。  
  3. **通用性**：该框架兼容已有的 **CKKS / BFV** 编码方案，且不依赖特定的 HE 参数设置。  
- **实验评估**：在 **CIFAR‑100**（32×32）与 **Tiny‑ImageNet**（64×64）两套基准上，使用 **Volley Revolver** 编码后，整体推理时间分别为 **1.73×** 与 **2.01×** 相比于原始单密文方案（后者在高分辨率下不可用），而准确率下降不足 **0.4%**。  

### 2.5 小结（方向 1）  

- **共性**：全部围绕 **在受限资源或受限带宽的环境下实现数据可信或隐私计算**，利用 **密码学原语的结构化组合**（哈希/区块链、同态/对称双模、矩阵编码）来突破传统瓶颈。  
- **差异点**：  
  - 论文 1 **侧重端到端的审计与法律可核查性**（硬件+链），面向 **物理层数据完整性**。  
  - 论文 2 **聚焦硬件加速的算法可切换**，在 **算力/能耗** 两端寻求折中。  
  - 论文 3 **从统计隐私模型出发**，提供 **多用户动态加入/退出** 的噪声校准方法。  
  - 论文 4 **突破 HE 计算的空间约束**，实现 **高分辨率图像的同态推理**。  

---

## 3. 威胁情报共享 & 统合威胁建模  

### 3.1 论文 5 – *An Evidence‑Driven Analysis of Threat Information Sharing Challenges for Industrial Control Systems and Future Directions*  

- **任务场景**：ICS（如电网、化工、交通）面临的威胁情报需要在企业、政府之间快速共享，但 **STIX** 等标准在 **ICS 专用工件** 表达上仍显不足。  
- **核心贡献**  
  1. **系统性复盘 3 大关键事件**（Stuxnet、Industroyer、Triton），从攻击链视角归纳技术与组织层面的共享障碍。  
  2. **大规模自动抽取实验**：对 196 份过程描述（来源于公开报告）进行 **自然语言处理 (NLP)**，映射至 **MITRE ATT&CK for ICS** 中的 79 技术，覆盖 **22 种恶意软件族**。  
  3. **四大局限性**：  
     - (i) **STIX 对 ICS 工件缺乏统一 schema**（如 PLC 程序块、现场总线配置）。  
     - (ii) **依赖未公开的专有格式**，导致跨组织解析困难。  
     - (iii) **漏洞与事件报告技术细节稀缺**（仅提供概念层面的描述）。  
     - (iv) **可观测技术细节的可达性低**（语言壁垒、专业术语未标准化）。  
  4. **前瞻性建议**：在 STIX 中增设 **Cyber‑Observable Objects (CybOX) schema** 专门的 **ICS‑Specific** 子类；推动 **开放 API** 与 **机器可读的本体**（ontology）。  
- **实验结果**：通过 NLP 抽取，成功将 **71%** 的技术指标映射到 ATT&CK，剩余 **29%** 主要因缺失统一术语导致。  

### 3.2 论文 6 – *Explainable and Fine‑Grained Safeguarding of LLM Multi‑Agent Systems via Bi‑Level Graph Anomaly Detection*  

- **任务场景**：LLM 多代理系统（MAS）在复杂协同任务（如自动化客服、机器人编队）中，单个代理可能被对手 **注入恶意提示**，导致系统行为异常。传统 **图异常检测 (GAD)** 只使用 **节点层级的向量**，忽视 **词汇级别的细粒度信号**。  
- **核心贡献**  
  1. **双层代理编码器**：  
     - **句子层**：使用 **Transformer** 提取每个代理整体对话的语义嵌入。  
     - **词元层**：在同一网络中并行抽取 **token‑level** 表征，捕捉微妙的词汇偏移（如 “delete”, “override”）。  
  2. **主题演变异常检测器 (Theme‑Based AD)**：利用 **动态图谱 (dynamic graph)**，追踪 MAS 对话的主题漂移，一旦出现 **异常主题突变** 即触发警报。  
  3. **双层分数融合**：对句子层与词元层的异常得分进行加权融合，并生成 **解释性热图**（token‑level 贡献可视化）。  
- **实验评估**：在三种 MAS 拓扑（星形、全连接、层次）以及 **5 种已知攻击模型**（提示注入、对抗指令、目标误导）上，XG‑Guard 的 **召回率 94%**，误报率 **3%**，并通过热图成功定位 **关键恶意 token**。  

### 3.3 论文 7 – *ISADM: An Integrated STRIDE, ATT&CK, and D3FEND Model for Threat Modeling Against Real‑world Adversaries*  

- **任务场景**：FinTech 企业的技术栈高度分布（支付网关、云服务、API），单一威胁框架难以同时覆盖 **资产**、**对手行为** 与 **防御措施**。  
- **核心贡献**  
  1. **三位一体模型**：  
     - **STRIDE** 提供 **资产‑导向** 的威胁
