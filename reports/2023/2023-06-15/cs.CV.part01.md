# 2023-06-15 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑06‑15 cs.CV 每日研究动态报告  
**共 86 篇论文（第 1/1 部分）**  

---  

## 1️⃣ 本日研究热点概览  

| 热点方向 | 涉及论文（编号） | 关键技术/创新点 | 主要应用场景 |
|---|---|---|---|
| **多模态视觉‑语言（VLM）与检索** | 1、5、13、33、34、49、58、71、12、14、15、20、30、62 | Token‑Guided Dual Transformer、Consistent Multimodal Contrastive (CMC) loss、细粒度对比、语言‑only 模型选择 (LOVM)、拼接样本预训练 (COSA)、关系感知扩散 (RADM)、跨模态硬负样本构造、图像增强在神经渲染中的使用、全局‑局部 MAE、使用 Diffusion 进行开放词汇分割 (OVDiff) 等 | 图文检索、零‑shot图像分类、视觉问答、视频‑文本检索、视觉‑语言基础模型评估、海报版式生成、跨模态鲁棒性分析 |
| **检索后处理 / 重排** | 2、22 | 基于 Graph Convolution Network 的重排 (GCR/GCRV)、非线性后处理的高效高精度传播 (Localization Uncertainty) | 视觉检索、行人 Re‑ID、视频检索、目标检测后处理 |
| **轻量化 / 实时部署** | 3、10、19、31、59、66、70、78 | Self‑supervised 一次性纹理分割 (MOSTS)、一‑shot路径导航、自动化二值化 + 少量全精度权重 (APB)、基于 2D 分割的 3D 房间估计、基于主动学习的局部滤波、Masked Style Modeling、数据归因（Data Attribution） | 移动机器人导航、自动驾驶路径规划、模型压缩、室内导航、图像增强、个性化图像增强、版权追踪 |
| **隐私保护的基础模型** | 7、55 | 采用 DP‑SGD 训练的 Vision‑Transformer (ViP) 、对雷达数据的隐私‑安全挑战综述 | 隐私‑敏感视觉模型、雷达感知 |
| **自监督 / 大规模预训练** | 14、15、27、30、33、36、41、42、43、56、57、71、72 | 视觉‑语言预训练 (COSA)、全局‑局部 MAE、图像增广在神经渲染的兼容、Masked Transformer 训练 Diffusion、Procedural 3D 场景生成 (Infinigen)、跨模态知识蒸馏用于点云 (Seal) | 3D 重建、跨模态学习、视频理解、图像合成 |
| **三维感知与场景理解** | 8、9、17、24、26、32、34、36、37、44、45、50、60、63、67、73、74、82、84 | 细粒度时间建模 (SF‑TMN)、风格多样动作捕捉数据集、位置校正模块 (PCM) 对 UAV 距离估计、单目 3D 语义完成基准 (SSCBench)、大规模 CAD 标注 (CAD‑Estate)、事件相机标定 (E‑Calib)、统一 3D 占用 (UniOcc)、结构化裂纹分割、食物图像分割 (BEiT)、道路交叉口 3D 数据 (A9)、快速神经重光照 (TRHM)、可动画 3D 人体 (DreamHuman)、生成式社交姿态 (BUDDI)、通过眼睛反射重建视野外场景、城市逆渲染 (UrbanIR)、基于 Diffusion 的 3D NeRF 编辑 (Edit‑DiffNeRF) | 手术相位识别、动作捕捉、无人机避障、自动驾驶感知、建筑信息模型、事件相机、点云分割、道路监控、医学图像、食品图像、城市三维重建、娱乐/AR |
| **对抗鲁棒性与不确定性估计** | 22、38、39、43、53、58、70、71 | 高效非线性后处理、Diffusion‑Based 对抗防御、Enlarged Large Margin (ELM) 损失、DiffAug 增强、基础分割模型鲁棒性评估、开放词汇分割的 Diffusion、数据归因、跨模型通用神经元 (Rosetta Neurons) | 目标检测不确定性、对抗补丁防御、长尾分类、模型鲁棒性、跨模态生成 |
| **生成模型 / Diffusion 应用** | 21、34、44、56、57、58、64、67、68、69、70、78、82、83 | 多时步多阶段 Diffusion 特征 (MTMSD)、关系感知 Diffusion 进行海报布局、基于高通滤波的图像追踪、Mask‑Transformer 加速 Diffusion、Procedural 3D 场景、Open‑Vocabulary Segmentation (OVDiff)、双条件潜在 Diffusion (ArtFusion)、生成式社交交互 (BUDDI)、人类偏好评分 (HPS‑v2)、感知相似度度量 DreamSim、数据归因、R2‑Diff 运动细化、编辑 3D NeRF、检索‑驱动 VideoQA (R2A) | 语义分割、风格迁移、结构化数据增强、跨模态检索、文本‑图生成、医学影像、机器学习可解释性 |
| **机器人 / 自动驾驶感知** | 3、4、8、10、11、16、17、41、55、61、70、79、81、85 | 纹理‑一次性分割、NAS‑驱动假脸检测、时间建模手术相位、一次性路径学习、Multi‑frame Optical Flow (SplatFlow)、灾害变化检测、位置校正 (PCM)、动作敏感学习、雷达深度学习综述、单阶段视觉查询定位 (VQLoC)、音乐推荐、视频相似性检测、运动质量评估、FANET 监控 | 移动机器人、深度伪造检测、手术训练、自动驾驶、光流、灾害监测、无人机定位、视频检索、雷达感知、智慧城市监控 |

> **总体趋势**：    
- **大模型与隐私**：ViP 展示了在 ε=8 的 DP 预算下仍能保持 ImageNet 线性探测 55.7% 的实力，说明 **差分隐私与大规模视觉模型的兼容性** 正在成为热点。  
- **跨模态细粒度对齐**：从 CLIP‑style 对比学习的硬负样本 (5) 到 Token‑Guided Dual Transformer (1) 再到 Consistent Multimodal Contrastive (1) 以及语言‑only VLM 选型 (13) 均表明 **细粒度交叉模态对应** 正在从“粗粒度全局对齐”向“局部‑全局统一协同”迁移。  
- **自监督 & 多任务**：GL‑MAE (15) 通过全局‑局部掩码对齐、Knowledge Assembly (6) 对不完整标注的多任务学习、CANN (27) 在仅使用局部特征的情况下实现全局定位，体现 **自监督/半监督学习在多任务与稀缺标注情况下的效果提升**。  
- **生成式扩散模型的跨任务渗透**：从 3D 场景生成 (57) 到开放词汇分割 (58) 再到动画化 3D 人体 (63) 与风格迁移 (64)，“Diffusion + 条件/提示” 正成为 **多模态生成与视觉编辑的核心工具**。  
- **轻量 / 实时部署**：MOSTS (3)、APB (19)、SplatFlow (11) 与 One‑Shot Path Navigation (10) 等工作强调 **在资源受限平台（机器人、嵌入式、移动端）上的低时延高精度**。  
- **可解释性与公平性**：Rosetta Neurons (71) 与 Explainability of Disentangled Representations (28) 以及 Harvard Glaucoma Fairness (48) 显示 **跨模型可解释性、知识迁移与公平学习** 正在受到关注。  

---  

## 2️⃣ 代表性工作深度解析  

### 2.1 **Efficient Token‑Guided Image‑Text Retrieval (TGDT + CMC) – 论文 [1]**  
- **核心贡献**：首次在同一框架中统一 **粗粒度全局向量** 与 **细粒度局部 token** 表示，模拟人类“整体 + 局部”理解方式。  
- **方法亮点**：  
  - **Token‑Guided Dual Transformer (TGDT)**：两条同构 Transformer（图像、文本）分别生成全局 CLS token 与局部 token 序列。  
  - **Consistent Multimodal Contrastive (CMC) loss**：在统一嵌入空间上强制 ** intra‑modal**（图像‑图像、文本‑文本）与 ** inter‑modal**（图像‑文本）语义一致性。  
  - **两阶段推理**：先用全局相似度快速过滤，再用局部交叉相似度精细排序，显著降低检索时延。  
- **实验**：在 Flickr30K、MSCOCO‐IR 等公开检索基准上 **state‑of‑the‑art**，且 **推理时间比传统两塔模型快 5‑10 倍**。  
- **影响**：提供了 **跨尺度检索** 的新范式，对后续细粒度对比学习（如论文[5]）有直接启示。  

### 2.2 **Graph Convolution based Efficient Re‑ranking (GCR / GCRV) – 论文 [2]**  
- **核心贡献**：把 **后处理重排** 重新表述为 **图卷积网络 (GCN) 的特征传播**，不再依赖两两距离比较的 O(N²) 开销。  
- **技术细节**：  
  - 将检索结果视作图的节点，边权由 **邻居相似度** 给出；特征在图上进行 **同步/去中心化传播**，可并行实现。  
  - **跨摄像头扩展**：在跨视角检索中引入跨相机亲和矩阵，进一步提升 Person Re‑ID 精度。  
  - **视频版 GCRV**：为轨迹引入 **profile vector**，在时间维度上进行图卷积。  
- **实验**：7 大基准（图像检索、Person Re‑ID、Video Re‑ID）均刷新纪录，且 **推
