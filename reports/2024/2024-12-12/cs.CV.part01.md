# 2024-12-12 · cs.CV · Part 1/1

> 论文数：135 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑12‑12 cs.CV 每日研究动态报告**  
（共 135 篇论文，约 7.5 万字）  

---

## 📋 报告结构
| 序号 | 内容 |
|------|------|
| 1️⃣  本日热点方向概览（按研究主题划分） |
| 2️⃣  代表性工作合集（每个方向的共性 + 各篇亮点） |
| 3️⃣  新颖方法与技术趋势（跨主题的创新点） |
| 4️⃣  对非专业读者的科普解释（每类技术的核心意义） |
| 5️⃣  关注趋势与未来潜在突破 |

> **全文使用中文**，专有名词、模型、数据集均保留原英文，力求信息完整、无捏造。

---

## 1️⃣ 本日热点方向概览

| 编号 | 主题 | 关联论文（序号） | 研究动机 |
|------|------|------------------|----------|
| **A** | **事件相机（Event‑Camera）** | 1️⃣ Labits、3️⃣ ResFlow、33️⃣ Residual Optical Flow、44️⃣ eCARLA‑scenes、45️⃣ INR‑Power‑Transform | 传统帧相机在高速运动、低光环境下信息损失严重；事件相机提供亚毫秒时间戳，需要高效的时空特征表示与光流估计。 |
| **B** | **扩散模型加速 / 蒸馏** | 3️⃣ Distillation++、12️⃣ DCKD、21️⃣ Arbitrary‑steps SR、28️⃣ DBMEF、64️⃣ TCS、71️⃣ OFTSR、111️⃣ FreeScale、117️⃣ TOAP、120️⃣ IT3A | 扩散模型的采样步骤多、推理成本高；通过教师‑学生蒸馏、优化噪声轨迹、可逆流等手段“压缩”采样。 |
| **C** | **视频生成、编辑与控制** | 14️⃣ Mojito、18️⃣ Elevating VI、19️⃣ FLT、20️⃣ MS2Mesh‑XR、55️⃣ InstanceCap、59️⃣ T‑SVG、65️⃣ UFO、68️⃣ VMB、84️⃣ VisPer‑LM、89️⃣ RatBodyFormer、108️⃣ OmniDrag、119️⃣ Soybean maturity (视觉时序) | 生成长时视频、编辑细粒度运动、跨模态（文字/音频）控制仍是开放问题。 |
| **D** | **跨模态 / 多模态大模型** | 2️⃣ ViUniT、6️⃣ GaGA、32️⃣ Long‑Horizon VLN、42️⃣ MutualVPR、48️⃣ UADet、50️⃣ FROVSS、63️⃣ CGM‑VLM、84️⃣ VisPer‑LM、89️⃣ RatBodyFormer、95️⃣ Feat2GS、101️⃣ RAVEL、104️⃣ SnapGen、112️⃣ Doe‑1、115️⃣ VLM‑Bias、119️⃣ Soybean、127️⃣ ViCaS、129️⃣ Tiny‑Object‑Sat、130️⃣ Geo‑LLaVA、132️⃣ Motion‑Gen‑Review | 视觉‑语言、视觉‑语言‑动作、视觉‑语言‑数学、跨域、空间一致性等。 |
| **E** | **医学/神经信号分析** | 5️⃣ LV‑CadeNet、58️⃣ FAMNet、54️⃣ MedPLIB、61️⃣ MaskTerial、66️⃣ SLAM3R(医学兼容)、112️⃣ Doe‑1（医学应用） | 脑电/磁共振、医学影像、少量标注环境下的精准诊断。 |
| **F** | **3D 重建、点云与 Gaussian Splatting** | 24️⃣ DrivingRecon、27️⃣ Hyperbolic‑PC、38️⃣ Weighted Poisson‑disk、83️⃣ FreeSplatter、88️⃣ LiftImage3D、97️⃣ Temporal Gaussian Hierarchy、103️⃣ EasyRef、116️⃣ PBR‑NeRF、123️⃣ MAC‑Ego3D | 高分辨率、长时、稀疏视角的 3D 场景生成与编辑。 |
| **G** | **异常检测 / 关键点 / 人体姿态** | 23️⃣ Patch‑Diffusion AD、25️⃣ MoCos、26️⃣ ContextHOI、31️⃣ DomCLP、46️⃣ USDRL、47️⃣ DASK、48️⃣ UADet、53️⃣ TV‑MGI、62️⃣ DisPose、71️⃣ OFTSR (异常检测维度) | 多模态、视觉‑动作、时空局部特征的异常或身份识别。 |
| **H** | **学习方法创新（对比学习、哈希、提示学习等）** | 9️⃣ Nested Hash Layer、10️⃣ CAPrompt、11️⃣ Adversarial Clustering、13️⃣ Selective Visual Prompting、22️⃣ STEAM、30️⃣ SVasP、31️⃣ DomCLP、70️⃣ ATP​​rompt、79️⃣ Dynamic‑VLM、84️⃣ VisPer‑LM、90️⃣ Owl‑1、98️⃣ FluxSpace、119️⃣ Soybean等 | 目标是提升模型的效率、可解释性、跨域迁移、少样本学习等。 |
| **I** | **安全、隐私、偏见与鲁棒性** | 34️⃣ LVMark、35️⃣ Traffic‑Sign Attacks、36️⃣ Pinpoint Counterfactuals、57️⃣ Relative‑Absolute LRP、69️⃣ Fairness‑Continual、117️⃣ TOAP、121️⃣ Human‑vs‑AI Bias、124️⃣ Energy‑Efficiency、117️⃣ TOAP 等 | 面向模型所有权、对抗攻击、社会偏见、能耗、持续学习等实际部署问题。 |
| **J** | **其他新颖任务** | 4️⃣ Repurpose‑10K、46️⃣ USDRL、52️⃣ LatentSync、70️⃣ ATP​​rompt、78️⃣ RadA‑Bench、85️⃣ Gaze‑LLE、90️⃣ Owl‑1、95️⃣ Feat2GS、115️⃣ VLM‑Bias、119️⃣ Soybean、130️⃣ Geo‑LLaVA、135️⃣ VCA、136️⃣ Omni‑ID 等 | 例如短视频剪辑、机器人导航、图像标记、记忆‑推理结合的长视频理解等。 |

**整体趋势**  
- **多模态大模型** 继续向 **“一体化、交互式”** 演进（GaGA、VisPer‑LM、VCA、Owl‑1）。  
- **扩散模型** 从 **“生成”** 向 **“加速、编辑、知识蒸馏、去噪”** 多维度渗透。  
- **事件相机** 与 **高帧率光流** 的组合正逐步克服标注稀缺、噪声累积难题。  
- **3D 重建** 趋向 **Gaussian‑Splatting + 时序层次**（DrivingRecon、FreeSplatter、Temporal Gaussian Hierarchy），兼顾 **实时** 与 **长时长**。  
- **医学/神经信号** 与 **自监督/对比学习** 结合，提升 **跨域、少标注** 能力。  
- **安全、能源、偏见** 研究开始从“单一模型评估”走向 **系统化基准、可解释度**（HVSBench、Energy‑Score、TOAP等）。

---

## 2️⃣ 代表性工作合集（共性 + 亮点）

### A. 事件相机 & 高帧率光流  
| 论文 | 关键技术 | 主要贡献 |
|------|----------|----------|
| **1️⃣ Labits** | **Layered Bidirectional Time Surfaces (Labits)** + **APLOF**（Active Pixel Local Optical Flow） | 同时保留细粒度时间信息、稳定2D视觉特征与时间一致性；在 MultiFlow 上 **TEPE 下降 49%**，为连续密集轨迹估计设立新基准。 |
| **33️⃣ ResFlow** | **残差范式**：全局线性运动 + HTR（高帧率）残差细化；引入 **区域噪声** 模拟 HTR 残差，实现 **自监督**。 | **SOTA** HTR光流误差，兼容任何 LTR 方法，解决标注稀缺问题。 |
| **44️⃣ eCARLA‑scenes** | **合成事件数据**（CARLA+eWiz），提供 **eWiz** 数据处理库、跨域光流标注流水线。 | 以 **合成** 方式克服真实事件数据多样性不足，为 **SNN + 事件相机** 研究提供大型基准。 |
| **45️⃣ INR‑Power‑Transform** | **对称幂变换** 让隐式神经表示 (INR) 训练更快、更稳。 | 通过 **Range‑Defined Symmetric Hypothesis** 把数据映射到对称区间，提高 INR 在 1D/2D/3D 拟合任务的表达力。 |
| **10️⃣ CAPrompt**（虽然是 CIL 但使用 Prompt） | **循环 Prompt 聚合** 消除任务 ID 预测误差；理论证明在凹函数下聚合误差更小。 | 在 **CIL** 场景中 **提升 2‑3%**，展示 Prompt 方式在跨任务学习中的潜力。 |

**共性挑战**  
- 事件流稀疏、时间标注缺失 → **残差‑层次** 与 **双向时间表面** 方案。  
- 真实标注成本高 → **合成数据 + 统一库（eWiz）**。  
- 高帧率光流需要兼顾 **全局线性** 与 **局部残差** → **Two‑stage** 方法。

---

### B. 扩散模型加速 / 蒸馏  
| 论文 | 方法概览 | 突破点 |
|------|----------|--------|
| **3️⃣ Distillation++** | 在采样过程中 **教师引导的 proximal 优化**，使用 **Score Distillation Sampling (SDS)** 重新定义学生采样为优化问题。 | 实时 **teacher‑driven refinement**，显著提升早期采样质量。 |
| **12️⃣ DCKD** | **动态对比正则** 结合学生当前状态；**分布映射模块** 匹配像素级分布。 | **结构无关**，在多个图像恢复任务上 **显著超越** 传统 KD。 |
| **21️⃣ Arbitrary‑steps SR** | **Partial Noise Prediction** + **深噪声预测器**，实现 **1‑5 步** 任意采样。 | 单步实现 SOTA 超分辨率，兼具灵活性。 |
| **28️⃣ DBMEF** | **Diffusion‑Based Discriminative Model Enhancement**：在推理时把判别模型的输出注入 diffusion 进行 **“re‑thinking”**。 | 在 **ResNet‑50** 上 **+1.51%**，在 **ImageNet‑A** 上 **+3.02%**，免训练即提升。 |
| **64️⃣ TCS** | **Teacher‑Free**，利用 **SSL‑预训练模型** 产生特征子空间；仅一次前向传播即构建 **Tailored Coordinate System**。 | **显著降低** 训练时间、显存，跨结构 KD 效果更好。 |
| **71️⃣ OFTSR** | **一键流式 SR**：学生在同一 ODE 轨迹上对齐教师中间状态，实现 **可调 fidelity‑realism**。 | 在 **FFHQ / DIV2K** 上达 **单步 SOTA**。 |
| **111️⃣ FreeScale** | **多尺度融合 + 频率分离**，在高分辨率下 **防止重复频纹**。 | 首次实现 **8K** 文本‑图像生成，保持视觉质量。 |
| **117️⃣ TOAP** | **交叉压缩核** + **鲁棒对抗**，在 **OSN** 上保持对抗扰动的 **抗后处理** 能力。 | **通用性 + 稳健性** 超过 5‑28%提升。 |
| **120️⃣ IT3A** | **多模态生成式增强的测试时适配**：利用生成模型产生 **图
