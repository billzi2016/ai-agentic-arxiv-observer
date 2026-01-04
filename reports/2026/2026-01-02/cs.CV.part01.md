# 2026-01-02 · cs.CV · Part 1/1

> 论文数：37 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2026‑01‑02 cs.CV 研究动态报告**  
（共 37 篇论文，按技术主题归类、梳理核心贡献、方法要点、实验验证及潜在影响）

---

## 一、总体热点概览

| 热点方向 | 代表性论文 | 关键趋势 |
|----------|------------|----------|
| **全场景视频/图像恢复 & 退化建模** | 【1】ORCANet‑SEUD、【4】DynaDrag、【5】SlingBAG Pro | 从单帧退化走向 **时序连续、动态变化** 的退化建模；引入 **条件/提示（prompt）** 与 **预测‑移动** 框架，提升编辑可控性与时序一致性。 |
| **Diffusion 与文本/视觉生成** | 【2】FreeText、【10】SafeMo、【18】Pixel‑to‑4D、【19】JD3Net | **训练‑无／轻量化** 插件式改进（注意力局部化、光谱注入、运动预测），兼顾 **文字可读性、运动安全、3D 场景一致性**。 |
| **细粒度分割/检测** | 【3】VNS‑SAM、【8】Cascaded Info‑Interaction、【12】TOLF、【13】RePose、【25】LNU‑Net/IBU‑Net、【28】LQDM、【23】UniCo | 面向 **视觉非显著、超小目标、跨模态（RGB‑IR）** 等困难场景，利用 **低层特征交互、流‑提示、层次正则** 等手段提升 **边界准确性、时序稳定性**。 |
| **多模态大模型的知识、可靠性与安全** | 【6】MS COCOAI、【7】AEGIS、【11】MDACL、【14】HyperPriv‑EPN、【17】CRoPS、【20】Pathology VLM Degradation、【24】Fusion‑SSAT、【34】WildIng、【35】DVGBench、【37】SEG | 关注 **世界知识评估、域偏移检测、隐私/安全去学习、跨语言/跨域泛化**；提出 **检测基准、判定协议、对抗均衡、文本‑视觉对齐** 等新评估手段。 |
| **三维重建与医学/遥感成像** | 【5】SlingBAG Pro、【16】Dual‑Topology TomoSAR、【26】AdaGaR、【33】UnrealPose‑Gen | 从 **点云迭代、双拓扑、可自适应 Gabor、游戏引擎合成** 等角度突破 **不规则阵列、动态场景、真实感标签** 的瓶颈。 |
| **高效轻量网络与注意力机制** | 【19】JD3Net、【36】Lite Channel Attention | 通过 **空间下采样 + 正交归一化** 或 **分组 1‑D 卷积** 实现 **移动端可部署** 的高效去马赛克/去噪。 |
| **新基准与数据集** | 【6】MS COCOAI、【7】AEGIS、【9】GranAlign、【29】PhyEduVideo、【32】MOSXAV、【33】UnrealPose‑1M、【35】DVGBench、【37】SEG | 为 **文本‑视觉、视频检索、教育、医疗、无人机、长时视频 QA** 等提供 **标注严格、任务多元、评估公平** 的测试平台。 |
| **医学/生物影像专用** | 【13】RePose、【25】LNU/IBU‑Net、【31】Skin‑Lesion XAI、【32】FSVOS X‑Ray、【14】HyperPriv‑EPN | 强调 **实时姿态、跨模态融合、可解释性、无标签自监督**，助力临床决策与康复。 |

> **总体趋势**：  
> 1. **从单帧向时序、空间‑时间统一建模迁移**（如 OR​CANet‑SEUD、DynaDrag、Pixel‑to‑4D）。  
> 2. **“训练‑无/插件式”提升生成模型的文字/运动安全**（FreeText、SafeMo、CRoPS）。  
> 3. **低对比度、极小目标以及跨模态的细粒度感知**（VNS‑SAM、TOLF、MDACL）。  
> 4. **大模型的知识与安全评估体系日趋完整**（AEGIS、AEGIS‑DCE、CRoPS、WildIng）。  
> 5. **跨域、跨模态、跨任务的统一基准与数据集快速涌现**，推动了评测标准化。

---

## 二、全场景视频/图像恢复与编辑

| 编号 | 论文标题 | 方法核心 | 任务/场景 | 实验亮点 |
|------|----------|----------|----------|----------|
| **[1]** | **All‑in‑One Video Restoration under Smoothly Evolving Unknown Weather Degradations** | **ORCANet**：<br>① **Coarse Intensity Estimation Dehazing (CIED)** 通过物理先验估计雾浓度并生成粗糙去雾特征；② **Flow Prompt Generation (FPG)** 依据光流抽取 **静态 Prompt（退化种类）** 与 **动态 Prompt（帧级强度）**；③ **标签感知监督** 提升静态 Prompt 的辨别度。 | 视频级 **未知、连续变化的天气退化（SEUD）**，包括单一、复合、渐变三类。 | 在新建的 **SEUD 合成流水线** 上，ORCANet 在 **PSNR/SSIM、时序一致性、跨模型鲁棒性** 上全部超越图像基线与已有视频恢复网络。 |
| **[4]** | **DynaDrag: Dynamic Drag‑Style Image Editing by Motion Prediction** | **Predict‑and‑Move** 框架：<br>① **Motion Prediction** 预测手柄点的下一帧位移；② **Motion Supervision** 基于预测结果进行真实拖拽；③ 动态调整 **有效手柄点集合** 以避免漂移。 | 拖拽式细粒度图像编辑（点/轨迹驱动），尤其在人像、全身姿态上。 | 在 **Face‑Drag** 与 **Human‑Drag** 两大数据集上，相比 Move‑Track 系列提升 **LPIPS、FID** 超过 15%，且编辑路径更平滑。 |
| **[5]** | **SlingBAG Pro: Accelerating point cloud‑based iterative reconstruction for 3D photoacoustic imaging with arbitrary array geometries** | 在 **Sliding‑ball Adaptive Growth (SlingBAG)** 基础上加入 **层次化零梯度过滤 + 递增时间采样**，实现 **点云稀疏化 + 加速收敛**，兼容 **不规则阵列**。 | 3D **光声成像（PAI）** 重建，目标是降低硬件成本并保留高分辨率。 | 与原始 SlingBAG 对比，在模拟与小鼠实验中 **重建时间降低 2.2×**，且 **SNR、结构相似度** 基本持平。 |
| **[9]** | **GranAlign: Granularity‑Aware Alignment Framework for Zero‑Shot Video Moment Retrieval** | **两阶段对齐**：① **粒度重写**（生成细/粗粒度查询）；② **查询感知字幕生成**（将查询意图注入视频字幕），形成 **多层级 query‑caption 对**；训练‑免费。 | 零样本 **视频片段检索**（语言查询 ↔ 视频时间段），解决 **语义粒度不匹配**。 | 在 **QVHighlights、Charades‑STA、ActivityNet‑Captions** 三大基准上 **mAP@avg 提升 3.23%**，刷新全套 SOTA。 |
| **[18]** | **Pixel‑to‑4D: Camera‑Controlled Image‑to‑Video Generation with Dynamic 3D Gaussians** | 单次前向 **3D Gaussian 场景表示** + **一次性运动采样**，直接生成 **给定相机轨迹** 的视频；避免传统两步渲染‑运动注入的时序漂移。 | 单张图像 → **相机路径驱动的视频**（如自动驾驶、影视前期）。 | 在 **KITTI、Waymo、RealEstate10K、DL3DV‑10K** 上实现 **最高 FVD、最低推理时延**（单卡 < 0.2 s/帧），可实时交互。 |
| **[10]** | **SafeMo: Linguistically Grounded Unlearning for Trustworthy Text‑to‑Motion Generation** | **Minimal Motion Unlearning (MMU)**：两阶段 **机器去学习**：① 通过安全提示微调 **连续运动空间**；② 使用 **安全‑文本‑动作对**（SafeMoVAE‑29K）进行 **解耦学习**，不依赖离散 VQ‑VAE。 | 文本驱动 **人体动作生成**，关注 **安全/伦理**（如避免暴力、危险姿势）。 | 在 **HumanML3D** 与 **Motion‑X** 上的 **forget‑set FID** 分别提升 **2.5×、14.4×**，而安全 prompts 下的 **FID** 与 **多样性** 与基线相当。 |
| **[2]** | **FreeText: Training‑Free Text Rendering in Diffusion Transformers via Attention Localization and Spectral Glyph Injection** | 1️⃣ **写入位置定位**：读取 Diffusion Transformer 内部 **image‑to‑text 注意力** 的空间归因，利用 **sink‑token 锚点** 并进行 **拓扑感知 refinement**；2️⃣ **Spectral‑Modulated Glyph Injection (SGMI)**：在频域注入 **噪声对齐的字形先验**，抑制语义泄露。 | **Diffusion 文本渲染**（中英长文、排版、多行），无需再训练或外部布局约束。 | 在 **Qwen‑Image、FLUX.1‑dev、SD3** 上的 **LongText‑Benchmark、CVTG、CLT‑Bench** 中 **可读度提升 12‑18%**，且 **视觉一致性/美观度下降 < 3%**。 |

### 关键技术趋势
- **时序提示（Prompt）与光流结合**：ORCANet、VNS‑SAM 等通过光流/特征流生成 **动态 Prompt**，实现对时变退化/低对比度的精准调节。  
- **预测‑移动范式**：DynaDrag 将 **运动预测** 前置，显著降低拖拽误差，提示未来交互式编辑也可采用同样思路。  
- **训练‑无/插件式改进**：FreeText、SafeMo、CRoPS 等通过 **模型内部机制挖掘** 或 **外部安全数据集**，实现 **即插即用** 的安全/文字强化，降低算力成本。  

---

## 三、细粒度分割、检测与感知

| 编号 | 论文标题 | 创新点 | 任务 | 实验结果 |
|------|----------|------|------|----------|
| **[3]** | **Boosting Segment Anything Model to Generalize Visually Non‑Salient Scenarios** | 两个轻量模块：① **Mask‑Edge Token Interactive Decoder**，② **Non‑Salient Feature Mining**，只增 **≈0.1 M 参数**。 | 针对 **前景‑背景低对比** 场景（VNS），提升 SAM 零样本分割。 | 在 **VNS‑SEG（35K+图）** 上，VNS‑SAM 在 **mIoU** 提升 **7.4%**，且 4 h 完成微调。 |
| **[8]** | **A Cascaded Information Interaction Network for Precise Image Segmentation** | **全局信息引导模块（GIG）** 跨层融合 **低层纹理 + 高层语义**，采用 **级联卷积** 形成多尺度交互。 | 复杂环境（模糊、遮挡）下的像素级分割，尤其机器人视觉。 | 在 **Cityscapes、ADE20K** 中 **mIoU** 均 **超 1.5%** 于 SOTA（如 HRNet、SegFormer）。 |
| **[12]** | **Noise‑Robust Tiny Object Localization with Flows** | **Normalizing Flow** 进行 **误差分布建模**，结合 **不确定性感知梯度调制**，抑制噪声标签的负面影响。 | 小目标（< 10 px）定位，特别是 **AI‑TOD、AI‑VOC** 中的噪声标注。 | 在 **AI‑TOD** 上基线 DINO **AP↑1.2%**，且对噪声比例 **>30%** 时仍保持 **AP>23%**。 |
| **[13]** | **RePose: A Real‑Time 3D Human Pose Estimation and Biomechanical Analysis Framework for Rehabilitation** | 多摄像头 **RGB‑端到端** 管线；**快速多人体跟踪 <1 ms**；改进 **SmoothNet** 实时平滑；Unity 可视化。 | 康复训练中的 **姿态监测 + 肌肉应力可视化**。 | 在 **自建 45 人 805 帧数据** 上 **MPJPE↓7 mm**，系统延迟 **≈12 ms**，满足实时交互。 |
| **[25]** | **Two Deep Learning Approaches for Automated Segmentation of Left Ventricle in Cine Cardiac MRI** | **LNU‑Net**（Layer‑Norm U‑Net） 与 **IBU‑Net**（Instance‑Batch‑Norm U‑Net）两种归一化策略，提升心室边界一致性。 | 心脏 MRI 左心室分割。 | 在 **805 张 45 例** 数据集上 **Dice↑1.
