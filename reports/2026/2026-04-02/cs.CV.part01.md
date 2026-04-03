# 2026-04-02 · cs.CV · Part 1/1

> 论文数：146 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑02 计算机视觉（cs.CV）当日研究动态报告  

**数据来源**：本报告基于 arXiv 2026‑04‑02 当日公开的 146 篇 cs.CV 论文的标题与摘要，所有信息严格来源于原文，未做任何虚构或推断。  

---

## 📌 目录 
1. 【热点方向概览】  
2. 【代表性工作与细分主题】  
   - 2.1 多模态融合与跨域适应  
   - 2.2 动态场景重建、4D 渲染与 Gaussian Splatting  
   - 2.3 长视频理解、视频生成与评估基准  
   - 2.4 医学影像自监督、3D 重建与安全  
   - 2.5 空天遥感、跨视角定位与几何推理  
   - 2.6 人机交互、机器人感知与行为规划  
   - 2.7 新颖评估指标、模型安全与鲁棒性  
3. 【值得关注的趋势】  
4. 【结论与展望】  

---

## 1️⃣ 热点方向概览  

| 序号 | 方向 | 涉及论文（≈） |
|------|------|----------------|
| 1 | **多模态融合 / 跨域适应** | 3, 6, 9, 15, 46, 53, 71, 90, 121, 126, 136, 138 |
| 2 | **动态场景重建、4D 渲染、Gaussian Splatting** | 4, 12, 14, 24, 56, 77, 79, 141 |
| 3 | **长视频大模型、视频生成与评估** | 5, 20, 27, 30, 43, 54, 95, 112, 115, 127 |
| 4 | **医学影像自监督、3D 重建、健康监测** | 13, 34, 42, 71, 75, 118, 122, 134, 137, 142 |
| 5 | **空天遥感、跨视角定位、几何推理** | 7, 10, 17, 33, 35, 57, 58, 66, 82, 104, 130 |
| 6 | **机器人感知、交互与行动规划** | 1, 2, 8, 18, 21, 23, 28, 30, 45, 52, 55, 70, 73, 79, 101, 106, 124, 128, 139 |
| 7 | **评估方法、鲁棒性、对抗安全** | 5, 8, 19, 24, 29, 31, 39, 44, 57, 70, 94, 108, 131, 132, 133, 140, 145, 146 |

> **总体趋势**：2026 年 4 月份的 CS.CV 论文呈现“三高”特征——**多模态**（视觉 + 文本 / 语音 / 触觉），**跨域/跨模态适应**（从卫星、雷达到医学影像），以及**大模型 + 生成**（视频、3D、交互）。与此同时，**安全、可解释、可靠性**的评估工作快速增长，形成了对前沿技术的“验证”和“落地”双向驱动。

---

## 2️⃣ 代表性工作与细分主题  

### 2.1 多模态融合与跨域适应  

| 论文 | 任务/场景 | 方法亮点 | 实验/结果 |
|------|-----------|-----------|------------|
| **Cross‑Domain Vessel Segmentation via Latent Similarity Mining and Iterative Co‑Optimization** (3) | 视网膜血管分割（跨域） | 预训练 Conditional Diffusion + 逆向确定性映射 → 领域无关原型；生成‑分割网络交叉迭代优化 | 在显著的模态差异（CT ↔ 彩色眼底照）上创下 SOTA |
| **Harmonized Tabular‑Image Fusion via Gradient‑Aligned Alternating Learning** (6) | 表格+图像融合 | GAAL：交替单模学习 + 不确定性驱动的跨模梯度手术，实现梯度对齐 | 在 ICME26‑GAAL 基准上超越多种 SOTA；对缺失表格特征亦保持稳健 |
| **Mitigating the ID‑OOD Tradeoff in Open‑Set Test‑Time Adaptation** (9) | 开放集 TTA（ID 与 OOD 同时出现） | 引入角度损失 + Feature‑Norm Loss，抑制 OOD logits，保持 ID 的 entropy‑minimization | CIFAR‑10‑C / ImageNet‑C 等四大噪声基准上兼顾 OOD 检测与 ID 分类 |
| **Ranking‑Guided Semi‑Supervised Domain Adaptation for Severity Classification** (46) | 医疗严重度分级（少标多未标） | 利用跨域排序对齐（Cross‑Domain Ranking） + 连续分布对齐（Continuous Distribution Alignment） | 在溃疡性结肠炎、糖尿病视网膜病变两大任务上显著提升 |
| **Geographical‑Free Training for Drone‑View Geo‑Localization** (7) | UAV‑视角定位（不依赖卫星） | 3D Gaussian Splatting → 伪正射影像 → DINOv3‑Fisher 向量聚合 | 在 University‑1652、SUES‑200 上缩小了与基于卫星训练的差距 |
| **Semantic‑HOI Open‑Vocabulary Evaluation Metric (SHOE)** (8) | 开放词汇 HOI 检测评估 | 将动词、对象分别与多 LLM 语义相似度融合生成分数 | 与人工标注的相关度提升至 85.73% |
| **Open‑Set Test‑Time Adaptation (ROSETTA)** (9) 已在上表出现，此处仅补充：通过角度正则与特征范数抑制 OOD，提升安全感知。 |
| **TOL: Textual Localization with OpenStreetMap** (17) | 文本 → OSM 2D 定位 | TOLoc：粗定位 → 细化双阶段语义‑方向特征对齐 | 在 Boston、Karlsruhe、Singapore 区块上 5 m 误差提升 6‑10% |
| **Satellite‑Free Training (SFT) for Drone‑View Geo‑Localization** (7) 与 **Unifying UAV Cross‑View Geo‑Localization via 3D Geometric Perception** (33) 均提出**几何正交化**思路，实现从 UAV‑序列到伪正射影的端到端检索。 |
| **Ultra‑Low‑Effort Jailbreak Attacks Against Text‑to‑Image Safety Filters** (57) | 安全过滤评估 | 提出 5 类 Prompt‐Driven 攻击（艺术化、材料替换等） | 在 7 大 T2I 系统上成功率最高 74.47% |
| **SafeRoPE** (44) | Transformer‑Flow 文本‑图像安全 | 通过 Head‑wise RoPE 旋转抑制 unsafe subspace | 在 MMDiT 系列上实现安全‑质量两侧 SOTA |

**共性**：这些工作围绕“**模态差异**”与“**标签缺乏/分布漂移**”两大痛点，普遍采用 **对齐/正则化**（梯度对齐、角度正则、跨模态相似度）或 **生成‑判别协同**（Diffusion ↔ Segmentation）来提升跨域鲁棒性。  

**差异**：  
- 3 侧重 **扩散模型** 来产生领域无关的血管原型；  
- 6 引入 **不确定性驱动的梯度手术**，在梯度层面解决冲突；  
- 9/46 则从 **损失函数**（角度、排序）出发兼顾 ID 与 OOD；  
- 7/33 /17 通过 **几何正交化** 将多视角 UAV 图像映射到统一的正射空间，实现跨视角检索。  

---

### 2.2 动态场景重建、4D 渲染与 Gaussian Splatting  

| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **ReFlow: Self‑correction Motion Learning for Dynamic Scene Reconstruction** (4) | 单目动态 4D 重建 | 完整规范空间构建 + 动态‑静态分离建模 + Self‑correction Flow Matching（Full Flow + Camera Flow） | 超越现有单目方法，在多场景上实现更稳健的 3D/运动估计 |
| **F3DGS: Federated 3D Gaussian Splatting for Decentralized Multi‑Agent World Modeling** (12) | 多机器人分布式 3D 重建 | 联邦化训练：固定几何 scaffold、仅优化外观属性、可见性感知聚合 | 在自建室内 LiDAR‑RGB‑IMU 数据集上可比中心化方案，通信开销大幅降低 |
| **Director: Instance‑aware Gaussian Splatting for Dynamic Scene Modeling and Understanding** (24) | 动态场景 4D + 实例语义 | 通过实例 mask + LLM‑句向量监督 Gaussian 的语义特征；光流驱动时间一致性 | 同时实现高保真渲染、实例分割与开放词汇查询 |
| **GS²: Graph‑based Spatial Distribution Optimization for Compact 3D Gaussian Splatting** (56) | 3DGS 记忆压缩 | ELBO‑驱动自适应稠密化 + Opacity‑aware 剪枝 + 图结构点位迁移 | 在保持 PSNR 的前提下只用 12.5% Gaussians，显著提升内存/速度 |
| **FaCT‑GS: Fast and Scalable CT Reconstruction with Gaussian Splatting** (49) | CT 重建（医学） | 优化 voxelization & rasterization、Fast‑fit Gaussians 作为先验 | 4×–13× 加速相较于 SOTA Gaussian‑CT 方法 |
| **Reshaping Gaussian Splatting for Loud‑Dynamic Scenes (TrackerSplat)** (141) | 动态 3DGS + 大位移追踪 | 先用点追踪提供 3D 高速位移线索，再做 Gaussians 初始化 | 在高速运动视频上显著降低 fade‑recoloring，提升并行吞吐 |
| **ProDiG: Progressive Diffusion‑Guided Gaussian Splatting for Aerial‑to‑Ground Reconstruction** (79) | 从航拍到地面视角的 3D 重建 | 逐级生成中间高度视图 + 几何感知因果注意力注入 epipolar 约束 | 在极端视角差异下比纯 3DGS/Diffusion 方案更稳健 |
| **Res<ins>**: **ResFlow** (4) 与 **ReFlow** 采用 **自校正流匹配**，与 **TrackerSplat**（141）共同体现 “**先估运动再建模**” 的新范式。  

**趋势**：从“**单机渲染**”向“**分布式协同**”跨机器人、跨场景演进；从“**高密度 Gaussians**”到 **图‑优化稀疏化**（GS²）体现 **内存‑效率‑质量三位一体** 的新要求；从 “**局部姿态‑轨迹**” 到 “**全局语义‑实例**” 的统一建模（Director）预示 **3D + 语言** 融合的下一个研究热点。

---

### 2.3 长视频理解、视频生成与评估基准  

| 论文 | 场景 | 方法/基准 | 核心发现 |
|------|------|-----------|----------|
| **VideoZeroBench** (5) | 长视频 QA (500 Q × 13 域) | 5‑层证据评估：答案 → 时序定位 → 空间定位 | 当加入完整的时空证据约束，主流 Video‑MLLM（Gemini‑3‑Pro）准确率跌至 1% 以下，暴露“表层回答”假象 |
| **DynaVid** (20) | 高动态视频合成 | 合成运动（光流）+ 两阶段：运动生成 → 受控视频渲染 | 在剧烈人体动作与极端相机运动上实现显著的真实感提升 |
| **Bidirectional Cycle Consistency for Reversible Interpolation** (27) | 视频插帧 | 双向生成 + Directional Token 条件 + Curriculum 训练 | 循环一致性提升长序列平滑度，保持单向推理成本不变 |
| **HARMONIZED Tabular‑Image Fusion** (6) 已在 2.1 列出，此处不重复。 |
| **SteerFlow: Steering Rectified Flows for Faithful Inversion‑Based Image Editing** (30) | 基于 Flow 的图像编辑 | Amortized Fixed‑Point Solver + Trajectory Interpolation + Adaptive Masking | 在 FLUX‑1‑dev 与 SD3‑Medium 上实现更高的保真度与多轮编辑能力 |
| **Heterogeneous Token Pruning for Video LLMs – HieraVid** (54) | Video‑LLM 加速 | 多层级分段‑帧‑层剪枝，保留关键多样性 | 只保留 30% token 时仍保持 98%‑99% 的性能 |
| **GroundVTS** (95) | 视频时间定位（VTG） | Query‑Guided Visual Token Sampling + 结构化非均匀采样 | 在 VideoMME、VSI‑Bench 上提升 mIoU + mAP 超过 7‑12 点 |
| **SimpleStream** (112) | 连续流式视频理解 | Sliding‑window基准（仅最近 N 帧） | 与复杂记忆模型相比，以 4 帧为窗口已匹配或超越 13 种基线，突显 “**最近帧感知**”的强大基线价值 |
| **STRIVE** (43) | 视频 QA 强化学习 | 多时空变体 + 重要性感知采样 | 在 6 大视频推理基准上显著提升，证明 “结构化时空探索” 对 RL 稳定性有关键作用 |
| **VideoMME、TempCompass 等** 关联评测均在以上基准中出现。  

**共同点**：**证据可解释性**成为评估重点——从 VideoZeroBench、SHOE 到 GroundVTS，都在尝试让模型 **显式定位** 所依据的时空证据，且 **双向一致性**（27）以及 **循环约束** 被证明有助于防止漂移。  

**差异**：  
- 5（VideoZeroBench）侧重 **评测**，提供了细粒度的
