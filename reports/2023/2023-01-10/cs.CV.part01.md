# 2023-01-10 · cs.CV · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑01‑10 cs.CV 当日研究动态报告  

## 一、整体热点概览  

| 方向 | 关键议题 | 代表性工作（篇号） |
|------|----------|-------------------|
| **低资源/少样本跨模态学习** | 利用公开资源、字典或少量标注实现高效识别；少标签或无标签情况下的自监督/半监督方法。 | ① Metric Compatible Training（1） ② Few‑shot Sign Language（2） ③ Pseudo‑Negative Semi‑Supervised Learning（11） |
| **Diffusion 模型在视觉生成与攻击中的全能化** | 将 Latent Diffusion、DDPM 等扩散模型用于音频驱动的人像动画、面部融合攻击、视频编辑等，多任务、跨身份、无需微调。 | ③ DiffTalk（3） ④ Modiff（9） ⑤ Diffusion‑based Face Morphing（18） ⑥ Speech‑Driven Video Editing（25） |
| **大规模检索与模型兼容性** | 在检索系统中实现模型升级后不重新计算全部特征，兼顾查询侧兼容与图库侧兼容的在线回填（online backfilling）。 | ① Metric Compatible Training（1） |
| **3D 感知、自动驾驶与地图构建** | 提升 LiDAR/多视角 3D 检测效率、精度；端到端向量化 HD Map 学习；从单目图像恢复道路拓扑；实时形变物体追踪。 | ⑦ Dynamic Grained Encoder（6） ⑧ FrustumFormer（23） ⑨ RVCDet（14） ⑩ Pix2Map（20） ⑪ InstaGraM（24） ⑫ ROBUSfT（13） |
| **可解释性、鲁棒性与评估方法** | 对 IR 小目标、NeRF、语义分割等任务的评价指标进行重新审视；通过学习动态（forgetting）解释模型行为；评估 NeRF 对噪声的脆弱性。 | ④ IR‑STD 评估（4） ⑤ NeRF 稳健性基准（15） ⑥ NeRF Codebooks（16） ⑦ Forgettable Learning Dynamics（19） |
| **安全与隐私** | 对生物特征识别系统的对抗攻击；利用随机正交矩阵对图像进行加密后仍保持分类性能；基于姿态的身份匿名化。 | ⑧ AdvBiom（10） ⑨ 隐私保护 ConvMixer（8） ⑩ 姿态匿名化（22） |
| **高效 Transformer 与轻量化网络** | 通过稀疏查询、动态分配、Mask‑Auto‑Labeling 等手段在保持精度的前提下降低计算量。 | ⑥ Dynamic Grained Encoder（6） ⑦ Mask Auto‑Labeler（12） ⑧ ViT 在 NeRF 中的对比（15） |
| **特定行业应用** | 城市交通流、无人机实时队列检测、城市时空数据填补、抗议图像多标签分类、牲畜分娩预警。 | ⑨ Real‑Time EOQ Detection（26） ⑩ Urban Data Imputation（21） ⑪ Protest Activity Classification（17） ⑫ Calving Sign Detection（28） |

> **科普提示**：上述方向中，*低资源学习*指在标注稀缺或数据昂贵的场景下仍能训练出有效模型；*Diffusion 模型*是一类通过“逐步加噪—去噪”产生高质量图像/视频的生成模型；*在线回填*是指在检索系统更新模型后，逐步、无停机地替换老旧的特征向量。  

---

## 二、热点方向深度解析 & 代表性工作  

### 1. 低资源 / 少样本 / 半监督学习  

| 论文 | 主要贡献 | 方法亮点 | 实验/数据集 |
|------|----------|----------|--------------|
| **[1] Metric Compatible Training for Online Backfilling** | 提出 **在线回填（online backfilling）** 框架，使得在模型升级期间逐步替换图库特征而不牺牲最终检索效果。 | (1) **距离排序合并**（distance rank merge）实现旧/新特征的直接混合；(2) **反向变换模块**+**度量兼容对比学习** 让旧模型距离空间与新模型兼容，无额外计算。 | 在四个公开检索基准（如 Revisited Oxford、Paris）上验证，分别在不同规模和不同回填进度下保持或提升 mAP。 |
| **[2] Few‑shot Sign Language Recognition with Online Dictionaries** | 首个使用 **在线文字‑视频词典**（如 UWB‑SL‑Wild）进行少样本手语识别的工作。 | (1) 收集并开源 **UWB‑SL‑Wild**（真实网络爬取的视频，涵盖多语言）; (2) **姿态‑基架构** + **跨词典传迁学习**； (3) 提出 **Few‑shot 训练策略**，直接利用字典中的少量实例。 | 在 ASLLVD‑Skeleton 与 ASLLVD‑Skeleton‑20 上分别取得 **30.97 %** 与 **95.45 %** 的 Top‑1 精度，显著优于已有基线。 |
| **[11] Semi‑Supervised Learning with Pseudo‑Negative Labels** | 引入 **伪负标签（pseudo‑negative）** 代替传统的高置信度伪正标签，以利用低置信度样本。 | 双模型相互生成 **负标签**，并在每轮迭代后角色互换；通过 **负标签选择机制** 只保留可靠负样本；实现更充分的未标记数据利用。 | CIFAR‑10（仅 1000 / 4000 标注）误差率分别降至 **9.35 %** / **7.94 %**；MNIST（仅 20 标注）误差率 **0.81 %**，显著领先同类方法。|

**趋势解读**  
- **跨模态 / 在线资源** 正成为少样本学习的主要突破口（字典、网络爬取数据）。  
- **负标签学习** 为半监督提供了新的视角，避开了伪正标签导致的错误传播。  

---

### 2. Diffusion 模型在视觉生成、编辑与攻击中的全能化  

| 论文 | 任务 | 创新点 | 关键技术 | 数据/评价 |
|------|------|--------|----------|----------|
| **[3] DiffTalk** | **音频驱动的人像动画**（Talking‑head） | 将 **Latent Diffusion** 视作**时序去噪**过程；引入 **参考人脸图像 + 关键点** 作为条件，实现 **身份无关** 的泛化。 | 1) **音频‑条件的时序噪声预测**；2) **多模态控制（人脸、姿态）**；3) **分辨率可扩展**设计。 | 在多个公开说话头数据集（如 VoxCeleb2）上实现 **高保真同步**，对未见身份零微调即能生成。 |
| **[9] Modiff** | **动作条件 3D 骨架运动生成** | 首次将 **DDPM** 用于 **可变长度**、**类别条件**（动作标签） 的 3D 动作合成。 | 1) **类条件噪声预测**；2) **多骨架序列生成**；3) **动作标签嵌入**。 | 在 **NTU‑RGB+D** 大规模动作数据集上超过所有现有基准（如 **GMM‑VAE**、**Motion‑GAN**）。 |
| **[18] Leveraging Diffusion For Strong and High Quality Face Morphing Attacks** | **人脸融合攻击** | 采用 **Diffusion‑based 生成器** 以提升融合图像的视觉真实性（低 FID）并强化攻击成功率。 | 1) **扩散噪声调控**实现双身份特征融合；2) **新颖强度度量**评估不同攻击方式；3) 与 **GAN** 与 **Landmark** 方法对比。 | 在 **FR** 系统（ArcFace、CosFace）上显著提升 **FAR**，且对现有 **Morph‑Attack 检测器** 更具隐蔽性。 |
| **[25] Speech Driven Video Editing via an Audio‑Conditioned Diffusion Model** | **音频驱动的视频编辑**（嘴唇同步） | 端到端 **Diffusion** 直接在像素层面生成同步口型，省去 **关键点 / 3D 面模型** 预处理。 | - **音频 Mel‑spectrogram** 作为条件；- **去噪扩散** 预测每帧像素变化；- **多说话人** 兼容。 | 在 **CREMA‑D** 数据集上完成单/多说话人编辑实验，展示可行性。 |

**趋势解读**  
- **Diffusion** 已从“仅限图像生成”扩展到 **音频驱动**、**3D 动作**、**攻击** 等多模态、跨领域任务。  
- 通过 **多条件控制**（音频+图像/姿态）实现 **身份/风格无关的生成**，在实用系统（如虚拟主播、电影特效）中具备直接落地潜力。  

---

### 3. 大规模检索与模型兼容性  

| 论文 | 研究问题 | 关键方案 | 实验体现 |
|------|----------|----------|----------|
| **[1] Metric Compatible Training for Online Backfilling**（已列） | 检索系统升级时的 **图库回填成本** 与 **服务停机**。 | 通过 **度量兼容对比学习** 让新旧模型在相同相似度尺度下工作；**距离排序合并**实现在线渐进式替换。 | 四大检索基准在 **90%+** 回填完成度时已接近新模型的最终 mAP，且回填过程无额外计算开销。 |

**趋势解读**  
- 传统的 **向后兼容（backward‑compatible）学习** 只解决查询端，**向前兼容（forward‑compatible）**（即图库）正成为商业检索系统的关键需求。  

---

### 4. 3D 感知、自动驾驶与地图构建  

| 论文 | 任务 | 方法要点 | 数据/性能 |
|------|------|----------|-----------|
| **[6] Dynamic Grained Encoder for Vision Transformers** | 提高 ViT 在视觉任务中的 **计算效率** | **稀疏查询** + **自适应粒度** 对每个图像区域分配不同数量的查询；兼容多数 ViT 架构。 | 在 ImageNet、COCO 上 **40‑60%** FLOPs 减少，分类/检测精度几乎不降。 |
| **[14] Rethinking Voxelization and Classification for 3D Object Detection** | 兼顾 **实时性** 与 **精度** 的 LiDAR 检测 | **快速动态体素化器** 为 Pillar‑based 网络提供高效体素化；**轻量检测子头** 过滤误检提升精度。 | 在 KITTI / nuScenes 上实现 **实时（> 30FPS）** 检测，mAP 提升约 **2‑3%**。 |
| **[23] FrustumFormer** | 多视角 3D 检测的 **特征转化** 与 **实例感知** | 通过 **实例裂体（instance frustum）** 与 **自适应占用掩码** 对视图特征进行重点抽样；加入 **时间裂体交叉** 降低不确定性。 | 在 nuScenes 上刷新 **SOTA**（AP 71.3%），尤其对远距目标提升显著。 |
| **[20] Pix2Map** | **从单视角图像检索城市道路拓扑** | 将 **图像 → 路网图** 建模为 **跨模态检索**，学习图像与离散图（节点/边）共嵌入空间。 | 在 Argoverse 上实现 **> 80%** 的 Top‑1 检索准确率，对未见道路同样有效。 |
| **[24] InstaGraM** | **向量化 HD Map** 的端到端学习 | **实例级图** 表示（顶点/边） + **图神经网络** 关联模块，实现多几何形状的可扩展学习。 | 在公开 HD Map 数据上 **mAP 提升 1.6**，长程配置下提升 **4.8**。 |
| **[13] ROBUSfT** | **单目形变物体实时 3D 重建**（Shape‑from‑Template） | 基于 **模板+纹理 + 变形律
