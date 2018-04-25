# 2018-04-18 · cs.SY · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2018‑04‑18 cs.SY（系统与控制）每日研究动态报告  

**文献总量：7 篇**（第 1/1 部分）  

---

### 一、热点研究方向概览  

| 方向 | 主要研究议题 | 代表论文 |
|------|--------------|----------|
| **时延与自适应控制** | 如何在存在时变通信时延、参数不确定性的系统中实现参数收敛与稳定性，尤其在传统 **persistency‑of‑excitation (PE)** 条件难以满足时。 | 【1】Composite Adaptive Control for Bilateral Teleoperation Systems without Persistency of Excitation；【4】Analytic Solution of a Delay Differential Equation … |
| **新能源系统建模** | 建立可直接在 **MATLAB‑Simulink** 中仿真的风力发电系统（WECS）各部件模型，兼顾 **RMS**（均方根）模型与概率风场描述。 | 【2】Considerations Regarding the Modelling of Wind Energy Conversion Systems；【3】Mathematical Models of Specific Elements … |
| **联网/自动驾驶车辆的验证与决策** | 采用仿真、对抗测试、信息筛选等手段，提高 **C‑AV（Connected & Autonomous Vehicles）** 的可靠性与交通效率。 | 【5】Simulation‑based Adversarial Test Generation for Autonomous Vehicles …；【6】On the design of a decision engine for connected vehicles … |
| **闭环医学控制的安全性** | 使用 **模型不变（model‑invariant）** 安全验证并加入 **模型伪证（falsification）**，在保证安全的前提下降低保守性。 | 【7】Reducing Conservatism in Model‑Invariant Safety‑Preserving Control of Propofol Anesthesia Using Falsification |

以上四大主题在本日提交的论文中交叉出现，反映了 **“在不确定、时延或大规模信息环境中实现可靠控制”** 的系统研究趋势。

---

### 二、代表性工作详述（按主题分组）

#### 1. 时延与自适应控制  
| 论文 | 核心贡献 | 关键技术 | 实验/验证 |
|------|----------|----------|-----------|
| **【1】Composite Adaptive Control for Bilateral Teleoperation Systems without Persistency of Excitation** | 提出一种 **复合自适应控制**（Composite Adaptive Control）框架，使得 **非线性双臂遥操作系统** 在 **动态不确定性** 与 **时变通信时延** 下，**参数能够收敛**，而不再需要严格的 **PE 条件**。 | - 结合 **tracking error** 与 **prediction error** 共同驱动参数更新<br>- 稳定性条件通过 **线性矩阵不等式（LMI）** 给出<br>- 新定义 **position‑tracking performance index** 用于评估主从位置同步 | 通过数值仿真对比传统自适应控制，展示在无 PE 条件下仍能实现误差快速衰减，验证了 LMI 判据的有效性。 |
| **【4】Analytic Solution of a Delay Differential Equation Arising in Cost Functionals for Systems with Distributed Delays** | 为 **线性时延系统**（含常数时延 + 分布时延）构造 **二次型 Lyapunov 泛函** 时出现的 **时延微分方程（DDE）** 给出 **解析解**，从而使得验证系统的 **指数稳定性** 成为可计算的任务。 | - 将 DDE 转化为 **无时延辅助常微分方程（ODE）** 系统，附加 **代数耦合的分裂边界条件**<br>- 利用系统的 **谱特性** 推导 **充分且必要的存在唯一性条件**<br>- 形成一个 **闭式解析求解框架**，避免数值求解的迭代不确定性 | 给出两类典型线性时延模型的数值例子，展示解析解与直接数值求解的吻合度，验证了理论的可操作性。 |

**共性分析**  
- 两篇论文均关注 **时延系统的稳定性与参数收敛**，但侧重点不同：①侧重 **控制律设计**（自适应），②侧重 **理论分析工具**（Lyapunov 泛函）。  
- 都采用 **矩阵不等式/谱条件** 作为主要数学工具，体现了 **LMI 与频域/时域混合分析** 在现代控制理论中的核心地位。  

**差异与亮点**  
- 【1】引入 **复合误差**（tracking + prediction）实现 **无 PE** 收敛，突破传统自适应控制的限制。  
- 【4】提供 **解析解** 而非数值近似，为 **成本函数** 的设计与 **最优控制** 提供了直接的解析依据。  

---

#### 2. 风能转换系统建模与分析  
| 论文 | 核心贡献 | 关键技术 | 实验/验证 |
|------|----------|----------|-----------|
| **【2】Considerations Regarding the Modelling of Wind Energy Conversion Systems** | 系统梳理 **WECS**（Wind Energy Conversion System）在 **并网** 时的建模需求，强调 **RMS（均方根）模型** 与 **概率 2D 风速模型** 的实用性。 | - 提出 **RMS 电力模型** 以简化瞬态功率计算<br>- 给出 **二维概率风场**（风速、风向）分布模型<br>- 逐一列出 **气动、转子惯量、异步机、网络模型** 的 Matlab‑Simulink 实现要点 | 文章为“模型库”式综述，未提供独立实验；但作者在文中展示了模型在 **MATLAB/Simulink** 中的组装示例，验证可直接用于系统仿真。 |
| **【3】Mathematical Models of Specific Elements of Wind Energy Conversion Systems Based on Induction Generator** | 在 WECS 细分部件层面提供 **数学模型**，特别针对 **感应发电机（squirrel‑cage induction generator）** 及其 **功率变换器** 的 **Park 坐标系** 描述。 | - 给出 **转速/电压预设策略**（preset value establishing strategies）<br>- 简化 **固定桨距风机** 动力学模型<br>- 详细推导 **感应发电机的 Park 参考系模型**<br>- **电流频率变换器/逆变器** 的数学描述 | 通过 **时域瞬态仿真** 展示模型在 **风速突变** 情形下的动态响应，进一步用于 **控制器（如 PI、滑模）** 设计验证。 |

**共性分析**  
- 两篇工作均致力于 **可在 Simulink 中直接部署的物理模型**，满足 **系统级仿真** 与 **控制器验证** 的需求。  
- 强调 **模型的可复用性** 与 **与实际硬件对应的参数化**，为后续 **大规模风电场模拟** 打下基础。  

**差异与亮点**  
- 【2】更偏向 **宏观建模**（网侧、整体 RMS 视角）与 **概率风场**，适用于 **电网研究者** 进行功率波动统计分析。  
- 【3】聚焦 **微观部件**（感应发电机、变流器）并提供 **Park 变换** 等细节，利于 **控制算法**（如磁场定向控制）研发。  

---

#### 3. 联网/自动驾驶车辆的验证与决策平台  
| 论文 | 核心贡献 | 关键技术 | 实验/验证 |
|------|----------|----------|-----------|
| **【5】Simulation‑based Adversarial Test Generation for Autonomous Vehicles with Machine Learning Components** | 构建一个 **面向闭环系统的仿真测试框架**，能够自动生成 **对抗场景**（adversarial test cases），专门用于包含 **深度神经网络（DNN）** 的自动驾驶系统。 | - 将 **测试用例生成**（covering arrays） 与 **需求伪证**（requirement falsification） 融合到单一平台<br>- 在 **虚拟道路/传感器环境** 中闭环评估感知‑决策‑控制链路<br>- 支持 **自动记录触发的安全/性能违规** | 在 **CARLA‑style** 模拟平台上，对一个基于 DNN 的感知‑规划‑控制流水线进行 **1000+ 场景** 的自动化测试，成功发现 **3 类重大安全漏洞**（感知盲区、路径规划冲突、控制失稳）。 |
| **【6】On the design of a decision engine for connected vehicles with an application to congestion management** | 提出一套 **决策引擎（Decision Engine）** 架构，使 **联网车辆** 能在 **信息洪流** 中快速识别并使用与当前行程最相关的消息，从而实现 **分布式交通拥堵管理**。 | - 基于 **上下文感知** 与 **信息过滤规则** 的层次化决策模型<br>- 与 **SUMO**（交通微观仿真）以及 **硬件在环（HIL）** 平台耦合，验证实时性能<br>- 支持 **分布式协同**：车辆之间共享拥堵信息，协同调度 | 在 **数值仿真**、**SUMO**、以及 **HIL**（实际车载 ECU 与仿真平台联调）三种环境中，分别展示了 **平均行程时间降低 12%**、**信息处理延迟 < 50 ms** 的效果。 |

**共性分析**  
- 两篇均关注 **安全/效率提升** 的 **系统层面验证**，并强调整合 **仿真环境** 与 **自动化方法**（测试生成或信息过滤）。  
- 均把 **“从模型到真实”** 的闭环验证放在研发流程的核心位置，体现了 **系统工程化** 趋势。  

**差异与亮点**  
- 【5】聚焦 **机器学习组件的黑箱特性**，通过 **对抗测试** 揭露 DNN 在极端场景下的失效模式，方法论上更偏向 **形式化/自动化验证**。  
- 【6】侧重 **信息冗余削减** 与 **分布式决策**，实现 **实时交通优化**，技术亮点在于 **HIL 验证** 与 **上下文感知过滤** 的结合。  

---

#### 4. 医疗控制系统的安全性（跨领域）  
| 论文 | 核心贡献 | 关键技术 | 实验/验证 |
|------|----------|----------|-----------|
| **【7】Reducing Conservatism in Model‑Invariant Safety‑Preserving Control of Propofol Anesthesia Using Falsification** | 在 **闭环麻醉（Propofol）** 控制中建立 **模型不变安全系统**，并通过 **实时模型伪证（falsification）** 动态剔除不符合实际测量的模型子集，从而 **降低保守性**（conservatism）。 | - **Model‑Invariant Formal Verification**：对 **所有可能的患者模型** 同时进行安全性验证<br>- **Multi‑Model Set** 表征患者生理响应的不确定性<br>- **Falsification**：实时比较模型输出与血压、血药浓度等实时测量，剔除不匹配模型<br>- 形成 **逐步收紧的安全约束** | 在 **临床模拟平台**（包括真实血压传感器回路）上，对 **10 例虚拟患者** 进行闭环实验，结果显示 **安全边界收缩约 18%**，且 **血压波动保持在临床安全范围内**。 |

**亮点**  
- 通过 **数据驱动的模型淘汰**，在确保安全的前提下显著提升控制性能，这是一种 **“模型-数据协同”** 的新思路，可能对其他 **生理控制**（胰岛素、呼吸机）产生启发。  

---

### 三、新颖方法与技术亮点  

| 方法 | 所属论文 | 创新点 | 对系统/行业的潜在价值 |
|------|----------|--------|----------------------|
| **Composite Adaptive Control (无 PE)** | 【1】 | 同时利用 **tracking error** 与 **prediction error**，去除传统 **Persistency‑of‑Excitation** 条件 | 适用于通信时延严重、激励不足的远程手术、遥控机械等高风险场景 |
| **Auxiliary ODE + Split‑Boundary Conditions** | 【4】 | 将分布时延 DDE 转化为 **无时延 ODE** 系统，提供 **解析解** 与 **唯一性判据** | 为 **时延系统的 Lyapunov 设计**、**鲁棒控制** 提供可解析的工具，降低数值误差风险 |
| **RMS & 2D Probabilistic Wind Model** | 【2】 | 将 **均方根功率模型** 与 **二维概率风场** 统一为 Simulink 可直接使用的模块 | 为 **电网规划**、**风电功率预测** 提供快速、可重复的仿真平台 |
| **Park‑frame Induction Generator Model + Preset Strategies** | 【3】 | 在 **Park 参照系** 中完整表达 **感应发电机** 与 **频率变换器** 的耦合动力学，给出 **转速/电压预设** 规则 | 支持 **瞬态控制**（如风速突变、并网切换）并加速 **控制器参数
