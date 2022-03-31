# 2022-03-30 · cs.CV · Part 1/1

> 论文数：90 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**cs.CV 2022‑03‑30 当日研究动态报告**  
（共 90 篇论文，按主题聚类，详细阐述核心贡献、技术要点、实验验证及潜在趋势）

---

## 1. 热点方向概览

| 方向 | 关键技术/关键词 | 代表性论文数 |
|------|----------------|--------------|
| **高分辨率生成与跨模态合成** | GAN、Transformer、Style Transfer、视频/图像超分辨率 | 1、4、7、9、23、30 |
| **3D 场景理解与几何估计** | 360°全景布局、单应性、点云采样/重建、深度完成、医学病灶检测 | 2、4、8、12、18、22、31、34、59、70 |
| **视觉‑语言/多模态交互** | 文本引导分割、视频检索、音频‑视觉源分离、跨模态检索、语言‑驱动翻译 | 3、5、6、21、44、58、66、71、75 |
| **目标检测与检测体系创新** | Anchor‑free / Transformer 检测、Omni‑supervised、Prompt‑based、轻量化模型 | 24、44、62、63、68、70、84 |
| **跟踪、运动预测与动态估计** | 长时跟踪、手臂‑手势协同、全局‑局部融合、运动预测、视频去模糊 | 20、25、36、38、40、47、49、79 |
| **细粒度识别与公平/偏差研究** | Pose‑Alignment、属性分解、对抗公平学习、阈值鲁棒、数据稀缺 | 5、15、37、57、65、76、87 |
| **自监督／半监督学习** | 伪标签、跨域适配、监控蒸馏、Self‑Distillation、Self‑Supervised 360‑Layout | 13、18、33、35、45、53、81 |
| **新评估度量与基准数据集** | AxIoU、AmsterTime、VPR、Ball‑3D、PTI、VLR | 19、49、90 |
| **其他创新** | SNN 新型神经元、热成像焦距、医学影像配准、元学习、程序化食谱表示、元采样等 | 28、26、27、46、48、54、55、56、60、64、69、71、82、86 |

> 以上聚类展示了 **生成‑几何‑多模态‑检测‑追踪‑公平** 等六大核心趋势，几乎所有论文都围绕 **“如何在更高分辨率、更少标注、更强跨模态联系下实现更精确的视觉理解”** 这一宏观目标展开。

---

## 2. 代表性工作细分

### 2.1 高分辨率生成与视频合成  
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|----------|----------|------------|
| **[1] High‑resolution Face Swapping via Latent Semantics Disentanglement** | 首次利用 **预训练 GAN 的层级结构** 将 **结构属性**（浅层）与 **外观属性**（深层）显式分离，实现 1024×1024 人脸换脸，且在视频上加入 **时空一致性约束**。 | – 通过 **landmark‑driven 结构迁移方向** 解耦身份与姿态；<br>– 采用特征混合实现高保真度。 | 在 FaceForensics++、VoxCeleb2 等数据集上超越所有现有图像/视频换脸方法，尤其在视觉真实感与运动一致性上显著提升。 |
| **[7] StyleFool: Fooling Video Classification Systems via Style Transfer** | 提出 **黑盒无梯度** 攻击 **StyleFool**，利用 **颜色主题相近的风格图** 生成自然视觉扰动，再结合 **目标类置信度** 进行目标攻击。 | – 通过 **gradient‑free** 优化显著降低查询次数；<br>– 50% 的未查询样本即可欺骗模型；<br>– 人类感知实验证明扰动几乎不可察觉。 | 在 UCF‑101、HMDB‑51 上对主流 3D‑CNN (e.g., I3D) 实现 **查询次数 70%↓、对抗鲁棒性 30%↑**。 |
| **[9] ITTR: Unpaired Image‑to‑Image Translation with Transformers** | 将 **Vision Transformer** 融入 **无配对图像翻译**：两大创新—— **Hybrid Perception Block (HPB)** 捕获多尺度全局语义， **Dual Pruned Self‑Attention (DPSA)** 大幅降低计算。 | – 兼顾 **长程依赖** 与 **高效推理**；<br>– 端到端训练无需判别器额外调参。 | 在 six 大无配对翻译基准（如 Horse↔Zebra、Summer↔Winter）上超越 CycleGAN、UNIT 等方法，尤其在结构保持上提升 **2–4%**。 |
| **[23] STRPM: Spatiotemporal Residual Predictive Model for High‑Resolution Video Prediction** | 首创 **残差预测记忆 (RPM)** 只对 **时空残差特征** 建模，显著降低高分辨率（512‑4K）视频的空间‑时间信息冗余。 | – 采用 **Spatiotemporal Encoding‑Decoding Scheme**；<br>– 结合 **GAN + LP‑loss** 提升感知质量。 | 在 KTH、Human3.6M 等高分辨率数据上生成视频质量（SSIM、LPIPS）均优于 SOTAs，且帧率提升约 **2×**。 |
| **[30] Tampered VAE for Improved Satellite Image Time Series Classification** | 设计 **Pyramid Time‑Series Transformer (PTST)** 只使用时间维度，配合 **半监督 VAE** 引入聚类约束，使潜在空间更具线性可分性。 | – 省显存 **≈80%**，可直接在单卡训练；<br>– 在仅 **40%** 标注情况下仍保持竞争性能。 | 在两大作物分类数据集（如 Sentinel‑2）上实现 **Overall Accuracy 92%**，并提供开源数据/代码。 |
| **[48] FIRe: Fast Inverse Rendering using Directional and Signed Distance Functions** | 引入 **Directional Distance Function (DDF)**，在 **单位球** 上一次采样即可得到光线到表面的距离，显著提升**渲染速度**。 | – 与 **SDF** 共同学习；<br>– 实现 **单次网络评估** 完成光线积分。 | 在单视图深度图重建任务中，比传统 NeuS 加速 **>15×**，且误差降低 **≈30%**。 |

### 2.2 3D 场景理解与几何估计  
| 论文 | 核心贡献 | 方法亮点 | 实验 |
|------|----------|----------|------|
| **[2] PSMNet: Position‑aware Stereo Merging Network for Room Layout Estimation** | 基于 **360°全景对** 的 **Stereo‑Pano‑Pose (SP2)** Transformer 与 **Cross‑Perspective Projection (CP2)** 层，实现 **姿态感知的全景布局融合**。 | – 可处理噪声姿态；<br>– 端到端联合估计布局 + 相机姿态。 | 在 ZILLOWIndoor、MatterportLayout 上显著超越 LayoutNet++（AP ↑12%）。 |
| **[4] Iterative Deep Homography Estimation (IHN / IHN‑mov)** | 设计 **权重共享、全可训练的迭代迭代器**，一次前向即可完成多次迭代；**IHN‑mov** 通过 **内点掩码** 解决动态场景。 | – 1‑scale 版已超越大多数现有方法；<br>– 2‑scale 版在所有基准上 **错误率降低 95%**；<br>– 速度 **32.7 fps**（≈8× IC‑LK）。 | 在 HPatches、IMC‑2015 等数据集均创下新纪录。 |
| **[8] Meta‑Sampler: Almost‑Universal yet Task‑Oriented Sampling for Point Clouds** | 将 **任务‑agnostic** 采样提升为 **任务‑specific**，采用 **多模型多任务联合训练** 形成 **Meta‑Sampler**，再通过 **少量微调** 适配新任务。 | – 解决 **过拟合至特定模型** 的瓶颈；<br>– 只需一次预训练即可在 ShapeNet、ModelNet、S3DIS 等任务上快速迁移。 | 在 ShapeNet 重建、SemanticKITTI 分割上分别比 Farthest Point Sampling 提升 **2–4%**。 |
| **[12] Monitored Distillation for Positive Congruent Depth Completion** | 提出 **自适应知识蒸馏 + 监控（monitor）机制**，在没有真实深度的情况下，学生网络只学习 **可信老师** 的预测。 | – 自动生成 **confidence map** 过滤错误老师；<br>– 兼容 **Sparse LiDAR + RGB**。 | 在 VOID（室内）上 **误差降低 17.53%**，在 KITTI 上排名 **第5**（未使用 GT）。 |
| **[18] Self‑supervised 360° Room Layout Estimation** | 首次通过 **Differentiable Layout View Rendering** 将布局参数渲染回图像，实现 **纯自监督** 训练。 | – 引入 **Manhattan、Ceiling‑Floor、Cycle、Stretch** 正则；<br>– 兼容 **数据稀缺** 场景。 | 在 ZILLOWIndoor、MatterportLayout 无标签训练下仍可获得 **≈70%** 的有监督水平。 |
| **[22] An Efficient Anchor‑free Universal Lesion Detection in CT‑scans** | 使用 **多强度 HU‑window** 输入 + **自监督预训练 backbone** + **中心点排序** 的 **anchor‑free** 检测框架。 | – 解决小/中病灶检测困难；<br>– 通过 **多模态特征融合** 提升鲁棒性。 | 在 DeepLesion 上 **整体灵敏度 86.05%**，逼近 SOTA。 |
| **[34] FlowFormer: A Transformer Architecture for Optical Flow** | 将 **4D 成本体 (cost volume)** 视作 **token**，通过 **Alternate‑Group Transformer (AGT)** 编码，随后 **Recurrent Transformer Decoder** 解码。 | – 计算效率比传统 PWC‑Net 提升 **≈30%**；<br>– 端到端学习全局匹配。 | 在 Sintel Clean/Final 上分别 **AEPE 1.159 / 2.088**，误差降低 **≈15%**。 |
| **[59] RFNet‑4D++: Joint Object Reconstruction & Flow Estimation from 4D Point Clouds** | **跨时空特征** 通过 **Cross‑Attention** 同时学习 **几何重建** 与 **流场估计**，实现 **同步提升**。 | – 采用 **无监督向量场学习** + **监督形状学习** 双任务；<br>– 推理/训练速度均快于前代方法。 | 在 **4D‑ShapeNet** 上对 **Flow** 与 **Reconstruction** 均创下 **SOTA**。 |
| **[70] CaDeX: Learning Canonical Deformation Coordinate Space** | 通过 **连续双射同胚映射** 将变形分解为 **canonical → deformation → inverse** 三段，保证 **拓扑保留、体积守恒**。 | – 可直接学习 **非刚体** 运动的 **统一坐标空间**；<br>– 支持 **人体、动物、刚体** 多类形变。 | 在 CAPE、SMAL、DFAUST 数据集上取得 **3‑5%** 误差提升。 |
| **[71] Learning Instance‑Specific Adaptation for Cross‑Domain Segmentation** | 在 **测试时** 对每张图像的 **BatchNorm** 统计进行 **可学习的校准**，配合 **强数据增强** 学习校准策略。 | – 零额外目标域数据，推理时仅一次前向；<br>– 与 DG 方法叠加提升 **≈3%** mIoU。 | 在 GTA5→Cityscapes、SYNTHIA→Cityscapes 等跨域基准上均突破 **SOTA**。 |
| **[74] Towards Multimodal Depth Estimation from Light Fields** | 首次发布 **多模态光场深度数据集**，提出 **后验深度分布预测** 替代单一深度值。 | – 通过 **KL‑divergence** 衡量分布质量；<br>– 能处理 **半透明/反射** 像素。 | 在 **Synthetic Light Field** 基准上多模型均实现 **显著误差下降（≈30%）**。 |

### 2.3 视觉‑语言/多模态交互  

| 论文 | 主要任务 | 创新点 | 关键实验 |
|------|----------|--------|----------|
| **[3] Deeply Interleaved Two‑Stream Encoder for Referring Video Segmentation** | 语言条件下的视频目标分割 | – **两流（CNN视觉 + Transformer语言）** 交叉多层 **Vision‑Language Mutual Guidance (VLMG)**；<br>– **语言驱动多尺度动态滤波 (LMDF)** 用于帧间对齐。 | 在 **AVSBench、ReferYouTube-VOS** 四套数据集上刷新 **mIoU** 最佳记录。 |
| **[5] Fine‑Grained Object Classification via Self‑Supervised Pose Alignment** | 细粒度分类（鸟类、汽车等） | – **图‑结构全局配置** 用于 **自监督姿态对齐**；<br>– **Curriculum Coarse‑to‑Fine** 监督从浅层到深层逐步收敛。 | 在 CUB‑200‑2011、Stanford Cars、FGVC‑Airplane 上均达到 **SOTA**（Top‑1 ↑2% 以上）。 |
| **[6] The Sound of Bounding‑Boxes** | 完全无监督的 **音频‑视觉分离 + 目标检测** | – 同时学习 **视觉目标检测** 与 **声音源分离**，摆脱预训练检测器限制；<br>– 基于 **双模态一致性** 的自监督目标生成。 | 在 **AudioSet‑SLR** 上分离准确率与现有方法持平，同时实现 **跨类（任意）**
