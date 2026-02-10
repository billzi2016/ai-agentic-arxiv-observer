# 2026-02-10 · cs.AR · Part 1/1

> 论文数：9 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑10 cs.AR 每日研究动态报告  

**主题概览**  
本日共收录 9 篇 arXiv 论文，围绕两大热点展开：  

1. **LLM（大语言模型）在硬件设计与实现中的深度融合**  
   - 从软件层面的自动化代码生成，到硬件‑软件协同的系统级共设计，再到完整的仓库级评测基准，研究呈现出“多代理‑闭环反馈‑跨层次” 的统一趋势。  
2. **新型安全与高效加速单元的体系结构创新**  
   - 包括后量子密码（PQC）在 FPGA 上的 LLM‑驱动加速、全同态加密（FHE）在 GPU 上的专用微架构、以及面向 Mixture‑of‑Experts（MoE）模型的 PIM（Processing‑in‑Memory）架构；同时，针对工业异构混合关键系统（MCS）提出了能耗‑实时数据搬运策略。  

下面按 **热点方向 → 代表性工作 → 细分贡献** 的结构展开，兼顾技术细节与科普解读，确保所有信息均直接来源于摘要。

---

## Ⅰ LLM 助力硬件设计自动化：多代理、闭环与仓库级基准

### 1. 共性趋势

| 关键特征 | 体现的论文 |
|---|---|
| **多模型/多代理协同** | ACE‑RTL（3），SiliconMind‑V1（7），KernelCraft（9） |
| **闭环反馈（仿真、工具链、编译）** | ACE‑RTL（3），CktEvo（6），KernelCraft（9） |
| **从片段到仓库级、从生成到优化** | CktEvo（6），SiliconMind‑V1（7），ACE‑RTL（3） |
| **专用 RTL‑或 Verilog‑LLM 预训练** | ACE‑RTL（3）训练 1.7 M RTL 示例；SiliconMind‑V1（7）进行本地微调；CktEvo（6）提供全仓库基准 |
| **评测基准的系统化构建** | CktEvo（6）提供仓库级演化基准；KernelCraft（9）提供 ISA‑级内核生成基准；ACE‑RTL（3）使用 CVDP 基准；SiliconMind‑V1（7）使用 VerilogEval‑v2、RTLLM‑v2、CVDP 等。|

> **科普小贴士**：传统硬件设计往往需要专家手写 Verilog/VHDL，且调试周期长。LLM 可以理解自然语言需求，自动生成代码；但生成的代码需要交给EDA（Electronic Design Automation）工具或仿真器验证正确性——这形成了“人‑机‑工具”闭环。多代理系统则让不同模型分别负责“生成”“检查”“协调”，类似软件开发中的代码审查与持续集成。

### 2. 代表性工作细分

#### 2.1 ACE‑RTL: Agentic Context Evolution for RTL  
- **核心贡献**：首次将 **专用 RTL‑LLM**（基于 1.7 M RTL 样本的预训练模型）与 **前沿通用推理 LLM** 通过 **Generator‑Reflector‑Coordinator** 三模块进行协同迭代，实现 RTL 代码的功能收敛。  
- **方法亮点**  
  - **Generator**：利用专用 RTL‑LLM 产生初稿；  
  - **Reflector**：通过仿真反馈评估功能错误并生成修复建议；  
  - **Coordinator**：调度多条调试轨迹并行探索，显著缩短“首次成功”的壁钟时间。  
- **实验与结果**：在 **CVDP**（Circuit‑Verification‑Design‑Problems）基准上，ACE‑RTL 的通过率提升 **41.02 %**，相较 14 种竞争方案显著领先。  
- **意义**：展示了“专用语言模型 + 通用推理模型”的互补优势，为后续硬件‑AI 共创提供可复制的框架。

#### 2.2 SiliconMind‑V1: Multi‑Agent Distillation & Debug‑Reasoning  
- **核心贡献**：构建 **多代理蒸馏** 流程，加入 **测试平台驱动的验证**，实现本地微调的 LLM（SiliconMind‑V1）在功能正确性上的显著提升。  
- **方法亮点**  
  - **Reasoning‑Oriented Data Generation**：利用多个代理自动生成带有潜在错误的训练样本，提升模型对错误模式的感知。  
  - **Testbench‑Driven Verification Loop**：在训练/推理阶段自动跑 Verilog testbench，实时反馈并指导模型调优。  
- **实验与结果**：在 **VerilogEval‑v2、RTLLM‑v2、CVDP** 三套基准上，功能正确率超过最先进的 **QiMeng‑CodeV‑R1**，且训练资源消耗更低。  
- **意义**：证明 **“本地微调 + 测试驱动”** 方案可在不依赖昂贵商业模型的前提下实现高可靠性硬件生成。

#### 2.3 CktEvo: Repository‑Level RTL Evolution Benchmark  
- **核心贡献**：提供 **完整 IP 核库（真实 Verilog 项目）** 的演化任务，定义 **“在保持功能前提下提升 PPA（功耗‑性能‑面积）”** 为评估标准。  
- **方法亮点**  
  - **闭环框架**：LLM 生成的编辑直接进入 EDA 工具链（综合、时序分析），返回 PPA 反馈给模型，实现全自动迭代。  
  - **跨文件依赖建模**：不同 Verilog 文件间的资源共享与时序关系被完整保留，突破了仅针对独立代码片段的局限。  
- **实验与结果**：在参考实现中，系统在 **无需人工干预** 的情况下实现了可观的 PPA 改进。  
- **意义**：为学术界提供了 **可重复、可执行** 的仓库级基准，推动 LLM‑辅助硬件优化从“概念验证”向“工程落地”迈进。

#### 2.4 KernelCraft: Emerging‑ISA Kernel Generation Benchmark  
- **核心贡献**：首次系统化评估 **LLM 代理** 在 **新指令集架构（ISA）** 上的 **close‑to‑metal** 内核生成与优化能力。  
- **方法亮点**  
  - **函数调用 + 反馈驱动**：代理在每一次迭代中调用编译器/仿真器获得 **编译成功、性能指标、正确性** 三类反馈。  
  - **多配置实验**：针对 3 种新加速器、20+ ML 任务、每任务 5 种配置，考察 **任务复杂度** 对生成难度的影响。  
- **实验与结果**：四种领先推理模型中，上层代理在 **数次迭代** 后即可生成 **功能正确** 的内核，且性能常超或匹配 **模板编译器基线**。  
- **意义**：验证了 **“LLM + 自动化反馈”** 的方案可以大幅降低新硬件平台的内核开发成本，为快速原型和生态建设提供技术支撑。

#### 2.5 Accelerating Post‑Quantum Cryptography via LLM‑Driven HW‑SW Co‑Design  
- **核心贡献**：将 LLM 融入 **硬件‑软件协同设计** 流程，针对 **FALCON**（后量子数字签名）实现 **FPGA 加速器** 的自动化生成。  
- **方法亮点**  
  - LLM **分析算法**，定位 **计算瓶颈**（如 NTT、采样等）并生成 **候选硬件描述（HDL）**；  
  - 与传统 **高层次综合（HLS）** 方法对比，展示 **2.6 倍** 的核执行加速以及 **更短的关键路径**。  
- **实验与结果**：在人机协同下的加速器在 **资源占用与功耗** 上出现可接受的折衷，验证了 LLM 能显著压缩 **设计迭代周期**。  
- **意义**：把 LLM 的 **代码生成能力** 从高层抽象（Verilog）拓展到 **硬件实现层面**，标志着硬件‑AI 共设计的实用化起点。

> **小结**：本方向形成了从 **模型预训练 → 多代理协同 → 闭环反馈 → 体系结构共设计** 的完整技术链，未来可能出现 **LLM‑驱动的全自动芯片流水线**（从算法描述到 silicon‑ready RTL），同时也推动了 **开源、可复现的基准**（CktEvo、KernelCraft）在学术与工业界的标准化使用。

---

## Ⅱ 专用加速单元与高效体系结构创新

### 1. 后量子密码（PQC）与全同态加密（FHE）的硬件加速

| 论文 | 目标场景 | 关键技术 | 主要收益 |
|---|---|---|---|
| **Accelerating Post‑Quantum Cryptography via LLM‑Driven HW‑SW Co‑Design** | FPGA 上实现 FALCON 签名 | LLM 生成硬件描述、定位计算热点、自动化 HLS 替代 | **2.6×** 核执行加速，关键路径缩短，设计周期大幅压缩 |
| **FHECore: Rethinking GPU Microarchitecture for Fully Homomorphic Encryption** | GPU 上运行 CKKS、BFV 等 FHE 方案 | 在 SM 中加入 **宽位模乘‑累加** 单元；统一实现 NTT 与 Base‑Conversion | 动态指令数降低 **2.41×（CKKS）/1.96×（端到端）**；整体性能提升 **1.57×/2.12×**，启动加速 **50 %**，面积额外 **2.4 %** |

- **技术解读**  
  - **PQC** 需要大整数运算和 NTT（数论变换），对硬件资源和功耗要求极高。LLM 在这里起到 **算法‑硬件映射专家** 的角色，自动化寻找“热点‑硬件对应”。  
  - **FHE** 侧重 **宽整数模运算**，传统 GPU 为了机器学习优化了 **低精度 Tensor Core**，导致算子映射不匹配。FHECore 通过在 GPU SM 中嵌入 **宽位模‑MAC** 单元，实现了对 **NTT、Base‑Conversion** 的原生加速，极大削减指令数与执行时间。

### 2. Mixture‑of‑Experts（MoE）在 Process‑in‑Memory（PIM）上的面积‑能效优化

- **论文**：Area‑Efficient In‑Memory Computing for Mixture‑of‑Experts via Multiplexing and Caching  
- **核心思路**：  
  1. **Crossbar‑level Multiplexing**：利用 MoE 的稀疏激活特性，让 **多个 crossbar 共享同一套外设电路**（DAC/ADC、控制逻辑），显著降低芯片外围面积。  
  2. **专家分组 + 组调度**：对激活的专家进行分组，平衡负载，避免因共享外设产生的冲突。  
  3. **Gate‑Output Cache（GO‑cache）**：在生成阶段缓存路由器（router）所需的 **隐藏状态**，省去对全部隐藏层的重复读取。  
- **实验数据**：  
  - MoE 部分的 **面积效率提升 2.2×**（相较于最先进的 PIM 架构）；  
  - 生成 8 tokens 时，**性能提升 4.2×，能耗降低 10.1×**；  
  - 综合性能密度 **15.6 GOPS / W / mm²**。  
- **科普说明**：MoE 通过激活 **少数专家**（模型子网络）来提升模型能力，类似于让不同“专家团队”轮流工作。PIM 把这些专家直接放在内存阵列里，省去数据搬运的功耗。本文的 **“共用外设”** 与 **“缓存路由结果”** 两手策略，让这套系统在 **芯片面积** 与 **功耗** 上都更友好。

### 3. 异构混合关键系统（MCS）数据搬运的能效与实时性

- **论文**：Development of an Energy‑Efficient and Real‑Time Data Movement Strategy for Next‑Generation Heterogeneous Mixed‑Criticality Systems  
- **挑战描述**：  
  - **ACES**（Autonomy, Connectivity, Electrification, Shared mobility）需求导致 **算力** 与 **通信** 双双提升；  
  - **摩尔定律** 与 **Dennard scaling** 放缓，迫使系统通过 **加速器异构化** 来提升性能。  
  - 同时，**实时关键任务** 与 **低优先级通用任务** 必须共享 **片上/片下互联**，必须保证 **最小争用、强可预测性**。  
- **研究重点**：提出 **内存系统‑计算单元‑加速器联合协同设计** 的方法框架，强调在 **带宽、容量、能耗** 三方面的平衡。摘要未给出具体实现细节或实验数据，但指出 **“在广泛工业应用上实现高能效、实时数据搬运”** 为目标。  
- **潜在影响**：该方向为 **自动驾驶、工业机器人** 等对 **安全性与实时性** 同时有严格要求的场景提供了 **系统级** 的解决思路；未来可能结合 **LLM‑驱动的资源调度**（参见第Ⅰ部分）形成端到端的自动化设计闭环。

---

## Ⅲ 跨方向新趋势与未来展望

| 趋势 | 关联论文 | 可能的技术突破 |
|---|---|---|
| **多代理／Agentic 系统统一生成、验证、调优** | ACE‑RTL（3），SiliconMind‑V1（7），KernelCraft（9） | 将 **LLM** 的“生成子系统” 与 “验证/反馈子系统” 持续交互，类似 DevOps 流程，可实现 **秒级硬件原型**。 |
| **闭环硬件‑软件协同的自动化设计** | Accelerating PQC (1)，CktEvo (6) | 通过 **LLM 分析算法** → **自动化硬件描述** → **EDA 反馈** → **迭代优化**，实现 **从算法到硅的端到端自动化**。 |
| **专用功能单元后移至通用加速器** | FHECore (5) | 在 **GPU/FPGA** 中加入 **宽位模‑MAC**、**NT
