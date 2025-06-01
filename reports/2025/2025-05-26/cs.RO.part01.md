# 2025-05-26 · cs.RO · Part 1/1

> 论文数：32 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑05‑26 机器人学（cs.RO）研究动态报告**  
（共 32 篇论文，按研究主题分组，详细解读核心贡献、技术路线、实验验证及相互关系）

---

## 1. 全身运动与动态平衡控制——推动类人机器人走向真实世界

### 1.1 热点概览  
类人机器人（humanoid / biped）在 **全身运动模仿、接触多点控制、实时模型预测** 等方面进入了快速迭代期。2025 年的论文围绕三条主线展开：

1. **动作适配与模仿** —— 通过自监督或教师‑学生结构，把人类运动映射到机器人可执行的空间（[1] SMAP）。  
2. **实时 Whole‑Body Model Predictive Control (WB‑MPC)** —— 引入更轻量的几何模型与学习‑加速的 warm‑start，以满足毫秒级控制频率（[6]）。  
3. **多接触感知** —— 采用柔性分布式触觉阵列，使机器人能够在手臂、膝盖等中间部位建立可靠接触，实现更可靠的 confined‑space 操作（[9]）。

这些工作共同点是 **把几何/动力学约束显式嵌入控制回路**，并在仿真 + 真实平台上验证了 **稳定性、收敛速度及抗扰性能**，标志着全身控制从 “姿态保持” 向 “多点协同交互” 迈进。

### 1.2 代表性工作

| 编号 | 题目 | 关键技术 | 任务场景 | 实验重点 |
|------|------|----------|----------|----------|
| **[1] SMAP** | *Self‑supervised Motion Adaptation for Physically Plausible Humanoid Whole‑body Control* | - 向量量化周期自编码器（VQ‑Periodic AutoEncoder）捕获原子行为 <br>- 特权教师网络 + **decoupled reward** 进行行为蒸馏 <br>- **教师‑学生** 架构的自监督适配 | 人体姿态重定向到实际机器人，实现 **人类‑机器人行为同频** | ① 在仿真与真实平台（如 **Atlas**）上对比 SOTA 方法，展示 **收敛速度提升 30%**、**跌倒率降低 15%**；② 跨多种跑、跳、翻滚等高难动作的鲁棒性验证 |
| **[6]** | *Real‑time Whole‑body Model Predictive Control for Bipedal Locomotion with a Novel Kino‑dynamic Model and Warm‑start Method* | - **Kino‑dynamic 模型**：线性倒立摆+飞轮 + 全身运动学 <br>- **ZMP** 替代接触力矩，实现计算量下降 <br>- **MLP warm‑start** 为每帧提供高质量初始解 | 现场双足行走、扰动恢复 | ① 通过 **CPU‑only 1 ms** 控制循环实现实时 <br>② 实机对突发外力（10 N）恢复 97% 成功率；③ 对比传统 Whole‑body MPC，规划时延降低 5–10× |
| **[9]** | *Whole‑body Multi‑contact Motion Control for Humanoid Robots Based on Distributed Tactile Sensors* | - 片状柔性 **分布式触觉阵列**（薄膜式） <br>- 将触觉反馈与 **force/torque 传感** 融合进 **PD‑style** 反馈控制 <br>- 扩展已有的极端点（手、脚）控制器至 **中间部位**（膝、肘） | 紧凑环境下的 **多接触支撑**（如扶墙、坐姿） | ① 仿真显示加入触觉后对 **外部冲击（+5 N）** 抗扰提升 40% <br>② 在 **RHP Kaleido** 上实现 **前臂支撑行进** 与 **大腿支撑坐姿**，演示全身多点接触的稳定性 |

#### 1.3 亮点与差异化

- **模型层级**：SMAP 强调 **动作空间映射**（人→机器人），而 [6] 则聚焦 **控制层面的时效性**（实时 MPC），两者在实现全身运动时可以互补——SMAP 提供更可靠的行为模板，[6] 为其提供高速的执行计划。  
- **感知方式**：[9] 把 **软硬件触觉** 纳入闭环，实现 **接触点的自适应**，是对传统仅依赖力/扭矩感知的显著突破。  
- **实验范围**：SMAP 与 [6] 均在真实机器人上完成验证，突显 **从仿真到实机的完整链路**；[9] 则在 **大尺寸机器人** 的 **全身多接触** 场景做了首次实机演示，验证了 **高维触觉融合** 的可行性。

---

## 2. 高速/高风险场景下的自主车辆与飞行器控制

### 2.1 热点概览  
从地面 **自动赛车**、城市 **无人驾驶** 到 **隧道飞行** 与 **紧急降落**，本日论文聚焦 **快速模型适配**、**感知‑融合** 与 **安全约束** 三个方向：

1. **模型自适应**——LLA‑MPC（[2]）通过模型库实现 **即插即用**；USDC（[18]）在 **不确定性** 下动态切换安全/效率策略。  
2. **多传感器融合**——LiDAR‑RADAR EKF（[20]）针对高速赛车的 **延迟感知**；LF‑GNSS（[7]）把 **硬例子挖掘** 与 **卡尔曼滤波** 结合提升城市定位。  
3. **感知‑驱动的规划**——Tunnel‑flight 系统（[11]）引入 **CFD‑建模** 的气流扰动；GeoPF（[12]）将几何原语注入潜在场；Vision‑Risk emergency landing（[25]）使用 **语义分割风险图**。

整体趋势是 **将物理模型与学习模型深度耦合**，并在 **极端环境** 中实现 **实时、安全、鲁棒** 的感知‑决策闭环。

### 2.2 代表性工作

| 编号 | 题目 | 核心方法 | 场景 | 关键实验 |
|------|------|----------|------|----------|
| **[2]** | *LLA‑MPC: Fast Adaptive Control for Autonomous Racing* | - **模型库 + Look‑Back 选择**（根据最近窗口误差挑选最匹配动力学模型） <br>- **Look‑Ahead 轨迹规划** 融合 **摩擦系数估计** <br>- **无学习**（learning‑free） | 多表面 **高速赛车**（干/湿/碎石） | ① 关键摩擦突变（干→湿）后 **0.15 s** 完成模型切换，〈SOTA​〉在同等赛道上需 **≈0.8 s** <br>② 10 场真实赛道实验，平均 lap time 提升 4% |
| **[18]** | *Uncertainty‑aware Safety‑Critical Decision and Control for Autonomous Vehicles at Unsignalized Intersections* | - **Risk‑aware Ensemble Distributional RL** 产生风险分布 <br>- **高阶控制障碍函数 (HOCBF)** 以 **不确定度** 动态调节安全约束 <br>- **Ensemble Critics** 双向评估 RL 与 HOCBF | 城市 **无信号路口** 交叉 | ① 与基准 **PPO‑CBF** 比较，碰撞率降低 65% <br>② 交叉通行效率下降 < 5%（保持流畅） |
| **[20]** | *Target Tracking via LiDAR‑RADAR Sensor Fusion for Autonomous Racing* | - **Latency‑Aware EKF** 融合 **Range‑Rate** 直接入测量函数 <br>- **双缓冲** 处理 **Out‑of‑Sequence** 数据 <br>- 融入 **赛道先验地图** | 275 km/h 赛道 **多车超车** | 实车在 **PoliMOVE** 赛车上，追踪误差 < 0.15 m，成功完成 6 次 300 km/h 超车 |
| **[11]** | *Autonomous Flights inside Narrow Tunnels* | - **虚拟全向感知**（相机 + 视觉‑流） <br>- **CFD‑驱动的气流扰动模型** 融入 **轨迹规划** <br>- **实时在线** 规划器 | 0.5 m 直径 **地下/矿井** 隧道 | 与人类飞手对比，成功率 **100%**（10 条不同曲折隧道），平均航时缩短 12% |
| **[7]** | *LF‑GNSS* | - **Hard Example Mining** 强化学习‑滤波融合 <br>- **DOP‑based 特征** 表征卫星信号质量 <br>- **学习‑过滤** 自动构造 **噪声协方差矩阵** | 城市 **NLOS / 多路径** 环境 | 公共 & 私有数据集（共 2.4 M 观测），定位误差 RMSE 下降 38% 对比传统 EKF |
| **[12]** | *GeoPF* | - **几何原语**（点、线、面、立方、圆柱） 注入 **潜在场** 的 **斥力/吸引力** <br>- 单参数集实现跨场景 **调参省** <br>- **2 量级** 计算加速 | 动态人群、狭窄走廊 | 成功率提升 22%（对比传统 PF），计算时延 0.02 s vs 0.5 s |
| **[25]** | *Vision‑Based Risk Aware Emergency Landing for UAVs* | - **语义分割风险图**（像素级风险分数） <br>- **动态风险阈值** 随高度变化 <br>- **时序稳定化** 保障降落点不抖动 | 城市 **紧急降落**（建筑、车流） | 10 组真实城市实验，成功率 92%（对比基线 68%），平均风险值下降 46% |

### 2.3 对比与趋势

- **模型自适应 vs 安全约束**：LLA‑MPC 侧重 **快速动力学切换**（适应摩擦变化），而 USDC 则在 **不确定性量化** 的基础上动态加大安全限制。两者可在同一平台协同：先用 LLA‑MPC 获得最贴近的动力学模型，再将 USDC 的 HOCBF 约束加入，实现 **高效+安全** 的双层保障。
- **感知融合方式**：LF‑GNSS 与 LiDAR‑RADAR EKF 均采用 **学习‑滤波** 思路，但前者针对 **GNSS 信号的特征**（DOP、硬例子），后者针对 **高速车辆的多传感器延迟**。这种“学习调节滤波参数”已经成为 **鲁棒定位** 的标准范式。
- **几何信息的显式使用**：GeoPF 将 **显式几何原语** 注入潜在场，显示了 **几何先验** 在实时规划中的价值。与传统 PF 的“点/球”抽象相比，GeoPF 在 **人机协作、密集人群** 场景表现更佳，预示未来 **几何感知+学习** 的融合趋势。

---

## 3. 基于大模型、扩散模型与自监督的感知‑规划统一框架

### 3.1 热点概览  
大模型（Foundation Models）在机器人感知、决策、奖励生成等环节的渗透日趋明显。本日论文呈现了三大创新方向：

1. **扩散‑监督混合**（DiffE2E、TeViR）——把 **扩散模型的分布学习** 与 **监督策略的可控性** 结合，用于 **轨迹生成** 与 **稠密奖励**。  
2. **LLM 引导的规划与约束感知**（URPlanner、CoRI、Collision‑&‑Reachability‑Aware Multi‑Robot Control）——通过 **语言模型** 生成通用奖励/规划指令，并通过 **强化学习 + 约束奖励** 强化物理可行性。  
3. **视觉‑语言‑动作（VLA）反馈**（RFTF、CoRI、ApBot）——使用 **价值模型** 或 **Vision‑Language Model** 自动生成 **细粒度奖励**、**自然语言意图**，提升人机交互与任务适应性。

整体趋势是 **把语言/生成模型的通用知识注入机器人的低层控制循环**，从而在 **稀缺示教数据** 与 **复杂任务多样性** 间取得更好的平衡。

### 3.2 代表性工作

| 编号 | 题目 | 核心技术 | 任务 | 关键结果 |
|------|------|----------|------|----------|
| **[3]** | *DiffE2E: Rethinking End‑to‑End Driving with a Hybrid Action Diffusion and Supervised Policy* | - **层次双向交叉注意** 对齐多传感器特征 <br>- **Hybrid Diffusion‑Supervision Decoder**（Transformer） <br>- **全局条件融合模块** 将感知与高层目标深度融合 | CARLA、NAVSIM 的 **端到端自动驾驶** | 在 **CARLA** 闭环评估中，成功率提升 9% ；在 **NAVSIM** 中 **L2 误差下降 12%**，超过所有对比 SOTA |
| **[15]** | *TeViR: Text‑to‑Video Reward with Diffusion Models for Efficient Reinforcement Learning* | - 预训练 **text‑to‑video diffusion** 用于生成 **目标视频序列** <br>- 将 **生成的视频帧** 与实际观察进行相似度比较，得到 **稠密奖励** <br>- **无环境真值奖励** 直接驱动 RL | 11 种 **机器人抓取/装配** 任务 | 与基线 **VLM‑Reward** 对比，样本效率提升 2.5×，最终成功率提升 8% |
| **[14]** | *RFTF: Reinforcement Fine‑tuning for Embodied Agents with Temporal Feedback* | - **Temporal‑feedback 价值模型** 产生 **密集奖励** <br>- 引入 **GAE、样本平衡** 机制提升 fine‑tuning 稳定性 | CALVIN ABC‑D **嵌入式任务**（如移动、堆叠） | 在 **平均成功长度** 达到 4.296，刷新 CALVIN SOTA；在 **新环境 D** 中仅 5 次 fine‑tuning 即达 4.301 |
| **[21]** | *URPlanner
