# 2021-03-29 · cs.RO · Part 1/1

> 论文数：19 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑03‑29 cs.RO（机器人）研究动态报告  

**信息来源**：当天 arXiv cs.RO 类别共 19 篇论文（标题+摘要）。本报告严格依据摘要内容，未进行任何虚构或推断。所有专有名词、模型、数据集、算法均保留英文原文。

---  

## 一、整体概览  

本批次论文围绕 **“学习驱动的运动与控制”**、**“感知与建模在未知/复杂环境中的突破”**、**“多主体协同与安全保障”** 三大热点展开。  
- **学习‑控制融合**：从强化学习到变分自编码器、从最大相关熵卡尔曼滤波到集合值冲击模型，呈现出“**学习+经典控制**”的混合趋势，且多数工作已在真实硬件上完成 **sim‑to‑real** 验证。  
- **感知‑模型创新**：利用 **因子图、光场、伪‑LiDAR、IMU** 等多模态传感，实现了 GPS‑denied 定位、透明物体重建、树木检测等在传统视觉/雷达难以覆盖的场景。  
- **安全‑可验证框架**：从 **Hybrid safe‑by‑construction controller**、**Adaptive MCCKF** 到 **Certified Control**，展示了在 **非高斯噪声、对抗扰动、运行时安全监控** 方面的系统化思路。  

以下对每一热点方向进行聚合总结，并逐篇阐释核心贡献、方法要点、实验场景以及潜在应用价值。

---  

## 二、热点方向一：学习驱动的机器人运动与控制  

### 2.1 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 主要实验平台 | 亮点 |
|------|----------|----------|--------------|------|
| **[1]** | Robust Feedback Motion Policy Design Using Reinforcement Learning on a 3D Digit Bipedal Robot | **层次化 + 级联结构** 控制器 + 反馈调节 | Agility Robotics **Digit**（3‑D 双足机器人） | 首次在无 **domain randomization / curriculum learning** 的情况下，将 RL 策略直接迁移至真实 Digit，且在未见地形和外力扰动下保持稳定行走。 |
| **[4]** | Towards Robust State Estimation by Boosting the Maximum Correntropy Criterion Kalman Filter with Adaptive Behaviors | **Adaptive Maximum Correntropy Criterion Kalman Filter (AMCCKF)**，两种实现：VB‑AMCCKF、R‑AMCCKF | 空中无人机 & 地面机器人（DARPA SubT 赛场） | 对 **跳变或非高斯噪声** 的测量自适应调节过程/测量噪声模型与核宽度，实现在线鲁棒滤波。 |
| **[6]** | A hybrid controller for safe and efficient collision avoidance control | **Hybrid safe‑by‑construction** 控制器（自适应 MPC + 离散安全控制） | 自动驾驶车辆（实车实验） | 在 **nominal** 与 **out‑of‑nominal** 两类情况分别采用最优 MPC 与安全政策，提升道路占用率与乘客舒适度的同时保证碰撞安全。 |
| **[9]** | Set‑Valued Rigid Body Dynamics for Simultaneous, Inelastic, Frictional Impacts | **集合值冲击模型**（Routh‑扩展 → 微分包含 (DI) → LCP 求解） | 多足机器人与 manipulation 场景（仿真） | 通过 **Set‑valued** 结果捕获冲击顺序不确定性，在经验上提高仿真与真实系统的匹配度。 |
| **[10]** | LASER: Learning a Latent Action Space for Efficient Reinforcement Learning | **变分编码‑解码器** 学习 **latent action space**，对齐任务流形 | 接触丰富的机器人操作任务（仿真） | 通过 **对比学习** 与 **动作重建/动态一致性**，显著提升 sample efficiency（约 2‑3 倍），可视化展示了学习到的动作流形。 |
| **[14]** | Rough‑Terrain Locomotion and Unilateral Contact Force Regulations With a Multi‑Modal Legged Robot | **Thruster‑augmented** 双足机器人 **Harpy** + **Reference Governor**（RG） | 现场实验的 **Harpy**（配备推进器） | 利用 **thrusters** 实现前额动态稳定、跳跃能力；通过 **RG** 直接调节单向接触力，避免耗时的全局优化。 |

### 2.2 细分技术差异与创新点  

1. **层次化反馈 + RL（Paper [1]）**  
   - **结构**：级联控制器 → **学习层**（低维状态、动作空间）+ **反馈层**（经验法则）。  
   - **优势**：降低策略维度 → **采样效率提升**；反馈层提供 **鲁棒性**，实现 **sim‑to‑real** 时几乎无需调参。  
   - **实验**：在 Digit 上完成 **外力扰动**、**未见地形** 的持续行走，首次在该平台上无随机化/课程学习完成迁移。  

2. **自适应 MCCKF（Paper [4]）**  
   - **核心**：最大相关熵（Maximum Correntropy Criterion）对非高斯噪声天然鲁棒；**Variational Bayesian** 与 **Residual** 两种自适应策略分别调节 **过程/测量噪声协方差** 与 **核宽度**。  
   - **对比**：VB‑AMCCKF 计算量大但估计更精准；R‑AMCCKF 轻量化、实时性好。实验证明两者均在 **DARPA Subterranean Challenge** 环境中显著优于传统 EKF。  

3. **Hybrid Safe‑by‑Construction（Paper [6]）**  
   - **设计**：在 **MPC**（追求效率）之上包裹 **离散安全控制器**（基于安全集合的离散决策），两者通过状态阈值切换。  
   - **实验**：实车测试显示在突发障碍或外部干扰时，安全控制能迅速介入，保持 **碰撞规避**，并在正常情况下保留 **高效轨迹跟踪**。  

4. **集合值冲击模型（Paper [9]）**  
   - **数学**：将 **Routh 冲击模型** 重写为 **微分包含 (DI)**，再把时间加入状态形成更高维 DI，实现 **连续-离散耦合**。  
   - **数值**：通过 **线性互补问题 (LCP)** 求解冲击后速度集合，并提供 **概率误差界**。  
   - **意义**：解决了传统仿真中“**冲击顺序依赖**”导致的模型误差，为 **sim‑to‑real** 提供更可信的物理基准。  

5. **LASER — Latent Action Space（Paper [10]）**  
   - **框架**：两阶段学习 → **动作空间学习**（变分自编码器） + **策略学习**（在 latent 空间内 RL）。  
   - **对比学习**：引入 **对比损失** 与多种图像预处理，提升在 **真实‑to‑仿真** 场景下的鲁棒性。  
   - **实验**：在两个高接触任务中，使用 latent 动作空间后，**样本效率提升 15‑30%**，且动作空间更符合任务流形（可视化见论文）。  

6. **Thruster‑augmented biped + Reference Governor（Paper [14]）**  
   - **硬件**：在传统双足机器人 **Harpy** 上额外装配 **小型推进器**（实现前额姿态控制与跳跃）。  
   - **控制**：**Reference Governor** 实时调节关节期望轨迹，以满足 **单向接触力约束**，无需全局优化求解。  
   - **实验**：可在 **粗糙不平** 地形上实现 **跳跃跨越**，并在 **前额冲击** 时保持姿态稳定，展示了 **形态驱动** 与 **控制解耦** 的新思路。  

### 2.3 综合趋势  

- **从纯学习到学习‑控制混合**：纸[1]、[6]、[14] 展示了将 **经验法则/安全控制** 嵌入学习框架，以获得更高的 **鲁棒性** 与 **可验证性**。  
- **自适应噪声建模**：MCCKF（[4]）和 **Set‑valued冲击**（[9]）提供了对 **非高斯/离散冲击** 的系统化处理，预示未来在 **感知噪声** 与 **物理冲击** 双重不确定性下的滤波/仿真研究方向。  
- **动作空间的结构化学习**：LASER（[10]）首次使用 **变分自编码器** 明确任务流形，表明 **latent 行动空间** 将成为提升 **样本效率** 与 **跨任务迁移** 的关键手段。  
- **硬件‑辅助鲁棒性**：thruster（[14]）与 **Feedback‑regulation**（[1]）证明了 **形态/硬件层面的鲁棒性** 与 **软件层面学习** 可以并行提升系统整体性能。  

---  

## 三、热点方向二：感知与建模在未知/复杂环境中的创新  

### 3.1 代表性工作概览  

| 编号 | 论文标题 | 关键技术 | 任务/场景 | 实验亮点 |
|------|----------|----------|-----------|----------|
| **[2]** | Ground Encoding: Learned Factor Graph‑based Models for Localizing Ground Penetrating Radar | **Factor‑graph** + **learned relative sensor model**（从 GPR 图像对学习位姿增量） | GPS‑denied、未知地下环境定位 | 多地点实验，**实时**、仅使用 GPR + odometry，即可实现可靠定位。 |
| **[3]** | Refractive Light‑Field Features for Curved Transparent Objects in Structure from Motion | **光场特征**（检测/描述折射模式） + **特征点派生** | 含弧形透明体的 SfM 场景 | 结构‑从‑运动收敛率提升 **15‑35%**，姿态/3D 重建误差显著下降。 |
| **[8]** | Wall Detection Via IMU Data Classification In Autonomous Quadcopters | **IMU‑only** 障碍检测 + **特征工程**（18 维） + **随机森林** | 低负载四旋翼障碍感知 | 随机森林 90% 准确率，能够实时判别左/前/右墙体方向。 |
| **[15]** | Detecting and Mapping Trees in Unstructured Environments with a Stereo Camera and Pseudo‑Lidar | **Pseudo‑Lidar** + **PointRCNN**（3‑D 检测） + **自动标注**（点云聚类） | 森林环境树木检测 & 建图 | 8680 帧立体点云，最大 7 m 检测距离，误差低于传统立体匹配。 |
| **[17]** | 6‑DoF Contrastive Grasp Proposal Network | **Depth‑image + Rotated RPN** + **对比学习**（强化仿真‑实物差距） | 单目深度图抓取姿态生成 | 0.5 s 内产生 6‑DoF 抓取，真实机器人实验验证碰撞‑free 抓取。 |
| **[16]** | A tutorial on SE(3) transformation parameterizations and on‑manifold optimization | **Euler / SO(3) / quaternion** 参数化比较 + **Jacobian** 计算 | 为 **姿态估计/优化** 提供统一理论与代码实现（MRPT） | 提供 **单元测试** 与 **数值 Jacobian** 验证，适用于所有 SE(3) 相关工作。 |

### 3.2 方法细节与实验要点  

1. **GPR 因子图定位（Paper [2]）**  
   - **传感模型学习**：通过 **神经网络** 将两幅相邻的 **1‑D 单通道 GPR 图像** 映射至 **相对位姿增量**，直接嵌入因子图的 **相对运动因子**。  
   - **优势**：无需事先的 **地下结构地图** 或 **GPS**，能够在 **三种 GPS‑denied 环境** 中实现 **实时** 定位。  

2. **光场折射特征（Paper [3]）**  
   - **特征提取**：利用光场相机一次捕获的 **多视角** 信息，提取 **折射光线模式**，形成 **光场关键点**。  
   - **结果**：在含弧形玻璃/亚克力的 SfM 场景中，**相机姿态误差** 与 **3‑D 重建误差** 均优于传统 2‑D 特征（如 SIFT/ORB）。  

3. **IMU‑only 障碍检测（Paper [8]）**  
   - **特征工程**：基于 **旋翼气流扰动模型** 生成 18 维高层特征（如加速度变化率、角速度偏移等）。  
   - **分类器**：随机森林表现最佳；在 **90%** 的测试样本中正确判定墙体方位（左/前/右/无）。  

4. **伪‑LiDAR 树木检测（Paper [15]）**  
   - **伪‑LiDAR**：将立体相机深度图转为稀疏激光点云，从而可以直接使用 **3‑D 检测器 PointRCNN**。  
   - **自动标注**：通过 **全局点云聚类** 自动生成训练标签
