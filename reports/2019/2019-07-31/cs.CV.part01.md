# 2019-07-31 · cs.CV · Part 1/1

> 论文数：30 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2019‑07‑31 cs.CV 当日研究动态报告  
**文献总数：30 篇**  
（以下所有信息均严格依据原始摘要，无任何推断或杜撰）

---

## 一、热点方向概览  

| 方向 | 代表性论文 (编号) | 研究目标 / 应用场景 | 关键技术亮点 |
|------|------------------|--------------------|--------------|
| **视觉定位与三维重建** | 1、10、13、20 | 机器人/AR/VR 中的实时定位、深度估计、视频拼接 | **EMPNet** 的嵌入式记忆点、**Learned Collaborative Stereo Refinement** 的变分网络、基于 **Semi‑Global Matching** 的光场深度、**Pushbroom Stitching Network** 的稠密流场学习 |
| **目标检测、跟踪与姿态** | 5、24、29 | 多目标跟踪、虹膜/眼周检测、室内装修配色 | **GMPHD + Occlusion Group Management** 的层次关联、**Faster R‑CNN+FPN** 与 **YOLOv2** 的粗标注联合检测、YOLO 迁移学习 + 颜色和纹理预测的全流程系统 |
| **人像/人物识别与跨域适应** | 2、11 | 跨域无人监督行人再识别、卡通人脸识别 | **PAST** 框架的保守/提升两阶段自训练、排名三元组损失、**iCartoonFace** 大规模标注与多任务域适应 |
| **持续学习与灾难性遗忘** | 3、4、9、12、23 | 任务增量学习、Capsule 路由改进、语义分割、归一化层的条件计算 | **Neuron‑level Plasticity Control (NPC)** 基于神经元重要性调学习率、对 **Capsule Networks** 路由算法的系统性评估、**Incremental Semantic Segmentation** 的知识蒸馏、**EMA Attention** 将注意力模块转化为 EM 估计、条件 **Group/Batch Normalization** 对比实验 |
| **生成模型与数据增强** | 17、19、26、27、28 | 合成数据、服装生成、少样本去噪、3D 虚拟服装、3D 形状描述 | **GAN** 生成的合成图像用于分类、**CAPE** (Mesh‑VAE‑GAN) 条件生成衣物、**Few‑Shot Meta‑Denoising** 的元学习训练、从双视图生成 **3D 虚拟服装**、基于多视图部件的 **ShapeCaptioner** |
| **视频理解与时空建模** | 8、14、15、21、22 | 未裁剪视频帧采样、跨模态检索、物理动力学预测、轨迹预测、零样本图像字幕 | **MARL** 框架的并行 MDP 与 RNN‑Context 观察网络、**Collaborative Experts** 融合视觉、ASR、OCR 特征、对弹跳物体长时序预测的细致评估、**DROGON** 的意图‑条件行为推理、全零样本 **Image Captioning** |
| **新型损失、归一化与可解释性** | 6、12、23、30 | 分类对抗、低秩注意力、条件归一化、黑盒解释 | **Competing Ratio Loss (CRL)** 引入正确/错误类概率比、**EMA** 低秩注意力模块、条件 **Group Normalization** 与 **Batch Normalization** 的泛化比较、**EBAnO** 基于超列与聚类的局部解释引擎 |

> **总体趋势**：  
> 1. **自监督 / 元学习** 正在渗透几乎所有细分任务（跨域 ReID、少样本去噪、视频帧采样）。  
> 2. **多模态融合** 与 **端到端可微分模块**（如记忆点、协同专家、意图推理）被用于提升模型对复杂环境的适应性。  
> 3. **可解释性** 与 **鲁棒性**（如 EM‑Attention、EBAnO、OCM、Capsule 路由评估）仍是热点，提示社区对模型安全和可解释需求的提升。  

---

## 二、方向深度解析  

### 1. 视觉定位、三维重建与深度估计  
- **EMPNet (1)**：提出一种 **嵌入式记忆点 (Embedded Memory Points)** 模块，记忆点是通过 **CNN** 提取的刚性对齐的点嵌入；通过稠密对应矩阵把新观测映射到记忆中的点集合，实现 **端到端可训练** 的 SLAM 框架。实验在 **VIZDoom**（合成）和 **Active Vision Dataset**（真实）上显著提升定位精度和鲁棒性。  
- **Learned Collaborative Stereo Refinement (10)**：将 **变分网络** 从 **Proximal Gradient** 迭代展开，构造 **joint disparity‑color‑confidence** 能量；网络学习协同正则化器，兼顾颜色、置信度与视差的统计关联，且每一步可视化，提供解释性。 在 **Middlebury 2014** 与 **KITTI 2015** 基准上表现优异。  
- **Rapid Light Field Depth Estimation (13)**：将传统 **Semi‑Global Matching** 直接移植到光场图像的 **bounded light field space**，通过像素对应度量实现轻量化、快速深度估计，适用于多种光场配置。  
- **Video Stitching for Linear Camera Arrays (20)**：提出 **pushbroom interpolation layer** 与 **pushbroom stitching network**，学习稠密流场实现宽基线拼接、时间稳定且对强视差鲁棒。用户研究显示相较现有方法有显著优势，适用于 VR、车载、监控等场景。  

**共同点**：均围绕 **端到端学习** 与 **稀疏/稠密对应**（点嵌入、视差、流场）展开，以提升 **实时性** 与 **跨域泛化**。  
**差异**：EMPNet 重点在 **记忆体** 与 **空间映射**，适用于机器人定位；10 关注 **双目视差细化**，强调 ** Variational 解释性**；13 与 20 则分别聚焦 **光场深度** 与 **视频拼接** 的**算法简化** 与 **实时执行**。

---

### 2. 目标检测、跟踪与细粒度视觉  
- **在线多目标跟踪框架 (5)**：基于 **GMPHD** 滤波器，引入 **层次数据关联**（检测‑轨迹、轨迹‑轨迹）与 **Occlusion Group Management**。后者包括 **track merging**（利用 **SIOA** 替代 IoU）和 **OGEM**（基于能量函数的最优假设）。在 **MOT15/17** 上实现 **最佳在线实时 MOT 精度**。  
- **Simultaneous Iris & Periocular Detection (24)**：使用 **YOLOv2** 与 **Faster R‑CNN+FPN** 两种检测器，训练时仅使用 **粗标注**（手工成本低），在 11 大公开数据库（122k VIS、38k NIR）上验证，Faster R‑CNN 取得 **IoU 91.86%**，并证明**同步检测**不损失精度且计算成本仅相当于单任务。  
- **Interior Object Detection & Color Harmonization (29)**：先用 **YOLO**（COCO 预训练后微调）检测室内家具，再抽取颜色特征，结合房间属性（类型、面积、偏好色调）训练 **深度神经网络** 预测墙面颜色/纹理，并使用图像分割可视化。系统把 **室内设计顾问** 的经验数字化，适用于智能家居与装修平台。  

**共性**：都把 **检测→属性提取→后续任务** 形成闭环，且积极尝试 **低标注成本**（粗标注、迁移学习）与 **实时性**（GMPHD、YOLO）。  
**差异**：5 侧重 **跨帧关联与遮挡管理**，5 中的 **SIOA** 为新提出的遮挡度量；24 聚焦 **双目标（虹膜+眼周）** 同时检测的精度与成本平衡；29 将检测结果进一步用于 **视觉美学**（配色），实现跨领域的 **视觉‑感知‑设计** 链路。

---

### 3. 人像/人物识别与跨域适应  
- **Self‑training with Progressive Augmentation (PAST) (2)**：两阶段自训练框架——**保守阶段** 使用 **Triplet‑based loss**（引入 **ranking‑based triplet loss**）捕获局部结构；**提升阶段** 在网络尾部加入 **可变分类层** 引入全局分布信息。两阶段交替进行，实现 **跨域无监督 Re‑ID** 的 SOTA。  
- **Cartoon Face Recognition Benchmark (11)**：构建 **iCartoonFace**（389,678 张、5,013 角色），提供人脸检测与识别双任务标注，标注包含姿态、遮挡等属性。提出 **多任务域适应** 方法，将 **人类** 与 **卡通** 两域知识联合，用三条判别正则化提升识别性能。  

**共性**：均在 **标签稀缺** 环境下提升特征鲁棒性，强调 **跨域/跨模态知识迁移**。  
**差异**：PAST 通过 **自训练 + 动态分类层** 实现 **目标领域的逐步强化**，侧重 **行人再识别** 的跨摄像头、跨场景；iCartoonFace 则构建了一个 **全新大规模卡通人脸数据集**，并提出 **域适应正则化**，拓展了 **卡通媒体** 的研究空间。

---

### 4. 持续学习与灾难性遗忘  
- **Neuron‑level Plasticity Control (NPC) (3)**：对每个神经元计算 **重要性**，对重要神经元使用更低学习率，实现 **神经元层面** 的知识固化。实验在 **iMNIST**、**iCIFAR100** 上显著优于传统 **权重层面** 正则化（如 EWC、SI）。  
- **Capsule Networks Need an Improved Routing Algorithm (4)**：系统评估 **5 种路由算法**，发现多数路由在实际分类上表现不佳，且会导致 **极端极化**（权重趋向 0/1）。指出要释放 **Capsule** 潜力必须 **改进路由机制**。  
- **Incremental Learning for Semantic Segmentation (9)**：首次正式提出 **像素级增量学习** 场景，利用 **知识蒸馏** 在 **logits 与中间特征** 两层保留旧类信息；不存储旧图像，只保留 **上一次模型**，在 **Pascal VOC 2012** 上验证有效。  
- **Expectation‑Maximization Attention (12)**：把自注意力转化为 **EM** 迭代求解，得到 **低秩基集合**，显著降低显存与计算需求，同时在 **PASCAL VOC / Context / COCO Stuff** 上刷新记录。  
- **Conditional Batch vs Group Normalization (23)**：在 **VQA、Few‑shot、条件图像生成** 三大任务上，对 **条件化 Batch Normalization** 与 **Group Normalization** 的泛化能力进行系统比较，发现 **Group Normalization** 在小批量或跨域条件下更稳健。  

**共性**：所有工作聚焦 **知识保留** 与 **模型适应性**，通过 **不同粒度（神经元、路由、像素、特征基）** 的约束或改进来抑制灾难性遗忘。  
**创新点**：  
- NPC 将 **学习率调节** 作用于 **神经元**，而非单个权重；  
- 4 对 **Capsule 路由** 的负面实验提供了少见的“**何为不应当**”证据；  
- 9 在 **像素级** 引入 **双层蒸馏**，不再依赖旧数据；  
- 12 把 **EM** 引入注意力，为 **低秩、噪声鲁棒** 提供新思路；  
- 23 对 **条件归一化** 的系统评估，为 **小批量/跨域学习** 提供实践指导。

---

### 5. 生成模型、合成数据与少样本学习  
- **Synthetic Image Augmentation via GAN (17)**：在 **机器人烹饪对象状态识别** 场景中，使用 **GAN** 生成合成图像进行数据扩增，以 **CNN+SVM** 分类器提升识别准确率，验证了 **GAN‑augmented** 在训练稀缺的机器人视觉任务中的价值。  
- **Learning to Dress 3D People (19)**：采用 **conditional Mesh‑VAE‑GAN**，在 **SMPL** 基础上加入 **服装变形** 条件，兼顾 **姿态** 与 **服装类型**，使用 **patchwise discriminator** 保留褶皱细节，首次实现 **从无衣体到多服装的全生成**。模型命名 **CAPE**。  
- **Few‑Shot Meta‑Denoising (26)**：将 **元学习**（MAML‑style）用于 **噪声去除**，在 **合成噪声任务** 上进行 **无数任务** 的 meta‑training，随后在少量真实噪声样本上 fine‑tune，实现比监督学习与迁移学习更优的去噪效果（图像 + 1‑D 信号）。  
- **3D Virtual Garment Modeling from RGB Images (27)**：仅使用前后两张 RGB 图像，利用 **JFNet** 同时预测 **时尚关键点** 与 **语义分割**，据此对 **模板网格** 进行尺寸驱动的变形并提取纹理，实现 **从少量 RGB 到完整 3D 服装** 的快速建模。  
- **ShapeCaptioner (28)**：基于 **多视图部件检测**（从 3D 分割学到的视图部件）构建 **部件类特定聚合** 表示，再通过 **Seq2Seq** 生成 3D 形状的自然语言描述，实现对 **部件层次** 的捕捉，超过以往仅凭整体特征的
