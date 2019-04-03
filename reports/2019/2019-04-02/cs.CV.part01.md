# 2019-04-02 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑04‑02 cs.CV 每日研究动态报告  

## 一、整体概览  
本日共收录 **53 篇** 计算机视觉（Computer Vision）方向的预印本文献，涉及 **医学影像/三维重建、对抗攻击与模型鲁棒性、多尺度/网络结构创新、跨模态感知融合、生成式模型、姿态与行为识别、开放集/检索及偏差分析、数据集与基准、以及若干应用层面** 等热点。  

从整体趋势来看，**“高效三维感知” 与 “跨模态协同”** 正在成为主流研究方向；在方法层面，**基于轻量化 2D 网络模拟 3D 信息、层级注意力、随机图结构搜索、以及自监督/对抗训练** 等新颖技术频频出现；与此同时，**对模型公平性、可解释性以及安全性的系统性评估** 也得到显著关注。以下按主题对每篇论文进行归类、核心贡献、方法要点、实验验证及可能的研究意义进行详细梳理。

---

## 二、热点方向与代表性工作  

### 1. 医学影像与三维重建  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 任务/实验 | 关键结论 |
|------|------|----------|----------|-----------|----------|
| **[1]** | **Thickened 2D Networks for Efficient 3D Medical Image Segmentation** | 提出“厚切 (thickened) 2D 输入”方式，用多切片通道喂入 2D 网络，实现 3D 上下文捕获。 | 1）早期多路复用 (early‑stage multiplexing) 2）切片敏感注意力 (slice‑sensitive attention) 解决信息混叠。 | CT 腹部多器官（尤其血管）分割；对比 3D UNet，保持低推理时延。 | 在保持 2D 推理速度的前提下，显著提升对复杂三维形状结构的分割精度。 |
| **[13]** | **Centerline Depth World Reinforcement Learning-based Left Atrial Appendage Orifice Localization** | 将左心耳（LAA）开口定位建模为围绕中心线的 **深度‑强化学习 (RL)** 搜索问题。 | RL 代理观测 **centerline‑to‑surface depth**，在压缩搜索空间中高效定位；仅 8 s 完成定位，比传统方法快 18 倍。 | 98 例 CT‑CTA 数据，误差接近专家标注。 | 在解剖变异大且目标体积微小的临床场景中，实现了高精度、低时延的自动化定位。 |
| **[41]** | **Towards annotation‑efficient segmentation via image‑to‑image translation** | 利用 **无配对图像‑到‑图像翻译**（presence ↔ absence）实现半监督肿瘤分割。 | 将图像编码为 **共有码 + 病灶特有码**；从共有码解码得到健康图像；加入特有码实现肿瘤再生成并同步产生分割掩码。 | BRATS（脑 MRI）与 LitS（肝 CT）两套合成/真实任务；Dice 分别提升至 0.83/0.74。 | 在极少标注的情况下，通过跨域翻译显著提升分割质量，为医用少标签学习提供新思路。 |
| **[42]** | **A Strong Baseline for Domain Adaptation and Generalization in Medical Imaging** | 给出 **多源‑多目标** 胸部 X‑ray跨域适配的强基线。 | 汇聚十个公开胸片数据集，统一训练‑测试流程；对比多种 DA / DG 方法，展示 **多样化患者分布** 对模型泛化的关键作用。 | 评估指标为 AUC；多源训练显著提升在未见数据集上的表现。 | 为医学影像跨机构迁移提供了可信的基准，强调数据多样性的重要性。 |
| **[45]** | **Identifying disease‑free chest X‑ray images with deep transfer learning** | 针对 CXR 常规筛查，构建 **高精度（100% Precision）** 正常影像筛选系统。 | 迁移学习：ImageNet‑预训练 **Inception‑ResNet‑v2** → 在放射科医生标注的 CXR 上微调；阈值调至 **召回 50%** 且无误报。 | 在公开胸片数据上评估，能够把正常片数减半而不漏诊。 | 为放射科工作流减负提供了可落地的深度学习方案。 |
| **[53]** | **X‑Ray CT Reconstruction of Additively Manufactured Parts using 2.5D Deep Learning MBIR** | 将 **CAD‑先验** 与 **2.5D 深度学习 MBIR** 结合，实现工业 CT 快速高质量重建。 | 训练网络以 **FBP + 高质量 MBIR** 为标签，采用 2.5D 切片‑多输入模式；GPU 实时推理。 | 在模拟 + 实际 AM 零件上对比传统 FBP 与 MBIR，保持 MBIR 质量且 10‑× 加速。 | 充分利用 CAD 先验，为增材制造质量检测提供了实时、准确的 CT 重建方法。 |

**趋势解读**  
- **2D → 3D 迁移**（如厚切 2D、中心线 RL）正在削减传统 3D 网络的计算与显存需求。  
- **自监督/跨域翻译** 被用于缓解标注稀缺（[41]），与 **多源训练**（[42]）共同推动医学模型的跨机构泛化。  
- **先验信息融合**（CAD‑先验、解剖中心线）在提升重建与定位精度方面展现出强大潜力。

---

### 2. 对抗攻击、模型安全与鲁棒性  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验/数据 | 结论 |
|------|------|----------|----------|-----------|------|
| **[2]** | **Curls & Whey: Boosting Black‑Box Adversarial Attacks** | 通过 **卷曲 (Curls) 迭代**（梯度升/降混合）与 **乳清 (Whey) 优化**（噪声压缩）提升黑盒攻击的多样性与噪声效率。 | 1）Curls 使迭代轨迹 “弯曲”，提升转移性 2）Whey 引入鲁棒性‑驱动的噪声压缩 | 在 ImageNet / Tiny‑ImageNet 上对比 PGD、C&W；L2 噪声降低 30%+；对抗集成模型、对抗训练模型均表现出更高成功率。 |
| **[12]** | **Adversarial Attacks against Deep Saliency Models** | 首次针对 **深度显著性预测** 提出 **稀疏特征空间攻击**。 | 只需模型部分层信息，利用特征层梯度生成 **更稀疏**、肉眼难觉的扰动；分析了感受野、层深度对扰动稀疏性的影响。 | 多种显著性网络（e.g., DSS, SAM) 在公开 Saliency 数据集上攻击成功率 > 80%。 | 暴露了显著性模型在安全敏感场景（如自动驾驶）中的潜在风险。 |
| **[21]** | **Finding and Visualizing Weaknesses of Deep Reinforcement Learning Agents** | 通过 **生成模型** 在状态空间进行 **目标函数优化**，合成能够显露 RL 代理弱点的视觉输入。 | 训练 **VAE / GAN** 捕捉环境状态分布，使用潜在变量梯度上升搜索极端奖励/惩罚状态；在 Atari 与自动驾驶模拟器上演示。 | 发现多种隐藏的失败模式，如“卡死”或“极端高奖励”情形；提供可视化解释。 | 为 **AI 安全** 与 **强化学习可解释性** 打开新路径。 |

**趋势解读**  
- **攻击多样化**（卷曲路径、特征空间稀疏化）正在突破传统黑箱攻击的单调噪声假设。  
- 对 **特定视觉任务**（显著性、RL）进行专门化攻击，表明 **安全评估正向细分化**。  

---

### 3. 多尺度特征与网络结构创新  
| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验 |
|------|------|----------|----------|------|
| **[3]** | **Res2Net: A New Multi‑scale Backbone Architecture** | 在单个残差块内部引入 **层级残差‑类似连接**，实现 **细粒度多尺度** 表征；提升每层感受野范围。 | Res2Net 块可嵌入 ResNet、ResNeXt、DLA 等主流骨干网；兼容各种视觉任务。 | CIFAR‑100、ImageNet、目标检测、显著性检测等均取得 **+1%~+2%** 增益。 |
| **[38]** | **Exploring Randomly Wired Neural Networks for Image Recognition** | 将 **随机图生成器** 视作网络结构搜索的统一框架，使用 **Erdős–Rényi、Barabási‑Albert、Watts‑Strogatz** 等模型产生多样化连通模式。 | 随机图网络在 ImageNet 上可达 **与手工设计网络相当** 的精度；证明 **更宽松的搜索空间** 同样能产出强网络。 | 多种随机生成器实验显示，部分结构在 FLOPs 相近情况下优于 ResNet‑50。 |
| **[25]** | **FCOS: Fully Convolutional One‑Stage Object Detection** | 首创 **anchor‑free、proposal‑free** 检测框架，以 **每像素回归** 代替传统锚框；简化训练并消除锚框超参数。 | 采用中心度 (centerness) 预测抑制低质量框；仅使用 NMS 作为后处理。 | 在 COCO 上 ResNeXt‑101‑64×4d‑101 backbone 达 **44.7 AP**，领先同类单阶段检测器。 |
| **[44]** | **MVX‑Net: Multimodal VoxelNet for 3D Object Detection** | 两种 **早期融合**（PointFusion、VoxelFusion）将 **RGB 与点云** 信息在 VoxelNet 前级别融合，提升 3D 目标检测。 | 与仅点云方法相比，KITTI 上 BEV/3D 检测 AP 提升约 **5%**；在 6/6 项排行榜中进入 Top‑2。 | 在 KITTI 骑行/车/行人三类上均取得显著提升。 |

**趋势解读**  
- **多尺度细粒度建模**（Res2Net）和 **随机图结构搜索** （[38]）代表了 **“从宏观到微观”** 的网络创新双轨。  
- **Anchor‑free 检测**（FCOS）正逐步取代传统锚框机制，简化模型并提升鲁棒性。  
- **早期跨模态融合**（MVX‑Net）正成为 3D 检测的主流趋势，显示出 **感知协同** 的价值。

---

### 4. 跨模态感知融合（视觉 + 深度、光照、文本、声音等）  
| 编号 | 题目 | 融合方式 | 关键技术 | 实验 |
|------|------|----------|----------|------|
| **[4]** | **DeepLight: Learning Illumination for Unconstrained Mobile Mixed Reality** | **LDR → HDR** 环视光照估计；仅利用 **低视场 LDR 图像 + 反射球** 采集的数据。 | 端到端网络，使用 **可微分光照渲染** 与 **球体图像匹配** 损失；在移动端实现互动帧率。 | 在室内外场景对比现有方法，渲染误差降低约 **30%**。 |
| **[9]** | **Progressive LiDAR Adaptation for Road Detection (PLARD)** | 将 **稀疏 LiDAR** 融入 **视觉图像** 路面分割。 | 两阶段适配：1）**数据空间适配**（高程差变换） 2）**特征空间适配**（级联融合）。 | KITTI 路面检测基准上 TOP‑1，显著提升夜间/雨天鲁棒性。 |
| **[10]** | **DSAL‑GAN
