# 2023-09-26 · cs.CV · Part 1/1

> 论文数：82 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑09‑26 cs.CV 当日研究动态报告  
（共 82 篇论文）

> **报告结构**  
> 1️⃣ 热点方向概览（按研究主题归类）  
> 2️⃣ 代表性工作与新颖方法（每个方向挑选核心论文，阐述创新点、技术细节、实验设置）  
> 3️⃣ 趋势与值得关注的技术走向（方法论、数据集、跨模态、可解释性等）  

以下全部基于各篇摘要，未进行任何捏造或推断。专有名词、模型名称、数据集名称均保留原英文。

---  


## 1️⃣ 热点方向概览

| 序号 | 方向 | 涉及论文（标题） |
|------|------|-------------------|
| **A. 对抗攻击与鲁棒性** | 黑盒 / 转移攻击、结构保持、特征空间解耦 | 1‑DifAttack、11‑Structure Invariant Attack (SIA) |
| **B. 文本‑到‑3D 与 3D 生成** | Triplane 网络、渐进学习、纹理编辑、点云‑图像配准 | 2‑Progressive Text‑to‑3D、36‑ITEM3D、7‑CoFiI2P、68‑NFP、27‑NeRF Edge Detection |
| **C. 事件摄像机视觉追踪** | 事件流跟踪、知识蒸馏、高分辨率基准 | 3‑Event Stream‑based Tracking、31‑CSKPF（多视角 3D 跟踪） |
| **D. 单目 3D 场景补全 / 深度估计** | NDC‑Scene、ADU‑Depth、GasMono、NDC‑Scene、M³³D、NDC‑Scene 归一化坐标 | 4‑NDC‑Scene、16‑ADU‑Depth、78‑GasMono、77‑M³³D |
| **E. 视频异常检测** | “divide‑and‑conquer”综述与新骨架 | 5‑Divide and Conquer in Video Anomaly Detection |
| **F. 文本‑到‑图像（抽象概念）** | 三层艺术理论驱动、LLM‑辅助 Prompt 生成 | 6‑TIAC |
| **G. 零‑Shot/轻量 NAS** | 代理无偏差的 Zero‑Shot 指标、预测器省略 | 8‑ZiCo‑BC、9‑DONNAv2 |
| **H. 文本‑到‑视频生成** | Transformer‑统一模型、级联潜在扩散、LLM‑规划多场景 | 10‑Simple Text‑to‑Video, 63‑LAVIE, 61‑VideoDirectorGPT |
| **I. 图像增强、低光、去噪** | Bootstrap Diffusion Curve、风格分离、噪声‑不变采样 | 13‑BDCE、20‑Style‑Disentangled Denoising、45‑FEC |
| **J. 多模态融合（红外/可见、图像/点云/事件）** | SSPFusion、IAIFNet、RPEFlow、DistillBEV、IR‑FUSION | 17‑SSPFusion、52‑IAIFNet、58‑RPEFlow、64‑DistillBEV |
| **K. 可解释/可视化 & 人脸** | 面部模型解释调查、Face Cartoonisation | 14‑Face Explainability Survey、41‑Face Cartoonisation |
| **L. 大模型个人化与移动端** | PLMM (个人 LLM)、NtUA、VPA、InternLM‑XComposer | 15‑PLMM、43‑NtUA、70‑VPA、66‑InternLM‑XComposer |
| **M. 深度伪造 & 检测** | 多步伪造序列检测、DeepFake 生成、Real‑Image 编辑 | 51‑Seq‑DeepFake, 18‑DeepFake Diffusion, 44‑Distort‑Image Ensemble |
| **N. 表格与结构化视觉** | GridFormer 表格结构、Object‑Centric Retrieval | 47‑GridFormer、54‑Object‑Centric Retrieval |
| **O. 视觉/语言检索、O‑OOD、对齐** | NNGuide、IRS、VT‑Prompt、M‑HMI | 38‑NNGuide、21‑IRS、70‑VPA、56‑IFT (HDR) |
| **P. 机器人/姿态/接触** | DECO（3D 接触）、PHRIT（手部），CoFiI2P（I2P）| 42‑PHRIT、71‑DECO、7‑CoFiI2P |
| **Q. 持续学习、记忆优化** | GRCL、RMSCL、Memory‑Efficient VOS | 72‑Memory‑Efficient Continual Learning VOS |
| **R. 视觉模型训练/调优** | LBP‑WHT（低秩反向传播）、MOE‑Calibrated、DONNAv2、ZiCo‑BC | 73‑LBP‑WHT、50‑MoCaE、9‑DONNAv2 |
| **S. 数据集、基准** | ENIGMA‑51、C2Seg、EventVOT、ENIGMA‑51、C2Seg | 29‑ENIGMA‑51、79‑C2Seg、3‑EventVOT |
| **T. 其它跨领域应用** | 手指静脉 3D 打印、卫星图像 OOD、监控 AI 流水线 | 28‑3D printed finger vein, 38‑NNGuide, 59‑Surveillance AI Pipeline |

> 以上并非互斥关系，很多工作跨越多个子方向（如 **B + J**，**H + L**）。

---

## 2️⃣ 代表性工作与新颖方法细读  

### A. 对抗攻击与鲁棒性  

| 论文 | 核心贡献 | 方法亮点 | 评估任务 & 数据 |
|------|----------|----------|-------------------|
| **DifAttack** (1) | 首次在 **Disentangled Feature Space** 中进行 query‑efficient 黑盒攻击。将图像潜特征拆解为 **Adversarial Feature**（攻击能力）与 **Visual Feature**（感知外观），仅优化前者，视觉特征保持不变。 | 1️⃣ 通过自编码器在 **clean ↔ adversarial** 对上训练得到特征分离；2️⃣ 迭代利用黑盒模型的查询反馈直接优化 adversarial feature，避免使用代理梯度；3️⃣ 在 **open‑set** 场景（受害模型训练集未知）表现出更好泛化。 | 目标：高 Attack Success Rate（ASR）+低查询次数；实验覆盖 **targeted attack**、**open‑set** 两大场景，显著胜过同类方法。 |
| **Structure Invariant Attack (SIA)** (11) | 通过 **局部随机图像块变换** 产生多样化的输入，从而提升 **transferability**（攻击从白盒模型向黑盒模型迁移的成功率）。 | - 每个图像块独立随机选取旋转 / 缩放 / 颜色变换等；- 保持全局结构不变以防止视觉失真；- 在 ImageNet 上对 CNN 与 Vision Transformer 均取得更好迁移成功率。 | 与现有基于全局变换的输入变换攻击相比，SIA 在 **CNN** 与 **ViT** 上的迁移成功率提升显著，验证了“局部多样化 → 更好迁移”的假设。 |

> **趋势**：对抗攻击正从全局特征空间向细粒度、结构保持方向转移；**特征解耦** 与 **局部变换** 成为提升 query 效率和迁移性的关键。

---

### B. 文本‑到‑3D 与 3D 生成  

| 论文 | 核心贡献 | 方法亮点 | 关键实验 |
|------|----------|----------|-----------|
| **Progressive Text‑to‑3D** (2) | 提出 **Multi‑Scale Triplane Network (MTN)** 与 **渐进学习策略**，实现从自然语言到高质量 3D 原型的自动化。 | - 四层 **triplane** 从低到高分辨率递进；- 低分辨率 triplane 为高分辨率提供形状初始化，降低优化难度；- 学习策略强制网络先捕获 **粗糙** 再捕获 **细粒**，显著提升细节恢复。 | 在最具挑战的文字描述上，能够生成可用的 3D 形状，优于现有方法的可行率。 |
| **ITEM3D** (36) | 首个使用 **相对编辑方向（relative editing direction）** 来解决文本指令中的语义歧义，实现 **Direction‑aware Texture Editing**。 | - 将 **Diffusion + 可微渲染** 视作桥梁；- 引入 **噪声差分** 作为相对方向，使编辑更稳健；- 通过逐步调节方向克服纹理漂移；- 还能执行 **文本驱动的重光照**。 | 在多种 3D 对象上超越 SOTA，尤其在保持纹理一致性与语义匹配方面表现突出。 |
| **CoFiI2P** (7) | 提出 **Coarse‑to‑Fine Correspondences** 用于 **Image‑to‑Point‑Cloud (I2P) 注册**，兼顾全局对齐与局部精细匹配。 | - 两流 **Encoder‑Decoder** 提取层次特征；- **I2P Transformer** 在粗匹配阶段生成 **super‑point / super‑pixel** 对；- 精细阶段在全局约束下完成点‑像素对应；- 最终采用 **EPnP‑RANSAC** 求解变换矩阵。 | 在 KITTI Odometry 和 NuScenes 上取得 **RRE=1.14°、RTE=0.29 m**，且保持实时。 |
| **NFP (Neural Fields with Priors)** (68) | 首次提出 **Scene Priors**，使 Neural Field 能“一张 RGB‑D 图像 → SDF+Radiance”，并可 **无融合模块** 直接在体素空间合并多帧。 | - 训练大规模数据集得到 **Scene Prior Net**；- 单视图即可快速适配新场景；- 支持 **单图像新视角合成**（此前主要是多视图） | 在 3D 重建基准上刷新 SOTA，同时显著提升推理速度与对少视图场景的鲁棒性。 |
| **NeRF Edge Detection** (27) | 基于 **密度梯度**（Density‑Gradient）的 3D 边缘检测，摆脱对绝对密度阈值的依赖。 | - 对密度场使用 **Sobel / Canny / LoG** 3D 滤波，提取相对梯度；- 在多场景实验中，Canny 梯度实现「高完整性 + 低噪点」的几何重建。 | 在 NeRF 输出上获得更精细、完整的几何网格，尤其在低密度区域仍能恢复边界。 |

> **趋势**：**多尺度/层次结构 + 渐进学习** 成为提升文本‑到‑3D 细节的核心；**相对优化方向** 与 **特征解耦**（如 DifAttack）对跨模态生成的鲁棒性同样重要。  

---

### C. 事件摄像机视觉追踪  

| 论文 | 核心贡献 | 方法要点 | 数据/实验 |
|------|----------|----------|-----------|
| **Event Stream‑based Visual Object Tracking** (3) | 构建 **EventVOT**（1280×720 高分辨率）并提出 **层次知识蒸馏** 框架，只在推理阶段使用 **纯事件信号** 达到高速低延迟。 | - 先用 **RGB+事件** 训练 Teacher (Transformer)；- 设计 **pairwise similarity、feature representation、response map** 三层蒸馏；- 学生网络仅接收事件流。 | 在低分辨率 FE240hz、VisEvent、COESOT 以及新建 **EventVOT** 上均显著优于基线，证明高分辨率事件跟踪可实现。 |
| **Three‑dimensional Tracking of a Large Number of High Dynamic Objects** (31) | 提出 **CSKPF**（Current Statistical Model Kalman‑Particle Filter），在多视角下对海量高速目标（如果蝇群）实现精确 3D 轨迹。 | - 结合 **Kalman** 与 **Particle Filter**；- 用 **Current Statistical Model** 预测状态协方差，提高重要性采样效率；- 抑制高噪声测量。 | 在仿真与真实果蝇实验中提升完整性、连续性与精度，展示事件/高速场景的潜在价值。 |

> **趋势**：**高分辨率事件数据集 (EventVOT)** 为研究提供了更贴近实际应用的基准；**蒸馏** 与 **统计模型** 成为在资源受限的事件域实现高精度跟踪的关键技术。

---

### D. 单目 3D 场景补全 & 深度估计  

| 论文 | 关键贡献 | 方法创新 | 数据集/指标 |
|------|----------|----------|--------------|
| **NDC‑Scene** (4) | 将投影特征直接扩展至 **Normalized Device Coordinates (NDC)** 空间，解决 **特征歧义、姿态歧义、计算不均衡** 三大痛点。 | - 采用 **逐层深度恢复**（deconvolution）把 2D 特征映射到 NDC；- **Depth‑Adaptive Dual Decoder** 同时上采样融合 2D/3D 特征；- 把大部分计算迁移到 NDC 空间。 | 在 **SemanticKITTI**（户外）和 **NYUv2**（室内）上超越全部 SOTA。 |
| **ADU‑Depth** (16) | 基于 **教师‑学生** 结构的知识蒸馏，将 **左‑右图对** 学到的 3D 几何知识迁移到 **单目学生网络**。 | - **Attention‑adapted Feature Distillation** + **Focal‑depth‑adapted Response Distillation**；- 同时 **建模深度不确定性**（Uncertainty Modeling）用于特征与结果空间的蒸馏引导。 | 在 **KITTI** 与 **DrivingStereo** 在线评估中排名 **1st**（KITTI OI）。 |
| **Gas
