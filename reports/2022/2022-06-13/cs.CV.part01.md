# 2022-06-13 · cs.CV · Part 1/1

> 论文数：54 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑06‑13 计算机视觉（cs.CV）每日研究动态报告**  
*共 54 篇论文，覆盖 3D 重建、模型效率、医学影像、鲁棒性与泛化、自监督学习、跨模态、机器人感知、检测与分割、以及新基准等多个热点。下面按照技术方向进行系统梳理，先概述共性趋势，再逐篇列出核心贡献、方法要点、实验场景与亮点。*

---

## 一、热点方向概览

| 方向 | 代表性主题 | 主要技术趋势 |
|------|------------|--------------|
| **3D 重建与几何感知** | SfM、点云特征、NeRF / Neural Surface、光场 SR、点云匹配 | ① 引入 **高层空间上下文**（track‑community）缓解结构歧义；② 通过 **线性关键点 (LinK3D)** 与 **MLP‑3D** 提升 LiDAR/视频特征效率；③ 结合 **视角 + 光圈**（AR‑NeRF）实现无监督深度+散焦学习；④ 通过 **几何特征 + 多视图约束**（WPfC/CrPC）从少量 2D 对应生成完整点云。 |
| **模型效率与网络蒸馏** | One‑shot / Few‑shot NAS、轻量化 NAS、动态先验知识蒸馏、SVD‑微调 | ① 超参数共享导致子网排名不一致 → **逐步拆分‑少样本 NAS**（从 one‑shot 到 few‑shot）提升排名关联；② **Dynamic Prior Knowledge (DPK)** 在蒸馏中加入教师特征作为“输入”，并随训练自适应权重比例；③ **Singular Value Fine‑tuning (SVF)** 只微调 SVD 分解后的奇异值，极大降低参数量。 |
| **医学影像与健康应用** | 图像配准、脑肿瘤分割、病理检测、皮肤分类、抗欺骗、远程体征测量 | ① **GradICON** 用 Jacobian 逆一致性正则化提升配准收敛性；② **nnU‑Net** 在缺失 MRI 序列下仍保持 Dice>0.9，证明对不完整数据的鲁棒性；③ **FDDF** 与 **RUR** 数据集实现四类图像再捕获取证；④ **ARF**, **RigNeRF** 将艺术/表情控制嵌入 3D 视图，拓宽医学可视化边界；⑤ **ReViSe** 用手机摄像头实现心率、血氧、血压等远程生命体征监测。 |
| **鲁棒性、域泛化与风格迁移** | 二元嵌入、Pixel‑to‑Binary (P2BE)、INDIGO、AR‑NeRF、艺术 Radiance Fields | ① **P2BE** 用可学习的二值嵌入提升对抗噪声与视觉腐蚀的鲁棒性；② **INDIGO** 通过利用预训练多模态网络的“内在模态”在测试时提升 **Domain Generalization**；③ **艺术 Radiance Fields (ARF)** 采用 **nearest‑neighbor 风格损失** 与 **延迟反向传播** 实现多视角艺术风格保持；④ **Hubness‑based GAN 采样** 揭示传统 truncation trick 的几何本质。 |
| **自监督学习与表示学习** | TriMix、MUSIC、MaskDistill、Compositional Mixture, 同步对比学习 | ① **TriMix** 用线性插值生成“虚拟嵌入”，并通过 **self‑consistency** 约束提升 SSL 效果；② **MUSIC** 将特征划分为多段并直接最大化信息量，打破对 memory bank、momentum 等的依赖；③ **MaskDistill** 用自生成的目标掩码进行无监督语义分割，显著提升 PASCAL/COCO mIoU。 |
| **跨模态 / 视觉‑语言** | INDIGO、Transductive CLIP、Compositional Mixture, Multimodal Transformer Survey | ① **INDIGO** 把大规模预训练的 CLIP‑style 多模态特征“内在融合”到视觉模型，实现 **ClosedDG / OpenDG / Limited‑source** 场景的 SOTA；② **Transductive CLIP** 用 **类条件对比学习** 与 **集合伪标签** 抑制 CLIP 产生的噪标签；③ **Survey** 系统梳理了 **Transformer** 在多模态学习中的最新进展，指明大规模预训练与跨域适配是未来关键。 |
| **机器人感知、SLAM 与导航** | ATDN‑vSLAM、GoToNet、LinK3D、ICP Taxonomy、Transformer Lesion Tracker、Silver‑Bullet‑3D | ① 完全基于深度学习的 **ATDN‑vSLAM** 通过 **Embedding Distance Loss** 达到 KITTI 4.4% translation 误差；② **GoToNet** 只需单帧图像便可输出 **Goto / Lookat** 像素，实现常数时间的探险决策；③ **LinK3D** 实时（30 ms）提取 3D LiDAR 关键点并匹配，满足 10 Hz 传感器帧率；④ **ICP 综述** 对传统与 SLAM‑导向变种作系统分类，为后续深度 ICP 融合提供路线图。 |
| **检测、分割与解释性** | Geometrically‑guided Integrated Gradients、HSIC Attribution、Transformer Lesion Tracker、Featurized Query R‑CNN、STIP、SNeS、RigNeRF、MaskDistill | ① **Geometrically‑guided Integrated Gradients** 在多尺度输入上捕获模型动态，提供更精准归因；② **HSIC** 基于 RKHS 的依赖度量实现 **8 倍** 加速的黑盒解释并引入 **ANOVA‑like 交互重要性**；③ **Transformer Lesion Tracker** 结合 **Cross‑Attention** 与 **Anatomical Attention** 提升病灶跟踪精度；④ **Featurized Query R‑CNN** 用生成网络预测可学习查询，实现 R‑CNN 系列中最高的速度‑精度平衡；⑤ **STIP** 将交互提议转为结构感知 Transformer，显著提升 Human‑Object Interaction 检测。 |
| **新基准与数据集** | 可可种植高分辨率地图、真实雾霾基准、VR 视频质量、光场 SR、Cocoa、RUR、VRVQW | ① **Satellite‑based Cocoa maps** 通过深度学习生成 1 m 级种植图，揭示可可对森林保护的影响；② **Real‑World Haze Benchmark** 提供 UAV/UGV 双视角、量化雾度、真实标注，为去雾与检测提供标准；③ **VRVQW** 收录 502 段用户生成 VR 视频并提供视线、质量评分，配套 **伪圆柱卷积** 评价模型显著优于已有 VQA 方法。 |

> **总体趋势**：  
> 1. **高层语义/结构信息** 正成为克服传统几何歧义的主流手段（track‑community、几何梯度等）。  
> 2. **轻量化与自适应**（few‑shot NAS、动态先验、SVD 微调）在移动/边缘端部署上持续发力。  
> 3. **跨模态内在融合**（INDIGO、AR‑NeRF）在域泛化与艺术风格迁移中展示出“无额外标注”的潜力。  
> 4. **自监督与信息论**（MUSIC、TriMix）正逐步摆脱对 large‑batch / memory‑bank 的依赖。  
> 5. **数据集质量提升**（RUR、VRVQW、Haze）被视为推动真实场景鲁棒性与评价标准化的关键。  

---

## 二、代表性工作细分

### 1. 3D 重建与点云/视图表示
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|-----------|----------|------------|
| **TC‑SfM** | 引入 **track‑community** 结构化局部区域，利用社区检测消除视觉相似结构导致的相机姿态错误。 | 双向一致性代价函数融合 3D‑3D 对应与相对相机位姿；局部重建后全局对齐。 | 在公开 SfM 基准上显著降低重建失败率。 |
| **LinK3D** | **Linear Keypoints** 通过邻近关键点构造强约束，实现稀疏 LiDAR 点云的高效描述。 | 只需 30 ms 生成特征、20 ms 匹配 (10 Hz 传感器速度)。 | 在 KITTI、nuScenes、Waymo 三大数据集上达到领先匹配精度。 |
| **MLP‑3D** | 完全去卷积的 **MLP‑like 3D** 架构，提出 **Grouped Time Mixing (GTM)** 处理视频时序。 | 通过贪婪搜索构建多种 GTM 变体，保持计算轻量。 | Something‑Something V2 (68.5% top‑1) 与 Kinetics‑400 (81.4% top‑1) 竞争 SOTA。 |
| **AR‑NeRF** | **Aperture Rendering NeRF** 同时学习视角与散焦，使用 **aperture‑randomized training** 解耦两者。 | 将光圈大小和潜在代码独立随机化，实现深度+散焦的无监督学习。 | 在 flower、bird、face 等自然图像上展示深度与散焦恢复。 |
| **From a few Accurate 2D Correspondences to 3D Point Clouds** | 提出 **Geo‑feature** 与 **WPfC / CrPC** 两阶段闭式/迭代求解，保证在 **≤7** 世界点、≥5 张图时全局最优。 | 通过地理特征在已知世界点之间插值生成密集点云。 | 在合成数据及真实多视图数据上验证覆盖率与精度。 |

### 2. 网络结构搜索 & 蒸馏
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|-----------|----------|------------|
| **Improve Ranking Correlation of Super‑net…** | 从 **one‑shot** 迁移到 **few‑shot** NAS，逐步拆分权重、分子网训练，提高子网排序一致性。 | 分阶段训练、权重解耦、在 CVPR2022 Lightweight NAS Challenge 中获第 4 名。 |
| **Better Teacher Better Student** | **Dynamic Prior Knowledge (DPK)** 将教师特征作为先验输入并随训练动态调节比例。 | 在 CIFAR‑100、ImageNet、MS COCO 检测上实现教师‑学生性能正相关。 |
| **Singular Value Fine‑tuning (SVF)** | 对 backbone 进行 **SVD** 分解，仅微调奇异值，极大减少需学习参数。 | 在 Pascal‑5ⁱ、COCO‑20ⁱ 的 few‑shot 分割任务中取得 SOTA。 |
| **Hypernetwork‑Based Adaptive Image Restoration** | 使用 **Hypernetwork** 产生不同退化水平的恢复参数，实现单模型多任务（去噪、deJPEG、SR）。 | 参数量显著下降的同时保持或提升 PSNR/SSIM。 |

### 3. 医学影像与健康监测
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|-----------|----------|------------|
| **GradICON** | 用 **Jacobian** 的逆一致性正则化代替直接光滑惩罚，提升医学配准收敛与精度。 | 单一超参数、跨多种医学数据集 SOTA。 |
| **Brain tumour segmentation with incomplete imaging data** | 验证 **nnU‑Net** 在仅有单序列 MRI（T1/T2/FLAIR）情况下仍能保持高 Dice (>0.9) 与体积估计准确性。 | 1251 例 BraTS‑RSNA 训练，50 例真实临床多源验证。 |
| **Learning Feature Disentanglement… (FDDF)** | 提出 **FDDF** 融合特征解耦与动态融合，统一处理四类再捕获（moire、edge、artifact、其他）。 | 在 **RUR**（五倍于前数据集）上实现 SOTA。 |
| **PRO‑TIP** | 设计 3D‑打印 **cone phantom**，利用 CNN 检测 TIP 点，自动完成超声探头标定。 | 对多厂商探头均实现与专家手工标定相当的误差。 |
| **ReViSe** | 基于 rPPG 从手机前置摄像头端到端估计 **HR、HRV、SpO₂、BP**，并在真实居家视频中验证。 | MAE: HR 1.73 bpm、SpO₂ 1.64%、SBP 6.7 mmHg、DBP 9.6 mmHg。 |
| **Generalizable Method for Face Anti‑Spoofing** | 采用 unsupervised 预训练 + 多类辅助分类层，提升跨数据集假冒检测。 | 在 MSU‑MFSD、Replay‑Attack、OULU‑NPU 上均创下跨域 SOTA。 |

### 4. 鲁棒性、域泛化与风格迁移
| 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|------|-----------|----------|------------|
| **Pixel to Binary Embedding (P2BE)** | **可学习** 的二值嵌入取代手工二值化，提升对抗噪声与视觉腐蚀的鲁棒性。 | 在多个攻击/腐蚀基准上优于已有二值化方法。 |
| **INDIGO** | 通过 **intrinsic multimodality**（利用预训练多模态网络内部视觉+文本特征）实现 **Domain Generalization** 无需额外文本标注。 | 在 ClosedDG、OpenDG、Limited‑source 三大设置上均为 SOTA。 |
| **Exploring and Exploiting Hubness Priors…** | 将 **hub latents**（高密度潜在向量）视为高质量采样先验，解释并提升 GAN truncation 效果。 | 在 StyleGAN2‑ADA、BigGAN 上提升 FID 与感知质量。 |
| **ARF: Artistic Radiance Fields** | 引入 **nearest‑neighbor 风格损失** 与 **deferred back‑propagation**，在保持多视角一致性的同时捕捉细腻画笔纹理。 |
