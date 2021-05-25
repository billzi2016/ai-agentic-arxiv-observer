# 2021-05-24 · cs.CV · Part 1/1

> 论文数：33 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑24 cs.CV 每日研究动态报告**  
（共 33 篇论文）

---

## 一、热点方向概览  

| 序号 | 方向 | 代表论文（序号） | 研究动机 & 主要贡献（概括） |
|------|------|-------------------|-----------------------------|
| 1 | **多模态跨域学习 / 跨模态预训练** | 4、20、29 | ① 《Recent Advances and Trends in Multimodal Deep Learning: A Review》系统梳理图像、视频、文本、音频等多模态任务的模型、数据集与评估指标，提出细粒度分类法并指出瓶颈。<br>② 《Medical Vision Language Learner (MedViLL)》在医学影像–报告对齐上引入 **BERT‑style 多模态预训练+注意力掩码**，在诊断分类、报告检索、视觉问答等四任务上实现显著提升。<br>③ 《Learning Better Visual Dialog Agents with Pretrained Visual‑Linguistic Representation》把 **VilBERT** 迁移到 GuessWhat?! 对话游戏，分别在 Oracle、Guesser、Questioner 三角色上突破 7‑12 %的性能。 |
| 2 | **视频理解（预测、摘要、分割、动作定位）** | 3、10、24、6、19、33 | ① 《Taylor saves for later》提出 **TaylorCell**，将高维特征展开为泰勒级数并用 **TPU/MCU** 消除累积误差，实现长期视频预测。<br>② 《Unsupervised Video Summarization with a Convolutional Attentive Adversarial Network (CAAN)》构建 **生成‑对抗框架**，用全卷积+注意力预测帧重要度，未使用任何标注即可超越部分监督方法。<br>③ 《Attention‑guided Temporally Coherent Video Object Matting》设计 **时序注意力聚合** 与新损失，实现跨帧一致的 alpha‑matte；并提供大规模视频‑matte 数据。<br>④ 《FineAction》发布 **Fine‑Action**（103 K 实例、106 类）细粒度时序动作数据集，展示现有 TAL 方法在细粒度、多实例、共现情形下面临的挑战。<br>⑤ 《Real‑time Human Action Recognition Using Locally Aggregated Kinematic‑Guided Skeletonlet & Supervised Hashing‑by‑Analysis》提出 **LAKS+SHA**，在噪声与计算约束下实现 3D 骨架动作的实时识别。<br>⑥ 《SHD360》首次提供 **360°全景视频** 中显著人物检测基准，填补全景‑SHD 数据空白。 |
| 3 | **三维感知与几何建模** | 2、7、26、27、21、31 | ① 《High‑level camera‑LiDAR fusion for 3D object detection》使用 **2D检测‑投影‑点云聚类** + 传统机器学习估计 3D 包围盒，达 **87.1 %** 精度。<br>② 《Oriented RepPoints for Aerial Object Detection》通过 **自适应点（RepPoints）+方向转换函数** 捕捉任意朝向目标，辅以质量评估与空间约束，显著提升 DOTA 等航空数据集。<br>③ 《SAT: 2D Semantics Assisted Training for 3D Visual Grounding》在训练阶段引入 **2D 目标标签、特征与几何信息** 作为辅助，使 3D‑grounding 在 Nr3D 等数据集上提升 **≈10 %** 绝对准确率。<br>④ 《3D‑Aware Ellipse Prediction for Object‑Based Camera Pose Estimation》学习 **视角一致的椭圆** 来代替粗糙的检测框，从而在少量标注下显著降低位姿误差。<br>⑤ 《Reconstructing Small 3D Objects in front of a Textured Background》在 **多体 SfM** 场景下分割并合并两对象的局部重建，集成至 **COLMAP**，在全方位小目标重建上优于现有方法。<br>⑥ 《TRACE: A Differentiable Approach to Line‑level Stroke Recovery》使用 **CRNN+DTW** 端到端恢复离线手写文字的轨迹，为后续合成与识别提供可微分的时序特征。 |
| 4 | **无监督/自监督表征学习** | 9、28、30、22 | ① 《A Fourier‑based Framework for Domain Generalization》提出 **Amplitude‑Mix**（振幅混合）和 **Co‑Teacher 正则**，迫使网络聚焦 **相位信息**，在 PACS、VLCS、DomainNet 三基准上取得 SOTA。<br>② 《Unsupervised Visual Representation Learning by Online Constrained K‑Means (CoKe)》在线约束 **最小簇大小**，并提供全局最优收敛保证，仅用单视图即在 ImageNet 上竞争 **MoCo‑v2** 水平。<br>③ 《Elastic Shape Analysis of Brain Structures for Predictive Modeling of PTSD》在医学形状分析中采用 **弹性形状度量 + 主成分 + 交互回归**，在 PTSD 预测上优于体积或顶点级方法。<br>④ 《Large‑Scale Attribute‑Object Compositions》利用 **Instagram hashtag** 作为弱标签，学习 **属性‑对象组合分类器**，在 unseen 组合上的表现超过单独属性/对象晚期融合。 |
| 5 | **模型压缩、效率与硬件适配** | 15、8、25 | ① 《Towards Compact CNNs via Collaborative Compression》将 **通道剪枝 + 张量分解** 同时优化，全局压缩率通过 **优化求解** 决定，ResNet‑50 在 ImageNet 上实现 **≈53 % FLOPs** 减少且仅损失 **0.56 %** Top‑1。<br>② 《Dynamic Class Queue for Large Scale Face Recognition In the Wild》在每轮只抽 **10 %** 类并动态生成 **few‑shot 权重**，显著降低显存/计算开销，在 Megaface‑Challenge2（672 K 身份）上突破 88 % 以上的基线。<br>③ 《LuvHarris: A Practical Corner Detector for Event‑cameras》提出 **阈值序数事件面** 与 **加速 Harris** 实现 **2.6×** 速度提升，满足高分辨率 event‑camera 实时需求。 |
| 6 | **数据集构建与标注新范式** | 5、6、13、14、23、33 | ① 《Towards Book Cover Design via Layout Graphs》把 **布局图 → GCN 嵌入 → 掩码/目标生成** 形成端到端书封生成系统，配合 **SRNet** 完成字体风格迁移。<br>② 《FineAction》提供 **Fine‑Action**（103 K 实例、106 类），实现 **多实例、共现、密集标注**，并给出基线 mAP 13.17 %。<br>③ 《Human‑centric Relation Segmentation》发布 **PIC**（17 K 高分辨率图片、141 类物体、23 类关系、25 人体部位），并提出 **SMS** 框架实现 **36 FPS** 实时分割。<br>④ 《Mapping oil palm density at country scale》基于 **主动学习**（不确定性 + 多样性）在 Sentinel‑2 上生成 **10 m GSD** 油棕密度图，误差 **±7.3 trees/ha**，首次给出全印尼/马来西亚的树木数量估算。<br>⑤ 《Multi‑Level Attentive Convolutional Neural Network for Crowd Counting》利用 **多尺度池化 + 多层注意力 + 膨胀卷积** 生成更精细的密度图，在三公开数据集上刷新 SOTA。<br>⑥ 《SHD360》构建 **360° 人体显著检测** 数据库（首个），并对 11 种 SOD 方法进行基准评测，提供全景‑SHD 研究起点。 |
| 7 | **异常检测、隐私与公平** | 1、11、12、17 | ① 《Deep Visual Anomaly detection with Negative Learning (ADNL)》在生成模型中加入 **少量异常样本** 进行 **负学习**，抑制异常重建，从而在测试时更易区分异常。<br>② 《CFA‑Net: Controllable Face Anonymization Network》通过 **身份向量操控** 在生成器中实现 **可控去身份化**，保持原始图像内容且实现高质量匿名化。<br>③ 《Out‑of‑Distribution Detection in Dermatology》在 **皮肤病分类器的 latent space** 进行 **子集扫描 + 输入扰动**，实现对跨设备、未知疾病的 OOD 检测，并对不同肤色的公平性进行评估。<br>④ 《What is the State of the Art of Computer Vision‑Assisted Cytology?》系统评审近 5 年细胞学视觉文献，发现 **深度学习占比 70 %**，公开数据稀缺，且模型仍未成熟到临床部署。 |

---

## 二、代表性工作深度拆解  

### 1. 多模态深度学习  

- **《Recent Advances and Trends in Multimodal Deep Learning: A Review》**  
  - **任务**：从图像、视频、文本、音频、姿态、面部表情、生理信号等 7 种模态构建统一的多模态学习框架。  
  - **方法**：对比 **早期特征拼接、共情注意力、跨模态对齐、生成‑对抗** 四大类方法；细化为 **跨模态检索、跨模态生成、跨模态推理**。  
  - **亮点**：提出 **细粒度分类表（taxonomy）**，系统提供每类常用 **数据集（如 MS‑COCO、Kinetics‑400、MOSI）** 与 **评估指标**，并指出 **模态不平衡、标注稀缺、跨域鲁棒性** 为关键挑战。  

- **《Medical Vision Language Learner (MedViLL)》**  
  - **任务**：在医学影像（X‑ray、CT）与报告文本之间进行 **理解（诊断分类、检索、VQA）** 与 **生成（报告生成）**。  
  - **模型**：基于 **BERT**，加入 **跨模态注意力掩码（MLM‑style）**；使用 **双流视觉‑语言编码器**，分别抽取 **医学视觉特征** 与 **文本上下文**。  
  - **实验**：在 **MIMIC‑CXR、Open‑I、VQA‑RAD** 四任务上均超过同类专用模型 2‑5 % 的绝对分数，尤其在报告生成的 **BLEU、ROUGE** 上实现 **SOTA**。  

- **《Learning Better Visual Dialog Agents with Pretrained Visual‑Linguistic Representation》**  
  - **任务**：GuessWhat?! 对话游戏的 **Oracle、Guesser、Questioner** 三角色。  
  - **创新**：直接复用 **VilBERT**（预训练的视觉‑语言 Transformer），并在 **Oracle** 中加入 **双向背景/目标融合**，在 **Questioner** 中加入 **状态估计器**，显著提升长期记忆与对象定位能力。  
  - **结果**：相比原始基线提升 **Oracle +7 %、Guesser +10 %、End‑to‑End Questioner +12 %**，验证大模型迁移在对话推理中的有效性。  

### 2. 视频理解系列  

| 论文 | 关键技术 | 解决的核心难点 | 实验亮点 |
|------|----------|----------------|----------|
| 《Taylor saves for later》 | **TaylorCell**（泰勒展开 + TPU + MCU） | 长期预测误差累积、短期细节缺失 | 在 **Moving‑MNIST、TaxiBJ、Human3.6** 三数据集上取得 **SOTA**（尤其在 20‑step 以上预测误差显著下降）。 |
| 《CAAN》 | **生成‑对抗框架** + **全卷积序列网络** + **注意力重要度预测** | 缺少大规模标注的摘要数据 | 在 **SumMe**、**TVSum** 上 **F‑score** 超过 90 % 的监督基线，且对 **视频时长**、**场景切换** 有更好鲁棒性。 |
| 《Attention‑guided Temporally Coherent Video Object Matting》 | **时序注意力聚合模块** + **自监督 trimap 生成** | 视频分割随帧漂移、手工 trimap 成本高 | 在自建 **80/28** 视频‑matte 数据集上，**MSE**、**SAD** 均比最新方法下降 **≈30 %**；并提供 **代码、数据**。 |
| 《FineAction》 | **细粒度 106 类** + **密集多实例标注** | 现有 TAL 数据集粗粒度导致模型过拟合高层语义 | 基准实验显示 **mAP 13.17 %**（对比 7 % 左右），并提供对 **共现、重叠** 场景的详细分析。 |
| 《Real‑time Human Action Recognition Using LAKS+SHA》 | **局部聚合骨架片段（Skeletonlet）** + **监督哈希** | 噪声关节、实时性需求 | 在 **MSR‑Action3D** 等 3 数据集上 **准确率提升 2‑4 %**，并实现 **>100 fps** 实时率。 |
| 《SHD360》 | **360° 全景显著检测**（首个） | 360° 视频缺少标注、视角失真 | 对 11 种 **SOD** 方法进行基
