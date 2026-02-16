# 2026-02-10 · cs.RO · Part 1/1

> 论文数：41 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑02‑10 cs.RO 每日研究动态报告  

**总览**：本日共收录 41 篇 cs.RO（机器人学）方向的最新 arXiv 论文，涵盖 **多模态（Vision‑Language‑Action, VLA） 长程任务、触觉感知与压缩、可验证安全控制、多人/多机器人协作规划、以及人机交互理论与系统** 四大热点。以下报告先按热点归类概括共性，再逐篇罗列核心贡献、技术要点、实验场景及意义，最后提出值得关注的研究趋势。

---

## 1. 热点方向概览

| 方向 | 代表性论文（数量） | 关键技术/方法 | 主要应用场景 |
|------|-------------------|---------------|--------------|
| **A. 长程任务的 VLA 与高层推理** | CAPER、Sci‑VLA、BagelVLA、VLA‑JEPA、ST4VLA、Hydra‑Nav、NavDreamer、AutoFly、RANT、RoboInter、TeleGate、TriPilot‑FF、Instruct2Act 等（≈15） | 结构化中间表示、层级 LTL 规划、LLM‑agentic 推理、残差流引导、空间‑时间视角、双模推理（语言+视觉） | 实验室科学实验、无人机/移动机器人自主导航、室内外 manipulation、多人协作探索 |
| **B. 触觉感知、数据压缩与表征学习** | AnyTouch 2、TaCo、UniVTAC、AnyTouch 2 ‑‑ ToucHD、AnyTouch 2 ‑‑ AnyTouch 2、RKO（偏好‑Diffusion） | 动态光学触觉数据层次、正交混合专家、正则化流、可压缩编码 (LLC/LL), 大规模仿真合成 | 细粒度接触识别、变形物体折叠、力感知抓取、机器人抓握/操作的实时闭环 |
| **C. 可验证/安全控制与鲁棒规划** | Certified Gradient‑Based Contact‑Rich Manipulation、Fast Motion Planning via Rectangular Corridors、Collision‑Free Sway‑Damping MPC、Adaptive Time Step Flow Matching、Solving Geodesic Equations with Composite Bernstein Polynomials、RANT、MR‑STORM、Learning Agile Quadrotor Flight、Decoupled MPPI‑Based Multi‑Arm Motion Planning | 可证明的可达集合、矩形走廊分解、控制屏障函数（CBF）、残差学习+ATS、流匹配自适应步数、贝塞尔多项式符号优化、分布式 MPPI | 高速/高负载操作（木材吊装、航拍、四旋翼、工业多臂）、复杂非线性约束、真实世界安全保障 |
| **D. 人机交互理论、因子与全身遥操作** | Disambiguating Anthropomorphism…、Humanoid Factors、TeleGate、TriPilot‑FF、Design and Evaluation of Assisted Programming Interface for Behavior Trees (BETR‑GUI) | 语义区分 (anthropomorphism vs anthropomimesis)、人因四柱框架、专家门控网络、足踏感知+激光雷达阻尼、AI‑辅助图形化 BT 编程 | 社交机器人设计、全身遥操作、机器人编程可达性、增强人机协作体验 |
| **E. 多机器人协同探索、任务分解与技能发现** | RANT、Diverse Skill Discovery for Quadruped Robots、Om‑OE (OMoE) skill discovery、RoboSubtaskNet、RoboInter、Fast Motion Planning, MR‑STORM、L​LM‑Grounded Dynamic Task Planning with Hierarchical Temporal Logic | 虚拟信息素、正交混合专家、子任务分割的 MS‑TCN+Fibonacci 膨胀、层级 LTL + ST‑RRT、多智能体 CBF + MARL 等 | 雨林探测、四足多技能学习、长时序子任务分割、协同搬运、道路合流/并线 |

> **总体趋势**：  
> 1. **“中间表征 + 语言/推理”** 成为破解 VLA 长程任务的主流思路；  
> 2. **可解释/可验证控制** 与 **数据驱动学习** 正在融合（如光滑动力学 + 可达集、CBF + MARL）；  
> 3. **触觉数据生态** 正快速成长，出现大规模层次化数据集（ToucHD）与统一压缩基准（TaCo）。  
> 4. **人机交互理论** 正在从模糊概念走向可操作化的设计原则（anthropomorphism/anthropomimesis 区分、Humanoid Factors 四柱模型）。

---

## 2. 代表性工作细分解析  

下面按上述四大方向，对每篇论文的 **核心贡献、技术亮点、实验验证** 进行逐条说明，力求完整呈现原文信息。

### 2.1 长程任务的 VLA 与高层推理  

| 编号 | 论文 | 核心贡献 | 方法特点 | 任务/实验 | 关键结果 |
|------|------|----------|----------|-----------|----------|
| **[2] CAPER** | 为科学实验设计 **Constrained And Procedural Reasoning** 框架。将任务层推理、子任务多模态 grounding、低层 RL 控制明确分层，避免让大语言模型直接决定空间动作。 | 1）任务层生成符合实验协议的动作序列；2）中层通过视觉‑语言‑动作多模态映射实现子任务；3）低层采用少量示教的强化学习，实现对物理不确定性的鲁棒适应。 | 科学实验工作流基准 + 长程操控数据集（公开） | 成功率与程序正确性提升 **≈30%**（低数据、长时序），显著降低执行时协议违背。 |
| **[5] Sci‑VLA** | **Agentic VLA Inference Plugin** 用 LLM 在推理阶段插入“转移动作”，解决 VLA 在组合原子任务时的分布差异。 | 插件仅在 **推理阶段** 介入，使用 LLM 生成缺失的过渡代码；不需要额外训练；可直接迁移至真实实验室。 | 3D 科学仪器场景（自建）+ 实际实验室迁移 | 原子任务成功率提升 **42%**；仿真↔真实均可工作。 |
| **[19] BagelVLA** | 首次在单一模型中 **交织语言规划、视觉预测与动作生成**。提出 **Residual Flow Guidance (RFG)**：在当前观测上做一次 denoising，提取预测视觉特征用于动作。 | 1）统一预训练的多模态生成模型；2）在执行循环中即时生成视觉预测并反馈给动作解码；3）保持低延迟。 | 多阶段长程操作的模拟/真实基准（包括堆叠、装配） | 相比仅语言或仅视觉的 VLA，综合成功率提升 **15‑25%**，在多阶段推理任务上优势显著。 |
| **[16] NavDreamer** | 将 **生成式视频模型** 用作 3D 导航的“思考引擎”。先用视频模型生成多模态轨迹候选，再用语言模型评分、选优，最后逆动力学解码为可执行路径。 | 1）视频模型捕获时空物理规律；2）**采样‑优化** 方案缓解随机性；3）无需专门导航数据，零-shot 即可。 | 5 大公开导航基准（Object‑Nav、Precise‑Nav、Spatial‑Grounding、Language‑Control、Scene‑Reasoning） | 在未见对象与新环境中 **>10%** 绝对提升； Ablation 表明“高层决策适合视频”是关键。 |
| **[12] AutoFly** | 为 UAV 设计 **Vision‑Language‑Action** 框架，加入 **伪深度编码器** 与 **两阶段渐进训练**，并首次构造 **自主导航数据集**（强调连续避障而非指令跟随）。 | 1）深度感知提升空间推理；2）训练策略把视觉、语言、动作对齐；3）数据集覆盖真实野外场景。 | 仿真 + 现场无人机飞行实验 | 成功率比最先进 VLA 提升 **3.9%**，在不同环境中保持稳健。 |
| **[23] Hydra‑Nav** | 双系统 VLM：**慢速深思系统** 负责历史记忆与高层计划；**快速反应系统** 负责实时执行。提出 **Success‑Weighted‑by‑Operation‑Time (SOT)** 评估搜索效率。 | 通过三阶段 curriculum 训练：①空间‑动作对齐；②记忆‑推理融合；③迭代拒绝微调实现关键时刻的显式推理。 | HM3D、MP3D、OVON 等 3 大导航基准 | 在所有基准上领先第二名 **11.1‑21.2%**，SOT 指标显示推理开销大幅下降。 |
| **[24] RoboInter** | 发布 **RoboInter Manipulation Suite**：230k 任务片段、571 场景、10+中间表征种类（姿态、语义、碰撞图等）。提供 **Tool GUI (BETR‑GUI)** 与 **VQA** 基准，支撑 **plan‑then‑execute** VLA 流水线。 | 1）半自动标注工具；2）密集的中间表示支持层次化学习；3）提供 **RoboInter‑VLA** 与 **RoboInter‑VQA** 两套评测。 | 大规模仿真 + 部分真实实验 | 基于中间表示的 VLA 在多任务上比端到端提升 **≈18%**，数据量是以往 5‑10 倍。 |
| **[32] VLA‑JEPA** | 将 **JEPA（Joint‑Embedding Predictive Architecture）** 引入 VLA 预训练，采用 **“泄漏‑自由” 状态预测**：目标编码器看到未来帧，学生只见现在帧。避免像素偏倚、动作无关信息泄漏。 | 1）在潜在空间而非像素空间做预测；2）仅两阶段：JEPA 预训练 → 动作头微调；3）对抗摄像头运动、背景噪声。 | LIBERO、LIBERO‑Plus、SimplerEnv 以及真实抓取任务 | 在所有任务上 **3‑7%** 的成功率提升，且对外观变化鲁棒性显著。 |
| **[36] ST4VLA** | **Spatially Guided Training**：先在大规模 Web + 机器人数据上做 **空间定位预训练**（点、框、轨迹预测），随后在动作微调阶段使用 **空间提示** 引导 VLA 产动作。 | 1）保留空间先验；2）空间提示提升对目标位置的对齐能力；3）统一两阶段训练，避免冲突。 | Google Robot、WidowX、Sim​plerEnv 实体实验 | 从 **66.1 → 84.6**（Google Robot）和 **54.7 → 73.2**（WidowX）显著提升，已成为最新基准。 |
| **[22] Instruct2Act** | 全链路 **指令→动作序列→轨迹** 的轻量化 on‑device 管线。第一阶段 BiLSTM‑Attention 自动分解自然语言指令为原子动作序列；第二阶段 **RAN（Robot Action Network）** 结合 **DATRN** 与 **YOLOv8** 生成精准轨迹。 | 全部在本地运行，无云依赖；子任务预测 **91.5%** 正确；端到端成功率 **≈90%**；推理时间 **< 3.8 s**。 | 4 种日常任务（抓取‑放置、倒水、抹布、递送） | 显示在资源受限系统上实现可靠指令执行的可行性。 |

> **小结**：在 VLA 长程任务中，**结构化中间表示、层级推理、以及潜在空间预测** 成为关键突破点；同时，**推理‑阶段插件**（Sci‑VLA）与 **双系统自适应**（Hydra‑Nav）为解决分布差异提供了新思路。

### 2.2 触觉感知、数据压缩与表征学习  

| 编号 | 论文 | 重点贡献 | 技术创新 | 实验/评测 |
|------|------|----------|----------|-----------|
| **[10] AnyTouch 2** | 通过 **ToucHD**（层次化大规模光学触觉数据集）与 **AnyTouch 2** 框架，统一 **对象级** 与 **时序‑力感知**。模型捕获像素‑级形变并显式建模力动态。 | 1）层次数据集覆盖原子动作、真实操作、力‑触觉配对；2）统一表征网络支持多传感器；3）多层次感知能力（从材料辨识到力感知） | 在静态属性、动态属性、真实操作任务上 **均优于基线**（平均提升 12%‑20%）。 |
| **[21] TaCo** | 首个 **触觉数据 Codec 基准**——评估 30 种压缩方案（包括神经 codec）在 **无损/有损** 两类以及 4 项下游任务（存储、可视化、分类、抓取）上的表现。提出 **TaCo‑LL**（无损）与 **TaCo‑L**（有损）专用学习压缩器。 | 系统性评估压缩与任务性能的权衡；实现 **实时 10‑30 fps** 的压缩/解压，满足移动平台带宽限制。 | 在真实机器人抓取实验中，TaCo‑L 仍保持 **≈95%** 抓取成功率，压缩率 > 10×。 |
| **[31] UniVTAC** | 基于仿真合成的 **Visuo‑Tactile** 平台，提供 3 种主流触觉传感器的统一数据生成管线；训练 **UniVTAC Encoder** 并发布 **8 任务基准**。 | 1）大规模合成（10⁶+ 帧）+ 监督信号（几何、接触位姿）；2）结果在真实机器人上提升 **17.1%**（仿真）和 **25%**（真实）成功率。 | 8 项接触任务（插入、摆放、抓取）均验证。 |
| **[9] RKO** | 在 **可变形物体**（衣物折叠）上，将 **预训练的 visuomotor diffusion policy** 通过 **RPO
