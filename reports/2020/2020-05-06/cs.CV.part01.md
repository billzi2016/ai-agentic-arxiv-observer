# 2020-05-06 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2020‑05‑06 cs.CV 论文动态报告**  
（共 25 篇，覆盖自动驾驶、语义分割、目标检测、医学影像、生成模型、少样本学习等多个前沿方向）

---

## 一、热点方向概览  

| 序号 | 主题 | 涉及论文（编号） | 主要驱动因素 |
|------|------|-------------------|--------------|
| 1 | **自动驾驶中多模态轨迹预测** | ① Trajector​y Prediction for Autonomous Driving… ； ⑮ UST: Unifying Spatio‑Temporal Context… | 场景‑车辆交互、意图推断、时空统一建模的需求日益凸显。 |
| 2 | **高分辨率/大尺寸语义分割** | ② CascadePSP | 传统分割网络只能在固定分辨率训练，无法直接迁移至 4K+ 高清图像。 |
| 3 | **轻量化/高效时序特征提取** | ③ Exploiting Inter‑Frame Regional Correlation… ; ④ Dependency Aware Filter Pruning | 视频动作识别对计算资源敏感，网络压缩/有效特征提取成为关键。 |
| 4 | **少样本/增量目标检测** | ⑤ Incremental Few‑Shot Object Detection… ; ⑪ ProbaNet ; ②１ Scale‑Equalizing Pyramid Convolution (SEPC) | 机器人与边缘设备需要快速适应新类别且不忘旧知，关联的 “样本不均衡” 与 “跨尺度特征融合” 同时受到关注。 |
| 5 | **医学图像诊断与辅助** | ⑨ Dual‑Sampling Attention Network for COVID‑19… ; ⑭ Web‑based Inpainting of Dissected Aortae… ; ⑥ Deep Recurrent Model for AD… ; ⑧ CONFIG: Controllable Neural Face Image Generation（在医学影像合成中的潜在价值） | 疫情驱动的快速 CT 疾病筛查、主动式血管重建、长期阿尔茨海默病预测等。 |
| 6 | **三维点云感知** | ⑩ Drosophila‑Inspired 3D Moving Object Detection… ; ⑫ Fast Geometric Surface based Segmentation… | 自动驾驶/机器人对 Lidar 点云的实时感知仍是热点，生物启发的运动检测与高效表面分割提供新思路。 |
| 7 | **文献/文档自动化** | ⑦ Automated Transcription for Pre‑Modern Japanese Kuzushiji… ; ⑧ CONFIG (生成式文档渲染的潜在应用) | 古籍数字化需求推动从字符到整页的统一识别。 |
| 8 | **生成式模型的可控性与记忆性** | ⑧ CONFIG ; ⑲ Generating Memorable Images… | 生成对抗网络已进入实用阶段，如何在保持真实感的同时实现细粒度属性控制和记忆度调节成为新挑战。 |
| 9 | **对抗鲁棒性与防御** | ⑲ GraCIAS ; ⑱ Attentive Semantic Exploring for Manipulated Face Detection | 随着换脸技术的成熟，防御与检测方法的可解释性与通用性受到广泛关注。 |
| 10| **低标注学习与自监督** | ⑳ DenoiSeg ; ⑬ Probabilistic Color Constancy ; ⑭ Inpainting web tool | 稀缺标注的图像分割、颜色校正、医学图像修复等场景均尝试利用自监督或弱监督提升性能。 |
| 11| **工业/实际部署案例** | ⑲ Dial Meter Reading； ⑳ Image Demoireing Challenge； ⑳‑① Regularized Pooling | 从智能抄表到相机防摩尔纹，机器视觉在实际工业中的应用持续落地。 |

---

## 二、代表性工作详细解读  

### 1️⃣ 自动驾驶多模态轨迹预测  

| 论文 | 创新点 | 方法核心 | 实验与表现 |
|------|--------|----------|------------|
| **[1] Trajectory Prediction …** | ① 将 **static scene** 与 **surrounding agents** 融合为 **joint agent‑map representation**；② 使用 **multi‑head attention**，每个 head 直接生成一条未来轨迹，实现 **多模态**（不同意图）预测。 | 1）输入：过去轨迹 + 高分辨率地图。<br>2）Joint representation 通过拼接或映射统一输入注意力层。<br>3）多头机制使不同 head 学习不同意图模式。 | 在 **nuScenes prediction benchmark** 上刷新 SOTA，且生成的轨迹在场景结构和相互作用约束下保持一致。 |
| **[15] UST: Unifying Spatio‑Temporal Context** | 将 **时间** 与 **空间** 维度视作平等的 3‑D 结构，使用 **统一的 spatio‑temporal 模块**（仅数行代码即可实现）取代传统 RNN+手工空间图。 | 1）对轨迹历史做卷积式时间编码；<br>2）空间特征通过图卷积或注意力与时间特征同层混合；<br>3）自动 **partition** spatio‑temporal 空间，适应数据分布。 | 在 **ApolloScape** 与 **Argoverse** 两大数据集上显著超越前沿方法，且实现难度低、代码简洁。 |

**共性与趋势**  
- **场景信息与交互信息被统一建模**：过去多数工作分别处理地图与车辆，现有两篇论文均通过联合表示或统一的 spatio‑temporal 模块实现信息交叉。  
- **多模态输出**：注意力头直接对应不同意图，避免后期离散采样，提升多样性。  
- **轻量化实现**：尤其是 UST，仅用几行代码即可在各种检测框架上迁移，表明 **可解释的模块化设计** 正在成为趋势。

### 2️⃣ 高分辨率语义分割  

| 论文 | 创新点 | 方法核心 | 实验结果 |
|------|--------|----------|----------|
| **[2] CascadePSP** | **Class‑agnostic**、**无高分辨率训练** 的 **层次细化** 网络；在低分辨率分割基础上 **递进式局部边界校正**。 | 1）使用 **PSPNet** 产出低分辨率分割；<br>2）CascadePSP 采用 **全局‑局部 refinement module**，在任意分辨率上进行细粒度边界优化；<br>3）无需对高分辨率图像 fine‑tune。 | 在多个公开数据集（包括 Cityscapes、ADE20K 等）上实现 **像素级** 边界恢复，且对 4K+ 图像同样有效。 |

**趋势**  
- **从“训练‑高分辨率”转向“后处理‑高分辨率”**，降低数据采集成本。  
- **跨尺度 refinement** 成为突破分辨率瓶颈的关键技术。

### 3️⃣ 轻量化时序特征 & 网络剪枝  

| 论文 | 重点 |
|------|------|
| **[3] Exploiting Inter‑Frame Regional Correlation** | 提出 **Attentive Correlated Temporal Feature (ACTF)**，在 **区域级** 采用 **双线性 + 线性** 相关，摆脱光流计算，达到 **UCF101 96.3% / HMDB51 76.3%** 的 SOTA。 |
| **[4] Dependency Aware Filter Pruning** | 在 **norm‑based** 过滤重要性评估中引入 **相邻层依赖**，并通过 **动态稀疏正则** 自动调节稀疏度，实现 CIFAR / SVHN / ImageNet 上显著 FLOPs 与参数削减，且保持或提升精度。 |

**共性**  
- **“从像素→区域 → 全局”** 的层次化特征抽取，降低计算成本。  
- **结构感知的剪枝**（考虑层间依赖）比单纯权值范数更具鲁棒性，展示了 **效率‑精度兼顾的可解释剪枝** 方向。

### 4️⃣ 少样本 / 增量目标检测  

| 论文 | 核心方法 | 关键贡献 |
|------|-----------|----------|
| **[5] Incremental Few‑Shot Object Detection for Robotics** | ① **Dual‑Embedding‑Space (DES)**：基于 Faster‑RCNN，将 **base** 与 **novel** 类特征分别映射到不同嵌入空间，实现互不干扰。<br>② **Sequential Model Fusion (SMF)**：连续融合历史模型，保持长期记忆且不额外存储。<br>③ **类间分离正则**：将新旧类边界推远，抑制误分类。 | 在少量标注（few‑shot）情况下，对 **增量学习** 任务提升 **AP 2.4** 点，显著优于现有 SOTA。 |
| **[11] ProbaNet** | 通过 **阈值截断** 剔除易样本，提升硬样本比例；使用 **前景加权** 强化目标 proposal 的重要性。 | 在 PASCAL VOC 2007 上提升 **mAP 1.2%**，且可无缝嵌入任意两阶段检测器。 |
| **[21] Scale‑Equalizing Pyramid Convolution (SEPC)** | 在 **feature pyramid** 上执行 **3‑D（尺度＋空间）卷积**，并使用 **整层 BatchNorm** 统一统计，随后仅在 **高层特征** 共享卷积核，以消除尺度不匹配。 | 在 MS‑COCO 2017 上 **+4 AP**（单阶段），“轻量版”仅增 **7%** 推理时间，兼容 RetinaNet、FCOS 等检测头。 |

**共同趋势**  
- **特征空间划分**（DES）与 **跨尺度统一特征提取**（SEPC）相辅相成，为 **少样本/增量** 场景提供更稳健的特征基础。  
- **样本平衡策略**（ProbaNet 的硬样本采样、Dual‑sampling in COVID‑19）在各类检测任务中日益重要。

### 5️⃣ 医学影像诊断与辅助  

| 论文 | 应用场景 | 方法亮点 |
|------|----------|----------|
| **[9] Dual‑Sampling Attention Network for COVID‑19** | CT‐基 **COVID‑19** 与 **CAP** 区分 | **3D CNN** + **在线注意力模块** 关注肺部感染区域；**双采样策略** 对抗 COVID‑19 与 CAP 病灶面积不平衡；在 4,782 例 CT 上 **AUC 0.944**、**Acc 87.5%**。 |
| **[14] Web‑based Tool for Inpainting of Dissected Aortae** | 主动生成 **健康‑主动脉** 对，用于疾病进展研究 | 将 **神经网络填补** 与 **StudierFenster 3D 视图** 集成，实现 **即点即用** 的 Web 应用，降低医学科研门槛。 |
| **[6] Deep Recurrent Model for Individualized AD Progression** | 基于 **TADPOLE** 长期随访的 MRI 与认知评分预测 | 同时解决 **缺失值插补**、**MRI 表型预测**、**认知轨迹估计**、**临床状态分类** 四项任务，端到端训练，展示了 **时间序列多任务学习** 在慢性病预测中的潜力。 |
| **[8] CONFIG** | 虽主攻 **人脸** 生成，但使用 **合成渲染数据** 对真实医学图像（如皮肤病灶）进行属性分离，可迁移至 **医学图像合成**。 | 通过 **synthetic‑real joint training** 将 **渲染管线参数**（光照、姿态等）映射到 **latent space**，实现细粒度可控生成。 |

**趋势**  
- **数据不平衡** 与 **少样本** 是医学影像的普遍难题，**双采样**、**多任务学习**、**合成‑真实混合训练** 逐渐成为主流解决思路。  
- **工具化与可视化**（Web‑inpainting）表明 **科研软件即服务**（SaaS）化正在向医学领域渗透。

### 6️⃣ 三维点云感知  

| 论文 | 生物启发点 | 关键技术 |
|------|------------|----------|
| **[10] Drosophila‑Inspired 3D Moving Object Detection** | 基于 **昆虫初级运动检测器 (Elementary Motion Detector)** 的浅层视觉回路，实现对 **快速运动** 的敏感检测并抑制背景噪声。 | 1）在 Lidar 点云上构建 **粗‑细两级** 运动区域搜索；2）后接 **改进 3D 检测网络** 生成 3D 包围框与类别。 |
| **[12] Fast Geometric Surface based Segmentation** | 利用 **旋转 Lidar** 的物理特性，实现 **单帧** 快速 **网格化 + 子采样**，随后基于 **法线同质性** 做 surface 分割。 | 相比传统点云聚类，**速度提升显著**，且分割结果可直接作为 **3D 目标建模** 的候选。 |

**共性**  
- **从生物视觉模型到点云处理**（Drosophila）展示了 **跨学科灵感** 的实际落地。  
- **实时性**（单帧）是自动驾驶点云感知的硬性指标，**硬件‑算法协同设计**（利用 Lidar 工作原理）正成为研发重点。

### 7️⃣ 文档/古籍自动识别  

| 论文 | 任务 | 创新点 |
|------|------|--------|
| **[7] Automated Transcription for Pre‑Modern Japanese Kuzushiji** | 全页 **草书古文** 自动转录 | 1）**随机文本行擦除** 生成大量扰动样本，以缓解数据稀缺；2）**Curriculum Learning**：从少行到全页逐步训练，提升模型收敛性。 |
| **[8] CONFIG** | 虽为 **人脸** 生成，但使用 **合成渲染** 进行 **属性因子分离**，同样可用于 **文档布局或字体风格** 的可控合成，为后续古籍数字化提供思路。 |

**趋势**  
- **数据增强**（随机擦除） + **逐层学习**（Curriculum） 已成为 **极端稀缺** 文本数据的有效方案。  
- **合成渲染数据** 与 **真实无标签数据** 的联合训练模式正在向更广的文档生成与识别任务拓展。

### 8️⃣ 可控生成与记忆性图像  

| 论文 | 目标 | 方法 |
|------|------|------|
| **[8] CONFIG** | **细粒度控制**（姿态、表情、光照
