# 2026-01-05 · cs.HC · Part 1/1

> 论文数：7 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑05 cs.HC（Human‑Computer Interaction）研究动态报告**  

---

## 1. 当日热点研究方向概览  

| 方向 | 研究核心 | 代表性论文（编号） |
|------|----------|-------------------|
| **实时生理信号驱动的交互系统** | 将脑电（EEG）或眼动数据在端侧（embedded）完成采集、预处理、特征提取与决策，实现毫秒级闭环交互。 | ①、③ |
| **在线阅读行为的细粒度分析** | 利用眼动仪直接映射 gaze → 文本，实时输出停留、扫视、阅读率等指标，消除后处理瓶颈。 | ② |
| **跨模态（EEG + 眼动）用于信息消费偏好检测** | 用脑电 theta 带同步指标量化“选择性曝光”（selective exposure），为推荐系统提供实时认知反馈。 | ③ |
| **沉浸式虚拟现实（VR）移动与协作交互** | 开发低成本、符合人体自然动作的 locomotion 设备或通过 avatar 设计提升 VR 中的“在场感”。 | ⑤、⑥ |
| **人类行为模型在仿真中的安全评估** | 在自动驾驶仿真平台中植入具备个体差异的人行人模型，生成更真实的对抗情景，用于控制器调优。 | ④ |
| **可视化工作流与协同系统** | 端到端的 Web / Mobile 报表系统，以可视化仪表盘提升中小企业的过程追踪与数据完整性。 | ⑦ |

> **总体趋势**：*端侧计算*、*跨模态感知*、以及*沉浸感与协作感的细粒度操控*正成为 HCI 领域的技术驱动点。

---

## 2. 代表性工作详述（按主题分组）

### 2.1 实时脑电平台与选择性曝光检测  

#### 论文 ①  
- **标题**：*Design and Quantitative Evaluation of an Embedded EEG Instrumentation Platform for Real‑Time SSVEP Decoding*  
- **核心贡献**  
  1. 采用 **ESP32‑S3** 微控制器和 **ADS1299** 前端，构建 **8 通道**、全嵌入式 EEG 采集系统。  
  2. 在设备上实现 **zero‑phase band‑pass filtering**、**canonical correlation analysis (CCA)** 等 SSVEP 解码算法，完整闭环（采集 → 处理 → 无线传输 → 控制）。  
  3. 首次对平台的 **噪声底**、**采样抖动**、**长期漂移**、**共模抑制**等硬件特性进行量化评估，提供可复现的测量完整性基准。  
- **实验/评估**  
  - 噪声底约 **0.08 µV_RMS**，采样抖动 **0.56 µs**（σ），长漂移 < 1 ppm。  
  - 与 64 bit 双精度参考对比，决策一致率 **100 %**。  
  - 在线闭环实验：SSVEP 目标识别准确率 **99.17 %**，信息传输速率 **27.66 bits/min**。  
- **应用场景**  
  - 可穿戴脑机接口、实时注意力监控、教育或康复中的快速交互系统。  

#### 论文 ③  
- **标题**：*Escaping the Filter Bubble: Evaluating Electroencephalographic Theta Band Synchronization as Indicator for Selective Exposure in Online News Reading*  
- **核心贡献**  
  1. 将 **EEG theta 带功率（顶叶）** 与 **眼动追踪的阅读区域** 结合，用于实时估计用户对新闻内容的 *同意度*（即选择性曝光程度）。  
  2. 设计完整实验：受试者在网页上阅读新闻，实时记录 **EEG**（采样 500 Hz）与 **eye‑tracker**（Gaze‑mapping），随后通过问卷获取对新闻的主观同意度。  
  3. 发现同意度与 **parietal theta power** 呈显著正相关，提供了可在交互系统内直接使用的神经指标。  
- **实验结果**  
  - 当受试者对新闻持积极态度时，theta 能量提升约 **15 %**（p < 0.01）。  
  - 眼动数据用于划分“阅读段落”，从而实现 **文本层面的 selective exposure** 标注。  
- **潜在应用**  
  - 为新闻推荐平台提供 **实时认知反馈**，实现“防过滤泡”功能；亦可用于教育、舆情监测等需要辨别用户偏好的场景。

> **共性与差异**  
- **共性**：均在 **端侧或实时** 环境中处理脑电信号，强调 **量化硬件/信号特性** 与 **跨模态同步**。  
- **差异**：①侧重 **SSVEP**（视觉诱发稳态电位）解码的高效嵌入式实现；③则聚焦 **theta 带** 与 **阅读行为** 的心理学关联，目标是 **内容偏好检测**。

---

### 2.2 在线阅读行为的实时眼动分析  

#### 论文 ②  
- **标题**：*EyeLiveMetrics: Real‑time Analysis of Online Reading with Eye Tracking*  
- **核心贡献**  
  1. 开发 **EyeLiveMetrics** 浏览器插件，能够在 **网页渲染层** 将原始 gaze 坐标直接映射到 **HTML 文本节点**（单词、段落），实现 **实时**（毫秒级）停留、扫视、阅读速率计算。  
  2. 自动生成 **fixation / saccade** 度量并以 **词/段落** 为单位存储，支持即时可视化与后端日志导出。  
  3. 通过对比传统离线分析流程，展示了 **时延降低 > 90 %**、数据标注误差 < 5 px 的优势。  
- **实验评估**  
  - 采用 12 名阅读实验参与者，比较手工 AOI（Area‑of‑Interest）划分与插件自动映射的准确度，平均 **F1 = 0.96**。  
  - 实时指标（如每词平均停留时间）与离线分析的相关系数 **r = 0.98**，证明实时结果的可靠性。  
- **应用**  
  - 在线学习平台、数字广告效果测量、网页可读性研究以及需要 **即时交互**（如自适应排版）的系统。  

---

### 2.3 虚拟现实（VR）中的沉浸与协作  

#### 论文 ⑤  
- **标题**：*LocoScooter: Designing a Stationary Scooter‑Based Locomotion System for Navigation in Virtual Reality*  
- **核心贡献**  
  1. 将 **脚踏滑动**（compact treadmill）与 **自行车把** 组合，形成 **LocoScooter**：一种低成本、可部署的 VR 移动装置，模拟真实骑行姿势。  
  2. 硬件采用 **commodity**（常规）组件：滑轨、电机、轻量化把手，整体成本低于 **200 USD**。  
  3. 在 **14** 名被试的 within‑subject 实验中，LocoScooter 相比传统 **joystick**：  
     - **沉浸感**提升 **28 %**（主观问卷）。  
     - **乐趣**提升 **22 %**。  
     - **身体参与度**提升 **31 %**。  
     - **任务完成时间**与 **可用性评分** 与 joystick 匹配，且 **疲劳感** 并未显著上升。  
- **意义**  
  - 证明**熟悉的运动模式**（自行车/滑行）能够在空间受限的实验室中提供更自然的 VR 导航体验，为实验心理学及娱乐游戏提供新硬件选项。  

#### 论文 ⑥  
- **标题**：*Avatar Exposure and Strategic Coordination in Virtual Reality: Evidence from a Threshold Public Goods Experiment*  
- **核心贡献**  
  1. 探索 **avatar 暴露时长** 对 **VR 中阈值公共物品（threshold public goods）** 协调行为的因果影响。  
  2. 采用 **188** 名参与者（94 对）进行双人实验：一组在正式任务前进行 **短暂 avatar 互动（Pre‑Task Avatar）**，另一组则在无 avatar 环境下单独完成准备任务（No Pre‑Task Avatar）。  
  3. 结果显示：  
     - **共同在场感（co‑presence）** 评分提升 **0.73 SD**。  
     - **感知在场感（presence）** 对任务成功的预测力高于 co‑presence（回归系数 0.58 vs 0.31）。  
     - 受试者在有 avatar 暴露的条件下更倾向于 **避免跨阈值的过度贡献**，从而提升 **社会福利**（平均提升 **12 %**）。  
- **方法亮点**  
  - 将 **VR 真实任务**（回收实物的劳动任务）与 **心理实验** 结合，提供对 **数字平台协作机制** 的实证洞察。  
- **启示**  
  - 在 VR 协作系统中，**短暂的 avatar 曝光**即可显著提升用户的 **presence** 与 **协调效率**，对设计远程协作、可持续发展类平台具有参考价值。  

> **共性与差异**  
- **共性**：两篇均关注 **沉浸感** 与 **交互自然性** 对行为输出的影响，皆采用 **within‑subject / between‑subject** 实验设计，提供量化的主观与客观指标。  
- **差异**：⑤侧重 **硬件交互**（运动输入装置）对 **体验感** 的提升；⑥则聚焦 **社交表现层面**（avatar 设计）对 **合作决策** 的调节，且实验任务为 **公共物品** 而非单纯导航。  

---

### 2.4 仿真环境中的人类行为模型（面向自动驾驶）  

#### 论文 ④  
- **标题**：*Realistic adversarial scenario generation via human‑like pedestrian model for autonomous vehicle control parameter optimisation*  
- **核心贡献**  
  1. 提出 **cognitively inspired pedestrian model**，在 **CARLA** 仿真平台中替代传统的 rule‑based 行人。模型具备 **个体间（inter‑individual）** 与 **同一人内部（intra‑individual）** 的行为变异性（如步速、间距感知阈值）。  
  2. 利用该模型生成 **对抗场景**（adversarial scenarios），并在 **闭环** 中对 AV 控制器进行 **参数优化**（主要是刹车距离、横向规避策略）。  
  3. 实验证明：  
     - 与原生 CARLA 行人相比，新模型产生的 **gap acceptance** 曲线更贴近真实行人数据（误差 < 8 %）。  
     - AV 在新模型下的 **减速曲线** 更平滑，安全冲突仅在 **特定人格**（如冲动型）与 **极端天气** 条件下出现。  
- **意义**  
  - 为 **仿真测试** 提供更真实的 **人‑车交互** 场景，避免因过度“夸张”而导致的控制器保守设计；同时为 **控制参数的自动调参**（optimization）提供了可量化的评估基准。  

---

### 2.5 可视化工作流与协同系统  

#### 论文 ⑦  
- **标题**：*Visual Interface Workflow Management System Strengthening Data Integrity and Project Tracking in Complex Processes*  
- **核心贡献**  
  1. 开发全栈 **Web + Mobile** 工作流管理系统，后端使用 **MongoDB**（JSON 文档存储），服务器层采用 **Node.js + Express.js**，前端分别基于 **React.js**（网页）和 **React Native**（移动）。  
  2. 通过 **视觉仪表盘（Dashboard）** 实时展示 **任务状态（To‑Do / In‑Progress / Done）**、紧急程度（颜色标签）以及团队绩效指标。  
  3. 进行 **10** 人异构用户（工程师、学生、公共部门职员、分支机构经理、医护人员）的可用性测试，采用 **5‑点 Likert** 量表：  
     - **组织效率** 4.90 / 5.0  
     - **仪表盘满意度** 5.00（零方差）  
     - **界面易用性** 4.65  
     - **总体满意度** 4.60  
- **价值**  
  - 为中小企业与项目团队提供 **可追溯、数据完整** 的工作流平台，显著提升信息透明度与管理效率。  

---

## 3. 新颖方法与技术细节

| 方法/技术 | 关键创新点 | 何
