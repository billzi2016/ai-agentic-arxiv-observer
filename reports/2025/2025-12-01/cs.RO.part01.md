# 2025-12-01 · cs.RO · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑12‑01 cs.RO 研究动态报告  

> **报告结构**  
> 1. 本日热点方向概览  
> 2. 代表性工作（按方向划分，先给出共性再逐篇说明）  
> 3. 新颖方法与技术要点  
> 4. 值得关注的趋势与未来展望  

---

## 1. 本日热点方向概览  

| 方向 | 关键议题 | 涉及论文（篇号） |
|------|----------|-------------------|
| **主动感知与信息采集** | 机器人在部分可观测环境下主动获取缺失信息、动态安全屏障、层次化规划 | 1、4、5、12、20 |
| **多模态感知、标定与数据集** | 跨域点云/激光雷达/磁传感器标定、室内‑室外融合定位、农业 UAV SLAM、单目姿态估计、低成本视觉助力外骨骼 | 2、9、14、18、28 |
| **硬件平台与跨形态基准** | 新型双螺距共轴双旋翼 AAV、跨形态机械手抓取基准、可穿戴软气动手套 | 3、10、28 |
| **基础模型微调、跨形态迁移与材料通用** | 通过模态增强、光度重渲染、开放世界图像生成、模拟‑真实迁移、手册生成的统一 VLA 框架 | 6、7、15、25、26 |
| **生成式/流模型在策略学习中的提升** | 通过几何/分布差异指导、迭代结构、等变流匹配提升鲁棒性和采样效率 | 13、17、27 |
| **语言‑视觉‑规划的长时序决策** | 统一的视觉‑语言世界模型、从通用 VLA 到专精的长期高精度任务、失败推理与纠错、LLM 驱动的代码生成 | 8、16、21、24 |
| **高效强化学习与快速模拟‑真实** | 只用 15 min 完成全身 humanoid 行走、利用特权传感器加速主动感知学习 | 1、23 |
| **自动驾驶闭环学习** | 使用策略自身 rollout 进行监督微调，显著降低 covariate shift | 22 |
| **安全可达性与障碍规避** | 基于物理感知的 PINN‑HJR、动态 GP‑CBF | 12、19 |

> **总体观察**  
> - **主动感知** 与 **安全感知** 成为两大交叉热点：机器人在部分可观测或动态障碍环境中，需要主动规划信息采集，同时保证安全约束。  
> - **跨模态、跨形态** 的数据驱动方法迅速成熟：从新建数据集（RoboLoc、AgriLiRa4D）到统一校准框架（L2M‑Calib），再到跨平台抓取基准（CEGB），为多机器人协同与通用感知提供了统一评测基准。  
> - **Foundation Model + Modality Augmentation**（如 M³A、Modality‑augmented fine‑tuning）显示出在**材料通用**、**跨形态迁移**以及**少量真实数据**场景下的强大提升潜力。  
> - **生成式/流模型** 的核心价值被重新定位：并非单纯捕捉多模态动作分布，而是 **迭代结构** 与 **几何约束**（DiG‑Flow、EfficientFlow、Much Ado About Noising）带来显著的数据与推理效率提升。  
> - **语言模型与 VLA** 的结合继续向**长时序推理、故障诊断、代码自纠**方向扩展，形成了从“语言指令–计划–执行”一体化的闭环体系（NavForesee、GR‑RL、Guardian、LLM‑Driven code generation）。  

下面对每一热点方向进行细致梳理，兼顾共性总结与单篇亮点。

---

## 2. 代表性工作  

### 2.1 主动感知与信息采集  

| 论文 | 核心贡献 | 方法特点 | 任务/实验 |
|------|----------|----------|-----------|
| **[1] Real‑World Reinforcement Learning of Active Perception Behaviors** | 首个在真实机器人上通过 **特权传感器**（privileged sensors）学习主动感知的系统。提出 **Asymmetric Advantage Weighted Regression (AAWR)**，利用少量演示和粗糙初始化快速产生信息采集行为。 | - 训练时使用特权值函数估计目标策略的优势<br>- 从 sub‑optimal demonstrations 启动<br>- 可在 8 种操作任务、3 台机器人上显著提升成功率 | 8 种操作任务（抓取、插入等）在严重部分可观测条件下完成 |
| **[4] Visibility‑aware Cooperative Aerial Tracking with Decentralized LiDAR‑based Swarms** | 首次在 **LiDAR 群体** 中实现 **遮挡感知** 与 **多方位追踪** 的协同规划。提出 **Spherical Signed Distance Field (SSDF)** 表示 3‑D 遮挡，结合 **电场‑式分布** 实现互不遮挡的群体编队。 | - 实时 onboard SSDF 更新<br>- 通用 FOV 对齐代价支持异构 LiDAR<br>- 层次化规划：kinodynamic 前端 + SE(3) 后端优化 | 实地户外实验：追踪高速无人机、行人，保持高可视率 |
| **[5] Discovering Self‑Protective Falling Policy for Humanoid Robot via Deep Reinforcement Learning** | 通过 **Deep RL + Curriculum Learning** 自动发现机器人在跌倒时的自保姿态，提出 “三角结构” 可显著降低冲击。 | - 设计专用 reward 鼓励结构形成<br>- 多场景 curriculum 稳定学习 | 在仿真与真实 humanoid（Unitree）平台上验证，跌倒伤害显著降低 |
| **[12] Dynamic Log‑Gaussian Process Control Barrier Function (DLGP‑CBF)** | 将 **Gaussian Process** 与 **Control Barrier Function** 融合，提供 **运动预测** 的安全约束，适用于动态障碍。采用对数变换提升稀疏数据区域的光滑性。 | - 实时在线 GP 估计障碍位置+速度<br>- 安全约束直接纳入控制优化 | 仿真动态障碍场景，安全距离提升、轨迹更平滑 |
| **[20] Real‑World Robot Control by Deep Active Inference With a Temporally Hierarchical World Model** | 将 **深度主动推理** 与 **多时尺度世界模型** 结合，用向量量化抽象动作降低搜索成本，实现同时具备**探索** 与 **目标导向** 的行为。 | - 慢速/快速状态分层<br>- 抽象动作通过 VQ‑KD 压缩<br>- 抽象世界模型用于低成本动作选择 | 实物操作任务（堆叠、插入），成功率高，能在不确定环境中自发探索 |

**共性**：  
- **特权/额外感知**（AAWR、SSDF）或 **对未来的显式预测**（DLGP‑CBF、NeuroHJR）被用于补偿部分可观测性。  
- **层次化/分层** 结构（AAWR 的优势回归、DLGP‑CBF 的障碍模型、主动推理的慢/快层）是提升实时性的核心手段。  
- **真实系统验证**（8 项任务、空中追踪、真实跌倒、实际机器人）证明方法已进入实用阶段。

### 2.2 多模态感知、标定与数据集  

| 论文 | 贡献 | 方法/数据 | 适用场景 |
|------|------|----------|----------|
| **[2] RoboLoc** | 首个 **室内‑室外融合** 的点云定位基准，提供 **楼层转换** 与 **高程变化** 场景。 | 真实机器人轨迹、LiDAR 点云、跨域场景 | 评估点‑、体素‑、BEV‑模型的跨域泛化 |
| **[9] L2M‑Calib** | **一键式** LiDAR 与 **多磁传感器** 联合标定框架，联合估计外参与磁传感器畸变。 | Gauss‑Newton 迭代 + 加权 RRTLS | AGV、室外移动平台在磁场不均环境下的感知融合 |
| **[14] AgriLiRa4D** | 多传感 UAV 数据集（3D LiDAR + 4D Radar + IMU）覆盖 **平原、丘陵、梯田** 农田，提供 **FINS‑RTK** 高精度轨迹。 | 完整标定、六类场景 | 农业 SLAM、低纹理作物、动态植被挑战 |
| **[18] Is Image‑based Object Pose Estimation Ready to Support Grasping?** | 系统评估单目 6‑DoF 物体姿态估计在真实抓取中的有效性，使用 **BOP** 子集及物理仿真评测 | 五种开源估计器对比 | 检验单目姿态估计能否取代 RGB‑D 方案 |
| **[28] ReGlove** | 将 **低成本气动康复手套** 与 **腕部摄像头** 结合，实现基于 YOLO 的 **视觉导向抓取**，实现 ADL 辅助。 | YOLO‑based 分类 + Raspberry Pi 5 推理 | 上肢功能障碍者、成本‑敏感的康复/助残场景 |

**共性**：  
- **跨模态**（LiDAR‑磁、LiDAR‑Radar‑IMU、视觉‑气动）在 **标定** 与 **感知鲁棒性** 上得到持续关注。  
- **数据集** 侧重 **真实环境、跨域切换**（RoboLoc、AgriLiRa4D）以及 **低成本部署**（ReGlove），为后续算法提供了更真实的评测平台。  

### 2.3 硬件平台与跨形态基准  

| 论文 | 创新硬件 | 实验验证 | 关键指标 |
|------|----------|----------|----------|
| **[3] COMET** | 双螺距 **dual‑swashplate** 共轴双旋翼 AAV，提升 **效率 + 机动性**。 | 桌面基准测试、负载变动飞行、轨迹跟踪 | 与单螺距对比，航时提升、追踪误差降低 |
| **[10] Cross‑Embodiment Gripper Benchmark (CEGB)** | 将 **YCB/NIST** 评测扩展至 **跨平台转移时间、能耗、payload 适配**。提供轻量自锁抓手示例。 | 多平台实验（工业臂、协作臂、无人机） | 转移时间≈17.6 s、持握能耗≈1.5 J/10 s、成功率>90% |
| **[28] ReGlove** | 商业气动康复手套 + **腕部摄像头** + 边缘计算（Raspberry Pi 5），实现 **视觉驱动的 ADL 辅助**。 | YCB 抓取、27 项 ADL 任务 | 抓取分类准确率 96.73%，端到端延迟 < 40 ms |

**亮点**：  
- **平台互操作性** 成为评价新硬件的重要维度（CEGB、ReGlove）。  
- **双螺距机制** 为提升共轴系统的 **气动/能效** 提供了机械创新路径。  

### 2.4 基础模型微调、跨形态迁移与材料通用  

| 论文 | 目标 | 关键技术 | 实验结果 |
|------|------|----------|----------|
| **[6] Modality‑Augmented Fine‑Tuning** | 将 **foundation policies** 迁移至 **GR1（人形）** 与 **Unitree G1（四足）**。 | 添加 **二进制触碰**、**ZoeDepth** 深度、以及 **cuRobo** 规划&接触力** 多模态数据** | GR1 成功率 51→63%；G1 苹果装碗任务 0→94% |
| **[7] M³A Policy** | 通过 **光度重渲染** 将单次演示扩展为多材料视觉‑动作对。 | 物理光传输模型 → **Photometric Re‑rendering**，生成 100+ 质感变体 | 三个真实任务成功率提升 58.03%，跨材料泛化显著 |
| **[15] IGen** | 从 **开放世界图片** 自动生成 **视觉‑动作** 数据对，用于大规模政策训练。 | 3D 场景恢复 → VLM 生成高层计划 → SE(3) 端点位姿 → 渲染序列 | 只用 IGen 数据训练的政策在真实任务上表现等同于真实采集数据 |
| **[25] Learning Dexterous Manipulation Skills from Imperfect Simulations** | 结合 **简化仿真** + **真实示教** + **触觉 BC**，实现螺栓拧紧等高精度抓取。 | 1) RL 在简化模型上学到手指步态 2) 真实遥控收集触觉示例 3) BC 融合触觉 | 对未见形状的螺丝和螺母，任务进度比直接 sim‑to‑real 高出约 30% |
| **[26] ManualVLA** | 统一 **手册生成 + 动作执行** 的 VLA 框架，解决长时序任务的“what‑to‑how”。 | **Mixture‑of‑Transformers** + **ManualCoT**（图文+位置提示） + 3D Gaussian Splatting 自动生成手册 | LEGO 组装、物
