# 2024-01-02 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑01‑02 cs.CV 当日研究动态报告**  

**一、整体热点概览**  

1. **可泛化 3D 表征** – 以 NeRF 为核心的可视化、实时、跨场景/跨主体扩展仍是热点，出现了 **VA‑NeRF、Noise‑NeRF、Street Gaussians** 等多种新框架。  
2. **多模态大模型在自动驾驶中的落地** – **NuInstruct** 数据集、**BEV‑InMLLM**、**BEV‑TSR** 等工作把 **Bird‑Eye‑View (BEV)** 特征、时空信息与大型语言模型 (LLM) 深度融合，推动从单一视觉任务向 “语言驱动的全场景感知” 转型。  
3. **在线/持续域适应** – 面向 **非 i.i.d.** 数据流的 **Diversity‑aware Buffer**、用于语义分割的 **Online Continual Domain Adaptation** 与 **DTBS** 双教师自训练体系，展示了在持续分布漂移环境下的鲁棒适应能力。  
4. **无监督/持续异常检测** – **UCAD**、**Contrastively‑learned Prompt**、**Structure‑based Contrastive Learning (SCL)** 等把 **Prompt / Contrastive Learning** 与 **SAM**、**Segment Anything Model** 结合，极大缓解了标签匮乏的工业缺陷检测难题。  
5. **多模态医学诊断** – **AliFuse**、**Freeze‑the‑backbones** 等在 **Vision‑Language Pre‑training (VL‑SSL)** 方向引入 **Adaptor**、**对比学习 + 重建** 的轻量化方案，实现了在 Alzheimer、结直肠组织等任务上的显著提升。  
6. **生成式模型（Diffusion / 图像‑文本）** – **VideoStudio**、**ColorizeDiffusion**、**Q‑Refine**、**SSP** 等围绕 **Diffusion**、**LLM**、**视觉安全** 开展，关注 **多场景视频、草图上色、图片质量自适应** 等实际需求。  
7. **低延迟神经形态计算** – **Shrinking SNN (SSNN)** 通过 **时序收缩 + 早期分类器** 实现 5 timesteps 的低时延目标识别，为低功耗视觉感知提供了新思路。  

下面按照技术方向进一步展开，依次列出每篇论文的核心贡献、方法要点、实验场景与亮点，并在同一方向下先概括共性再区分差异。

---

### 二、3D 场景与 NeRF 系列（可视化、实时、动态）

| 论文 | 关键创新 | 任务/数据集 | 实验亮点 |
|------|----------|-------------|----------|
| **VA‑NeRF: 3D Visibility‑aware Generalizable Neural Radiance Fields for Interacting Hands** | - **Visibility‑aware 特征融合模块**：依据 query 点与 mesh 顶点的可视性自适应加权；<br>- **像素级可见性判别器**（pixel‑wise visibility map）提供细粒度监督；<br>- **端到端 adversarial learning**。 | 手部交互（Interhand2.6M） | 超越传统 NeRF 在强遮挡与视角变化下的表现，显著提升合成图像质量。 |
| **Noise‑NeRF: Hide Information in Neural Radiance Fields using Trainable Noise** | - 将 **可训练噪声** 视作信息载体；<br>- **Adaptive Pixel Selection** 与 **Pixel Perturbation** 两阶段策略提升隐写容量与渲染质量。 | 隐写 / 3D 重建 | 在图像隐写质量、渲染保真度上均领先已有 NeRF 隐写方法，实现了 1/6 带宽的数字通信潜力。 |
| **Street Gaussians: Modeling Dynamic Urban Scenes with Gaussian Splatting** | - 用 **显式点云 + 3D Gaussian** 表示城市街道；<br>- 为每辆前景车辆分配独立的 **4D spherical harmonics** 来建模外观随时间变化；<br>- 训练与渲染速度均大幅提升（135 FPS，半小时完成训练）。 | 动态城市街景（KITTI、Waymo） | 在多模态动态场景合成、编辑与渲染速度上全面胜过 NeRF‑based 动态方法。 |

**共性**：均致力于突破传统 NeRF 对 **多视角、动态、实时** 的瓶颈；通过 **显式几何/可视性信息** 或 **噪声调制** 引入新颖的约束或功能。  
**差异**：VA‑NeRF 侧重 **交互手部** 的局部可视性学习；Noise‑NeRF 将 NeRF 用作 **信息隐藏** 的载体；Street Gaussians 则把 **高效显式点云** 作为基础，把渲染速度提升至实时水平，且专注于 **动态城市** 场景。

---

### 三、实时目标检测与小目标检测

| 论文 | 方法亮点 | 场景/数据 |
|------|----------|-----------|
| **Real‑Time Object Detection in Occluded Environment with Background Cluttering Effects Using Deep Learning** | - **SSD‑MobileNet v2** 与 **YOLO V3/V4** 对比实验；<br>- **数据清洗、增强、噪声降噪、模型融合** 多管齐下提升小目标检测精度；<br>- 增加 **计数算法 + GUI**（实时计数、警报、FPS 显示）。 | 车、坦克等小目标的遮挡/杂波场景 | SSD‑MobileNet v2 在 **FPS** 与 **精度** 双赢，展示了端到端系统化工程实践价值。 |

> **趋势提示**：在实际工业/安防场景中，**数据前处理 + 多模型融合** 仍是提升检测鲁棒性的关键路径。

---

### 四、自动驾驶感知的多模态大模型（BEV‑驱动）

| 论文 | 主要贡献 | 数据集/任务 |
|------|----------|--------------|
| **NuInstruct**（配套 **BEV‑InMLLM**） | - 构建 **91K** 多视角 **Video‑QA** 对，覆盖 **17** 子任务；<br>- 通过 **SQL‑based 自动指令‑响应生成** 模拟人类驾驶推理流程；<br>- **BEV‑Injection 模块** 将 **BEV 特征** 对齐语言模型，实现 **多视角 + 时序** 信息的统一。 | NuInstruct 数据集（自建） |
| **BEV‑TSR: Text‑Scene Retrieval in BEV Space for Autonomous Driving** | - 将 **自然语言查询** 投射到 **BEV** 表示，利用 **LLM + 知识图谱嵌入** 丰富文本语义；<br>- **Shared Cross‑modal Embedding** 与 **Caption Generation** 进行跨模态对齐；<br>- 新建 **nuScenes‑Retrieval** 检索基准。 | nuScenes‑Retrieval（新建） |
| **DTBS: Dual‑Teacher Bi‑directional Self‑training for Domain Adaptation in Nighttime Semantic Segmentation** | - **双教师**（Style Teacher + Illumination Teacher）分别解耦夜间风格与光照偏差；<br>- **Re‑weight EMA** 融合两教师知识；<br>- 可无缝嵌入其它 UDA 框架。 | Cityscapes → ACDC Night（+5 % mIoU） |

**共性**：均围绕 **BEV 表征** 与 **语言/指令对齐**，尝试将 **空间、时间、语义** 融合到同一个大模型中，实现 **跨视角、多任务** 的统一感知。  
**差异**：NuInstruct 侧重 **任务生成** 与 **多模态问答**，BEV‑TSR 专注 **检索**，DTBS 则聚焦 **夜间光照的跨域适应**（双教师自训练），展示了 BEV 表征的多样化下游应用。

---

### 五、在线 / 持续 测试时适配（Test‑time Adaptation, TTA）

| 论文 | 方法要点 | 评测基准 |
|------|----------|----------|
| **Diversity‑aware Buffer for Coping with Temporally Correlated Data Streams in Online Test‑time Adaptation** | - **类别平衡 + 多样性感知 Buffer**，在非 i.i.d. 数据流中模拟 i.i.d.；<br>- **Diversity‑Weighted Entropy Loss**；<br>- 与 **ImageNet‑Corruption、DomainNet** 等多种腐蚀/自然迁移场景兼容。 | ImageNet‑C, DomainNet 等 |
| **Online Continual Domain Adaptation for Semantic Image Segmentation Using Internal Representations** | - 只访问 **目标域**，源域特征通过 **Gaussian Mixture Model (GMM)** 近似；<br>- 通过 **共享嵌入空间** 最小化源‑target 分布距离。 | GTA5 → Cityscapes、SYNTHIA → Cityscapes |
| **DTBS**（同上） | - 采用 **双教师双向自训练**，在单阶段完成 **风格 + 照明** 双向适应；<br>- **Re‑weight EMA** 抑制确认偏差。 | Cityscapes → ACDC Night |

**共性**：针对 **测试时分布漂移**，均通过 **缓冲区或隐式分布对齐** 的方式在 **无需源数据** 的前提下实现在线适应。  
**差异**：Diversity‑aware Buffer 更关注 **时间相关性** 与 **样本多样性**；Online Continual 对 **语义分割** 的 **特征空间对齐** 提供了 GMM 近似；DTBS 则在 **夜间光照** 场景体现 **双教师结构的增益**。

---

### 六、无监督/持续异常检测与工业缺陷

| 论文 | 创新点 | 目标/数据 |
|------|--------|-----------|
| **Unsupervised Continual Anomaly Detection with Contrastively‑learned Prompt (UCAD)** | - **Continual Prompting Module (CPM)**：键‑提示‑知识记忆库，引导任务不变的 “异常” 预测；<br>- **Structure‑based Contrastive Learning (SCL)** 与 **Segment Anything Model (SAM)** 共同提升结构感知。 | 工业缺陷连续任务（公开基准） |
| **Exploring Hyperspectral Anomaly Detection with Human Vision: A Small Target Aware Detector (STAD)** | - 引入 **saliency map** 使特征更贴近 **人类视觉**；<br>- **小目标过滤器 (STF)** 抑制低置信度区域；<br>- **全连接 →卷积 知识蒸馏** 让模型轻量化，适配边缘设备。 | HAD100（HSI） |
| **Relating Events and Frames Based on Self‑Supervised Learning and Uncorrelated Conditioning for Unsupervised Domain Adaptation** | - **自监督 + 非相关条件** 的对抗学习，跨 **帧‑事件** 域对齐；<br>- 对 **高动态范围、快速运动** 场景的事件摄像头有效。 | 事件相机 → 帧相机（两基准） |

**共性**：通过 **对比学习 / 自监督** 与 **结构/视觉感知** 的结合，克服 **标签缺失** 与 **新缺陷出现** 的难题。  
**差异**：UCAD 把 **Prompt** 视作可随任务更新的记忆；STAD 将 **人类视觉 saliency** 纳入光谱异常检测流水线；事件‑帧适配方法提出 **uncorrelated conditioning**，专注 **跨传感器域** 转移。

---

### 七、医学影像的多模态对齐与轻量预训练

| 论文 | 方法特色 | 评测任务 |
|------|----------|----------|
| **AliFuse: Aligning and Fusing Multi‑modal Medical Data for Computer‑Aided Diagnosis** | - **Transformer‑based** 跨模态对齐：将 **图像**、**非结构化文本**、**结构化临床记录** 编码为 Vision / Language tokens；<br>- **Intramodal / Intermodal Attention** + **对比学习 + 重建** 双目标；<br>- 在 **Alzheimer 病** 多数据集上实现 SOTA。 | Alzheimer 病分类（5 数据集） |
| **Freeze the backbones: A Parameter‑Efficient Contrastive Approach to Robust Medical Vision‑Language Pre‑training** | - **Adaptor** 只训练轻量模块，保持 **Image / Text Encoder** 冻结；<br>- **对比学习** 跨模态；<br>- 在 **3** 医疗分割/分类任务上，仅使用 **1 %** 训练数据即可匹配全参数模型。 | 医学图像分类 / 分割（3 数据集） |
| **Distilling Local Texture Features for Colorectal Tissue Classification in Low Data Regimes** | - **KD‑CTCNet**：在 **少样本** 场景下通过 **局部纹理蒸馏** 提升特征；<br>- 采用 **distillation loss** 强化 CNN 对细粒度纹理的捕获。 | 结直肠组织多类分类（低数据） |

**共性**：聚焦 **多模态信息对齐** 与 **参数/数据高效利用**，分别从 **Transformer 对齐**、**Adaptor 冻结** 与 **纹理蒸馏** 三个角度展开。  
**差异**：AliFuse 侧重 **全模态统一表示**，适用于大规模多源临床数据；Freeze‑the‑backbones 更关注 **预训练成本与少量标注** 的实际需求；KD‑CTCNet 针对 **组织学显微镜** 场景的 **纹理细节**。

---

### 八、生成式模型（Diffusion / 文本‑图像）与多场景视频

| 论文 | 创新点 | 实验/数据 |
|------|--------|----------|
| **VideoStudio: Generating Consistent‑Content and Multi‑Scene Videos** | - 使用 **LLM** 生成多场景脚本；<br>- **实体描述 → 参考图像** 再喂入 **Diffusion**；<br>- 多场景 **内容一致性** 通过 **reference image 条件** 保障。 | 多场景视频基准（内部） |
| **ColorizeDiffusion: Adjustable Sketch Colorization with Reference Image and Text** | - 两种 **Image‑guided latent diffusion**（CLIP image token 版）；<br>- **文本加权** 实现 **零稿顺序** 调色；<br>- 解决 **reference 与 sketch 冲突** 的 “distribution problem”。 | 草图上色基准 |
| **Q‑Refine: A Perceptual Quality Refiner for AI‑Generated Image** | - 基于 **Human Visual System (HVS)** 的 **IQA** 指标引导 **质量感知** 微调；<br>- 三套 **自适应 pipeline** 对不同质量的 AIGI 进行不同幅度优化。 | 主流 T2I（Stable Diffusion 等） |
| **SSP: A Simple and Safe automatic Prompt engineering method towards realistic image synthesis on LVM** | - 通过 **相机描述**（如焦距、光圈）提升 **Prompt 安全性**；<br>- **最优相机匹配分类器** 自动为原始 Prompt 添加相机信息。 | 大规模 LVM 生成基准 |
| **Noise‑NeRF**（已在二节出现） | - 将 **可训练噪声** 用作 **信息隐藏**，兼顾渲染质量与隐写容量。 | 隐写基准 |

**共性**：大多数工作围绕 **Diffusion** 的 **条件化** 与 **跨模态引导**（文本、
