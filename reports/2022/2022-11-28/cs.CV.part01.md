# 2022-11-28 · cs.CV · Part 1/1

> 论文数：72 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑28 计算机视觉（cs.CV）研究动态报告**  
（共 72 篇论文，全文基于标题与摘要，未加入任何外部推断）

---

## Ⅰ. 热点概览

| 大类 | 关注点 | 代表性工作 |
|------|--------|-----------|
| **对抗鲁棒与安全** | 生成视觉上难以察觉且具有高置信度的对抗样本；检视条件批归一化的副作用；半监督二分类的安全学习 | AdvINN、Pitfalls of CBN、Semi‑supervised binary classification |
| **多模态检索与跨模态学习** | 视频搜索/检索、音频‑视觉源定位、视觉‑语言表示、跨语言/跨模态对齐 | TRECVID 改进、Mix and Localize、VLTinT、SLAN、DQ‑DETR、OpenScene、SgVA‑CLIP |
| **生成模型与文本‑图像桥接** | 文字驱动图像生成、面部/全身 Avatar、超分辨率风格迁移、3D GAN 反演、任意风格迁移、卫星图像生成 | CLIP2GAN、High‑fidelity Facial Avatar、MicroAST、Conditional Progressive GAN、High‑fidelity 3D GAN Inversion |
| **3D 重建、点云与几何学习** | 神经辐射场、非 Lambertian 多光谱光度立体、点云操作 NAS、3D 实例分割、人体全身姿态标注 | NeuralMPS、Fast‑SNARF、PIDS、SPFormer、H3WB、In‑Hand 3D 扫描 |
| **语义分割 / 医疗图像** | 半监督、类不平衡、频域/空间域域适配、拓扑保持、标签分辨率不匹配 | Semi‑Supervised Confidence‑Level Contrastive Discrimination、FsaNet、Topologically faithful segmentation、Handling Image‑Label Resolution Mismatch |
| **模型校准、可信度与公平性** | 类别自适应校准、置信度评估一致性、面部图像质量偏差 | CALS、A Visual Active Search Framework（可信度评估）、Assessing Bias in FIQA |
| **高效轻量化与部署** | 轻量特征提升、快速视频异常检测、低功耗镜像检测、实时人像风格化、低资源自监督 | FeatureBooster、Lightning Fast Video Anomaly Detection、Efficient Mirror Detection、Realtime Portrait Stylization、FsaNet |
| **持续学习、元学习与 curriculum** | 记忆保持、元学习的 shot 策略、教学式 curriculum、渐进学习 | Progressive Learning without Forgetting、Rethinking the Number of Shots in Robust MAML、Learning to Learn、Curriculum Designer |
| **评估基准与工具** | 通用视觉理解基准、失效检测评估、度量学习即服务、视频篡改检测 | G‑VUE、A Call to Reflect on Evaluation Practices for Failure Detection、Metric Learning as a Service、VideoFACT |
| **遥感、地理定位与大规模数据** | 大规模遥感预训练、Guidebook‑驱动定位、视觉‑语言大模型零样本 | SatlasPretrain、G³、OpenScene、Geolocation via Guidebook Grounding |

---

## Ⅱ. 细分方向及代表性工作

### 1. 对抗样本与模型安全

| 序号 | 论文 | 方法核心 | 任务/场景 | 数据集/实验 |
|------|------|----------|----------|--------------|
| 1 | **Imperceptible Adversarial Attack via Invertible Neural Networks** | 利用可逆神经网络的信息保持特性，在生成对抗样本时同步 **添加目标类别语义信息** 与 **削减原类别判别信息**，实现更高的视觉不可察觉性与鲁棒置信度。 | 对抗样本生成（图像分类） | CIFAR‑10 / CIFAR‑100 / ImageNet‑1K，实验显示比最新方法更不易被感知且更鲁棒。 |
| 10 | **Pitfalls of Conditional Batch Normalization for Contextual Multi‑Modal Learning** | 系统评估 CBN 在视觉‑语言/医学多模态学习中的效果，发现 CBN 可能导致视觉特征几乎消失，产生**shortcut learning**。 | 多模态学习（鸟类分类、癌症组织分类） | 对鸟类自然图像和组织学图像做大量实验，展示 CBN 在多数情况下不如仅使用视觉特征。 |
| 18 | **Semi‑supervised binary classification with latent distance learning** | 用 **随机 k‑pair cross‑distance** 约束在角度空间内拉大类间距离、压紧类内距离；通过少量标记实现二分类，无数据增强。 | 二分类（工业、医学等） | 四个公开二分类数据集，10% 标注下与全监督相近。 |

**趋势**：对抗安全从 “原始像素扰动” 向 “语义层面注入” 迁移；与此同时，研究者开始审视 **多模态增强手段（如 CBN）** 是否真的提升模型稳健性，提出了更细致的 **特征可解释性评估**。

---

### 2. 多模态检索、视频理解与跨模态表示

| 序号 | 论文 | 方法亮点 | 任务/场景 | 数据集 |
|------|------|----------|-----------|--------|
| 2 | **Renmin University of China at TRECVID 2022** | 两大创新：① **Lightweight Attentional Feature Fusion (LAFF)** 进行早/晚期、文本/视频多特征融合；② **Bidirectional Negation Learning (BNL)** 通过正负描述三元组学习含否定词的检索。 | 视频检索（Ad‑hoc Video Search） | MSR‑VTT、TGIF、VATEX、V3C1（自动字幕） |
| 4 | **Mix and Localize** | 利用 **对比随机游走** 在图像‑声音节点间构建跨模态相似度，实现 **多声源分离 + 空间定位**。 | 声源定位（音‑视） | 乐器与人声混合数据 |
| 14 | **VLTinT** | 首次将 **视觉‑语言三模态**（全局视觉、局部视觉主体、语言场景）组成 VL 特征；采用 **Transformer‑in‑Transformer** 捕获事件间语义连贯；引入 **VL 对比损失** 对齐嵌入。 | 视频段落字幕生成 | ActivityNet Captions、YouCookII |
| 45 | **DQ‑DETR** | **双查询（dual query）** 同时从图像与文本抽取特征，实现 **短语提取 + 对象定位**（PEG）并提出 **CMAP** 评价指标。 | 视觉‑语言对齐（短语定位） | RefCOCO、RefCOCO+、RefCOCOg |
| 46 | **G³: Geolocation via Guidebook Grounding** | 通过 **guidebook 文本** 提取线索并在图像上 **注意力监督**，实现基于国家级标签的定位；相较仅图像模型提升 5% Top‑1。 | 图像地理定位 | StreetView + GeoGuessr guidebook 数据 |
| 71 | **SLAN** | **Self‑Locator** 通过 **region filter + adaptor** 在无额外金标的情况下实现文本‑驱动的区域定位，提升跨模态检索。 | 跨模态检索（图文） | COCO 检索、文本‑图像检索任务 |
| 54 | **OpenScene** | 将 CLIP 特征直接映射到 **3D 点云**，实现 **零标签、开放词汇** 的 3D 场景理解（语义分割、材料、活动等）。 | 3D 场景理解（零样本） | 多场景 3D 数据集 |
| 58 | **High‑fidelity 3D GAN Inversion** | **伪多视图 + 可见性分析** 保留可见纹理，利用生成 priors 填补遮挡，支持 **属性编辑** 与 **新视图渲染**。 | 单图像 3D 重建 | 各类真实图像，实验对比多种 3D GAN 反演方法 |
| 69 | **In‑Hand 3D Object Scanning from an RGB Sequence** | **隐式表面 + 动态姿态优化**，不依赖已知相机‑物体相对位姿；使用 **分段增量优化** 提升收敛。 | 手持 3D 扫描 | 纹理/无纹理对象实验，较经典方法有显著提升 |

**趋势**：  
- **跨模态特征融合** 正从 “单一模态特征拼接” 走向 **结构化、层次化的注意力/对比学习**（如 LAFF、VLTinT、SLAN）。  
- **语言引导** 不再局限于检索，而是直接参与 **视觉任务的定位与推理**（Guidebook、DQ‑DETR、OpenScene）。  
- **自监督对比随机游走、对比学习** 成为在缺乏标注的音‑视、视频‑语言任务中的主流手段。

---

### 3. 文本‑图像生成与风格迁移

| 序号 | 论文 | 关键技术 | 生成任务 | 数据 / 实验 |
|------|------|----------|----------|-------------|
| 3 | **CLIP2GAN** | **CLIP↔StyleGAN 映射网络**：自监督训练图像‑CLIP 特征→StyleGAN latent，推理时换成 **CLIP 文本编码**；属性编辑通过线性相加实现。 | 文本驱动图像生成、属性编辑 | 多种数据集，显著超越前作。 |
| 7 | **High‑fidelity Facial Avatar Reconstruction from Monocular Video** | **3D‑GAN 生成先验**（低维子空间）+ **个性化生成子空间学习**，支持任意驱动信号（RGB、3DMM、音频）进行 **姿态/表情重演**。 | 单目视频面部 Avatar | CIFAR‑10/100/等（误写），实际实验在多视频数据上表现优于现有 NeRF 方法。 |
| 35 | **Conditional Progressive GAN for satellite image generation** | **缺块生成** → **Wasserstein auto‑encoder** 提取三邻接块 latent，逐步 **条件迭代扩展** 生成高分辨率卫星图。 | 高分辨率卫星图像生成（用于洪水检测） | UNOSAT 数据集，生成图像用于下游任务评估。 |
| 37 | **MicroAST** | **轻量微编码器‑解码器**，放弃 VGG 预训练；使用 **双调制信号 + 对比损失** 进行风格编码；实现 **4K 超分辨率** 实时迁移。 | 任意风格迁移（超分辨率） | 与 SOTA 比较，显著更快、更小。 |
| 59 | **Hand‑Object Interaction Image Generation** | **HOGAN**：构建 **手‑物统一表面空间**，显式建模自/互遮挡；**分裂‑合并** 纹理生成。 | 手‑物交互图像生成 | HO3Dv3、DexYCB 两大数据集。 |
| 52 | **Action‑GPT** | 将 **大语言模型 (LLM)** 用 **精心 Prompt** 生成细粒度动作描述，再喂入动作生成模型（VAE / MotionCLIP）。 | 文本‑到‑动作生成 | 生成质量显著提升，支持零样本。 |
| 70 | **SuS‑X: Training‑Free Name‑Only Transfer of Vision‑Language Models** | **SuS** 统计类名在 CLIP 语义空间的分布；**TIP‑X** 通过类名映射完成 **无图像微调** 的零样本推理；同样适用于 **few‑shot**。 | CLIP 零样本/few‑shot 分类 | 19 个基准数据集，均创 SOTA。 |

**趋势**：  
- **跨模态嵌入桥接**（CLIP↔GAN、LLM→动作）成为文本驱动生成的核心手段。  
- **轻量化、分层调制**（MicroAST、SuS‑X）让高分辨率、实时生成成为可能。  
- **属性编辑、姿态驱动** 等 **可控生成** 越来越受到关注，尤其在面部 Avatar 与卫星图像领域。

---

### 4. 3D 重建、点云与几何学习

| 序号 | 论文 | 方法要点 | 目标 | 实验 |
|------|------|----------|------|------|
| 6 | **Interactive Visual Feature Search** | 交互式可视化工具，用户选取图像 ROI → 在数据集中检索 **模型特征相似** 的图像。 | 可解释性、医学/野生动物分类 | 多场景实验展示不同模型行为。 |
| 31 | **DeepAngle** | 基于 **深度网络** 直接回归 **接触角**（CT 角），对比传统体素化计算，提高 R² 5‑16% ，速度提升 20 倍。 | 3D 多孔材料接触角测量 | 合成 & 真实 CT 数据。 |
| 36 | **NeuralMPS** | **光谱反射分解** + **非 Lambertian CPS** 思路，将 **多光谱光度立体** 转化为 **已知光强的传统光度立体**，使用深度网络学习。 | 多光谱光度立体（非 Lambertian） | 合成 & 实测场景。 |
| 51 | **Fast‑SNARF** | **快速根求解 + 体素搜索** 加速 **SNARF** 的对应寻找，提升 150×；支持 **迭代迭代形变** 与 **皮肤权重** 学习。 | 关节化神经场（人体） | 对比 SNARF，显著加速且保持精度。 |
| 53 | **Efficient Mirror Detection** | **HetNet** 利用 **多层异构模块**（低层强度、 高层语义）+ **MIC**、**RSL**；速度 6.64×，精度提升。 | 镜面区域检测（实时） | 两大镜面数据集。 |
| 55 | **SuperFusion** | **多层 LiDAR‑Camera 融合**：LiDAR 深度提升图像深度估计，图像特征指导 **远程 LiDAR 预测**；覆盖 30‑90 m 范围。 | 长距离 HD 地图生成 | nuScenes
