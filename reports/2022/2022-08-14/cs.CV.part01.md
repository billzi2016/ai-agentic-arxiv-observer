# 2022-08-14 · cs.CV · Part 1/1

> 论文数：23 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑08‑14 cs.CV 每日研究动态报告  

## 一、当日热点方向概览  

| 热点方向 | 涉及论文（篇号） | 关键技术/概念 |
|----------|----------------------|----------------|
| **多模态融合与跨域视觉任务** | 2、4、5、14、18、19 | RGB‑Thermal 融合、跨模态显著性、HDR‑Plenoxels、全局先验调制、深度‑视觉跟踪基准 |
| **视频内容恢复、编辑与摘要** | 3、4、7 | Flow‑guided Transformer、半监督视频修复、任务相关/跨模态显著性摘要 |
| **神经辐射场（NeRF）加速与高动态范围** | 5、12 | HDR‑Plenoxels、稀疏射线采样、四叉树自适应 |
| **医学影像智能诊断** | 1、10、21 | CT 骨裂分类、低分辨率远程光电容积描记（rPPG）、糖尿病视网膜病变分级 |
| **轻量化与高效模型搜索** | 6、11、17、22 | 轻量检测、Surrogate‑assisted 多目标 NAS、Shearlet‑复数网络、Gradient Mask（侧抑制） |
| **点云/3D 重建与几何处理** | 9、16 | 对比学习联合法向估计+点云过滤、基于草图的视角依赖深度采样 |
| **开放集识别与多标签检索** | 8、15 | 多属性开放集、Hybrid Proxy‑Pair Loss |
| **数据集与基准建设** | 13、19、23 | Bangla 手语数据集、AVisT 低能见度追踪基准、Few‑Shot 场景区域分类基准 |
| **可解释性与生物启发机制** | 20、22 | 卷积层 SVD 分解、侧抑制梯度掩码 |

> **科普小结**：上述方向反映了当前计算机视觉社区的两个核心驱动力——**“多模态感知”**（让机器同时理解光学、热成像、语音、深度等多源信息）和**“高效学习”**（在保证精度的前提下降低算力、标注成本以及模型体积），这两条线索在医疗、自动驾驶、机器人、AR/VR 等实际场景中均极具价值。

---

## 二、代表性工作详解  

### 2.1 多模态融合与跨域视觉任务  

#### 共同点  
- **目标**：利用互补信息提升单一模态（RGB、LDR、低分辨率等）难以解决的视觉困难。  
- **技术手段**：在 **Encoder‑Decoder** 框架中植入 **跨模态注意力**（Attention）或 **全局先验**（Global Prior），并通过 **多尺度聚合** 捕获细粒度与全局结构。  
- **实验**：均在公开的 **RGB‑T、HDR、Underwater** 数据集上实现 **SOTA**（State‑of‑the‑Art）表现。

| 论文 | 任务与场景 | 创新模块 | 数据集 | 主要指标 |
|------|------------|----------|--------|-----------|
| **[2] MAFNet** | RGB‑Thermal 人群计数（低照明、相似背景） | Multi‑Attention Fusion (MAF) 模块（两路注意力跨模态全局融合）<br>Multi‑modal Multi‑scale Aggregation (MMA) 回归头 | **RGBT‑Crowd**、**DroneCount**（假设） | 计数误差 MAE/ME 大幅下降，刷新 SOTA |
| **[4] TL;DW?** | 指导性视频摘要（教学步骤） | 任务相关性假设、跨模态显著性假设生成伪标签；**Context‑aware Temporal Video Encoder** + **Segment Scoring Transformer** | **WikiHow Summaries**（新建测试集） | 精确率、召回率均显著高于通用视频摘要基线 |
| **[5] HDR‑Plenoxels** | 从多相机 LDR 图像重建 **HDR** 体素辐射场 | **Tone‑Mapping Module**（建模相机 ISP）<br>端到端体素渲染 | 自建 **Multi‑View Varying‑Camera** 数据集 | 生成 HDR 新视图的细节保留度、颜色保真度（PSNR/SSIM）均优于传统 NeRF |
| **[14] URanker** | 水下图像质量排序（评价不同 UIE 算法） | **Histogram Prior**（颜色直方图 token）<br>**Dynamic Cross‑Scale Correspondence**（局部退化建模）<br>基于 **Conv‑Attentional Transformer** | **URankerSet**（多算法增强结果 + 人工排名） | **Margin Ranking Loss** 训练后，排序准确率 > 90%；同时提升 UIE 网络的恢复质量 |
| **[18] GPGMNet** | 同时完成 **超分辨率 + 逆色调映射**（SR‑ITM） | **Global Priors Extraction Module (GPEM)** 生成颜色一致性先验 & 结构相似先验<br>**Global‑priors Guided Spatial‑wise Modulation Blocks (GSMBs)** | 常用 HDR‑SDR 视频基准（如 **HDR‑TV**） | PSNR 提升 0.64 dB，参数量降低 69%，推理速度提升 3.1× |

#### 亮点对比  
- **MAFNet** 与 **GPGMNet** 均在 **Encoder** 端引入跨模态注意力，但 **MAF** 侧重 **长程上下文**，而 **GPGMNet** 通过**全局先验**直接调制特征，后者在参数与推理速度上更具优势。  
- **HDR‑Plenoxels** 在重建 **HDR** 方面突破了仅依赖 LDR 的限制，通过 **tone‑mapping** 解析相机内部映射，能够在**任意相机设置**下生成一致的 HDR 视图。  
- **URanker** 将 **排序学习** 与 **质量评估** 结合，首次使用 **histogram token** 进行全局颜色退化感知，进一步证明了 **Transformer** 在非分类任务中的潜力。  

---

### 2.2 视频内容恢复、编辑与摘要  

| 论文 | 任务 | 关键技术 | 数据集 / 实验 | 成果 |
|------|------|----------|---------------|------|
| **[3] Flow‑Guided Transformer (FGT)** | 视频修复（inpainting） | ① **Flow Completion Network**：在局部时间窗口内补全光流<br>② **Flow‑guided Transformer**：用完成的光流引导 **Spatial MHSA**（双视角窗口注意力）<br>③ **Flow‑reweight Module** 控制流对注意力的贡献 | **DAVIS**, **YouTube‑VOS** 等 | PSNR/SSIM 超越已有方法，视觉上更连贯 |
| **[7] Semi‑Supervised Video Inpainting** | 半监督视频修复（仅标记一帧） | 完成网络 + **Mask Prediction Network** 交叉约束<br>**Cycle Consistency Loss** 使两网络相互监督<br>构建 **Semi‑Supervised Video Inpainting Dataset**（模拟真实腐蚀） | 同上 | 在半监督设置下 仍可达到与全监督相近的定量指标 |
| **[4] TL;DW?**（同上） | 教学视频摘要 | 通过 **任务相关** 与 **跨模态显著性** 自动生成伪标签，使用 **Segment Scoring Transformer** 进行摘要 | **WikiHow Summaries**（新建） | 与最新视频摘要模型对比，摘要匹配度提升 10% 以上 |

#### 共同挑战与创新点  
- **光流利用**：FGT 把光流视作 **“运动显著性”**，直接在 **Transformer** 的注意力权重上进行调制，显著提升了跨帧一致性。  
- **标注成本**：半监督方案（[7]）通过 **循环一致性** 把单帧标注扩散至整段视频，解决了视频修复中标注费用高的问题。  
- **跨模态摘要**：[4] 则把 **语言（语音转文本）** 视为跨模态显著性信号，利用多个视频中相同步骤的共现来生成弱监督标签，创新性地降低了手工标注需求。

---

### 2.3 神经辐射场（NeRF）加速与高动态范围  

| 论文 | 目标 | 主要手段 | 关键实验 |
|------|------|----------|----------|
| **[5] HDR‑Plenoxels** | 从仅 LDR 多视图恢复 HDR 体积 | 体素‑based 渲染 + **Tone‑Mapping**（模拟相机 ISP） | 在自建多相机数据集上，HDR 细节保留度高于传统 NeRF |
| **[12] Fast Learning Radiance Fields** | 缩短 NeRF 训练时间 | **稀疏射线采样**：只在颜色变化大的像素上采样<br>**Quad‑Tree 自适应**：复杂区域细分，更多采样 | 与 **Instant‑NGP**, **Mip‑NeRF** 等对比，训练时间缩短 3‑5×，PSNR 差距 < 0.1 dB |

#### 共同趋势  
- 两篇工作都 **降低冗余采样**，但 **[5]** 更关注 **颜色动态范围的恢复**（引入 ISP 模块），而 **[12]** 的贡献在于 **通用加速策略**（适用于几乎所有基于体积渲染的 NeRF 变体），展示了 **“少采样 + 自适应细分”** 的普适性。

---

### 2.4 医学影像智能诊断  

| 论文 | 任务 | 方法概览 | 数据集 | 关键指标 |
|------|------|----------|--------|----------|
| **[1] Predicting skull fractures via CNN** | CT 骨裂三分类 | **ResNet‑50** 作为特征提取 + **Gradient Boosted Decision Tree (GBDT)** 分类 | 脑部 CT 数据集（自建） | F1 = 96%，Hamming = 95%，Balanced Acc = 94%，ROC‑AUC = 96% |
| **[10] Remote Photoplethysmography (rPPG)** | 低分辨率面部视频心率估计 | **Efficient ConvNets**（轻量卷积）+ **模型剪枝**（实时） | **MAHNOB** 数据集 | 与传统 rPPG 方法误差下降 ~20%，帧率可达 30 fps+ |
| **[21] MTCSNN** | 糖尿病视网膜病变（DR）严重度预测（含序数信息） | **Multi‑task Clinical Siamese NN**：加入回归任务，利用标签序数 | **RetinaMNIST** | AUC、Accuracy 超过 ResNet‑18/34/50 基准 2‑3% |

#### 亮点  
- **[1]** 将 **深度特征提取** 与 **传统机器学习分类器（GBDT）** 结合，凸显“混合模型”在医学细粒度分类中的潜力。  
- **[10]** 通过 **模型剪枝** 保持精度的同时实现 **端到端实时**，对移动端健康监测非常友好。  
- **[21]** 通过 **Siamese** 结构捕获患者间相对关系，并利用 **序数回归** 进一步提升细粒度分级的鲁棒性。

---

### 2.5 轻量化与高效模型搜索  

| 论文 | 场景 | 方法亮点 | 实验/数据 |
|------|------|----------|-----------|
| **[6] Light Weight Character and Shape Recognition** | 无人机救援中的标记辨识 | 传统 CV + **无监督聚类** 生成候选框 → 轻量分类器（参数极少） | 自采集 UAV 图像 | 误报率显著低于纯 CNN，适配资源受限平台 |
| **[11] Surrogate‑assisted Multi‑objective NAS** | 实时语义分割（自动驾驶） | **代理模型 + 层次预筛选** 将 NAS 转化为 **多目标优化**（准确率 vs 推理速度） | **Cityscapes**, **CamVid**, **BDD100K** + **Huawei Atlas 200 DK** 实际部署 | 发现架构在 mIoU 与 FPS 上同时超越手工与其他 NAS 方案 |
| **[17] CoShNet** | 图像分类（Fashion‑MNIST） | 用 **Shearlet（复数）** 替代卷积；固定变换 + 少量可训练层 | Fashion‑MNIST | 参数 49.9k（ResNet‑18 为 11.18 M），FLOPs 降 52×，20 epoch 即收敛 |
| **[22] Gradient Mask** | 通用 CNN（分类/对抗防御） | 引入 **侧抑制（Lateral Inhibition）** 机制，在梯度传播阶段滤除噪声梯度 | CIFAR‑10/100, ImageNet | 精度提升 0.5‑1.2%，对抗鲁棒性提升显著，梯度质量指标得到改善 |

#### 共同趋势  
- **结构轻量化**：从 **Shearlet 固定变换**、**传统视觉+无监督** 到 **NAS 代理模型**，均在 **降低 FLOPs** 与 **参数规模** 的同时，保持或提升精度。  
- **生物启发**：**Gradient Mask** 把大脑的 **侧抑制** 机制搬到梯度层面，提供一种新颖的正则化思路，可能成为未来 **防噪声/防过拟合** 的方向。

---

### 2.6 点云与 3D 重建  

| 论文 | 任务 | 方法 | 数据集 | 结果 |
|------|------|------
