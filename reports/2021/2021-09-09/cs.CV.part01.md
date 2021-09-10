# 2021-09-09 · cs.CV · Part 1/1

> 论文数：34 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑09‑09 cs.CV 研究动态报告**  
（共 34 篇论文）

---

## 一、热点方向概览  

| 方向 | 关键问题 | 代表性论文（编号） | 主流技术路线 |
|------|----------|-------------------|--------------|
| **深度度量学习 / 对比学习** | 如何在保持训练类内相似的同时提升对未见类别的泛化能力 | 1、2、6、13、14、23 | ① 递进式划分子空间（Divide‑and‑Conquer） ② 监督对比学习 + 投影头 ③ 软标签自蒸馏（SSD） ④ 关注注意力/patch 设计的对抗攻击 ⑤ 利用 BatchNorm 统计细粒度对齐 ⑥ 结合显式重构的Preservational Learning |
| **多模态与跨域学习** | 跨模态特征融合、噪声/缺失模态、跨域迁移的鲁棒性 | 2、7、16、17、18、27、30、31、33 | ① 多尺度/多视角特征抽取（CAMoE、Cross‑Scale） ② 自监督‑对比预训练（SCALE） ③ 噪声容忍的高斯混合聚类（NTDA） ④ 双向 Softmax 对齐（DSL） ⑤ 端到端 Transformer 跨模态（TxT） ⑥ 视觉注意力场（NEAT） ⑦ 局部域引导的 i2i 翻译 |
| **三维感知与点云/表面重建** | 对稀疏、噪声点云的高精度配准与重建 | 12、19、20、25、26 | ① 基于图网络的原语提议+全局图推理（Primitive Graph Nets） ② 6D Hough 投票 + 全卷积细化（Deep Hough Voting） ③ 事件相机的闭式速度求解（Continuous Event‑Line） ④ MLP‑IMLS 双向自监督学习 ⑤ “分而治之” 的多视角 3D 对齐图 |
| **视觉安全与异常检测** | 人体交互、演示攻击、伪造检测等场景的鲁棒检测 | 4、8、9、22、24 | ① 基于共现先验的 HOI 检测（ACP++） ② 任务导向的自监督（De‑Folding/De‑Mixing） ③ 融合 SNN 的运动检测（HSMD） ④ 仅凭权重的偏差检测（IFBiD） ⑤ 进化圆形域覆盖的 CMFD（ECDC） |
| **轻量模型与高效推理** | 资源受限设备上的特征点描述、文本识别、全连接替代 | 10、11、29、33 | ① Tiny‑CNN + 专属文档数据集 ② 并行‑迭代‑模仿的文本识别网络（PIMNet） ③ 层级卷积‑MLP（ConvMLP） ④ 用矩阵分解取代自注意力（Hamburgers） |
| **新型网络结构与训练范式** | Transformer、U‑Net、可逆网络等结构创新 | 21、15、27、30、31、33 | ① UCTransNet：通道‑层级 Transformer 跳连 ② IICNet：基于 INN 的可逆图像转换 ③ TxT：端到端 Transformer 视觉‑语言 ④ NEAT：基于注意力场的 BEV 表示 ⑤ 局部域驱动的 Patch‑GAN ⑥ 低秩矩阵分解模块化替代自注意力 |

---

## 二、代表性工作深度解析  

### 1. 深度度量学习：**Divide‑and‑Conquer**（Paper 1）  
- **核心贡献**：提出层次化划分嵌入空间 + 数据子集的两阶段学习框架（split‑then‑conquer），在每个子空间只需捕捉局部关系，从而降低数据方差。  
- **实现方式**：在任意现有 DML 方法外层包装，递进式将训练样本分层聚类，每个子集学习独立子嵌入；最终通过拼接/加权得到全局嵌入。  
- **实验**：在 CUB‑200‑2011、CARS196、Stanford Online Products、In‑Shop Clothes、PKU VehicleID 上分别对检索、聚类、Re‑ID 任务实现显著提升（相对超 5%~12%）。  

### 2. 监督对比学习用于驾驶异常检测（Paper 2）  
- **问题**：驾驶异常行为多样且在训练/测试分布可能不一致。  
- **创新**：在传统对比损失上加入负样本相似度调节；保留投影头（Projection Head）至测试阶段以强化视频特征的判别性。  
- **数据**：31 位司机 783 分钟多模态视频（深度+红外 前视/顶视）。  
- **结果**：6/9 种模态组合的 ROC‑AUC 提升 4.23%–8.91%；深度+红外融合实现 AUC‑ROC = 0.9738、AUC‑PR = 0.9772。  

### 3. 长尾视觉识别的 **Self‑Supervised to Distillation (SSD)**（Paper 6）  
- **思路**：利用软标签捕获类间关联，实现从“头类”到“尾类”的知识迁移。  
- **两阶段**：① 自蒸馏框架自动生成软标签；② 通过自监督约束（如旋转、裁剪）生成蒸馏标签，融合标签和数据域信息。  
- **性能**：在 ImageNet‑LT、CIFAR‑100‑LT、iNaturalist‑2018 上超过 LWS 基线 2.7%–4.5%，刷新 SOTA。  

### 4. 对抗攻击在 Vision Transformers（Paper 13）  
- **洞察**：ViT 的自注意力与 patch 结构需要专门的攻击策略。  
- **双重攻击**：① **Pay No Attention (PNA)**：在反向传播时屏蔽 attention 梯度；② **PatchOut**：每次迭代随机采样子集 patch 进行梯度优化。  
- **效果**：在 ViT‑B/16、DeiT、CNN 及稳健 CNN 上均显著提升跨模型转移成功率，且易与现有 Transfer‑Based 方法叠加。  

### 5. 后训练量化的 **Fine‑grained Data Distribution Alignment (FDDA)**（Paper 14）  
- **挑战**：量化仅依赖少量校准数据，导致类间分布失真。  
- **方法**：利用 BatchNorm 统计的 **类内离散** 与 **类间分离** 两大属性：  
  - **BNS‑centralized loss** 将合成数据推向每类的 BN 均值中心；  
  - **BNS‑distorted loss** 在中心上加入高斯噪声模拟类内散布。  
- **结果**：在 ImageNet 上，当首尾层均量化到 4‑bit 时仍保持接近 FP32 精度，显著优于传统校准。  

---

## 三、创新方法细节  

| 编号 | 方法名称 | 核心技术 | 适用任务 | 关键实验 |
|------|----------|----------|----------|----------|
| 3 | **MTNR**（Multi‑Tensor Network Representation） | 将 CP、TT、TR 等多种 Tensor Network 拓扑线性组合，并通过 **Adaptive Topology Learning (ATL)** 自动搜索子网络 | 高阶张量补全 | 在 synthetic、real‑world 数据集上超越 SOTA（如 TensorRing, TT‑SVD） |
| 4 | **ACP++** | 动作共现矩阵（Action Co‑occurrence Priors）+ 先验学习 | HOI 检测 | 在 HICO‑Det、V‑COCO 上提升 mAP 约 2% |
| 5 | **SSA‑EL**（Singular Spectrum Analysis for EL images） | 将 EL 图拆分为全局强度、单元、非周期三分量；基于参数化模型实现亚像素级连线检测与特征长度估计 | 薄膜光伏缺陷诊断 | 对比传统阈值法，定位误差降低至 0.2 pixel |
| 7 | **Cross‑Scale Geo‑Localization** | 构建跨尺度、多模态数据集；无监督学习跨尺度视觉表征；实现实时 2D‑3D 定位 | 水下 & 航拍图像定位 | 在 **cross‑scale** 数据集上 R‑Recall 提升 12% 且推理时间 < 30 ms |
| 8 | **DF‑DM**（De‑Folding & De‑Mixing） | 全局‑局部双视角，局部通过生成式最小化实现 region‑specific 表征，全球通过插值一致性实现 instance‑specific 表征 | 人脸 & 指纹 PAD | 在 OULU‑NPU、MSU‑MFSD 上 EER 降至 18.6%（比基线低 9.5%） |
| 9 | **HSMD** | 将 GSOC 动态背景减除与 3‑层自定义 **Spiking Neural Network** 融合，实现类 OMS‑GC 脉冲输出 | 实时目标运动检测 | 在 CDnet2012/2014 所有 8 项指标上整体排名第一 |
| 10 | **Tiny‑CNN + 文档点对数据集** | 轻量卷积网络 + 专属文档‑Patch 数据集（基于模板匹配生成） | 文档特征点描述 & 匹配 | 在 HPatches、MIDV‑500/2019 上 F1‑Score 提升 5%+，参数仅 0.9 M |
| 11 | **PIMNet** | 并行注意力 + 迭代生成 + **Mimicking Learning**（平行自回归解码器模仿） | 场景文本识别 | 在 ICDAR‑2015、MJSynth 上保持 SOTA 精度，推理速度提升 3× |
| 12 | **Primitive Graph Nets** | 两阶段：① 3D 原语序列提案（Feature Attention） ② 原语图全局推理 | 单幅图像 3D 重建 | 在 Pix3D、ModelNet、NYU‑Depth‑V2 上 mAP 超 5% |
| 13 | **PNA‑PatchOut**（对 ViT 的对抗） | 跳过 attention 梯度 + 随机 Patch 子集 | 对抗样本生成 | 在 ViT‑Base → ResNet‑50 转移率提升约 30% |
| 15 | **IICNet** | 完全可逆网络（Invertible NN）+ 关系模块 + 通道压缩层 | 图像 ↔ 嵌入（视频、光谱）可逆转换 | 在多任务 RIC 基准（Video‑2‑Image、Audio‑2‑Image）上均超 3% |
| 16 | **SCALE**（Self‑harmonized Contrastive LEarning） | 大规模 5‑模态电商数据 **M5Product** + 自适应特征融合 + 多模态 Masked 任务 | 多模态预训练 | 在 商品检索、属性预测、跨模态检索四任务上均刷新 SOTA |
| 17 | **NTDA**（Noise‑Tolerant Domain Adaptation） | 基于 **Gaussian Mixture Model** 对噪声源样本进行定位；利用 **Cluster‑level Adversarial Alignment** 对目标数据对齐 | WSDA（含噪源） | 在 COVID‑19 医学影像及电商数据上 F1 提升 6%‑9% |
| 18 | **CAMoE + DSL** | 多专家 MoE 生成多视角视频特征 + **Dual Softmax Loss** 双向相似度校正 | 视频‑文本检索 | 在 MSR‑VTT、MSVD、LSMDC 上 R@1 提升约 4.6% |
| 19 | **Deep Hough Voting** | 6D Hough 空间稀疏张量投票 + 全卷积细化 | 点云配准 | 在 3DMatch、3DLoMatch、ICL‑NUIM 上均领先 1%‑3% |
| 20 | **Continuous Event‑Line** | 基于 **trifocal tensor** 与常速假设推导闭式线约束，求解 **Up‑to‑scale 线性相机速度** | 事件相机运动初始化 | 在真实 3‑DoF 场景误差 < 3% |
| 21 | **UCTransNet** | CTrans 模块：多尺度 **Channel‑Cross‑Fusion Transformer (CCT)** + **Channel‑wise Cross‑Attention (CCA)** 替代 U‑Net 跳连 | 医学图像分割 | 在 Synapse、BraTS 等数据集上 DSC 提升 2%‑4% |
| 22 | **IFBiD** | 仅通过权重统计（卷积核分布、BN 参数）检测模型偏差 | 偏差检测（性别、种族） | 在 Colored‑MNIST 达 99% 准确率；在人脸模型上 90% 准确率 |
| 23 | **PCRL**（Preservational Contrastive Representation Learning） | 结合 **Preservational Learning**（多上下文重构）与 **Contrastive Loss** | 医学图像自监督 | 在 5 项分类/分割任务上超越 SimCLR、MoCo、监督基线 2%‑5% |
| 24 | **ECDC**（Evolving Circular Domains Coverage） | 结合 SURF‑log‑polar、SIFT 与 g2NN、RANSAC；利用动态圆域块特征细化 CMFD 区域 | 图像篡改检测 | 在 COP‑FMI、CASIA‑V2 等数据集上 F1 超 90% |
| 25 | **Neural‑IMLS** | 交叉约束的 **MLP** 与 **Implicit Moving Least‑Squares** 双向
