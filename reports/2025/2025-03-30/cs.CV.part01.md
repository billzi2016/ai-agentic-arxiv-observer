# 2025-03-30 · cs.CV · Part 1/1

> 论文数：58 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑30 cs.CV 研究动态报告  
（共 58 篇论文）

---

## 1. 本日热点方向概览  

| 序号 | 方向 | 关键技术关键词 | 代表性论文（标题） |
|------|------|----------------|-------------------|
| ① | **低光/退化图像感知与增强** | 整体亮度适配、时序一致性、双流融合、降解/语义双先验 | OwlSight、DSPFusion、ControlFusion、UnderWater SegFormer |
| ② | **多模态视觉‑语言模型（VLM）及开放词汇任务** | 大语言模型（LLM）调度、视觉‑语言对齐、跨模态推理、提示驱动 | EagleVision、ReasonGrounder、CA²ST、JavisDiT、VLIPP、OpenDriveVLA、COSMIC |
| ③ | **3D 视觉、摄像机姿态与几何重建** | 动态视频 SfM、层级 Gaussian Splatting、物理约束、全局特征高斯场 | AnyCam、HiPART、SpINR、ReasonGrounder、DFI‑OmniStereo、PhysPose |
| ④ | **生成式模型安全、版权与创意** | 隐式神经表示（INR）水印、创意激活、Few‑shot 增量学习、Diffusion 特征利用 | TraceMark‑LDM、C3、Diffusion‑FSCIL、DASH |
| ⑤ | **高效 Transformer 与自适应 Token 方案** | 缓存剪枝、轻量动态卷积、RL Markov Game、知识蒸馏、空间信息保留压缩 | FastVAR、Prune and Merge、KernelDNA、RL‑Token‑Pruning、ViT‑Linearizer |
| ⑥ | **新数据集与基准** | 大规模低光视频、开放词汇 3D 语言、跨域轨迹、高分辨遥感属性、视频融合等 | Dark‑101、ReasoningGD、M3SVD、OnSiteVRU、EVAttrs‑95K、Map Feature Perception（MFP） |
| ⑦ | **持续学习、少样本增量 & 解释性** | 概念瓶颈、语言‑概念对齐、Few‑shot 类增量、跨模态解释 | Language‑Guided CBM、Diffusion‑FSCIL |
| ⑧ | **行业/应用细分** | 医疗图像分割、海底语义分割、遥感图像标题、自动化驾驶、机器人抓取、人体动作预测 | BiPVL‑Seg、UWSegFormer、CADFormer、OpenDriveVLA、PhysPose、Visuomotor Coordination Representation（VCR） |

> **总体趋势**：  
> 1. **多模态大模型与语言指导的渗透**：大量工作把 LLM/CLIP/DINO‑v2 等视觉‑语言基座用于任务导向的细粒度控制（如 3D grounding、对象属性、自动驾驶指令）。  
> 2. **从“模型‑数据”向“模型‑物理/语义先验”迁移**：低光、退化图像、雷达体积、物理可行性等场景通过显式先验或后置约束提升真实世界适用性。  
> 3. **算力‑效率并重**：缓存剪枝、RL‑token‑pruning、线性化蒸馏、空间‑条件预测等手段在保持或提升精度的同时大幅降低 FLOPs 与显存。  
> 4. **数据瓶颈驱动的大规模基准**：暗视频、开放词汇 3D、跨域交通轨迹等新数据集出现，为上游模型提供“真实世界”检验平台。  
> 5. **安全/伦理问题显现**：性别偏见、对象幻觉、版权水印等方向的系统性分析与防护技术成为独立热点。

---

## 2. 代表性工作深度剖析（按方向归类）

### 2.1 低光 / 退化图像感知与增强  

| 论文 | 任务 | 方法核心 | 数据/实验 | 关键提升 |
|------|------|----------|-----------|----------|
| **OwlSight** | 暗视频人类动作识别 | **全阶段亮度增强** + Time‑Consistency Module (TCM) 捕获浅层时空特征并保持时间一致性；Luminance Adaptation Module (LAM) 动态调节亮度；Reflect Augmentation Module (RAM) 双路径交互提升特征利用 | 新建 **Dark‑101**（18 310 条暗视频，101 类）并在 ARID1.5、Dark‑101 等四个低光基准测试 | 在 ARID1.5 上提升 **5.36%**，在 Dark‑101 上提升 **1.72%**，实现 SOTA |
| **DSPFusion** | 退化图像融合（如红外＋可见光） | **双先验框架**：① 退化先验（每模态分离提取）② 通过扩散模型恢复的 **高质量语义先验**；两者驱动信息增强和融合 | 多模态退化场景（含噪声、雾霾等）实验，速度 **>20×** 超现有扩散融合 | 兼顾多种退化，显著提升视觉质量且计算成本低 |
| **ControlFusion** | 可控图像融合 + 复合退化 | 1）**退化成像模型**（基于 Retinex 与大气散射）生成符合真实复合退化的训练样本；2）**语言‑视觉 Prompt**：文本编码器嵌入用户指定的退化类型/强度，驱动 **Prompt‑Modulated Restoration‑Fusion** 网络 | 与 SOTA 融合方法对比，在真实复合退化下 PSNR/SSIM 明显更高 | 支持 **用户可定制** 的退化调节，兼具自动检测的 Spatial‑Frequency Adapter |
| **UnderWater SegFormer (UWSegFormer)** | 水下低质量图像语义分割 | **UIQA**（通道自注意力）提升高质量语义信号；**MAA**（多尺度聚合注意力）补偿细粒度丢失；加入 **Edge Learning Loss (ELL)** 强化边缘学习 | 在 SUIM、DUT‑USEG 两大水下数据集上分别获得 **mIoU 82.12** / **71.41**（SOTA） | 专为低光/低对比度水下环境设计，显著提升边缘清晰度 |

**共性**：均通过**显式先验（亮度、退化、语义）**引导低质量输入的特征恢复，避免仅靠端到端黑盒学习导致的细节流失。  
**差异**：OwlSight 聚焦 **时序一致性** 与 **动作分类交互**；DSPFusion/ControlFusion 强调 **跨模态融合** 与 **用户可控**；UWSegFormer 侧重 **细粒度注意力与边缘损失**。

---

### 2.2 多模态视觉‑语言模型（VLM）与开放词汇任务  

| 论文 | 任务 | 方法亮点 | 数据/基准 | 成果 |
|------|------|----------|-----------|------|
| **EagleVision** | 遥感对象检测 + 细粒度属性 | **Attribute Disentangle 模块** 学习解耦视觉 token 表达属性；配套 **EVAttrs‑95K**（95 K 条对象属性指令）与 **EVBench** 评价 | 在遥感细粒属性检测上超越传统视觉模型 | 实现 **检测 ↔ 属性理解** 双向提升 |
| **ReasonGrounder** | 开放词汇 3D 视觉定位 & 推理 | LVLM（大视觉‑语言模型）提供语言解释；**层级 3D 高斯特征场** 通过尺度自适应分组；结合 **SAM** 2D 分割与 **多视角 CLIP** 嵌入 | 新数据 **ReasoningGD**（10 K 场景，2 M 标注） | 在遮挡视角下 3D grounding 准确率显著提升 |
| **CA²ST** | 全面视频识别（视觉+音频） | 两流 **CAST**（空间‑时间交叉注意）+ **CAVA**（加入音频专家）通过 **B‑CA** 实现专家间信息互补 | EPIC‑KITCHENS‑100、Something‑Something‑V2、Kinetics‑400、UCF‑101 等 | 在所有基准上表现均衡，音频信息提升 2‑4% |
| **JavisDiT** | 同步音视频生成（JAVG） | 基于 **Diffusion Transformer (DiT)**，加入 **HiST‑Sypo** 估计层级时空同步先验；创建 **JavisBench**（10 140 条含同步标注的声画视频） | 在 JavisBench 上同步评分显著领先 | 提出 **统一音视频扩散框架**，实现高质量同步生成 |
| **VLIPP** | 物理可解释视频生成 | 两阶段：① **VLM** 生成粗糙运动轨迹（chain‑of‑thought + 物理推理）；② **VDM** 根据轨迹+噪声细化 | 视频质量、物理一致性评测均优于基线 | 首次将 **语言‑驱动的物理先验** 注入扩散视频生成 |
| **OpenDriveVLA** | 端到端自动驾驶（视觉‑语言动作） | 大语言模型 + 2D/3D 实例感知 token，**层级视觉‑语言对齐** 投影至统一语义空间；自回归解码时对 **ego‑agent 交互** 建模 | nuScenes 开环轨迹规划 + 驾驶问答 | 在轨迹规划指标上 SOTA，展示 **语言指令到动作执行** 的闭环能力 |
| **COSMIC** | CLIP 测试时自适应 | **Dual Semantics Graph (DSG)** 融合文本、粗粒 CLIP、细粒 DINOv2；**Clique Guided Hyper‑class (CGH)** 构建类关联图 | OOD 任务提升 **15.81%**，跨域生成提升 **5.33%** | 通过 **多空间语义缓存 + 图查询** 大幅提升 CLIP 的适应性 |

**共性**：利用 **大语言模型/大视觉‑语言模型** 作为 **任务指令或先验生成器**，并通过 **跨模态对齐（token 级）** 或 **图结构** 进行细粒度控制。  
**差异**：EagleVision、ReasonGrounder 侧重 **空间定位**（3D、遥感），CA²ST、JavisDiT 强调 **时序同步**（音频/跨帧），VLIPP 与 OpenDriveVLA 将 **物理/驾驶行为** 直接嵌入生成过程，COSMIC 则是 **测试时自适应** 的图结构方法。

---

### 2.3 3D 重建、姿态估计与几何推理  

| 论文 | 任务 | 创新点 | 实验/数据 | 成果 |
|------|------|--------|-----------|------|
| **AnyCam** | 从随意视频恢复相机位姿 & 内参 | **Transformer‑based feed‑forward**，利用 **不确定性 loss** + 预训练 **depth/flow** 网络，免监督；轻量 **trajectory refinement** 防漂移 | YouTube 未标注视频 + 多个 SfM 基准 | 速度显著快于传统 SfM，输出 **高精度位姿+内参** |
| **HiPART** | Occluded 3D 人体姿态提升 | 两阶段 **密集 2D 姿态生成**：① **多尺度 skeleton tokenization** + **Skeleton‑aware Alignment**；② **层级自回归** 生成层级 2D pose，后送 2D→3D 提升 | 多帧 3D HPE 基准（单帧）| 在单帧 3D HPE 上 SOTA，甚至超过多数多帧方法，参数/计算显著减少 |
| **PhysPose** | 6D 物体姿态后处理物理一致性 | 基于 **场景几何** 的 **非穿透 + 重力约束** 优化；可直接在 BOP/YCB‑Video、HOPE‑Video 上使用 | 在 YCB‑Video 上刷新 SOTA，机器抓取成功率提升 | 将 **物理约束** 融入姿态估计，提高实际机器人可用性 |
| **SpINR** | FMCW 雷达体积重建 | 频域可微分 **前向模型** + **隐式神经表示 (INR)**，仅对相关频点计算 | 对比传统 **backprojection** 与学习基线 | 分辨率、重构误差均显著优于基准，首个雷达‑INR 应用 |
| **DFI‑OmniStereo** | 全景立体深度匹配 | 将 **大规模预训练单目深度模型** 作为相对深度特征，二阶段训练（相对→尺度不变） | Helvipad 真实全景数据 | 视
