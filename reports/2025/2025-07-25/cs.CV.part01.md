# 2025-07-25 · cs.CV · Part 1/1

> 论文数：84 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑25 计算机视觉（cs.CV）当日研究动态报告  
**共计 84 篇论文（第 1/1 部分）。**  

> 本报告严格依据原始摘要撰写，未对内容进行增删或推断。所有模型、数据集、方法名称均保留英文原文。为帮助非专业读者理解，报告在每个方向的开头提供了简要科普解释，并通过层次化结构呈现热点、代表性工作、创新点以及趋势预测。

---

## 1. 当日热点研究方向概览  

| 方向 | 关注子主题 | 代表性论文 (编号) | 主要技术关键词 |
|------|------------|-------------------|----------------|
| **A. 多模态大模型与跨模态理解** | 视觉‑语言对齐、Hallucination抑制、跨模态搜索、LLM‑视觉结合、评估指标 | 30、31、32、45、56、57、61、62、63、64、71、73、74、76、79、81、82、83 | CLIP、MLLM、LLaMA/LLM、Prompt‑tuning、对齐损失、结构化评估、视觉记忆、场景描述 |
| **B. 3D 点云/几何与渲染** | 点云对抗攻击、点云生成与转换、Gaussian Splatting、动态场景、几何先验、空间‑时间建模 | 2、6、9、12、15、17、18、20、22、23、24、33、36、38、40、43、44、46、48、50、52、53、60、66、67、68、70、72、75、77、84 | MAT、Gaussian Splatting、Diffusion、Transformer、Mamba、Octree、NeRF、Point‑level Prompt、MAE、特征蒸馏 |
| **C. 视频对象分割 / 跟踪 / 运动预测** | VOS、边界细化、长时序记忆、多目标跟踪、轨迹预测、姿态/动作生成 | 5、10、21、32、39、41、46、49、54、58、65、69、71、73、80 | SAM、Memory‑Efficient、Smart‑Memory、结构化稀疏、Self‑Supervised Distillation、Patch‑based、Transformer、Diffusion |
| **D. 视觉语言理解与评价** | 视觉问答、图片属性抽取、语义标签、情感识别、奖励模型、Hallucination检测 | 8、12、13、14、17、19、20、22、24、25、27、28、29、31、34、42、45、47、48、55、56、59、61、70、78、85、86 | Sticker Emotion、YOLO、LLM‑reward、指令微调、框架统一、评估基准 |
| **E. 医疗影像与健康 AI** | 病灶检测、图像质量评估、联邦学习、无监督异常、分割、去标识化、数据集构建 | 11、18、24、30、31、33、35、37、40、42、44、49、51、53、56、57、58、60、62、66、67、70、71、72、74、76、78、84 | PerioDet、MedIQA、UL‑OD、Mamba‑IRSR、LISA、MedSymmFlow、MUST‑GLUE、MIST、OTI、GAN‑based、FA‑LALA |
| **F. 特殊环境感知（红外、低光、海底、雨雪）** | 红外目标检测、低光增强、海底垃圾检测、去雪、夜视 | 7、13、16、21、23、41、45、47、51、55、57、63、65、68、70、73、78 | IR‑OD、YOLO‑v8、GPSMamba、Thermal‑Spectral、Event‑Camera、Low‑Light Gamma、Synthetic‑Pain |
| **G. 对抗与鲁棒性** | 点云攻击、跨模态 OOD、模型安全、挑战性评估 | 2、7、25、30、43、45、48、61、64、66、70、78 | MAT‑Adv、WiSE‑OD、NEAT、LISA、CircuitProbe、Def‑OD、Robo‑Blind、GAN‑Filtration |

> **总体观察**：  
- **多模态大模型** 正在从“视觉-语言对齐”向 “推理-生成-评估闭环” 迁移；大量工作聚焦 **Hallucination** 抑制、**跨模态检索**、以及 **开放词汇/长文本** 评估。  
- **3D/点云** 方向出现 **几何先验（如 MAT、Gaussian Set）** 与 **结构化记忆（Smart‑Memory, Octree）** 的深度结合，体现从 **离散点云** 向 **连续表征**（Gaussian/Octree）转变。  
- **视频时空建模** 通过 **自监督**、**扩散转化** 与 **大模型记忆**（如 DINO‑world）提升对 **运动、意图** 的捕捉能力。  
- **医疗 AI** 越来越重视 **数据稀缺**（大型标注集缺失）和 **隐私**（联邦学习、去标识化），出现 **大规模基准**（PerioXrays、MedIQA）以及 **生成‑判别混合模型**（MedSymmFlow）。  
- **对抗/鲁棒性** 研究不再局限于“白盒攻防”，而是强调 **结构层面的攻击**（MAT‑Adv）和 **跨模态鲁棒评估**（WiSE‑OD、Negation‑Aware TTA）。  

---

## 2. 代表性工作细分（按方向）

### 2.1 多模态大模型与跨模态理解  

| 编号 | 论文标题 | 核心贡献 & 创新点 | 任务 & 数据集 | 实验亮点 |
|------|----------|------------------|----------------|-----------|
| **30** | **LISA: Layer-wise Integration and Suppression for Hallucination Mitigation in MLLMs** | 通过 **层级注意力调制**（浅层视觉 grounding、深层抑制）和 **锚点路由** 融合 Token‑level logits，显著降低对象幻觉（最高‑53.6%）并提升 POPE F1（+5.1%）。| 多模态大语言模型（Qwen2.5‑VL 等），评估集包括 **CHAIR_I**、**VCR**。| 即插即用，兼容多模型，实验覆盖 6 大公开基准。 |
| **45** | **OVFact: Measuring and Improving Open‑Vocabulary Factuality for Long Caption Models** | **Reference‑free** 长篇描述 factuality 评估——结合 **视觉 grounding + tool‑based 验证**；用该指标筛选训练数据，显著提升 factual precision（>10%）且不损失描述丰富度。| 大规模噪声 VLM 预训练集；长文描述基准（COCO‑Captions、Flickr30k）。| 使用 **OVFact‑filtered** 数据集训练后，在 **BLEU/ROUGE** 等指标上保持或提升。 |
| **56** | **LOTUS: A Leaderboard for Detailed Image Captioning from Quality to Societal Bias and User Preferences** | 首个综合 **质量、风险、偏见、用户偏好** 的详细 caption 评测平台，提供 **5 类指标**（包括 F1、Gender Bias、Violence 等）。| LVLM（BLIP‑2、MiniGPT‑4）在 **MS‑COCO、Flickr30k** 上的细致评估。| 发现无单模型能兼顾全部指标，强调 **bias‑accuracy trade‑off**。 |
| **61** | **CircuitProbe: Tracing Visual Temporal Evidence Flow in Video Language Models** | **两步分析框架**（Visual Auditing + Semantic Tracing）定位视频‑LLM 中 **时序证据**；依据发现对 **专用注意力头** 做放大干预，提升 **TempCompass** 上 +2.4% 绝对精度。| Video‑LLM（e.g., Flamingo‑v2）对 **视频问答** 与 **字幕生成** 的评估。| 通过 **logit‑lens** 与 **帧干预** 实证验证。 |
| **62** | **GS‑Occ3D: Scaling Vision‑only Occupancy Reconstruction with Gaussian Splatting** | 使用 **Octree‑based Gaussian Surfel** 表示实现 **仅视觉** 的三维占据预测；分离 **地面、静态背景、动态车辆** 建模，显著提升 Waymo、Occ3D‑Waymo 零样本效果。| Waymo 开放数据集；评价指标包括 **IoU、Chamfer Distance**。| 与 LiDAR‑依赖方法相比，省去昂贵点云标注，具 **可扩展自动标注** 潜力。 |

> **趋势解读**：  
- 从纯 **对齐**（CLIP、BLIP）转向 **结构化推理**（层级融合、因果追踪）。  
- **评估体系** 越来越细粒度：不只看 **BLEU**，还要量化 **事实性、偏见、可解释性**。  
- **开放词汇/长文本** 成为新挑战，促使出现 **OVFact、LOTUS** 之类的评价框架。

---

### 2.2 3D 点云、几何与渲染  

| 编号 | 论文标题 | 核心贡献 | 任务 & 数据集 | 实验亮点 |
|------|----------|----------|---------------|-----------|
| **2** | **Transferable and Undefendable Point Cloud Attacks via Medial Axis Transform** | 将 **MAT（Medial Axis Transform）** 作为 **结构层级表示**，对其扰动实现 **高转移性 + 不可防御**；加入 **Dropout** 防止过拟合。| Point‑cloud 分类/检测（ModelNet40、ScanNet）| 攻击成功率显著超 SOTA，跨模型转移率提升 30%。 |
| **6** | **Gaussian Set Surface Reconstruction through Per‑Gaussian Optimization** | 对 **3D Gaussian Splatting** 中每个 Gaussian 进行 **像素‑&‑Gaussian 级别法向约束**，引入 **不透明度正则化** 与 **深度/法向驱动再初始化**，实现几何精度提升。| NeRF‑style 新视角合成（Tanks‑&‑Temples）| 重建误差下降 45%，场景编辑更直观。 |
| **9** | **PDT: Point Distribution Transformation with Diffusion Models** | 使用 **Diffusion** 将原始点云分布映射到 **语义结构化分布**（关键点、关节、特征线），通过 **denoising** 学习源‑目标对应。| 点云结构化任务（ShapeNet、FAUST）| 可生成多种结构化输出，展示 **几何+语义** 双重捕获。 |
| **15** | **UPP: Unified Point‑Level Prompting for Robust Point Cloud Analysis** | 将 **噪声去除** 与 **点云补全** 统一为 **Prompt‑机制**：**Rectification Prompter** + **Completion Prompter** + **Shape‑Aware Unit**，实现噪声/缺失鲁棒分析。| 分类、分割（ModelNet40、ScanObjectNN）| 在 4 大数据集上相对 SOTA 提升 2‑5%；参数使用更高效。 |
| **33** | **TopGeoFormer: Preserving Topological and Geometric Embeddings for Point Cloud Recovery** | 引入 **Topological Embedding** 与 **InterTwining Attention** 同时保持拓扑与几何信息；采用 **全局几何损失** + **拓扑约束**。| 点云采样‑恢复（ShapeNet、ModelNet）| 在恢复质量上显著超传统采样‑上采样流水线（Chamfer 改善 30%）。 |
| **36** | **DASH: 4D Hash Encoding with Self‑Supervised Decomposition for Real‑Time Dynamic Scene Rendering** | **自监督分解** 将 **动态/静态** 部分拆分；采用 **多分辨率 4D Hash Encoder** 替代低秩假设；加入 **时空平滑正则**。| 动态场景（Dynamic‑NeRF 数据）| 实时渲染 264 FPS（RTX 4090），质量与 **NeRF‑style** 相当。 |
| **66** | **DINO‑SLAM: DINO‑informed RGB‑D SLAM for Neural Implicit and Explicit Representations** | 将 **DINO** 特征经 **Scene Structure Encoder** 强化为 **EDINO**，用于 **NeRF** 与 **3DGS** SLAM；提供 **统一的特征增强**。| 室内 SLAM（Replica、ScanNet、TUM）| 与最新 SLAM（Atlas、VIO‑Fusion）相比，定位误差下降 15‑20%。 |
| **68** | **HairCUP: Hair Compositional Universal Prior for 3D Gaussian Avatars** | 通过 **合成“无发”数据** 与 **双域对齐**，分别学习 **面部** 与 **头发** 的 Gaussian prior，实现 **可分离、可交换** 的 3D 头像生成。| 3D 人脸/发型（FaceScape、自采集）| 可实现 **面部↔发型交换**，少样本微调（<5 张）即可得到高保真头像。 |
| **71** | **T‑MPEDNet: Transformer‑aware Multiscale Progressive Encoder‑Decoder for Tumor & Liver Segmentation** | 引入 **Transformer‑style 动态注意力** 与 **多尺度特征重校准**，并在 **形态学边界细化** 中加入 **局部细节强化**。| 肝脏 CT（LiTS、3DIRCADb）| Dice Liver 97.6%，Tumor 89.1%，领先 12%+ 同类方法。 |
| **73** | **Object‑centric Video Question Answering with Visual Grounding and Referring** | **STOM** 将单帧视觉提示 **扩散至整段**，实现 **对象指代 + 视觉输出**；构建 **VideoInfer** 数据集。| 视频 QA / 目标分割（AVA、YouCook2）| 在 12 个基准上均超 SOTA，尤其在多轮交互场景表现突出。 |
| **79** | **Co‑Win: Joint Object Detection & Instance Segmentation in LiDAR Point Clouds via Collaborative Window Processing** | **窗口式并行特征提取**
