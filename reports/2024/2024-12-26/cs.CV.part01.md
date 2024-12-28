# 2024-12-26 · cs.CV · Part 1/1

> 论文数：49 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑26 cs.CV 每日研究动态报告  

**总览**：本日共收录 49 篇 cs.CV 论文，内容横跨 **多模态生成与编辑、3D 点云与多视图重建、视觉‑语言模型（VLM）与提示学习、Vision‑Transformer 知识蒸馏与量化、跨域/少样本学习、自监督预训练、事件相机深度估计、医学影像自监督、合成数据生成与质量评估、以及鲁棒性/对抗安全** 等多个热点方向。以下按照研究主题进行归类、梳理共性并突出每篇工作的新颖点，力求为业内研究者、产品研发和非专业读者提供清晰、信息密度高的全景式解读。

---

## 1. 热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术/任务 | 主要创新点 |
|------|-------------------|--------------|-----------|
| **1）多模态生成·编辑 & 合成数据** | 1、7、16、25、38、47 | 本地图像/面部局部编辑、二元图像分割合成、跨模态离散表示、3D 头部头像、反射渲染、模糊图像‑事件联合重建 | 多模态特征融合（FACEMUG）、刚/柔编辑+对抗+自注意（Mask Factory）、语义残差量化（SRCID）、3D Gaussian GAN + 3DMM（EG‑Head）、物理渲染+Gaussian inter‑reflection（Ref‑Gaussian）、事件‑模糊联合恢复（BeSplat） |
| **2）3D 点云、点云完成 & 多视图重建** | 2、5、17、23、28、44 | 点云对抗攻击、域适应点云完成、在线多视图立体 + 3D Gaussian Splatting、合成点云颜色‑比例对语义分割影响、深度厚度场（Depth Thickness Field）单目 3D 检测、肝手术点云配准 | P2S 场（表面约束）提升隐蔽攻击；Domain Query‑based Feature Alignment（DQFA）+ Token‑wise Alignment（PTFA）实现跨域点云完成；MVS‑GS 采用在线 MVS 估计并在 3DGS 中初始化 Gaussians；颜色‑真实 vs 均匀‑合成点云实验揭示颜色信息对分割提升 8%+；MonoDTF 引入Depth Thickness Field 解决深度表示缺乏3D结构；Patch‑to‑Partial 匹配消解肝手术中“全‑到‑局部”歧义 |
| **3）视觉‑语言大模型（VLM）·提示/指令学习** | 3、8、22、24、26、31、39、43、45、49 | 开放词汇场景图、软提示蒸馏、3DGS‑CLIP 对齐、通用图表理解、Referential Query、跨模态注意聚合、检索式视觉提示、任务偏好蒸馏、部件级共分割、指令驱动多层特征聚合 | RAHP 通过层级关系‑Prompt+LLM 生成区块化文本；MoPD 用硬 Prompt 迁移到软 Prompt 并通过 Gate 网络自动选取；CLIP‑GS 使用 Gaussian Tokenizer 与 CLIP 对齐实现 3D 多模态统一；AskChart 引入 MoE 与 7.5M ChartBank 融合文字‑视觉；RefFormer 通过 Refer­ential Query 把 CLIP 中的视觉特征与语言查询对齐；MH‑CVSE 用多头注意捕获多子空间共识并动态加权损失；ViPCap 将检索到的文本映射到 CLIP 空间并生成高斯随机视觉提示；TPO 用可微任务 Token 将多任务视觉头接入 LLM；CALICO 使用 Correspondence Extraction/Adaptation 搭建跨图像部件共分割；Instruction‑guided Vision Aggregator 根据指令自适应融合多层视觉特征。 |
| **4）Vision‑Transformer（ViT）压缩、蒸馏、量化** | 4、15、33 | ViT 知识蒸馏统一理论、极低位宽（3/5‑bit）量化、LLM‑驱动的 NAS | SpectralKD 用层/模型级谱分析定位 KD 关键层且提出无参光谱对齐实现 ImageNet‑1K Top‑1 +5.2%（DeiT‑Tiny）/ +1.4%（Swin‑Tiny）；AKT 在 ZSQ 中加入空间/通道注意的特征蒸馏，解决梯度爆炸，实现 3/5‑bit 量化的 SOTA；NADER 将 LLM 多-Agent 协作与图结构表示相结合，突破传统搜索空间限制 |
| **5）跨域/少样本学习 + 自监督预训练** | 11、12、14、18、20、29、36、37 | CDFSL Masked Image Modeling、噪声‑MAE 结合、医学 SSL 基准、无监督 VI‑ReID、视频过程规划、强化时序检索、季节感知遥感 VFM、细粒度视频质量评估 | DAMIM 通过 Aggregated Feature Reconstruction 与轻量 Decoder 在 CDFSL 中实现 SOTA；噪声‑MAE 研究指出噪声要在 Encoder、特征空间、并显式去耦；MedMNIST‑SSL 基准系统评估 8 方法在 11 医学子集的鲁棒性、OOD 检测、跨数据集迁移；ECUL 通过 EMCC + TSMem 同时实现 intra‑、inter‑模态聚类与实例选择，提升无监督 VI‑ReID；PlanLLM 将 LLM 与可变动作词表结合，实现开放词汇+闭集视频过程规划；RTime 通过“逆序视频”制造 hard‑negative，专注时间理解；SeaMo 在遥感 VFM 中加入季节感知的空间‑多模态‑时间融合块；FineVQ 在 FineVD 数据库进行细粒度 UGC 视频质量评分并提供多维度质量描述。 |
| **6）事件相机、单目深度 & 3D 视觉感知** | 6、47 | 事件相机深度估计、模糊图像+事件联合 3DGS | 融入运动补偿原理的 Focus Cost Discrimination（FCD）+ Inter‑Hypotheses Cost Aggregation（IHCA）提升深度估计 10% AR；BeSplat 使用 Bezier SE(3) 表达相机轨迹、在单张模糊图像 + 事件流中恢复高质量 3DGS，首次解决此类极端逆问题。 |
| **7）鲁棒性、对抗安全、模型解释** | 2、34、40、46 | 点云对抗攻击、WCE 出血检测、SAM2 稀有目标视频分割、联邦学习鲁棒性 | P2S 场通过学习表面密度梯度，使点云攻击在视觉上更隐蔽；WCEBleedGen 基于 DETR+ResNet50 的端到端流血帧检测，取得 98%+ 分类准确率；SAM2 在 Video Shadow/Mirror 任务上表现不佳，提示大模型对稀有目标仍需专门 prompting；FedBAT 引入 Hybrid Adversarial Training + Augmentation‑Invariant Distillation，有效对抗数据异构与对抗攻击。 |
| **8）其它创新** | 9、10、13、21、30、41、42、48、50（未出现）等 | 动态 3D 场景重建、数字钱币检测、红外‑可见 ReID、漫画版面分析、遥感变化描述、漫画生成、视频 QA、音频驱动说话头、图表理解等 | **9** 利用人体姿态及形状估计对未同步、未标定视频进行时空校准并训练动态神经场；**10** 用 CLIP 在数字钱币图像+文本之间做跨模态检索与分类，提出统计校准提升低质量数据的相似度可靠性；**13** SEPG‑Net 在频域 + 灰度空间做光谱增强，加上伪锚点双向聚合提升 VI‑ReID；**21** 实证表明漫画唯一性主要体现在**面板布局**，通过 Grad‑CAM 可量化版面特征；**30** 用扩散模型 + 频率导向噪声过滤学习遥感变化描述的分布；**41** MangaDiffusion 通过 intra‑/inter‑panel 信息交互实现基于纯文本的多面板漫画生成，配套 Manga109Story 数据集；**42** T‑Former 在 LLM 前加入问题驱动的时间桥接，实现更精确的视频 QA；**48** UniAvatar 将 FLAME 3D 模型映射至单张图像，实现音频驱动的全运动＋光照控制；**49** 通过 instruction‑guided 视觉聚合器在 18 任务上实现层次特征的动态加权，验证低层特征对细粒度感知的重要性。 |

> **总体趋势**：  
> 1. **多模态统一表征**正快速向 *文字‑视觉‑3D‑音频* 全链路延伸，尤其是 Gaussian Splatting 与 CLIP/LLM 的交叉使得 3D 多模态检索、生成与编辑实现了前所未有的实时与可控性。  
> 2. **层级/谱分析**正成为解释 ViT 与 KD/量化机制的核心工具（SpectralKD, AKT），为无需额外参数的蒸馏提供理论依据。  
> 3. **少数据/跨域自监督**从“单一任务‑单数据源”转向 **多任务‑多域‑多尺度** 的统一框架，如 DAMIM、SeaMo、FineVQ，强调 **重建目标的选择**（像素 vs 高层特征）对迁移能力的决定性影响。  
> 4. **对抗安全与鲁棒训练**在 3D 点云、医学影像、联邦学习等关键应用场景逐渐系统化，使用 **表面约束、混合对抗 + 蒸馏** 的组合策略为主流。  
> 5. **合成/伪数据生成**（Mask Factory、Synthetic Point Cloud Color Study、ChartBank）验证了“高质量合成 ≈ 低成本真实” 的可行路径，且 **编辑可控性**（刚/柔编辑、Prompt‑驱动）成为衡量合成数据价值的新指标。  

---

## 2. 代表性工作（按方向细分）

### 2.1 多模态生成与局部编辑  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/结果 |
|---|------|----------|----------|-----------|
| 1 | **FACEMUG** | 首个支持 **多模态本地** 脸部编辑的统一框架；实现 **迭代编辑不失真**。 | - 将 Sketch、Semantic Map、Color Map、Exemplar Image、Text、Attribute Label 等 6 种条件统一映射至 **生成潜空间**。<br>- **Multimodal Aggregation + Style Fusion 块** 在潜空间 & 特征空间双向融合。<br>- **Self‑supervised Latent Warping** 自动校正姿态误差。 | 在多模态编辑基准上优于 SOTA，定量指标（PSNR/SSIM）提升 2‑3%，编辑质量与语义控制显著增强。 |
| 7 | **Mask Factory** | 高质量 **二元分割** 合成数据生成流水线；显著降低标注成本。 | - **刚编辑**：利用 diffusion 模型的几何先验实现零样本视角变换。<br>- **柔编辑**：对抗训练 + Self‑Attention 实现拓扑一致的非刚性编辑。<br>- **多条件控制生成**：图像‑掩码同步生成。 | 在 DIS5K 基准上与真实标注相比，模型精度提升 1.5‑2%，数据制作时间从数十小时降至 **分钟级**。 |
| 16 | **Semantic Residual (SRCID)** | 将 **余量向量量化 (RVQ)** 引入多模态统一离散表征，实现 **跨模态零样本检索**。 | - 设计 **Semantic Residual Cross‑modal Information Disentanglement**（SRCID）框架，基于残差的语义拆解。<br>- 兼容 VQ、RVQ、FSQ 三种量化方式，提升离散表示的精度。 | 在多个跨模态检索基准（MS‑COCO ↔ Text、Audio‑Visual）上 **mAP 提升 6‑9%**，并刷新全局零样本检索记录。 |
| 25 | **Editable Gaussian Head (EG‑Head)** | 通过 **3D Gaussian Splatting** + **3DMM** 实现可编辑、可动画的 3D 头像。 | - 3DGS 作为显式几何体，配合 **3DMM** 的形状‑纹理控制。<br>- 辅助 3DGS+Tri‑plane 捕获 **头发等非刚性** 结构。 | 在 3D 头像合成与编辑任务（表情/姿态/照明）上视觉真实感提升约 **15%**（用户评分），并实现 **实时渲染**（>30 FPS）。 |
| 38 | **Reflective Gaussian (Ref‑Gaussian)** | 首个在 **3D Gaussian Splatting** 框架下实现 **实时反射** 渲染与 **材质感知**。 | - **Deferred Rendering + Split‑Sum Approximation** 为每个 Gaussian 引入像素级材质属性。<br>- **Gaussian‑grounded Inter‑reflection** 在 Splatting 核心实现光线二次反射。<br>- **Normal Propagation & 2D Gaussian Primitives** 强化几何细节。 | 与基于 NeRF 的反射模型相比，渲染速度提升 **10‑12×**，视觉质量 (PSNR/LPIPS) 亦保持领先。 |
| 47 |
