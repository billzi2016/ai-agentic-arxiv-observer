# 2022-09-30 · cs.CV · Part 1/1

> 论文数：56 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑09‑30 cs.CV 每日研究动态报告  

**数据来源**：本报告基于 arXiv 当天（2022‑09‑30）在 cs.CV 分类下的 56 篇论文的标题与摘要，全文严格遵循原文信息，未进行任何推测或捏造。  

---

## 一、热点方向概览  

| 方向 | 代表性论文（序号） | 研究动机 | 关键技术 |
|------|-------------------|----------|----------|
| **嵌入式/实时视觉系统** | 1、12、32 | 车载、移动端、无人机等受限算力平台需要 **低时延、低功耗** 的视觉算法。 | 实时 drowsiness 检测平台选型（Beelink Mini PC）<br>量子‑经典混合 CNN（交通标志）<br>基于 UAV 影像的道路坑洞自动检测 |
| **3D 感知与神经隐式表示** | 2、9、13、15、40、48、50 | 自动驾驶、机器人、AR/VR 需要 **高质量、实时、可扩展** 的三维重建与检测。 | MonoNeuralFusion（几何先验+体渲染）<br>INT（无限帧 3D 检测）<br>多种 PointPillars 骨干对比<br>TransLPC（大规模点云的 Transformer）<br>Sphere‑Guided 体渲染加速<br>GeoD（几何感知判别器）<br>D‑Align（双查询协同注意力） |
| **Vision‑Transformer 与轻量化模型** | 3、14、42、45、49、56 | 在移动端、边缘服务器上部署视觉模型，需要 **模型体积小、算力低、精度不降**。 | MobileViTv3‑改进融合块<br>Power‑of‑Two 量化 + Bit‑Shift 加速<br>SlimCLR（可裁剪的对比自监督）<br>F‑VLM（冻结 V‑L 模型直接做开放词汇检测）<br>自蒸馏+掩码自编码的 Transformer 进一步预训练 |
| **跨模态、预训练与 Prompt 学习** | 4、18、41、56 | 大模型的 **跨模态对齐** 与 **少样本迁移** 正成为提升通用视觉能力的关键。 | 通过正态流提取 2‑3 维全局色彩映射（风格蒸馏）<br>ERNIE‑ViL 2.0（多视图对比学习）<br>医学 V‑L 模型的 Prompt 设计（自动生成）<br>自蒸馏为 Vision Transformer 继续预训练 |
| **弱监督 / 半监督 / 无标签学习** | 7、8、20、31、54、55 | 真实场景中标注成本高，**利用类标签、文本、时间信息**进行特征学习是趋势。 | Multi‑Prompt Alignment（Prompt‑级对齐）<br>CRT（CNN‑Refined Transformer）<br>TVTS（基于 ASR 脚本的时空语义排序）<br>基于局部熵的关键点学习<br>Alignment‑guided Temporal Attention（帧间对齐）<br>基于 MediaPipe 的轻量姿态+SPOTER 签名手语识别 |
| **安全、对抗与公平** | 6、10、22、35、38、43、46 | AI 系统在安全敏感领域（自动驾驶、边检、人脸）**对抗鲁棒性** 与 **公平性** 日益受关注。 | 物理对抗攻击十年综述 + hiPAA 评估指标<br>Adversarially Trained Discriminator（ATD）防御 OOD 攻击<br>Obfuscating Adversarial Perturbations（视觉信息隐藏）<br>D‑MAD（差分人脸变形检测）<br>SOLA+LEM（局部异常）<br>阈值提升导致的性别/族裔不公平放大<br>Bias Mimicking（类条件抽样） |
| **高效标注 / 数据质量** | 11、24、29、30、34、36、37 | 数据标注成本、解释性与质量评估是推动实际落地的关键瓶颈。 | LiDAR+高光谱树种、体积、木材预测（SVM、KNN）<br>注释成本（数量/质量/粒度）对胸部 X‑光 CAD 的影响<br>CT 重要性估计（SmoothGrad、Integrated Gradients）<br>弱标注驱动的表情识别范式<br>双头虹膜/睫毛分割网络<br>3D Saliency‑based PCQA（点云质量）<br>面部质量评估对 PAD 的影响 |
| **生成模型与模型版权** | 16、17、48、51、55 | 生成式 AI 的 **风格控制、版权保护** 与 **审计** 成为新兴需求。 | 基于 ViT Keys 的内容保持 + 风格/文本引导的 Diffusion 翻译<br>基于 HVS 的 RGB/YUV 通道水印（生成模型）<br>GeoD（几何感知判别器）提升 3D‑aware GAN<br>卷积自编码器用于 PCB 异常检测<br>Pose‑估计替代提高手语识别效率 |
| **资源效率与可持续 AI** | 14、45、53 | 关注 **能耗、碳足迹、算力预算** 的 AI 研发方式。 | PoT 量化 + Bit‑Shift 替代 MAC（FPGA 实现）<br>对比不同预训练数据集/方法的 FLOP 与 CO₂ 费用<br>Stochastic Backprop（后向激活子集）节约 40% GPU 显存 |

> 以上热点互有交叉：如 **轻量化 + 跨模态**（MobileViTv3 与 ERNIE‑ViL 2.0）、**安全 + 自监督**（SlimCLR 与鲁棒 OOD 检测）等，显示了当前视觉社区对 **“高效、可解释、可部署”** 三大需求的共同关注。

---

## 二、代表性工作细分  

### 1. 嵌入式与实时系统  
- **[1] Embedded System Performance Analysis for Implementing a Portable Drowsiness Detection System for Drivers**  
  - 对比 **Jetson Nano** 与 **Beelink Mini PC**（Mini PC）两款单板计算平台，实际跑 **Ghoddosian 的时序眨眼检测算法**。  
  - 关键指标：通信速率、推理总时延（Jetson 94.27 ms / Mini PC 22.73 ms）。  
  - 通过 **阈值优化算法** 在 **灵敏度‑特异度** 之间取得平衡，证明 Mini PC 更适用于车载实时监测。  

- **[12] Traffic Sign Classification Using Deep and Quantum Neural Networks**  
  - 将 **混合量子‑经典卷积网络** 应用于 **德国交通标志识别**（GTSRB）。  
  - 结果显示 QNN 仍未超越纯 DCNN，但已超过 90% 的准确率，验证量子算子在计算机视觉的“可行性”。  

- **[32] Road Network Deterioration Monitoring Using Aerial Images and Computer Vision**  
  - 采用 **无人机航拍 + 自动化道路坑洞检测** 流程，实现 **快速路网状态更新**。  
  - 关注点在 **端到端的图像采集‑处理‑报告**，为市政维护提供决策依据。  

### 2. 3D 重建、检测与神经隐式表征  
| 论文 | 关键创新 | 任务/数据集 | 实验亮点 |
|------|----------|--------------|----------|
| **[2] MonoNeuralFusion** | 将 **几何先验** 注入 **神经隐式体渲染**，实现在线单目视频的高保真细粒度重建。 | 单目视频 → 3D 场景 | 与 SOTA 隐式方法在完整度与细节上均显著领先（定量/定性）。 |
| **[9] INT** | **无限帧 (Infinite‑frames) 3D 检测框架**，通过 **流式训练/预测**，在计算量保持单帧不变的前提下利用任意多帧信息。 | CenterPoint + nuScenes/Waymo | 仅 2‑4 ms 额外延迟即可提升 Waymo +7%、nuScenes +15%；在 Waymo 排行榜上刷新 SOTA。 |
| **[13] PointPillars Backbone Type Selection** | 评估 **10 种 2D CNN 骨干**（MobilenetV1、CSPDarknet 等）在 PointPillars 上的 **mAP 与 MAC** 权衡。 | KITTI / 自研点云 | MobilenetV1 速度提升 4×，mAP 仅下降 1.13%；CSPDarknet 提升 0.33% mAP，耗时 1.5×。 |
| **[15] TransLPC** | 为 **大范围点云** 设计 **可伸缩 Transformer**（序列长度扩展）并提出 **查询细化 (Query Refinement)**。 | nuScenes Lidar | 查询移动策略显著提升检测精度，兼容多任务（检测+跟踪）。 |
| **[40] Sphere‑Guided Training of Neural Implicit Surfaces** | 引入 **粗球面** 作为 **空域剔除**，在体渲染阶段只对潜在表面区域做采样。 | BlendAR、DTU 等 | 各主流隐式表面模型均得到统一提升，细节恢复更好。 |
| **[48] Improving 3D‑aware Image Synthesis with A Geometry‑aware Discriminator** | 在 **NeRF‑GAN** 框架中加入 **几何感知判别器**，让判别器主动输出几何约束，引导生成器学习更真实的 3D 形状。 | 多种生成器（GRAF、π‑GAN）+FFHQ | 与同类方法相比，3D 结构误差显著降低，保持图像质量。 |
| **[50] D‑Align** | **双查询协同注意力**（目标查询 T‑QS 与支撑查询 S‑QS）实现 **跨帧特征对齐**，并用 **门控注意力** 融合。 | nuScenes | 相比单帧基线，大幅提升 BEV 检测 mAP，尤其在远程小目标上表现突出。 |

### 3. Vision‑Transformer 与轻量化  
| 论文 | 亮点 | 实验 |
|------|------|------|
| **[3] MobileViTv3** | 改进 **Fusion Block**（更简洁、可尺度扩展）并在 **MobileViTv2** 基础上加入该块，得到 **MobileViTv3‑0.5/0.75/1.0**。| ImageNet‑1K、ADE20K、COCO、PascalVOC‑2012 上均超 MobileViTv1/2（Top‑1 提升 1‑2%）。 |
| **[14] Energy Efficient Hardware Acceleration of Neural Networks with Power‑of‑Two Quantisation** | **PoT 4‑bit 量化** + **Bit‑Shift‑ACC** 在 **Zynq UltraScale+ MPSoC** 上实现 **≥1.4× 能耗降低**；并配合 **针对 PoT 的剪枝** 进一步削减零权计算。 | 与均匀量化比较，功耗与延迟均显著下降。 |
| **[42] Slimmable Networks for Contrastive Self‑supervised Learning** | **SlimCLR**：同一次训练得到 **全网络 + 多子网络**，通过 **慢启动、在线蒸馏、大小感知 loss 加权** 缓解子网络梯度失衡。 | 在 SimCLR、MoCo 基准上，使用 50% 参数仍保持 SOTA 表现。 |
| **[45] Where Should I Spend My FLOPS? Efficiency Evaluations of Visual Pre‑training Methods** | 对 **5 大数据集** 与 **6 种预训练方式**（CLIP、DINO、SimCLR、BYOL、MAE、Supervised）进行 **FLOP 与 CO₂** 统一计量，发现 **自监督并非天然高效**，数据质量在预算受限时更关键。 |
| **[49] F‑VLM** | 只 **冻结** 大规模 Vision‑Language Model（如 CLIP）并微调检测
