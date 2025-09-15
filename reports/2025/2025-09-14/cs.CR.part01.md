# 2025-09-14 · cs.CR · Part 1/1

> 论文数：11 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑14 cs.CR 研究动态报告  

**本文档基于当天公开的 11 篇论文标题与摘要，严格遵循原文信息，未进行任何未出现的推断或捏造。**  

---

## Ⅰ 热点方向概览  

| 方向 | 主要议题 | 代表性论文 |
|------|----------|------------|
| **物理层与硬件安全** | 传感器篡改、外设引发的低层攻击（Rowhammer、PCIe/Thunderbolt） | ① SoK: How Sensor Attacks Disrupt Autonomous Vehicles ② Thunderhammer |
| **网络协议与系统隔离** | 隐私‑增强 DNS、WebAssembly 资源隔离、容器化安全 | ② ODoQ ③ Exploring and Exploiting the Resource Isolation Attack Surface of WebAssembly Containers |
| **密码学理论与实现** | 混沌密码系统的安全分析、在非交换乘法群上实现 LWE | ③ Cryptanalysis and design for a family of plaintext‑non‑delayed chaotic ciphers ④ Implementation of Learning with Errors in Non‑Commuting Multiplicative Groups |
| **AI/ML 安全与隐私** | 编译器引入后门、联邦学习梯度泄露、GUI 代理的环境注入、对抗样本的鲁棒检测 | ④ Your Compiler is Backdooring Your Model ⑤ MAUI ⑥ Environmental Injection Attacks against GUI Agents ⑦ DMLDroid |
| **隐私保护与对抗检测** | 合成式人脸保护、恶意代码检测的多模态融合 | ⑧ Make Identity Unextractable yet Perceptible ⑨ DMLDroid (Android Malware Detection) |

整体来看，**安全与隐私已渗透至系统的每一层**：从硬件电路、网络协议、操作系统/容器，到机器学习模型本身以及面向用户的隐私感知。各论文大多呈现**跨层/跨域的攻击思路**，并同步提出对应的防御或改进机制。  

---

## Ⅱ 代表性工作详析  

### 1. 物理层攻击：传感器篡改 & 外设 Rowhammer  
- **[1] SoK: How Sensor Attacks Disrupt Autonomous Vehicles**  
  - **核心贡献**：构建 **\Model (\modelAbbr)**，一个 **图‑结构的端到端分析框架**，系统性映射传感器攻击如何在感知、定位、规划、控制等模块之间传播，直至产生实际物理影响。  
  - **主要发现**：提炼出 **8 条关键结论**（如攻击链的可行性、跨模态依赖的薄弱环节）并挖掘 **12 条此前未被关注的攻击向量**，其中多条利用了模块间交互（例：摄像头‑雷达‑GPS 同步错误）进行误导。  
  - **实验验证**：在真实车载平台和仿真环境中实现 **概念验证实验**，展示部分新攻击向量的可行性。  

- **[10] Thunderhammer: Rowhammer Bitflips via PCIe and Thunderbolt (USB‑C)**  
  - **核心贡献**：首次揭示 **PCIe/Thunderbolt 外设** 可作为 Rowhammer 的 **新攻击通道**，即通过外接设备发起的高速内存请求触发 DRAM 位翻转。  
  - **技术要点**：通过定制硬件逆向解析 PCIe 请求调度机制，设计 **精准计时的 hammering pattern**，在 DDR4 系统上成功实现位翻转。  
  - **安全意义**：扩展了 Rowhammer 攻击的威胁模型，从 **纯软件**（浏览器‑JS）或 **本地代码** 扩展到 **外设层**，提示供应链安全需要关注 **I/O 总线** 的硬件防护。

> **共性**：两篇工作均从 **底层硬件/传感器** 入手，强调 **攻击链的跨模块传播**（传感器→控制，PCIe→内存），并提供 **系统化的攻击模型** 与 **实验验证**，为未来的防御（如多模态冗余、硬件访问监管）指明方向。

### 2. 网络协议与容器隔离  
- **[2] ODoQ: Oblivious DNS‑over‑QUIC**  
  - **目标**：在同一协议中兼顾 **用户身份隐私**（Oblivious DNS）与 **查询延迟降低**（DNS‑over‑QUIC）。  
  - **实现思路**：在 QUIC 上引入 **中继代理服务器**，客户端的查询在到达递归解析器前经过代理的加密混淆，防止解析器直接看到请求者 IP。  
  - **创新点**：首次融合 **Oblivious DNS** 与 **QUIC** 的传输特性，提供 **单一协议栈** 的双重优势。  

- **[7] Exploring and Exploiting the Resource Isolation Attack Surface of WebAssembly Containers**  
  - **研究对象**：WebAssembly（Wasm）运行时的 **资源隔离**（CPU、内存、I/O）机制。  
  - **方法**：提出 **静态分析工具链**，系统化枚举 WASI/WASIX 接口可能被滥用的路径；随后设计 **多种利用策略**（如无限循环耗尽 CPU、恶意文件写入占满磁盘）。  
  - **实验结果**：恶意 Wasm 实例能够显著 **拖慢宿主系统** 甚至影响同一物理机上的其他容器；对策包括 **资源配额动态调节** 与 **接口白名单**。  

> **共性**：两篇论文均关注 **底层协议/运行时的隐私/隔离设计缺陷**，并通过 **实验验证** 展示了 **性能/安全的权衡**。ODoQ 关注网络层的 **身份隐蔽**，而 Wasm 工作则聚焦 **资源管理**，共同提醒系统设计者在 **功能与安全** 之间需做细致的权衡。

### 3. 密码学理论与实现  
- **[3] Cryptanalysis and design for a family of plaintext‑non‑delayed chaotic ciphers**  
  - **问题**：大量混沌密码的 **扩散层** 采用 “plaintext‑non‑delayed” 结构，仅在密文端加入反馈，安全性仅凭 **统计测试**。  
  - **攻击成果**：提出四种新攻击：① 同质操作差分攻击、② S‑PTC 攻击、③ **Impulse‑Step‑Based Differential Attack (ISBDA)**、④ **Chain Attack**。尤其是 **链式攻击** 能在 **多阶段置换‑扩散‑置换** 结构中通过 **求解线性方程组** 还原全部置换。  
  - **新方案**：基于上述分析，提出 **Plaintext‑Delayed Chaotic Cipher (PDCC)**，通过在扩散方程中加入 **明文延迟项**，显著提升对上述攻击的抗性。  

- **[6] Implementation of Learning with Errors in Non‑Commuting Multiplicative Groups**  
  - **核心思路**：将经典的 **LWE**（学习误差）问题推广到 **非交换乘法循环群**（M2t），利用该群的 **双循环最大乘法阶** 构造 **可靠的消息恢复判定**。  
  - **实现要点**：在 **M2t** 中实现 Regev 的 LWE 方案，证明在 **非交换性** 下仍可获得与原始 LWE 相当的 **安全级别**。  
  - **意义**：为 **后量子密码** 提供了新的代数基底，拓宽了 LWE 在更广阔群结构上的适用性。  

> **共性**：两篇工作均 **从理论到实现**，一方面揭示现有方案的 **安全盲点**（混沌密码的统计误导、LWE 在传统交换群的局限），另一方面提供 **结构化的改进**（PDCC、非交换 LWE），展示了密码学在 **模型假设** 与 **数学结构** 上的持续创新。

### 4. AI/ML 安全与隐私  
| 论文 | 攻击/防御目标 | 关键技术 | 实验/数据 |
|------|--------------|----------|-----------|
| **[4] Your Compiler is Backdooring Your Model** | 利用 **DL 编译器** 在编译阶段悄悄植入后门 | 编译不一致性 (Compilation Inconsistency) → 触发后门仅在编译后激活；**自然触发** 检测 31/100 HuggingFace 模型 | 6 种模型 × 3 商业编译器 × 2 硬件平台，后门成功率 100%，不影响原始准确率 |
| **[11] MAUI: Reconstructing Private Client Data in Federated Transfer Learning** | **梯度泄露**：仅利用分类头的梯度重建原始输入 | 从梯度提取 **“鲁棒特征表示”** → 逆向映射为图像；无需修改模型结构 | CIFAR‑10、ImageNet 上的 CNN、VGG11、ResNet‑18/50、ShuffleNet‑V2、ViT‑B‑32；PSNR 提升 40‑120% |
| **[9] Environmental Injection Attacks against GUI Agents** | 在 **动态网页** 环境中骗取 **LVLM**（大语言模型 + 视觉）代理的行为 | ① **LLM‑Driven Environment Simulation** 生成多样化网页；② **Attention Black Hole** 将注意力权重转化为监督信号 | 6 个真实网站 × 4 种 LVLM 代理，攻击成功率显著高于已有方法 |
| **[5] DMLDroid: Deep Multimodal Fusion Framework for Android Malware Detection** | 对抗 **代码混淆** 与 **对抗样本** 的 Android 恶意软件检测 | 融合 **权限/意图 (Tabular)**、**DEX 图像**、**API 调用图** 三模态；采用 **动态加权融合** | CICMalDroid 2020 数据集：原始准确率 97.98%，在混淆/对抗场景下仍保持 ≥98% |

**共同点与差异**  
- **共同点**：均针对 **AI 系统的供应链或交互层面**（编译、联邦学习、GUI 代理、恶意软件检测）发起 **新型攻击**，并提供 **系统性的实验评估**。  
- **差异**：  
  - 编译器后门 **利用模型语义改变**，不依赖外部输入；  
  - MAUI 侧重 **梯度信息的逆向利用**，强调 **无显式结构改动** 的隐蔽性；  
  - Chameleon（论文 9）通过 **环境模拟+注意力约束** 强化对 **动态网页** 的攻击适配性；  
  - DMLDroid 关注 **检测模型的鲁棒性**，通过 **多模态融合** 抵御 **代码混淆** 与 **对抗扰动**。

### 5. 隐私保护的合成式方法  
- **[8] Make Identity Unextractable yet Perceptible: PerceptFace**  
  - **攻击认知**：传统 **扰动式**（adversarial perturbation）防护在理论上可被逆向恢复，且对人类感知影响不确定。  
  - **创新思路**：采用 **合成式（synthesis‑based）** 生成全新人脸图像，使得 **机器学习模型** 无法提取身份特征，而 **熟人** 仍能通过 **“身份感知”**（而非细致像素比对）辨认。  
  - **技术突破**：设计 **感知相似度损失（Perceptual Similarity Loss）**，在对人眼敏感的面部区域保持高度相似度，从而实现 **“可辨‑不可抽取”** 的双重目标。  
  - **实验**：对比现有扰动方案，PerceptFace 在 **身份保护率** 与 **视觉可辨率** 上实现更佳平衡，并公开 API 供研究者直接使用。  

> **从更宏观的视角**，此工作展示了 **从“扰动”向“合成”转变** 的趋势，强调 **人类感知模型** 与 **机器特征抽取模型** 的不同需求。

---

## Ⅲ 新颖方法盘点  

| 方法名称 | 所属论文 | 关键创新点 | 适用场景 |
|----------|----------|------------|----------|
| **\Model (\modelAbbr)** | SoK (①) | **图结构端到端映射**，从传感器攻击点到物理影响的完整链路分析；发现 **12 条未被关注的跨模块攻击向量**。 | 自动驾驶、无人机、地面机器人 |
| **ODoQ** | ODoQ (②) | **QUIC + Oblivious DNS** 双重特性；引入 **中继代理** 隐匿客户端 IP。 | 隐私增强的 DNS 解析服务 |
| **Impulse‑Step‑Based Differential Attack (ISBDA)** | Chaotic Cipher (③) | **冲击‑步骤** 差分策略，针对明文‑非‑延迟结构的弱点 | 混沌密码安全评估 |
| **Chain Attack** | Chaotic Cipher (③) | **链式破解**：通过恢复所有置换并求解线性方程组一次性破坏多阶段扩散 | 多阶段 PNDCC 系列密码 |
| **PDCC (Plaintext‑Delayed Chaotic Cipher)** | Chaotic Cipher (③) | 在扩散方程加入 **明文延迟项**，阻止上述差分/链式攻击 | 设计更安全的混沌密码 |
| **非交换群 LWE 实现** | LWE (⑥) | 将 LWE 迁移到 **M2t** 非交换乘法循环群；利用双循环最大阶特性实现 **误差解码**。 | 后量子密码研究、密码协议的多
