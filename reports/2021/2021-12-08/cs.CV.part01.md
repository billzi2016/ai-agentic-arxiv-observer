# 2021-12-08 · cs.CV · Part 1/1

> 论文数：53 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2021‑12‑08 cs.CV 每日研究动态报告**  
（共 53 篇论文，约 15.5 k 字）  

---

## Ⅰ. 本日热点概览

| 热点方向 | 论文数量 | 关键技术关键词 |
|----------|----------|----------------|
| 3D/点云感知与几何重建 | 9 | 轻量化点云里程计、Neural Points、Garment4D、FPPN、GP‑NeRF、DRDF、点云上采样、车辆姿态、SMPL 先验 |
| 生成模型与对抗学习 | 8 | 生成对抗网络正则化 (FSMR)、可逆 GAN (InvGAN)、图像伪造定位 (GCA‑Net)、光照重光 (SIRfyN)、不利天气图像翻译 (AU‑GAN)、对抗补丁防御 (SAC)、复制检测 (大记忆库) |
| 语义分割 & 注意力 | 4 | 全维注意力网络 (FLANet)、桥接注意力 (BA‑Net)、全局信息聚合 (TLC)、图像恢复 (TLC) |
| 视觉‑语言/跨模态 | 10 | 对比指令‑轨迹学习 (CITL)、Transformaly、FLAVA、Prompt‑VL、视频检索 (Everything‑at‑Once)、多模态 MLP (MLP‑VL)、视频场景图 (BIG)、手写+实体识别 (Transformer‑Hand‑NER)、自监督对鲁棒性的影响 |
| 自监督 & 对比学习 | 7 | 关系知识蒸馏 (ReKD)、自监督持续学习、跨域在线适配 (CroDoBo)、大记忆库 + 负嵌入 (Copy‑Detection)、受限均值平移 (CM‑Shift)、时序粒度学习 (TeG)、自监督对抗训练 (adv SS) |
| 视频时空建模 | 7 | 在线视频实例分割 (VISOLO)、层次时空图卷 (HSTGCNN)、少样本视频分类 (MASTAF)、同步手语翻译 (SimulSLT)、音视同步 (VGG‑Sound‑Sync)、时序粒度 (TeG)、视频检索 (Everything‑at‑Once) |
| 鲁棒性 & 对抗安全 | 6 | 同义句攻击 NLVL (SNEAK)、对称感知 (递归网络)、对抗补丁防御 (SAC)、自监督对抗鲁棒性、眼接触检测 (LOOK)、对抗姿态先验 (Adversarial SMPL) |
| 评估、工具 & 任务新设 | 5 | 参考式图像合成评估 (RISA)、矩阵权重最短路 (Matrix‑Edge‑SP), 车体朝向表示 (SoK)、食物摄入追踪 (AFINI‑T)、历史航空影像匹配 (MicMac)、扫描路径预测 (Simple‑Scanpath) |

> **总体趋势**：  
> 1. **几何感知**在点云、稀疏 LiDAR 与单张图像的 3D 重建之间形成闭环，**Neural Points** 与 **GP‑NeRF** 展示了“局部神经场 + 全局几何引导” 的强大表征能力。  
> 2. **生成模型**不再单纯追求视觉逼真度，而是加入 **去风格化、可逆推断、对抗鲁棒** 等约束，以服务于图像编辑、复制检测以及安全防护。  
> 3. **跨模态学习**正从“单向对齐”向“双向、全局、可解释”演进；**FLAVA**、**Transformaly**、**Prompt‑VL** 等把 **视觉‑语言统一模型** 推向了 35 项任务的“一站式”表现。  
> 4. **自监督**方法逐步与 **对比学习、记忆库、知识蒸馏** 融合，一方面提升轻量模型表现（ReKD），另一方面在 **持续学习** 与 **在线域适配** 中展现出 **几乎无需调参** 的实用性。  
> 5. **视频时空建模**继续往 **轻量化、统一表示** 方向发展；层次图卷 (HSTGCNN) 与全局时空注意力 (VISOLO) 为实时监控和交互式视频理解提供了新思路。  

下面分主题细致展开，每篇论文的核心贡献、方法亮点与实验场景均基于摘要原文描述。

---

## Ⅱ. 3D/点云感知与几何重建

### 1. 共同技术脉络
- **几何感知采样 / 局部神经场**：GreenPCO、Neural Points、Garment4D 均通过 **从海量点云中挑选判别性点**（几何感知采样、层次特征网络）来降低计算负担，同时保持对细节的捕获能力。  
- **跨帧时序建模**：Garment4D 引入 **Temporal Transformer**、FPPN 引入 **跨帧聚合模块**，解决衣物动态与稀疏 LiDAR 的时序一致性。  
- **几何先验导向**：GP‑NeRF 与 DRDF 均在 **单视图 3D 重建** 中使用 **几何体积或光线导向的距离函数**，突破了传统全局特征缺乏空间一致性的瓶颈。  

### 2. 代表性工作

| 论文 | 关键贡献 | 方法要点 | 数据集 / 实验 |
|------|----------|----------|--------------|
| **GreenPCO** | 首个 **轻量级、无监督** 点云里程计 | (i) 几何感知点采样；(ii) 四区域视角划分 + PointHop++; (iii) 基于特征匹配的位姿估计 | KITTI 点云 odometry，对比深度学习基准，模型更小、训练更快 |
| **Neural Points** | 用 **神经场** 表征每个点的连续局部几何 | 深层局部特征 → 2‑D 参数域 ↔ 3‑D 局部补丁，同构映射；全局神经场整合 | 点云上采样，超越 SOTA 上采样方法；展示强鲁棒性 & 泛化 |
| **Garment4D** | 首次 **利用点云序列** 重建 3D 服装 | (i) Sequential garment registration；(ii) Proposal‑Guided Hierarchical Feature Net + Iterative Graph Conv Net；(iii) Temporal Transformer 捕获衣物运动 | 大规模穿戴点云序列，质量定量/定性评估 |
| **FPPN** | **未来伪 LiDAR 帧预测**，填补 LiDAR 稀疏与低频的空缺 | (i) 通过稀疏深度 + RGB 推预测密集深度；(ii) Inter‑frame aggregation with adaptive weights；(iii) 深度→点云转换 | KITTI 未来帧预测，优于已有方法 |
| **GP‑NeRF** | **几何引导的渐进式 NeRF**，兼顾自遮挡 & 采样效率 | Geometry‑guided multi‑view feature integration + Progressive rendering 在几何体积上削减采样点 | ZJU‑MoCap、THUman，渲染速度提升 >70% |
| **DRDF** | **有向射线距离函数** 解决单图 3D 场景重建的感受野 & 距离属性问题 | 预测方向性射线距离而非传统全局距离；网络结构可在大视野下学习 | Matterport3D、3DFront、ScanNet，量化与质感均领先 |
| **Vehicle Orientation SoK** | 系统性 **车辆姿态表示** 分类，提出 **Tricosine** 表示 | 大规模 KITTI 3D 检测实验，2‑D Cartesian (Single Bin) 表现最佳 | 代码已开源 |
| **Adversarial SMPL Pose Prior** | **对抗学习** 为 SMPL 参数建立 **真实姿态先验** | 通过 GAN 约束 SMPL 参数分布，使用球面分布效果最佳 | 与 VAE 先验比较，提升姿态回归与 2D 关键点优化 |

### 3. 趋势解读
- **从离散点到连续神经场**：Neural Points 通过 **局部神经场** 将每个点的几何信息从“位置+局部平面”扩展到“可微分的局部形状”，为点云上采样、重建提供了统一的表示框架。  
- **时空一致性**：Garment4D、FPPN 以及 **Temporal Transformer / Inter‑frame aggregation** 强调 **跨帧特征对齐**，预示未来点云感知会和视频时序模型深度耦合。  
- **几何先验显式注入**：GP‑NeRF 与 DRDF 把 **几何体积或光线方向** 直接作为网络的约束，显著提升稀疏视角下的全局一致性与渲染效率。

---

## Ⅲ. 生成模型、对抗学习与图像编辑

### 1. 共同技术脉络
- **判别器去偏/正则化**：FSMR 与 GCA‑Net 均指出 **判别器对纹理/颜色的偏好** 会限制生成质量，采用 **特征统计混合** 或 **门控上下文注意** 来抑制这种偏向。  
- **可逆推断**：InvGAN 提出 **生成器‑判别器共同训练** 的 **双向可逆框架**，实现真实图像的潜在空间映射，进而支撑 **图像编辑、拼接、在线增广**。  
- **对抗鲁棒防护**：SAC 通过 **像素级补丁分割 + 形状补全** 来抵御 **对抗性补丁**，并提供 **APRICOT‑Mask** 数据集以推动评估。  

### 2. 代表性工作

| 论文 | 关键贡献 | 方法要点 | 实验/数据 |
|------|----------|----------|-----------|
| **Feature Statistics Mixing Regularization (FSMR)** | 改进判别器 **对风格的敏感性**，提升 GAN 生成质量 | 在判别器特征空间生成 **原图 & 参考图混合特征**，正则化预测保持一致 | 9 个数据集（包括 StyleGAN、BigGAN 等），提升多种 GAN 架构 |
| **InvGAN** | **通用可逆 GAN**，实现真实图像直接映射到潜在空间 | 同时学习生成器 & 推断网络，使两者相互适应；支持 **图像修复、插值、数据增广** | 多数据集实验，展示高质量可逆映射 |
| **GCA‑Net** | **门控上下文注意** 捕获细粒度伪造痕迹 | 通过非局部注意 + 门控机制，对 **粗特征图** 进行上下文过滤聚合 | 在标准图像取证基准上 AUC 增加 4.7% |
| **AU‑GAN** | **不对称 GAN** 适配 **不平衡信息** 的天气图像翻译 | 在 “正常→恶劣” 生成器中加入 **T‑net**、**不对称特征匹配**、**不确定性‑循环一致性** | 与 SOTA 对比，在雨夜→白天等任务上更优 |
| **SAC** | **Patch‑级防御框架**，先分割再形状补全 | (i) Patch segmenter + 自对抗训练；(ii) 形状补全保证完整移除；(iii) APRICOT‑Mask 数据集 | COCO、xView 上显著降低攻击成功率，保持干净图像性能 |
| **RISA** | 单张图像 **参考式合成质量评估**，不需要人工标注 | 利用训练过程中的模型迭代次数作为 **弱标签**，采用 **像素插值 + 多二分类器 + 对比损失** | 多数据集实验显示高度与人类偏好一致，跨模型迁移良好 |
| **Copy‑Detection (Large Memory Bank + Negative Embedding Subtraction)** | **对拷贝检测** 的新范式，使用 **大记忆库 + 负嵌入减法** 提升判别力 | 对比学习 + 硬 Aug 时数据增强，负嵌入减除噪声 | 获得 Facebook AI Image Similarity Challenge 冠军 |
| **SIRfy
