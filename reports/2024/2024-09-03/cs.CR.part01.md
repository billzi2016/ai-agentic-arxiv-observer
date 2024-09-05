# 2024-09-03 · cs.CR · Part 1/1

> 论文数：20 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑09‑03  cs.CR  研究动态报告**  
（共 20 篇论文，全文基于摘要原文撰写，未进行任何捏造或推断）

---

## 一、当日热点方向概览  

| 热点方向 | 关键驱动力 | 典型应用场景 |
|----------|------------|--------------|
| **隐私保护与安全计算** | 传统加密机制成本高、数据共享监管日益严格 | 联邦学习安全聚合、NeRF 3D 重建、区块链隐私验证、后量子防御 |
| **区块链与去中心化信任** | 需要在无可信第三方的环境下验证数据完整性 | 空间情报（TDM）验证、CDN 域名验证、频谱管理、防 DoS、分布式账本多层验证 |
| **自动化安全测试（Fuzzing）** | 新兴平台（WebGPU、智能合约）缺乏成熟测试手段 | WebGPU shader 编译器、以太坊智能合约、查询系统属性推断 |
| **硬件侧信道与空冷泄漏** | 侧信道攻击仍是高价值威胁，硬件防护手段多样化 | FPGA 运行时随机化、RAM‑radio 信号泄漏、动态电压频率调节 |
| **大语言模型（LLM）安全** | LLM 正在进入关键业务，后门与安全性成为焦点 | 架构层后门、AI Agent 安全框架 |
| **零知识与后量子密码** | 区块链与隐私交易对 ZK 与后量子安全需求激增 | ZK‑friendly hash 基准、Module‑LWE/SIS 签名、PACDoSQ 框架 |
| **系统级安全建模与可信启动** | 关键基础设施（应急通信、网络引导）面临复杂攻击面 | ESCS 图模型仿真、网络‑boot 可信链路 |

> **整体趋势**：  
> 1. **“隐私‑安全‑去中心化”** 正在融合：从 **安全聚合**、**分布式深度学习** 到 **后量子防护**，研究者倾向于在同一系统中同时满足 **隐私、完整性、抗量子** 三大需求。  
> 2. **攻击面迁移**：从传统服务器转向 **浏览器 GPU、智能合约、空气隔离硬件**，对应的 **模糊测试** 与 **侧信道分析** 技术快速迭代。  
> 3. **工具化、自动化** 越发重要：如 **DVAHunter、QueryCheetah、DogeFuzz、DarthShader**，均展示了 **自动化检测** 在提升安全评估效率方面的潜力。

---

## 二、代表性工作细分阐述  

### 1. 隐私保护与安全计算  

| 编号 | 论文 | 关键贡献 & 方法 | 任务/场景 | 实验/评估 |
|------|------|----------------|-----------|-----------|
| **[1]** | *An Array Intermediate Language for Mixed Cryptography* | 提出 **AIRduct**：面向 **Viaduct 编译器** 的数组化中间表示（IR），专为交互式、多元密码（MPC、ZKP）程序生成高效代码而设计。IR 可扩展，支持新加入的密码原语。 | 编译器后端、跨协议安全计算框架 | 论文侧重概念描述，未提供实验细节（摘要未披露） |
| **[4]** | *ACCESS‑FL: Agile Communication and Computation for Efficient Secure Aggregation in Stable Federated Learning Networks* | 设计 **ACCESS‑FL**：在 **honest‑but‑curious** 场景下，仅在 **两两客户端间** 生成共享密钥，摒弃双掩码、秘密共享等高开销步骤，实现 **常数级**（与客户端数无关）的通信与计算成本。 | 联邦学习（MNIST / FMNIST / CIFAR）安全聚合 | 与 **SecAgg / SecAgg+** 对比，显著降低计算/通信开销 |
| **[3]** | *$S^2$NeRF: Privacy‑preserving Training Framework for NeRF* | 先提出 **SplitNeRF**（利用 **Split Learning** 进行客户端/服务器协同训练），随后发现基于梯度与少量泄漏图像的 **Surrogate Model Attack** 与 **Scene‑aided Surrogate Model Attack**。提出 **$S^2$NeRF**：在共享梯度中加入 **梯度范数衰减噪声**，在保证 NeRF 重建质量的同时防止隐私泄露。 | 3D 重建（NeRF）跨机构协作 | 多数据集实验验证防御效果，兼顾模型效能 |
| **[13]** | *Benchmarking ZK‑Friendly Hash Functions and SNARK Proving Systems for EVM‑compatible Blockchains* | 在 **bn254** 曲线上，对 **Groth16** 证明系统分别评测 **Poseidon、Poseidon2、Neptune、GMiMC** 等 5 种 ZK‑friendly 哈希，以及 3 种 SNARK 系统。提出 **sequencer** 角色提升 **batch‑processing** 隐私交易效率。 | 区块链隐私交易、EVM 兼容链 | Poseidon2 在运行时、内存占用、链上费用上均优于基准，链上成本下降 73%（EVM）/26%（Hedera） |
| **[12]** | *Private Electronic Payments with Self‑Custody and Zero‑Knowledge Verified Reissuance* | 在已有 **Goodell‑Toliver‑Nakib** 协议上加入 **审计日志 + 零知识证明**，实现 **资产重发** 时仅证明日志中存在有效条目而不泄露具体条目，消除持有者对前一次交易密钥的依赖。 | 电子支付、合规审计 | 通过理论安全证明展示匿名性与防止伪造资产的双重保障 |
| **[16]** | *A Digital signature scheme based on Module‑LWE and Module‑SIS* | 改进 **Sharafi‑Daghigh** 模块化 LWE/SIS 签名，增加 **安全裕度** 与 **更低的解码失败概率**（代价是增大底层环模数）。 | 后量子数字签名 | 仅给出安全性与性能的理论对比，未提供具体实现数据 |

> **共性**：这些工作均围绕 **“在保持功能/性能的前提下强化隐私或后量子安全”**，采用 **噪声注入、零知识、模块化数学结构、轻量化协议** 等手段。  
> **差异**：  
> - **AIRduct** 侧重 **编译器层面** 的密码抽象，提供 **语言/IR** 支持；  
> - **ACCESS‑FL** 与 **$S^2$NeRF** 则分别针对 **分布式机器学习** 与 **3D 重建** 场景的 **通信/梯度泄露** 进行防御；  
> - **ZK‑hash 基准** 与 **Module‑LWE/SIS 签名** 更关注 **密码原语本身** 的性能与安全性；  
> - **支付协议** 兼顾 **合规审计** 与 **匿名性**，体现“**合规‑隐私并重**”的趋势。

---

### 2. 区块链 & 去中心化信任  

| 编号 | 论文 | 关键贡献 & 方法 | 任务/场景 | 实验/评估 |
|------|------|----------------|-----------|-----------|
| **[2]** | *On‑chain Validation of Tracking Data Messages (TDM) Using Distributed Deep Learning on a Proof of Stake (PoS) Blockchain* | 将 **Transformer‑based 轨道传播器** 部署在 **PoS 区块链** 上，实现对 **RSO（空间目标）观测 TDM** 的去中心化验证。观察者提供带 **Stake** 的 TDM 数据，验证者运行分布式模型进行交叉验证；奖励/惩罚机制确保数据诚实。 | 空间态势感知（SSA）可信观测 | 与传统 SGP4 对标，Transformer 精度更高；实验在真实 PoS 链上完成（摘要未给出具体数值） |
| **[9]** | *Detecting and Measuring Security Implications of Entangled Domain Verification in CDN* | 开发 **DVAHunter**：自动化检测 CDN 中 **Absence of Domain Verification (DVA)** 漏洞；在 45 家 CDN 中发现 **39 家** 完全缺失验证，**332K** 子域受威胁。已向 12 家供应商披露，6 家完成补丁。 | CDN 域名滥用（隐蔽通信、劫持） | 大规模测量 89M 子域，提供漏洞确认与修复建议 |
| **[10]** | *Privacy‑Preserving and Post‑Quantum Counter Denial of Service Framework for Wireless Networks* | 提出 **PACDoSQ**：融合 **多服务器 PIR、Post‑Quantum‑secure Tor、哈希挑战**（client‑server puzzles）实现 **位置隐私 + 防 DoS + PQ 安全** 的频谱管理框架。引入 **private spectrum bastion** 数据库概念，形式化安全证明并进行性能评估。 | 无线频谱接入、IoT/移动网络 | 通过原型实验展示可接受的延迟与吞吐量（摘要未列具体数值） |
| **[19]** | *Multilevel Verification on a Single Digital Decentralized Distributed (DDD) Ledger* | 设想 **多层次验证** 的区块链模型：在层级体系中，每层可对下层工作进行独立验证，提供 **层间一致性、故障概率估计**。提出数学模型与实现路线图。 | 需要层级审计的分布式系统 | 主要理论模型，暂无实测数据 |
| **[8]** | *The Impact of Run‑Time Variability on Side‑Channel Attacks Targeting FPGAs* | 通过 **细粒度动态电压/频率调节（DVFS）** 执行器，系统性评估 **运行时随机化** 对抗 FPGA 上密码实现的 **侧信道攻击** 的有效性。 | FPGA 密码实现防护 | 在真实硬件上收集功耗/电磁泄漏数据，给出变量参数与安全性之间的定量关系 |
| **[14]** | *QueryCheetah: Fast Automated Discovery of Attribute Inference Attacks Against Query‑Based Systems* | 结合 **搜索空间剪枝 + 高效梯度估计**，在属性推断攻击任务上 **18×** 超越现有自动化工具；能够快速生成更强的攻击向量并评估不同防御。 | 数据查询接口隐私评估 | 对多种 QBS 实例进行实验，展示攻击强度提升与运行时间降低 |
| **[20]** | *Securing Network‑Booting Linux Systems …* | 通过 **Secure Boot + iPXE 签名** + **TPM** 实现网络远程启动（NEMO）全过程的 **身份、机密性、镜像完整性** 验证。实验显示 **无显著启动时延**，仅在 TPM 加密步骤产生轻微开销。 | 大规模实验室/数据中心网络启动 | 在巴登‑符腾堡大学集群部署，评估安全性与性能影响 |
| **[7]** | *Graph‑based Modeling and Simulation of Emergency Services Communication Systems* | 构建 **图‑驱动离散事件仿真框架**：每个节点为有限状态机，边为消息通道；采用 **集群点过程** 生成呼叫突发；在 **Seattle Police Department ESCS** 上验证可扩展性。 | 应急通信网络可靠性/灾难恢复 | 已实现 CPU 版仿真，正在开发 GPU 加速版本 |

> **共性**：这些研究都在 **去中心化/分布式** 环境下寻找 **信任根基**：  
> - **链上/链下的模型/验证**（[2]、[9]、[10]、[19]）通过 **共识、加密、零知识** 为数据完整性提供保障；  
> - **硬件层面的随机化**（[8]）与 **系统级仿真**（[7]）则从 **物理/网络层** 视角评估安全性；  
> - **Secure Boot + TPM**（[20]）展示了 **传统 IT 基础设施** 同样需要 **链式信任**。

> **差异**：  
> - **[2]** 把 **深度学习模型** 直接切片分布到区块链节点，侧重 **数据验证** 与 **奖励机制**；  
> - **[9]** 与 **[10]** 则在 **服务层**（CDN、频谱）发现 **协议缺失** 或 **隐私泄露**，并提供 **漏洞披露** 与 **系统级防护**；  
> - **[8]** 与 **[19]** 更偏向 **硬件/协议抽象**（侧信道、层级共识）而非具体业务场景。

---

### 3. 自动化安全测试（Fuzzing）  

| 编号 | 论文 | 关键贡献 & 方法 | 目标平台 | 实验/评估 |
|------|------|----------------|----------|-----------|
| **[5]** | *DogeFuzz: A Simple Yet Efficient Grey‑box Fuzzer for Ethereum Smart Contracts* | 实现 **黑盒 + 两种灰盒**（覆盖引导、定向）模糊测试框架 **DogeFuzz‑G / DogeFuzz‑DG**，不依赖符号执行或机器学习。对标 **sFuzz、ILF、Smartian**，在 **代码覆盖率** 与 **漏洞发现率** 上优于前两者，略逊于 **Smartian**。 | 以太坊智能合约（EVM） | 在公开基准上对比实验，展示更高的效率与可扩展性 |
| **[6]** | *DarthShader: Fuzzing WebGPU Shader Translators & Compilers* | 首个 **跨 IR 与 AST 双层变异** 的 **WebGPU shader** 模糊器；针对 **shader 编译管线** 中不同阶段使用专属突变策略。实现 **全管线** 模糊，覆盖 **Chrome / Firefox / Safari** 现代浏览器，发现 **39** 软件缺陷，其中 **15** 已分配 CVE。 | WebGPU shader 翻译器（浏览器） | 通过 **代码覆盖率** 与 **缺陷发现数** 超越现有 fuzzers，进行消融实验验证关键设计 |
| **[14]** | *QueryCheetah*（已在第 2 部分出现） | 通过 **快速搜索空间剪枝 + 高效属性推断模型**，在 **属性推断攻击** 场景实现 **18 倍** 加速，能够在更大查询语法上发现更强攻击。 | Query‑Based Systems（数据查询平台） | 对多个真实 QBS 进行评估，展示更高攻击成功率与更低计算成本 |
| **[11]** | *Exploiting the Vulnerability of Large Language Models via Defense‑Aware Architectural Backdoor* | 提出 **架构层后门**：在模型层内部加入 **触发检测模块 + 高斯噪声注入模块**，无需改动训练数据，即可在 **推理时** 触发后门；可在 **微调、再训练** 后依然存活，规避 **BDDR** 等输出概率防御。 | 大语言
