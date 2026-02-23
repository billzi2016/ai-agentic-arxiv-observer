# 2026-02-22 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑02‑22 cs.CV 研究动态报告**  
（共 58 篇论文，全文基于摘要信息编写，未出现任何捏造或推断）

---

## Ⅰ 本日热点方向概览

| 序号 | 主题 | 代表性论文（标题） | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | **成本感知的多模态识别与融合** | IDSelect、MoBind、Life‑Bench & LifeGraph、GUIDE‑US、CaReFlow、TokenTrace、CREM | 强化学习/成本约束选择、层次对比学习、知识图谱、无配对蒸馏、分布映射、主动水印 |
| 2 | **扩散模型加速、编辑与局部控制** | SeaCache、Flash‑VAED、ChordEdit、RegionRoute、TokenTrace、MultiDiffSense | 频谱进化感知缓存、VAE 解码器剪枝、低能量最优传输、注意力监督局部风格、跨概念水印 |
| 3 | **3D 与点云大模型、几何感知** | Direction‑aware 3D LMM、L3DR、PoseCraft、UniMatch、GS‑CLIP、DefenseSplat、OpenVO、TeFlow、UniE2F、L3DR、OpenVO | 方向姿态补全、3D‑aware LiDAR 扩散、语言引导语义对应、几何缺陷蒸馏、频率感知防御 |
| 4 | **视觉‑语言模型（VLM）校准与提示调优** | Towards Calibrating Prompt Tuning、Prompt Tuning for CLIP on the Pretrained Manifold、ManiPT、OTPrune、DD‑CAM | 期望校准误差（ECE）最小化、余弦一致约束、分布对齐、最小充分解释 |
| 5 | **医疗影像跨模态诊断与可解释性** | GUIDE‑US、FishProtoNet、EMAD、FUSAR‑GPT、US‑JEPA、RetinaVision、MRI CEKWorld、IPv2 | 病理→微超声蒸馏、原型网络解释、分层证据-解剖对齐、时空特征锚、世界模型约束 |
| 6 | **大规模细粒度基准与数据集** | StreetTree、Life‑Bench、FishProtoNet、KRSVQG（两篇） | 超大规模 12M+ 图像、合成用户足迹、外部知识三元组 |
| 7 | **多模态生成、音视频同步与动作质量评估** | JavisDiT++、MultiDiffSense、Ani3DHuman、BriMA、VLM‑Guided Group Preference Alignment、LAVIDA | 模态‑专家混合、时序 RoPE、数据增强、桥接缺失模态、偏好对齐 |
| 8 | **模型高效化、鲁棒性与可解释性** | Mapping Networks、UP‑Fuse、OTPrune、DefenseSplat、DD‑CAM、ADAMAB、OTPrune、Flash‑VAED | 参数映射、基于不确定性的融合、最优传输剪枝、频率防御、最小足够子集解释 |
| 9 | **细粒度分割与互动式医学工具** | SegMoTE、BiSe‑UNet、RetinaVision、FUSAR‑GPT、医用图像分割相关 | Token‑Mixture‑of‑Experts、轻量双路 U‑Net、交互式提示、跨模态特征融合 |

以上主题相互交叉，形成了 **多模态感知 → 计算/资源约束 → 高效/可解释 → 真实世界任务（医疗、城市、机器人）** 的科研闭环。

---

## Ⅱ 代表性工作细分解读

### 1️⃣ 成本感知的多模态选择与融合

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 结果概览 |
|------|----------|----------|----------|----------|
| **IDSelect** | 首个基于强化学习的 **cost‑aware selector**，在视频‑基于多模态（人脸、身体、步态）识别中按序列动态挑选最合适的单模态模型。 | 使用 **actor‑critic RL**，奖励函数兼顾识别准确率与 FLOPs；加入 **entropy 正则** 防止早熟收敛。 | CCVID、MEVID 视频人识别数据集。 | Rank‑1 95.9%（比基线高 1.8%）且计算下降 92.4%；MEVID 计算下降 41.3% 仍保持竞争性能。 |
| **MoBind** | 将 **IMU** 与 **2D 骨骼姿态** 对齐的层次对比学习框架，实现 **亚秒级** 时间同步、跨模态检索以及动作识别。 | ① 只对运动相关骨骼序列对齐，过滤视觉背景；② 将全身运动分解为局部部位‑IMU 对齐；③ 两级对比（Token‑level → 局部/全身聚合）。 | mRi、TotalCapture、EgoHumans 四个任务。 | 在所有任务上均显著优于强基线，兼顾细粒度对齐与全局语义一致性。 |
| **Life‑Bench / LifeGraph** | ① **Life‑Bench**：首个合成的 **多模态个人化** 基准，覆盖从人物画像到历史数据的 100+ 任务；② **LifeGraph**：将用户上下文组织为 **知识图谱**，支持结构化检索与推理。 | 基准规模大、任务类型丰富（人格理解、时间推理、历史聚合等）；LifeGraph 用 **图谱‑检索‑推理** 框架提升了多模态个人化性能。 | 在 Life‑Bench 上 7 大模型均出现显著性能缺口；LifeGraph 相对基线提升 10% 以上。 |
| **GUIDE‑US** | **无配对** 知识蒸馏，将 **组织学（病理）** 的高分辨率特征迁移至 **微超声**，并以 **ISUP 分级** 为条件。 | 采用 **grade‑informed** 蒸馏，仅在训练阶段使用病理模型，推理时只需微超声。 | 前列腺癌（PCa）微‑US 检测。 | 在 60% 特异度下，临床显著癌症检测灵敏度提升 3.5%（相较最先进）。 |
| **CaReFlow** | 将 **Rectified Flow** 拓展为 **跨模态分布映射**，实现 **one‑to‑many** 的源模态到目标全局分布映射。 | ① **自适应松弛对齐**：同样本对齐严格，跨样本对齐放宽；② **循环 Rectified Flow** 确保可逆性，防止信息丢失。 | 多模态情感计算任务（情绪、情感） | 在多任务上与简单融合方法相比显著提升，且可视化证实模态间差距缩小。 |
| **TokenTrace** | 面向 **多概念 IP 归属** 的主动水印框架，兼顾 **对象** 与 **艺术风格** 两种概念的独立可检索性。 | 同时扰动 **文本提示嵌入** 与 **初始噪声**；查询‑驱动的 TokenTrace 模块实现概念解耦检索。 | 单/多概念水印验证（ImageNet‑Style、COCO‑Object） | 在多概念任务上超过所有基线，且在常规图像变换下保持鲁棒。 |
| **CREM** | **Compression‑driven Representation Enhancement**，在保持生成能力的前提下提升多模态检索表现。 | 引入 **压缩‑prompt（chorus tokens）** 与 **压缩感知注意力**，实现对比 + 生成双目标训练。 | MMEB 检索基准、多个视觉‑语言理解任务 | 检索 mAP 创新最高，同时生成性能未受影响。 |

**共性**：均围绕 **多模态信息的高效利用**（降低计算、降低标注成本、提升跨模态对齐）展开；**输入‑条件化**（RL、蒸馏、分布映射）是主流手段。**区别** 在于侧重点：IDSelect 注重 **运行时资源预算**，MoBind 强调 **时间同步**，Life‑Bench/Graph 打造 **完整基准+结构化检索**，而 CaReFlow、TokenTrace 则从 **分布映射/版权归属** 两个更具业务背景的角度切入。

---

### 2️⃣ 扩散模型的加速、编辑与局部控制

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 结果概览 |
|------|----------|----------|----------|----------|
| **SeaCache** | **Spectral‑Evolution‑Aware Cache**：首次在缓存策略中引入 **频谱演化** 的概念，区分低频结构与高频噪声的演进。 | 设计 **SEA 滤波器**，在特征相似度计算前进行频谱对齐，仅在真正冗余的时刻复用。 | 多种视觉生成模型（Stable Diffusion、Imagen） | 在质量‑延迟权衡上实现 SOTA，显著减少采样帧数。 |
| **Flash‑VAED** | 为 **VAE 解码器** 设计 **训练‑无关的加速框架**，包括 **独立性感知通道剪枝** 与 **阶段式主导算子优化**。 | 通过 **动态蒸馏** 将原 VAE 能力迁移至轻量版；兼容 **Wan** 与 **LTX‑Video** 解码器。 | 视频生成基准 VBench‑2.0 | 速度提升约 6×，质量保持 96.9%（与原解码器几乎持平），整体生成管线加速 36%。 |
| **ChordEdit** | 将 **单步图像编辑** 转化为 **低能量输运** 问题，利用 **动态最优传输** 产生平滑编辑场。 | 通过 **变分场平滑** 与 **方差‑降低** 控制，使高‑能量的噪声轨迹不再导致对象失真。 | 多文本‑驱动编辑任务（Real‑Estate、COCO‑Edit） | 实现 **真实‑时**（real‑time）单步编辑，视觉失真降至前代方法 40% 以内。 |
| **RegionRoute** | 提出 **Attention‑Supervised Diffusion**，在训练期间将 **风格 token** 的注意力与 **目标 mask** 对齐，实现 **无 mask** 的局部风格转移。 | 双目标 **Focus‑Loss（KL）** + **Cover‑Loss（BCE）**，以及 **LoRA‑MoE** 使多风格适配高效。 | 区域风格编辑（人物、目标） | 评测指标 Regional Style Editing Score 明显优于基于全局风格的 Diffusion，边界伪影显著消除。 |
| **TokenTrace**（同上） | 对 **多概念** 进行主动水印，间接实现 **概念级别的编辑可追溯**。 | 同时在 **文本** 与 **噪声** 层面植入签名。 | IP 归属实验 | 兼顾编辑质量与水印检索成功率。 |
| **MultiDiffSense** | **多模态视觉‑触觉** 扩散模型，同一网络生成 **ViTac、TacTip、ViTacTip** 三类传感器图像。 | 双条件：**CAD‑depth**（对象形状）+ **4‑DoF 接触姿态** + **传感器类型 token**。 | 8 种对象（5 已见、3 未见），以及 3D‑姿态估计下游任务 | 在 SSIM 上提升 36–135%（不同传感器），合成数据可将真实数据需求削半。 |

**共性**：针对扩散模型的 **时序/频谱冗余**、**解码器瓶颈**、**编辑场能量** 进行理论化建模；**频谱/频率感知**、**最优传输**、**注意力监督** 是共通手段。**创新点**：SeaCache 关注 **特征演化**；Flash‑VAED 关注 **解码器结构**；ChordEdit 与 RegionRoute 通过 **能量/注意力约束** 完成 **单步局部编辑**；MultiDiffSense 受益于 **跨模态统一生成** 思路。

---

### 3️⃣ 3D 与点云大模型的方向感知、几何真实感

| 论文 | 核心贡献 | 方法亮点 | 任务/实验 | 结果概览 |
|------|----------|----------|----------|----------|
| **Direction‑aware 3D LMM** | 为 3D 大语言模型补充 **ego‑pose**，通过 **PoseRecover** 与 **PoseAlign** 自动恢复并对齐点云姿态。 | 完全自动 **姿态恢复管线**（object‑frustum 交叉、Z‑buffer 可视性）；统一 **姿态对齐** 而非文本注入。 | 4 种 3D LMM（LL3DA、LL3DA‑SONATA、Chat‑Scene、3D‑LLAVA） | ScanRefer mIoU 提升 30%，Scan2Cap LLM‑as‑judge 准确率提升 11.7%。 |
| **L3DR** | 引入 **3D‑aware LiDAR Diffusion + Rectification**，在 3D 空间直接预测点级偏移以纠正 **Range‑View**（RV）伪影
