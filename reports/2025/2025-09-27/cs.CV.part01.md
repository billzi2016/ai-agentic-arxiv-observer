# 2025-09-27 · cs.CV · Part 1/1

> 论文数：74 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑09‑27 cs.CV 研究动态报告  
（共 74 篇论文，覆盖视觉生成、三维感知、医学影像、遥感、跨模态推理与安全等多条前沿方向）

---

## Ⅰ. 本日热点方向概览  

| 方向 | 关键技术/模型 | 代表性论文（序号） | 研究侧重点 |
|------|--------------|-------------------|-------------|
| **视角合成与新视角渲染** | GPT‑style decoder‑only autoregressive、Gaussian‑Splatting、Oracle‑guided 3D‑Gaussians | 1、9、35、55、65 | 从单视图/稀疏视图生成连续相机轨迹，兼顾渲染质量与几何一致性 |
| **三维点云鲁棒性 & 完成** | Desensitized Adversarial Training、CasPoinTr、Synthetic Sequence生成、Feature‑Desensitization | 3、52、27、54 | 对抗训练、知识蒸馏、合成序列提升抗噪与补全能力 |
| **动作识别与姿态回归** | 静态偏差消除、Geometric Consistency Regularization、跨模态姿态先验、无监督实例分割 | 2、9、53、61、34 | 区分静态/动态信息、几何一致性正则、弱监督/跨模态联合学习 |
| **医学影像去噪、分割与大模型适配** | Perceptual Influence、CalSAM、DINOv3‑stroke、XR‑基准、X‑ray 病理模型、低剂量 CT、骨骼显式几何约束 | 7、26、21、17、4、56、57 | 通过感知损失、置信度校准、跨尺度自监督提升诊断精度 |
| **多模态大模型（LLM/VLM/UMM）决策与规划** | Uni‑Plan、Earth‑Agent、DRP、Self‑Consistency、GRAPE、ChangeVG、C3‑OWD、DRP | 5、22、45、31、51、19、43 | 把语言/视觉推理统一到一个模型中，利用生成式视觉内容进行规划、工具调用、跨模态检索 |
| **生成式 AI 版权、伦理与安全** | Differential‑Privacy 检测、D‑Plus‑Minus、Defocus‑Deepfake、GaP物理攻击、RLStealer、Vid‑Freeze、Preference‑aligned Inpainting | 6、38、28、73、39、14、72 | 法律合规检测、物理/视觉防御、偏好对齐、攻击与防御对抗 |
| **遥感 / 环境监测** | 传感器自适应洪水映射、Multi‑modal VLM 交互式变化、Balanced Diffusion‑Guided Fusion、FMC‑DETR、Sat‑Agent、Monsoon‑U‑Net | 8、19、41、13、22、36 | 融合 SAR / 多光谱、跨模态预训练、轻量化多传感器模型、气候/灾害预报 |
| **新型模型结构与算力优化** | HTMA‑Net（Hadamard‑Transform + In‑Memory）、Binarized Pan‑Sharpening、Multiplication‑Avoiding Nets、FM‑SIREN/F‑FINER、OriGS、HTMA‑Net | 18、44、59、65、18、59 | 用结构化变换、二值化、频率多样化等手段降低乘法、存储与算力需求 |
| **跨任务/跨模态自监督** | DINOv3、Mask‑What‑Matters、Self‑Consistency、Auto‑Encoder 激活匹配、模型逆向（Patch Rebirth）、自监督视觉‑语言解释 | 21、12、31、11、30、10 | 通过自监督特征、可解释性、视觉‑语言互补提升泛化 |

> **整体趋势**：① **统一多模态大模型**（UMM、LLM+VLM）从“单一语言推理”向“跨模态生成+规划”迁移；② **几何一致性与因果约束**成为视图合成、姿态估计和三维重建的核心正则；③ **算力友好型模型**（二值化、乘除法规约、稀疏逆向）在边缘和嵌入式设备上获得显著关注；④ **安全与伦理**（版权检测、对抗攻击、性别/文化偏见）已转向 **后置检测 + 训练‑免费防御**；⑤ **医学+遥感** 继续引入 **自监督、跨模态预训练** 以缓解标注匮乏。

---

## Ⅱ. 代表性工作细分解读  

### 1. 视角合成 & 3D 场景生成  

| 编号 | 论文标题 | 创新点 | 任务 & 结果 |
|------|----------|--------|-------------|
| **1** | **ARSS**：Taming Decoder‑only Autoregressive Visual Generation for View Synthesis From Single View | - GPT‑style 仅解码器 AR 模型，实现严格因果的视角序列生成<br>- 使用 off‑the‑shelf video tokenizer + 3D positional camera encoder<br>- **空间随机置换** 维持时间顺序，提高生成质量 | 单张图 → 任意相机轨迹下新视角；在公开 NVS 数据集上性能可与 diffusion‑based SOTA 持平 |
| **9** | **GeLoc3r**：Enhancing Relative Camera Pose Regression with Geometric Consistency Regularization | - 通过 **Ground‑truth深度** 生成 dense 2D‑3D 对应，使用 **FusionTransformer** 加权 RANSAC 产生几何一致性损失<br>- 只在训练阶段注入几何信息，推理阶段保持 **25 ms** 超快 | 在 CO3Dv2、RealEstate10K、MegaDepth1500 上相对误差提升 16% 左右，兼具速度与精度 |
| **35** | **OracleGS**：Grounding Generative Priors for Sparse‑View Gaussian Splatting | - “生成‑提议 + MVS‑oracle 验证” 框架，先用 3D‑aware diffusion 生成完整视图，再用 **多视图立体（MVS）** 的注意力图做 **不确定性加权** 优化 Gaussian Splatting<br>- 解决稀疏视图下的几何歧义与生成式幻觉 | 在 Mip‑NeRF 360 与 NeRF Synthetic 上显著超越现有稀疏‑view SOTA |
| **55** | **WorldSplat**：Gaussian‑Centric Feed‑Forward 4D Scene Generation for Autonomous Driving | - **4D‑aware latent diffusion** 直接生成时空对齐的 Gaussian，随后用 **视频 diffusion** 精炼渲染<br>- 完全 **feed‑forward**（无迭代优化）实现多轨道驾驶场景的高保真 NVS | 在公开自动驾驶数据集上生成的多视角视频在视觉一致性与细节保真度上领先传统 3D‑reconstruction+render 方法 |
| **65** | **Orientation‑anchored Hyper‑Gaussian (OriGS)** | - 引入 **全局方向场（Global Orientation Field）** 为动态 Gaussian Splatting 提供结构化锚点<br>- **超维 Hyper‑Gaussian** 融合时空、几何、方向信息，实现区域‑特化变形 | 在复杂手持／人物动态视频中对比主流动态 Gaussian 框架实现更低的重建误差与更细腻的局部运动捕捉 |

> **趋势解读**：从 **扩散‑生成** → **几何约束‑评估** → **统一 3D‑4D 生成** 的链式进化，说明社区在 **生成完整度** 与 **几何可靠性** 之间寻找平衡。未来可能出现 **可微分几何 Oracles** 与 **自适应视角采样** 的进一步结合。

---

### 2. 点云鲁棒性、补全与自监督  

| 编号 | 论文标题 | 方法亮点 | 实验关键 |
|------|----------|----------|----------|
| **3** | **Desensitizing for Improving Corruption Robustness in Point Cloud Classification through Adversarial Training**（DesenAT） | - 用 **Shapley 值** 定量特征敏感度<br>- **特征去敏感化** 的对抗样本 + **自蒸馏**（clean→adv）<br>- 先剔除高贡献点、再做空间变换模拟噪声 | 在 ModelNet‑C、PointCloud‑C 上提升鲁棒性且不损失干净集精度 |
| **52** | **CasPoinTr**：Point Cloud Completion with Cascaded Networks and Knowledge Distillation | - 两阶段 **Shape Reconstruction → Fused Completion**<br>- **教师‑学生蒸馏** 让学生学习整体形状分布 | ShapeNet‑55 各难度设置上均超越现有 SOTA |
| **54** | **Generative Modeling of Shape‑Dependent Self‑Contact Human Poses** | - 首个 **Goliath‑SC** 380K 自接触姿势+体形标注数据集<br>- **体形‑条件的局部 latent diffusion** 捕获手‑体、脚‑体等自接触约束 | 在单视图姿态估计任务中，加入自接触先验后对自接触姿势的恢复误差下降约 12% |
| **27** | **Unsupervised Online 3D Instance Segmentation with Synthetic Sequences and Dynamic Loss** | - 合成点云序列提升多样性，无需标注/模拟器<br>- 动态加权 loss，强调置信度高的帧/点 | 在 SemanticKITTI、nuScenes、PandaSet 上显著超过 UNIT 等无监督基线 |

> **趋势**：**可解释特征重要性**（Shapley） + **自蒸馏** 形成新一代 **鲁棒点云学习范式**；与此同时 **合成序列** 与 **知识蒸馏** 成为 **无标注补全** 与 **自监督** 的主要推动力。

---

### 3. 动作识别、姿态估计与跨模态学习  

| 编号 | 论文标题 | 核心贡献 |
|------|----------|----------|
| **2** | **Disentangling Static and Dynamic Information for Reducing Static Bias in Action Recognition** | 引入 **统计独立性 loss** 划分 *biased* 与 *unbiased* 流，配合 **场景预测 loss** 减轻静态偏差 |
| **9** | **GeLoc3r**（同上） | 通过 **几何一致性正则** 提升相对相机姿态回归精度 |
| **53** | **UniPose**：Unified Cross‑modality Pose Prior Propagation for Weakly Supervised 3D HPE | 采用 **RGB‑D** 序列 + 2D‑3D 投影 + **空间‑时间约束**，实现无需 3D 标注的弱监督 |
| **61** | **3DPCNet**：Pose Canonicalization for Robust Viewpoint‑Invariant 3D Kinematic Analysis | **自监督** 通过随机旋转合成数据，学习 6D 旋转校正，使后续运动分析摆脱视角依赖 |
| **34** | **LiDAR‑based Human Activity Recognition through Laplacian Spectral Analysis** | 将 **图拉普拉斯谱** 直接用于点云姿态特征提取，配合 SVM / RF 实现 90%+ 精度，且解释性强 |

> **趋势**：**去除静态偏差**、**几何一致性** 与 **跨模态姿态先验** 共同构成 *弱监督 / 无监督* 动作理解的新思路，显著降低对大规模 3D 标注的依赖。

---

### 4. 医学影像增强、分割与大模型迁移  

| 编号 | 论文标题 | 关键技术 |
|------|----------|----------|
| **7** | **Perceptual Influence**（低剂量 CT） | 提出 **感知影响 (Perceptual Influence)** 指标衡量感知损失占总体 loss 的比例，系统评估感知损失层级、预训练数据集与权重分配对 LDCT 重建的影响 |
| **26** | **CalSAM**（Segment Anything Model 在脑 MRI 上的领域自适应） | - **特征 Fisher 信息惩罚** 降低 encoder 对域漂移的敏感度<br>- **置信度不对齐惩罚** 校正过度自信的 voxel‑wise 预测，只微调 mask decoder |
| **21** | **Benchmarking DINOv3 for Multi‑Task Stroke Analysis on NCCT** | 利用 **自监督 ViT (DINOv3)** 直接生成通用特征，覆盖 **分割、分类、亚型辨认、ASPECTS 评估**；在多中心数据上实现 1% 内的精度损失但 **30×** 推理加速 |
| **4** | **Geometry‑Aware Losses for Structure‑Preserving Text‑to‑Sign Language Generation** | 在手语视频生成中引入 **骨骼几何约束**（父‑相对加权、骨骼‑长度、运动动态 loss），显著提升动作自然度与骨骼一致性 |
| **17** | **Deep Learning for Oral Health: Benchmarking ViT, DeiT, BEiT, ConvNeXt, Swin** | 对 5 种主流 Transformer 在 **口腔疾病分类** 任务上进行 **数据不平衡** 细致对比，ConvNeXt 在 81%+ 验证精度上领先 |
| **56/57** | **Fracture‑YOLO / FracDetNet** | 引入 **关键区域选择注意力 (CRSelector)**、**尺度感知 (ScA)** 与 **双焦点注意力 (DFA)**，在 X‑ray 骨折检测上分别提升 3–7 mAP，展示细粒度注意力在医学检测中的价值 |
| **41** | **Balanced Diffusion‑Guided Fusion for Multimodal Remote Sensing Classification** | 采用 **DDPM** 生成的扩散特征引导 **CNN / Mamba / Transformer** 多分支融合，实现四大遥感数据集的 **SOTA** 分类 |

> **趋势**：**感知损失**、**自监督特征** 与 **几何约束** 成为医学影像任务的共同设计原则；**大模型微调只调 decoder**（CalSAM）和 **多任务统一特征**（DINOv3）展示了 **资源受限环境下的高效迁移** 路径。

---

### 5. 多模态大模型（LLM/VLM/UMM）在决策、规划与解释中的突破  

| 编号 | 论文标题 | 核心思路 |
|------|----------|----------|
| **5** | **Planning with Unified Multimodal Models**（Uni‑Plan
