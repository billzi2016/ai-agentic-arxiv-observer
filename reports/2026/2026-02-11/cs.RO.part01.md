# 2026-02-11 · cs.RO · Part 1/1

> 论文数：35 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑11 cs.RO 每日研究动态报告**  
（共 35 篇论文，全文基于标题‑摘要，未进行任何推断）

---

## Ⅰ 热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术 | 主要应用场景 |
|------|-------------------|----------|--------------|
| 语言‑视觉‑动作（Vision‑Language‑Action，VLA）跨形体迁移 | 5、14、20、21、24、25、31 | 大语言模型、视觉‑语言模型、World‑Model、Safety‑Filtering、层次化控制 | 通用操控、自动驾驶、机器人安全 |
| 资源感知与自适应感知（Multispectral / Crowd‑aware） | 4、16 | RL‑驱动的传感器配置、VLM + GPR 生成抽象人群图 | 嵌入式移动机器人、公共空间导航 |
| 多足、跨体协作与高平台运动 | 1、2、3、27、29 | 基于指令的技能库、强化学习细粒度奖励、Multi‑Agent PPO、递归视野规划 | 灵活运动、平台跳跃、平台攀爬 |
| 模块化与可重构机器人 | 6、30 | 层次化装配规划 + MPPI 控制、低成本全身移动平台 | 快速形态构建、实验平台 |
| 磁驱胶囊与微创机器人 | 8、10 | 有限元驱动的 MPC、软磁涂层、3D‑打印异向性材料 | 胃肠道诊疗、药物递送 |
| 空中机器人 & UAV + 机动 | 12、22、35 | 双臂全向飞行器、几何等变 RL、非对称 Huber EKF | 斜屋顶着陆、极限机动、灾后搜救 |
| 水下仿生机器人 | 15 | 鳐鱼仿生鱼鳍驱动、PD 控制 | 水下生态监测、养殖场 |
| 社交/医疗机器人 | 17、18 | 表情识别、眼动预测 LSTM/Transformer | 儿童癌症疗养、社交交互 |
| 安全控制与几何分析 | 19、24、32 | 形状超二次曲面 SDF、极限端部控制、几何控制理论 | 受扰飞行、动态障碍规避 |
| 世界模型与预测 | 13、23、28、31 | 视频生成、ContactGaussian、Normalizing Flow、层次视觉‑语言‑动作 | 任务规划、MPC 想象、长时序控制 |
| 持续学习与自我提升 | 2、25 | 强化微调 (RFT) + 多维奖励、想象式 RL (Compositional WM) | 长寿机器人、离线学习 |
| 基准、评估与大规模仿真生态 | 11、20、33、34、35 | 统一实验架构、Real‑world Dynamics Benchmark、开放式大规模环境、视觉‑语言‑动作评估 | 统一评测、模型鲁棒性、真实世界迁移 |
| 空间站自由漂浮机器人综述 | 9 | 多平台经验共享、设计‑运行教训 | 轨道机器人研发 |

> **整体趋势**：2022‑2025 年的 “大模型+机器人” 研究进入**“从感知到行为的全链路闭环”**阶段；从**高层语义指令**到**细粒度物理控制**的跨层次结合正快速增加；**自适应感知**、**持续学习**和**可解释安全过滤**成为实现长寿、可靠机器人系统的关键技术。

---

## Ⅱ 语言‑视觉‑动作（VLA）及跨形体迁移  

### 1. 代表性工作概览  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **5** | **LAP: Language‑Action Pre‑Training Enables Zero‑shot Cross‑Embodiment Transfer** | 将低层动作直接表述为自然语言，实现 **Zero‑shot** 在未见机器人上的 50%+ 成功率，提出 **LAP‑3B**（3 B 参数）模型，无需专门 tokenizer、额外标注或特定机构。 |
| **14** | **From Representational Complementarity to Dual Systems: Synergizing VLM and Vision‑Only Backbones for End‑to‑End Driving** | 对比 VLM 与 ViT 两种 backbone 的行为差异，提出 **HybridDriveVLA**（并行双支路 + 学习型评分器）以及 **DualDriveVLA**（低延迟只在必要时调用 VLM），在 PDMS 指标上提升至 91.0%。 |
| **20** | **RADAR: Benchmarking Vision‑Language‑Action Generalization via Real‑World Dynamics, Spatial‑Physical Intelligence, and Autonomous Evaluation** | 首个真实世界‑自动化评估基准，展示现有 VLA 在传感器噪声、动态物体、空间推理下的严重崩溃（3D IoU 从 0.261↓0.068）。 |
| **21** | **Scaling World Model for Hierarchical Manipulation Policies**（\our） | 采用预训练 **World Model** 生成视觉子目标图像（VISTA），将 VLA 低层执行策略的 OOD 成功率从 14% 提升至 69%。 |
| **24** | **SQ‑CBF: Signed Distance Functions for Numerically Stable Superquadric‑Based Safety Filtering** | 将 **SDF** 取代隐式 SQ 梯度，实现在超二次曲面几何下的数值稳健安全过滤，实验显示在动态扰动与感知噪声下仍保持碰撞‑free。 |
| **25** | **RISE: Self‑Improving Robot Policy with Compositional World Model** | 使用 **Compositional WM**（多视图预测 + 进度价值评估）进行想象式 RL，三项实物任务分别提升 35%‑45% 以上。 |
| **31** | **H‑WM: Robotic Task and Motion Planning Guided by Hierarchical World Model** | 将 **逻辑‑视觉** 双层世界模型用于 Task‑and‑Motion Planning，提升长期任务的鲁棒性并抑制误差累积。 |

### 2. 关键技术细节  

1. **自然语言动作表征（LAP）**  
   - 将机器臂的每个离散动作映射为类似 “move‑forward‑10 cm” 的短句。  
   - 通过 **语言‑to‑动作** 对齐，使得原本仅训练视觉‑语言的预训练模型能够直接输出动作指令。  
   - 实验在 **5 种全新机器人**（包括双足、四足、移动Manipulator）上完成 **Zero‑shot** 评测，平均成功率 **> 50%**，相较于之前最高 25% 提升约 **2×**。

2. **双支路 VLA 与策略切换（HybridDriveVLA / DualDriveVLA）**  
   - 在自动驾驶场景下，**VLM** 能提供更激进的决策，**ViT** 则更保守。通过 **learned scorer** 进行端点轨迹选择，使整体 PDMS 达到 **92.10**（比单一 VLM 提升 3%），并在 **15%** 场景调用 VLM 时保持 **3.2×** 吞吐提升。  
   - 这种 **“fast‑slow”** 结构是 **资源受限** 机器人系统的典型趋势。

3. **真实世界评测基准（RADAR）**  
   - 引入 **物理动态扰动**（光照、噪声、对象运动），并提供 **3D IoU**、**空间‑物理推理** 两类指标。  
   - 在 **10 大 SOTA VLA** 上跑实验，发现 **光照变化** 与 **传感器噪声** 导致性能跌宕，提示当前模型过度依赖 **干净的视觉信号**。

4. **视觉子目标生成（VISTA）**  
   - 高层 **World Model** 把语言指令转化为 **goal image**，下层 VLA 通过图像‑语言对齐执行。  
   - 实验在 **Libero‑OOD** 场景中，整体成功率提升 **14%→69%**，证明 **图像级子目标** 能显著降低跨形体迁移的语义鸿沟。

5. **安全过滤的几何改进（SQ‑CBF）**  
   - 传统 **Superquadric** 隐式函数在极端姿态下梯度趋近于 **0**，导致 **QP** 求解失效。  
   - 使用 **Gilbert‑Johnson‑Keerthi (GJK)** 计算 **Signed Distance**，并对梯度做 **随机平滑**，实现在 **实际机器人操作**（如抓取复杂形状）中的 **实时** （>20 Hz）安全过滤。

6. **想象式 RL（RISE）**  
   - **Compositional WM** 中，**Dynamics Model** 负责多视角渲染，**Progress Value Model** 为每一步提供优势估计。  
   - 所有政策更新在 **“想象空间”** 完成，真实机器人只负责 **采集少量** 初始示例。实验显示 **动态砖块分类**、**背包装填**、**盒子闭合** 三任务分别提升 **+35% / +45% / +35%**，验证 **离线 imagination** 能显著降低物理采样成本。

### 3. 趋势解读  

- **语言层级化**：从 **指令 → 技能库**（Paper 1）到 **语言‑动作直接对齐**（Paper 5），呈现 **从粗到细** 的层次递进。  
- **双模/双支路体系**：VLM 与 Vision‑Only 双 backbone 的互补性被系统化（Paper 14），预示未来机器人系统会采用 **模块化感知 + 按需激活** 的模式，以兼顾 **算力** 与 **鲁棒性**。  
- **真实世界评估**：RADAR（Paper 20）与 MolmoSpaces（Paper 33）强调 **大规模、自动化** 的现实评测成为标准；单纯仿真跑分已不再足够。  
- **世界模型在闭环中的角色**：VISTA、H‑WM、RISE 等工作把 **预测模型** 作为 **规划/奖励** 的核心，标志着 **“模型‑驱动的控制”** 正在取代纯端到端 RL。

---

## Ⅲ 自适应感知与资源感知  

| 编号 | 工作 | 主要方法 | 实验结果 |
|------|------|----------|----------|
| **4** | **ReSPEC: Online Multispectral Sensor Reconfiguration** | 通过检测网络输出的 **模态贡献分数**，RL‑Agent 动态调节 **采样频率、分辨率、感知范围**；支持 RGB、IR、mmWave、Depth 等光谱。 | 在移动 rover 场景中 GPU 负载下降 **29.3%**，准确率仅下降 **5.3%**（对比手工基准）。 |
| **16** | **Safe mobility support system using crowd mapping and avoidance route planning using VLM** | VLM 生成 **抽象人群概念**（“crowd density”），用 **Gaussian Process Regression** 将其转为概率密度图；随后在路径规划中加入此图。 | 在校园真实实验中机器人能够成功规避高密度人群，显著提升安全性与通行效率。 |

### 关键要点  

- **语义‑驱动的感知调度**（ReSPEC）实现了 **感知‑控制闭环**，在资源受限（嵌入式）平台上提供 **动态感知预算分配**。  
- **抽象概念映射到概率模型**（VLM + GPR）为 **动态人群避让** 提供了 **可解释的密度图**，避免了纯视觉检测的高计算开销。

**趋势**：机器人系统正从“全感知即全采样”向 **“语义感知—感知调度闭环”** 转变，以适应 **功耗、带宽、算力受限** 的边缘部署。

---

## Ⅳ 多足/高平台运动与协作  

| 编号 | 题目 | 核心贡献 |
|------|------|----------|
| **1** | **LocoVLM** | 将 **LLM** 用于指令‑技能库生成，用 **VLM** 提取环境语义；实时生成 **style‑conditioned** 行走技能，指令遵循率 **87%**（无需在线查询）。 |
| **2** | **LifeLong‑RFT** | **强化微调**（RFT）替代 SFT，三个维度奖励（QACR、CTAR、FCR）实现 **22%** 对 LIBERO 的成功率提升，且只用 **20%** 训练数据。 |
| **3** | **Co‑jump** | 两只四足机器人在 **无通信** 条件下通过 **MAPPO** 与渐进课程学习同步跳跃，最高跳高 **1.5 m**，单机器人提升 **144%**。 |
| **27** | **Receding‑horizon multi‑contact planner** | **递归视野** 多接触规划，能在 **窄通道、爬壁、跨大间隙** 等极端环境下实时规划；在短视野下速度比 SOTA 快 **45‑98%**。 |
| **29** | **APEX** | 通过 **ratchet progress reward** 学习高平台 **爬升/下降、站立/躺下** 六种技能，再蒸馏为单一政策，实现 **0.8 m** 高平台零样本跨域迁移（> 1×腿长）。 |

### 关键技术  

- **指令‑语义‑技能闭环**（LocoVLM）首次把 **LLM 生成的自然语言指令** 与 **VLM 环境语义** 直接映射到 **style‑conditioned locomotion policy**，实现 **实时**（不依赖云）适配。  
- **强化微调（RFT）**（LifeLong‑RFT）通过 **on‑policy** 连续动作块的 **多维奖励**，在保持离线学习的同时避免 **灾难性遗忘**，显著提升 **多任务、持续学习** 能力。  
- **协作跳跃（Co‑jump）** 采用 **MAPPO + curriculum**，无需任何显式通信，仅靠 **本体感知** 实现 **机制耦合**，开启 **通信‑自由的协作运动** 研究新方向。  
- **递归视野规划** 结合 **QP
