# 2026-01-09 · cs.CV · Part 1/1

> 论文数：60 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑09 计算机视觉（cs.CV）当日研究动态报告**  
（共 60 篇论文，按主题聚类并深入梳理核心贡献、技术亮点、实验场景与评测结果）

---

## 1. 热点方向概览

| 方向 | 核心问题 | 关键技术趋势 |
|------|----------|--------------|
| **A. 多模态大模型的可信性与鲁棒性** | 大规模视觉‑语言模型（VLM / MLLM）在开放环境下容易出现幻觉、误导或偏见。 | ① 从内部注意力 heads 抽取可信信号（VIB‑Probe） ② 引入阅读顺序、注意力先验（ROAP） ③ 基于语言‑无关决策权重的异常检测（UniADet） ④ 通过解释‑驱动的校正（OMGuard、Ground‑What‑You‑See） ⑤ 结构化负例与场景图干预（SceneAlign）。 |
| **B. 长视频与多模态理解/生成** | 超长时序视频的高效表示、跨模态检索以及生成质量。 | ① 分段关键点 + 多层次结构（MMViR） ② Autoregressive 时序建模 + 多尺度 Tokenizer（VideoAR） ③ 通过 GRPO‑强化学习提升 I2V（TAGRPO） ④ 以物理力向量驱动目标生成（Goal Force） ⑤ 基于视觉‑语言的未来感知（FLARE、SGDrive）。 |
| **C. 3D 重建、渲染与高效计算** | 动态场景的高保真建模、实时 SLAM、可编辑 3D 人体/角色。 | ① 3D Gaussian Splatting 与动态属性建模（GS‑DMSR、FeatureSLAM） ② 3D 高分辨率头像动画（Gaussian‑Swap） ③ 分层 3D 人体 + Diffusion 补全（LayerGS） ④ 基于 3DGS 的可交互无限世界生成（SceneFoundry）。 |
| **D. 医学影像与弱监督** | 小目标检测、超低对比度组织分割、跨模态诊断。 | ① 红外小目标轨迹感知（TAPM‑Net） ② SAM‑Free 超声肿块分割与分类（Prompt‑Free SAM） ③ 脑 MRI 灰质体素分析（Hippocampal Atrophy） ④ 半监督表情识别（DTA+SNL） ⑤ 轻量化胸腔超声、胰腺、肾脏异常检测（PRECISE、Pancreatic, Kidney). |
| **E. 自动驾驶感知与规划** | 视觉‑语言模型在驾驶场景的时空一致性、深度感知。 | ① 未来感特征学习（FLARE） ② 场景‑代理‑目标层级认知（SGDrive） ③ 几何一致自监督环视深度（GeoSurDepth） ④ 多模态跨视图多标签学习（ADRL） ⑤ 基于 CLIP 的弱监督医学分割（BCSI） |
| **F. 生成模型的可控性、效率与跨域适应** | 生成过程的属性解耦、跨模态约束、持续学习。 | ① 多模态图像生成的统一约束（MoGen） ② 通过形状偏置提升 CNN（Max‑Pool Dilation） ③ 通过差分驱动的状态空间实现多模态融合（DIFF‑MF） ④ 持续学习框架适应新生成模型（Continual‑Learning for AI‑Gen Images） ⑤ 轻量压缩模型的顺序蒸馏（Sequential Distillation）。 |
| **G. 结构化偏置与公平性** | 视觉模型对形状/旋转/偏见的敏感度。 | ① 通过最大池化膨胀量化形状偏置（Shape‑Bias） ② 旋转鲁棒性与偏见缓解（Bias‑Detection & Rotation‑Robust） ③ 以姿势/视角统一的方向估计（Orient Anything V2） ④ 脚本笔画结构分析（HieroSA）。 |

下面对每一方向的代表性工作进行 **逐篇** 细致解读。

---

## 2. 代表性工作详解

### 2.1 多模态大模型的可信性与鲁棒性

| 编号 | 论文标题 | 任务 | 方法核心 | 实验与结果 |
|------|----------|------|----------|------------|
| **[12]** | **VIB‑Probe** | 检测 & 缓解 VLM 幻觉 | 将 **Variational Information Bottleneck** 应用于内部注意力 heads，过滤语义噪声；利用梯度指示高因果注意力 heads 并在推理时干预 | 在 CHAIR、AMBER、MMHal‑Bench 多项基准上显著降低幻觉率（相对提升 12‑18%），且对原模型 inference 无额外参数负担 |
| **[15]** | **OMGuard** | 误导性新闻预览检测与纠正 | 两阶段：① Interpretation‑Aware Fine‑Tuning 训练 8B 模型检测误导 ② Rationale‑Guided 生成改写 | 8B 模型检测准确率提升至 235B LVLM 水平，纠正后标题误导度下降 45% |
| **[13]** | **UniADet** | 通用视觉异常检测（零/少样本） | 直接使用视觉编码器权重 **Decoupled Classification & Segmentation Weights**；仅学习 0.002M 参数 | 在 14 个工业+医疗 AD 基准上超过最先进的零/少样本方法，甚至超越全监督基线 |
| **[21]** | **SceneAlign** | 复杂视觉推理的结构化对齐 | 使用 **Scene Graph** 构造硬负例（结构干预），在 Direct Preference Optimization 中对比学习 | 在 7 大视觉推理基准上提升答案正确率 3‑5% 且显著降低 hallucination 现象 |
| **[43]** | **Context‑Embedding Injection (CEI)** | LVLM 生成过程抑制幻觉 | 将解码阶段最后一个输入 token 的 **context embedding** 注入后续层，保持视觉 grounding | 在 CHAIR、AMBER 与 MMHal‑Bench 中实现最高的整体幻觉抑制率（相对提升约 15%） |
| **[50]** | **Ground What You See** | RL 训练中 MLLM 幻觉抑制 | 三模块：① 规划‑Caption 预燃料确保视觉定位 ② 多样性感知的样本选取 ③ NTK‑InfoNCE 正则化缓解样本冲突 | 实验显示在多任务 RL 场景下 hallucination 下降 38%，整体推理准确率提升 6% |
| **[58]** | **Bias Detection & Rotation‑Robustness** | 探索 VLM 与生成模型的偏见与旋转鲁棒性 | 系统性评估旋转扰动对预测、置信度、人口偏差的影响；提出基于数据增广 + 表征对齐的缓解方案 | 在多个公开数据集上实现准确率提升 1‑3% 与 bias 放大系数下降 20% 以上 |

**趋势解读**  
- **内部信息挖掘**（如注意力 heads、阅读顺序）已成为检测幻觉的主流手段。  
- **结构化负例**（Scene Graph、阅读顺序）配合 **偏好优化** 能够在不改变模型结构的前提下显著提升推理忠实度。  
- **语言‑无关** 或 **最小化参数** 的方案（UniADet、VIB‑Probe）展示了在资源受限场景下的实用价值。  

---

### 2.2 长视频与多模态理解/生成

| 编号 | 论文标题 | 任务 | 方法核心 | 实验与结果 |
|------|----------|------|----------|------------|
| **[5]** | **MMViR** | 长时段视频理解（QA、摘要、检索） | 基于关键转折点的 **三层结构化描述**（全局叙事 + 细粒度视觉）；实现高效查询检索 | 在 3 大任务上整体提升 19.67%；处理时延降至原先 45.4% |
| **[45]** | **VideoAR** | Autoregressive 视频生成 | 3D 多尺度 Tokenizer + **Next‑Frame & Scale** 预测；加入 **Temporal RoPE**、交叉帧误差校正、随机帧遮挡 | 在 UCF‑101 上 FVD 从 99.5 → 88.6，推理步数降低 >10×，VBench 评分 81.74，接近大型 Diffusion 基线 |
| **[28]** | **TAGRPO** | Image‑to‑Video 生成的奖励对齐 | 利用同一噪声初始化的 rollout‑video 作为高奖励对齐目标；记忆库提升多样性 | 相比 DanceGRPO 在 I2V 上提升显著，尤其在短轨迹对齐上表现更稳健 |
| **[27]** | **RCM (Rotate your Character Model)** | 单图像到高分辨率 3D 角色生成（Novel View Synthesis） | Image‑to‑Video Diffusion + **Canonical Pose 转换**；支持 1024×1024 轨道视频，最多 4 张输入多视图 | 在 NVS 与 3D 重建指标上均超过最新基准，尤其在姿态极端情况下保持细节 |
| **[36]** | **Goal Force** | 通过物理向量驱动的视频生成 | 训练基于 **synthetic causal primitives** 的模型，使其学习 **力向量传播**；零样本实现真实世界工具操作 | 在真实工具操作任务上零样本即能产生合理动作序列，显示出潜在的“隐式物理模拟”能力 |
| **[23]** | **FLARE** | 自监督未来感知用于自动驾驶 | 将 **Vision‑Language Model** 的视觉语义与**未来特征预测**结合；采用 **Group Relative Policy Optimization** 优化规划 | 在 NAVSIM 基准上实现新 SOTA，证明不依赖文本标注也能充分激活 VLM 知识 |
| **[25]** | **SGDrive** | 场景‑代理‑目标层级认知用于驾驶 | 在 VLM 上构建 **Scene‑Agent‑Goal** 层级；显式建模 3D 空间‑时间关系 | 在 NAVSIM 中以摄像头唯一方式超过所有同类方法，PDMS/EPDMS 指标均刷新记录 |

**趋势解读**  
- **结构化分段+层次描述**（MMViR、SGDrive）是应对长时序信息爆炸的关键，能够在保持全局连贯性的同时降低计算成本。  
- **Autoregressive 与强化学习结合**（VideoAR、TAGRPO、Goal Force）正逐步逼近 Diffusion 模型的质量，同时显著提升推理效率。  
- **自监督未来预测**（FLARE）显示了 VLM 在非语言任务（如驾驶感知）中的潜力，未来可能成为跨模态感知的统一范式。  

---

### 2.3 3D 重建、渲染与高效计算

| 编号 | 论文标题 | 任务 | 方法核心 | 实验与结果 |
|------|----------|------|----------|------------|
| **[1]** | **TAPM‑Net** | 红外小目标检测（此处亦涉及特征空间的轨迹建模） | **Perturbation‑guided Path Module** + **Trajectory‑Aware State Block**（基于 Mamba 的状态空间）| 在 NUAA‑SIRST、IRSTD‑1K 上创纪录 mAP，展示了特征扰动轨迹的可解释性 |
| **[8]** | **GaussianSwap** | 视频人脸换脸（3D 可动画化） | 通过 **FLAME 参数** 与 **3D Gaussian Splatting** 构建可驱动头像；复合身份嵌入提升保真度 | 在身份保留、画面清晰度、时序一致性方面均优于像素‑基准 |
| **[19]** | **GS‑DMSR** | 动态 3D 高速场景渲染 | 动态分析 Gaussian 属性差异 → **自适应梯度聚焦** + **多尺度流形增强**（隐式解码 + 显式变形场）| 合成数据上 96 FPS，训练/存储成本明显下降 |
| **[29]** | **FeatureSLAM** | 实时 3D Gaussian Splatting SLAM | 将 **dense feature rasterization** 融入新视角合成；与视觉基础模型对齐提供语义特征 | 实时跟踪误差降低 9%，映射精度提升 8%，且支持 open‑set 分割 |
| **[38]** | **LayerGS** | 多层 3D 人体与服装分解 | 采用 **2D Gaussian** 编码每层，使用 **Diffusion‑based 对隐蔽区域进行 inpainting**（SDS）| 在 4D‑Dress、Thuman2.0 上渲染质量、层分解均超前沿，支持虚拟试衣 |
| **[33]** | **SceneFoundry** | 交互式无限 3D 世界生成 | LLM 控制平面布局 + **diffusion‑based 资产采样**；**可微分引导** 保障可交互性与碰撞避免 | 生成的公寓尺度场景在机器人学习基准上实现真实感与功能性双赢 |
| **[34]** | **Send‑VAE** | 解耦式 VAE 以配合 Latent Diffusion | **非线性映射** + **语义解耦约束**；在 ImageNet‑256 上 FID=1.21（SOTA） | 证明对齐 LDM 与 VAE 的目标差异进行
