# 2018-11-19 · cs.CV · Part 1/1

> 论文数：63 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2018‑11‑19 cs.CV 研究动态报告  
（共 63 篇论文）  

## 1. 本日热点方向概览  

| 方向 | 核心议题 | 代表性技术/关键词 |
|------|-----------|-------------------|
| **场景文字检测** | 高速、方向感知的文字定位 | Pixel‑Anchor、语义分割 + SSD、FPN、ASPP、Adaptive Predictor Layer |
| **域适应 & 迁移学习** | 通过特征尺度、分类层特征实现跨域/跨任务迁移 | Adaptive Feature Norm、Classification‑Layer Transfer、Switchable Normalization |
| **弱监督视频行为识别** | 仅视频级标签学习动作定位 | STAR、TR‑LSTM、Higher‑order Network |
| **深度/姿态估计** | 面向室内、低资源场景的深度与相对位姿预测 | Indoor GeoNet、Multi‑scale 3D Conv (M3D) |
| **人员Re‑ID 与多模态身份识别** | 融合时空特征、属性、音频等多源信息 | M3D ReID、CA3Net、Consistent Attentive Siamese、iQIYI‑VID、Multi‑modal Attention |
| **医学影像分割 & 疾病分级** | 多序列 MRI、眼底、颅骨等特定任务的自动化 | MS‑lesion segmentation (Seq‑Dropout)、DeepSeeNet (AMD)、DenseNet‑Encoder for brain tumour, M2U‑Net (retinal vessels) |
| **生成式图像翻译 & 组合生成** | 多域、无配对、注意力驱动的图像到图像转换 | SAT、SEIGAN、AEEN‑HOA (Zero‑Shot) |
| **注意力机制 & 可解释性** | 让注意力更具辨别性、在训练中显式约束 | Sharpen Focus、Show‑Attend‑Translate、Explain‑to‑Fix (E2X) |
| **SLAM / 位置估计** | 多相机协作、特征嵌入的“想象”定位 | Collaborative Dense SLAM、Deep Imagination |
| **模型压缩 & 轻量化** | 通过结构改造或张量分解降低计算/存储 | FotonNet (2D + 3D), Tensor‑Ring LSTM, M2U‑Net, Switchable Normalization |
| **其他创新** | 检索、零样本学习、对抗攻击、智能标注等 | ASDA (检索)、AEEN‑HOA (零样本)、CycleGAN 攻击、自动 3D 打印水印读取等 |

整体来看，**多任务融合、弱监督学习、跨域特征规范化以及模型轻量化**是本日最显著的趋势；在医学与安防两大应用场景中，深度网络正向“**可解释 + 可迁移**”的方向快速演进。

---

## 2. 代表性工作细分（逐篇概述）

> 为便于阅读，下面按照上述热点方向分组，对每篇论文的**核心贡献、关键方法、实验设置 / 数据集、主要结果**作了完整描述。所有专有名词均保持原文英文。

### 2.1 场景文字检测  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **1** | **Pixel‑Anchor**：一次前向传播即可检测任意方向文字，兼顾定位精度与实时性。 | - 将 **semantic segmentation** 与 **SSD** 融合，特征共享。 <br> - 编码‑解码部件使用 **FPN + ASPP** 处理大小、宽高比巨大变异。 <br> - 引入 **Adaptive Predictor Layer** 替代传统 SSD 的锚框预测。 <br> - 采用 **anchor‑level attention** 与 **fusion NMS** 完成后处理。 | 对 **ICDAR‑2015**（960×1728）实现 **F‑score 0.8768**，速度 **10 FPS**；整体超越同类方法在准确率与速度上的均衡。 |

### 2.2 机器人环境建图  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **2** | 自动从机器人获取的稀疏测量中 **推断完整楼层平面图**，可在线更新。 | - 从稀疏点云提取 **扩展结构布局平面**（extended structural layout surfaces）。 <br> - 在线推断 **房间边界** 与 **自由空间**，为后续路径规划提供 “water‑tight” 环境模型。 | 在多个真实机器人数据集上验证，能够在缺失测量的情况下恢复接近完整的 floor‑plan。 |

### 2.3 域适应 & 迁移学习  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **3** | 揭示 **特征范数 (feature norm)** 对目标域判别的关键影响，提出 **Adaptive Feature Norm (AFN)**，无需额外参数。 | - 逐渐将源/目标特征范数放大至 **宽范围**，实现更好迁移。 <br> - 统一 **标准** 与 **partial** 域适应的计算框架。 | 在 **Office‑Home** 提升 **11.5 %**，在 **VisDA2017** 提升 **17.1 %**，显著超过最先进方法。 |
| **4** | 利用 **预训练 CNN 分类层特征** 加快迁移学习；在分类层后新增轻量层，仅 fine‑tune 该层即可。 | - 只训练 **新附加层 + 原分类层**，收敛快且不牺牲准确率。 <br> - 系统评估 **样本数量**、**相似度**、**差异性** 对迁移效果的影响。 | 与常规全层 fine‑tune 相比，收敛速度提升数倍，平均分类精度略有提升。 |
| **36** | 探索 **不同层使用不同归一化方式** 是否必要，提出 **Switchable Normalization (SN)**。 | - 每层后接 **可切换归一化**（BatchNorm、LayerNorm、InstanceNorm 等的学习加权）。 <br> - 大规模实验（ImageNet、COCO、Cityscapes、ADE20K）分析深度、批大小、任务差异对归一化选择的影响。 | 结果显示：① 让每层自行选择归一化显著提升学习与泛化；② 归一化选择主要受 **网络深度** 与 **batch size** 影响；③ 不同任务/数据集偏好不同归一化。 |

### 2.4 视频行为识别（弱监督 / 高效）  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **5** | **STAR**（Segregated Temporal Assembly Recurrent）：仅使用视频级标签实现 **多动作检测**。 | - **Attention‑based 片段组装**：为每个类学习可变注意力权重，抑制背景噪声。 <br> - 将组装特征送入 **增强型 RNN** 捕获动作时序关系。 <br> - 引入 **ST‑GradCAM**（segregated temporal gradient‑weighted class activation mapping）提升时间 proposal 精度。 | 在 **THUMOS'14** 与 **ActivityNet1.3** 上超越最新弱监督方法，性能媲美全监督基线。 |
| **19** | **TR‑LSTM**：利用 **Tensor Ring Decomposition** 压缩 LSTM 输入‑hidden 矩阵，实现 **高维序列**（视频/文本）上的轻量化。 | - 将输入‑hidden 线性层分解为 **TR‑cores**，显著降低参数与计算。 <br> - 端到端训练，无需额外预训练。 | 在多个动作识别数据集上优于 **Tensor‑Train LSTM** 与其他竞争模型。 |
| **21** | **Higher‑order Network**：把 **高阶操作**（权重本身由数据生成）引入视频时空建模，兼容 **自注意力** 思路。 | - 通过 **learnable higher‑order functions** 让卷积权重根据局部上下文自适应生成。 <br> - 可视为 **Residual + Network‑in‑Network** 的高阶推广。 | 在 **Something‑Something V1/V2、Kinetics、Charades** 上取得或超过最先进水平。 |

### 2.5 深度 / 位姿估计（室内场景）  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **6** | **Indoor GeoNet**：在 **室内** 采用 **弱监督**（利用 RGB‑D）提升深度与相对姿态估计。 | - 基于 **GeoNet** 框架，加入 **部分深度监督**（利用已知 RGB‑D 深度）。 <br> - 通过几何约束在 **novel view synthesis** 中强化学习。 | 在室内新场景上 **depth/pose 误差显著下降**，合成新视图的重建误差提升 **3×**。 |
| **41** | **Geo‑CNN**：在 **3D 点云** 上引入 **GeoConv**，显式捕获局部几何结构。 | - 对每个点及其邻域计算 **edge features**，在 **三个正交基** 上分解并根据 **角度权重** 聚合。 <br> - 可无缝嵌入任何点云处理流水线。 | 在 **ModelNet40** 与 **KITTI** 上实现 **state‑of‑the‑art** 分类/检测性能。 |

### 2.6 人体再识别 & 多模态身份识别  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **7** | **M3D ReID**：在 **两流** 架构中加入 **Multi‑scale 3D (M3D) 卷积层** 与 **Residual Attention Layer (RAL)**，兼顾空间‑时间特征。 | - M3D 在 2D CNN 基础上插入 **少量参数** 的多尺度 3D 卷积，实现时序感受野扩展。 <br> - RAL 通过 **残差注意力** 同时强化空间区域与时间片段。 | 在 **MARS、PRID2011、iLIDS‑VID** 上显著超越传统 3D Conv 与最新 ReID 方法。 |
| **12** | **Consistent Attentive Siamese Network**：在 Siamese 框架中加入 **注意力一致性约束**，仅使用身份标签。 | - 通过 **attention‑consistency loss** 强制同一人物的不同视角产生相似注意图。 <br> - 可解释性提升：注意图直接展示匹配依据。 | 在 **CUHK03‑NP、DukeMTMC‑ReID、Market‑1501** 上取得竞争性能。 |
| **23** | **CA3Net**：融合 **属性‑外观 (Attribute‑Appearance)** 双流，加入 **Attention‑LSTM** 与 **空间依赖**。 | - 属性分支使用 **Attention‑LSTM** 捕获属性间上下文。 <br> - 外观分支在全身、水平、垂直部位上学习多尺度特征，利用 **空间依赖**。 | 在 **Market‑1501、DukeMTMC‑reID** 上实现显著提升。 |
| **24** | **iQIYI‑VID**：首个 **600K 视频片段、5K 名人** 的大规模 **多模态** 身份识别数据集。 | - 包含 **face、head、body、audio** 四模态特征。 <br> - 提出 **Multi‑modal Attention** 融合模块，提高跨模态匹配。 | 基线 **人脸、ReID、说话人识别** 模型在该数据集仍有较大提升空间，验证了多模态需求。 |
| **58** | **Scalable Logo Recognition using Proxies**：把 **logo 检测** 视为 **few‑shot** 检测任务。 | - **Universal logo detector**（类无关）定位潜在 logo 区域。 <br> - **Few‑shot recognizer** 使用 **Triplet loss + Proxy** 进行最近邻检索。 <br> - 新建 **PL2K**（2000 logo、295k 图像）数据集。 | 在 **PL2K** 测试集 Recall = 97 %，mAP = 0.6；在 **FlickrLogos‑32** 上 mAP = 0.565，领先现有方法。 |

### 2.7 医学影像分割 & 疾病分级  

| # | 核心贡献 | 方法要点 | 数据集 / 结果 |
|---|----------|----------|----------------|
| **14** | **Sequence Dropout**：针对 **多序列 MRI**（T1/T2/PD/FLAIR）做 **序列自适应**，在缺失部分序列时仍保持最优性能。 | - 在训练时随机 **Dropout** 任意 MRI 序列，迫网络学习 **序列无关特征**。 <br> - 同时量化各序列对 MS 病灶分割的贡献。 | 在 **ISBI 2015** MS Lesion Challenge 上 Dice = 0.684（第二名），证实 **FLAIR** 为关键序列。 |
| **15** | **DeepSeeNet**：使用 **双眼 CFP** 自动给出 **AMD** 简化严重度评分（0‑5）。 | - 首先检测 **drusen 大小** 与 **色素异常**（两眼独立），随后基于 **AREDS Simplified Severity Scale** 计算患者总体分数。 | 在 **58,402** 训练图、**900** 测试图上，患者级别准确率 **0.671**（kappa 0.558），优于眼科专家 (0.599)。 |
| **22** | **Pretrained DenseNet Encoder for Brain Tumor Segmentation**：使用 **ImageNet 预训练 DenseNet** 仅 fine‑tune **
