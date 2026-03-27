# 2026-03-26 · cs.CV · Part 1/1

> 论文数：163 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑26 cs.CV 研究动态报告  

**数据来源**：本报告依据 arXiv 于 2026‑03‑26 发布的 163 篇计算机视觉（cs.CV）论文标题与摘要撰写，所有信息严格取自原文，未作任何推断或补充。  

---

## 1. 整体概览  

- **论文数量**：163 篇  
- **研究方向分布**  
  - **多模态大模型 / Vision‑Language‑Action（VLA）**：≈ 30%（如 TIGFlow‑GRPO、TIES、MoE‑GRPO、SGREC、EAG‑EgoPose、V2U4Real、EagleNet 等）  
  - **生成式模型与 Diffusion / Flow Matching**：≈ 25%（如 BiFM、xLARD、Z‑Erase、Infinite Gaze Generation、Pixelis、GDPO‑Listener、VolDiT、CardioDiT、AnyID 等）  
  - **3D 重建、Gaussian Splatting 与动态场景**：≈ 15%（如 Relaxed Rigidity、MoRGS、GaussFusion、ViewSplat、Dynamic Gaussian Splatting、SE(3) B‑Spline GS 等）  
  - **自监督学习 & 表示学习**：≈ 10%（如 SurgPhase、SSL for Knee OA、PointINS、ICTPolarReal、CIV‑DG、MoRGS、Inter‑layer Rank Consistency 等）  
  - **医学影像 / 临床 AI**：≈ 8%（如 PASDiff、CARE、CIV‑DG、VolDiT、CardioDiT、DeepFAN、LANTERN、CHIRP、MED 数据集等）  
  - **数据集建设与基准**：≈ 7%（如 ICTPolarReal、SportSkills、TacSIm、CHIRP、EgoXtreme、BFMD、GeoNDC、V2U4Real、EagleNet、V2U4Real、ASK等）  
  - **鲁棒性、OOD、对抗、解释性**：≈ 5%（如 TIES、MoE‑GRPO、Hierarchical Causal Dropout、CLVA、Activation‑Matters、TANL、KGAT、RGPO、GRPO、Shell 等）  

> **热点结论**：  
1. **多模态大模型在视觉‑语言‑动作、零样本推理及跨模态检索方面仍是核心驱动力**。  
2. **生成式模型从纯扩散向流匹配（Flow Matching）、自回归扩散以及混合混合推理（Diffusion + Transformer）快速演进**，并在少步编辑、概念擦除、可解释奖励等方向突破**。  
3. **3D Gaussian Splatting 进入动态、可交互、跨视角与纹理增强阶段**，出现了“局部几何保持”“视图自适应”“稀疏运动推理”等新技术。  
4. **自监督学习在医学影像、点云、材料逆渲染等特定领域获得显著提升**，尤其是 **Domain‑Specific Pre‑training**（如医院膝 OA 数据、医院影像‑文本对）对下游任务的匹配度成为关键。  
5. **数据集与基准的规模化、跨模态、跨任务特征化**（如 ICTPolarReal、SportSkills、CHIRP、TacSIm、V2U4Real）为新方法提供了实验落脚点。  

以下按**主题**展开，先概括共性，再逐篇列出核心贡献、方法要点、实验/应用场景。  

---

## 2. 多模态大模型 & Vision‑Language‑Action（VLA）  

### 2.1 共性趋势  
- **交叉模态推理+行为生成**：多数工作在 **视觉‑语言‑动作** 三维空间上加入 **动作/轨迹预测** 或 **机器人控制**。  
- **效率提升**：**TIES**、**MoE‑GRPO**、**TIGFlow‑GRPO** 等提出 **token 选择、专家路由、交互图** 等结构，以降低 inference 延迟。  
- **零样本/跨域能力**：**SGREC**、**Zero‑shot REC**、**EAG‑EgoPose** 等通过 **scene graph**、**跨模态对齐** 或 **行为规范** 提升零样本表现。  
- **强化学习 / 奖励驱动**：**GRPO、Group‑Relative Policy Optimization** 以及 **R‑reward**、**reward‑guided flow** 在生成或预测环节加入行为约束。  

### 2.2 代表性工作  

| 编号 | 论文 | 关键创新 | 任务/场景 | 实验/数据 |
|------|------|----------|-----------|------------|
| **[1] SurgPhase** | 手术阶段识别 + 在线协作平台 | ① 自监督 ResNet‑50 预训练 ② 动态时间建模 + focal loss ③ 在线平台收集标注 | 颅垂体瘤手术视频阶段分类（81 条标注） | 90 % 准确率，优于 SOTA；平台支持大规模数据增长 |
| **[4] TIGFlow‑GRPO** | 轨迹预测 + 行为约束 | ① 条件流匹配（CFM）+ Trajectory‑Interaction‑Graph ② Flow‑GRPO：ODE→SDE ③ 复合奖励（视角社交 + 地图物理） | ETH/UCY、SDD 数据集的人群轨迹预测 | 提升长时段稳定性，生成更符合社交规范的轨迹 |
| **[6] TIES** | VLA Token 选择 | 基于 **Inter‑layer Rank Consistency** 替代单纯 attention magnitude，动态平衡 token 使用率 | CogACT + SIMPLER 机器人操作基准 | 成功率提升 6 %，Token 使用量下降 78 % |
| **[11] MoE‑GRPO** | MoE 路由强化学习 | 把专家路由视为序列决策，用 **Group Relative Policy Optimization** 学习路由策略；引入 modality‑aware router guide | 多模态图像/视频理解（多任务） | 超越传统 Top‑K 路由，显著降低专家过拟合 |
| **[17] SGREC** | 零样本指代表达理解 | 用 **query‑driven scene graph** 抽象空间关系 → LLM 推理 → 可解释目标定位 | RefCOCO/RefCOCO+/RefCOCOg 零样本基准 | Top‑1 准确率 66.78 % (RefCOCO val) 等 |
| **[52] AG‑EgoPose** | egocentric 3D 人体姿态 | 双流：空间 ResNet‑18 热图 + 动作识别 ResNet‑50 → Transformer‑decoder 融合关节 token | Egocentric 3D 姿态数据集（真实） | 达到 SOTA，细节与解剖约束保持 |
| **[70] MoRGS** | 在线动态 3DGS 运动推理 | 使用稀疏光流作为运动 cue，学习 **per‑Gaussian motion offset** 与 **confidence** | 动态多人场景（Monocular 视频） | 在保持流畅渲染的同时显著提升运动一致性 |
| **[73] V2U4Real** | Vehicle‑to‑UAV 协同感知 | 大规模真实多视角 LiDAR + RGB， 56K 帧标注 4 类目标 | 单车/多车检测、协同 3D 检测 | 跨模态协同提升感知范围与精度 |
| **[85] HiSpatial** | 3D 空间理解层次化 | 四层任务递进：几何感知 → 关系推理 → 抽象空间推理；5M 图像 + 45M 目标自动构建 3D‑VQA 对 | VLM 4D 空间推理 benchmark | 超越 Gemini‑2.5‑pro、GPT‑5 等专有系统 |
| **[90] EagleNet** | Text‑Video 检索 | **Fine‑grained Relationship Learning (FRL)** + **Energy‑Aware Matching (EAM)**；改用 sigmoid 对比 loss | MSRVTT、DiDeMo、MSVD、VATEX | 在所有基准显著领先 |
| **[112] HyDRA** | 混合记忆视频世界模型 | **Hybrid Memory**：静态背景‑动态主体双模存储；稀疏检索提升长时段一致性 | 新建 HM‑World 数据集 (59K 视频) | 在动态主体保真度与整体生成质量上显著优于现有 WM |

---

## 3. 生成式模型、Diffusion 与 Flow Matching  

### 3.1 共性趋势  
- **少步/一‑step 采样**：从 **BiFM**、**Infinite Gaze Generation** 到 **xLARD**、**Z‑Erase**，大量工作聚焦 **少步/一次逆向**，提升实时性同时保持编辑质量。  
- **概念/语义对齐**：**xLARD**、**Z‑Erase**、**xLARD** 引入 **Explainable Latent Rewards**、**Lagrangian‑Guided Erasure**，通过可解释奖励在潜在空间直接校正生成结果。  
- **跨模态控制**：**GDPO‑Listener**、**AnyID**、**CardioDiT** 通过 **Auto‑Regressive Flow Matching**、**Prompt‑driven控制** 实现细粒度运动或医学动态图像的条件生成。  
- **多尺度&纹理细化**：**Pixelis**、**MoireMix**、**Gait‑to‑Video** 等使用 **纹理/频率调制**、**Moire 干扰** 或 **高分辨率纹理解码** 改善细节保真。  

### 3.2 关键论文  

| 编号 | 论文 | 方法亮点 | 目标任务 | 实验要点 |
|------|------|----------|----------|----------|
| **[7] BiFM** | 双向流匹配 (Bidirectional Flow Matching) | 同时学习 “image→noise” 与 “noise→image” 的平均速度场；引入 **时间区间嵌入** 与 **双向一致性目标** | 少步图像编辑 & 生成 | 在多种编辑基准上优于现有少步方法，支持一次逆向 |
| **[8] Select‑Hypothesize‑Verify** | 神经元概念验证框架 | **激活分布分析** → 选取样本 → 生成概念 → 验证激活概率提升 1.5× | 神经网络可解释性 | 通过大量实验证明概念激活更可靠 |
| **[9] xLARD** | 解释型潜在奖励 (Explainable Latent Rewards) | **轻量纠正器** 对潜在空间进行结构化反馈；实现 **潜在‑到‑图像** 的可微映射 | 文本‑图像生成 & 编辑 | 在多任务上提升语义对齐与视觉逼真度 |
| **[13] Infinite Gaze Generation** | Autoregressive Diffusion for Raw Gaze | 生成 **无限时域** 原始凝视轨迹（坐标+时间戳），基于 **显著图感知视觉潜空间** 条件 | 视频凝视预测（长序列） | 长时程空间‑时间准确率显著高于现有模型 |
| **[15] Relaxed Rigidity + Ray‑Based Grouping** | 动态 Gaussian Splatting 动作约束 | **视空间光线分组**，仅对 α‑blending 权重大于阈值的 Gaussians 施加刚性约束 | 动态 3D 场景重建（单目） | 与两种基线对比，在几何一致性与渲染质量上提升 |
| **[16] Distributed Real‑Time Vehicle Control** | 分布式紧急车辆调度 | **局部信息** 近似全局优化；冲突解决保证安全 → 无需预训练 | 紧急车辆通行（仿真） | 在真实交通数据集上实现更快决策、更低对普通车辆影响 |
| **[23] GeoNDC** | 可查询神经数据立方 (Neural Data Cube) | 将 20 年 MODIS 记录压成 **隐式 spatiotemporal field**（0.44 GB），支持随时查询与连续时间重建 | 行星尺度 Earth Observation | 对 Sentinel‑2 2 km 云遮挡恢复 R²>0.85；压缩率 95:1 |
| **[24] MoRGS** | 每 Gaussian 运动推理 | 稀疏光流 + **motion offset field** + **confidence**，分离动态/静态 Gaussians | 在线 4D 重建（实时
