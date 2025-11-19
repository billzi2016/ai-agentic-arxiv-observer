# 2025-11-13 · cs.RO · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑11‑13 cs.RO（机器人学）当日研究动态报告**  
（共 24 篇论文，全文基于摘要，未进行任何妄断或猜测）

---

## 一、热点方向概览

| 方向 | 代表性论文 | 关键技术关键词 |
|------|-----------|----------------|
| **安全/可靠的规划与轨迹优化** | 1、15、21、11、19、22 | Stein Variational Planning、Hermite Spline、ε‑optimal Graph Search、Diffusion‑based reactive agents、SO(3) 几何嵌入 |
| **机器人形态可变与新硬件结构** | 2、6、14、20 | 形变(scissor‑lift) 机器人、Decoupled Actuation、MuJoCo 可变形体、五杆可伸缩连杆 |
| **学习‑驱动的通用策略与多模态感知** | 3、4、5、8、9、17 | 数据增强、Audio‑VLA、Real‑Sim‑Real攻击框架、Diffusion policy、任务检索、Attentive Feature Aggregation |
| **鲁棒性、容错与物理感知** | 5、7、12、13、16、23、24 | 传感器物理攻击、Kolmogorov‑Arnold Network 摩擦建模、长尾情境零样本预测、软着陆、Mixture‑of‑Experts、视觉‑惯性SLAM |
| **基准、评估与真实场景落地** | 10、11、12、24 | 零售 RoboBenchMart、nuPlan‑R 闭环规划、LongComp 长尾评估、ICD‑Net SLAM增强 |
| **人机交互、社会机器人** | 18 | 公共空间社交机器人、SecuRoPS 伦理安全框架 |

> **总体趋势**：从**传统模型驱动**向**大模型＋物理约束**的混合方案迁移；安全性不再是软惩罚，而是通过**可验证的过滤、形式化保证**嵌入规划或控制回路；硬件层面强调**形态可变**以适应多环境任务；**多模态感知**（视觉+音频、惯性）和**大规模数据/任务生成**成为提升泛化的关键手段。  

---

## 二、方向深度解读与代表性工作

### 1. 安全/可靠的规划与轨迹优化  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **[1] Provably Safe Stein Variational Clarity‑Aware Informative Planning** | 首次在信息收集任务中把**信息衰减的空间异质性**（“clarity”）与**安全过滤**统一到贝叶斯轨迹优化中。 | - “clarity” 通过归一化微分熵度量信息随时间衰减。<br>- 采用 **Stein Variational Inference** 对信息丰富轨迹分布进行迭代学习。<br>- 低层 **gatekeeper** 过滤保证每条生成轨迹在执行前满足硬安全约束。 | 硬件实验与仿真均在含不均匀信息衰减与障碍的环境中展示了 **安全无失信息** 的优势。 |
| **[15] Optimizing the flight path for a scouting Uncrewed Aerial Vehicle** | 将灾后搜索场景抽象为 **覆盖面积‑不确定性** 的多目标优化问题，求 UAV **最优飞行高度**。 | 基于 **优化模型**（未细化），在传感器视野模型与不确定性传播之间建立解析关系。 | 在灾后无结构环境的仿真中实现了更大覆盖率与更低预测误差。 |
| **[21] MIGHTY: Hermite Spline‑based Efficient Trajectory Planning** | 引入 **Hermite spline** 直接进行 **时空耦合** 优化，摆脱传统硬约束求解器的高计算开销。 | - 通过 **连续样条搜索空间** 实现全局最优近似。<br>- 与软约束方法相比，同步优化轨迹形状与时间。 | 仿真中计算时间下降 9.3%，行程时间下降 13.1%；硬件飞行实验在 6.7 m/s、动态障碍场景下 100% 成功。 |
| **[11] nuPlan‑R: A Closed‑Loop Planning Benchmark for Autonomous Driving via Reactive Multi‑Agent Simulation** | 将传统规则式 IDM 代理替换为 **噪声解耦 Diffusion‑based** 学习式代理，提供更丰富的交互行为。 | - **学习式反应式多智能体**（diffusion）<br>- **交互感知的代理选取机制**<br>- 额外 **两项评估指标**（未细化）提升对规划器的综合评估。 | 对比规则/混合规划器显示，学习式代理能够显著放大真实交互挑战，成为更公平的闭环基准。 |
| **[19] A^SAR: ε‑Optimal Graph Search for Minimum Expected‑Detection‑Time Paths with Path Budget Constraints for Search and Rescue** | 在 SAR 领域首次提供 **ε‑optimal**（可指定误差上界）搜索算法，结合 **启发式图搜索** 与 **概率路径预算**。 | - 通过启发式界限缩小搜索空间。<br>- 可在有限时间内提供 **近最优** 解，且有理论保证。 | 在 Lake Ontario 实地实验中 150 s 找到漂浮人形假人，证明了效率与解质量。 |
| **[22] Decentralized Swarm Control via SO(3) Embeddings for 3D Trajectories** | 采用 **SO(3) Lie 群嵌入** 设计去中心化的周期轨迹控制器，仅使用位置信息即可实现 **高速、稳定的多机器人周期运动**。 | - 利用 **SO(3) 的几何特性** 消除对速度的依赖。<br>- **相位控制器** 保证均匀间距。<br>- 提供 **形式化稳定性证明**。 | 仿真与实验验证了在复杂动力学与外部扰动下的鲁棒性。 |

> **方向小结**：从 **信息理论‑安全过滤**（1）到 **几何羁绊的图搜索**（19），从 **连续样条全局优化**（21）到 **学习式多体交互**（11），安全和效能正通过**形式化保证 + 学习式近似**相结合的方式提升。  

---

### 2. 机器人形态可变与新硬件结构  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **[2] PuffyBot: An Untethered Shape Morphing Robot for Multi‑environment Locomotion** | 首个 **无绳、可变体积** 的两栖机器人，体积可在 255 cm³↔423 cm³ 之间切换，实现 **浮力调节** 与 **爬行‑游泳** 双模式。 | - **剪刀升降机构** + 线性执行器实现体积变化。<br>- **Bell‑crank + 伺服** 实现四肢 90° 旋转切换。<br>- 全防水 TPU 织物保证水中工作。 | 续航 2 h，实验展示了 **陆地爬行、底部爬行、水面漂浮、潜水/浮起** 四种模式。 |
| **[6] DecARt Leg: Design and Evaluation of a Novel Humanoid Robot Leg with Decoupled Actuation for Agile Locomotion** | 提出 **DecARt（Decoupled Actuation Robot）Leg**：准伸缩结构+转子马达实现 **关节解耦**，并通过 **多杆系统** 将踝部扭矩从膝上马达传递。 | - **前膝设计** 更符合人形外观。<br>- 新指标 **FAST（Fastest Achievable Swing Time）** 用于量化摆动极限。 | 仿真与少量硬件实验表明在 **摆动时间、速度** 上优于传统设计。 |
| **[14] From Fold to Function: Simulation‑Driven Design of Origami Mechanisms** | 基于 **MuJoCo 可变形体**，将折纸结构抽象为 **图‑节点‑约束** 系统，提供 **交互式 GUI** 进行折叠‑运动仿真与优化。 | - **CMA‑ES** 在仿真中搜索最优折叠参数。<br>- 通过 **可视化图形界面** 让非专业用户快速建模。 | 以 **折纸弹弓** 为案例，模拟得到的投掷性能在实物原型上实现了显著提升。 |
| **[20] Dynamically Extensible and Retractable Robotic Leg Linkages for Multi‑task Execution in Search and Rescue Scenarios** | 提出 **可伸缩/收回的五杆连杆**，可在 **高度优势** 与 **力矩优势** 两种几何形态间机械切换，满足 SAR 机器人对 **快速移动 + 高力抓取** 双需求。 | - 通过 **几何变换** 实现 **腿长/力矩** 的离散切换。<br>- 实验评估了 **跨步长度、输出力、稳定性** 三大指标。 | 通过仿真与实验验证了在不同模式下的性能提升，展示了在 SAR 中的潜在价值。 |

> **方向小结**：硬件创新正从**单一刚性结构**向**可形变/可伸缩**转变，利用 **机械链接、折纸、剪刀式结构** 实现对 **环境适应性** 与 **任务特化力矩** 的双重优化。  

---

### 3. 学习‑驱动的通用策略与多模态感知  

| 论文 | 核心贡献 | 方法亮点 | 实验/验证 |
|------|----------|----------|-----------|
| **[3] A Study on Enhancing the Generalization Ability of Visuomotor Policies via Data Augmentation** | 构建了 **大规模随机化数据集**（5 种机械臂、2 种夹爪、6 种任务），系统评估 **相机姿态、光照、台面纹理、桌高** 对视觉‑动作策略的影响。 | - 自动化生成 **少量人工示范** + 大量随机化轨迹。<br>- 证明 **随机化** 能显著提升跨场景迁移，尤其在 **视觉差距** 上效果突出。 | 在低成本机械臂上实现 **零示教 sim‑to‑real** 迁移，验证了数据增强对实际部署的价值。 |
| **[4] Audio‑VLA: Adding Contact Audio Perception to Vision‑Language‑Action Model for Robotic Manipulation** | 将 **接触音频** 融入 **VLA** 框架，提升对 **动态接触过程** 的感知能力。 | - 视觉编码：**DINOv2**、**SigLIP**；音频编码：**AudioCLIP**；语言模型：**Llama2**。<br>- 使用 **LoRA** 细调实现跨模态对齐。<br>- 提出 **Task Completion Rate (TCR)** 指标评估过程感知。<br>- 在 **RLBench / LIBERO** 中加入 **碰撞音频生成** 环境。 | 实验表明在真实任务与仿真任务上，Audio‑VLA 在 **TCR** 上明显优于仅视觉模型。 |
| **[5] Phantom Menace: Exploring and Enhancing the Robustness of VLA Models Against Physical Sensor Attacks** | 第一次系统性研究 **物理传感器攻击** 对 VLA 系统的影响，并提供 **Real‑Sim‑Real** 框架实现攻击‑防御闭环。 | - 自动化模拟 **六种相机攻击**、**两种麦克风攻击**（光学噪声、遮挡、音频干扰等）。<br>- 大规模实验覆盖多种 VLA 架构与任务。<br>- 基于 **对抗训练** 的防御方案在保持性能的同时提升鲁棒性。 | 实验揭示 **任务类型** 与 **模型设计** 对攻击敏感性差异，并提供了公开的 **鲁棒性基准**。 |
| **[8] UEPO: Unified Expressive Policy Optimization for Robust Robot Learning** | 为 **Offline‑to‑Online RL**（O2O‑RL）提出 **统一生成式框架**，借鉴大语言模型的预训练‑微调思路。 | - **多种子、动力学感知的 Diffusion Policy** 捕获多模态行为。<br>- **动态散度正则化** 保持物理意义的多样性。<br>- **Diffusion‑based 数据增强** 扩展动力学模型的泛化。 | 在 **D4RL** 基准上，对 **步态** 与 **灵巧操作** 提升 **+5.9%/ +12.4%**，显示出强大的跨任务适应性。 |
| **[9] Learning a Thousand Tasks in a Day** | 通过 **轨迹分解（对齐 + 交互）** 与 **检索式泛化**，实现 **单示教学** 学习 1000 个日常操作任务。 | - 将每个操作拆分为 **对齐阶段**（几何定位）和 **交互阶段**（力量/接触）。<br>- **检索机制** 在库中找相似子轨迹，实现快速适配。<br>- 展示 **一轮 24 h 示教** 完成 1000 任务的可行性。 | 在 **3450** 真实滚动实验中，单示教学习实现 **10‑倍** 数据效率提升。 |
| **[17] Attentive Feature Aggregation (AFA)** | 针对 **预训练视觉表征（PVR）** 含有大量任务无关信息的问题，引入轻量 **注意力聚合层** 来自动过滤干扰。 | - 端到端可学习的 **特征池化**，仅保留任务相关视觉信号。<br>- 无需大规模 **数据增强** 或 **微调** 预训练网络。 | 在模拟与真实机器人实验中，对 **视觉
