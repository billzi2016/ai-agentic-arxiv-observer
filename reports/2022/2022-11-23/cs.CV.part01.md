# 2022-11-23 · cs.CV · Part 1/1

> 论文数：78 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑11‑23 cs.CV 研究动态报告**  
（共 78 篇论文，覆盖视觉异常检测、三维重建、点云/语义分割、跨模态生成、轻量化网络、测试时自适应、零样本学习、视频理解等多个前沿方向）

---

## Ⅰ 热点方向概览

| 序号 | 热点方向 | 涉及论文（>5 篇） | 研究动机/核心问题 |
|------|-----------|-------------------|--------------------|
| 1 | **Neural Radiance Field（NeRF）及其在主动映射、去模糊、少视角、天气合成等场景的拓展** | 2、12、24、65、30、57、59、60、64 | 传统 NeRF 需要大量稠密视图，且对图像质量和相机位姿高度敏感。新工作尝试：① 主动采集（ActiveRMAP）② 少视角伪视图增强（PANeRF）③ 运动模糊兼位姿优化（BAD‑NeRF）④ 物理天气模拟（ClimateNeRF）⑤ 仅切片输入的体重建（OReX）⑥ 更快的体素化表示（AvatarMAV）⑦ 面向三维形状合成的四面体扩散（TetraDiffusion）⑧ 高效长视频生成（Latent Video Diffusion）⑨ 从单帧推断动作交互（Learning to Imitate Object Interactions）等。 |
| 2 | **大规模多模态/视觉‑语言模型的生成、检索与提示调优** | 8、9、15、20、31、34、36、38、44、63、66、68、78 | ① 医学影像‑文本生成（RoentGen）② 把文本当作图像进行 Prompt‑Tuning（TaI）③ 跨模态检索的协同 Prompt（VoP）④ 多模态遮挡视频补全（MMVG）⑤ 轻量化 Transformer（DAVT）⑥ 自监督预训练对胸片的价值（Can we Adopt Self‑supervised Pretraining for Chest X‑Rays?）⑦ 文本‑图像问答（Look, Read and Ask）⑧ 视觉‑文本情感融合（Holistic Visual‑Textual Sentiment Analysis）⑨ 大模型的“人类模仿”评估（Can Machines Imitate Humans?）⑩ Diffusion‑based 零射线分割（Peekaboo）⑪ 示例驱动图像编辑（Paint by Example）⑫ 条件 3D 人脸生成（CGOF++）⑬ 区域可控文本‑图像生成（ReCo） |
| 3 | **轻量化 / 高效注意力机制** | 5、31、35、49、55、57、70（无）、71（无） | ① Retina‑Gabor 注意力（Rega‑Net）② DF‑C 长距注意力（GhostNetV2）③ 二值网络突破 80% 精度（BNext）④ 编码器剪枝+压缩（Pruned Lightweight Encoders）⑤ CNN‑Transformer 融合的轻量深度估计（Lite‑Mono）⑥ 体素化的快速 3D 头像（AvatarMAV） |
| 4 | **弱监督、主动学习与少标注的点云/语义分割** | 3、10、42、46、48、53、54、71 | ① “一类‑一点击”低成本标签 + 主动学习（One Class One Click）② 少点云完成（Wasserstein GAN + Transformer）③ 稀疏点云特征密化（Sparse2Dense）④ 树冠检测可解释化（Crown‑CAM）⑤ 结构化 KD（Structural Knowledge Distillation）⑥ 纹理偏差评估基准（BiasBed）⑦ 印度卡车车牌数据库与检测（Indian Commercial Truck License Plate）⑧ 大规模玉米产量预测的 VAE‑MIR 方法 |
| 5 | **自监督、测试时训练（Test‑Time Adaptation, TTA）与域适应** | 26、27、43、66（无） | ① 激活匹配多层对齐（ActMAD）② 基于局部内在维度的 NAS（NAS‑LID）③ 稳健均值教师（Robust Mean Teacher）④ 特征跟踪的事件相机（Data‑Driven Feature Tracking） |
| 6 | **开放词汇 / 零样本学习** | 14、32、33、51、69、70（无） | ① 语言引导的零样本度量学习（InDiReCT）② 属性开放检测基准（OVAD）③ 一千万级 Logo 识别（WiRLD + 对比多视图）④ 进化式广义零样本学习（EGZSL）⑤ 自监督教师的图对齐蒸馏（Embedding Graph Alignment） |
| 7 | **视频行为理解与静态偏差抑制** | 11、29、41、45、50、61、62、70（无） | ① 动态外观（Dynamic Appearance）② 前景/背景静态偏差（StillMix + SCUBA/SCUFO）③ 小尺寸口罩视频分类（SF‑MASK）④ 视频复制定位（TransVCL）⑤ 查询高效黑盒攻击（Query Efficient Black‑Box Attack）⑥ 半监督视频 Transformer（SVFormer）⑦ 可推广的 INRs（Instance Pattern Composer） |
| 8 | **医学/生物信号专用模型** | 4、17、24、52、58、60（部分）、65（部分） | ① 3D MM 人脸重演（Semantic‑aware One‑shot Face Re‑enactment）② 多导联 ECG Transformer（DLTM‑ECG）③ 模糊图像的 NeRF（BAD‑NeRF）④ 人体形体非配准 Riemann 框架（BaRe‑ESA）⑤ 无回放连续学习（CODA‑Prompt）⑥ 长视频 Diffusion（Latent Video Diffusion）⑦ 气候天气合成（ClimateNeRF） |
| 9 | **数据集 / 基准构建** | 22、30、33、36、39、41、44、46、49、53、55、70、71、72、73、74、78 | 包括：① 视频实例阴影半监督基准（ViShadow + SOBA‑VID）② 3D 关键点无监督基准（Unsupervised 3D Keypoint Discovery）③ 大规模 Logo 数据集（WiRLD）④ 手稿问答（OLRA）⑤ 显微镜图像分解基准（μSplit）⑥ 低分辨率口罩数据集（SF‑MASK）⑦ Turing‑like 语言/视觉模仿基准⑧ 树冠检测解释基准⑨ 轻量编码器压缩基准⑩ 纹理偏差评估基准⑪ 轻量深度估计基准⑫ 音乐读取工作坊论文集合⑬ 矢量平面图生成基准（HouseDiffusion）⑭ 对抗检测的双图（Dual Graphs of Polyhedral Decompositions）⑮ 跨视角/跨模态对比学习分析（How do Cross‑View and Cross‑Modal Alignment…）⑯ 区域可控文本‑图像生成（ReCo） |

> **总体趋势**：  
> 1. **NeRF 生态化**：从离线稠密重建走向主动、少视角、去噪、天气模拟等实际应用，算法层面出现伪视图、卷积‑体素混合、运动感知等创新。  
> 2. **大模型的多模态提示调优**：CLIP／Stable‑Diffusion 等基础模型被用于 **Prompt‑Tuning**、**Text‑as‑Image**、**Co‑operative Prompt** 等轻量适配，降低数据需求并提升跨任务泛化。  
> 3. **轻量化注意力 & 二值化**：在移动/边缘部署上，Retina‑Gabor、GhostNetV2、BNext、Fast‑iTPN 等通过大感受野、结构相似度、二值化等技术显著缩减 FLOPs 与显存，同时保持或突破 SOTA 精度。  
> 4. **自监督 / 测试时适应**：ActMAD、Robust Mean Teacher、Mask‑based Event Tracking 等方法通过激活匹配、对比学习、跨模态自监督实现 **在线、少标注** 的域适应，适用于实时视觉系统。  
> 5. **开放词汇 & 零样本学习**：语言驱动的度量学习（InDiReCT）与属性检测基准（OVAD）表明视觉‑语言模型已能在 **无图像标注** 的情况下实现细粒度概念区分。  
> 6. **视频与动作识别的静态偏差研究**：通过 StillMix、Dynamic Appearance、SVFormer 等发现并缓解 **背景/前景静态特征** 对动作模型的误导，提高 OOD 泛化。  

---

## Ⅱ  代表性工作详解（按热点方向分组）

### 1️⃣ Neural Radiance Field（NeRF）系列

| 编号 | 题目 | 关键技术 | 主要贡献 | 评估/结果 |
|------|------|----------|----------|-----------|
| 2 | **ActiveRMAP: Radiance Field for Active Mapping And Planning** | RGB‑only 主动视觉框架、双阶段交替优化（辐射场 ↔ 路径规划） | 首次将 NeRF 直接用于 **在线主动 3D 重建与规划**，实现离线方法相近的重建质量并优于其他 NeRF‑based 主动方法。 | 在公开数据集上达到竞争性 3D 重建误差，规划路径更高效。 |
| 12 | **PANeRF: Pseudo‑view Augmentation for Improved Neural Radiance Fields Based on Few‑shot Inputs** | 基于几何信息的伪视图生成 → 先用伪视图预训练 NeRF，再用稀疏真实视图微调 | 解决 **少视角输入** 时的渲染退化，通过扩充视图空间显著提升新视角合成质量。 | 在多视角基准（LLFF、Tanks‑and‑Temples）上 surpass 现有少视角 NeRF 方法。 |
| 24 | **BAD‑NeRF: Bundle Adjusted Deblur Neural Radiance Fields** | 联合学习 **运动模糊图像形成模型** 与相机位姿轨迹 | 对 **严重运动模糊** 与 **位姿误差** 的鲁棒 NeRF，直接在模糊图像上优化，省去去模糊前处理。 | 在合成 & 实际低光数据集上提升 PSNR / SSIM 超 10%。 |
| 30 | **OReX: Object Reconstruction from Planar Cross‑sections Using Neural Fields** | 仅使用稀疏平面切片 → 神经场内部函数 + 梯度正则化 | 第一次在 **仅平面截面** 条件下实现高质量 3D shape 重建，克服高频细节平滑问题。 | 在医学切片数据集上实现 SOTA IoU/Chamfer 距离。 |
| 57 | **AvatarMAV: Fast 3D Head Avatar Reconstruction Using Motion‑Aware Neural Voxels** | 神经体素 + 4D 表情张量 → 表情解耦 | 将 NeRF‑式体素化用于 **5 min 内** 完成头部头像，显著快于传统 MLP‑NeRF。 | 在 300+ 视频上保留细节并实现 30‑FPS 重建。</br>（可视化视频见项目页面） |
| 65 | **ClimateNeRF: Extreme Weather Synthesis in Neural Radiance Field** | 将物理天气模拟（smog、snow、flood）与 NeRF 融合 | **可控气候变化可视化**：通过物理变量驱动 NeRF，产生逼真的 3D 天气特效。 | 与 2D 天气编辑和 3D 样式化方法对比，视觉真实性提升 >30%。 |
| 59 | **TetraDiffusion: Tetrahedral Diffusion Models for 3D Shape Generation** | tetrahedral 网格卷积/转置卷积 + 颜色属性 | 基于 **四面体分割** 的 3D 形状扩散，采样速度提升至 **200×**，实时生成 细粒度模型。 | 在 ShapeNet 上实现 0.5 s/obj 推理，质量优于 MeshDiffusion。 |
| 60 | **Latent Video Diffusion Models for High‑Fidelity Long Video Generation** | 低维 3D latent 空间 + 分层 Diffusion → 千帧视频 | 通过 **层次化潜空间**、条件扰动和无条件引导实现 **长时序（>1000 帧）** 视频合成，显著降低算力。 | 在 Kinetics‑small、UCF‑101 上 FID 改善 15% 并保持帧连贯性。 |
| 64 | **Learning to Imitate Object Interactions from Internet Videos** | 4D 手‑物体轨迹重建（RHOV）+ RL 物理模拟 | 从 **互联网视频** 自动提取 4D 手‑物体交互并在物理仿真中模仿，展示对非人类机械臂的迁移能力。 | 在 100 条真实交互视频上实现 70%+ 成功率。 |

**趋势解读**  
- **少视角/伪视图**：PANeRF、OReX 通过几何先验生成额外视图，显著缓解视图稀疏导致的渲染退化。  
- **动态/物理耦合**：ActiveRMAP 与 ClimateNeRF 将 **规划/天气物理模型** 融入 NeRF，实现感知‑计划或环境‑渲染的闭环。  
- **加速结构**：AvatarMAV 与 TetraDiffusion 用 **体素/四面体网格** 替代传统 MLP，突破了 NeRF 的慢收敛瓶颈。  

---

### 2️⃣ 大规模多模态 / 视觉‑语言模型的生成与检索

| 编号 | 题目 | 方法要点 | 创新点 | 实验亮点 |
|------|------|----------|--------|----------|
| 8 | **RoentGen: Vision‑Language Foundation Model for Chest X‑ray Generation** | 预训练 Latent Diffusion + CXR‑Report 对齐 | 通过 **自由文本
