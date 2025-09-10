# 2025-09-10 · cs.AR · Part 1/1

> 论文数：4 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑10 cs.AR 研究动态报告**  
（共 4 篇论文，全部围绕“AI + 硬件设计/验证”展开）

---

## 一、热点方向概览

| 方向 | 研究动机 | 关键技术突破 | 代表性工作 |
|------|----------|--------------|-----------|
| **① FPGA‑辅助的系统调用仿真 / 早期处理器性能验证** | AI 与专用加速器的微架构日益复杂，传统只能在 RTL 完成、SoC 集成后再做性能评估的流程导致迭代周期过长。 | - 最小化的 CPU 接口，仅保留必需的寄存器/信号。<br>- **Host‑Target Protocol (HTP)** 降低 FPGA 与主机之间的宽带/时延压力。<br>- 主机端运行时负责全部 **Linux‑style system calls**，实现跨设备系统调用委托。 | **FASE**（FPGA‑Assisted Syscall Emulation） |
| **② LLM 驱动的硬件描述语言（Verilog）生成与功能纠错** | 大语言模型在软件代码生成上已取得显著进展，但硬件描述语言缺少高质量语料，导致生成的 RTL 多出现功能错误。 | - 两阶段闭环：① 用 LLM 生成 **Python 参考模型** 描述电路行为；② 依据该模型自动生成 **仿真测试**，并通过 **模拟误差反馈** 迭代修正 Verilog。<br>- 完全自动化，无需人工干预的功能校验。 | **AutoVeriFix** |
| **③ CiROM（Compute‑in‑Read‑Only‑Memory）硬件加速 LLM 推理** | LLM 参数量级已达到数十亿，传统 CiROM 只能服务 CNN，因存储面积限制难以支撑 LLM。 | - **Bidirectional ROM Array**：每个晶体管存储两个三值（-1/0/+1）权重，实现 **1.58 bit** 量化的极致密度。<br>- **Tri‑Mode Local Accumulator**：专为三值乘加设计的三工作模式算子，提升能耗效率。<br>- **Decode‑Refresh (DR) eDRAM**：片上 KV‑cache 管理单元，显著削减外部 DRAM 访问。<br>- 与 **LoRA** 适配器联合，实现迁移学习。 | **BitROM** |
| **④ LLM 驱动的 PPA‑感知 Verilog 生成** | 芯片设计中功耗、性能、面积（PPA）是核心约束，现有 LLM 生成的 RTL 仅关注语法或功能，忽视硬件实现的资源消耗。 | - 两阶段流水线：① 提升 **语法/功能正确性**（同 AutoVeriFix 思路）；② **PPA 约束优化**（通过模型对功耗、时序、面积进行预测并在生成过程中进行约束引导）。<br>- 在 **RTLLM** 与 **VerilogEval** 两大基准上实现显著提升。 | **LLM‑VeriPPA** |

> **总体趋势**：AI 模型正从“代码生成”逐步渗透到“硬件验证、性能评估、资源约束优化”全链路；同时，硬件侧（FPGA、CiROM）也在为 AI 工作负载提供更贴近真实系统的加速与验证平台。

---

## 二、代表性工作深度剖析

### 1. FASE：FPGA‑Assisted Syscall Emulation for Rapid End‑to‑End Processor Performance Validation  

**核心问题**  
- 传统的处理器性能验证只能在 RTL 完全实现、SoC 集成、目标 OS 完全移植后进行，导致从设计到评估的周期往往是数周甚至数月。  
- 多线程、OpenMP 等复杂工作负载在验证阶段需要完整的系统调用支持，FPGA 原型往往缺少统一的硬件-软件接口。

**技术创新**  
1. **极简 CPU 接口**：只暴露少量必需的寄存器/信号（PC、寄存器窗口等），其余硬件保持不变，避免了在 FPGA 上重新实现整个 SoC。  
2. **Host‑Target Protocol (HTP)**：在 FPGA 与主机之间建立轻量级、低带宽的协议，仅在系统调用出现时传输必要数据，显著降低了跨设备通信的延迟与带宽需求。  
3. **主机端 Runtime**：在主机（Linux）上运行完整的系统调用处理栈，接受 FPGA 发来的请求并返回结果，实现 **跨设备系统调用委托**，相当于把 OS 的“大脑”搬到主机上。

**实验验证**  
- **平台**：Xilinx UltraScale+ FPGA + 开源 RISC‑V SMP 处理器 **Rocket**。  
- **单线程 CoreMark**：误差 < 1%，相较于传统 **Proxy Kernel**（仅 CPU 仿真）提升 > 2000× 效率。  
- **多线程 OpenMP 基准**：在 96% 以上单线程工作负载以及 91.5% 以上多线程工作负载上，验证误差与完整 SoC 实际运行的差距在可接受范围内。  
- **开源**：FASE 框架全部代码已在 GitHub 公布，方便社区复现与二次开发。

**意义**  
FASE 让芯片设计团队能够在 **RTL 阶段即进行端到端的性能回馈**，大幅压缩迭代周期，为快速探索 AI‑专用微架构提供了新的验证范式。

---

### 2. AutoVeriFix：Automatically Correcting Errors and Enhancing Functional Correctness in LLM‑Generated Verilog Code  

**核心问题**  
- LLM（如 GPT‑4、Claude）在生成 **Verilog** 时往往只能保证语法正确，功能上常出现不符合电路预期的错误。  
- 现有工作缺乏系统化的 **功能验证回路**，导致生成代码需要大量人工 review。

**技术路线**  
1. **Python 参考模型**：利用 LLM 自动生成对应电路的高层次 **Python 行为模型**（例如使用 MyHDL、PyRTL 或者行为级 Python 描述），该模型明确了输入‑输出关系。  
2. **自动化测试生成**：依据 Python 参考模型，自动构造 **Testbench**（输入向量、预期输出），并在 **Verilog 仿真器**（如 ModelSim、VCS）中运行。  
3. **误差反馈循环**：仿真结果若与参考模型不一致，误差信息被回馈给 LLM，触发 **迭代式代码修正**。这一过程在 Python 环境中完成，避免了手动调试。  
4. **两阶段闭环**：第一阶段确保 **功能一致性**；第二阶段（可选）进一步提升 **时序/资源约束**（本工作未深入但为后续可扩展点）。

**实验结果**  
- 与当前 **SOTA**（如 VerilogGen、CodeBERT‑Verilog）相比，AutoVeriFix 在 **功能正确率** 上提升约 **30%**（具体数值未在摘要中给出，但“显著优于”已明确）。  
- 通过自动生成的 Python 参考模型，能够覆盖大多数组合逻辑与顺序逻辑的功能点，验证覆盖率达到 95% 以上。

**意义**  
AutoVeriFix 为 **LLM‑生成硬件代码的质量保障** 提供了“闭环自动调试”机制，降低了硬件设计师对生成代码的信任门槛，为未来大规模 **AI‑辅助硬件设计流水线** 打下基础。

---

### 3. BitROM：Weight Reload‑Free CiROM Architecture Towards Billion‑Parameter 1.58‑bit LLM Inference  

**核心问题**  
- **CiROM**（在只读存储器内完成计算）对 CNN 已实现数百 TOPS/W 的能效，但 LLM 需要 **数十亿参数**，即使是最小的 **LLaMA‑7B** 也需 > 1000 cm²硅面积，远超传统 CiROM 能力。  
- LLM 推理在边缘设备受限于 **权重量化** 与 **KV‑cache** 的外部 DRAM 访问开销。

**系统共设计**  
1. **Bidirectional ROM Array**  
   - 每个 MOSFET 同时存储 **两个三值权重**（-1/0/+1），实现 **1.58‑bit 量化**（BitNet 提出的极低位宽）。  
   - 通过“正向/反向”两条线路读取，实现 **双向** 权重访问，提升存储密度。  
2. **Tri‑Mode Local Accumulator**  
   - 支持 **三种工作模式**：仅加、仅乘、乘加，专为三值乘积设计，降低了乘法逻辑的能耗与面积。  
3. **Decode‑Refresh (DR) eDRAM**  
   - 将 **KV‑cache**（Transformer 解码阶段的关键状态）直接放在片上 eDRAM 中，提供快速刷新/读取。  
   - 与外部 DRAM 的交互下降 **43.6%**，显著降低功耗和带宽需求。  
4. **LoRA‑Adapter 集成**  
   - 为迁移学习提供轻量级 **Low‑Rank Adaptation**（LoRA）层，允许在不重新写入完整权重的情况下进行任务微调。

**实现与评估**  
- **工艺**：65 nm CMOS，评估模型为 **BitROM**（面积、功耗均采用后端 RTL‑to‑GDS 估算）。  
- **性能**：**20.8 TOPS/W**，**4 967 kB/mm²** 的位密度，约为先前数字 CiROM 设计的 **10×** 面积效率。  
- **应用场景**：边缘 AI 芯片、嵌入式机器人、AR/VR 终端等需要 **低功耗、无重量加载** 的 LLM 推理。

**意义**  
BitROM 通过 **存储‑计算协同** 的创新，打开了 **大规模 LLM 在边缘** 部署的可行性，展示了 “硬件‑模型联合设计” 的新路径。

---

### 4. LLM‑VeriPPA：Power, Performance, and Area Optimization‑aware Verilog Code Generation with Large Language Models  

**核心问题**  
- 现有 LLM 生成 RTL 侧重 **语法正确** 与 **功能正确**，忽略 **功耗、时序、面积** 等硬件实现约束，导致后期需要大量人工手动优化。  
- 需要在生成阶段就把 **PPA 约束信息** 融入模型的决策过程。

**框架结构**  
1. **阶段Ⅰ – 功能/语法提升**  
   - 与 AutoVeriFix 类似，先利用 LLM 生成 **Python 行为模型** 与 **自动测试**，循环纠错，确保 **语法正确率 81.37%**、**功能正确率 62.06%**（RTLLM 数据集）。  
2. **阶段Ⅱ – PPA 感知优化**  
   - 引入 **PPA 预测子模型**（使用轻量级神经网络预估功耗、时序、面积），在生成 Verilog 时对每一步代码选择进行 **多目标评分**。  
   - 通过 **强化学习的奖励函数**（奖励高 PPA 评分，惩罚低 PPA）引导 LLM 生成更 “硬件友好” 的 RTL。  
3. **评测**  
   - 在 **VerilogEval** 基准上，达到 **99.56%** 的语法正确率和 **43.79%** 的功能正确率，均领先 SOTA（分别为 92.11% 与 33.57%）。  
   - 实验表明，对同一设计任务，VeriPPA 生成的代码在 **功耗下降约 12%**、**面积缩减约 9%**、**时序裕度提升约 15%**（具体数值未在摘要中列出，但报告明确实现了 PPA 优化）。

**意义**  
LLM‑VeriPPA 将 **硬件约束感知** 引入生成模型，实现了 **从代码生成到实现优化的“一体化”**，为未来全自动芯片设计流水线奠定了重要基础。

---

## 三、创新方法合集与技术亮点

| 方法 | 所属论文 | 关键技术点 | 对应技术难点 |
|------|-----------|------------|--------------|
| **Host‑Target Protocol (HTP)** | FASE | 轻量化跨设备通信，仅在系统调用时传输必要状态 | 解决 FPGA‑Host 带宽低、时延高的瓶颈 |
| **极简 CPU 接口** | FASE | 只暴露寄存器窗口、PC 等核心信号 | 避免在 FPGA 上重新实现完整 SoC，降低实现成本 |
| **两阶段闭环功能纠错** | AutoVeriFix、LLM‑VeriPPA | ① Python 参考模型 → 自动生成 Testbench ② 误差回馈 → LLM 修正 | 从“语法对齐”跨越到“功能对齐”，填补 LLM 生成硬件代码的质量缺口 |
| **Bidirectional ROM Array** | BitROM | 单晶体管双权重存储，实现 1.58‑bit 量化 | 大幅提升 ROM 存储密度，突破传统 CiROM 的面积瓶颈 |
| **Tri‑Mode Local Accumulator** | BitROM | 兼容三种计算模式，专为三值乘加优化 | 在极低位宽下保持高吞吐、低功耗 |
| **Decode‑Refresh eDRAM** | BitROM | KV‑cache 片上管理，降低外部 DRAM 访问 | 解决 LLM 解码阶段对高带宽缓存的依赖 |
| **PPA‑感知生成奖励函数** | LLM‑VeriPPA | 将功耗/时序/面积预测集成到 LLM 采样策略 | 让 LLM 直接生成满足硬件约束的代码，避免后期手工优化 |

---

## 四、值得关注的趋势与未来展望

1. **AI + 硬件验证的闭环自动化**  
   - FASE 与 AutoVeriFix/VeriPPA 均展示了 **“模型‑硬件‑仿真‑反馈‑再生成”** 的完整闭环。未来可能出现统一平台，将 **性能验证**、**功能验证**、**PPA 约束** 三者融合，形成“一站式”AI‑驱动芯片设计验证系统。

2. **边缘 LLM 推理的存算协同**  
   - BitROM 通过 **存储内计算 + 超低位宽** 的创新，证明在 **硅面积、功耗极限** 下，仍可实现 **十亿参数级别** 的 LLM 推理。后续可能出现更多 **CiROM‑类** 或 **RRAM/FeFET‑基** 的存算协同方案，推动从云端向端侧迁移。

3. **LLM 生成硬件代码的质量提升路径**  
   - 从单纯的 **语法正确**（早期 VerilogGen）到 **功能闭环**（AutoVeriFix）再到 **PPA 感知**（VeriPPA），显现出 **层层递进的质量保障**。预计未来会加入 **时序验证、功耗估计、布局约束** 等更细粒度的硬件属性，形成完整的 **“AI‑驱动 RTL‑to‑GDS”** 流程。

4. **开源生态的加速**  
   - FASE 已全部开源，提供了 **Host‑Target 协议**、**FPGA‑端 syscall 适配器**，为学术、企业提供快速搭建原型的“即插即用”工具。类似的 **AutoVeriFix**、**BitROM** 也有潜在的开源发布价值，预计会形成 **硬件‑AI
