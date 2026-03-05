# 2026-02-27 · cs.RO · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑27 cs.RO 当日研究动态报告  

**总览**  
本日共收录 34 篇机器人（Robotics）领域的最新论文，围绕 **空中机器人、视觉‑语言‑动作（VLA）与安全规划、接触式感知、软体气动驱动、人形高动态控制、多智能体协作、强化学习、感知/状态估计以及人机交互/遥操作** 等九大热点展开。多数工作在 **系统级集成、跨模态融合、数据高效利用和安全可验证** 方面取得突破，呈现以下趋势：

1. **从硬件可塑性向软件可塑性转移**——通过可变形机构、可调频率控制或神经 ODE 等软硬件协同设计，提升机器人在复杂、受限环境中的适应性。  
2. **“感知‑决策‑执行”闭环逐层细化**——利用高频触觉、视觉、力/扭矩信号以及大语言模型（LLM）记忆缓存，实现从宏观规划到微观反馈的多频率、异步控制。  
3. **安全性由后验验证转向前验可证明**——控制屏障函数（CBF）、层次安全过滤、模糊 CBF 与形式化验证相结合，提供对 LLM 输出、动作规划甚至多智能体交互的安全保证。  
4. **跨任务、跨域可迁移的学习框架**——通过 4D 时空表征、事件知识图、图检索增强、逆向强化学习等手段，显著提升模型在未见场景、长时段任务中的泛化。  

下面按上述热点划分，逐类概括每篇论文的核心贡献、技术要点、实验任务与关键评估结果，并指出各工作之间的共性与差异。

---  

## 1️⃣ 空中机器人与 UAV 决策/控制  

| # | 论文 | 关键贡献 | 方法/技术要点 | 任务/实验 | 关键指标 |
|---|------|----------|----------------|-----------|----------|
| **1** | **Tilt‑X: Enabling Compliant Aerial Manipulation through a Tiltable‑Extensible Continuum Manipulator** | 首个具 **倾斜+伸缩+连续体** 三段式的空中机械臂，实现 **0°‑90° 平面姿态** 与 **75 mm** 最大伸展，显著降低螺旋桨下洗流影响。 | 机械结构：倾斜机构 + 伸缩级 + 线驱动连续体；建立 **完整的几何/运动学模型**；通过 **飞行演示** 验证姿态稳定性。 | 端执行器在有/无螺旋桨下洗流两种工况下的定位误差比较。 | 端执行器在离开螺旋桨干扰区后姿态误差 < 2 cm；工作空间体积提升约 2×。 |
| **10** | **SAGE‑LLM: Towards Safe and Generalizable LLM Controller with Fuzzy‑CBF Verification and Graph‑Structured Knowledge Retrieval for UAV Decision** | 将 **大语言模型** 与 **模糊控制屏障函数（CBF）** 结合，提供 **形式化安全认证** 与 **图结构检索** 的两层决策框架。 | 1）**模糊 CBF** 对 LLM 生成的高层动作进行安全筛选；2）**星形层次图检索** 根据场景自动扩展知识库；3）在 **追捕‑逃逸** 场景中实现 **零在线微调**。 | 3 种未知障碍与突发威胁的 UAV 追捕‑逃逸任务。 | 安全率提升至 96%（对比基线 82%），成功率提升 4.13%；无在线训练。 |
| **12** | **Acceleration‑Based Control of Fixed‑Wing UAVs for Guidance Applications** | 提出 **加速度层外环** 将 **加速度指令映射为姿态率 + 推力**，兼容 PX4 / APM 主流 autopilot。 | 正常化 **法向加速度 → Roll/Pitch 速率**（小角近似），**切向加速度 → 能量‑推力映射**（经验曲线，免建模）。 | 在 VTOL 固定翼平台上实现 **比例导航**，验证 **加速度追踪误差** 与 **航迹跟踪**。 | 法向/切向加速度跟踪误差 < 0.12 g；航迹偏差 < 5 m。 |
| **22** | **Autonomous Inspection of Power Line Insulators with UAV on an Unmapped Transmission Tower** | **无地图** 在线检测、定位 **输电塔绝缘子**，融合 **摄像头+LiDAR** 与多种点云聚类（DBSCAN/RANSAC/PCA）方法。 | 1）CNN 检测绝缘子；2）将 LiDAR 点投影到检测框内；3）多算法组合实现 **一次飞行完成全塔检查**。 | 仿真与实机飞行对比 **单次 vs 双次** 检查方案。 | 单次方案节省 24% 检查时间；水平/垂直定位误差均 < 0.17 m，方差降低 10 倍。 |
| **32** | **Geometric Look‑Angle Shaping Strategy for Enclosed Inspection (GLASS)** | 为 **封闭空间 UAV 检查** 设计 **几何视角整形** 控制律，确保视角随路径平滑、无奇点，提供 **收敛时间解析表达式**。 | 采用 **tanh‑型平滑函数** 在极坐标框架中调节视角；加入 **转弯速率约束**；通过 **Lyapunov 稳定性分析** 证明全局收敛。 | 6‑DOF 高保真仿真：进入窄通道、环形检查。 | 视角误差 ≤ 0.5°，路径跟踪误差 ≤ 0.2 m；对比传统视角控制误差提升 3‑5 倍。 |

**共性与亮点**  
- **多层次控制**：Tilt‑X 关注 **硬件姿态可调**，SAGE‑LLM 与 Acceleration‑Based Control 则在 **决策层面** 引入安全与动力学映射；GLASS 与 Power‑Line 检查聚焦 **感知‑控制闭环** 的几何约束。  
- **安全与鲁棒**：SAGE‑LLM 的 **模糊 CBF** 与 Tilt‑X 的 **工作空间避开下洗流** 均体现了对 **外部扰动**（碰撞、气流）的防护。  
- **实际演示**：六篇工作均提供 **真实平台飞行**（多为多旋翼或固定翼）或 **高保真仿真**，实现 “从实验室到野外” 的跨域验证。  

---  

## 2️⃣ 视觉‑语言‑动作（VLA）与安全/高效规划  

| # | 论文 | 关键贡献 | 方法/技术要点 | 任务/实验 | 关键指标 |
|---|------|----------|----------------|-----------|----------|
| **2** | **VCA: Vision‑Click‑Action Framework** | 用 **点击式视觉选择** 替代自然语言指令，降低语言歧义与认知负担。 | 预训练 **Segment Anything Model (SAM)** 进行实例分割；用户在 2D 视图中点击目标 → 自动生成 **对象 ID** → 发送至机器人执行。 | 真实桌面/仓库场景的 **实例级抓取与放置**。 | 成功率 92%（对比基线 78%），指令响应时间 ↓ 45%。 |
| **5** | **FAVLA: A Force‑Adaptive Fast‑Slow VLA model for Contact‑Rich Robotic Manipulation** | 将 **感知频率差异** 明确拆分：**慢速 VLM** 负责规划；**高速 AE** 负责基于实时力/扭矩闭环。 | 1）VLM 低频生成 **潜在动作+力变化预测**；2）AE 高频（可变）执行并 **注入力特征**（force adapter）至多层网络；3）依据 VLM 预测的力变化自适应调节 AE 频率。 | 典型 **插销、滑动、抓取** 接触丰富任务。 | 成功率提升 14%（基线 68%→82%），力误差 ↓ 30%。 |
| **11** | **StemVLA: An Open‑Source Vision‑Language‑Action Model with Future 3D Spatial Geometry Knowledge and 4D Historical Representation** | 首次在 VLA 中加入 **“未来 3D 空间预测”** 与 **“4D 历史时空表征”**，实现长时程空间推理。 | - 3D 预测网络（生成未来场景点云/几何）； - 视频‑Transformer (VideoFormer) 提取 **历史 3D 表征**； - 融合 2D、3D‑预测、4D‑历史于统一解码器。 | CALVIN‑ABC‑D 基准（长序列任务）。 | 序列长度提升 28%（基准 8 步→10.2 步），成功率 ↑ 9%。 |
| **26** | **Robust Skills, Brittle Grounding: Diagnosing Restricted Generalization in Vision‑Language Action Policies via Multi‑Object Picking** | 提出 **渐进式随机放置** 实验，评估 VLA 对 **语言‑对象关联** 的泛化极限。 | 使用 **SmolVLA 与 π₀.₅** 两种代表性模型；从 “固定位置‑对象配对” → “全工作空间随机化” → “跨配对评估”。 | 多对象抓取实验（20 物体，10 × 10 cm 工作区）。 | 在全随机环境中，仅 **原始抓取** 成功率 37%（相对 84%），但 **指令解读成功率** 仍 > 70%。 |
| **30** | **SafeGen‑LLM: Enhancing Safety Generalization in Task Planning for Robotic Systems** | 通过 **两阶段微调**（SFT + GRPO）让 LLM 在 **PDDL3** 多域任务上学习 **安全约束**，并用 **奖励机器** 引导安全对齐。 | 1）构造包含安全约束的 **多域 PDDL3** 基准；2）SFT 学习语义/语法；3）GRPO 结合 **形式化验证奖励** 与 **Curriculum**。 | 多域规划（搬运、搬运‑路径、装配等） | 相比基线（GPT‑4‑PDDL）安全合规率提升 22%，整体任务成功率 ↑ 15%。 |
| **3** | **KEEP: A KV‑Cache‑Centric Memory Management System for Efficient Embodied Planning** | 将 **KV‑Cache** 直接用于 LLM 的 **记忆体**，通过 **静‑动混合记忆分组、跨组多跳重建、层均衡加载** 三大机制显著降低推理延迟。 | - 静‑动记忆构造：把长期/短期记忆分层； - 多跳重建：针对跨组交叉注意力迭代重算； - 层均衡加载：避免上层 KV 缓存饱和。 | **ALFRED** （嵌入式任务） | 推理速度提升 2.68×，TTFT 降至 0.52 s；成功率 +4.13%（对比 CacheBlend）。 |
| **20** | **Enhancing Vision‑Language Navigation with Multimodal Event Knowledge from Real‑World Indoor Tour Videos** | 构建 **YE‑KG**（86k 节点、83k 边）的大规模 **时空事件知识图**，并通过 **Coarse‑to‑Fine Hierarchical Retrieval** 将其注入 VLN 模型。 | - 利用 **LLaVA / GPT‑4** 将视频转化为 **语义‑动作‑效果三元组**； - 检索层级：宏观‑细粒度事件 → 融合至视觉特征。 | REVERIE、R2R、R2R‑CE 三套基准 | 成功率 ↑ 6%（R2R），SPL ↑ 5%；检索时间 < 30 ms。 |

**共性与亮点**  
- **频率解耦**：FAVLA 与 VCA 将 **用户交互频率**（点击/语言）与 **传感器反馈频率** 明确分层，提升响应速度与鲁棒性。  
- **安全可验证**：SafeGen‑LLM、SAGE‑LLM、Layered Safety（见第 6）在策略层提供 **形式化安全约束**（CBF、PDDL‑安全约束），是 VLA 向 **安全机器人** 迁移的关键路径。  
- **记忆/知识的结构化**：KEEP、YE‑KG 与 StemVLA 均通过 **结构化记忆或知识图** 把过去/外部信息映射为可检索的 **KV‑Cache
