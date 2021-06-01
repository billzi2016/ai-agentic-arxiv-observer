# 2021-05-31 · cs.CV · Part 1/1

> 论文数：44 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2021‑05‑31 cs.CV 每日研究动态报告  
**报告对象**：计算机视觉（Computer Vision, cs.CV）方向的最新学术动向  
**数据来源**：当天 arXiv 上发表的 44 篇论文的标题与摘要  

---  

## 一、整体概览  

本日的 44 篇论文横跨 **多模态感知、生成模型、时序身份识别、Transformer 与轻量化网络、可解释性与安全、3D 重建与表示、医学影像 AI、边缘设备与模型压缩** 等多个热点。  
从技术层面看，**“多模态融合+3D几何约束”**、**“全 Transformer 架构的端到端学习”**、**“对抗鲁棒性与可解释性并重”**、以及 **“长时序、跨域、跨季节的身份识别”** 是最为活跃的方向；在应用层面，**AR/VR、自动驾驶、智能安防、医学预后预测、艺术检索** 等场景正在被新模型快速落地。

以下按照研究热点划分子章节展开，并在每个子章节中**先概括共性思路，再逐篇阐述核心贡献、方法细节、实验数据与应用场景**，力求让非专业读者也能把握每篇工作的“要点+价值”。

---

## 二、热点方向与代表性工作  

### 1. 多模态感知与3D几何约束（AR/VR、自动驾驶、机器人）  
| 编号 | 论文标题 | 关键技术 | 主要贡献 | 实验/数据集 |
|------|----------|----------|----------|-------------|
| **[2]** | *Know Your Surroundings: Panoramic Multi-Object Tracking by Multimodality Collaboration* | 融合 2D 全景图像 + 3D 点云 | 提出 **MMPAT** 四模块系统：全景检测 → 多模态特征融合 → 数据关联 → 轨迹推断，实现 15.7 AP、8.5 MOTA 的大幅提升（JRDB） | JRDB |
| **[4]** | *Training Domain‑invariant Object Detector Faster with Feature Replay and Slow Learner* | 目标检测 + 域不变特征映射（NDFT） | 引入 **Feature Replay** 与 **Slow Learner** 加速 NDFT（31 h→3 h）并保持性能（UAVDT） | UAVDT |
| **[6]** | *Transferable Sparse Adversarial Attack* | 稀疏对抗攻击（ℓ₀） | 生成器把扰动拆分为 **幅度** 与 **位置** 两部分，加入随机量化，实现 **700×** 推理加速、转移性显著提升 | 多个目标模型 |
| **[10]** | *A Study On the Effects of Pre‑processing On Spatio‑temporal Action Recognition Using Spiking Neural Networks Trained with STDP* | SNN + STDP + 视频动作识别 | 探索 **时序特征提取 → 延迟编码 → 早/晚融合** 三类预处理对 SNN 动作识别的影响，阐明运动信息在 SNN 中的捕获方式 | 多个动作数据集 |
| **[11]** | *Bio‑inspired visual attention for silicon retinas based on spiking neural networks applied to pattern classification* | 事件相机 + SNN + 视觉注意模型 | 将 **生物学注意机制** 融入事件视频分类，展示基于 SNN 的注意模块在 **硅视网膜** 上的可行性 | 事件视频案例 |
| **[12]** | *A Protection Method of Trained CNN Model with Secret Key from Unauthorized Access* | 模型保护、密钥驱动的图像变换 | 通过 **像素置乱、正负变换、FFX 加密** 三类块级变换生成 **可学习的加密图像**，在密钥错误时模型准确率骤降，且无额外网络开销 | CIFAR、ImageNet |
| **[24]** | *VidFace: A Full‑Transformer Solver for Video Face Hallucination with Unaligned Tiny Snapshots* | 完全 Transformer + 多帧人脸超分 | 端到端 **VidFace** 同时建模 **空间‑时间对齐** 与 **面部先验**（循环位置嵌入），在 **VoxCeleb2‑derived** 数据集上超越已有方法 | VoxCeleb2‑derived |
| **[26]** | *Urban Traffic Surveillance (UTS): A fully probabilistic 3D tracking approach based on 2D detections* | 单摄像头 3D 轨迹 + Unscented Kalman Filter | 基于 **YOLOv3** 的 2D 检测 + 类别‑特定几何先验 → **3D 包围盒 + 运动模型**，在 CARLA 合成数据上实现实时运行 | CARLA 合成 + 实际监控片段 |
| **[27]** | *MAOMaps: A Photo‑Realistic Benchmark For vSLAM and Map Merging Quality Assessment* | vSLAM 基准、地图合并评估 | 提供 **高真实感渲染** 的图像序列、位姿与地图真值，配套 **对应匹配算法**（考虑 SLAM 上下文）并开源 ROS 包 | 开源数据集 |
| **[30]** | *Not All Images are Worth 16×16 Words: Dynamic Transformers for Efficient Image Recognition* | 动态 Token 数目 + 级联 Transformer | **Cascade‑Dynamic‑ViT** 根据输入难度自适应开启更细粒度的 token，配合 **特征/关系复用**，在 ImageNet、CIFAR‑10/100 上实现 **计算量‑准确率两全** 的提升 | ImageNet、CIFAR‑10/100 |
| **[34]** | *Analogous to Evolutionary Algorithm: Designing a Unified Sequence Model* | Evolutionary‑Algorithm‑Inspired Transformer（EAT） | 将 **进化算法的局部种群** 类比到 Transformer，加入 **空间填充曲线** 将图像序列化，统一多模态任务的 **任务头**，在 ImageNet 与 Text‑Image 检索上取得 SOTA | ImageNet、CSS |
| **[37]** | *MSG‑Transformer: Exchanging Local Spatial Information by Manipulating Messenger Tokens* | **Messenger Token** 机制 + 多尺度 Transformer | 每个局部区域引入 **MSG token** 负责跨区域信息交换，显著降低全局注意力成本，兼顾 GPU / CPU 加速，在分类 & 检测上均取得竞争性结果 | 多个视觉基准 |
| **[38]** | *SegFormer: Simple and Efficient Design for Semantic Segmentation with Transformers* | Hierarchical Transformer Encoder + MLP Decoder | 省去位置编码、使用 **多尺度特征 + 轻量 MLP 解码**，在 ADE20K、Cityscapes 上分别达到 **50.3 % mIoU (B4)** 与 **84.0 % mIoU (B5)**，模型体积仅 1/5 仍领先 | ADE20K、Cityscapes |

**共性与趋势**  
- **多模态融合**：[2] 将全景RGB 与稀疏点云相结合；[24] 通过 Transformer 跨帧对齐；[34] 用统一序列模型处理视觉+语言。  
- **几何先验+深度学习**：3D 动态（[1]、[20]）或 3D 包围盒（[26]）在提升真实性或空间一致性方面已成为标准做法。  
- **全 Transformer 端到端**：从图像分类、检测到 SLAM、超分辨率，大量工作（[30],[34],[37],[38]）尝试以 **统一、轻量的 Transformer** 取代传统 CNN+专用头。  
- **安全‑隐私**：对抗稀疏攻击的可转移性（[6]），模型密钥保护（[12]），以及对抗鲁棒性的自适应特征对齐（[36]），显示业界对 **模型安全** 越来越关注。  

---

### 2. 人脸/人体生成与合成（AR/VR、娱乐、数字人）  
| 编号 | 论文标题 | 关键技术 | 贡献亮点 |
|------|----------|----------|----------|
| **[1]** | *Image‑to‑Video Generation via 3D Facial Dynamics* | 3D 动态预测 → 稀疏纹理映射 | **FaceAnime** 利用 **3D 表情‑姿态动力学** 生成高保真、身份保持的人脸视频，可用于 **AR/VR、视频重定位** |
| **[9]** | *Controllable Person Image Synthesis with Spatially‑Adaptive Warped Normalization* | SAWN（Flow‑驱动的归一化）+Self‑Training Part Replacement | 通过 **流场‑调制** 对齐局部纹理，实现 **姿态 + 服装** 双向控制，显著提升 DeepFashion 上的姿态/纹理迁移质量 |
| **[17]** | *Scene‑aware Generative Network for Human Motion Synthesis* | 场景‑条件 GAN + 轨迹‑姿态双分布 | 将 **场景信息** 融入运动生成，统一 **位置轨迹** 与 **姿态动态**，在合成/真实数据集上展示更具环境一致性的动作 |
| **[20]** | *Learning Free‑Form Deformation for 3D Face Reconstruction from In‑The‑Wild Images* | FFD（Free‑Form Deformation）+ 3DMM 替代 | 用 **基于控制点的FFD** 替代线性 3DMM，提供 **可解释、可编辑** 的几何参数，达到了与 SOTA 相当的重建精度 |
| **[24]** | *VidFace*（已在多模态章节提及） | 完全 Transformer + 多帧对齐 | 通过 **全 Transformer** 同时处理对齐与超分辨，解决 **未对齐、极小分辨率** 的人脸视频超分任务 |
| **[1]** 与 **[20]** 均在 **3D 几何约束** 的指导下提升生成真实性；[9] 与 **SAWN** 则侧重 **局部纹理‑姿态对齐**，适用于服装换装与虚拟试衣；[17] 将 **场景因素** 纳入生成，使得合成动作更适用于 **虚拟现实、游戏** 等交互场景。 |

---

### 3. 长时序/跨域身份识别（Re‑ID、跨季节、跨摄像头）  
| 编号 | 论文标题 | 数据集/规模 | 关键点 |
|------|----------|-------------|--------|
| **[3]** | *DeepChange: A Large Long‑Term Person Re‑Identification Benchmark with Clothes Change* | 1 121 人，17 摄像头，12 个月，178 k+ 边框 | 首个 **跨季节、跨服装** 大规模数据集；提出 **多模态融合**（视觉+时间）提升跨衣识别 |
| **[31]** | *Large‑Scale Spatio‑Temporal Person Re‑identification: Algorithms and Benchmark* | 10 862 身份，228 k+ 图像，跨城市/国家、跨时间 | **LaST** 数据集覆盖 **全球跨度、全天候、季节**；提供基准、并示范 **预训练迁移** 能提升现有短时 Re‑ID |
| **[14]** | *SN‑Graph: a Minimalist 3D Object Representation for Classification* | ModelNet40 | 将 **SDF 抽取的内部球体** 组装成 **图结构**，在节点稀疏/任意旋转下仍保持高分类精度，提示 3D 表示在身份识别中可进一步探索 |
| **[32]** | *SDNet: multi‑branch for single image deraining using swin*（虽为去雨，却展示了 Swin‑Transformer 在单图像细粒度任务的潜力） | 自建 Rain3000 + 公开 Rain100L/100H | Swin‑Transformer 的 **全局特征** 与 **局部分支** 融合，为 **跨场景、跨光照** 的视觉任务提供新思路 |
| **[18]** | *Bounded Logit Attention: Learning to explain image classifiers* | ImageNet、CIFAR‑10 等 | 通过 **BLA** 进行实例级特征子集选择，可解释性提升为后续 **身份识别结果审计** 提供工具 |

**共性**：  
- **数据规模与多样性**是突破跨季节、跨服装 Re‑ID 的关键，**DeepChange** 与 **LaST** 为社区提供了第一批真实大规模基准。  
- **多模态 / 时间序列建模**（例如在 DeepChange 中的时间特征融合）是提升跨域鲁棒性的核心。  
- **轻量图结构**（SN‑Graph）或 **Transformer**（Swin）展示了在 **3D/高维特征** 上更灵活的表达能力。  

---

### 4. 轻量化、加速与结构化剪枝（边缘计算、移动端）  
| 编号 | 论文标题 | 方法核心 | 主要实验 |
|------|----------|----------|----------|
| **[5]** | *1xN Pattern for Pruning Convolutional Neural Networks* | **1×N** 块式剪枝 + Filter 重排 | 在 MobileNet‑V2（50% 剪枝、N=4）上提升 3% Top‑1，Cortex‑A7 上推理时间下降 56 ms |
| **[16]** | *RED: Looking for Redundancies for Data‑Free Structured Compression of Deep Neural Networks* | **自适应哈希 + 冗余神经元合并 + 不均匀深度分离** | 在多数据集上接近数据驱动剪枝的性能，且无需任何训练数据 |
| **[36]** | *Adaptive Feature Alignment for Adversarial Training* | **双 BN + 可学习融合权重** 自动对齐不同攻击强度特征 | 在 CIFAR‑10 / SVHN / tiny‑ImageNet 上在保持标准精度的前提下显著提升鲁棒性 |
| **[39]** | *Continual 3D Convolutional Neural Networks for Real‑time Processing of Videos* | **帧级连续计算** 替代滑窗式 3D‑CNN，重用前一帧卷积结果 | 在 Kinetics‑400、Charades 上 **12‑15× FLOPs** 减少、精度提升 2‑4% |

**趋势**：  
- **结构化剪枝** 正从 **基于稀疏性**（[5]）向 **基于冗余发现**（[16]）迁移，目标是 **无数据**（data‑free）或 **极低成本** 的部署。  
- **连续计算**（[39]）与 **自适应特征对齐**（[36]）展示了 **在保持准确率的同时，大幅降低硬件开销** 的思路。  

---

### 5. 可解释性、对抗安全与公平性（AI 伦理）  
| 编号 | 论文标题 | 研究焦点 |
|------|----------|----------|
| **[6]** | *Transferable Sparse Adversarial Attack* | 稀疏对抗攻击的 **转移性** 与 **高效生成** |
| **[18]** | *Bounded Logit Attention* | 可变大小的 **实例级解释子集**，对比 L2X，兼容迁移学习 |
| **[23]** | *The
