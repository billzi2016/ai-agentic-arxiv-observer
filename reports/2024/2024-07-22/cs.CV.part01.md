# 2024-07-22 · cs.CV · Part 1/1

> 论文数：98 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2024‑07‑22 计算机视觉（cs.CV）每日研究动态报告**  
（共 98 篇论文，约 30 k 字，全文中文，严格基于摘要撰写）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 方向 | 代表性论文 (标题) | 关键技术关键词 |
|------|------|-------------------|----------------|
| 1 | **医学影像与病理诊断** | FMDNN、X‑Recon、ThermalNeRF、FDiff‑Fusion、Multimodal Pathology FM、Knowledge‑enhanced KVQA | 多粒度特征、模糊逻辑、跨模态辐射场、GAN‑CT 重建、扩散‑分段、全尺度多模态预训练 |
| 2 | **跨模态/多模态生成与融合** | DiffX、SpotDiffusion、DriveDiTFit、ThermalNeRF、Open‑CD、SIGMA、DiffArtist | 布局‑驱动扩散、跨模态共享潜空间、光谱‑温度、变分自回归、变分自注意力、Sinkhorn 目标、结构‑外观双控制 |
| 3 | **自动驾驶感知与 3D 场景理解** | LiDAR‑Camera Dynamic Fusion、VectorFormer、MSSPlace、RoadPainter、Explore LiDAR‑Camera Fusion、3D‑GS Pose、Mamba‑based 3D 目标检测 | 动态域对齐、向量‑BEV、跨模态检索、中心线‑Transformer、3D Gaussian Splatting、可解释形状预测 |
| 4 | **视频理解、时序建模与长视频** | LongVideoBench、Chronologically Accurate Retrieval、CAR、Probing Fine‑grained Action, HAP‑VR、SLVideo、BiSP、Bidirectional Skip‑frame Prediction、LocoTrack | 长时序问答、时间顺序检索、动作‑语言对齐、细粒度动作基准、AP‑导向检索、异常检测时序、全对偶点追踪 |
| 5 | **大模型（LLM / VLM）在视觉任务中的应用** | DKA、Knowledge‑guided KVQA、Vision‑Transformer Robustness、In‑Context Learning for VLMs、Object‑Centric VQA Study、AdaCLIP、Craft、TTL、IEM、CLIP‑Replay | 知识分离、模糊特征、抗对抗训练、提示‑适配、跨模态对齐、零样本异常检测、跨模态对齐损失 |
| 6 | **自监督、少样本与高效表征** | Open‑CD Toolbox、LocoTrack、SWIN‑SF、ANR、SVD‑Directional Prior、Mamba‑Crack、Raw‑MSFA学习、Sparse‑Quantization、RADA、MILAN、MSSPlace | 变压器‑跨域、全对偶关联、注意力‑局部化、稀疏‑方向先验、Mamba 线性建模、原始光谱常数、可微量化 |
| 7 | **数据集与基准** | WTS、HaloQuest、FSboard、InLUT3D、LongVideoBench、Text2Place、WebRPG、PAV、PAV、MSSPlace、CARPLACE、WTS、HaloQuest | 行人‑中心视频、视觉‑幻觉、手语指拼、室内点云、千小时长视频、文本‑布局、Web 视觉呈现、个性化头像 |
| 8 | **训练效率与低成本** | Stretching Each Dollar、Fast Diffusion Training、AutoAD‑Zero、Fast Adversarial Training (ETA)、Test‑Time Low‑Rank Adaptation、Mask‑based Diffusion Training | 微预算大模型、遮挡‑稀疏、零样本音频描述、动态标注、低秩自适应、掩码‑加速训练 |
| 9 | **鲁棒性、对抗与安全** | Toward Robust ViT、Retrieval Latent Defending、Adversarial Transfer (S⁴ST)、Test‑Time Low‑Rank Adaptation、Craft、AdaCLIP、MM‑SFR、FADE‑Fusion、RADA | 掩码‑自适应、负反馈检索、尺度‑转换、低秩适配、跨模态提示、异常检测、特征‑量化、分层学习 |
| 10 | **新颖表征与渲染** | ThermalNeRF、3D‑Gaussian Splatting enhancement、Surface‑guided 6‑DoF pose (6DGS)、VectorFormer、SIGMA、ANR、Mamba‑Crack、CarFormer | 多光谱辐射场、Gaussian 体素、光束‑ELlicell、向量‑BEV、Sinkhorn‑聚类、Attention‑局部化、对象‑中心化、插槽‑注意力 |

> **总体趋势**：  
> 1. **跨模态融合** 与 **多光谱/热成像** 继续向 **统一辐射场**（ThermalNeRF、Multimodal Radiance）发展。  
> 2. **大模型+提示** 在 **医学/异常检测/视觉问答** 场景变得常态化（DKA、AdaCLIP、Craft、TTL）。  
> 3. **高效训练** 与 **低成本生成** 成为热点，尤其在 **Diffusion** 系列中出现 “微预算训练” 与 **遮挡‑稀疏** 策略。  
> 4. **视频时序** 的 **细粒度** 与 **长程** 理解需求激增，带动 **LongVideoBench、CAR、BiSP** 等基准与方法快速迭代。  
> 5. **自动驾驶** 从 **多模态融合**（LiDAR‑Camera 动态对齐）转向 **高分辨率向量表示**（VectorFormer）以及 **全局‑局部对齐**（MSSPlace）。

---

## Ⅱ. 代表性工作详细解读  

### 1. 医学影像与病理诊断  

| 编号 | 论文 | 任务/应用 | 方法核心 | 创新点 | 实验/数据 |
|------|------|-----------|----------|--------|-----------|
| **[1]** | **FMDNN: A Fuzzy‑guided Multi‑granular Deep Neural Network for Histopathological Image Classification** | 组织学图像分类（癌症早筛） | 多粒度（粗/中/细）特征提取 + 模糊交叉注意 → 通用模糊特征 → 编码器传播 | 首次把病理学的多层级显微镜放大视角映射为 **三层粒度**，并使用 **模糊隶属函数** 消除冗余信息；模糊引导的跨注意力提升解释性 | 在多公开病理数据集上显著超越常见基线（准确率提升 3‑5%） |
| **[11]** | **X‑Recon: Learning‑based Patient‑specific High‑Resolution CT Reconstruction from Orthogonal X‑Ray Images** | 用两张正侧胸片重建稀疏 CT（气胸定量） | GAN‑框架；生成器含多尺度融合渲染模块，判别器使用 3D 坐标卷积；加入投影空间变换器实现多角投影损失 | 首创 **零标注气胸分割 PTX‑Seg** 与高分辨率 CT 重建的 **端到端** 方案；对比度、切片厚度显著降低 | 在大规模胸片‑CT 数据集上 PSNR/SSIM 均创纪录；PTX‑Seg 在肺部分割上达到 >95% IoU |
| **[12]** | **A Multimodal Knowledge‑enhanced Whole‑slide Pathology Foundation Model** | 病理全切片通用特征学习 | 同时引入 **切片图像、病理报告、基因表达** 三模态；提出 **mSTAR**（多模态自监督预训练）实现全切片上下文注入 | 首次在 *Patch → Whole‑slide* 预训练中加入 **基因表达** 与 **自然语言报告**，并通过 **跨模态自监督对齐** 让补丁嵌入携带全局信息 | 在 7 大类、97 项任务的跨癌种基准上全线领先（平均提升 4‑6%） |
| **[13]** | **Sparse Differential Directionality (SDD) for Infrared Small Target Detection** | 红外小目标检测（搜索‑跟踪） | Tucker 分解 → 产生 **方向微分图** 与 **时间差分矩阵**；引入 **混合稀疏约束 + 目标显著性一致性**；PAM 求解 | 结合 **方向先验** 与 **稀疏**，在目标与复杂背景间实现更强区分；显著性一致性提升目标可视化 | 与 10 种 SOTA 方法相比，在真实红外数据集上 AP 提升 8‑12% |
| **[15]** | **Attention Beats Linear for Fast Implicit Neural Representation Generation** | 快速生成隐式神经表示（INR） | **Attention‑based Localized INR (ANR)**：局部注意层 + 全局 MLP；Transformer‑like Hyper‑Network 编码实例向量 | 通过 **局部注意** 解决 MLP 对高频/不连续信号收敛慢、参数冗余的问题；实现 **变分坐标** 消除别名 | 在 CelebA 上 PSNR 提升 10 dB（37.95 → 47.25），推理速度提升 2‑3× |
| **[33]** | **FDiff‑Fusion: Denoising Diffusion Fusion Network for 3D Medical Image Segmentation** | 3D 医学分割（BRATS、BTCV） | 将 **Diffusion U‑Net** 与 **模糊学习** 融合；采用 **模糊特征融合** 处理分割边界不确定性 | 首次把 **模糊学习** 与 **扩散分割** 结合，显著提升 Dice 与 HD95 | 在 BRATS‑2020、BTCV 数据集上 Dice 增长 2‑4%，HD95 降低约 10% |
| **[35]** | **Synthetic Image Learning: Preserving Performance and Preventing Membership Inference Attacks** | 合成数据训练医学分类模型（防隐私泄露） | **Knowledge Recycling (KR)**：生成‑蒸馏 + 软标签循环；针对 6 大医学图像数据集 | 通过 **生成‑蒸馏** 提升合成图像质量，实现训练后模型几乎 **免遭 Membership Inference** | 在 6 个医学数据集上，合成‑训练模型的准确率逼近真实‑训练模型（差距 <1%），攻击成功率 <0.5% |
| **[60]** | **Harmonizing Flows: Leveraging Normalizing Flows for Unsupervised and Source‑free MRI Harmonization** | 跨站点 MRI 归一化（成人/新生儿） | ① 用 Flow 捕获源域分布；② 轻量化 Harmonizer 通过 **投影对齐** 重建；③ 推理阶段仅微调 Harmonizer | **无监督、无源数据、任务无关** 的统一框架，兼容分割、年龄预测等下游任务 | 在多站点 MR 脑部分割、年龄估计上均超过现有方法 3‑6%（Dice、MAE） |
| **[61]** | **GFE‑Mamba: Mamba‑based AD Multi‑modal Progression Assessment via Generative Feature Extraction from MCI** | 预测 MCI → AD 进展（MRI + PET + 临床） | **Mamba 主干** + **Pixel‑level Bi‑Cross Attention** 融合 MRI 与 PET；生成特征提取器补全缺失 PET 信息 | 首次利用 **Mamba 线性时序建模** 与 **跨模态特征生成** 处理多源医学数据稀缺 | 在 ADNI 数据集上，预测 AUC 提升 2‑4% 超越多模态 SOTA |

> **趋势解读**：  
> - **多粒度/多模态** 成为病理、放射学图像的共识（FMDNN、mSTAR）。  
> - **模糊/概率** 表征（模糊交叉注意、模糊学习、Diffusion‑模糊）被用于缓解医学图像的噪声与标注不确定性。  
> - **合成/隐私保护** 方向（Synthetic Image Learning、KR）出现，说明医学 AI 正在兼顾性能与合规。  

---

### 2. 跨模态生成、布局‑驱动与多光谱渲染  

| 编号 | 论文 | 生成目标 | 关键技术 | 创新点 | 实验/数据 |
|------|------|----------|----------|--------|-----------|
| **[5]** | **ThermalNeRF: Thermal Radiance Fields** | 从 **RGB + LWIR** 双光谱图像恢复 3D 场景 | **多光谱 Radiance Field**；相机标定 + 多光谱渲染 | 首次在 **同一网络** 中统一可见光与热红外的射线场；实现热超分辨率、遮挡去除 | 手持热相机采集的真实 RGB/LWIR 数据集演示，视觉‑热一致性提升 30% |
| **[31]** | **DiffX: Guide Your Layout to Cross‑Modal Generative Modeling** | 布局‑驱动 **RGB+X**（热、深度、宽频）图像生成 | **Joint‑Modality Embedder (JME)** + **Gated Attention**；在 **模态共享潜空间** 中执行 diffusion | 首个 **布局 + 文本** 双条件的跨模态扩散框架；支持 **RGB+X+Y(+Z)** 多模态扩展 | 在 FLIR、MFNet、COME15K 上实现高保真跨模态图像，FID 相比基线下降 15% |
| **[34]** | **SpotDiffusion: A Fast Approach For Seamless Panorama Generation Over Time** | 高分辨率全景图（时序） | **非重叠窗口滑动** 替代多重重叠采样；仅在 **时间步** 纠正 seam | 通过 **时间窗口交叉校正** 大幅减少生成步骤（约 40%） | 与 MultiDiffusion、SyncDiffusion 比，PSNR/SSIM 提升 0.3‑0.5，推理时间降低 2‑3× |
| **[76]** | **Stretching Each Dollar: Diffusion Training from Scratch on a Micro‑Budget** | 低成本训练大规模 T2I 扩散模型 | **75% 随机遮挡** + **Deferred Masking**；Mixture‑of‑Experts + 合成图像 | 用 **37 M** 图像（真实+合成）在 **\$1.9k** 训练出 **1.16B** 参数稀疏 Transformer，FID=12.7（COCO） | 与 Stable Diffusion、SOTA 低成本模型对比，成本降低 118×、14× |
| **[82]** | **DiffArtist: Towards Structure and Appearance Controllable Image Stylization** | 同时控制 **结构** 与 **
