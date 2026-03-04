# 2026-03-03 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑03 cs.CR 每日研究动态报告**  
（共 21 篇论文，汇总 6 大热点方向）

---

## Ⅰ. 移动端、车联网与去中心化基础设施安全  

### 1. 代表性工作概览  

| 编号 | 题目 | 关键贡献 | 研究场景 | 实验对象/数据 |
|------|------|----------|----------|---------------|
| **[1]** | Exploiting PendingIntent Provenance Confusion to Spoof Android SDK Authentication | 揭示 Android PendingIntent 在跨‑app SDK 鉴权中的“来源混淆”漏洞；提出基于 **Binder.getCallingUid()** 与服务器端证书哈希校验的防御框架。 | 第三方 SDK（跨应用）在内容发布、支付、身份联邦等敏感操作中的身份验证。 | 8 种 Android IPC 鉴权机制的系统化评估；实测攻击在真实设备上可偷取并重放合法 Partner PendingIntent。 |
| **[12]** | Gravity Falls: A Comparative Analysis of DGA Detection Methods for Mobile Device Spearphishing | 首次构建面向 **smishing**（短信钓鱼）场景的 DGA 数据集（Gravity Falls），系统评估 4 种传统/机器学习检测器在 4 种 DGA 战术上的表现。 | 移动端 SMS 链接的域名生成算法（DGA）检测。 | 2022‑2025 年间收集的 140 973 条 smishing 链接，TOP‑1M 域名作基线。 |
| **[13]** | Comparison of Credential Management Systems Based on the Standards of IEEE, ETSI, and YD/T 3957‑2021 | 对比北美 **IEEE 1609**、欧洲 **ETSI**、中国 **YD/T 3957‑2021** 三大 V2X 标准的证书格式、签名流程与密码算法效率；实现原型并测量签名/验证时延。 | V2X（车联网）证书管理与跨标准兼容性。 | 使用 NIST P‑256、SM2‑256 等不同椭圆曲线；实验在真实车载 ECU 上完成。 |
| **[19]** | Analyzing the Impact of Adversarial Attacks on C‑V2X‑Enabled Road Safety: An Age of Information Perspective | 提出 **资源饥饿攻击**（resource‑starvation）针对 NR‑V2X 资源分配；基于 **Age of Information (AoI)** 构建 DTMC 分析模型，量化对 ADS 服务级别要求 (SLR) 的削弱。 | 车联网中 **NR‑V2X**（5G‑NR）时延敏感应用的安全性评估。 | 仿真 10 000 次实验，发现 SLR 可被削弱至原目标的 85 % 甚至更低。 |

### 2. 共性与趋势  

1. **供应链与跨应用身份验证仍是移动安全薄弱环节**——[1] 通过 PendingIntent 演示了跨 SDK 鉴权的根本设计缺陷；同类漏洞在 Android、iOS 与车联网的 OTA/证书更新流程中日益受到关注。  
2. **攻击面从软件层延伸至协议层、时序层**——[12] 与 [19] 均展示了 **协议层（DGA/NR‑V2X）** 与 **时序层（AoI、资源分配）** 的新型攻击手法，迫切需要 **跨层防御**（如基于时序的异常检测、加密认证）。  
3. **标准碎片化导致互操作安全难以统一**——[13] 通过实测证书签名/验证成本，说明不同地区密码套件的实现差异可能成为系统瓶颈，呼吁 **统一的密码算法基准** 与 **跨标准的可信根**。  

### 3. 值得关注的技术细节  

- **Binder.getCallingUid()** 在 Android 内核层的调用者身份验证是唯一已知的防御手段；但其对第三方 SDK 的部署成本仍高。  
- **Gravity Falls** 数据集公开（GitHub），可直接用于评估新型 DGA 检测模型；其演进的 “字典拼接 + 主题组合” 形态提示检测模型必须具备 **语义上下文建模** 能力。  
- 在 NR‑V2X 资源饥饿攻击中，**自私行为的普通车辆** 也会加剧资源争夺，说明 **博弈论模型** 可能是下一步防御的研究热点。  

---

## Ⅱ. AI/LLM 安全、隐私与鲁棒性  

### 1. 代表性工作概览  

| 编号 | 题目 | 创新点 | 目标任务 | 实验/评估 |
|------|------|--------|----------|-----------|
| **[2]** | Extending the Formalism and Theoretical Foundations of Cryptography to AI | 构建 **AIOracle** 与 **安全游戏** 框架；定义 **完整性、保密性、可用性** 的统一模型；证明训练数据保密与系统完整性之间的冲突。 | 为 LM‑Agent 设计形式化的 **访问控制/权限模型**。 | 通过理论证明与案例分析，揭示现有隐私保护方案的局限。 |
| **[5]** | Scores Know Bobs Voice: Speaker Impersonation Attack | **特征对齐逆向**（feature‑aligned inversion）将生成模型潜在空间与说话人嵌入空间几何对齐；实现 **子空间投影攻击**，10×查询效率提升。 | 针对基于分数的 **Speaker Recognition Systems (SRS)** 发动 **冒充攻击**。 | 在 LibriSpeech、VoxCeleb 上实现最高 91.65% 成功率，仅 50 次查询。 |
| **[7]** | DSBA: Dynamic Stealthy Backdoor Attack with Collaborative Optimization in Self‑Supervised Learning | **双层协同优化**：外层训练后门编码器重塑特征空间，内层生成器自适应隐藏触发器；动态加权多目标损失实现 **高隐蔽性 + 高攻击成功率**。 | 在 **SSL**（SimCLR、MoCo、BYOL 等）中植入后门。 | 在 5 大公共数据集上，ASR 提升 > 20%，且对现有防御（STRIP、Neural Cleanse）鲁棒。 |
| **[8]** | Kraken: Higher‑order EM Side‑Channel Attacks on DNNs in Near and Far Field | 首次针对 **GPU Tensor Core** 进行 **近场电磁侧信道**（Correlation Power Analysis）攻击，成功恢复模型参数；进一步展示 **远场（100 cm）** 对 LLM 超参数的泄露。 | DNN（包括 LLM）模型的 **物理层窃取**。 | 在 NVIDIA A100 实验平台，恢复 85% 参数，误差 < 0.5%。 |
| **[10]** | Contextualized Privacy Defense for LLM Agents | **CDI**（Contextualized Defense Instructing）让一个 **Instructor 模型** 在执行过程中生成逐步隐私指令；配合 **RL** 优化，使隐私保持率 94.2% 且有用性 80.6%。 | LLM‑Agent 在多轮对话/工具调用中处理用户个人信息。 | 在 OpenAI gpt‑4‑turbo 与自研工具链的模拟环境中测试。 |
| **[16]** | On Google's SynthID‑Text LLM Watermarking System: Theoretical Analysis and Empirical Validation | 提供 **Tournament‑based** 水印的 **均值分数** 与 **贝叶斯分数** 的理论安全性分析；提出 **层级膨胀攻击** 破坏均值分数；证明 **p=0.5** 为最优伯努利参数。 | 检测 AI 生成文本的 **水印**。 | 在 5 大开源 LLM（GPT‑Neo、LLaMA 等）上验证攻击与防御效果。 |
| **[18]** | Parallel Test‑Time Scaling with Multi‑Sequence Verifiers | **MSV** 同时对所有 N 条候选答案进行交互式打分，提升 **校准度**；流式版本实现 **早停**，在相同准确率下降低约 50% 推理时延。 | LLM **并行解码**（best‑of‑N）场景。 | 在 GSM8K、MMLU 等基准上对比传统单序列验证器。 |
| **[21]** | Benchmark of Benchmarks: Unpacking Influence and Code Repository Quality in LLM Safety Benchmarks | 系统化测量 **31** 个 LLM 安全基准的 **可运行性、安装文档、伦理提示**；发现仅 39% 可直接运行，只有 6% 提供伦理警示。 | LLM 安全评估基准的 **代码质量与采纳因素**。 | 通过 220 人时的手动测试与 382 篇对照论文的文献计量分析得到结论。 |

### 2. 共性与技术趋势  

1. **形式化安全模型正在从传统密码学向 AI/Agent 扩展**——[2] 将安全游戏、完备性、鲁棒性统一，奠定了后续 **LLM/Agent 访问控制** 的理论基础。  
2. **攻击手段从黑盒查询转向特征空间对齐与硬件侧信道**——[5] 的特征对齐逆向、[7] 的协同优化后门、[8] 的 Tensor‑Core 电磁泄漏，表明 **攻击者正在寻找更高效、更低查询成本的突破口**。  
3. **防御正向从被动检测向主动、上下文感知的指令生成转变**——[10] 的 CDI、[16] 的水印层级设计、[18] 的多序列校准均强调 **在生成过程中即时干预** 而非事后审计。  
4. **基准生态的可复现性与伦理合规成为公开评测的核心瓶颈**——[21] 揭示了 LLM 安全基准在 **代码质量、运行可性、伦理警示** 方面的系统性缺陷，提示社区需要 **统一的基准交付标准**（如可重复运行的 Docker 镜像、伦理声明模板）。  

### 3. 关键技术细节  

- **Feature‑aligned inversion**：先训练一个逆向模型，使其输出的 latent 向量在 **Speaker Embedding 空间** 与目标说话人最近，随后在该 latent 上做梯度上升，极大降低查询次数。  
- **Collaborative Optimization**（DSBA）: 外层使用 **对抗性特征空间映射 loss**；内层生成器使用 **动态触发器噪声调度**，两层交替优化实现 **攻击成功率 90%+、可检测性 < 5%**。  
- **Multi‑Sequence Verifier**：通过 Transformer 编码全局候选集合，捕获 **候选间相似度** 与 **冲突信息**，实现 **校准误差下降 30%**，并基于 **分数阈值动态 early‑stop**，整体延迟降低约 48%。  
- **Layer‑inflation 攻击**（SynthID‑Text）：在水印生成的 Tournament 过程引入额外层级，使 **均值分数** 稀释，攻击者只需 **增加 2‑3 层** 即显著降低检测率；而 **贝叶斯分数** 对此更具鲁棒性。  

---

## Ⅲ. 联邦学习、差分隐私与量子抗性  

### 1. 代表性工作概览  

| 编号 | 题目 | 关键贡献 | 目标场景 | 主要实验 |
|------|------|----------|-----------|----------|
| **[6]** | Understanding the Resource Cost of Fully Homomorphic Encryption in Quantum Federated Learning | 首次在 **QCNN** 上使用 **CKKS** 同态加密进行联邦训练，评估 **内存/通信开销** 与模型性能之间的权衡。 | QFL（Quantum Federated Learning）中的隐私保护。 | 在 MRI 脑肿瘤数据集上训练，发现通信流量 ↑ 12×、内存占用 ↑ 9×，但模型准确率下降约 3%。 |
| **[11]** | RAIN: Secure and Robust Aggregation under Shuffle Model of Differential Privacy | 设计 **sign‑space aggregation** 与 **两阶段 secret‑shared shuffle/aggregation**，在 Shuffle‑DP 环境下实现 **鲁棒聚合 + 完整性验证**，通信成本下降 90×，聚合时间加速 10×。 | DP‑FL 中的 **抗投毒** 与 **可验证聚合**。 | 在 FEMNIST、CIFAR‑10 等大规模基准上，攻击成功率降低至 < 2%，准确率几乎不受影响。 |
| **[14]** | Zero‑Knowledge Federated Learning with Lattice‑Based Hybrid Encryption for Quantum‑Resilient Medical AI | 提出 **ZKFL‑PQ**：ML‑KEM (FIPS 203) + lattice‑ZKP + BFV 同态加密，实现 **零知识梯度完整性证明** 与 **后量子安全聚合**。 | 医疗 AI 跨医院联邦学习。 | 在合成医学成像数据上 5 客户端 10 轮训练，攻击下模型准确率保持 100%，但计算开销约 20×。 |
| **[11]** (再次列出是因为它与 **Shuffle‑DP** 直接关联) | — | — | — | — |

### 2. 共性与趋势  

1. **后量子密码成为联邦学习隐私的硬核需求**——[6]、[14]
