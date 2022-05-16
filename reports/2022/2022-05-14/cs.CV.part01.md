# 2022-05-14 · cs.CV · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑05‑14 cs.CV 研究动态报告  

**全文基于当天 23 篇论文的标题与摘要撰写，严格不加入未出现的信息。**  

---

## 一、当日热点方向概览  

| 热点方向 | 涉及篇数 | 主要技术关键词 |
|----------|----------|----------------|
| **视觉注意力与图像修复（Inpainting / 去噪 / 去干扰）** | 1、2、7、9、11 | Saliency‑guided、large‑mask inpainting、Dense residual Transformer、Importance weighted评估、Defocus blur、SRGA |
| **Vision Transformer 在低层/高层视觉任务中的深化应用** | 2、12、6 | DenSformer、Transformer Scale Gate、knn‑Transformer、多尺度特征门控 |
| **3D 表示、跨模态融合与新视角合成** | 3、6、13、15、16、17、18 | RiCS、Panoptic‑PHNet、RTMV、5D特征空间、3DSkin‑mapper、LiDAR‑Camera fusion、Differentiable SAR Renderer |
| **自监督、对比学习与弱标签学习（医学、多标签、跨域）** | 5、8、10、14、20、21、22、23、19 | Voxel‑wise adversarial、Importance Weighted Structure Learning、Object‑Aware Self‑Supervision、GAN‑检测+定位、层级微调、ETAD、Report‑guided contrastive、轻量化人脸防欺诈 |
| **交互式/辅助系统（手势、视觉障碍、道路检测）** | 4、17 | 多头手势识别、Multi‑modal curb detection |

> **总体趋势**：  
> 1. **Transformer 正向渗透**：从高层语义分割（12）到低层去噪（2），再到点云交互建模（6）均出现专门的 Transformer 改进模块。  
> 2. **大规模合成数据 + 高效渲染**：RTMV（13）提供 30 万张高质量合成图，配套的 Sparse Voxel Light Field（SVLF）展示了在大规模数据上保持速度与质量的可能路径。  
> 3. **自监督/弱监督的细粒度设计**：OASS（10）和 Voxel‑wise adversarial（5）通过对象级或体素级细粒度特征，对多标签或医学分割的标注成本进行显著削减。  
> 4. **人机交互向可解释/安全方向延伸**：从手势交互系统（4）到 GAN 伪造检测定位（14）再到人脸防欺诈（23），可解释性与安全性成为新关注点。  

下面逐篇展开，先按方向归类，再对每篇的核心贡献、方法细节、实验对象与结果进行详述。

---

## 二、方向细分与代表性工作  

### 1. 视觉注意力与图像修复  

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[1]** | **A Saliency‑Guided Street View Image Inpainting Framework for Efficient Last‑Meters Wayfinding** | 首次把 **视觉显著性** 与 **大掩码图像修复** 结合，用于降低街景图中干扰物对定位的影响。 | - 基于深度显著目标检测的 **上下文感知干扰对象检测**（三层语义）；<br>- 使用 **快速傅里叶卷积（Fast Fourier Convolution）** 的大掩码 inpainting 替换干扰物；<br>- 通过显著性引导，强化目标（建筑、路标）在图像中的视觉占比。 | 主观与客观评估均显示：① 修复图像感知质量高；② 人体实验表明定位时间显著缩短，注意力更聚焦于静态位置相关对象。 |
| **[2]** | **Dense residual Transformer for image denoising**（DenSformer） | 将 Transformer 引入 **低层图像去噪**，实现局部‑全局特征的高效融合。 | - 三大模块：**预处理、局部‑全局特征提取、重建**；<br>- 局部‑全局模块由若干 **Sformer groups** 组成，内含 **ETransformer 层 + 卷积层 + 残差**；<br>- **密集跳连** 跨层特征融合，兼顾细节与全局结构。 | 在 **合成噪声** 与 **真实噪声** 两类基准上，DenSformer 在 PSNR/SSIM 上均超越多数 SOTA 方法，主观视觉也更自然。 |
| **[7]** | **SaiNet: Stereo aware inpainting behind objects with generative networks** | 首个针对 **双目视差一致性** 的大尺度遮挡区域修复网络。 | - 基于 **Partial Convolutions** 的 **Edge‑guided UNet**；<br>- 引入 **Disparity Loss** 强制左右视图在被遮挡区域保持几何一致；<br>- 训练遮挡 mask 采用 **真实的对象遮挡掩码**（非随机），提升真实场景适应性。 | 在公开立体数据集上，对比 SOTA 方法取得竞争性 PSNR/LPIPS，且视差一致性误差显著降低。 |
| **[9]** | **Evaluating the Generalization Ability of Super‑Resolution Networks**（SRGA） | 提出 **非参数、无需学习** 的 **Generalization Assessment Index**（SRGA），量化 SR 网络在未见失真上的泛化。 | - 通过 **内部特征统计**（均值、方差等）衡量分布偏移；<br>- 构建 **PIES**（Patch‑based Image Evaluation Set），含合成与真实多种降质。 | 使用 SRGA 对多种主流 SR 网络进行评估，揭示部分在合成数据上表现好但真实场景泛化差，提供后续模型设计的指向。 |
| **[11]** | **Realistic Defocus Blur for Multiplane Computer‑Generated Holography** | 为 **多平面 CGH** 引入 **自然失焦模糊**，提升全息图重建的真实感。 | - **Targeting scheme** 为每一深度平面分别考虑焦点/失焦部分；<br>- 新的 **Loss** 将聚焦与失焦区域分开评估；<br>- 在多种迭代（Gerchberg‑Saxton、Gradient Descent）与非迭代（Double Phase）算法上加入 **双相位约束**。 | 实验显示在自研全息显示装置上，加入失焦策略后图像对比度与纹理保真度明显提升。 |

**共性与亮点**  
- **显著性/视差引导**：1 通过显著性抑制干扰，7 通过视差约束保证立体一致，均展示了 **任务驱动的先验信息** 在图像修复中的价值。  
- **大掩码/大尺度处理**：1、7 都处理 **大面积缺失**（街景中的行人车辆、立体遮挡），不同于传统小掩码修复。  
- **评价新维度**：9 把 **泛化能力** 作为独立指标，提醒社区在追求 PSNR 的同时关注模型的跨域鲁棒性。  

---

### 2. Vision Transformer 在视觉任务中的深化  

| 序号 | 论文 | 核心贡献 | 方法要点 | 实验/结果 |
|------|------|----------|----------|-----------|
| **[2]** | **DenSformer**（同上） | 将 **Transformer** 与 **残差密集跳连** 相结合，实现低层噪声去除的局部‑全局特征共享。 |
| **[12]** | **Transformer Scale Gate for Semantic Segmentation** | 解决 **多尺度特征混合** 时的噪声问题，提出 **TSG** 在自/交叉注意力中自动挑选最有价值尺度。 | - 在任意 **层次化 Vision Transformer**（如 Swin‑Transformer）上插入 **TSG**；<br>- 使用自注意力的 **查询/键** 信息决定尺度权重；<br>- **Plug‑and‑play**，不改动主干结构。 | 在 **Pascal Context**、**ADE20K** 两大基准上，加入 TSG 的模型普遍提升 1‑2% mIoU，且参数开销可忽略。 |
| **[6]** | **Panoptic‑PHNet**（LiDAR） | 在 **点云** 上首次使用 **伪热图（clustering pseudo heatmap） + knn‑Transformer** 完成 **实时全景分割**。 | - **伪热图** 直接从点云聚类得到实例中心，无需专门的对象检测分支；<br>- **knn‑Transformer** 捕获前景点之间的局部交互，用于 **offset regression**；<br>- 主干融合 **细粒度 voxel** 与 **BEV** 两种视角特征。 | 在 **SemanticKITTI** 与 **nuScenes** 上，速度突破 20 FPS（实时），精度显著领先，夺得两大公开榜单冠军。 |

**共性与亮点**  
- **局部‑全局信息交叉**：DenSformer 通过 **ETransformer** 捕获全局；TSG 用注意力挑选尺度；Panoptic‑PHNet 用 **knn‑Transformer** 在稀疏点云中建模局部邻域。  
- **模块化可插拔**：TSG 属于 **plug‑and‑play** 设计；Panoptic‑PHNet 的 **pseudo heatmap** 也可作为独立实例提议模块迁移到其它点云框架。  

---

### 3. 3D 表示、跨模态融合与新视角合成  

| 序号 | 论文 | 任务 | 关键技术 | 数据/实验 |
|------|------|------|----------|-----------|
| **[3]** | **RiCS: A 2D Self‑Occlusion Map for Harmonizing Volumetric Objects** | 将 **3D 自遮挡** 信息映射为 **2D self‑occlusion map**，用于 **人像图像调和（shading）**。 | - **Ray‑marching in Camera Space (RiCS)** 将体素前景的自遮挡投射到 2D；<br>- 该图用于 **shading 预测**，实现与背景一致的光照。 | 在人像调和基准上，视觉质量、影子时序一致性均优于传统 **simulation‑to‑real** 与现有调和方法；对 **Human Parts Segmentation** 也带来显著提升。 |
| **[6]** | **Panoptic‑PHNet**（同上） | LiDAR **全景分割**（语义+实例） | 见上表 | 在 **SemanticKITTI** / **nuScenes** 上取得 1st/领先成绩，实时。 |
| **[13]** | **RTMV: A Ray‑Traced Multi‑View Synthetic Dataset for Novel View Synthesis** | 构建 **大规模合成数据集**（≈300k 张、2000 场景）供 **新视角合成** 训练与评估。 | - 使用 **NViSII** 高质量光线追踪渲染，分辨率 1600×1600；<br>- 提供 **深度图**、**相机参数**；<br>- 为应对数据规模，提出 **Sparse Voxel Light Field (SVLF)**：稀疏体素八叉树 + 少量采样 + 简化网络。 | SVLF 在合成数据上接近 **NeRF**/ **mip‑NeRF** 的渲染质量，但训练快 10×，渲染快 100×；基准实验显示现有方法在如此规模下仍受限。 |
| **[15]** | **Corrosion Detection for Industrial Objects: From Multi‑Sensor System to 5D Feature Space** | 利用 **RGB + 激光三角测距** 融合进行 **金属腐蚀检测**。 | - 旋转平台 + 多摄像头 + **laser triangulation** 收集 2D/3D 同时；<br>- 融合后形成 **5 通道特征（RGB + range + intensity）**；<br>- 基于 **多通道图像分类** 进行腐蚀判别。 | 与仅使用 RGB（3D）特征相比，5D 特征提升了检测准确率（实验细节未列出，但报告“略优”）。 |
| **[16]** | **Monitoring of Pigmented Skin Lesions Using 3D Whole Body Imaging**（3DSkin‑mapper） | **全身 3D 皮肤影像**、病灶检测与长时跟踪。 | - 环形 **多摄像头 rig** 同步拍摄；<br>- 基于 **深度卷积网络** 的 **3D 重建 + 病灶检测**；<br>- 提供 **交互式可视化** 界面。 | 捕获全身仅需数秒，处理约 30 min；在合成/真实图像上展示多视角病灶定位与几何分析，适用于皮肤科筛查。 |
| **[17]** | **Multi‑modal curb detection and filtering** | 通过 **camera semantics + dense LiDAR** 融合检测道路 **curb**（路缘）。 | - **EfficientNet** 为视觉语义分割后投影至点云；<br>- 基于 **L₂** 最近点匹配 + **Density‑based clustering**；<br>- **Delaunay** 滤波取代传统 **RANSAC**。 | 与高精度地图对齐验证，能够在复杂城市道路（直线、曲线、交叉口）中检测任意方向的路缘。 |
| **[18]** | **Differentiable SAR Renderer and SAR Target Reconstruction** | 为 **SAR** 目标构建 **可微分前向渲染 + 逆向重建** 框架。 | - 将 SAR 成像的 **映射/投影** 表述为 **概率图**，实现 **全微分**；<br>- 解析 **一阶梯度**，可从渲染图/轮廓回传至 **几何与散射属性**；<br>- 基于梯度的 **3D 目标重建** 算法。 | 在合成与真实 ISAR 数据上，能够重建目标形状与散射特性，验证了微分渲染在雷达域的可行性。 |
| **[11]** 亦可视作 **多平面光学 3D 表示**（与 CGH 相关），在 3D 渲染层面提供 **失焦模糊** 处理。 |

**共性与亮点**  
- **跨模态（RGB + LiDAR / RGB + Laser）**
