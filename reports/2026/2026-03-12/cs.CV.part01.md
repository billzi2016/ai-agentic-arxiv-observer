# 2026-03-12 · cs.CV · Part 1/1

> 论文数：137 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑03‑12 计算机视觉（cs.CV）日度研究动态报告**  
*共 137 篇论文（第 1/1 部分），全部基于公开摘要，信息真实可靠。*  

---  

## 1. 本日热点方向概览  

| 序号 | 方向 | 论文数量 | 关键技术关键词 |
|------|------|----------|-----------------|
| Ⅰ | **三维重建、姿态估计与几何驱动的渲染** | 15 | Fringe‑Projection、Gaussian Splatting、4D Radar‑Camera 融合、物理可控 Diffusion、动态场景 4D 重建 |
| Ⅱ | **医学影像分割/诊断 & 多模态医学大模型** | 22 | Vision‑Language Adaptation、CT/ MRI/ PET 多任务、Test‑Time Adaptation、跨域自监督、稀疏标注 |
| Ⅲ | **大规模视觉‑语言模型（VLM） & 多模态大模型（MLLM）** | 30 | Cross‑City 泛化、概念擦除、背部门检测、偏见定位、可解释检索、蒸馏、Zero‑Shot 泛化 |
| Ⅳ | **视频理解、密集视频字幕、时序生成** | 18 | Dense Video Captioning、角色特定查询、显著性引导、事件驱动采样、流式推理 |
| Ⅴ | **Diffusion / GAN 生成模型的控制、加速与质量提升** | 20 | Manifold‑Optimal Guidance、DyWeight、Coarse‑Guided h‑Transform、Few‑Step采样、动态梯度加权、训练‑免费加速 |
| Ⅵ | **安全、可靠性、偏见与幻觉诊断** | 12 | INFACT、OSCBench、BackdoorIDS、INFACT‑Resist Rate、HomeSafe‑Bench、Bias‑Head定位 |
| Ⅶ | **边缘/移动端、高效推理** | 10 | Mobile‑GS、UCAN、PicoSAM3、MedPruner、DyWeight、ELIT、HiAP、BiGain |
| Ⅷ | **几何约束的生成（CAD、材质、场景）** | 9 | FutureCAD、PolyCrysDiff、AstroSplat、RiskMV‑DPO、LaMoGen、H​oi3DGen、SceneAssistant |
| Ⅸ | **自监督 / 表征学习的跨域迁移** | 9 | I‑JEPA / DINOv2 / MAE 在自动驾驶、OSMDA、Cross‑City、CrossEarth‑SAR、GDO、SEGP‑CL |
| Ⅹ | **其它创新** | 12 | 交叉视角注册、滚动快门 SfM、全局相位检索、动态梯度加权、结构化算子、焦点检测、行为  VL​M、低光 / 去雨 / 超分辨、相对‑时间歧义等 |

> **总体趋势**  
> 1. **几何/物理先验渗透**：从传统三维测量（论文 [1]）到 Gaussian Splatting 在移动端 ([19])、从 3D Gaussian Splatting 到 Physics‑Based 反射模型 ([67])，几何约束正成为生成与重建的统一语言。  
> 2. **大模型适配的细粒度诊断**：大量工作围绕 **“何时、何处出错”**（DORI、INFACT、OSCBench、BackdoorIDS、Bias‑Head）展开，推动了可解释与安全评估基准的快速完善。  
> 3. **跨模态自监督与跨域迁移**：自监督视觉表征（I‑JEPA、DINOv2、MAE）在自动驾驶跨城市 ([4])、卫星 SAR 跨域 ([71])、遥感 VLM ([55]) 中显著提升鲁棒性。  
> 4. **效率与边缘部署**：Mobile‑GS、PicoSAM3、MedPruner、DyWeight、ELIT 等方法通过 **结构化剪枝、共享特征、动态梯度加权**，实现数倍到数十倍的加速，表明“高质量 + 实时”已从设想走向可实现。  
> 5. **任务特化的生成控制**：从 **Manifold‑Optimal Guidance**、**RiskMV‑DPO** 到 **Event‑Driven Video Generation**，越来越多的工作在采样层面注入 **目标函数的几何/风险/事件约束**，使生成模型从“画图”转向“做决定”。  

---  

## 2. 代表性工作细分  

下面按照前文的热点方向，对每篇论文的 **核心贡献、方法要点、任务场景及实验亮点** 进行归纳。为保持信息完整，所有专有名词均保留原文。

### Ⅰ. 三维重建、姿态估计与几何驱动渲染  

| 编号 | 题目 | 核心贡献 | 方法特点 | 任务/数据 | 关键实验 |
|------|------|----------|----------|-----------|----------|
| 1 | **High‑Precision 6DOF Pose Estimation via Global Phase Retrieval in Fringe Projection Profilometry for 3D Mapping** | 将全局标定投影仪的相位信息用于 DFP 系统的姿态解算，摆脱对稠密特征的依赖，实现 **亚毫米定位**。 | 基于全局投影相位约束的 PnP‑style 目标函数；采样不敏感的理论证明。 | 大规模多百万点 DFP 点云；实验验证 sub‑mm 误差、强鲁棒性。 |
| 19 | **Mobile‑GS: Real‑time Gaussian Splatting for Mobile Devices** | 第一次在移动端实现 **实时 3DGS**，核心是 **无排序的深度感知渲染** + 神经视角依赖增强、球谐向量蒸馏与贡献式剪枝。 | 深度感知的 order‑independent 渲染；第一层 spherical‑harmonics 蒸馏；向量量化压缩。 | 在 RTX 4080 上 3 类 1008 × 1008 渲染，55.8 AP、15.8 FPS；显著优于专门训练的开放词检测器。 |
| 22 | **Mango‑GS: Enhancing Spatio‑Temporal Consistency in Dynamic Scenes Reconstruction using Multi‑Frame Node‑Guided 4D Gaussian Splatting** | 引入 **Temporal Transformer** + **节点‑guided** 控制点，实现 **4D 动态** 高保真重建。 | 稀疏控制节点（位置 + 潜码）驱动时空变形；两层多帧损失 + 输入遮挡策略。 | 动态场景实时渲染，质量超 SOTA，支持交互式预览。 |
| 31 | **Articulat3D: Reconstructing Articulated Digital Twins From Monocular Videos with Geometric and Motion Constraints** | 仅用 **单目随手视频** 重建带关节约束的数字孪生；提出 **Motion‑Prior‑Driven 初始化** 与 **显式运动约束细化**。 | 通过 3D 点轨迹学习低维运动基；可学习的关节轴、枢轴点、逐帧比例因子。 | 合成基准与真实随手视频，显著提升姿态与几何一致性。 |
| 38 | **MV‑SAM3D: Adaptive Multi‑View Fusion for Layout‑Aware 3D Generation** | 在 **布局感知** 的基础上加入 **多视图融合**（注意力熵加权 + 可视性加权），并加入物理约束防止穿插。 | Multi‑Diffusion 在 3D latent 空间；两阶段加权确保每视角贡献可信。 | 与 SAM3D 单视图对比，显著提升几何完整性与布局 plausibility。 |
| 71 | **CrossEarth‑SAR: A SAR‑Centric and Billion‑Scale Geospatial Foundation Model for Domain Generalizable Semantic Segmentation** | 首个 **十亿尺度 SAR 基础模型**，采用 **Physics‑Guided Sparse MoE** 结构，显著提升跨传感器、跨地区的语义分割。 | 大规模预训练 + 物理描述子融合；提供 200K 标注+弱标记混合数据。 | 在 22 子基准上 SOTA，跨域 mIoU 提升 >10%。 |
| 67 | **AstroSplat: Physics‑Based Gaussian Splatting for Rendering and Reconstruction of Small Celestial Bodies** | 将行星反射模型嵌入 Gaussian Splatting，实现 **小天体** 的高保真渲染与几何重建。 | 物理基的 BRDF 与 Gaussian 参数耦合；在 Dawn 任务图像上验证。 | 与传统球谐渲染相比，表面法向误差下降 30%，视觉真实感提升。 |
| 78 | **Dense Dynamic Scene Reconstruction and Camera Pose Estimation from Multi‑View Videos** | 提出 **两阶段优化**：先构建时空连接图实现多摄像机跟踪，再利用宽基准光流做稠密深度 / 位姿联合优化。 | 宽基线初始化 + 多相机 SLAM 图；引入 MultiCamRobolab 数据集（真实标定）。 | 在合成/真实多摄像机场景上相对误差下降 35%，内存占用显著降低。 |
| 84 | **Hoi3DGen: Generating High‑Quality Human‑Object‑Interactions in 3D** | 通过大规模 LLM‑驱动文本‑到‑交互数据构建，使用 **Score‑Distillation** 生成符合交互约束的 3D 网格。 | 文本‑to‑LabanLite‑to‑Motion 管线；硬
