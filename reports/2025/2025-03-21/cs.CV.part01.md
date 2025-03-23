# 2025-03-21 · cs.CV · Part 1/1

> 论文数：105 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑03‑21 计算机视觉（cs.CV）日度研究动态报告  

> **报告撰写原则**  
> 1. **严格依据摘要**，不加入任何未出现的推断。  
> 2. **专有名词、模型、数据集、方法名称均保留英文原文**（如 *ConvMixer、LoRA、CLIP* 等）。  
> 3. **信息密度高**：每篇论文均给出任务场景、核心创新、关键实验结论。  
> 4. **结构化呈现**：热点方向 → 代表性工作 → 新颖方法 → 值得关注的趋势。  
> 5. **科普说明**：在每个小节的开头用通俗语言解释该方向的技术要点，帮助非专业读者快速把握核心概念。  

---

## 一、热点方向概览（根据 105 篇摘要的共性聚类）

| 方向 | 代表性技术关键词 | 典型任务 | 关键亮点 |
|------|----------------|----------|----------|
| **1. 空间‑通道混合与模型鲁棒性** | 2D Convolution、Spatial Mixer、Channel Mixer、Random Spatial Mixing | 图像分类、对抗鲁棒性、像素‑shuffle 解码 | 发现固定随机空间混合即可保持性能并提升鲁棒性（论文 [1]）。 |
| **2. 记忆‑注意力机制在目标跟踪 / 视频理解** | 动态注意力、时空记忆网络、Dynamic Attention Mechanism、Spatiotemporal Memory Network、DASTM | 实时目标跟踪、遮挡 / 形变应对 | 引入可微分通道‑空间注意力并通过轻量 gating 进行资源自适应分配（论文 [2]）。 |
| **3. 神经形态硬件与事件‑驱动视频处理** | Spiking Neural Networks、Sigma‑Delta 编码、Region Masking、Loihi 2 | 视频对象检测、能耗‑延迟优化 | 通过输入端区域掩码削减约 60% 计算，能耗‑延迟提升 1.65×（论文 [3]）。 |
| **4. Vision‑Language Model (VLM) 在城市/3D 场景的零/少样本应用** | OpenCity3D、Zero‑shot、Few‑shot、multi‑view aerial reconstruction | 人口密度、建筑年代、房价、噪声、犯罪率等城市分析 | 将 VLM 从室内/自动驾驶迁移到城域尺度高级语义任务，展示强大的 zero‑shot 能力（论文 [4]）。 |
| **5. 多专家+大语言模型驱动的医学图像去噪** | Agent‑Integrated Denoising Experts、A‑IDE、BiomedCLIP、LLM Agent | 低剂量 CT（LDCT）去噪、跨解剖通用性 | 三个部位专用 RED‑CNN 在 LLM 决策下自动路由，显著提升 RMSE/PSNR/SSIM（论文 [5]）。 |
| **6. 细粒度无监督/增量学习** | Fine‑grained GCD、PartGCD、Adaptive Part Decomposition、Part Discrepancy Regularization、RoSE、Test‑time Semantic Evolution | 类别发现、增量学习、避免遗忘 | 通过自动部件抽取 + 对比学习的局部约束实现细粒度 GCD 最佳；在 NECIL 中使用测试时语义漂移补偿实现显著记忆恢复（论文 [6],[7]）。 |
| **7. Diffusion / 大模型安全、控制与编辑** | SAFER、Subspace Projection、LoRASculpt、Safe Diffusion、VCtrl、PP‑VCtrl、VQToken、Halton Scheduler、CLIP‑PGS、UniCon、ProDehaze、DDB | 文本→图 / 文本→视频生成、概念擦除、细粒度编辑、控制信号注入、去雾、消除偏见 | 通过概念子空间投影实现彻底概念删除（[14]）；稀疏 LoRA + 冲突正则化提升 MLLM 知识协调（[15]）；Halton 低差异序列提升 MaskGIT 采样质量（[50]）；VCtrl 实现多模态控制信号统一注入（[39]）。 |
| **8. 3D 高效渲染与 Gaussian Splatting** | 3D Gaussian Splatting、RigGS、OMG、DroneSplat、Instant Gaussian Stream、ProtoGS、Optimized Minimal 3D Gaussian Splatting、RigGS | 新视角合成、实时渲染、驱动式编辑、稀疏传输、云端/移动部署 | 通过骨架‑驱动变形建模可编辑的 3D‑Gaussian（[11]）；OMG 通过子向量量化将存储削减 50% 并实现 600+ FPS（[24]）；IGS 使用 Anchor‑driven Motion Net 实现 2 s/帧流式重建（[37]）。 |
| **9. 多源/跨模态融合（卫星‑地面、LiDAR‑视觉‑热、RGB‑RAW 等）** | SGFormer、Satellite‑Ground Fusion、RAW‑Adapter、RAW‑Bench、R‑LiViT、R‑LiViT、Stereo‑Radar Super‑Resolution（R2LDM） | 语义场景补全、跨域检测、RAW 图像恢复、VRU 检测 | 首创卫星‑地面双视角 SSC（[12]）；RAW‑Adapter 用可学习 ISP 适配 RAW 并提供新 Benchmark（[41]）；R‑LiViT 融合 LiDAR、RGB、热感实现 VRU 感知（[58]）。 |
| **10. 视频理解、对齐、动作分割** | Joint Self‑Supervised Video Alignment、Optimal Transport、Action‑Reaction Flow Matching、Temporal‑Guided SNN、Video LLM、TEMPLE、VQToken | 视频对齐、动作分割、长程时序建模、文本‑视频匹配 | 统一 OT 框架一次性完成对齐+分割（[13]）；ARFlow 用 Flow‑Matching + 物理约束提升交互动作质量（[34]）；TEMPLE 通过 Test‑time Preference Optimization 强化 Video LLM 的时间推理（[25]）。 |
| **11. 领域自适应 & 样式去偏** | Style Deconfounding Causal Learning、SDCL、Style‑guided Expert Module、Back‑door Adjustment、Dynamic DPO、Adaptive‑DPO | 多域 / 单域泛化、少数族群偏差抑制 | 通过因果图建模风格作为混淆因子，实现更稳健的 domain‑generalization（[16]）；Adaptive‑DPO 在 Diffusion‑DPO 中加入少数样本权重，提升生成多样性（[23]）。 |
| **12. 数据集/基准与评测框架** | TSOD10K、RAXO‑DET‑COMPASS、MP‑ReID、E‑VOD、ETVA、Hi‑ALPS、COLAB‑SfM、PE‑CLIP、VQToken‑TokDense、DeCon、PRO‑DSC、Hi‑ALPS、EPTA | 城市显著目标、X‑ray 检测、跨模态 ReID、视频‑文本对齐、激光雷达鲁棒性、协同 SfM、动态图像检索 | 诸多新基准为特定任务提供统一评测平台（如 TSOD10K 用于交通显著检测[21]、RAXO‑DET‑COMPASS 为 X‑ray 开放词检测提供 300+ 类标注[48]）。 |

> **科普小结**：  
> - *Spatial‑Channel Mixing*：传统卷积一次性混合空间与通道信息，最新研究把二者拆开，发现“空间混合”可固定，模型仍保性能且更抗攻击。  
> - *Diffusion 控制*：生成模型在噪声空间迭代，加入子空间投影、控制信号或稀疏 LoRA，可实现概念删除、精细编辑、低计算成本。  
> - *3D Gaussian Splatting*：用高斯体素表示场景，天然支持实时渲染；最近工作在“骨架驱动”“最小化高斯数”“流式更新”等方面大幅提升效率。  

---

## 二、代表性工作细分解读

### 1. 空间‑通道混合的全新视角（论文 [1]）  
- **核心发现**：在 ResNet 与最新 ConvMixer 中，将 **Spatial Mixer** 固定为随机初始化（不再学习）仍能保持分类精度；同时模型对对抗噪声更鲁棒。  
- **实验**：对 ImageNet 分类、像素‑shuffle 解码任务均验证该现象。  
- **意义**：提示 **空间混合** 主要提供信息“通道”，其可学习性对最终性能贡献有限，为后续 **可解释/轻量化** 设计提供理论依据。  

### 2. 动态注意力驱动的时空记忆目标跟踪（论文 [2]）  
- **创新点**  
  1. **差分动态注意力**：依据模板‑记忆之间的时空相关性，自适应调节通道‑空间注意力权重。  
  2. **轻量 gating 网络**：根据目标运动状态分配计算资源，高效聚焦于难样本。  
- **结果**：在 OTB‑2015、VOT‑2018、LaSOT、GOT‑10K 四大基准上实现 **SOTA** 的成功率与鲁棒性，同时保持实时帧率。  

### 3. 区域掩码提升 Neuromorphic 视频处理（论文 [3
