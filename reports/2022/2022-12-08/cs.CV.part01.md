# 2022-12-08 · cs.CV · Part 1/1

> 论文数：64 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2022‑12‑08 cs.CV 每日研究动态报告  

## Ⅰ. 当日热点方向概览  

| 方向 | 关键关键词 | 代表性论文（序号） |
|------|------------|-------------------|
| **多标签/多任务学习与排序** | Label ranking、pairwise ranking、loss design | 1、16、21 |
| **鲁棒视觉感知（遮挡、噪声、光学误差）** | FAU、遮挡鲁棒、光照/畸变、光学模型 | 2、44、47 |
| **3D 重建 & 隐式表示** | 隐式表面、点/网格 latent、混合拓扑、点云、NeRF、光场 | 4、10、12、39、40、45、53、56 |
| **跨模态/多模态预训练 & Prompt** | CLIP、视觉语言、domain‑prompt、visual‑prompt、meta‑prompt、multi‑modal instruction | 18、28、41、42、46、48、52、55、58、62 |
| **扩散模型在视觉任务中的新用途** | Diffusion‑guided domain adaptation、continuous SR、single‑image edit、text‑to‑image fine‑tune | 13、14、35、46、48、49、57 |
| **视频理解与自监督** | Masked video distillation、motion diffusion、视频异常检测、视觉类比 | 4、9、34、54、55、58 |
| **高效 Transformer / ViT 变体** | GeM‑pooling、EPA‑block、Paired attention、Group‑Generalized Mean、Efficient attention | 16、20、53、61 |
| **医学/手术影像分析** | CT、手术关键视图、血管/器官分割、神经重建、术中视频分析 | 11、25、45、53、60 |
| **场景/车辆/人群感知** | Crowd‑localization、crowd‑counting、vehicle re‑ID、parking‑BEV、ground‑plane normal、CTTA | 6、7、15、17、19、20、30、31、36 |
| **数据质量提升 & 系统化** | 多目标强化学习、数据合成、光学镜头共优化 | 3、5、22、44、64 |
| **其他新颖应用** | 生态监测、FAU、光学反射模型、全景定位、图匹配、光谱‑极化反射 | 2、22、35、47、50、57、63 |

从整体趋势看，**跨模态预训练与 Prompt 学习**、**扩散模型的多任务/跨域迁移**以及**高效 3D 重建**是本日最活跃的研究热点，且大量工作聚焦于**降低对标注依赖（弱监督、伪标签、元学习）**以及**提升模型在真实、噪声/遮挡环境下的鲁棒性**。

---

## Ⅱ. 代表性工作细分与核心贡献  

### 1. 多标签/多任务学习与排序  
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|------------|
| **[1] RLSEP** | 首次在多标签任务中显式利用**真实标签排序**信息。提出专用**Rank‑penalty loss**，对错误排序对进行惩罚。 | - 直接把标签顺序嵌入损失；<br>- 在合成和真实排名数据集上均取得 SOTA。 | 多标签分类 & 排序（synthetic & real）。 |
| **[16] Group Generalized Mean Pooling (GGeM)** | 为 Vision Transformer (ViT) 设计**分组 GeM**池化，利用多头注意力的通道分组特性，提升对重要通道的加权。 | - 只需数行代码实现；<br>- 在 ImageNet‑1K、检索、跨模态任务上提升 0.1%–0.7% 绝对性能。 | ViT‑Base / ViT‑Large 的特征聚合。 |
| **[21] Deep Incubation** | 将大模型拆分为**子模块 + 元模型**进行并行训练，显著降低训练时间与内存。 | - 共享极小 **meta‑model** 以保证子模块兼容性；<br>- 在 ViT‑Huge 上实现 2.7% Acc提升或 4× 加速。 | 大规模图像分类（ImageNet）及下游 COCO/ADE20K。 |
| **[20] Progressive Multi‑resolution Loss** | 将 **单分辨率 L2 损失**推广为**多尺度 L2‑log 损失**，在理论上证明更优，并在**人群计数**四大基准上实现 SOTA。 | - 只改损失函数，无额外网络；<br>- 对密度图回归的细粒度约束更强。 | 人群计数密度图回归。 |

### 2. 鲁棒视觉感知（遮挡、光学误差、光学模型）  
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|------------|
| **[2] Occlusion‑Robust FAU Recognition** | 第一次针对 **重度遮挡** 的**面部动作单元 (FAU)** 检测。利用 **Masked AutoEncoder (MAE)** 的潜在空间直接抽取 FAU 特征，**无需重建**。 | - **节点‑/边缘‑级知识蒸馏**对齐 latent 与 FAU；<br>- 在 BP4D、DISFA 上在遮挡条件下仍保持 SOTA。 | FAU 检测（遮挡） |
| **[44] The Differentiable Lens** | 提出 **可微球面镜头仿真模型** 与 **量化连续玻璃变量**，实现端到端 **镜头 + 视觉网络** 联合优化。 | - 能同时搜索**玻璃材料**（离散）与形状参数；<br>- 在自动驾驶目标检测上即使使用 2‑3 元素镜头也提升检测。 | 镜头设计 + 目标检测 |
| **[47] Fresnel Microfacet BRDF** | 推导 **Fresnel‑Microfacet BRDF**，统一 **体渲染** 与 **表面渲染**，兼顾 **极化** 与 **辐射度**。 | - 基于微面元的 Fresnel 传输/反射；<br>- 可用于单张图像反射估计。 | 影像渲染、光学模型。 |
| **[35] On the Robustness of Normalizing Flows for Inverse Problems** | 诊断 **conditional affine coupling** 在 OOD 条件下导致 **exploding inverse**，提出 **rational‑quadratic spline** 替代层并给出 OOD 评分准则。 | - 理论+实验说明 **Mahalanobis OOD** 与伪影关联；<br>- 改进在超分辨率、低光增强上显著抑制伪影。 | 逆问题图像恢复。 |

### 3. 3D 重建 / 隐式表示  
| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|------------|
| **[4] Motion Latent‑based Diffusion (MLD)** | 在 **运动潜在空间** 进行扩散，取代直接在原始动作序列上建模，显著降低计算量。 | - 先用 **VAE** 获得低维潜码；<br>- 生成 **真实感运动**，训练/推理快 2 个数量级。 | 条件人类动作生成（动作类 / 文本） |
| **[10] ALTO** | **Alternating Latent Topologies** 交替使用 **point latent** 与 **grid latent**（voxel / triplane），在保持细节的同时实现轻量解码。 | - 通过交替拓扑克服点 latent 解码难点；<br>- 运行时提升 3‑10×。 | 隐式 3D 表面重建（噪声点云） |
| **[12] EPCL** | 将 **冻结的 CLIP Transformer** 用作 **点云编码器**，通过 **点云 tokenizer** 生成 2D‑类 token，直接利用预训练的跨模态特征。 | - 仅用 CLIP，省去大规模点云预训练；<br>- 在 ScanNet、S3DIS、SemanticKITTI 上分别提升 19.7 AP₅₀、4.4 mIoU、1.2 mIoU。 | 点云检测 / 分割 / 少样本学习 |
| **[39] Multi‑View Mesh Reconstruction with Neural Deferred Shading** | 用 **三角网格 + 神经 shading** 替代全神经表面；渲染层采用差分三角形光栅化，实现 **快速优化**。 | - 与传统 NN‑SDF 相比，优化时间大幅缩短；<br>- 学到的 shader 可解释，支持 3D 材质编辑。 | 多视角 3D 重建 |
| **[40] OFASys** | 面向 **多模态多任务通用模型**，实现 **任务声明式接口**，统一任务表示与模型实现的解耦。 | - 单模型 **OFA+** 同时支持文本、图像、语音、视频、运动，参数仅 16% 的 15‑task‑finetuned 组合体。 | 通用视觉‑语言‑动作模型 |
| **[45] SimSurgSkill Challenge (Winning Approaches)** | 在 **VR 手术任务** 中实现 **工具定位 + 技能评估**，提供公开基准及代码。 | - 通过多任务联合学习提升实时定位与评分准确度。 | 手术技能客观评估 |
| **[50] FORGE** | 端到端 **少视角 (5 张) 物体重建** 与 **未知相机姿态估计**，使用 **跨视图特征与 NeRF 融合**。 | - 预测的相机姿态可与真实姿态媲美；<br>- 对新类别同样有效。 | 少视角物体重建 |
| **[51] SDFusion** | **多模态 3D 形状生成** 框架，利用 **Diffusion** 在 **3D latent** 上统一 **图像、文本、部分形状** 输入。 | - 支持任意模态组合、权重调节；<br>- 可进一步配合大规模文本‑to‑图像模型纹理化。 | 3D 形状完成 / 生成 |
| **[56] ORCa** | 将 **光亮物体** 当作 **辐射场相机**，通过 **5D 环境辐射场** 重建观察者不可见视野。 | - 同时估计物体几何、漫反射、环境辐射场；<br>- 实现 **视角外** 成像、遮挡渲染。 | 反射场摄影、超视场成像 |

### 4. 跨模态预训练、Prompt 与 Domain Adaptation  

| 论文 | 核心贡献 | 方法亮点 | 任务/数据 |
|------|----------|----------|------------|
| **[18] DialogCC** | 完全 **自动化** 建构 **多模态对话** 数据集（图文‑对话），通过 **GPT‑4** 生成图片共享时机、描述，用 **CLIP 相似度** 保证图文一致性。 | - 只需极少人工干预；<br>- 训练后模型在未见对话上显著提升泛化。 | 多模态对话生成 |
| **[28] Learning Domain Invariant Prompt for Vision‑Language Models** | 提出 **MetaPrompt**，在 **双模态**（图像&文本）上学习 **domain‑invariant** Prompt，配合 **asymmetric contrastive loss** 与 **meta‑learning** 约束。 | - 在 11+4 数据集上实现显著跨域、跨类泛化。 | CLIP‑系 VLM Prompt 适配 |
| **[41] Task Bias in Vision‑Language Models** | 量化 CLIP 在不同视觉任务上的 **偏差**，并通过 **视觉 Prompt** 将表示导向目标任务，突破任务不确定性。 | - Prompt 与图片输入解耦，可独立控制任务方向。 | CLIP 任务偏差分析与校正 |
| **[46] Diffusion Guided Domain Adaptation of Image Generators** | 使用 **classifier‑free guidance** 作为判别器，将 **大规模文本‑to‑图像 Diffusion** 知识蒸馏到 GAN，实现 **无真实目标样本** 的文本驱动域适配。 | - FID 大幅下降，CLIP 分数保持；<br>- 兼容 3D‑aware Style‑GAN 与 DreamBooth。 | 图像生成域迁移 |
| **[48] Multi‑Concept Customization of Text‑to‑Image Diffusion** | **Custom Diffusion** 仅调节少量 **条件层参数**，在 6 分钟内学习新概念；通过 **闭式约束优化** 实现 **多概念合成**。 | - 参数高效、内存友好；<br>- 同时支持概念组合与已有概念融合。 | 文本‑图像生成概念学习 |
| **[49] SINE** | 解决 **单图像编辑** 的过拟合问题，提出 **基于 classifier‑free guidance 的模型内引导** 与 **patch‑based fine‑tuning**，保留原图内容同时实现文本驱动编辑。 | - 对单张图片亦能实现高质量编辑；<br>- 支持任意分辨率输出。 | 单图像图像编辑 |
| **[52] MoFusion** | 用 **扩散模型** 生成 **长时序、条件化（音乐、文本）的人体动作**，并在 diffusion 过程中加入 **运动学约束**。 | - 支持 in‑between、seed、文本编辑等交互功能。 | 条件人体动作合成 |
| **[54] Masked Video Distillation (MVD)** | 两阶段 **masked feature modeling**：先用教师（图像/视频）自监督预训练，再以 **masked distillation** 让学生学习教师特征。提出 **空间‑时间共教** 方案。 | - 在 Kinetics‑400、SSV2、AVA 等上取得 SOTA；<br>- 大模型（ViT‑Huge）优势更显著。 | 视频自监督表征 |
| **[55] LaViLa** | 将 **LLM** 与 **视觉编码器** 结合，使 LLM 能 **自动生成视频旁白**；对齐后得到 **视频‑语言对齐嵌入**，在 EGTEA、Epic‑Kitchens 等数据集上大幅提升。 |
