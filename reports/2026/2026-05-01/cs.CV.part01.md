# 2026-05-01 · cs.CV · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑05‑01 cs.CV 全日研究动态报告  

**报告结构**  
1. 整体趋势概览  
2. 热点技术方向及代表性工作  
3. 细分子方向深度梳理（每篇论文核心贡献、方法要点、实验场景）  
4. 新颖方法与技术亮点  
5. 值得关注的趋势与后续研究路径  

> **说明**：以下全部基于论文摘要撰写，未出现的内容均未推测。专有名词、模型、数据集、方法名称均保留原英文形式。

---

## 1. 整体趋势概览  

| 方向 | 关键趋势 | 代表性论文 |
|------|----------|-----------|
| **遥感与大规模超分辨率** | 将超分辨率（SR）评估从像素‑PSNR/SSIM迁移到下游任务（分类、变化检测）; 引入 **flow‑matching**、**GAN / Transformer / Diffusion**等新型生成模型。 | [1] GeoSR‑Bench, [6] Flow matching for Sentinel‑2 SR |
| **视觉‑语言大模型（LVLM）可靠性** | 解决 **hallucination** 与 **visual‑jailbreak**；提出在线自校准、双粒度奖励、视觉缓存轻量化等方法。 | [2] OSCAR, [26] Jailbreaking VLMs, [45] LightKV |
| **3D 场景/对象生成与编辑** | **Pose‑Aware Diffusion**, **3D Gaussian Splatting**密度控制、**Intrinsic‑Space对象移除**、**物理约束的交互编辑**；从“先重建再编辑”转向端到端空间感知生成。 | [3] PAD, [10] LeGS, [17] GOR‑IS, [24] 2D‑SuGaR, [20] IdentiFace |
| **多目标跟踪与运动预测** | 用 **Temporal Convolutional Motion Predictor (TCMP)** 替代沉重的生成式模型，实现 **0.014× 参数、0.05× FLOPs** 的高效预测；强调对非线性、突停、急转的鲁棒性。 | [5] TCMP |
| **协同感知／V2X** | **无准备（preparation‑free）** 异构感知，基于 **ego‑as‑teacher** 在线蒸馏；轻量插件 **BOLT** 只需 0.9 M 参数即可显著提升 AP。 | [9] BOLT |
| **医学影像与临床预测** | ① 超分辨率提升生物医学任务（土地利用类比）<br>② **CT‑Lite** 利用 JPEG‑压缩 CT，实现轻量化诊断<br>③ **CURE‑OOD** 与 **CURE‑OOD** 关注生存预测的分布漂移<br>④ 视觉‑语言模型在 **主动学习** 与 **弱标注** 场景的结合。 | [4] CURE‑OOD, [13] CT‑Lite, [34] AD risk from retinal images, [15] VLM‑based active learning |
| **跨模态大模型评估与解释** | 基于 **iERF** 的统一解释框架、**Energy‑Based Constraint Networks**、**CMTA**（跨模态时序特征）等提供细粒度可解释性与可靠性评估基准。 | [14] iERF, [50] Energy‑Based Constraint Networks, [30] CMTA |
| **生成模型的安全、控制与新颖噪声调节** | **Colorful‑Noise**（低频噪声调节）、**Disciplined Diffusion**（NSFW 过滤）、**Posterior‑Augmented Flow Matching**（降低梯度方差）等从噪声层面提升生成可控性。 | [22] Colorful‑Noise, [58] Disciplined Diffusion, [49] PAFM |
| **新 Benchmark / 数据集** | **GeoSR‑Bench**, **CURE‑OOD**, **WildTableBench**, **Place Pulse‑Gaze**, **EmoMM**, **WildTableBench**, **Map2World** 等为各子领域提供了从“数据→任务→评估”完整链路。 | [1] GeoSR‑Bench, [4] CURE‑OOD, [52] WildTableBench, [43] Place Pulse‑Gaze, [53] EmoMM |
| **高效推理与模型压缩** | **RTPrune**（两阶段 OCR 视觉 token 剪枝），**LightKV**（KV 缓存压缩），**LeGS**（RL‑驱动密度控制），**RTPrune** 以及 **POS‑Aware Diffusion** 等在保持精度的同时显著降低计算/存储成本。 | [7] RTPrune, [45] LightKV, [10] LeGS |

> 综上，2026‑05‑01 cs.CV 章节呈现出 **“从高质量感知/生成向任务驱动、效率导向、跨模态解释与安全」** 的整体演进。

---

## 2. 热点技术方向及代表性工作  

### 2.1 超分辨率（SR）与遥感大规模应用  
- **GeoSR‑Bench**（[1]）首次将 SR 结果与 **land‑cover segmentation、基础设施绘制、生态变量估计** 等下游任务直接关联，提供 36 k 对空间对齐图像。实验表明传统 PSNR/SSIM 与下游性能往往 **负相关**，呼吁在模型研发中加入任务导向评估。  
- **Flow Matching for Sentinel‑2 SR**（[6]）提出 **flow‑matching** 单步 Euler 采样器，实现 4× 超分辨率的 **像素准确性** 超越 **Real‑ESRGAN** 与 **Diffusion**；二阶 Midpoint 采样仅 20 步即可在感知质量上实现平衡。进一步在**土地覆盖分类**上取得 89 % 总体准确率。  

> **共性**：均关注 **光谱保持 vs. 感知质量** 的权衡；使用 **生成式向量场** 代替传统 CNN‑GAN。  
> **差异**：GeoSR‑Bench 强调 **任务评测**，Flow Matching 强调 **单步数值收敛** 与 **大规模生产（全美 2.5 m 影像）**。

### 2.2 LVLM 稳定性、Hallucination 与安全  
- **OSCAR**（[2]）利用 **生成‑判别差距**（Generative‑Discriminative Gap）设计 **Monte‑Carlo Tree Search + Dual‑Granularity Reward** 生成在线偏好数据，实现 **直接偏好优化（DPO）**，显著抑制 hallucination。  
- **Jailbreaking VLMs**（[26]）系统性揭示 **视觉模态的攻击面**：四种基于图像的攻击（视觉密码、对象替换、文字遮盖、视觉类比）在六大前沿 VLM 上均能极大削弱安全对齐，说明 **文本安全训练不足以覆盖视觉输入**。  
- **LightKV**（[45]）在 **KV 缓存** 上通过 **跨模态消息传递** 将视觉 token 冗余压缩至 55 % 仍保持性能，削减显存与计算开销。  

> **共性**：均围绕 **“感知信息的真实性”**（Hallucination、攻击、推理成本）展开。  
> **创新点**：OSCAR 的 **Online Self‑Calibration** 舒缓了离线教师–学生不匹配；Jailbreak 工作首次在 **视觉层面** 构造攻击；LightKV 引入 **prompt‑aware** 视觉压缩。

### 2.3 3D 场景/对象生成、编辑与渲染  
| 论文 | 关键技术 | 任务/场景 |
|------|----------|----------|
| PAD（[3]） | **Pose‑Aware Diffusion**：将单目深度转为 **3D 点云锚点**，端到端在观察空间生成几何，直接解决姿态歧义。 | 高质量 **姿态对齐 3D 资产**、组合场景重建 |
| LeGS（[10]） | **RL‑learnable density policy**（Policy Net + Sensitivity‑based reward）实现 **3D Gaussian Splatting** 的自适应密度控制。 | 实时渲染（Mip‑NeRF360、Tanks & Temples） |
| GOR‑IS（[17]） | 在 **Intrinsic Space** 中对 **光照、材质** 进行分解，提供 **全局光照一致** 的对象移除。 | NeRF/3DGS 场景编辑 |
| 2D‑SuGaR（[24]） | **Depth‑guided Gaussian 初始化 + 聚类 Pruning**，提升 2D‑Gaussian Splatting 的 **几何精度、鲁棒性**。 | 多视图 **网格重建** |
| IdentiFace（[20]） | **Multi‑modal输入 + 迭代 Diffusion**，加入 **身份损失** 与 **任务专用数据集**，提升**可辨识的嫌疑人脸**生成质量。 | 犯罪调查（人脸检索） |
| PhysEdit（[38]） | **Complexity‑Adaptive Reasoning Depth (CARD)** + **Spatial Reasoning Mask (SRM)**，依据指令复杂度动态分配推理步骤与区域。 | 多模态 **图像编辑**（颜色、对象、物理动作） |

> **共性**：从 **canonical → pose**、**density heuristic → learnable policy**、**post‑hoc edit → 端到端编辑** 的思路迁移，显著提升 **空间一致性** 与 **可控编辑** 能力。  
> **亮点**：LeGS 将 **强化学习** 直接嵌入渲染密度控制；PAD 通过 **3D 几何锚点** 打破传统 **canonical‑then‑rotate** 的姿态二义性；PhysEdit 通过 **推理深度自适应** 把 “一次性推理” 变为 “按需计算”。

### 2.4 多目标跟踪（MOT）与运动预测  
- **TCMP**（[5]）使用 **Temporal Convolutional Network**（扩张卷积）+ **回归头** 对任意长度时序进行运动预测；在 **HOTA、IDF1、AssA** 三项指标上均刷新 SOTA，且参数与 FLOPs 分别仅为前人 **1.4 %** 与 **5 %**。  

> 该工作表明 **轻量化时序卷积** 已能在保持精度的前提下大幅降低计算成本，适用于 **实时监控、自动驾驶、机器人** 场景。

### 2.5 协同感知（V2X）与异构感知  
- **BOLT**（[9]）提出 **ego‑as‑teacher 蒸馏**：仅使用本车的高置信度特征指导邻车特征对齐，配合 **0.9 M 可训练参数** 的 Plug‑and‑Play 模块，使 **AP@50** 在 **无准备** 环境下提升 **32.3** 点。  

> 该方案显示 **在线、无预训练的跨车协作** 已可实现显著感知提升，为真实道路部署提供了可行路径。

### 2.6 医学影像、临床预测与自监督  
| 论文 | 目标 | 方法亮点 |
|------|------|----------|
| CURE‑OOD（[4]） | **癌症生存预测** OOD 检测 | **Scanner‑parameter 划分** 的 **CURE‑OOD** 基准，揭示传统 OOD 检测在生存预测上失效；提供 **HazardDev** 作为生存‑aware 基线 |
| CT‑Lite（[13]） | **压缩 CT**（JPEG）上 **胸部异常检测** | **FAST**（特征注意 Style Transfer）+ **SFP**（Block‑Tensor‑Train）实现 **5‑7 %** AUROC 下降，仅使用 **压缩体积**；显著降低部署算力 |
| AD‑Risk from Retina（[34]） | 从 **彩色眼底照** 预测 12 项 AD 相关风险 | 大规模（62 k）DL 预测模型， **AUROC 0.565‑0.948**，显著优于传统 **形态学+机器学习**；CAM‑Score 与 **视神经头、血管** 区域高度相关 |
| LIMSSR（[11]） | **训练时多模态缺失** 环境下的评分推理 | 利用 **LLM‑驱动序列‑to‑Score**， **Prompt‑Guided Context‑Aware Imputation** 与 **Mask‑Aware Dual‑Path Aggregation** 抑制 hallucination；在 **动作质量评估** 数据集上领先 SOTA。 |
| DMDSC（[35]） | **医学图像开放集识别** | 动态 margin 基于 **类别频率** 调整，强化稀有病灶的特征聚类，显著提升 **BloodMNIST/OCTMNIST** 等数据集的 OSR 表现。 |
| Federated Distillation for WSI（[25]） | **跨机构病理分析** | **Gaussian‑Mixture Feature Alignment** + **Curriculum Integration**，实现 **参数‑不共享** 的联邦学习，兼顾隐私与诊断多样性。 |
| Vesselpose（[21]） | **血管图谱重建** | 同时预测 **体素方向向量 + 分割掩码**，并基于 **TEASAR** 扩展实现 **拓扑精准的血管图**。 |

> **共性**：大多聚焦 **效率/资源受限**（压缩 CT、联邦学习、缺失模态），并在 **任务驱动评估**（生存预测、风险预测）上提供 **专属基准**。  
> **创新点**：CURE‑OOD 首次将 **OOD 检测** 与 **生存模型** 结合；FAST 将 **Style Transfer** 与 **注意力** 融合进压缩医学成像；LIMSSR 将 **LLM** 直接用于 **序列‑Score** 推理，规避了传统 **模态重建**。

### 2.7 跨模态大模型解释、评估与安全  
| 论文 | 核心贡献 |
|------|----------|
| iERF‑Centered Framework（[14]） | 用 **点特征向量 + 实例化有效感受野** 统一 **局部·全局·机理** 解释；提出 **SRD、CAFE、ICAT** 三大子模块，解释 **Transformer、CNN** 等网络的概念流动。 |
| Energy‑Based Constraint Networks（[50]） | 通过 **能量函数** 捕获 **结构一致性**，一次训练即可迁移至 **文本、视觉**（BERT、DINOv2）进行 **腐败检测**。 |
| CMTA（[30]） | 捕捉 **跨模态时间稳定性**（AI‑生成视频会保持语义对齐稳定），利用 **BLIP+CLIP** 与 **GRU/Transformer** 双分支检测 AI‑生成视频。 |
| Posterior‑Augmented Flow Matching（[49]） | 使用 **后验期望
