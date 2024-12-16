# 2024-12-15 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑15 cs.CV 日度研究动态报告  

**共计 45 篇论文**（第 1/1 部分），涵盖 **低层视觉、视频理解、跨模态大模型、3D/VR 生成、医学影像、可解释/公平性、生成式 AI 与评估基准** 等多个热点。下面按研究主题归类、先概览共性，再逐篇解读核心贡献、方法细节、实验场景及值得关注的趋势。

---

## 1️⃣ 热点方向概览  

| 方向 | 代表性论文（编号） | 关键技术关键词 | 主要任务/应用 |
|------|-------------------|----------------|---------------|
| **低层视觉与图像恢复** | 1、6、10、23、33、40 |  Residual Star Module、SAM、Diffusion、State‑Space Model (Mamba)、Normal Flow | 图像去雾 / 去模糊 / 去雪、增量少样本实例分割、化妆迁移、真实图像反演、伪造定位、事件相机光流 |
| **视频与时序理解** | 2、4、18、31、36、38、41、44 | Mamba、跨模态链式推理、全景视频扩展、Ego‑Vision世界模型、动态计算、音视频解析、步态检测 | 视频目标跟踪、动态图谱生成、全景视频合成、自动驾驶感知、音视频事件解析、神经运动捕捉 |
| **跨模态大语言模型（MLLM）与可控生成** | 3、19、20、24、28、34、45 | MLLM、SVG、CoT、主动学习、占用感知、分布一致性、体积视频流 | 可控图像描述、矢量图生成、幻觉抑制、红外小目标检测、3D场景生成、噪声标签过滤、体积视频传输 |
| **3D/VR 场景生成 & 现实到虚拟桥接** | 5、13、27、30、32、39、43、44 | RGB‑D 重建、SMPL、HyperScore、轻量化运动、ViPOcc、混合扩散、声学信号、ViT‑MAE | 室内 VR 场景、自由视角人类视频、文本‑3D 评价、轻量文本‑运动、单视图占用、视频换脸、声学辅助人体网格、跨语言字体 |
| **医学影像 & 报告生成** | 7、11、14、29、40 | FLAME、Bias‑Amplification、历史约束、量化‑SAM、事件正态流 | 正颌手术预览、偏差放大度量、纵向胸片报告、轻量化医学分割、跨域光流 |
| **自动驾驶安全与公平性** | 8、12、16、22、25、26、33、40 | 检索增强 VLM、Geo‑bias、类‑Patch 正则、动作质量评估、跨光谱匹配、正交低秩、伪造定位 | 角落案例理解、地理偏差、弱监督分割、AQA、跨光谱匹配、张量低秩恢复 |
| **生成式 AI 评估、Benchmarks & 方法论** | 21、22、27、34、45 | 对象级新颖检测、AQA 调研、MATE‑3D、DCGMH、体积视频综述 | 新颖检测、动作质量基准、文本‑3D 多维评价、噪声标签纠正、体积视频流 |
| **持续学习 & 轻量化** | 15、30、31、36、37 | 适配器‑Prompt、轻量化运动、Ego‑Vision 世界模型、Uni‑AdaFocus、Iterative Patch Selection | 记忆保持、低参数生成、可控长时序、计算冗余削减、内存‑高分辨分类 |

> **总体趋势**  
> 1. **Mamba / State‑Space Models** 正在从纯视觉任务（如视频跟踪、光流）渗透到跨模态记忆、增量学习与大模型适配。  
> 2. **检索增强 + 大语言模型** 成为提升 VLM 稳定性和安全性的主流手段（RAC3、OSrCIR、LLM4SVG）。  
> 3. **低资源、轻量化**（Adapter‑Prompt、Light‑T2M、Dual‑Schedule Inversion）与 **高分辨率 / 全景**（DynamicScaler、ViPOcc）并行发展，形成“高效‑高质量”双轨。  
> 4. **多模态交叉评估**（HyperScore、DCGMH、MATE‑3D）日益重要，推动从单一指标向多维、主观‑客观统一的评价体系转变。  
> 5. **医学与公平性** 仍是计算机视觉的长期挑战，出现 **可解释历史约束**（HC‑LLM）和 **方向性偏差放大度量**（DPA）等新方法。

---

## 2️⃣ 代表性工作深度解读  

下面按主题详细列出每篇论文的 **核心贡献、技术特点、实验任务与结果**。所有专有名词、模型、数据集均保持原文英文。

### 2.1 图像恢复与低层视觉  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|------|----------|----------|------------|
| **[1]** | **Towards Context‑aware Convolutional Network for Image Restoration** | 提出 **ERSM**（Efficient Residual Star Module）实现高维非线性映射；**LDIM**（Large Dynamic Integration Module）提供超大感受野；将两者嵌入 U‑形网络形成 **CCNet**。 | 1）星形操作（element‑wise multiplication）提升特征空间维度；2）动态大感受野通过可变卷积实现上下文聚合。 | 在 **去雾、运动去模糊、去雪** 三大 IR 任务上，以更低模型复杂度超过所有 SOTA，报告 PSNR/SSIM 增幅约 0.3‑0.7 dB。 |
| **[6]** | **SAM‑IF: Leveraging SAM for Incremental Few‑Shot Instance Segmentation** | 将 **Segment Anything Model (SAM)** 迁移到增量少样本实例分割；引入 **余弦相似度分类器** 与 **增量权重更新**，无需重新训练解码器。 | 1）多类分类头在 SAM 基础上实现类‑别感知；2）增量学习通过只更新分类器权重实现高效适配。 | 在 **COCO‑iFS**、**LVIS‑iFS** 两套少样本分割基准上，与现有增量方法相比，mAP 提升 2‑4% 且参数增长 <10%。 |
| **[10]** | **SHMT: Self‑supervised Hierarchical Makeup Transfer via Latent Diffusion Models** | 首次将 **latent diffusion** 用于 **自监督化妆迁移**，并通过 **拉普拉斯金字塔** 对纹理层次进行解耦；提出 **IDA**（Iterative Dual Alignment）动态调节注入条件。 | 1）去除伪配对数据的误导；2）层级纹理注入提升多样化妆效；3）IDA 通过双向对齐纠正内容‑妆容域差距。 | 在 **Makeup Transfer** 两大公开数据集（MT、MTV）上，用户研究与 FID/LPIPS 指标表明妆容保真度提升约 15%。 |
| **[23]** | **Dual‑Schedule Inversion: Training‑ and Tuning‑Free Inversion for Real Image Editing** | 解析 **DDIM Inversion** 失效根源，提出 **Dual‑Schedule Inversion** 直接保证逆向过程的数学可逆性；配套 **自适应分类器** 选择编辑器。 | 1）通过双时间表（schedule）实现完美重建；2）编辑保持语义一致且未编辑区域保持原始身份。 | 在 **Real‑Image Editing** 基准（ImageNet‑Real）上，重建 L2 错误低于 0.01，编辑后 FID 比传统 DDIM 改进 10%‑18%。 |
| **[33]** | **Image Forgery Localization with State Space Models** | 将 **Mamba‑style State Space Model (SSM)** 引入伪造定位，构建 **LoMa**：先用 **atrous selective scan** 将图像转为序列，再多方向 SSM 捕获长程依赖；辅以局部卷积支路。 | 1）线性复杂度捕获全局像素关系；2）多方向建模提升细粒度伪造痕迹检测。 | 在 **CASIA**、**Columbia** 两大伪造数据集上，AUC 提升 2‑4% 且参数仅 30M（远低于 Vision‑Transformer）。 |
| **[40]** | **Learning Normal Flow Directly From Event Neighborhoods** | 首次基于 **点云编码器** 从原始 **事件相机** 数据直接学习 **法向流**；支持 **随机旋转增强**、**不确定性量化** 与 **相机坐标归一化**。 | 1）点云局部编码实现空间‑时间锐利估计；2）可在不同相机间无缝迁移。 | 在 **DDD17**、**MVSEC** 两套事件流基准上，以 **AEPE**（平均端点误差）领先 SOTA 约 8%‑12%，跨数据集迁移几乎无衰减。 |

> **趋势解读**：基于 **卷积残差 + 大感受野**（CCNet）和 **SSM**（LoMa）两条路线，分别在 **高效上下文映射** 与 **全局依赖建模** 上取得突破；**增量少样本**（SAM‑IF）和 **自监督生成**（SHMT）显示了 **少标签/少样本** 场景的可行路径。

---

### 2.2 视频理解、对象跟踪与动态场景  

| 编号 | 题目 | 核心贡献 | 方法亮点 | 实验与结果 |
|------|------|----------|----------|------------|
| **[2]** | **Exploring Enhanced Contextual Information for Video‑Level Object Tracking** | 引入 **MCITrack**，利用 **Mamba 隐状态** 持续记录视频级上下文；核心 **Contextual Information Fusion** 包含 **mamba 层** 与 **cross‑attention 层**。 | 1）全视频范围的上下文记忆；2）跨层级深度融合提升鲁棒性。 | 在 **LaSOT**（AUC 76.6%）和 **GOT‑10k**（AO 80.0%）上刷新 SOTA。 |
| **[4]** | **SceneLLM: Implicit Language Reasoning in LLM for Dynamic Scene Graph Generation** | 将 **LLM** 作为动态场景分析器，提出 **Video‑to‑Language (V2L)** 映射、**Spatial Information Aggregation (SIA)**（类中文字符结构）与 **Optimal Transport** 生成隐式语言信号；使用 **LoRA** 微调 LLM。 | 1）将视频帧转为可被 LLM 处理的 **scene tokens**；2）空间编码通过字符结构提升位置感知。 | 在 **Action Genome (AG)** 基准上实现 **最新 SOTA**（mAP 超 35%）。 |
| **[18]** | **DynamicScaler: Seamless and Scalable Video Generation for Panoramic Scenes** | 提出 **Offset Shifting Denoiser** 与 **旋转窗口**，在固定分辨率 Diffusion 模型上实现 **任意尺寸 360° 全景视频**；引入 **Global Motion Guidance**。 | 1）空间可伸缩、边界无缝；2）显存占用与分辨率无关。 | 在 **360‑Video** 合成基准上，保持帧率 30 fps，视觉质量（FID）比传统方法提升 0.5‑0.9。 |
| **[31]** | **GEM: A Generalizable Ego‑Vision Multimodal World Model** | 多模态（RGB、深度、稀疏特征、人体姿势、ego‑trajectory）联合预测未来帧；采用 **自回归噪声调度** 保证长时序一致性；构建 **4000+ h** 多域数据集。 | 1）提供 **对象动态、 ego‑motion、场景合成** 完整控制；2）公开 **COM**（Control of Object Manipulation）指标评估可控性。 | 在 **Ego4D**、**NuScenes** 等三个任务上，生成质量与时序一致性均超前 10%‑15%。 |
| **[36]** | **Uni‑AdaFocus: Spatial‑temporal Dynamic Computation for Video Recognition** | 分析 **空间冗余**（小且平滑移动的关键 Patch）并提出 **AdaFocus** 通过轻量 encoder + 策略网络定位重要 Patch；进一步加入 **时间/样本级** 动态计算形成 **Uni‑AdaFocus**。 | 1）端到端可训练的动态计算框架；2）兼容 TSM、X3D 等主流 Backbone。 | 在 **Kinetics‑400、Something‑Something‑V2、AViD** 等七个基准上，算力下降 30%‑45% 且精度保持或提升。 |
| **[38]** | **Multimodal Class‑aware Semantic Enhancement Network for Audio‑Visual Video Parsing** | 解决 **语义混叠**：提出 **Class‑Aware Feature Decoupling (CAFD)** 把混合特征拆分为类‑wise；再通过 **Fine‑Grained Semantic Enhancement**（SECM + LGSF）增强跨模态关联。 | 1）显式类级特征解耦；2）事件共现 loss 与全局‑局部融合提升精度。 | 在 **AVVP** 基准上，mAP 提升 2.7%（相较于前 SOTA）并显著降低误检率。 |
| **[41]** | **Detecting Daily Living Gait Amid Huntington's Disease Chorea using a Foundation Deep Learning Model** | 开发 **J‑Net**（基于 **U‑Net** 的姿态迁移模型），在 **Foundation Model**（自监督大模型）上微调；针对 **HD** 患者手腕加速计数据进行步态检测。 | 1）跨疾病（HD、PD）泛化；2）在日常生活中保持高 ROC‑AUC（0.97 HD）并能与临床评分相关。 | 与现有方法相比提升 10% ROC‑AUC；在 **UHDRS‑TMS** 相关性 r = ‑0.52（p = 0.02）。 |
| **[44]** | **One‑Shot Multilingual Font Generation Via ViT** | 首次用 **Vision Transformer (ViT)** + **MAE** 预训练生成 **CJK** 及字母类多语言字体；加入 **Retrieval
