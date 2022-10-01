# 2022-09-29 · cs.CV · Part 1/1

> 论文数：51 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑09‑29 计算机视觉（cs.CV）每日研究动态报告**  
（共 51 篇论文，按照研究主题进行归类、提炼核心贡献，并给出面向非专业读者的科普解释）

---

## 一、热点方向概览

| 主题 | 论文数量 | 关键技术关键词 |
|------|----------|----------------|
| 多模态生成与检索增强（Text‑to‑Image / Text‑to‑Video / 3D 生成） | 9 | Diffusion、Retrieval‑Augmented、NeRF、DreamFusion、LDM、DDPM |
| 自动驾驶感知（雷达、光流、恶劣天气） | 5 | RADAR、实时、光流、Lyapunov 优化、GDIP |
| 医疗影像处理与压缩 | 5 | 半监督分割、数据蒸馏、软标签、手术手势、轻量深度估计 |
| 人脸/身份相关技术（去遮挡、低分辨率识别、攻击与防御） | 4 | 语义引导填补、注意力蒸馏、攻击综述 |
| 目标检测安全与效率（加密特征、光流自适应） | 3 | 特征图加密、光流自适应检测 |
| 3D 视觉与跨域生成（视图合成、零样本学习、点云） | 6 | 对称先验、Prompt‑Guided、NeRF、零样本 3D、Polygon 编码 |
| 学习理论、数据效率与鲁棒性 | 6 | 知识蒸馏、对抗特征抑制、数据复杂度评估、ViT 训练、OOD 泛化、SNN 动作识别 |
| 其它（图神经网络、SAR 检索、复制检测） | 4 | 图注意力、子孔径分解、CDP 异常定位 |

> **科普说明**：  
> - **Diffusion**、**NeRF** 等是近年“生成式 AI”领域的核心模型，能够从噪声或低维表示逐步“绘制”出高质量图片或三维结构。  
> - **检索增强**指在生成时先从外部知识库中找相似的例子，再把这些例子作为参考，提高对罕见概念的表现。  
> - **轻量化**和**实时**是工业落地的关键，尤其在自动驾驶和移动端需要在有限算力下保持高准确率。  
> - **对抗抑制**、**加密特征**等技术致力于让模型更安全、更不易被滥用或泄露信息。

---

## 二、代表性工作与核心贡献

### 1. 多模态生成与检索增强
| 编号 | 工作 | 关键创新点 | 任务 / 实验 |
|------|------|------------|-------------|
| **[2] Re‑Imagen** | 首个**检索增强**的文本‑到‑图像生成器 | ① 联合检索 (image‑text) 对作为生成参考 ② 新采样策略交叉文本与检索的 classifier‑free guidance | 在 COCO、WikiImage 上显著降低 FID；提出 **EntityDrawBench**，验证对罕见实体（犬种、食物、地标等）的生成提升 |
| **[24] Make‑A‑Video** | 将 **Text‑to‑Image** 进展直接迁移到 **Text‑to‑Video**，**无需文本‑视频配对** | ① 采用空间‑时间分解的 U‑Net，利用已有 T2I 模型的视觉知识 ② 多阶段空间‑时间流水线（帧解码、插值、超分） | 在多项定量指标（帧质量、时序一致性）上刷新 SOTA；展示了高分辨率、帧率视频的实时生成潜力 |
| **[17] Creative Painting with LDM** | 用 **Latent Diffusion Model** 生成**艺术创作** | ① 文本条件扩展（加入上下文知识） ② 在 **WikiArt**（80k+ 艺术作品）上微调 | 与原 LDM 对比，显著提升艺术性与创意度；可让模型“模仿”千年画家的风格 |
| **[25] SymmNeRF** | 首次在 **单视图视图合成** 中显式注入 **对称先验** | ① 将对称特征与原图特征共同送入 NeRF 超网络 ② 参数化为 hyper‑network，实现**场景无关** | 在合成数据和真实数据上均恢复出更细致的自遮挡细节，兼具泛化能力 |
| **[33] Human Motion Diffusion Model (MDM)** | 将 **扩散** 用于 **人类动作** 生成，兼顾 **控制性** | ① 采用 **classifier‑free** 扩散 + transformer 架构 ② 预测 **采样本** 而非噪声，引入几何约束（足部接触损失） | 在主流文本‑到‑动作、动作‑到‑动作基准上实现 SOTA；展示了轻量训练即可达到高质量生成 |
| **[40] DreamFusion** | **利用 2D 文本‑图像 diffusion** 直接优化 **NeRF**，实现 **Text‑to‑3D** | ① 通过 **概率密度蒸馏** 让 2D Diffusion 成为 3D 优化的先验 ② 无需 3D 数据或改动原 diffusion 网络 | 生成的 3D 模型可任意视角、光照、合成到场景；证明了 2D 扩散模型的跨模态通用性 |
| **[15] Prompt‑guided 3D Zero‑Shot Learning** | 用 **语言 Prompt** 合成 **3D 场景** 并做对比学习 | ① 将两对象点云按 Prompt 描述方式混合生成场景 ② 利用 BERT‑style Prompt 进行监督 | 在 ModelNet、ScanObjectNN 上实现 ZSL 与 G‑ZSL 的 SOTA，首次在 3D 上体现语言提示的增益 |
| **[21] 动作识别的压缩域加速** | 直接在 **压缩视频残差** 上做动作识别， **帧数累积** 以降低计算 | ① 只解码残差帧（轻量） ② 残差聚合显著减少处理帧数 | 在多个动作数据集上保持与原始视频相当的准确率，推理速度提升显著 |

### 2. 自动驾驶感知
| 编号 | 工作 | 核心贡献 |
|------|------|----------|
| **[4] NVRadarNet** | 第一次 **仅使用稀疏 RADAR** 信号实现 **障碍物 + 可行驶空间** 实时检测；采用多雷达时间累积、鸟瞰视图预测姿态；已在实际自动驾驶车辆上部署，显著快于实时。 |
| **[5] Self‑Configurable Stabilized Real‑Time Detection** | 通过 **光流估计** 与 **Lyapunov 优化** 动态决定是否使用光流，以最大化时间平均检测性能并保证队列稳定性；在 YOLOv3‑tiny + FlowNet2‑S 上提升精度 3.02%，检测数 59.6%。 |
| **[34] GDIP** | **可插拔的 Gated Differentiable Image Processing** 块；在端到端训练中学习多种图像增强（去雾、低光）并用门控融合；在 PascalVOC、RTTS、ExDark 上显著提升检测精度。 |
| **[28] Access Control with Encrypted Feature Maps** | 第一次在 **目标检测模型** 上引入 **特征图加密**（使用密钥）实现访问控制；加密后模型对未授权用户性能大幅下降，但对授权用户几乎无影响。 |
| **[45] Graph Attention for Camera Relocalization** | 用 **图注意力网络** 对三角网格顶点编码，再与 RGB‑D 图像的卷积特征匹配，实现对 **动态场景** 的摄像头位姿恢复；在 RIO10 上从 0.358 提升至 0.506。 |

### 3. 医疗影像与数据压缩
| 编号 | 工作 | 关键创新 |
|------|------|----------|
| **[11] Online Pseudo‑Labeling for Polyp Segmentation** | 在 **在线伪标签** 训练中 **实时更新 teacher**，并结合 **Momentum Model**；仅使用 20% 标注数据即可达到 84.1% Dice，超过常规半监督 3% 并接近完全监督。 |
| **[12] Dataset Distillation via Parameter Pruning** | 在 **数据蒸馏** 过程中 **剪枝难匹配参数**，提升蒸馏后数据的鲁棒性与下游性能。 |
| **[13] Soft‑Label Dataset Distillation for Medical Data Sharing** | 通过 **软标签蒸馏** 将上万张胃部图像压缩为 **数十张软标签图**，且模型权重压缩至原始的百分之一；压缩后图像已匿名化，仍保持高检测精度。 |
| **[14] Bounded Future MS‑TCN++ for Surgical Gesture Recognition** | 设计 **有界未来帧** 的 MS‑TCN++，在 **延迟可接受** 的手术场景中平衡 **实时性 vs. 精度**；在自建手术模拟数据上相较 naive 减深模型提升显著。 |
| **[27] Edge‑Guided Lightweight Depth Estimation (EGD‑Net)** | 在轻量 **Encoder‑Decoder** 中加入 **边缘引导分支** 与 **Transformer‑based Feature Aggregation**；在 NYU‑Depth v2 上跑 96 FPS，精度达 SOTA。 |

### 4. 人脸与身份技术
| 编号 | 工作 | 主要贡献 |
|------|------|----------|
| **[1] Semantics‑Guided Inpainting Network (SGIN)** | 将 **语义图** 融入 **调制生成器**，兼顾 **大遮挡区域** 的风格一致性与 **细节保留**；针对人脸去除任务，解决 U‑Net 与调制生成器之间的尺寸/细节权衡。 |
| **[3] Attention Similarity Knowledge Distillation for LR Face Recognition** | 使用 **高分辨率网络的注意力图** 通过 **余弦相似度** 蒸馏到低分辨率网络，显著提升低分辨率人脸识别表现，代码已开源。 |
| **[16] Digital and Physical Face Attacks Survey** | 首次系统梳理 **物理**（印刷、口罩）与 **数字**（深度伪造）两类 **人脸攻击**，并对现有防御技术进行深度评估与未来研究方向展望。 |
| **[18] Facial Landmark Predictions for Metaverse** | 将 **Tacotron‑2** 扩展为一次性生成 **声谱 + 20 关键点嘴唇动作**，只用 5 分钟视频进行迁移学习，显著提升元宇宙角色的口型同步。 |

### 5. 目标检测安全与效率
| 编号 | 工作 | 亮点 |
|------|------|------|
| **[5] Self‑Configurable Stabilized Real‑Time Detection** | 通过光流自适应决定是否使用光流，配合 **Lyapunov 优化**，在保证系统队列稳定的同时提升检测精度。 |
| **[28] Encrypted Feature Maps for Object Detection** | 用 **密钥加密的特征图** 替代输入图像，实现 **访问控制**；对授权用户几乎无性能损失，对未授权用户检测显著下降。 |
| **[34] GDIP** | 在恶劣天气下 **可学习的图像前处理**（雾、低光）直接优化检测 loss，提升了 Yolo‑系模型在 RTTS、ExDark 等数据集上的检测可靠性。 |

### 6. 3D 视觉、视图合成与几何学习
| 编号 | 工作 | 创新点 |
|------|------|--------|
| **[25] SymmNeRF** | 对称先验 → 双特征输入 NeRF；通过 **hypernetwork** 生成场景‑独立参数，实现更细致的自遮挡细节恢复。 |
| **[40] DreamFusion** | 利用 2D Diffusion 的 **概率蒸馏** 约束 3D NeRF，首次在无 3D 数据、无模型结构改动的前提下实现 Text‑to‑3D。 |
| **[15] Prompt‑Guided 3D Scene Generation** | **Prompt** 作为 3D 场景的“文字标注”，通过 **对比学习** 训练模型，实现 3D ZSL 与 G‑ZSL SOTA。 |
| **[42] Dilated Neighborhood Attention Transformer (DiNAT)** | 在局部 Neighborhood Attention 基础上加入 **稀疏全局注意力 (DiNA)**，实现 **指数级感受野扩展**，在
