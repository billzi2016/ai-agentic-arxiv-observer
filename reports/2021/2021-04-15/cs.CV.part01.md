# 2021-04-15 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑04‑15 计算机视觉（cs.CV）每日研究动态报告**  
（共 45 篇论文，全文基于作者摘要，未加入任何推测）

---

## 一、当日热点方向概览  

| 方向 | 关键技术关键词 | 代表性论文（序号） |
|------|----------------|-------------------|
| **弱监督 / 半监督学习** | 弱标签、伪标签、强增强、中心损失、Mixed Temporal DA | 【4】、【7】、【9】、【10】、【17】、【19】 |
| **Transformer 与自注意力的几何解耦** | Vision Transformer、全局注意力、无 3D 先验、跨视图合成 | 【26】、【27】、【30】、【31】、【32】、【34】 |
| **轻量化与高效模型** | Asym‑bottleneck、残差胶囊、轻量化 Tracker、低分辨率人脸识别 | 【5】、【11】、【15】、【35】 |
| **多模态融合 / 传感器跨域** | 热‑惯性 SLAM、Footstep 生物特征、rPPG、深度‑平面残差、3D‑光谱渲染 | 【1】、【3】、【12】、【13】、【16】 |
| **3D 重建与几何感知** | 3D 人体姿态、手‑物接触优化、可塑形 SDF、Cloth surface codec | 【8】、【10】、【25】、【29】 |
| **安全与验证** | 伪造检测 (PAD)、Re‑ID、街图验证、异常检测、OOD 检测 | 【9】、【16】、【22】、【23】、【42】 |
| **数据效率与主动学习** | 主动学习、用户信心学习、可视化参与信号、遥感领域 DA/AL | 【33】、【36】、【37】、【40】、【41】 |

> **总体趋势**：  
> 1. **标注成本**仍是瓶颈，众多工作通过弱/半监督、对比学习或多模态自监督来降低对像素级标签的依赖。  
> 2. **Transformer 正在取代传统几何假设**（如深度相机、光流），通过全局注意力直接学习跨视图对应关系，甚至在不使用任何 3D 先验的情况下完成视角合成。  
> 3. **轻量化模型**继续向极致压缩，针对移动/嵌入式场景（如低分辨率人脸、IoT 人脸追踪、超轻 CNN）提供可部署的方案。  
> 4. **跨域鲁棒性**（对抗学习、混合时空 DA、概率深度网络）是提升系统在真实复杂环境中可靠性的关键。  

---

## 二、代表性工作详解（按主题划分）

### 1. 弱监督 / 半监督视觉任务  

| 论文 | 主要贡献 | 任务场景 | 创新点 | 实验亮点 |
|------|----------|----------|--------|----------|
| **【4】** “Learning structure‑aware semantic segmentation with image‑level supervision” | 在仅有图像级标签的条件下，引入语义边界检测模块和光滑损失，以恢复被 CAM 丢失的结构信息。 | 语义分割（弱标注） | 辅助边界检测、内部平滑约束 | 在 PASCAL‑VOC 上显著提升像素准确率。 |
| **【7】** “A Simple Baseline for Semi‑supervised Semantic Segmentation with Strong Data Augmentation” | 通过 **DSBN**（分布特定批归一化）解决强增强导致的 BN 统计失真，并加入自校正损失。 | 语义分割（半监督） | 强增强+DSBN、噪声鲁棒的自校正损失 | 在 Cityscapes、Pascal VOC 半监督设置上刷新 SOTA。 |
| **【9】** “Weakly Supervised Video Anomaly Detection via Center‑guided Discriminative Learning” | 将异常检测视作回归问题，提出 **动态多实例学习损失** 与 **中心损失**，仅使用视频级标签。 | 视频异常检测（弱监督） | 通过中心损失压缩正常样本内部距离 | 在 ShanghaiTech 基准上取得新 SOTA。 |
| **【10】** “Learning to Estimate Robust 3D Human Mesh from In‑the‑Wild Crowded Scenes” | 通过 2D 人体关键点和 **joint‑based 回归器**，在拥挤场景下抑制相邻人物干扰。 | 3D 人体网格恢复 | 目标关键点特征抽样、排除干扰特征 | 在多个公开数据集上展示对拥挤场景的强鲁棒性。 |
| **【17】** “Points as Queries: Weakly Semi‑supervised Object Detection by Points” | 使用点标注（而非完整框）搭配 **Point DETR**（在 DETR 上增加点编码器），实现点‑驱动的检测。 | 目标检测（点弱标注） | 点查询 + DETR 框架 | 在 COCO 20% 完整标注 + 点标注情况下，AP=33.3，优于 FCOS 基线 2.0 AP。 |
| **【19】** “Action Segmentation with Mixed Temporal Domain Adaptation” | 对 **帧‑级** 与 **视频‑级** 特征分别做时序 DA，配合 **域注意力** 聚焦高差异帧。 | 动作分割（跨域） | MTDA + 域注意力 | 在 GTEA、50Salads、Breakfast 三数据集上分别提升 6%+ 的 F1@50 与 edit。 |

#### 共同点与差异

- **共同点**：均围绕“少标注/跨域”展开，采用 **对比/中心/注意力** 等无监督/弱监督信号；大多在 **损失层面** 加入额外正则（边界、平滑、域对齐）来弥补标注缺失。  
- **差异**：任务维度不同（图像分割、视频异常、3D 恢复、目标检测、动作分割），导致采用的特征载体和网络结构各异，例如 3DCrowdNet 采用 2D 姿态引导的 **joint‑based** 回归，而 Point DETR 直接在 Transformer 里加入点查询。

---

### 2. Transformer 与自注意力在几何/跨视图任务的突破  

| 论文 | 关键思路 | 解决的几何难点 | 主要实验 |
|------|----------|----------------|----------|
| **【26】** “Geometry‑Free View Synthesis” | 纯 Transformer 使用 **全局注意力** 学习隐式 3D 对应，无任何手工几何先验。 | 视角合成的长程空间对应、视角不确定性 | 超越 SOTA 视觉质量，且处理全视角分布。 |
| **【27】** “Self‑supervised Video Object Segmentation by Motion Grouping” | 采用轻量 Transformer 对 **光流** 进行分割，完全自监督（无标签）。 | 依赖运动线索的前景‑背景分离 | 在 DAVIS2016、SegTrackv2、FBMS59 上达或超越现有自监督基准，且速度提升 10 倍。 |
| **【30】** “E2Style: Improve the Efficiency and Effectiveness of StyleGAN Inversion” | 通过 *多层身份 loss* 与 *多阶段 refine* 的前馈网络快速逆向映射至 StyleGAN 潜在空间。 | 兼顾逆向质量与推理速度 | 与最优优化方法相当，但仅 0.1‑0.2s 完成一次逆向。 |
| **【31】** “Dual Contrastive Learning for Unsupervised Image‑to‑Image Translation” | 使用 **双编码器** + 对比学习，解决 **模式坍缩**（mode collapse）问题。 | 跨域图像映射的多模态一致性 | 在多组对抗任务中显著优于 CUT 与 CycleGAN。 |
| **【32】** “Contrastive Learning with Stronger Augmentations” | 将 **强增强** 产生的分布漂移作为学习信号，提升对比学习表征能力。 | 强增强导致的特征失真 | 在 ImageNet 上 top‑1 76.2%（接近监督 76.5%），验证了强增强的有效性。 |
| **【34】** “Exploring Visual Engagement Signals for Representation Learning” | 把 **社交互动**（点赞、评论）视为弱监督信号，训练视觉特征。 | 从低层视觉到高层社交语义的桥接 | 在情感识别、政治倾向等下游任务上均有提升。 |

#### 趋势解读  

- Transformer 已不局限于 **自然语言**，在 **视图合成、光流分割、跨域映射** 中显示出强大的全局关联学习能力。  
- **几何先验被削弱**（如【26】），但在某些任务仍需要显式的几何约束（如 3D‑Mesh 重建），两者并存形成 **“几何‑Transformer 混合”** 的新研究热点。  

---

### 3. 轻量化、高效模型与低资源应用  

| 论文 | 场景 | 轻量化手段 | 关键性能 |
|------|------|------------|----------|
| **【5】** “Improved Real‑Time Face Recognition at Low Resolution” | 低分辨率 (15‑45 px) 人脸识别（监控、机场） | LBPH + CLAHE + Viola‑Jones 人脸检测 + Android 更新工具 | 15px 下 78.4% 准确率，45px 达 98% |
| **【11】** “SiamCorners: Siamese Corner Networks for Visual Tracking” | 实时目标跟踪 | **Anchor‑free** 角点预测 + 多层特征聚合 + 罚项选择 | AUC 53.7% (NFS30) / 61.4% (UAV123)，42 FPS |
| **【15】** “Training Deep Capsule Networks with Residual Connections” | 深层胶囊网络 | **残差连接** 促进深层胶囊梯度流 | 在 MNIST、Fashion‑MNIST、Small‑NORB 上均提高准确率 |
| **【35】** “AsymmNet: Towards ultralight CNNs using asymmetrical bottlenecks” | 移动端 CNN 部署 | **不对称瓶颈**：第一 1×1 卷积降维，第二 1×1 卷积扩大，特征复用 | 在 <220M MAdds 规模下精度提升，且可直接替换 InvertedResidual。 |
| **【43】** “Multiple feature fusion‑based video face tracking for IoT big data” | IoT 场景的人脸追踪 | 融合颜色直方图 + 边缘特征 + 粒子滤波 + 自适应窗口 | 追踪准确率提升，计算复杂度降低，抗干扰性增强。 |

#### 共同特点  

- **端到端** 设计（如【11】的角点回归、【5】的全流程）降低了 **预处理/后处理** 的复杂度。  
- **特征压缩或重用**（不对称瓶颈、残差胶囊）是提升 **计算/内存效率** 的关键手段。  

---

### 4. 多模态/跨域感知系统  

| 论文 | 多模态来源 | 技术亮点 | 实验场景 |
|------|-----------|----------|----------|
| **【1】** “PURE: Passive Multi‑person Identification via Deep Footstep Separation” | 足迹声学 + 空间感知 | 深度足迹分离 + 对抗学习提升跨域鲁棒性；仅 1 步即可识别 | 室内环境，跨域 90%+ 识别率 |
| **【3】** “Graph‑based Thermal‑Inertial SLAM...” | 热成像 + 惯性测量 | 前端使用 **Mixture Density Network** 进行概率深度特征抽象；后端图优化 + 环路检测 | 室内机器人、手持设备、地下隧道（SubT） |
| **【12】** “Spectral MVIR” | 多视角 RGB + LED 灯光光谱 | 结合相机光谱灵敏度、光源 SPD 的 **光谱渲染模型**；联合估计形状、光谱反射率 | 合成 + 实际对象，展示高保真光谱‑3D 重建 |
| **【13】** “Depth Completion using Plane‑Residual Representation” | 稀疏深度 + RGB | **Plane‑Residual** 表示把深度回归拆成平面分类 + 残差回归，减轻绝对深度回归难度 | 在 KITTI/NYU 等基准上实现更快、更准的深度补全 |
| **【16】** “TransRPPG: Remote Photoplethysmography Transformer for 3D mask PAD” | 脸部皮肤 rPPG 信号 + 多尺度时空图 | **Transformer** 对 MSTmap 进行全局时空关系挖掘；轻量 (547K 参数) | 在两大 3D‑mask PAD 数据集上实现 SOTA，适合移动端 |
| **【25】** “A‑SDF: Learning Disentangled Signed Distance Functions for Articulated Shape Representation” | 无先验的关节/部件信息 | **形状‑姿态** 双码本 + 测试时自适
