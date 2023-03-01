# 2023-02-28 · cs.CV · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑02‑28 cs.CV 当日研究动态报告  

## 1️⃣ 研究热点概览  

| 热点方向 | 论文数量 | 关键技术 / 关键词 |
|----------|----------|-------------------|
| **视觉定位与检索** | 3（1、15、20） | Global Proxy‑based Hard Mining、Bird’s‑Eye‑View (BEV) 位置描述、Helix‑shaped 神经隐式表面学习 |
| **自监督 / 弱标签学习** | 7（4、5、7、9、10、32、57） | Foundation Model、Mask‑Image‑Modeling (MIM)、SE(3) 等变性、On‑Manifold 对抗样本、Efficient MAE、Mask3D |
| **点云、LiDAR 与三维感知** | 9（11、15、30、34、43、44、51、70、71） | 对比学习、Group Convolution、颜色‑几何耦合、Proxy‑Former、Plain Transformer、Edge Sampling |
| **鲁棒性与安全** | 5（6、8、9、10、52） | Raindrop 对抗攻击、长尾分布校准、A‑RES‑Bench、On‑Manifold 频域扰动、Backdoor 频域触发 |
| **多模态匹配 / 跨域学习** | 6（3、19、20、21、53、68） | 多模态图像匹配、CLIP 文本检测、双表示手部、IntrinsicNGP、视觉‑动态注入 |
| **增量 / 少样本学习** | 5（2、4、36、45、60） | 手术动作自动标注、Weakly Incremental Segmentation、Crop‑Paste 增广、少样本GAN、Generic‑to‑Specific 蒸馏 |
| **视频 & 动作理解** | 5（13、24、31、49、68） | 时序一致的测试时优化、单帧视频填补、事件相机手部跟踪、Hop‑wise GraphFormer、视频时刻检索 |
| **生成模型与可控性** | 4（26、31、42、65） | Diffusion 控制、事件‑深度融合、3D 动作预测、Diffusion‑based 单目深度 |
| **高效 / 自动化网络架构搜索** | 3（61、70、74） | PA&DA 梯度方差采样、Plain Transformer 预训练、First‑Topology‑Second‑Operator NAS |
| **特定应用系统** | 12（14、16、18、22、23、25、33、46、47、58、66、71） | 模块化仪表读数、Camera‑to‑Robot 标定、统一表情生成、群体行为、文化遗产分类、沉浸式手势触摸、层次化人脸重建、农田池塘检测、Ghost‑Residual 超分、可解释生物医学流水线、牛只身份认证、光照效果合成 |

> **总体趋势**：在 2023 年 2 月底，**自监督预训练、跨模态融合、点云与 BEV 表示、以及模型鲁棒性评估** 成为最活跃的研究方向。与此同时，**少样本 / 增量学习** 与 **生成模型的可控性** 继续受到关注，尤其是将大模型（如 CLIP、ViT）迁移至资源受限或特定领域（遥感、医学、工业）的问题上。

---

## 2️⃣ 方向细分与代表性工作  

### 2.1 视觉定位与检索  

| 论文 | 任务 | 方法亮点 | 数据集 / 实验 |
|------|------|----------|---------------|
| **[1] Global Proxy‑based Hard Mining for Visual Place Recognition** | 场景定位（Place Recognition） | 引入 **proxy**（每个地点的全局描述子）构建全局相似度索引，实现 **硬样本 mini‑batch 采样**，可与任意 pair/triplet loss 结合，几乎无额外计算开销 | Pittsburgh、Mapillary‑SLS、SPED、Nordland（相对提升 >100%） |
| **[15] BEVPlace** | LiDAR‑基地点检索 | 将 **鸟瞰图 (BEV)** 作为输入，使用 **Group Convolution** 实现旋转等变特征；融合 **NetVLAD** 进行全局聚合，并借助几何距离估计查询点云位姿 | 大规模公开 LiDAR 数据集，召回率、视角鲁棒性均达 SOTA |
| **[20] HelixSurf** | 室内场景神经隐式表面恢复 | **Helix‑shaped** 交叉正则化：利用传统多视图立体的局部像素匹配来正则化神经隐式表面的学习，采用迭代交织的 **两条学习路径**（传统 MVS ↔ 神经隐式） | 室内重建基准，速度提升数十倍，几何误差优于最新方法 |

**共性**：均尝试把 **“全局几何结构信息”** 融入深度特征学习，以提升跨视角、环境变化下的检索或重建鲁棒性。**区别**在于：① 1 侧重 **离线硬负样本挖掘**；② 15 通过 **2‑D 视图投影** 把点云转化为图像特征；③ 20 采用 **神经‑几何互助** 的迭代框架。

---

### 2.2 自监督、弱标签与大模型驱动的学习  

| 论文 | 任务 | 创新点 | 关键数据/指标 |
|------|------|--------|---------------|
| **[4] Foundation Model Drives Weakly Incremental Learning for Semantic Segmentation** | 增量语义分割（WILSS） | 通过 **pre‑training‑based co‑segmentation** 生成伪标签； **dense contrastive loss** 与 **memory‑based copy‑paste** 抑制遗忘 | Pascal VOC / COCO 15‑5 设置，mIoU 分别提升 3.4% / 6.1% |
| **[5] Remote Sensing Scene Classification with Masked Image Modeling (MIM)** | 遥感场景分类 | 用 **MIM‑预训练 ViT** 替代监督预训练，显著提升 Top‑1 Accuracy（最高提升 18%） | Merced、AID、NWPU‑RESISC45、Optimal‑31 |
| **[7] Self‑Supervised Category‑Level Articulated Object Pose Estimation with Part‑Level SE(3) Equivariance** | 类别级关节姿态估计 | 引入 **part‑level SE(3) 等变性**；通过 **姿态‑形状解耦** 自动生成 **canonical shape** 与 **刚体变换** | 合成/真实数据集，完成度显著优于有监督基准 |
| **[9] ARES‑Bench (Robustness Benchmark)** | 分类模型鲁棒性评估 | 评测 **55** 种 ImageNet 模型（CNN/Transformer）在 **对抗攻击、自然腐蚀、OOD** 三大维度的表现；提出 **robustness curve** 与 **trade‑off** 结论 | 发现对抗训练对 Transformer 效果尤佳，预训练提升自然鲁棒性 |
| **[10] Improving Model Generalization by On‑manifold Adversarial Augmentation in the Frequency Domain** | OOD 泛化 | **AdvWavAug**：在 **小波域** 上投射、修改图像以保持在 **数据流形** 上；配合 **AdvProp** 训练框架 | ImageNet + 多种失真测试集，提升 SOTA Transformer 泛化 |
| **[32] Efficient Masked Autoencoders with Self‑Consistency (EMAE)** | MIM 预训练效率 | **并行掩码** 将图像划分为 K 个不重叠块； **自一致性学习** 确保同一区块在不同掩码轮次的预测一致 | 只需 13% MAE 预训练时间即可在 ViT‑Large 上达到 SOTA 迁移性能 |
| **[57] Mask3D: Pre‑training 2D Vision Transformers by Learning Masked 3D Priors** | 2D ViT 3D 先验学习 | 同时 **mask RGB 与 Depth**，在单帧 RGB‑D 上做重建，直接把 **3D 结构信息** 注入 2D ViT | 在 ScanNet、NYUv2、Cityscapes 上 mIoU 提升约 6.5% 对比 Pri3D |

**共性**：**自监督 / 预训练** 成为提升 **跨域、少标签** 场景性能的关键手段。大模型（ViT、Foundation Model）提供 **强特征初始**，而 **噪声/流形保持**（小波、3D‑mask）帮助模型在 **分布转移** 中保持鲁棒。  

**亮点差异**：  
- **[4]** 侧重 **增量学习** 与 **伪标签生成**，采用对比损失抑遗忘。  
- **[5]** 把 **MIM** 引入 **遥感** 场景，展示了 **跨领域自监督** 的可行性。  
- **[7]** 通过 **SE(3) 等变** 直接在 **无标签** 条件下实现 **姿态解耦**。  
- **[9]** 提供 **全景鲁棒性基准**，为后续改进提供统一评估。  
- **[10]** 将 **对抗扰动** 从“离流形”转向 **流形内**，在频域实现高效数据增强。  
- **[32]** 解决 MIM **数据利用率低** 与 **预测不一致** 的痛点。  
- **[57]** 用 **RGB‑D** 直接为 **2D ViT** 注入 **3D 先验**，突破传统 3D‑对比学习的复杂度。

---

### 2.3 点云、LiDAR 与三维感知  

| 论文 | 任务 | 方法 | 实验 |
|------|------|------|------|
| **[11] CLR‑GAM** | 点云自监督表征学习 | **Guided Augmentation** + **Guided Feature Mapping**，在对比学习中动态探索高维增强空间 | 3D 分类、Few‑shot、部件分割均创 SOTA |
| **[30] PCR‑CG** | 点云配准（颜色‑几何） | **2D‑3D 跨模态学习**：将图像像素特征投影到点云对应区域，实现 **颜色信息显式嵌入** | 3DLoMatch 注册召回提升 6.5% |
| **[34] ProxyFormer** | 点云补全 | 将点云划分为 **已有 & 缺失** 两部分，使用 **proxy** 与 **Missing‑Part‑Sensitive Transformer** 预测缺失点 | 多基准数据集 SOTA，推理最快 |
| **[43] Unified BEV Model for Joint Learning of 3D Local Features and Overlap Estimation** | 点云配准 & 回环检测 | **稀疏 UNet‑like BEV 网络** 同时输出 **局部特征** 与 **重叠概率**，采用 **Cross‑Attention** 融合 | KITTI / Apollo‑SouthBay 重叠估计显著提升，配准误差最小 |
| **[44] AdaptiveShape** | 3D 检测（形状多样） | **Geometry‑Aware Anchor Distribution** 与 **Group‑wise 数据增强**，提升对 **复杂车辆** 的检测 | 大型车辆 AP +10.9% |
| **[51] Attention‑based Point Cloud Edge Sampling (APES)** | 点云采样 | 受 **Canny 边缘** 启发，使用 **注意力模块** 定位轮廓点；非生成式、直接采样 | 在常见基准任务上采样质量显著优于 Farthest‑Point & Random |
| **[70] Applying Plain Transformers to Real‑World Point Clouds** | 点云语义/检测 | 基础 **plain Transformer** + **MAE‑预训练 + Drop‑Patch**，不加入局部卷积偏置 | S3DIS 语义分割、ScanNet 检测均创 SOTA，计算成本更低 |
| **[71] PixHt‑Lab** | 图像合成灯光 | **Pixel‑Height → 3D** 映射，实现对 **软阴影 / 反射** 的真实渲染 | 较传统 2D 方法提升光照真实感 |
| **[14] Human‑like Alignment and Recognition for Analog Meter Reading** | 仪表读数 | 改进 **Spatial Transformer Networks** → **Spatial Transformed Module (STM)** + **Value Acquisition Module (VAM)**，全流程端到端学习 | 在破损、模糊仪表上实现更高准确率与实时性 |

**共性**：点云方向正从 **单纯几何特征** 向 **多模态、跨域、可解释** 方向演进，**颜色/视觉信息**、**BEV 投影**、**Transformer** 与 **自监督** 成为提升 **鲁棒性、效率** 的关键。  

**创新点对比**：  
- **[11]** 与 **[70]** 都使用 **对比学习**，但前者通过 **Guided Aug** 强化结构关联，后者用 **plain Transformer + MAE** 侧重 **大模型迁移**。  
- **[30]** 与 **[43]** 均关注 **配准**，前者显式利用 **颜色特征**，后者在 **BEV** 中同步学习 **特征与
