# 2024-07-23 · cs.CV · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑23 cs.CV 研究动态报告**  
（共 88 篇论文，约 3000 字，全部基于摘要信息，未进行任何臆造）

---

## Ⅰ. 热点方向概览

| 方向 | 关键技术 / 关键词 | 代表性论文（篇号） |
|------|-------------------|-------------------|
| **3D 视觉与点云** | 轻量化 3D 语义分割、点云记忆压缩、混合表示（Mesh + Gaussian） | 1、10、13、46、50、59、76 |
| **扩散模型在生成与推理中的新用途** | Diffusion Prior、条件扩散、全局‑局部协同、扩散‑驱动的 TTA | 2、3、4、11、17、18、24、31、52、63、70 |
| **多模态学习 & 缺失模态鲁棒** | 跨模态蒸馏、统一输入、动态 curriculum、模态自适应 | 9、14、21、23、45、60、66 |
| **Transformer / 注意力创新** | Mamba‑Transformer 混合、Channel‑Partitioned 窗口、层级跨模态、架构搜索 | 4、19、22、27、31、53、55、57 |
| **领域适应 / 源‑自由 / 测试时自适应** | Amort化推断、记忆蒸馏、对抗采样、平衡记忆、分布感知采样 | 3、13、30、45、49、57、71、77 |
| **医学影像 & 生物信息** | 逐层自适应学习、神经坍塌、掩码‑对抗、泛化不确定性 | 5、12、25、38、47、48、62、69、86 |
| **检测 / 小目标 / 高效推理** | 稀疏检测头、切片‑级特征复用、视角‑自适应、低延迟 | 44、45、58、76、80 |
| **视觉大模型 / MLLM** | 高分辨率图像感知、跨模态生成、比较推理基准 | 15、28、32、41、42、43、71、82、83 |
| **新型 Benchmark / 数据集** | 大规模标注、全尺度评估、元学习基准 | 33、40、69、71、73、74、81、83、84 |

> **趋势**：  
> 1️⃣ **“扩散+先验”** 逐渐从纯生成任务渗透到逆向任务（如逆向推理、点云 TTA）与跨模态对齐。  
> 2️⃣ **混合 2D/3D、Mesh + Gaussian** 等多表征融合成为高保真 3D 重建的主流。  
> 3️⃣ **统一输入（文本→视觉）** 与 **缺失模态自适应** 被广泛用于提升多模态系统的鲁棒性。  
> 4️⃣ **轻量化+高效注意力**（Mamba、Channel‑Partitioned、窗口扩展）在资源受限场景（移动端、IoT）得到重点关注。  
> 5️⃣ **源‑自由、测试时自适应** 与 **分布感知正则化** 为解决数据隐私与分布漂移提供了新思路。  

---

## Ⅱ. 代表性工作细分

### 1️⃣ 3D 语义分割与点云效率（1、10、13、46、50、59、76）

| 论文 | 核心贡献 | 方法亮点 | 任务/数据集 |
|------|----------|----------|--------------|
| **1** “Augmented Efficiency…” | 首次将 **2D → 3D** 语义分割通过 **extrusion** 融合，实现 **1.347 × 加速** 与 **≈ 43%** 内存缩减。 | 2D 语义分割 → 3D 点云子空间压缩；基准 **DeepViewAgg**（KITTI‑360）验证 IoU 领先 6 类。 | 3D 语义分割 |
| **10** “Integrating Meshes and 3D Gaussians…” | 将 **房间布局网格** 与 **对象 Gaussian** 融合，利用 **SAM Mask loss** 明确划分实例对应的原语。 | 通过 **SAM** 引导的掩码约束避免布局‑纹理冲突；新增 **不重置 opacity** 的密集化阶段提升细节。 | 3D 室内重建 |
| **13** “CloudFixer” | **Test‑time 输入适配**（TTA）专为点云设计，**不回传** 扩散模型、只优化几何变换参数，显著提升噪声/分布漂移鲁棒性。 | 结合 **几何约束目标** 与 **在线模型对齐**；实现了 3D 点云 TTA 的高效实现。 | 点云分类/分割 |
| **46** “MonoWAD” | **天气自适应扩散** 为单目 3D 目标检测提供 **weather‑codebook** 与 **diffusion‑enhancement**，在雾天保持检测性能。 | 通过 **weather‑reference feature** 引导扩散层，加入 **天气自适应增强 loss**。 | 单目 3D 目标检测（自动驾驶） |
| **50** “HDRSplat” | 将 **3DGS** 直接在 **14‑bit Raw** HDR 图像上训练，提出 **线性 HDR loss** 与 **点云初始化独立** 技术，实现 15 min/场景的超快重建。 | 不增大球谐函数阶数，利用 **Rasterization 调优** 抑制 low‑texture 区的依赖。 | HDR 3D 重建 |
| **59** “DHGS” | **Decoupled Hybrid Gaussian Splatting** 为驾驶场景提供 **路面 + 非路面** 双层渲染，使用 **SDF** 约束路面几何并引入 **深度‑排序混合**。 | 通过 **像素‑级混合器** 和 **辅助传输/一致性 loss** 消除边界伪影。 | 驾驶场景新视角合成 |
| **76** “What Matters in Range View 3D Object Detection” | 系统性剖析 **range‑view** 检测瓶颈：特征维度、3D‑IoU vs 分类 loss、密度均衡采样。提出 **简化的 range‑subsampling + 分类 loss**，在 Waymo 上提升 **AP + 2.2%**，实现 **10 Hz** 推理。 | 证明许多复杂的 range‑view 改进其实并非必要，提供 “最小有效集合”。 | Lidar range‑view 检测 |

> **技术演进**：从纯点云卷积向 **2D‑辅助 + 3D‑紧凑**、从 **离线渲染** 向 **实时、HDR、天气自适应** 迁移；**SAM** 与 **扩散** 逐步渗透为几何约束的高质量指导。

---

### 2️⃣ 扩散模型的多元化应用（2、3、4、11、17、18、24、31、52、63、70）

| 论文 | 任务 | 创新点 | 实验/数据 |
|------|------|--------|-----------|
| **2** “Fréchet Video Motion Distance (FVMD)” | **视频生成质量评估**（运动一致性） | 基于 **关键点追踪** 的运动特征 + **Fréchet 距离**；人类实验表明与感知匹配度最高。 | 大规模 VQA 人类调研 |
| **3** “Diffusion Prior‑Based Amortized Variational Inference (DAVI)” | 逆向问题（去模糊、超分辨率、缺失） | **Amort化**：一次前向网络映射测量 → **隐式后验**，实现 **单步采样**，跨测量泛化。 | Gaussian deblur / 4× SR / box inpainting |
| **4** “MxT: Mamba × Transformer for Image Inpainting” | 图像填补 | **Hybrid Module (HM)** 把 **Mamba**（线性复杂度） 与 **Transformer** 结合，实现 **像素‑和‑patch‑双层交互**。 | CelebA‑HQ、Places2‑standard |
| **11** “DiffUp” | **Few‑Shot 分割**（像素、scribble、box、text） | **Backbone‑agnostic** 先把任意标注转为 **噪声‑级先验**，再用 **Diffusion 条件生成**；加入 **不确定性‑感知融合**。 | 多模态 FSS 基准 |
| **17** “Diff‑Shadow” | **阴影去除** | **并行 UNet**：局部分支做噪声估计，全局分支提供低分辨率阴影‑自由图；**Reweight Cross‑Attention** 融合全局信息。 | ISTD、ISTD+、SRD（PSNR + 1.36dB） |
| **18** “OutfitAnyone” | **虚拟试衣（VTON）** | **双流条件扩散** 处理 **姿态、体型** 与 **服装变形**，支持 **动漫 → 真实** 多场景。 | 示例视频、GitHub |
| **24** “DreamDissector” | **文本到 3D（多物体）** | 引入 **Neural Category Field (NeCF)** 对输入 NeRF 进行 **对象级解耦**；**Category Score Distillation Sampling (CSDS)** + **Deep Concept Mining** 消除概念缺口。 | 多对象 NeRF → 独立纹理网格 |
| **31** “DeepClean” | **图像失真自动诊断 + 算法选择** | 两层 **Sequential Planning**：上层分类失真类型，下层选取外部算法，单次前向即可循环迭代。 | 在 COCO 上提升目标检测鲁棒性 |
| **52** “DreamVTON” | **3D 虚拟试衣（个性化）** | 将 **多概念 LoRA** 与 **DensePose‑Guided ControlNet** 融合，实现 **姿态一致性** 与 **几何‑纹理分离**，并用 **模板‑优化** 防止多视角冲突。 | 文献对比、定量评估 |
| **63** “MovieDreamer” | **长时视频生成**（电影级） | **层次化**：自回归网络生成视觉 token 序列 → **Diffusion 渲染** 生成高质量帧；使用 **多模态脚本** 保证情节、角色一致。 | 多种电影体裁实验 |
| **70** “Diffusion Models for Monocular Depth Estimation” | **单图深度估计（OOD）** | 使用 **文本‑到‑图像扩散** 生成 **带挑战的合成场景** + **深度感知控制**，再 **自蒸馏** 细化原网络。 | 合成 OOD 基准实验 |

> **共性**：把 **扩散** 视作 **强先验**（视觉、几何、语言），通过 **条件约束**、**多阶段优化**、**单步采样** 等方式，使其不再局限于“纯生成”，而是服务于 **逆向推理、跨模态映射、鲁棒增强**。

---

### 3️⃣ 多模态学习、缺失模态与跨模态蒸馏（9、14、21、23、45、60、66）

| 论文 | 任务 | 关键方法 | 亮点 |
|------|------|-----------|------|
| **9** “Learning Trimodal Relation for AVQA with Missing Modality” | AVQA（音视频问答） | **RMM 生成器** + **RMMR loss** 捕捉跨模态关系；**AVR diffusion** + **AVE loss** 增强音视特征。 | 在模态缺失时仍保持答案准确 |
| **14** “LiCROcc” | **Radar‑驱动语义占用预测**（SSC） | **三阶段 BEV 融合** + **跨模态蒸馏模块 (CMRD/BRD/PDD)** 将 LiDAR‑Camera 的丰富语义迁移到 **Radar‑only** 与 **Radar‑Camera**。 | 在 nuScenes‑Occupancy 上 mIoU 提升 22.9%~44.1% |
| **21** “Chameleon” | 多模态学习（文本
