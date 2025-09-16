# 2025-09-14 · cs.CV · Part 1/1

> 论文数：52 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑09‑14 cs.CV 当日研究动态报告**  
（共52篇论文，全文基于摘要信息撰写，未进行任何捏造或推断）

---

## Ⅰ. 当日热点研究方向概览  

| 方向 | 关键技术/方法 | 代表性论文（编号） | 主要驱动因素 |
|------|--------------|-------------------|--------------|
| **少样本 / 元学习** | 原型网络、协同模型、Hellinger‑聚合、注意力融合 | 1、24、25 | 生物多样性监测、畜牧业标识、对抗/自然噪声鲁棒性 |
| **跨模态 / 多模态缺失补全** | 生成‑增强多模态网络（GEMMNet）、动态模型生成（超网络）、多尺度融合、LoRA 适配 | 8、12、42、45 | 真实场景传感器失效、成本约束、遥感与医学多序列数据 |
| **三维视觉与高斯点云** | Cluster‑level Sparse MIL、3D Gaussian Splatting 稀疏正则、SVR‑GS、ROSGS、SPHERE、On‑Mesh Gaussian Skinning、3DAeroRelief 数据集 | 2、14、30、18、43、11 | 无人机灾后评估、实时渲染、AR/VR、机器人感知 |
| **视觉‑语言大模型（VLM）与推理** | LLaVA+LoRA 微调、Chain‑of‑Thought、APASI 自注入幻觉、Traffic‑MLLM、MATS 可信空间审计 | 5、31、16、52 | 自动驾驶问答、模型幻觉削减、长尾交通推理、可信度评估 |
| **自监督 / 跨域适应** | 自监督 IMU 标记（Mars Traversability）、Copula‑Guided Temporal Dependency（Hyperspectral）、SimMemDA SAR‑光学适应、CLIP‑属性对齐、Generalized Cross‑Validation 评估框架 | 6、10、50、28、29 | 行星探测、时序高光谱、跨模态雷达/光学、持续学习、合成数据质量评估 |
| **医学影像及公平性** | 皮肤色调标签粒度、MLP 长程依赖、MultiMAE 多模态遮盖、GraphDerm 图网络、Latent‑Space Rotation 去域偏移 | 20、35、45、48、44 | AI 在皮肤科、放射学中的偏见与鲁棒性、可解释性 |
| **生成模型与视频合成** | LoRA‑适配全景视频、Beyond Sliders 多模态 GAN‑Diffusion、WildSmoke 3D 烟雾重建、PanoLora、GLaVE‑Cap 视频字幕、MixANT 动作预测 | 8、22、13、39、41 | 360° 内容创作、交互式流体编辑、长时序动作预测 |
| **特定任务创新** | 机器人自动泊车控制‑注意力、光谱热成像双波段分离、结构化自监督 3D 场景变化检测、深度不确定性定位、轨迹‑式点云追踪、腐蚀‑航迹分析、量子‑经典混合分类 | 7、36、32、33、46、15、51 | 实际工程系统的鲁棒性与实时性提升 |

> **总体趋势**：  
> 1. **跨模态统一模型**正逐渐取代单一模态的“专用”网络；生成‑适配（LoRA、超网络）与缺失模态补全成为主流技术。  
> 2. **少样本学习**在生物多样性、畜牧业等需快速部署的场景中被大幅提升，且对抗/噪声鲁棒性（ANROT‑HELANet）成为新评估维度。  
> 3. **三维高斯点云（3DGS）**在渲染速度与显存占用之间寻找新的稀疏正则（SVR‑GS、ROSGS），并向灾后评估、无人机测绘等实用领域渗透。  
> 4. **视觉‑语言模型**的可信度审计（MATS）与自我对齐（APASI）显示出从“生成好看”向“生成可信”转型的迫切需求。  
> 5. **自监督与跨域适应**继续借助物理先验（IMU、Copula、几何先验）来缓解标注稀缺或域差异。  

---

## Ⅱ. 重点方向与代表性工作详述  

### 1. 少样本学习与元学习  
#### 共同挑战  
- **类别极度不平衡**（如真菌识别中 20 % 为稀有种）  
- **标注成本高、样本不足**（畜牧业、昆虫、海洋生物）  
- **对抗/自然噪声的脆弱性**  

#### 代表性工作  

| 论文编号 | 核心贡献 | 方法亮点 | 评测/实验 |
|----------|----------|----------|-----------|
| **1** | **Improving Fungi Prototype Representations for Few‑Shot Classification** | 基于 **Prototypical Networks** 的原型增强；在 FungiCLEF 2025 竞赛中 Recall@5 超过基线 30 % | 在公共（PB）与私有（PR）排行榜上均显著提升 |
| **24** | **CCoMAML: Efficient Cattle Identification Using Cooperative Model‑Agnostic Meta‑Learning** | 融合 **Cooperative Model‑Agnostic Meta‑Learning** 与 **Multi‑Head Attention Feature Fusion (MHAFF)**，实现 98 % 以上的 F1 评分 | 与现有少样本方法对比显示出更快的适应能力 |
| **25** | **ANROT‑HELANet: Adversarially and Naturally Robust Hellinger‑based Aggregation Network** | 使用 **Hellinger 距离** 进行特征聚合；加入 **Hellinger Similarity Contrastive Loss**；对 ε = 0.30、σ = 0.30 的对抗/噪声均保持性能 | 1‑shot/5‑shot 在 miniImageNet 上提升 1.2 %/1.4 %，FID = 2.75 超越 VAE/WAE |  

#### 差异化要点  

- **1** 聚焦于 **原型表征** 的改进，侧重提升稀有类的 Recall，重点在 **生物多样性监测**；  
- **24** 将 **元学习** 与 **注意力特征融合** 结合，针对 **畜牧业纹理识别**，强调 **实时、低功耗**；  
- **25** 则把 **统计距离（Hellinger）** 作为鲁棒性核心，兼顾 **对抗防御** 与 **自然噪声**，并在 **图像重构** 任务上表现突出。  

> **趋势解读**：从单纯的嵌入空间优化，向 **概率/统计距离** 与 **注意力机制** 双向融合演进，以兼顾 **鲁棒性** 与 **快速适配**。

---

### 2. 跨模态学习、缺失模态补全与动态模型生成  

| 论文编号 | 任务 | 创新点 | 实验结果 |
|----------|------|--------|----------|
| **8** | 视角 → 全景视频生成 | **LoRA** 低秩适配视角视频到全景，理论证明 rank 超过自由度即可完成投影变换 | 在视觉质量、左右一致性、运动多样性上超越前沿 |
| **12** | 远程感知语义分割（缺失模态） | **GEMMNet**：Hybrid Feature Extractor + Hybrid Fusion with Multiscale Awareness + Complementary Loss，显著抑制单一模态偏倚 | 在 Vaihingen、Potsdam 数据集上优于 AE、cGAN、mmformer、shaspec |
| **42** | 医学多模态分类（不完整） | **超网络** 生成任务‑特定模型，依据可用模态动态预测参数；对比完整模型、Dropout、插值三种基准 | 在 75 % 模态缺失情形下提升 8 % 以上准确率 |
| **45** | 脑 MRI 多序列缺失鲁棒性 | **MultiMAE** 采用 **Late‑fusion Transformer** 编码器 + 多解码器，支持跨序列推理 | 相比 MAE‑ViT 在缺失序列的分割/分类任务中 Dice 提升 10.1，MCC 提升 0.46 |
| **51** | 量子‑经典混合图像分类 | 将 **参数化量子电路** 与传统 CNN 融合；在 MNIST、CIFAR‑100、STL‑10 上均取得更高精度、训练速度 5‑12×提升 | 仅在复杂数据集上鲁棒性与经典相当 |

#### 共同技术趋势  

1. **低秩/LoRA 适配** 成为 **跨投影（视角→全景）** 与 **模型快速微调** 的核心手段；  
2. **生成‑增强的多模态网络（GEMMNet、MultiMAE）** 通过 **Hybrid Fusion** 与 **Complementary Loss** 抑制单模态支配；  
3. **超网络** 则实现 **“模型即函数”** 的动态生成，直接解决医学影像中 **缺失/不完整** 的根本问题。  

---

### 3. 三维视觉、点云与高斯点云（3DGS）  

| 论文编号 | 关键贡献 | 方法细节 | 实验数据 |
|----------|----------|----------|----------|
| **2** | **Cluster‑Level Sparse MIL (csMIL)** | 全局‑局部聚类 + **Cluster‑level sparsity** 正则，实现对 WSIs 中稀疏诊断实例的自动筛选 | CAMELYON16、TCGA‑NSCLC 达到 SOTA |
| **14** | **SVR‑GS** | **Spatially Variant Regularization**：依据每个 Gaussian 对当前像素的贡献计算局部稀疏度；三种 mask 聚合策略经 CUDA 实现 | 在 Tanks&Temples、Deep Blending、Mip‑NeRF360 上将 Gaussians 数量压缩 1.79×–5.63×，PSNR 损失 < 0.5 dB |
| **30** | **ROSGS** | 两阶段：① 用 **2DGS** 结合 **单目法线先验** 重建几何；② **球面高斯 + SH** 进行纹理、光照分解，实现室外场景可重光 | 与 NeRF、原始 3DGS 比较在渲染速度与 relighting 精度上均领先 |
| **18** | **SPHERE** | 融合 **Voxel** 与 **Gaussian** 表示；**SGI** 模块定位关键体素，引导 Gaussian 初始化；**PHE** 用语义球谐模型增强物理细节 | SemanticKITTI、SSCBench‑KITTI‑360 上显著提升 SSC 精度 |
| **43** | **Weighted Rotation Blending** | 在 Gaussian skinning 中使用 **四元数平均** 进行加权旋转，简化 LBS 并保留非线性旋转属性 | 可直接在任意引擎中使用，渲染效率提升 |
| **11** | **3DAeroRelief** | 首个针对灾后评估的 **UAV 3D 点云** 基准；通过 SfM+MVS 重建密集点云并投射 2D 语义标注 | 提供公开基准，评估 3D 语义分割在灾后场景的挑战 |

#### 综合分析  

- **稀疏正则（csMIL、SVR‑GS）** 通过显式的 **稀疏/聚类约束** 降低冗余实例/高斯的数量，兼顾 **解释性** 与 **计算效率**。  
- **多表征融合（SPHERE）** 将 **体素** 与 **高斯** 两种优势结合，实现 **几何细节** 与 **语义一致性** 的双重提升。  
- **ROSGS** 与 **SVR‑GS** 在 **实时渲染** 与 **光照重建** 上表现突出，预示 3DGS 将进一步进入 **AR/VR、机器人感知** 的实际产品化阶段。  

---

### 4. 视觉‑语言大模型（VLM）与跨模态推理  

| 编号 | 场景/任务 | 关键技术 | 关键实验 |
|------|-----------|----------|----------|
| **5** | Driving‑with‑Language（CVPR‑2024） | **LLaVA** + **LoRA / DoRA** 微调；融合 **深度估计**；**Chain‑of‑Thought** 推理 | 验证集 0.7799，排名第一 |
| **31** | LVLM 幻觉抑制 | **APASI**：模型自注入幻觉生成对比样本 → 迭代 **Curriculum Learning** 对齐 | 6 大基准均显著降低幻觉率，性能可媲美外部偏好对齐 |
| **16** | 交通场景案例推理（Traffic‑MLLM） | **检索‑free 案例空间学习**；**好奇心‑驱动（RND）** 精炼 | 在 SUTD‑TrafficQA、DriveQA、Mapillary 上分别达 50.8 % /
