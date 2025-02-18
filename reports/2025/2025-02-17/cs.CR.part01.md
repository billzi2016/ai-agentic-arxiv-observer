# 2025-02-17 · cs.CR · Part 1/1

> 论文数：21 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑17 计算机安全（cs.CR）每日研究动态报告  
**数据来源**：该日期下 arXiv cs.CR 类别共 21 篇论文的标题与摘要  

---

## 一、热点概览  

| 方向 | 关键议题 | 代表性论文（数量） |
|------|----------|-------------------|
| **LLM 与大模型安全** | 越来越多的研究聚焦于**越狱（jailbreak）攻击**、**后门隐藏**以及**记忆泄露**，并提出**动态防御、模型编辑、对抗训练**等新型防御手段。 | CCJA、DELMAN、ReVeil、BackdoorDM、MEXTRA、ADPO、BaxBench |
| **区块链/DeFi 与智能合约安全** | LLM 用于**价格模型抽象**、**合约审计**，同时出现针对**游戏作弊**的虚拟机内省攻击。 | DeFiScope、SmartLLM、VIC |
| **IoT / IoMT 安全监测** | 多模态与混合深度学习模型（SOM+DBN+AutoEncoder、XGBoost+LSTM、投票集成）在**异常检测**、**入侵检测**、**时空查询**方面取得显著提升。 | Optimized detection of cyber‑attacks on IoT networks、Enhanced Anomaly Detection in IoMT Networks、Hybrid Machine Learning Models for Intrusion Detection in IoT、Trinity |
| **隐私保护与去中心化存储** | 区块链、**零知识证明**、**功能秘密共享**等技术用于**行为数据**、**广告出价**等场景的安全、匿名存储与共享。 | User‑Centric Data Management in Decentralized Internet of Behaviors、A Zero‑Knowledge Proof for the Syndrome Decoding Problem in the Lee Metric、CriteoPrivateAds |
| **人机交互的可用性与社会化安全** | **老年人密码管理**、**残障友好 2FA**、**攻击‑防御树的技术门槛**等研究揭示了安全技术向普通用户的可达性问题。 | “I’m 73…”, 2FA, A limited technical background is sufficient for attack‑defense tree acceptability |
| **基准、数据集与评测** | 为**后门攻击**、**隐私广告**等提供**统一评测平台**，推动科研复现与对比。 | BackdoorDM、CriteoPrivateAds |

> **总体趋势**：  
> 1. **从“发现漏洞”转向“动态防御”。** 传统的离线安全微调正在被 **模型编辑（DELMAN）**、**对抗训练（ADPO）**、**机器自学习后删（ReVeil）**等**在线、最小化改动**的方案取代。  
> 2. **大模型的语义推理能力被用于安全场景**（DeFiScope、SmartLLM），但随之也出现 **大模型本身的安全风险**（CCJA、MEXTRA）。  
> 3. **混合/集成式 AI 与自监督技术在边缘场景（IoT / IoMT）得到落地**，实现 **高精度、低误报** 的实时检测。  
> 4. **隐私保护技术向业务层渗透**：零知识证明、功能秘密共享、差分隐私等在 **广告、行为数据** 中实现 **可审计、可追溯** 的数据流。  
> 5. **可访问性与人因工程被正式纳入安全研究议程**，尤其是对**老年用户**、**残障用户**以及**低技术背景的安全建模者**的需求。

---

## 二、细分方向深度解读  

### 2.1 LLM 与大模型安全

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **CCJA: Context‑Coherent Jailbreak Attack for Aligned Large Language Models** | 将越狱视为 **嵌入空间的优化问题**，在 **masked language model** 的向量空间中进行组合优化，实现 **语义连贯** 的恶意提示。 | 通过 **组合优化** 平衡 **攻击成功率** 与 **语义一致性**，并可生成对闭源商业 LLM 有效的 **黑箱攻击** 提示。 | 在公开的商业 LLM 上比现有 **离散模板** 方法显著提升成功率，且保持高语义一致性。 |
| **DELMAN: Dynamic Defense Against Large Language Model Jailbreaking with Model Editing** | 首次提出 **模型编辑**（仅修改极少参数）实现 **即时、精细的越狱防御**，并使用 **KL‑divergence 正则** 保证在正常查询下行为不变。 | 动态编辑仅针对 **攻击触发的子网络**，避免全模型微调导致的 **性能退化**。 | 在多种已公开的 jailbreak 基准上，防御成功率高于传统 **安全微调** 与 **后处理** 方法，同时保持原模型的下游任务性能。 |
| **Adversary‑Aware DPO (ADPO)** | 将 **对抗训练** 融入 **Direct Preference Optimization (DPO)**，专为 **视觉语言模型(VLM)** 设计，提升在 **白盒攻击** 场景下的安全性。 | 两大组件：① **对抗训练的参考模型** 生成在最差扰动下仍被人类偏好认可的答案；② **对抗感知 DPO 损失** 生成 **winner‑loser** 对，考虑扰动后的偏好比较。 | 在多种 VLM（如 **BLIP‑2**）上，相比普通 DPO 在 **安全对齐指标** 与 **通用效用** 上均有显著提升。 |
| **ReVeil: Unconstrained Concealed Backdoor Attack on Deep Neural Networks using Machine Unlearning** | 提出 **无模型访问、无辅助数据** 的 **隐藏后门**：训练阶段低成功率，部署后通过 **机器学习自删除 (unlearning)** 恢复高成功率。 | 利用 **数据收集阶段的隐蔽植入**，后期仅需轻量化 **unlearning** 即可激活后门。 | 在四个公开数据集、四种触发器上，**部署前** ASR 低到不可检测，**部署后** 恢复高 ASR，成功规避三类主流后门检测。 |
| **BackdoorDM: A Comprehensive Benchmark for Backdoor Learning on Diffusion Model** | 首个 **Diffusion Model（生成模型）后门学习基准**，收录 **9 种攻击、4 种防御、3 种可视化工具**，并统一 **多模态 LLM** 的评估指标。 | 将后门类型细分为 **三类攻击 × 五类目标**，提供 **统一评测框架** 与 **可复现代码**。 | 系统实验展示现有防御在 **生成模型** 上仍然脆弱，明确了研究空白。 |
| **MEXTRA (Memory EXTRaction Attack)** | 揭示 **LLM 代理** 在 **记忆模块** 中存储的私密对话可能被 **黑盒 Prompt 攻击** 提取。 | 设计 **自动化 Prompt 生成** 流程，根据攻击者对模型的了解程度（无、有限、完全）生成高效提取指令。 | 在两种代表性 LLM 代理上验证成功率，分析 **记忆泄露的关键因素**（存储结构、检索机制），呼吁在设计时加入 **记忆安全防护**。 |
| **BaxBench: Can LLMs Generate Correct and Secure Backends?** | 构建 **后端代码生成** 基准（392 任务），同时评估 **功能正确性** 与 **安全暴露**。 | 通过 **端到端 exploit** 检测生成代码的安全缺陷，量化 **功能 / 安全双重指标**。 | 最强模型 OpenAI o1 只能达到 **62%** 正确率，且约 **50%** 正确代码可被成功攻击，凸显 LLM 自动化编程的安全风险。 |

#### 非专业读者科普  
- **越狱（jailbreak）**：让对话式 AI 产生原本被限制的危险回答。传统方法靠写“诱导”提示，新的 CCJA 则在模型内部向量上做数学优化，让提示更自然、更难被检测。  
- **模型编辑**：相当于在 AI 大脑里只改动一个“小开关”，防止越狱而不影响正常功能，类似给汽车只换掉一个关键齿轮。  
- **后门隐藏 & 解除**：攻击者把“后门”埋在模型训练的早期阶段，平时表现正常；当需要时通过特殊的“忘记”操作把后门激活，ReVeil 就是实现这种“潜伏‑激活”模式。  
- **记忆泄露**：LLM 代理会把用户对话记在内部“记事本”里，攻击者可以通过精心设计的提问把这些记事本内容“读出来”。  

### 2.2 区块链、DeFi 与智能合约安全  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **DeFiScope** | 首个 **LLM‑驱动的 DeFi 价格操纵检测** 系统，能捕捉 **标准与自定义价格模型** 下的攻击。 | 利用 LLM 抽象 **Smart Contract 源码 → 价格模型**，再从 **链上交易** 中恢复高层操作，使用 **Foundry 合成数据** 对 LLM 进行专门微调。 | 在真实链上 147 起攻击（含 81 起未被现有系统发现）中实现 **召回 80% / 精准 96% / 零误报**。 |
| **SmartLLM** | 将 **fine‑tuned LLaMA 3.1 + Retrieval‑Augmented Generation (RAG)** 用于 **智能合约审计**，实现比传统静态分析工具更高的漏洞捕获率。 | 采用 **QLoRA** 高效微调，注入 **ERC 标准** 与 **行业知识库**，并在审计过程中检索相关文档提升上下文理解。 | 对比 Mythril、Slither、GPT‑3.5/4，**召回率 100%**、**准确率 70%**，能够发现 **重入、访问控制** 等关键漏洞。 |
| **VIC: Evasive Video Game Cheating via Virtual Machine Introspection** | 提出 **虚拟机内省作弊 (VM‑Introspection Cheat)**，借助 hypervisor 直接读取/修改游戏内存，规避现有反作弊系统。 | 在 **云‑VM** 环境下实现 **作弊雷达、透视、触发器**，实现 **零检测** 并保持 **帧率** 基本不受影响。 | 在 Fortnite、BlackSquad、Team Fortress 2 等三款游戏的五个主流 anti‑cheat 系统上均未被检测，展示“**即服务**”作弊新形态。 |

#### 非专业读者科普  
- **DeFi 价格操纵**：在去中心化交易所里，如果攻击者能控制代币的计价公式，就能“搬砖”获利。DeFiScope 用大模型把合约代码转化为数学模型，再判断价格是否异常。  
- **智能合约审计**：传统工具只能检查代码的静态结构，常漏掉基于执行路径的漏洞。SmartLLM 结合 **检索增强生成**（先查库再生成审计报告），把语言模型的推理能力用于漏洞定位。  
- **VM‑Introspection Cheat**：把游戏跑在虚拟机里，作弊程序不在游戏进程内部，而是 **在 hypervisor 层** 直接观察并修改游戏状态，极难被游戏自带的防作弊检测到。

### 2.3 IoT / IoMT 安全监测与时空查询  

| 论文 | 核心贡献 | 方法亮点 | 实验/评估 |
|------|----------|----------|-----------|
| **Optimized detection of cyber‑attacks on IoT networks via hybrid deep learning models** | 将 **Self‑Organizing Maps (SOM)、Deep Belief Networks (DBN)、Autoencoders** 组合，使用 **粒子群优化 (PSO)** 调参，实现 **99.99%** 的检测准确率。 | 结构化 **层次混合**：SOM 负责无监督特征映射，DBN 捕捉深层高阶特征，Autoencoder 做异常重建，整体通过 **PSO** 寻优。 | 在 **NSL‑KDD、UNSW‑NB15、CICIoT2023** 三大基准上均超过 **99.5%** 的 MCC。 |
| **Enhanced Anomaly Detection in IoMT Networks using Ensemble AI Models on the CICIoMT2024 Dataset** | 基于 **XGBoost、LSTM、CNN‑LSTM、Autoencoder、Isolation Forest** 的 **集成模型**，专注 **多协议（MQTT、WiFi、Bluetooth）** 与 **时序特性**。 | 通过 **投票集成** 与 **时间序列模型** 捕获跨协议的攻击波形，显著降低 **误报率**。 | 在最新 **CICIoMT2024** 数据集上实验，集成模型相比单模型 **误报率下降约 30%**。 |
| **Hybrid Machine Learning Models for Intrusion Detection in IoT: Leveraging a Real‑World IoT Dataset** | 采用 **随机森林、XGBoost、KNN、AdaBoost** 组成 **投票分类器**，在 **IoT‑23** 数据集上实现 **二分类 & 多分类** 统一提升。 | 兼顾 **精度** 与 **可扩展性**，在 **资源受限** 的边缘设备上仍能保持高吞吐。 | 与文献中主流单模型对比，**总体准确率提升 2‑3%**，且 **推理时延 < 5 ms**。 |
| **Trinity: A Scalable and Forward‑Secure DSSE for Spatio‑Temporal Range Query** | 设计 **两阶段可验证的加密检索**（Trinity I 基础过滤，Trinity II 前向安全 & 存储压缩），支撑 **上百万条记录的时空范围查询**，更新成本提升 **10×**。 | 引入 **前向安全** 防止更新泄露，**过滤层** 降低查询负载，**存储压缩** 下降 **80%**。 | 实验显示在 **1M** 记录库上查询时间 **0.01 s**，更新吞吐 **10 倍**
