# 2019-02-20 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2019‑02‑20 cs.CV 当日研究动态报告**  
（共 25 篇论文，涵盖动作预测、视频理解、医学影像、图像压缩与重建、网络结构轻量化、点云/3‑D 重建、对抗安全等多个热点方向）

---

## 一、整体热点概览

| 主题 | 涉及论文数量 | 主要研究任务 | 关键技术关键词 |
|------|--------------|--------------|----------------|
| **人体姿态/动作预测与识别** | 4（[1],[2],[7],[9]） | 长/短期人体运动预测、未剪辑视频的动作定位与识别、音视频事件同步定位、动态矩阵分解 | 局部结构表示、Self‑Attention、低秩稀疏分解、Seq2Seq、RNN |
| **医学影像采集、重建与诊断** | 9（[4],[6],[8],[13],[14],[15],[21],[22],[23]） | 停车监控→智能城市、运动伪影矫正、骨折检测、视盘杯分割、细胞追踪、低剂量X射线CT、全因死亡预测、对抗式数据增强、内镜深度估计 | GAN、CG‑SENSE、卷积神经网络（CNN）、对抗学习、自监督、知识融合 |
| **高效网络结构与模型压缩** | 3（[10],[11],[25]） | 在保持精度的前提下降低参数/计算量 | Displaced Aggregation Units (DAU)、ShuffleNet V2 + Atrous 可分离卷积、基于指针的全图分割框架 |
| **图像/点云压缩、去噪与简化** | 5（[3],[5],[12],[16],[17]） | 学习式图像压缩、噪声鲁棒分割、语义驱动3‑D 简化、稀疏分布式光谱解混、张量 Tucker 去噪 | Autoencoder + Importance Map、Progressive Hedging + ADMM、语义分割引导点云稀疏、分布式稀疏 NMF、Tucker 分解 |
| **目标检测/跟踪与多目标过滤** | 2（[4],[18]） | 实时停车位计数、复杂目标轨迹过滤 | 多帧视频融合、LSTM‑RNN 运动模型学习、低复杂度数据关联 |
| **对抗安全与鲁棒性** | 2（[24],[22]） | 黑盒攻击的感知质量约束、利用生成模型做数据增强 | Low‑Distortion Black‑Box Attack、Adversarial Augmentation |
| **其他创新学习框架** | 2（[19],[20]） | 预测编码+稀疏编码的视觉模型、年龄估计中的偏置分析 | Sparse Deep Predictive Coding、属性驱动的显年龄/实年龄回归 |

> **科普说明**：  
> - **长/短期**指对未来姿态的预测时间跨度；**未剪辑视频**是指完整电影或监控片段，标签只有视频级别，没有逐帧标注。  
> - **自监督**指不需要人工标注，利用视频自身的几何或时间关系生成伪标签。  
> - **对抗学习**在医学图像中常用于“让网络看到更难的样本”，提升模型对真实临床数据的鲁棒性。  

---

## 二、代表性工作详解

### 1. 人体姿态与动作预测/识别
| 论文 | 任务 | 方法亮点 | 实验/数据 |
|------|------|----------|-----------|
| **[1] Human Motion Prediction via Learning Local Structure Representations and Temporal Dependencies** | 长期与短期的人体运动预测（3D 骨架） | - **SkelNet**：针对身体各部件（手臂、躯干）设立专门的分支层，学习局部结构表示；<br>- **Skel‑TNet**：在 SkelNet 基础上加入 RNN 捕获时序依赖，最终通过前馈网络输出预测姿态。<br>- 首次在姿态预测中显式使用**局部结构**。 | 在 **Human3.6M** 与 **CMU Mocap** 数据集上取得显著误差降低。 |
| **[2] Learning Transferable Self‑attentive Representations for Action Recognition in Untrimmed Videos with Weak Supervision** | 未剪辑视频的动作定位 + 分类（弱监督） | - 使用 **Self‑Attention** 为每帧分配权重，抑制背景干扰；<br>- 引入 **Transfer Learning** 模块，将已有的剪辑视频知识迁移到未剪辑场景，提高分类准确率。 | 在 **THUMOS14** 与 **ActivityNet1.3** 上实验表明定位精度与分类准确率均优于基线。 |
| **[7] Dynamic Matrix Decomposition for Action Recognition** | 动作识别（基于外观变化） | - 利用 **低秩 + 结构稀疏矩阵分解（LSMD）** 对相邻帧差进行建模；<br>- 通过稀疏成分捕捉局部运动信息，提升对复杂动作的辨识。 | 在公开基准数据上展示了较高的检测准确率。 |
| **[9] Dual‑modality seq2seq network for audio‑visual event localization** | 同时出现的音频+视频事件定位（帧级或视频级） | - **AVSDN**：双模态 **sequence‑to‑sequence** 框架，融合音频与视觉特征；<br>- 支持 **全监督** 与 **弱监督** 两种训练方式。 | 在实验中相较于近期的深度模型取得更好定位效果。 |

**共性**：所有工作均强调**跨模态/跨时间信息的融合**，并尝试在标注稀缺的真实视频中提升性能。**差异**体现在模型细节：从局部结构分支（[1]）到自注意力权重（[2]）再到矩阵分解（[7]）以及双模态 Seq2Seq（[9]），展示了从 **特征层面** 到 **优化层面** 的多样化探索。

---

### 2. 医学影像采集、重建与诊断
| 论文 | 任务 | 方法亮点 | 数据/评估 |
|------|------|----------|-----------|
| **[4] Deep Learning Based Video System for Accurate and Real‑Time Parking Measurement**（IoT/Smart City） | 视频测算停车位占用率（实时） | - 使用 **DCNN** + **新型车辆追踪过滤器** 在多帧之间聚合信息，抑制遮挡与检测失误。<br>- 与使用雷达的商业系统相比，精度相近且成本更低。 | 在真实城市道路视频上实现 **实时** 运行，展示可扩展到城市规模。 |
| **[6] Motion Corrected Multishot MRI Reconstruction Using Generative Networks with Sensitivity Encoding** | 多次采样 MRI 的运动伪影校正 | - 先用 **CG‑SENSE** 产生运动受扰图像；<br>- 再用 **GAN**（生成对抗网络）去除伪影。<br>- 在不同运动幅度、采集 shots 与轨迹下均表现优于现有方法，且计算速度提升数倍。 | 合成数据上定量 / 定性评估均显示显著改进。 |
| **[8] Long‑Bone Fracture Detection using Artificial Neural Networks based on Line Features of X‑ray Images** | 骨折线段检测 | - 两种 **Hough 变换**（标准 vs. ADPO）提取骨骼线段；<br>- 从每条线提取 **13 维特征**，送入 **ANN** 分类。<br>- ADPO 通过 **参数自适应** 捕获细碎裂纹，略提升准确率至 **74.4 %**。 | 在公开 X‑ray 数据集上对比两套方案。 |
| **[13] Patch‑based Output Space Adversarial Learning for Joint Optic Disc and Cup Segmentation** | 视盘/杯分割（青光眼筛查） | - 轻量化分割网络 + **Morphology‑aware loss**；<br>- **pOSAL**：在输出空间进行 **patch‑level对抗学习**，实现跨数据集域适应；<br>- 在 **Drishti‑GS、RIM‑ONE‑r3、REFUGE** 三套数据上夺冠。 | 通过无监督域适应显著提升跨机构兼容性。 |
| **[14] Dynamic Cell Imaging in PET with Optimal Transport Regularization** | PET 列表模式下的细胞/微粒追踪 | - 将 **最优传输（OT）正则化** 引入时空约束，选取“运动能量最小”的动态放射分布；<br>- 采用 **凸优化**，不依赖初值。<br>- 可自动确定追踪细胞数目，实验显示 **5 mm** 级定位误差。 | 在模拟人体 PET 场景下验证，对低计数（1 cps）仍可稳健追踪。 |
| **[15] TomoGAN: Low‑Dose Synchrotron X‑Ray Tomography with Generative Adversarial Networks** | 低剂量 X‑射线断层重建去噪 | - 基于 **GAN** 的后处理，支持 **低剂量投影**（少数投影或低光子数）两种情形；<br>- 结构相似度 (SSIM) 提升 **0.18 → 0.9**（模拟）与 **0.18 → 0.41**（实验）。<br>- 计算效率高于传统 **SIRT** 重建。 | 在同步辐射实验数据上实现显著降噪。 |
| **[21] Knowledge‑based Analysis for Mortality Prediction from CT Images (KAMP‑Net)** | 低剂量胸部 CT 预测全因死亡率 | - 融合 **CNN** 自动特征（多尺度） + **临床量化指标**（结构化知识）；<br>- 采用 **协作式框架** 提升解释性与预测准确度。<br>- 与仅使用深度特征的基线相比，AUC 显著提升。 | 在肺癌筛查人群的 LDCT 数据上验证。 |
| **[22] Adversarial Augmentation for Enhancing Classification of Mammography Images** | 乳腺 X‑光图像二分类（癌症） | - 先预训练 **生成模型（GAN）** 产生逼真增强样本；<br>- 与传统增强相比，提升 **小数据集** 下的分类准确率。 | 在公开乳腺癌数据集上实验验证。 |
| **[23] Dense Depth Estimation in Monocular Endoscopy with Self‑supervised Learning Methods** | 单目内镜视频的稠密深度估计 | - 仅需 **单目视频 + SfM** 产生稀疏监督；<br>- 采用 **自监督卷积网络**，不依赖手工标注或 CT。<br>- 跨患者实验中，均值残差 < **1 mm**，显著优于自然视频自监督基线。 | 代码已开源，提供 **GitHub** 链接。 |

**共性**：医学方向集中在 **降低成像剂量 / 抑制运动伪影 / 提升诊断鲁棒性**。多数工作采用 **深度生成模型（GAN）** 或 **对抗学习** 来恢复细节；亦有 **混合知识（KAMP‑Net）** 与 **物理正则化（OT）** 的创新。  

**差异**：  
- **[6]、[15]** 侧重 **图像后处理**（GAN 去噪/校正）；  
- **[14]** 将 **最优传输** 引入 **动态 PET** 重建，首次实现“无粒子数先验”；  
- **[21]** 融合了 **临床知识** 与 **CNN**，突出**可解释性**；  
- **[22]** 关注 **数据增强** 为解决医学数据稀缺的根本手段。  

---

### 3. 高效网络结构与模型压缩

| 论文 | 任务 | 创新点 | 关键实验 |
|------|------|--------|----------|
| **[10] Spatially‑Adaptive Filter Units for Compact and Efficient Deep Neural Networks** | 用更少参数实现多任务视觉网络 | - 提出 **Displaced Aggregation Units (DAU)**：每个卷积核内部学习 **空间位移**，自行调节感受野大小；<br>- 可直接替换传统卷积层，无需手动调参。 | 在 **ImageNet、PASCAL VOC、Cityscapes、GOPRO** 上验证，参数压缩最高 **4×**，精度相当或更好。 |
| **[11] An efficient solution for semantic segmentation: ShuffleNet V2 with atrous separable convolutions** | 轻量化实时语义分割（移动端） | - 采用 **ShuffleNet V2** 结构 + **atrous separable convolution**，显著减小 FLOPs；<br>- 在 **Cityscapes** 上实现 **mIOU = 70.33 %**，满足移动设备实时需求。 | 代码、模型已公开，支持快速部署。 |
| **[25] Class‑independent sequential full image segmentation …** | 通用、类无关的全图分割（支持 “未知类别”） | - 网络输入 **全图 + 指针像素 + ROI mask**，输出指针所在区域的二值掩码；<br>- 通过 **顺序划分** 完成整图分割，兼容 “事物 (thing) 与 背景 (stuff)” 统一处理。<br>- 在 **COCO Panoptic** 上对熟悉类 **IOU = 67 %**，对未知类 **IOU = 53 %**。 | 证明了 **指针驱动** 的分割能够跨类别推广。 |

**共性**：所有工作都在 **降低计算/参数成本** 的同时，力求 **不牺牲感受野或精度**。  
**趋势**：从手工调节感受野（膨胀卷积、下采样）转向 **学习式空间自适应**（DAU），以及 **网络结构搜索 + 轻量化设计**（ShuffleNet V2），表明 **硬件受限场景**（移动端、IoT）已成为主流需求。

---

### 4. 图像/点云压缩、去噪与 3‑D 简化

| 论文 | 任务 | 方法要点 | 结果亮点 |
|------|------|----------|----------|
| **[3] An Autoencoder‑based Learned Image Compressor: Description of Challenge Proposal by NCTU** | 学习式有损图像压缩（CLIC Challenge） | - 使用 **残差块 + skip 连接** 的 **Autoencoder**；<br>- **Importance Map** 通过独立网络生成，实现 **比特率控制**；<br>- 联合最小化 **MSE + MS‑SSIM + rate estimate**。 | 在 **0.15 bpp** 限制下实现主观质量可接受的压缩。 |
| **[5] A Novel Euler's Elastica based Segmentation Approach for Noisy Images via using the Progressive Hedging Algorithm** | 对噪声图像的无监督分割 | - 将 **Euler 弹性模型** 与 **Progressive Hed
