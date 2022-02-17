# 2022-02-16 · cs.CV · Part 1/1

> 论文数：26 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑02‑16 计算机视觉（cs.CV）日度研究动态报告**  
（共 26 篇论文，全文基于作者提供的摘要撰写，未进行任何凭空推断）

---

## Ⅰ. 视觉 Transformer 与自注意力的高效化
### 1）热点概览  
近年来，基于 **Transformer** 的视觉模型（ViT、DETR 等）因其强大的建模能力而迅速成为主流。但自注意力的 **二次复杂度**（ O(N²) ）在高分辨率图像上会导致算力和时延压力。因此，**“在保持或提升精度的同时削减计算量”** 成为当前的研究焦点。

### 2）代表性工作  

| 论文 | 核心贡献 | 方法亮点 | 实验/应用 |
|------|----------|----------|-----------|
| **[1] Not All Patches are What You Need: Expediting Vision Transformers via Token Reorganizations** | 在 ViT 前向过程中 **动态重组图像切片（tokens）**，保留关注度高的 token，融合低关注度 token，以此降低 MHSA 与 FFN 的计算。 | - 通过 **类 token 注意力** 指导 token 重要性判别<br>- 兼容原始 ViT 训练流程，无额外参数<br>- 两种使用模式：①相同 token 数下加速推理；②相同计算预算下使用更多高分辨率 token 提升精度 | DeiT‑S 推理速度提升 50%，精度仅下降 0.3%；在相同 FLOPs 下，ImageNet Top‑1 提升约 1%。 |
| **[4] RNGDet: Road Network Graph Detection by Transformer in Aerial Images** | 将 **Transformer + 模仿学习** 用于 **道路网络图的逐点生成**，直接从高分辨率航拍图像输出拓扑正确的道路图。 | - **迭代式 vertex‑by‑vertex 生成**，天然保持拓扑一致性<br>- 通过 **imitation learning** 学习人工标注的生成策略<br>- 能处理复杂交叉口的多路入度 | 在公开道路图谱数据集上超越传统分割‑后处理和图‑预测方法，展示了更好的拓扑完整性。 |
| **[8] ActionFormer: Localizing Moments of Actions with Transformers** | 将 **Transformer 的局部自注意力** 与 **多尺度特征** 结合，用单阶段（single‑shot）网络直接对每一帧进行动作类别与时间边界预测。 | - **无需候选段（proposal）或预设锚框**，简化流水线<br>- 轻量解码器实现 **每时刻分类 + 边界回归**<br>- 多尺度特征提升对短、长动作的检出率 | 在 THUMOS14 上 mAP@tIoU=0.5 达 71.0%（领先 14.1%），在 ActivityNet 1.3 与 EPIC‑Kitchens 也取得显著提升。 |
| **[23] Vision Models Are More Robust And Fair When Pretrained On Uncurated Images Without Supervision** | 大规模 **无标签、未筛选的互联网图像（十数十亿）** 上进行自监督预训练（10B 参数），探索模型在 **鲁棒性、公平性、跨地域、艺术风格感知** 等多维度的表现。 | - 采用 **自监督 discriminative pre‑training**（如 SimCLR/MoCo 变体）<br>- 参数规模扩大至 100 亿避免欠拟合<br>- 系统评估 50+ 基准，覆盖公平性、分布迁移、细粒度、图像复制检测等 | 结果显示：在多数任务上与 ImageNet‑supervised 模型持平或更优，且在偏见、对抗扰动等方面更为稳健。 |

### 3）趋势与洞察  
- **自适应 Token 抽取**（EViT）展示了在 **推理阶段** 做轻量化的可行路径，未来可能与 **稀疏注意力** 或 **可分离卷积** 进一步结合。  
- **显式拓扑生成**（RNGDet）表明 Transformer 不再局限于密集特征图，可直接输出 **图结构**，对自动驾驶、地图制作等应用价值显著。  
- **单阶段动作定位**（ActionFormer）取消了传统的“proposal‑generate‑classify”三阶段，预示着 **统一、端到端的时空建模** 将成为视频理解的主流。  
- **海量无标签预训练**（23）证明 **数据多样性** 与 **规模** 能提升模型的社会属性（公平、少偏见），预示未来会有更多 **大规模、去标注** 的视觉模型出现。

---

## Ⅱ. 鲁棒性、可靠性与安全性
### 1）热点概览  
在自动驾驶、安防等安全关键场景，**对抗扰动、过度自信** 预测以及 **模型偏差** 仍是导致系统失效的主要因素。研究聚焦于 **提升模型对噪声/扰动的容忍度**，以及 **提供更可信的概率输出**。

### 2）代表性工作  

| 论文 | 关键创新 | 方法细节 | 结果亮点 |
|------|----------|----------|----------|
| **[2] Applying adversarial networks to increase the data efficiency and reliability of Self-Driving Cars** | 通过 **GAN** 生成危害性扰动图像，扩充训练集，提高 CNN 在自驾场景下的鲁棒性。 | - GAN 学习生成 *realistic* 对抗样本<br>- 生成样本直接用于 **CNN 再训练**，无需大量真实数据<br>- 在真实小车实验中提升 18% 分类准确度；仿真中实现 **30 分钟零碰撞** | 证明 **对抗数据增强** 可在小数据情况下显著提升安全性。 |
| **[5] Reducing Overconfidence Predictions for Autonomous Driving Perception** | 将 **Logit 层的概率分布** 通过 **Maximum Likelihood (ML)** 与 **Maximum A‑Posteriori (MAP)** 重新解释，替代 Softmax/Sigmoid 以获得更校准的置信度。 | - 直接利用已训练网络的 Logit 输出，无需重新训练<br>- 在 KITTI 与 Lyft Level‑5 的 **RGB 与 LiDAR（Range‑View）** 上验证 | 与传统 Softmax 相比，提供更具解释性的 **概率分数**，对下游决策（路径规划等）更安全。 |
| **[16] Bias in Automated Image Colorization: Metrics and Error Types** | 对 **GAN‑based DeOldify** 自动上色模型的 **颜色偏差** 进行细粒度测量，发现 **去饱和、蓝移、趋向训练均值** 等系统性错误。 | - 设计 **局部/区域** 偏差指标<br>- 分类错误类型（色偏、饱和度、整体偏移） | 为后续上色模型的 **公平性与可解释性** 提供评估基准。 |
| **[20] A Developmentally‑Inspired Examination of Shape versus Texture Bias in Machines** | 重新审视 **CNN 的形状/纹理偏好**，使用更贴近儿童认知实验的刺激与流程，发现在此设置下网络更倾向 **形状** 而非纹理。 | - 采用 **开发心理学** 的实验范式<br>- 对多种预训练网络进行对比 | 为 **模型可解释性** 与 **偏差纠正** 提供新视角，暗示数据/任务设计对网络偏好有决定性影响。 |
| **[23] Vision Models Are More Robust And Fair When Pretrained On Uncurated Images Without Supervision**（亦见上）| 大规模无标签预训练显著提升 **对抗鲁棒性** 与 **公平性**。 | 同上 | 同上 |

### 3）趋势与洞察  
- **对抗数据生成**（GAN）已被证实在 **小样本、真实场景** 中提升安全性，未来可能与 **自监督扰动学习** 融合形成更高效的鲁棒训练框架。  
- **概率校准**（ML/MAP）提供了 **后处理** 方案，适用于已有模型的快速安全升级，值得在车载感知系统中推广。  
- **模型偏差评估**（颜色偏差、形状/纹理偏好）正在从 **定量指标** 入手，为 **公平性、可解释性** 打下测量基础。  

---

## Ⅲ. 数据效率、少样本与小规模加速
### 1）热点概览  
数据隐私、标注成本以及边缘设备算力限制，使得 **“用更少数据做更多事”** 成为重要研究方向。涉及 **小样本网络加速、无标签学习、在线适应** 等技术。

### 2）代表性工作  

| 论文 | 核心思路 | 方法要点 | 实验重点 |
|------|----------|----------|----------|
| **[7] Practical Network Acceleration with Tiny Sets** | 在 **极少训练样本** 场景下，**块级（block）裁剪** 优于传统的 **filter‑level 剪枝**，并提出 **recoverability** 衡量块剪裁后恢复难度。 | - **PRACTISE** 算法：先评估块 recoverability → 删除 → 仅用 tiny set 微调 | 22% 延迟下降，ImageNet‑1k 上准确率提升 7%；在 **data‑free / out‑of‑domain** 环境仍保持优势。 |
| **[12] Continuously Learning to Detect People on the Fly: A Bio‑inspired Visual System for Drones** | 用 **脉冲神经网络（SNN） + STDP** 在 **事件相机** 数据上实现 **在线学习** 检测行人。 | - 2 分钟事件序列 → SNN‑STDP 半监督训练<br>- 学习结束后停止 STDP，只做推理 | 与同等 CNN 对比，F1 提升 19%；展示 **边缘、低功耗** 场景的持续学习能力。 |
| **[15] FUN‑SIS: a Fully UNsupervised approach for Surgical Instrument Segmentation** | 完全 **无标签** 的外科手术器械分割，利用 **运动信息 + 形状先验** 生成伪标签，再通过 **噪声标签学习** 训练 per‑frame 分割网络。 | - 形状先验（可复用其他数据集）<br>- 生成 optical‑flow 图像 → GAN 进行伪标注<br>- 噪声标签学习网络提纯 | 在 MICCAI 2017 EndoVis、其他两套数据上，性能几乎匹配全监督最先进方法。 |
| **[18] Less is More: Surgical Phase Recognition from Timestamp Supervision** | 用 **单一时间戳**（而非完整边界）标注手术阶段，提出 **不确定性感知时间扩散（UATD）** 把戳点扩散到高置信邻帧，生成可靠伪标签。 | - 关键假设：手术阶段是 **连续、长时段**<br>- 迭代扩散降低边界不确定性 | 注释时间降低 74%；在多套手术数据上接近全标注方法的准确率。 |
| **[25] Edge Data Based Trailer Inception Probabilistic Matrix Factorization for Context‑Aware Movie Recommendation** | 将 **边缘设备产生的视觉/文本特征**（CNN 提取的预告片图像 + NIC 生成的字幕）融入 **概率矩阵分解（PMF）** 推荐框架。 | - 使用 **Inception** 与 **NIC** 提取特征<br>- 融合进 **Ti‑PMF**（端到端） | 在三套真实数据集上显著提升评分预测精度，展示 **跨模态特征在推荐中的价值**。 |
| **[26] Ensemble Learning techniques for object detection in high‑resolution satellite images** | 对 **VHR（Very High Resolution）** 卫星图像目标检测进行 **集成学习** 评估，展示在防务等高价值场景下的效益。 | - 系统梳理 **多模型融合** 方法（投票、加权、堆叠等）<br>- 实例：沙漠地区车辆检测 | 实验证明集成能显著提升检测精度，提供实用的 **工程化参考**。 |

### 3）趋势与洞察  
- **块级裁剪 + Recoverability**（PRACTISE）为 **极少数据** 场景提供了高效的模型压缩思路，类似于 **结构化稀疏**，有望在移动端、车载端快速部署。  
- **生物启发的在线学习**（SNN‑STDP、UATD）显示 **少量交互、增量学习** 在资源受限平台（无人机、手术室）具备可行性，未来可能结合 **元学习** 进一步提升适应速度。  
- **跨模态特征融合**（Ti‑PMF、Ensemble for VHR）表明 **视觉信息** 仍是提升推荐与遥感任务效果的重要信号，且 **端到端可训练的融合结构** 正在成为主流。  

---

## Ⅳ. 多模态、跨域与光照适应
### 1）热点概览  
从 **水下声学图像 ↔ 航空彩色图像**、**光照变化** 到 **多传感器人脸防伪**，跨模态、跨域信息互补正被广泛探索，以提升定位、检测或识别的鲁棒性。

### 2）代表性工作  

| 论文 | 任务 | 方法核心 | 数据/实验 |
|------|------|----------|----------|
| **[3] Cross‑view and Cross‑domain Underwater Localization based on Optical Aerial and Acoustic Underwater Images** | 水下机器人定位（跨视角 & 跨域） | 利用 **颜色航空图像 ↔ 声学水下图像** 的对应关系，提高在港口、码头等半结构化环境下的定位精度 | 在真实码头数据集上相较于 **dead‑reckoning** 有显著误差降低 |
| **[13] Learning to Adapt to Light** | 统一处理 **低光增强、曝光校正、色调映射** 三类光照相关任务 | - **频率分解模块** 将低频（全局光
