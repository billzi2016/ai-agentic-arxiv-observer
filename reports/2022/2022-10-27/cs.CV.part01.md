# 2022-10-27 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑10‑27 cs.CV 每日研究动态报告  
（共 62 篇论文，全文基于摘要，未作任何捏造或推断）

---

## 1️⃣ 引言  

本期 **cs.CV** 版块呈现了从医学影像分割到 3D 点云渲染、从视觉‑语言跨模态检索到持续学习（Continual Learning）等多元化前沿研究。总体来看，**“跨域/跨模态融合”** 与 **“轻量化 + 鲁棒性”** 成为两大主线：① 通过知识图谱、变分模型、视觉‑语言对齐等手段，让单一模态网络能够直接利用其他模态信息；② 在资源受限环境（移动端、少样本、物理世界）中提升模型的泛化与效率。  
以下按照研究热点划分，对每篇论文的核心贡献、技术要点、实验场景进行细致归纳，并在后文给出代表性工作、创新方法与未来趋势的深度分析。

---

## 2️⃣ 热点方向及覆盖论文

| 方向 | 涉及论文 (标题编号) | 主要任务 | 关键技术/模型 | 代表性数据集 |
|------|----------------------|----------|----------------|--------------|
| **A. 医学影像与变分/模型驱动分割** | 1、14、15、33‑38 | MS 病灶分割、变分医学分割、跨域医学检测、少样本医学分类 | 经验回放 (Replay)、FAS‑Unet、Domain Adaptive Detection、基于 Mutual Information 的特征选择、One‑Class Risk Estimator | 多医院 MS 数据、DeepFashion‑C2S、Street2Shop、Human 3.6M、3DPW、SINTEL、AVIRIS、ROSIS |
| **B. 视觉‑语言与多模态检索** | 4、8、10、16、17、20、22、24、31、36、40、42、57 | 时尚跨域检索、3D 形状检索、开放词汇分割、Zero‑shot 分类、动作‑语言表示、医学对比学习、文本‑图像一致性、姿态‑语言对齐、异常定位、注意力网络 | MVLT、3D Shape Knowledge Graph、Fusioner、Text2Model、MoLang、MMCon、ERNIE‑ViLG 2.0、MOTR、LeNo、GaitMixer、PV‑Ada、Masked Transformer、BI‑AVAN | COCO‑Search18、Fashion‑Gen 2018、ModelNet40、ShapeNetCore55、MS‑COCO、COCO‑20i、CUB、ViLG‑300、Argoverse‑HD、MVTec |
| **C. 点云 / 3D 感知与渲染** | 3、26‑29、40、61、62 | 点云渲染、3D 检测、点云分类、3D 形状生成、3D 物体不确定性估计、压缩感知 | Radiance Mapping、MSF3DDETR、Li3DeTr、PV‑Ada、ProbNeRF、Nyström过滤 | NeRF‑Synthetic、ScanNet、DTU、nuScenes、KITTI、ModelNet‑C |
| **D. 持续学习与预训练** | 1、52、53、54 | 多医院 MS 病灶连续学习、预训练在 CL 中的效用、ViT 自监督、约束式预训练任务 | 经验回放、最小正则化两阶段训练、PatchRot、受约束的时空预测 | 多医院 MS、ImageNet、Kinetics 等 |
| **E. 生成模型与少样本 GAN/扩散** | 9、18、21、22、45、46、47、48、50、51、56、60 | 数据增强、Few‑Shot 生成、文本‑图像生成、视频‑音频同步、模型压缩 | ScoreMix、Masked Discrimination、SSD、ERNIE‑ViLG 2.0、MTD、Few‑Shot Layout、JointBDOE、GAN‑Distillation、Self‑supervised rPPG | COCO、CUB、ViLG‑300、DIVA‑HisDB、MEBOW、广泛公开数据集 |
| **F. 人体姿态、动作捕获、动作‑语言** | 5、7、12、13、25、27、28、30、32、33、34、35、37、38, 41 | 光流+姿态联合、视频运动捕获、二元分割、表情 AU 检测、3D 对抗攻击、模态不变特征、事件摄像机压缩、双塔深度估计、远程生理测量、跨域 3D 检索、超声、光谱 | Bootstrapping、VMP、Difference‑Aware Decoder、Global‑to‑Local Embedding、ε‑ISO、IF‑MMIN、DBN、2T‑UNet、Self‑supervised Frequency、KM‑based, MRMS 等 | Human3.6M、3DPW、COCO‑Search18、MS‑COCO、ShapeNet、MI3DOR、AVIRIS、ROSIS、COCO‑Search18、CASIA‑B、DIVA‑HisDB |
| **G. 其他新兴方向** | 2、11、14、23、31、44、49、58、59、63‑64 | 视觉搜索注意力、草图交互、医学分割加速、特征投影蒸馏、对抗鲁棒 SOD、无人机单目定位、早退出分割、室内家具去除、共享注意力 | 双流 Encoder‑Decoder、Mask‑RCNN、FAS‑驱动 U‑Net、Projector Ensemble、Learnable Noise、深度‑贝叶斯、Class‑Based Thresholding、Per‑Plane Inpainting、Dense‑and‑Implicit Attention | COCO‑Search18、KITT、nuScenes、Cityscapes、ADE20K、Argoverse‑HD、MVTec、SODA |

> **注**：表中仅列出每个方向的代表性论文，实际在该方向的具体论文用编号标记，可在后文对应章节中找到完整描述。

---

## 3️⃣ 代表性工作深度解读  

下面挑选 **每个热点方向** 中最具代表性的 1‑2 篇论文，系统阐述其创新点、实验设计及取得的性能提升。

### 3.1 医学影像与模型驱动分割  

| 编号 | 论文 | 关键贡献 |
|------|------|----------|
| **1** | **Segmentation of Multiple Sclerosis Lesions across Hospitals: Learn Continually or Train from Scratch?** | - 将 **经验回放 (Experience Replay)** 引入 MS 病灶分割的跨医院连续学习框架。<br>- 与顺序微调相比实现 **正向后向迁移 (positive backward transfer)** 并显著抑制灾难性遗忘。<br>- 在 8 家医院的多对比度数据上，Replay 超越传统多域训练。 |
| **14** | **FAS‑UNet: A Novel FAS‑driven Unet to Learn Variational Image Segmentation** | - 将 **Mumford‑Shah 变分模型** 与 **Full Approximation Scheme (FAS)** 融合到 U‑Net 中，仅学习少量卷积核即可实现模型‑驱动的多尺度特征提取。<br>- 在 3 项医学分割任务上，以更少参数取得与 SOTA 相当或更佳的 **PSNR / Dice**。 |
| **33‑38** | **一系列针对高光谱图像的监督/单类分类方法**（包括 SVM + Mutual Information、One‑Class Risk Estimator、MRMS 等） | - 系统评估 **SVM、Random Forest、KNN、LDA** 在 3 套 AVIRIS/ROSIS 数据上的表现，证实 **RBF‑SVM 与 RF** 为最稳健选择。<br>- 提出 **HOneCls** 与 **MRMS** 两个深度/过滤式“一类”与“带约束的波段选择”方案，显著提升少标签情境下的分类精度。 |

### 3.2 视觉‑语言与跨域检索  

| 编号 | 论文 | 关键贡献 |
|------|------|----------|
| **4** | **Masked Vision‑Language Transformer in Fashion (MVLT)** | - 首次使用 **Vision Transformer** 替代 BERT 进行 **时尚专属多模态预训练**，实现 **端到端** 训练，省去 ResNet 等前置网络。<br>- 引入 **Masked Image Reconstruction (MIR)**，提升对细粒度时装特征的捕获。<br>- 在 **Fashion‑Gen 2018** 任务上检索提升 **Rank@5 +17%**，识别提升 **Accuracy +3%**。 |
| **8** | **3D Shape Knowledge Graph for Cross‑domain 3D Shape Retrieval** | - 定义 **Geometric Words** 作为 3D/2D 实体的原子表示，构建 **知识图谱** 并采用专属 **图嵌入** 与相似度度量。<br>- 在 **ModelNet40、ShapeNetCore55、MI3DOR** 上实现显著跨模态检索提升。 |
| **10** | **Open‑vocabulary Semantic Segmentation with Frozen Vision‑Language Models** | - 只冻结 **视觉 (MoCo‑v3 / DINO)** 与 **语言 (BERT / CLIP)** 预训练模型，加入轻量 **Fusioner** 进行少量像素级标注的 **深度‑Transformer 融合**。<br>- 在 **PASCAL‑5i、COCO‑20i** 上实现 **大幅超越** 现有开放词汇分割 SOTA。 |
| **16** | **Text2Model: Text‑based Model Induction for Zero‑shot Image Classification** | - 训练 **超网络 (Hypernetwork)**，在推理时根据 **文本描述** 产生针对任务的 **非线性分类器**。<br>- 在 **图像、点云、动作识别** 三类零样本任务上均显著超过已有方法。 |
| **22** | **ERNIE‑ViLG 2.0: Improving Text‑to‑Image Diffusion Model with Knowledge‑Enhanced Mixture‑of‑Denoising‑Experts** | - 将 **细粒度文本/视觉知识** 与 **Mixture‑of‑Denoising‑Experts** 结合，提升 **FID 6.75**（COCO）与人类评估对齐度。<br>- 重点针对 **中文** 文本，展示跨语言扩展潜力。 |

### 3.3 点云 / 3D 感知  

| 编号 | 论文 | 关键贡献 |
|------|------|----------|
| **3** | **Boosting Point Clouds Rendering via Radiance Mapping** | - 将 **NeRF** 的体渲染概念简化为 **单像素一次空间映射函数**，大幅降低计算。<br>- 通过 **射线‑交点校正** 消除 “空间频率塌陷”，在 **NeRF‑Synthetic、ScanNet、DTU** 上取得 **PSNR 31.74 / 25.88 / 30.81**，超越所有已有点云渲染方法。 |
| **26** | **MSF3DDETR: Multi‑Sensor Fusion 3D Detection Transformer** | - 融合 **多视角图像 + LiDAR** 特征，使用 **跨模态 Cross‑Attention** 与 **Self‑Attention** 进行端到端、**无 NMS** 检测。<br>- 在 **nuScenes** 上采用 **Hungarian Matching** 训练，效果接近或超过 SOTA。 |
| **29** | **Li3DeTr: A LiDAR based 3D Detection Transformer** | - 完全基于 **稀疏卷积 + 多尺度 Deformable Attention** 的 **LiDAR‑only** 结构，配合 **跨模态 Cross‑Attention** 完成 3D 框回归。<br>- 在 **nuScenes** 获得 **mAP 61.3% / NDS 67.6%**，并在 **KITTI** 上保持竞争。 |
| **40** | **Point‑Voxel Adaptive Feature Abstraction for Robust Point Cloud Classification** | - 交替 **Voxel 化** 与 **Point‑Voxel** 编码，利用 **Transformer** 与 **自适应 Max‑Pooling** 抗噪声、遮挡。<br>- 在 **ModelNet‑C** 挑战中排名 **第 2**（OA 0.865）。 |
| **61** | **ProbNeRF: Uncertainty‑Aware Inference of 3D Shapes from 2D Images** | - 将 **NeRF** 置于 **VAE** 框架，用 **Hamiltonian Monte Carlo** 进行后验采样，输出 **形状不确定性分布**。<br>- 关键设计：确定性渲染、退火 HMC、超网络解码、全权重推断。 |

### 3.4 持续学习与预训练  

| 编号 | 论文 | 关键贡献 |
|------|------|----------|
| **1** (同上) | **经验回放** 在跨医院 MS 病灶分割的首次实践 | - 证明 **Replay** 能在真实医疗多域数据上实现正向迁移。 |
| **52** | **Do Pre‑trained Models Benefit Equally in Continual Learning?** | - 系统评估 **预训练模型 (CLIP、MoCo‑v3 等)** 在 **CL** 中的表现，发现 **正则化强度** 与 **预训练质量** 并不总是正相关。<br>- 提出 **最小正则化 + 两阶段训练** 基准，显著提升多算法在 CL 场景下的 **SOTA**。 |
| **53** | **PatchRot: A Self‑Supervised Technique for Training Vision Transformers** | - 通过 **图像 & Patch 旋转预测** 让 ViT 学会 **全局/局部特征**，在多个数据集上超越传统监督训练。 |

### 3.5 生成模型与少样本学习  

| 编号 | 论文 | 关键贡献 |
|------|------|----------|
| **9** | **ScoreMix: A Scalable Augmentation Strategy for Training GANs with Limited Data** | - 通过 **样本凸组合 + 最小化数据 score (log‑density 梯度)** 生成高质量增强样本，无需手动调参或改网络结构。<br>- 在多任务 GAN 训练中均显著提升 **FID / IS**。 |
| **18** | **Few‑shot Image Generation via Masked Discrimination** | - 在判别器特征上随机 **Mask**，迫使判别器关注 **局部共享特征**，提升 **多样性** 与 **质量**。<br>- 结合 **跨域一致性 loss** 保留源域知识。 |
| **21** | **SSD: Towards Better Text‑Image Consistency Metric in Text‑to‑Image Generation** | - 提出 **Semantic Similarity Distance (SSD)**，基于 **CLIP** 的分布式度量，纠正 **R‑precision** 的偏差。<br>- 采用 **PDF‑GAN** 将 **Hard‑Negative Sentence Constructor** 与 **Semantic Projection** 融入生成过程，显著提升 **CUB / COCO** 上的文本‑图像一致性。 |
| **22** (同上) | **ERNIE‑ViLG
