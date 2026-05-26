# 2026-05-25 · cs.CV · Part 1/1

> 论文数：136 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑25 cs.CV 研究动态报告  

**整体概览**  
本日收录了 136 篇最新的计算机视觉（cs.CV）论文，覆盖了 **图像增强与分割、时序几何、三维重建、医学影像、多模态大模型、视频生成与流式推理、可解释性与可靠性、参数高效适配、数据集与基准** 等十余个热点方向。整体趋势呈现出以下几个显著特征：

1. **从单模态向多模态、跨任务统一模型迁移**：大量工作围绕 **Unified Multimodal Models (UMMs)**、**Native Multimodal Modeling (NMM)**、**Multimodal Large Language Models (MLLMs)** 进行表征对齐、任务协同与推理能力提升。  
2. **时序一致性与动态记忆成为流媒体/实时系统的核心瓶颈**：从 **DyFN**、**ReMind**、**StreamOV**、**TT‑SAC** 等工作可见，学界正系统化地解决 **特征统计漂移、记忆中断** 与 **长时程递归** 问题。  
3. **3D Gaussian Splatting (3DGS) 与紧凑表示的生态迅速扩张**：**RoVES、CodecSplat、R5DGS、TriSplat、CodecSplat** 等方法在 **几何保真、压缩率、物理感知编辑** 方面取得突破，推动了 **数字孪生、自动驾驶仿真、AR/VR** 的落地。  
4. **医学影像仍是大模型落地的重要试验场**：从 **R3C、MARVEL、STRIQ、ANAUS、FetUSAgents、LiFS、TAR‑IQ** 等工作可以看到 **自监督、无标注、跨模态证据融合** 已经成为提升 **胎儿超声、血管树、肝纤维化、超声质量控制等** 任务的关键手段。  
5. **可靠性、可解释性与安全性被系统化评估**：**VisReason、AOD、Mosaic、PURE、VisNeedle** 等基准与方法展示了社区对 **Hallucination、Binding Problem、概念擦除、视觉证据利用** 的深入关注。  
6. **参数高效适配（PEFT）与 LoRA 的多样化创新**：**CollectionLoRA、MAIL、MAIL++、MARS、LATER** 等展示了 **在保持大模型强大的同时，实现部署友好、适应新任务或新模态** 的可行路径。  

以下按照主题对代表性工作进行详细拆解，并对每个方向的共性、核心创新、实验结果以及后续趋势作出解读。

---

## Ⅰ. 图像增强、分割与专用医学影像（Image Enhancement & Segmentation for Specialized Domains）

| 编号 | 代表工作 | 任务 | 方法核心 | 实验亮点 |
|------|----------|------|----------|----------|
| **[1]** | **Recursive Class Connectivity Classification (R3C)** | 婴儿指纹二值分割 | 将已有二值分割器的输出递归送回分类器，结合原始图像进行多轮细化，无需任何训练数据 | 在 3 套指纹数据集上，相比原增强器 TAR 提升 **4%（儿童）/40%（新生儿）**，可视化显示断裂脊线被有效连通 |
| **[10]** | **MARVEL** | 血管树分割与拓扑恢复 | 通过可微分的 Murray 法则约束（半径‑指数映射）加入到任意分割 backbone 中；显式预测血管半径 | 在 8 项公开血管数据集上，分割精度、拓扑一致性均显著提升；在眼底高血压分类实验中 **p<0.001** |
| **[15]** | **MGNet（基于 SAM 的弱监督伪标注）** | 伪装对象检测 | 用 **BoxSAM**（SAM+bbox 提示）生成高质量伪标签；自研 **Cascaded Mask Decoder、Context Enhancement Module、Mask‑guided Feature Aggregation** | 与全监督 SOTA 方法在弱监督设置下保持竞争性能 |
| **[16]** | **STRIQ** | 超声切面质量控制（annotation‑free） | 通过 **Latent Registration Aligner** 生成变异度锚点；引入 **Orthogonal Knowledge Subspace** 抑制跨平面干扰 | 在 US4QA、CAMUS 上得到最高的临床质量评分相关性，显著优于已有方法 |
| **[30]** | **CSA‑MoE‑Net** | 乳腺超声恶性/良性分类 | 跨层 **Cross‑Stage Attention** 与三分支 **Mixture‑of‑Experts**（全肿瘤、肿瘤核心、边界） | 在 2129 张乳腺超声数据上，**ACC=96.33%、AUC=99.50%**，对比基线提升 3–5 个百分点 |
| **[45]** | **UAV‑OVO** | UAV 动作识别的视角外推 | 构造低俯视训练/ID 集，确保高俯视作 OOD；提出 **LATER（LoRA‑Anchored Test‑time Re‑centering）** | 在多种 recognizer 上展示显著的 ID/OOD 性能差距，并通过 LATER 缩小视角迁移误差 |
| **[47]** | **HCL（层次一致学习）** | 伪装对象检测的 test‑time 适配 | 引入 **HRR（层次重建）**、**TAG（任务亲和引导）**、**PCC（原型一致校准）** 三大模块 | 在四类伪装数据集 + 四类水下数据集上，跨域降噪与鲁棒性均领先 SOTA |
| **[62]** | **PURE**（概念擦除） | 关闭文本‑图像 diffusion 中目标概念 | 直接在 **cross‑attention 激活空间** 用投影矩阵对 “忘记‑保留” 基底进行线性变换 | 在 10 类概念上对 paraphrase 与 adversarial prompts 的泄漏率比现有方法下降 **>30%** |
| **[66]** | **VertiCue‑Bench** | 评估 MLLM 对高度信息的利用 | 通过 **CHM（Canopy Height Model）** 交叉模态测试；提供 17 项任务、1.5k 条样本 | 多数 MLLM 在读取 CHM 方面有一定感知，但在 **高度→语义推理** 上仍落后 RGB‑only 基线 |

**共性趋势**  
- **无标注 / 低标注**：R3C、BoxSAM、STRIQ、HCL 都在缺乏大量标注的前提下通过 **自监督、伪标签或结构先验** 实现性能突破。  
- **物理/生理先验的显式嵌入**：MARVEL（Murray 法则）、STRIQ（结构子空间）、R3C（脊线连通）、HCL（频域分解）等均把 **领域知识** 融入损失或网络结构，提升了 **拓扑一致性** 与 **跨域鲁棒性**。  
- **跨任务统一框架**：CSA‑MoE‑Net 将 **多尺度注意力** 与 **专家路由** 统一在一个网络，表明 **通用诊断骨干** 正在向 **多任务、多模态** 方向演进。  

**后续展望**  
1. **跨模态证据图谱**（如 FetUSAgents 中的 Evidence Bank）有望成为统一的医学报告生成后端。  
2. **可解释/可追溯的结构约束**（如 MARVEL 的微分正则）将在临床决策支持系统中得到更广泛部署。  
3. **从单帧到时序质量控制**（STRIQ 的注册思路可以推广到实时心脏、胎儿超声的时序流）将成为下一轮热点。

---

## Ⅱ. 时序几何、流媒体一致性与记忆机制（Temporal Geometry & Streaming Consistency）

| 编号 | 代表工作 | 任务 | 方法要点 | 实验/指标 |
|------|----------|------|----------|----------|
| **[2]** | **DyFN** | 单目深度/几何在流媒体中的时间一致性 | **Dynamic Feature Normalization**（DyFN）对特征均值/方差进行递归调节；仅 finetune 2% 参数，保持 backbone 冻结 | 在 4 大基准上 **时间漂移** 减少 **14%**，并超越非因果 video baseline |
| **[3]** | **LaP（Layout‑as‑Policy）** | 单目 3D 场景布局估计 | **感知‑计划** 框架：先用 **Perceiver** 捕获粗略布局，再用离散动作 **（平移、旋转、缩放）** 通过 **Policy Learning** 迭代细化 | 在 SUN RGB‑D 等数据集上实现更强的 **物理一致性** 与视觉对齐 |
| **[5]** | **ReMind** | 视频 world model 的记忆恢复 | 通过 **Memory‑Oriented Data**（100+ 事件）、**event‑aware training**、**PM‑RoPE**（相位 RoPE）让预训练 diffusion‑Transformer 可检索 KV‑Cache 记忆 | 在 STEVO‑Bench 与恢复任务上取得 **最高总体分**，并在 Image‑to‑Video 任务中避免灾难性遗忘 |
| **[27]** | **TT‑SAC** | 音频驱动 Talking‑Head 的自适应 Conditioning | **Test‑Time Self‑Adaptive Conditioning**：生成帧再次编码形成新 Conditioning，单步迭代逼近平衡 | 在 AniTalker、FLOAT、Sonic 上 **口型同步、身份漂移、时间连贯性** 均有明显提升 |
| **[39]** | **STSC（Spatio‑Temporal Structural Consistency）** | 事件相机连续光流 | 采用混合监督，强制 **局部结构稳定** 与 **轨迹连续性**，并使用多尺度双向网络 | 在多项事件相机基准上实现 **连续光流** 与 **标准光流** 双赢 |
| **[46]** | **StreamOV** | 流式全景（Omni‑Video）理解 | 引入 **Evidence‑Guided Long‑Short Term Memory** 与 **Hidden‑State Trigger**，实现有限记忆下的主动回复 | 在自建 **SOVBench** 上取得 **SOTA**，证明在 **多轮、长时** 场景中可实现 **低延迟** 推理 |
| **[51]** | **DRM** | 基于 Diffusion 的奖励模型 | 将 Diffusion 结构本身用于 **step‑wise** 评估与强化学习（Step‑wise GRPO），并在采样阶段提供 **step‑wise guidance** | 在多项偏好基准上显著提升图像质量，展示 **噪声层面奖励** 的实用价值 |
| **[55]** | **DeCoDrift** | Segment Anything 循环迭代的 Decoder Coupling Drift | 通过 **Prompt‑Image Coupling** 与 **Attention Stability** 指标检测漂移，并在推理时加入 **Proximal Anchoring** | 在体积 EM 数据上保持 **高注意力对齐** 与 **时间一致性**，不需要再次训练 |
| **[58]** | **RoVES** | 物理感知道路几何编辑（3DGS） | 单图驱动道路插入 + 4‑DOF 半车模型完成 **车辆姿态校正**，全流程 **6.24 s**（含颜色迁移） | 在 Waymo 场景中实现 **实时**、**物理一致** 的异常道路生成 |

**共性趋势**  
1. **特征统计漂移是时间一致性瓶颈**：DyFN 与 STSC 都从 **均值/方差** 或 **结构一致性** 入手，提供轻量级 plug‑in。  
2. **显式记忆机制的激活**：ReMind、TT‑SAC、StreamOV 把 **KV‑Cache / 记忆缓存** 从“被动存储”转化为“可训练
