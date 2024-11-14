# 2024-11-12 · cs.DC · Part 1/1

> 论文数：3 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑11‑12 cs.DC（分布式系统）每日研究动态报告  

## 1. 当日热点概览  

| 主题 | 关键技术/概念 | 代表性工作 |
|------|--------------|-----------|
| **输入感知的资源自动配置** | Serverless Function‑as‑a‑Service、Multi‑output Random Forest Regression、离线 profiling | *MemFigLess*（Input‑Based Ensemble‑Learning Method for Dynamic Memory Configuration of Serverless Computing Functions） |
| **碳感知实时工作负载管理** | Renewable‑driven CPU cores、Green Cores、Criticality‑aware VM eviction、VM Packing Algorithm、OpenStack‑gc | *A Framework for Carbon‑aware Real‑Time Workload Management in Clouds using Renewables‑driven Cores* |
| **去中心化个性化联邦学习** | Decentralized Federated Learning (DFL)、Personalized FL、Model pruning、LEO Satellite constellation | *ALANINE: A Novel Decentralized Personalized Federated Learning For Heterogeneous LEO Satellite Constellation* |

> **科普提示**：以上三篇论文均聚焦于 **“更聪明、更自适应的资源调度”**，但分别在 **函数层级、虚拟机层级、卫星星座层级** 进行探索，体现了分布式系统研究正从单点调度向跨层次、跨域感知的方向快速演进。

---

## 2. 代表性工作深入解析  

### 2.1 MemFigLess —— 输入感知的 Serverless 内存配置  

**核心问题**  
- 在 Function‑as‑a‑Service（FaaS）平台（如 AWS Lambda）中，开发者必须手动指定函数的 memory 大小。  
- memory 大小直接决定 CPU、网络等资源的配额，配置过大浪费成本，配置过小导致执行失败或性能下降。  
- 先前的研究多基于 **历史执行时间** 进行预测，忽视了 **函数输入特征**（大小、类型、数量）对资源需求的显著影响。

**主要创新**  
1. **输入感知建模**：把函数的 **输入特征** 作为显式变量，构造 **多输出 Random Forest Regression** 模型，分别预测所需 memory、CPU、网络等资源。  
2. **离线 Profiling 阶段**：在函数部署前对不同输入进行系统级 profiling，收集 **CPU cycles、I/O latency、Garbled memory usage** 等度量，以供模型训练。  
3. **Ensemble‑Learning 机制**：使用 **Random Forest** 能够天然处理特征的非线性关系和噪声，且在多输出场景下保持一致的预测结构。  

**实验与效果**  
- 在 **AWS Lambda** 环境下与当前最先进的基准（如 AWS 提供的 “Provisioned Concurrency” 配置、基于执行时间的预测算法）进行对比。  
- **资源利用**：最高可削减 **82 %** 的 memory 配置（即同样功能在更小的内存下成功运行）。  
- **成本节约**：运行时成本最高下降 **87 %**，在高并发、输入变化剧烈的工作负载下尤为显著。  

**对行业的潜在影响**  
- 开发者无需再“猜测”内存大小，极大提升 **开发效率** 与 **成本透明度**。  
- 云平台可在不影响 SLA（服务水平协议）的前提下，实现 **更细粒度的资源计费**，推动 **资源即服务（Resource‑as‑a‑Service）** 的新业务模型。

---

### 2.2 碳感知实时工作负载管理框架 —— Renewable‑driven Cores  

**核心问题**  
- 云数据中心为降低碳排放，常采用 **工作负载时间弹性**（在绿色能源丰富时执行）来调度。  
- **实时（real‑time）工作负载**（如流媒体处理、工业控制）对延迟极度敏感，不能随意延迟或迁移。  
- 现有方案缺少对 **硬件层面绿色能源利用** 的细粒度控制，导致调度冲突和频繁的 VM 驱逐（eviction）。

**主要创新**  
1. **Renewables‑driven Cores**：在服务器内部通过 **CPU‑core 动态切换**（real‑time power profile ↔ low‑power profile），使得核心的功耗状态直接映射到当前 **可再生能源供应量**。  
2. **VM Execution Model**：确保每个正在运行的 VM 只能绑定到 **实时电源配置的 core**；当绿色能源不足时，触发 **criticality‑aware VM eviction**（依据工作负载重要性进行优先级驱逐）。  
3. **VM Packing Algorithm 与 Green Cores 概念**：将每个 core 的绿色能源属性抽象为 **Green Cores**，在数据中心层面进行 **打包优化**，实现 **能源利用率最大化** 与 **驱逐次数最小化** 的双目标。  
4. **开放实现**：原型系统 **openstack‑gc**（基于 OpenStack）已开源，地址 https://github.com/tharindu-b-hewage/openstack-gc。  

**实验与效果**  
- **真实工作负载**：RTEval（实时评估程序）在 **14 天 Azure VM arrival trace** 中进行测试。  
- **延迟波动**：相较于仅使用时间弹性调度的基线，**实时延迟的变异系数（Coefficient of Variation）** 降低 **6.52 %**，表明延迟更加稳定。  
- **驱逐事件**：与最先进的 packing 算法相比，驱逐次数降低 **79.64 %**，显著提升了实时任务的可用性。  
- **能源收获**：绿色能源利用提升 **34.83 %**，实现了 **碳排放削减 + 业务可用性提升** 的协同效应。  

**对行业的潜在影响**  
- 为 **绿色云计算** 提供了 **硬件‑软件协同** 的可行路径，特别适用于 **低延迟服务**（如金融交易、自动驾驶仿真）。  
- 开源实现让其他云平台能够快速复现与扩展，促进 **碳感知调度** 在产业生态的落地。  

---

### 2.3 ALANINE —— 去中心化个性化联邦学习在 LEO 卫星星座中的应用  

**核心问题**  
- LEO（低轨）卫星星座在通信、导航、遥感等场景中日益重要，但 **卫星之间的链路带宽有限**，且 **采集到的图像分辨率、光谱特性高度异构**。  
- 传统的 **集中式** 联邦学习（FL）需要把本地模型参数上传至中心服务器，导致 **通信开销大、时延高**，且难以兼顾 **每颗卫星的独特数据分布**。  

**主要创新**  
1. **Decentralized FL (DFL) + Super‑Resolution (SR)**：在星座内部通过 **点对点模型交换** 实现分布式学习，并在每颗卫星上先执行 **图像超级分辨率**（SR）提升输入质量，降低下游任务噪声。  
2. **Personalized FL (PFL)**：为每颗卫星训练 **专属的模型细化层**（personalization head），能够捕捉本地特征（如不同视角、光照条件），提高 **模型适应性**。  
3. **Advanced Model Pruning**：在模型上传/下载前进行 **结构化剪枝**，显著降低模型大小与传输带宽需求，适配星际链路的 **低速/高延迟** 特性。  
4. **全链路仿真**：在模拟 LEO 星座环境中对 **图像 SR 与 PFL** 两个子任务进行端到端评估。  

**实验与效果**  
- 与 **传统集中式 FL**（所有卫星模型统一聚合）相比，ALANINE 在 **图像处理准确率** 上有显著提升（论文摘要中未给出具体数字，但表述为“superior performance”）。  
- 在 **数据采集效率**、**处理准确性**、**模型对本地条件的适应性** 三个维度均表现出 **显著改进**，验证了去中心化与个性化的协同优势。  

**对行业的潜在影响**  
- 为 **在轨机器学习**（on‑orbit ML）提供了 **低通信开销、强适应性** 的解决方案，适配未来的大规模卫星星座（如 SpaceX Starlink、OneWeb）。  
- 通过 **模型剪枝** 与 **本地 SR**，降低了对高带宽地面站的依赖，推动 **边缘 AI** 向更高的自治水平迈进。  

---

## 3. 方向横向对比与共性提炼  

| 维度 | MemFigLess | Carbon‑aware Real‑Time Framework | ALANINE |
|------|------------|----------------------------------|--------|
| **目标层级** | Serverless **函数** 级别 | 云 **虚拟机 / 核心** 级别 | **卫星** 级别（节点） |
| **感知对象** | 输入数据特征（大小、类型） | 可再生能源供应 (green energy) 与工作负载关键性 | 各卫星的图像质量、分辨率异构性 |
| **核心技术** | Multi‑output Random Forest Regression | Renewable‑driven cores, VM Execution Model, Green Cores, criticality‑aware eviction | Decentralized FL + Personalized FL + Model pruning + SR |
| **调度/配置策略** | 离线 profiling → 预测 → 动态 memory 分配 | 实时 core 切换 + VM 打包 + 关键性驱逐 | 点对点模型同步 + 本地 fine‑tune |
| **实现平台** | AWS Lambda | OpenStack (openstack‑gc) | LEO satellite simulation (no public repo mentioned) |
| **实验对象** | AWS Lambda functions (real workloads) | RTEval + 14‑day Azure VM trace | Heterogeneous satellite imagery datasets |
| **主要收益** | 资源削减 82 % / 成本降低 87 % | 延迟波动下降 6.5 % / 驱逐下降 80 % / 绿能提升 35 % | 精度提升、采集效率/适应性提升（相对集中式） |

**共性**  
1. **“感知‑驱动的自适应调度”**：三篇工作均通过感知外部/内部状态（函数输入、绿色能源、卫星数据异构）构建预测或决策模型，实现 **资源/成本/性能的自动最优配置**。  
2. **离线/在线混合流程**：MemFigLess 与碳感知框架都在 **离线阶段进行模型/策略训练**，随后在运行时快速查询；ALANINE 则在 **运行时持续进行去中心化模型交换**，体现了 **分布式学习的在线更新** 能力。  
3. **开源或可复现性**：两篇云计算工作提供了 **开源实现**（GitHub），推动社区快速验证与扩展；ALANINE 虽未提供代码链接，但在学术界的 **仿真平台** 已具备复现价值。  

**差异化亮点**  
- **感知维度**：MemFigLess 关注 **应用层输入特征**；Carbon‑aware 框架聚焦 **底层硬件能源供给**；ALANINE 则聚焦 **跨节点数据异构** 与 **模型个性化**。  
- **调度对象**：从 **单函数实例**（MemFigLess）到 **成千上万的 VM**（Carbon‑aware）再到 **星座级节点**（ALANINE），展示了 **从微观到宏观再到空间分布** 的调度层次递进。  
- **技术栈**：机器学习模型（Random Forest） vs 规则/优化模型（VM Packing + Criticality） vs 去中心化学习框架（DFL+PFL），体现了 **ML‑enhanced、Optimization‑driven、Federated‑learning‑centric** 的多元技术路线。

---

## 4. 新颖方法盘点  

| 方法 | 关键创新点 | 适用场景 | 可能的延伸方向 |
|------|------------|----------|---------------|
| **Multi‑output Random Forest Regression (MemFigLess)** | 同时预测 memory、CPU、网络需求；可解释的树模型易于部署 | Serverless FaaS、按需函数 | 迁移至 **多模态输入**（图像、音频）或 **边缘设备函数** |
| **Renewables‑driven Core Switching** | 将 CPU 核心的功耗profile 与实时绿色能源匹配 | 实时云服务、低延迟边缘计算 | 与 **可变电价**、**需求响应** 进一步耦合，发展 **碳交易驱动的调度** |
| **Criticality‑aware VM Eviction** | 基于工作负载关键性动态驱逐，最小化 SLA 违规 | 多租户云平台、混合关键实时/批处理 | 引入 **机器学习预测关键性**，实现更细粒度的优先级排序 |
| **Green Cores (属性化硬件)** | 把绿色能源可用性抽象为硬件属性，参与调度算法 | 大规模数据中心、可再生能源驱动的微数据中心 | 扩展至 **GPU/TPU**、**存储设备** 形成全栈绿色调度 |
| **Decentralized FL + Super‑Resolution** | 在星座内部先进行图像 SR，提升后续模型训练质量 | LEO/LEO‑MEO 星座的遥感、通信 | 结合 **跨星座协同学习**、**时空迁移学习** |
| **Personalized FL (PFL) + Model Pruning** | 为每个节点保留专属细化层，且通过结构化剪枝降低传输负担 | 异构边缘设备、卫星、IoT | 与 **差分隐私**、**安全聚合** 结合，提升隐私安全性 |

---

## 5. 值得关注的趋势与未来研究方向  

1. **细粒度、上下文感知的资源调度**  
   - 从函数输入到硬件能源属性，系统正在收敛到 “**感知 → 预测 → 动态配置**” 的闭环。  
   - 未来可能出现 **跨层次感
