# 2025-12-17 · cs.RO · Part 1/1

> 论文数：24 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑17 机器人学（cs.RO）科研动态报告  
**共 24 篇论文**（第 1/1 部分）  

---

## 一、热点方向概览  

| 序号 | 研究方向 | 代表性论文（标题） | 关键技术关键词 |
|------|----------|-------------------|----------------|
| 1 | **视觉‑动作（Vision‑Language‑Action, VLA）与大模型驱动的机器人控制** | ISS Policy、VLA‑AN、MiVLA、mimic‑video、Large Video Planner、Few‑Shot LLM 预测 | Diffusion Policy、Implicit Scene Supervision、3D‑Gaussian Splatting、Video‑Action Model、Large‑Scale Video Pre‑training、Few‑Shot 大语言模型 |
| 2 | **基于 3D 场景图 / BEV / 粒子滤波的自主导航与定位** | HERO、BEV‑Patch‑PF、SWIFT‑Nav、OMCL、dLITE、NAP3D | Hierarchical Traversable 3D Scene Graph、Bird’s‑Eye‑View、Particle Filtering、Monte‑Carlo Localization、Differentiable Rendering、NeRF‑Assisted 3D‑3D Alignment |
| 3 | **硬件平台、可变传动与基础设施支撑的 AMR** | Infrastructure‑based AMR、GuangMing‑Explorer、Load‑Based Variable Transmission、Underwater Toolkit | 基础设施感知、云端计算、可变齿轮比、深海机械臂、模块化硬件 |
| 4 | **安全、可靠性与知识产权保护** | EPSM、Remotely Detectable Robot Policy Watermarking、Trust in LLM‑controlled Robotics、Mental World Model（MWM）综述、Movement Primitives 综述 | 安全感知指标、Watermarking、LLM 攻击防御、心智模型、运动原语 |
| 5 | **仿真、软体机器人与多机器人协作** | SORS、Movement Primitives Survey、A Network‑Based Human‑Robot Coordination Framework、Multi‑Robot Payload Level‑Control | 高保真软体仿真、图论协同模型、协同负载姿态控制、可扩展仿真框架 |

> **趋势要点**  
> 1. **大模型跨模态统一**：从基于图像的 Diffusion Policy 到直接利用大规模视频/语言模型（mimic‑video、Large Video Planner），研究者正把“视觉‑语言‑动作”三位一体的统一表示推向更高的尺度与通用性。  
> 2. **几何一致性的显式约束**：ISS Policy、NAP3D、OMCL 等工作通过 3D 点云、NeRF、视觉‑语言特征的几何对齐，显著提升了鲁棒性与跨场景迁移能力。  
> 3. **可扩展、结构化世界模型**：HERO 的可遍历 3D 场景图、BEV‑Patch‑PF 的鸟瞰特征匹配、dLITE 的可微分光照仿真，展示了在“认识世界—规划路径—执行动作”全链路中加入结构化几何信息的趋势。  
> 4. **安全与知识产权并重**：EPSM 提出专为安全设计的感知评估指标，CoNoCo 引入远程可检测的策略水印，LLM‑robotics 的安全审查体系进一步凸显机器学习成果越发需要法律与技术双重保障。  
> 5. **基础设施支撑的工业级 AMR**：从云‑边协同的基础设施感知到开源水下机械臂套件，硬件与软件的开源化、模块化正加速机器人从实验室走向大规模工业部署。  

---

## 二、代表性工作深度解读  

### 1. 视觉‑动作大模型系列  

| 论文 | 主要贡献 | 方法亮点 | 任务/实验 | 价值解读 |
|------|----------|----------|-----------|----------|
| **ISS Policy : Scalable Diffusion Policy with Implicit Scene Supervision** | 首个将 **Implicit Scene Supervision (ISS)** 融入 3D Visuomotor Diffusion Transformer (DiT) 的策略，直接从点云输出连续动作序列。 | - 在 DiT 上加入隐式几何一致性约束，使生成的动作随场景的几何演化保持一致；<br>- 通过点云捕获真实 3D 结构，克服了仅靠 RGB 外观导致的低效学习。 | 在 **MetaWorld**（单臂）以及 **Adroit**（多指手）两大基准上刷新 SOTA；真实机器人实验亦显示出强泛化与鲁棒。（代码、视频即将公开） | 为视觉‑动作学习提供了一条“把几何信息写进扩散模型”的新路径，适用于任何需要点云感知的操控任务。 |
| **VLA‑AN : An Efficient and Onboard Vision‑Language‑Action Framework for Aerial Navigation** | 为资源受限的无人机提供端到端 **VLA** 框架，解决**域差距**、**时序推理**、**安全** 与 **部署** 四大痛点。 | - 使用 **3D Gaussian Splatting** 生成高保真合成数据，显著缩小真实‑合成域差距；<br>- 三阶段递进训练（场景理解 → 基础飞行动作 → 复杂导航）；<br>- 轻量化动作模块 + 几何安全校正，防止生成式策略的碰撞风险；<br>- 极致的嵌入式优化，实现 **8.3×** 推理速率提升。 | 在真实 UAV 平台上实现 **98.1%** 的单任务成功率，显著提升空间定位、场景推理与长程航迹规划能力。 | 展示了在低算力平台上，如何把大模型的“语言理解+视觉感知”转化为安全、实时的飞行控制指令。 |
| **MiVLA : Towards Generalizable Vision‑Language‑Action Model with Human‑Robot Mutual Imitation Pre‑training** | 通过 **Human‑Robot Mutual Imitation** 预训练，将人手动作与机器人臂动作相互映射，实现跨模态、跨形态的行为迁移。 | - 引入左右手坐标系的 **运动学对齐规则**，实现人类演示 ↔ 机器人执行的双向映射；<br>- 在同一模型中同时学习 **人类视频** 与 **仿真机器人** 数据，形成统一的行为先验；<br>- 兼容多种机器人平台（ARX、PiPer、LocoMan）。 | 在仿真和真实环境中，对比最新 VLAs（π₀、π₀.5、H‑RDT）提升 **25%（仿真）** 与 **14%（真实）** 的成功率。 | 为解决 “视觉‑语言‑动作” 中的跨域、跨形态问题提供了可复制、可扩展的训练范式。 |
| **mimic‑video : Video‑Action Models for Generalizable Robot Control Beyond VLAs** | 以 **Video‑Action Model (VAM)** 替代传统 VLAs，利用大规模 **视频** 预训练捕获“视觉语义 + 动力学”。 | - 将 **Internet‑scale 视频模型** 与 **Flow‑matching 动作解码器** 组合，解码器充当 **Inverse Dynamics Model**；<br>- 通过视频潜空间直接生成低层次控制指令，显著降低对大规模机器人轨迹数据的依赖。 | 在模拟与真实机器人操作任务上，**样本效率提升 10×，收敛速度加快 2×**，实现了比现有 VLA 更快的学习。 | 开辟了“从视频直接学控制”的新范式，强调了时空动态在机器人学习中的核心地位。 |
| **Large Video Planner Enables Generalizable Robot Control** | 首个把 **大规模视频预训练**（与语言模型同层次）用于 **机器人规划**，直接生成可执行的“视频计划”。 | - 收集 **Internet‑scale 人类活动与任务演示视频**；<br>- 训练 **开放式视频生成模型**（规模等同于大型语言模型），在零样本下产生任务规划；<br>- 通过后处理将视频计划转化为机器人可执行的动作序列。 | 在公开的“野外任务”与真实机器人实验中展示了 **强零-shot 任务适应** 与 **稳健的指令遵循**。 | 标志着机器人基础模型从“语言+图像”向“完备视频”演进，提供了更自然的时空因果学习途径。 |
| **Few‑Shot Inference of Human Perceptions of Robot Performance in Social Navigation** | 将 **Large Language Model（LLM）** 的 **few‑shot** 能力用于预测人类对机器人社交导航表现的主观评价。 | - 扩展 **SEAN TOGETHER** 数据集并加入真实交互反馈；<br>- 通过少量 **in‑context** 示例让 LLM 推断机器人行为的社会感受；<br>- 对比传统监督学习，使用数量级更少的标注仍能匹配或超越性能。 | 实验表明 LLM 能在 **10×** 更少标签的情况下获得相近的预测准确率，并可通过“个人化示例”进一步提升。 | 为机器人行为的 **用户中心化评估** 提供了成本低、可扩展的机器学习方案。 |

**综合解读**  
- **从“感知—语言—动作”到“视频—行为—控制”**：VLA → Video‑Action → Large Video Planner，表明研究者正把视频视作最天然的跨模态桥梁，直接捕获时空因果，而不再依赖静态图像或语言的间接推理。  
- **几何一致性成为统一约束**：ISS、NAP3D、OMCL 等通过点云、NeRF、视觉‑语言特征的 3D 对齐，让模型在不同视角、不同传感器之间保持一致，提升了跨场景稳健性。  
- **安全与可解释性同步推进**：VLA‑AN 引入几何安全校正，CoNoCo 通过动作噪声嵌入实现远程可检测水印，体现了“强大功能 + 可审计安全”的新设计理念。  

---

### 2. 基于结构化世界模型的导航与定位  

| 论文 | 关键创新 | 技术要点 | 实验场景 | 实际意义 |
|------|----------|----------|----------|----------|
| **HERO: Hierarchical Traversable 3D Scene Graphs for Embodied Navigation Among Movable Obstacles** | 打破传统**静态可达空间**假设，构建 **Hierarchical Traversable 3DSG**，把可操作障碍视作 **可通路**。 | - 层次化图结构捕获 “操作‑可达‑功能” 关系；<br>- 将障碍的 **操作性** 纳入可遍历空间定义；<br>- 在部分/完全阻塞环境中显著提升 **路径长度 (PL)** 与 **成功率 (SR)**。 | 与基线比较，PL 减少 **35.1%**（部分阻塞），SR 提升 **79.4%**（完全阻塞）。 | 为真实仓库、家庭等需要搬动家具/箱子等动态障碍的机器人提供了可行的规划框架。 |
| **BEV‑Patch‑PF: Particle Filtering with BEV‑Aerial Feature Matching for Off‑Road Geo‑Localization** | 将 **鸟瞰视图（BEV）特征** 与 **航空影像** 融合进 **粒子滤波**，实现 GPS‑free 的野外定位。 | - 从车载 RGB+Depth 生成 BEV 特征图；<br>- 每个 3‑DoF 粒子在航空图上裁剪对应 patch，计算匹配对数似然；<br>- 实时 10 Hz，GPU（Tesla T4）运行。 | 在两套真实越野数据集上，**ATE**（绝对轨迹误差）比检索基线分别降低 **9.7×（见路）** 与 **6.6×（未见路）**，且在浓密树冠、阴影下仍保持精度。 | 为灾害救援、野外勘探等 GPS 信号薄弱环境提供了一套低成本、高鲁棒的定位方案。 |
| **SWIFT‑Nav: Stability‑Aware Waypoint‑Level TD3 with Fuzzy Arbitration for UAV Navigation in Cluttered Environments** | 将 **模糊安全层** 与 **TD3 强化学习** 结合，实现对密集障碍的快速、稳定航迹生成。 | - LiDAR 产生置信度加权安全地图；<br>- TD3 使用 **Prioritized Experience Replay** 与 **衰减 ε‑greedy**；<br>- 模糊逻辑根据距离、障碍密度输出安全分数并限制动作。 | 在 Webots 区域模拟中，路线平滑度、未见布局的泛化显著优于基线，且保持实时响应。 | 为小型无人机在复杂城市/森林环境中提供了 **安全感知 + 学习驱动** 的双重保障。 |
| **OMCL: Open‑vocabulary Monte Carlo Localization** | 将 **视觉‑语言（Vision‑Language）特征** 融入 **Monte Carlo Localization**，实现跨传感器、跨语言的全局定位。 | - 使用 CLIP‑style 开放词汇特征计算粒子似然；<br>- 支持 **自然语言** 描述的初始化（如 “在厨房的红色椅子旁”）；<br>- 在 Matterport3D、Replica、SemanticKITTI 等室内外数据集上评估。 | 实现了在未见环境中仅靠语言描述即可进行粗定位，随后通过视觉‑语言细化到高精度姿态。 | 为机器人在 **多模态地图**（点云、RGB‑D、语言描述）之间自由切换提供了通用定位后端。 |
| **dLITE: Differentiable Lighting‑Informed Trajectory Evaluation for On‑Orbit Inspection** | 首个 **可微分** 的 **轨道检查路径** 优化框架，直接把 **光照模型** 纳入轨迹梯度计算。 | - 基于 **differentiable rendering** 与自研轨道传播器；<br>- 优化目标是最大化成像质量（避免高光/阴影、保持适当视角距离）。 | 在 LEO 环境模拟中，自动生成的检查轨迹比手工设计的 **信息量提升 30%+**，且具备 **端到端梯度** 可进一步与任务规划联动。 | 为卫星维护、在轨检测等高价值空间任务提供了 **数据质量驱动的轨道设计** 方法。 |

**综合解读**  
- **结构化世界模型是实现长程、动态导航的关键**。HERO 将“可操作性”转化为图中的可遍历边；BEV‑Patch‑PF 把“航空俯视”与“车载视角”对齐；OMCL 用 **open‑vocabulary** 跨模态桥接，实现“语言 → 位姿”。  
- **安全感知层的软硬件协同**：SWIFT‑Nav
