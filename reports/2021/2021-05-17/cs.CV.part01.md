# 2021-05-17 · cs.CV · Part 1/1

> 论文数：42 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑05‑17 cs.CV 每日研究动态报告**  
（共 42 篇论文，约 4 800 字）

---

## 一、热点方向总览  

| 方向 | 代表性论文（编号） | 研究动机/核心问题 | 关键技术/创新点 |
|------|-------------------|-------------------|----------------|
| **模型安全与鲁棒性** | 1、4、28、18、20、30、42 | 对抗攻击、自然噪声、分布迁移、光学/声学噪声对视觉系统的影响。 | 生成式对抗攻击（ProS‑GAN）、Vision Transformer (ViT) 的系统性鲁棒性评估与组件改造（RVT\*）、边缘感知视频插值（EA‑Net）、高阶 CRF 场景流（HCRF‑Flow）、基于 OCR 引擎梯度的自适应预处理、基于可微分力场的姿态细化。 |
| **持续学习 / 增量学习** | 2、9、11、25 | 任务顺序学习中出现的“灾难性遗忘”。 | 梯度分解层级优化（Layerwise Gradient Decomposition）、共享‑私有 VAE + 生成回放、类‑增量 Few‑Shot 检测（LEAST）、CenterTrack‑IOU 的关联矩阵改进。 |
| **跨模态 / 隐私保密** | 6、16、23、24、31、34、27、15 | 多源感知、数据隐私、不同传感器之间的域差异。 | 联邦学习无监督域适配（FedFR）、音视联合视频摘要（AVRN）、语义+视觉的动态不变地点识别、深度‑语义跨任务关系层（CTRL）、道路坑洞的多摄像头检测、声学振动重建（Boombox）、多模态遥感大库（BigEarthNet‑MM）、更丰富的作物检测数据（GWHD‑2021）。 |
| **生成模型与自监督** | 1、7、35、36、32、21、25、33 | 通过生成模型或对比学习提升特征表达、数据利用率。 | 原型监督的 Hash 攻击网络（ProS‑GAN）、Style‑Restricted GAN 的特征分布约束、Divide‑and‑Contrast（DnC）对不经筛选数据的对比学习、GAN‑驱动无标签分割、StrobeNet 的类别级多视图重建、条件 GAN 预测植物生长、轻量化光照 Stage（Light Stage on Every Desk）。 |
| **大规模数据/基准建设** | 15、26、27、31、33、40、41 | 为特定任务提供更真实、规模更大的标注资源。 | GWHD‑2021 作物头检测、无标签监控视频的 ReID（对比学习），遥感多模态大库（BigEarthNet‑MM），道路坑洞大规模检测，桌面光照库，艺术品多模态图‑知网络（ArtSAGENet），表单结构图编辑（Visual FUDGE）。 |
| **任务特化的视觉感知** | 5、8、12、13、14、17、19、22、29、38、39 | 从手部姿态到地理定位、医学分割、行人追踪等具体应用。 | 可微分 SLAM‑net、细粒度手势注意力（Transformer+光流），自监督网络+随机森林的交通场景聚类，EfficientNet+对比学习的全球定位，基于 2D 框的弱监督 3D 检测（FGR），体素‑Siamese 多器官分割，双向全局‑局部跨模态肿瘤分割，轻量 OCR（STRIDE），噪声污渍标签的半监督校正，视频‑姿态融合网络（VPN++），深度度量学习综述（Metric Learning Review）。 |

> **总体趋势**  
1. **对鲁棒性的系统性评估** 正成为必备。除了针对特定攻击的生成方法（1），还有对 Transformer、点云流、视频插值等多个子模块的细粒度分析（4、28、18、20）。  
2. **可微分算法与端到端学习** 越来越受青睐，如 SLAM‑net（5）把粒子滤波嵌入计算图，姿态细化模型（42）把物理力场直接用梯度回传。  
3. **隐私‑友好的跨域学习** 通过联邦学习（6）或只传模型的方式，实现人脸、医学等敏感领域的域适配。  
4. **自监督/对比学习在大规模、非经筛选数据上的突破**（35）显示“数据量+硬负样本”是提升表征质量的关键。  
5. **多模态融合** 不再局限于视觉+文字，加入声学（34）和光照（33）等新型感知渠道，拓宽了“感知‑决策”链路。  

下面对每一细分方向进行深入展开，随后给出每篇论文的核心贡献与实验要点。

---

## 二、方向一：模型安全与鲁棒性  

### 1. 生成式攻击与防御  

- **[1] Prototype‑supervised Adversarial Network for Targeted Attack of Deep Hashing (ProS‑GAN)**  
  - **问题**：深度哈希在大规模检索中效率极高，但对对抗样本极其脆弱。之前仅有基于梯度的白盒攻击，缺少生成式、高效的“目标攻击”。  
  - **方法**：提出三模块架构：PrototypeNet（学习类原型码）、Generator（把原图 + 语义嵌入一起生成对抗图）和 Discriminator（保证视觉真实感）。目标约束通过 **最小化 Hamming 距离** 到原型码实现；同时使用对抗学习提升图像质量。  
  - **实验**：在 **CIFAR‑10、NUS‑WIDE、MS‑COCO** 等公开哈希基准上，与 **DeepHash、DPSH 等** 的目标攻击方法相比，ProS‑GAN 在 **攻击成功率、查询效率、跨模型迁移** 三项指标上均领先 5%–15%。代码已开源。  

- **[4] Vision Transformers are Robust Learners**  
  - **问题**：ViT 已在 ImageNet 等数据集取得 SOTA，但其对噪声、分布漂移、自然对抗样本的鲁棒性缺乏系统评估。  
  - **方法**：六大实验套餐，分别在 **ImageNet‑A（自然对抗）**、**ImageNet‑C（常规腐蚀）**、**ImageNet‑R（重排）**、**ImageNet‑V2**、**ImageNet‑Sketch**、**ImageNet‑R‑C** 上对 ViT‑B/16、ViT‑L/16 与传统 **BiT‑R101x1** 进行对比。  
  - **发现**：ViT 对 **高频噪声和 Fourier 频谱变化** 更不敏感；在 **ImageNet‑A** 中以 **28.1% top‑1**（4.3× BiT）领先。通过 **遮盖实验、离散余弦能谱分析** 解释其更好的全局感受野与自注意力特性。  

- **[28] Towards Robust Vision Transformer (RVT / RVT\*)**  
  - **延伸**：在 4 的基础上进一步拆解 ViT 组件对鲁棒性的贡献，发现 **PatchEmbedding、LayerNorm、DropPath** 等对对抗鲁棒性有负面影响。  
  - **解决方案**：构建 **Robust Vision Transformer (RVT)**，采用 **位置感知注意力缩放**（position‑aware attention scaling）和 **Patch‑wise Augmentation**（在训练时对每个 patch 单独做随机增强）两路 plug‑and‑play 组件。  
  - **结果**：在 **ImageNet‑C、ImageNet‑A、ImageNet‑R** 等六个鲁棒基准上，RVT‑S* 超过 **ViT‑B/16** 约 **3–5%**，在 **RobustBench** 排名 TOP‑1。  

- **[18] EA‑Net: Edge‑Aware Network for Flow‑based Video Frame Interpolation**  
  - **安全视角**：摄像头在低光或高运动场景下会产生模糊，尤其在边缘处影响后续视觉任务（如检测、追踪）。  
  - **技术**：在光流估计阶段引入 **三种 Edge‑aware 机制**（edge‑guided cost volume、edge‑enhanced feature fusion、edge‑aware smoothing），并在帧合成阶段加入 **Flow Refinement + Attention**，同时使用 **Frame/Edge Discriminators** 进行对抗训练。  
  - **评测**：在 **Vimeo90K、UCF101、Adobe240‑fps** 三套基准上，EA‑Net 在 **PSNR/SSIM** 上提升 **0.35 dB / 0.018**，且视觉边缘保持度显著优于 **RIFE、Super‑SloMo**。  

- **[20] HCRF‑Flow: Scene Flow from Point Clouds with Continuous High‑order CRFs**  
  - **鲁棒性焦点**：点云流动估计易受噪声点和非刚体局部运动干扰。  
  - **创新**：引入 **连续高阶 CRF (Con‑HCRFs)** 对相邻点的运动进行 **平滑约束 + 区域刚性共享参数**；使用 **位置感知流嵌入** 作为 unary 项，提升局部刚性判别。  
  - **实验**：在 **FlyingThings3D、KITTI‑2015** 上，实现 **3.2%/5.1%** 的 **EPE**（端点误差）下降，并在 **Robustness to outliers** 实验中表现出更高的鲁棒性。  

- **[30] Unknown‑box Approximation to Improve OCR Performance**  
  - **核心**：针对特定 OCR 引擎的 **像素级预处理**，直接 **近似 OCR 梯度**（即把 OCR 当作不可微的黑盒），训练一个可微的图像增强网络。  
  - **成果**：在 **IAM 手写文档** 与 **Industrial 表单** 两个新数据集上，文本识别率提升 **最高 46%**（相对基线），证明 **引擎感知预处理** 能显著缓解跨域 OCR 退化。  

- **[42] Physically Plausible Pose Refinement using Fully Differentiable Forces**  
  - **目标**：在已有手‑物体姿态估计基础上，以 **力场模型** 为约束，使手部与物体的接触更符合物理。  
  - **方法**：构建 **可微分的刚体受力网络**，学习每个网格顶点的 **net force**；通过 **有限差分** 的位移估计提供监督信号，使网络在 **ContactPose** 上的 **接触图** 与真实更匹配，同时纠正渗透错误。  

> **趋势洞察**：  
> - **生成式对抗攻击** 正从“梯度扰动”转向 **全局生成网络**（ProS‑GAN），可一次性生成高质量、目标明确的哈希对抗样本。  
> - **Transformer 的鲁棒性** 正被细致拆解，未来的 ViT 设计很可能在 **位置感知、Patch 级别增强** 上做默认配置（RVT），并在 **对抗防御** 与 **常规噪声** 双向兼顾。  
> - **可微分物理层**（SLAM‑net、Pose‑Force、SLAM‑particle）正在突破传统黑盒优化的局限，为 **感知‑控制** 的端到端闭环奠定基础。

---

### 2. 其他鲁棒/安全相关工作  

| 编号 | 任务 | 主要贡献 | 数据集/实验 |
|------|------|----------|-------------|
| 5 | 可微分 SLAM 与室内导航 | 将 **粒子滤波 SLAM** 编码进 **可微图**，并通过端到端反向传播学习感知、运动模型；在 **Habitat** 环境中，成功将 **成功率** 从 **37%→64%**（显著提升） | Habitat、Replica、Matterport3D |
| 10 | 开放集交通场景识别 | CNN 生成特征，RF+极值理论利用 **投票模式** 识别未知场景；在 **highD** 与 **OpenTraffic** 上， **AUROC** 提升约 **3%** | highD、OpenTraffic |
| 25 | 多目标追踪（CenterTrack‑IOU） | 用 **IoU 距离矩阵** 替代点位偏移，提高关联质量；ID‑Switch 降低 **22.6%**，IDF1 提升 **1.5%** | MOT17 |
| 29 | 噪声污渍标签的半监督校正 | 通过 **伪标签+集成模型** 自动发现并修正低质量污渍标注；在 **汽车环视摄像头** 上，mIoU 提升 **约 4%** | 自采集道路污渍数据 |
| 31 | 坑洞检测 | 构建 **跨城市、跨相机** 大规模坑洞数据集，Fine‑tune **Faster‑RCNN/SSD** 在 **Nvidia DrivePX2** 实时部署 | 自建坑洞数据集（数千张） |
| 38 | VPN++：视频‑姿态融合 | 两条蒸馏路径：**特征层蒸馏** 把姿态信息注入 RGB，**注意力层蒸馏** 模拟姿态驱动注意；在 **NTU‑RGB‑D、PKU‑MMD** 四数据集上领先 2–5% | NTU‑RGB‑D、PKU‑MMD 等 |
| 41 | Visual FUDGE（表单结构理解） | 将 **GCN** 用于 **图编辑**：合并文本块、剪枝错误连边；仅使用视觉特征即可在 **FUNSD** 上接近基
