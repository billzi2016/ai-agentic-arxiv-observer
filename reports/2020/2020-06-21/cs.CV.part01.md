# 2020-06-21 · cs.CV · Part 1/1

> 论文数：28 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑06‑21 cs.CV 当日研究动态报告  

**本文基于 arXiv 上 28 篇 cs.CV 论文的标题与摘要，严格忠实原文信息，结构化梳理当日的研究热点、代表性工作、创新技术及未来趋势，兼顾科普性，力求让非专业读者也能把握核心贡献。**  

---

## 一、热点方向概览  

| 方向 | 涉及论文（序号） | 主要研究目标 |
|------|------------------|--------------|
| **稀疏标注与半监督目标检测** | 1, 9, 10, 21, 24 | 如何在标注不足、整数计算或跨域场景下保持检测精度 |
| **视频理解 & 语言生成** | 2, 5, 15, 25 | 事件定位、密集描述、段落生成、动作捕捉的端到端模型 |
| **人脸/姿态分析** | 3, 7, 12, 27 | 关键点对齐、运动姿势纠正、合成数据、图像方向检测 |
| **弱监督 / 自监督学习** | 4, 5, 11, 21 | 通过图论、游戏论、离线策略或少量标签学习更通用的特征 |
| **高效/整数化网络** | 9, 16, 24 | 用整数算子、层级特征过滤或参数映射减少算力/显存 |
| **结构化/图/感知分组模型** | 4, 6, 18, 20 | 引入显式图结构、递归侧抑或树形投影提升全局特征集成 |
| **特定应用（农业、灾害、可穿戴）** | 8, 13, 14, 22, 23, 26, 28 | 果实检出、遥感分类、社交媒体洪水监测、主动身份验证、歌词视频、旋转不变检索、Devanagari 手写体 GAN 评估 |
| **新型传感器与成像** | 19 | 用 SPAD 阵列实现极低光/高速摄影，搭配计算摄影算法 |

下面按上述主题逐篇展开，并在每个主题的结尾给出该方向的共性总结与值得关注的趋势。

---

## 二、稀疏标注与半监督目标检测  

### 1. **Semi‑Supervised Object Detection with Sparsely Annotated Dataset**（[1]）  
- **核心问题**：在仅有稀疏标注的图像上训练 anchor‑based 检测器时，正例选择困难，导致训练性能下降。  
- **创新方案**：① 使用 **anchor‑less** 检测器；② 引入 **single object tracker** 在时间维度上自动生成密集标注。具体做法是把稀疏标注框作为锚点，对后续帧进行跟踪，得到自动标注的伪标签，用于后续的检测网络训练。  
- **实验平台**：Epic‑Kitchens 2020 检测挑战；在 **Seen** 部分夺冠，在 **Unseen** 部分取得 runner‑up（IoU > 0.5）。  

### 2. **Efficient Integer‑Arithmetic‑Only Convolutional Neural Networks**（[9]）  
- **核心问题**：将已训练好的浮点网络量化为 8 位整数网络时，激活量化常导致精度下降。  
- **创新方案**：将 **ReLU** 替换为 **Bounded ReLU（BReLU）**，为每个神经元经验性设定上界，以在量化误差与学习能力之间取得平衡；针对特征图相加/拼接设计专门的量化处理机制。  
- **实验结果**：在 ImageNet‑1K、VDSR（超分辨率）和 VRCNN（压缩伪影消除）上，8‑bit 整数网络的精度与对应的浮点网络持平，显存占用降至原来的 1/4，推理速度提升约 2×。  

### 3. **Achieving Better Kinship Recognition Through Better Baseline**（[10]）  
- **核心任务**：在仅有人脸图像的情况下识别血缘关系（如父子、兄妹）。  
- **方法**：以 **RetinaFace** 进行人脸检测/对齐，以 **ArcFace** 进行特征提取，构建端到端的搜索‑验证流水线。  
- **成绩**：在 “Recognizing Families In the Wild” 赛事的两个赛道上刷新 **state‑of‑the‑art**（SOTA）表现。  

### 4. **Generalized Zero and Few‑Shot Transfer for Facial Forgery Detection**（[21]）  
- **核心问题**：人脸伪造检测模型在面对全新生成方法或数据集时往往失效。  
- **技术亮点**：提出 **Deep Distribution Transfer（DDT）**，使用 **mixture‑model‑based loss** 学习源域多模态分布（真实/伪造），通过 **Wasserstein distance** 对齐；在目标域仅需少量样本即可匹配到已有模式；辅以 **spatial mixup** 增强跨域泛化。  
- **实验**：在从 **FaceForensics++** 向 **Dessa** 零样本/少样本转移时，分别提升 4.88%（零样本）和 8.38%（少样本）的分类精度，超越常规域适应/少样本方法。  

### 5. **FNA++: Fast Network Adaptation via Parameter Remapping and Architecture Search**（[24]）  
- **核心任务**：让 NAS（Neural Architecture Search）在检测/分割等下游任务上更高效，而不必在 ImageNet 上重新预训练。  
- **创新点**：提出 **parameter remapping**，把已有的 ImageNet 预训练网络（如 **MobileNetV2**）的权重映射到不同深度、宽度、卷积核尺寸的子网；随后在目标任务上进行轻量级搜索。  
- **效率对比**：计算成本比 **DPC** 低 1737×，比 **Auto‑DeepLab** 低 6.8×，比 **DetNAS** 低 8.0×；在语义分割、目标检测与姿态估计上均实现显著性能提升。  

#### 共性总结  
- **稀疏/弱标注** 通过 **自动伪标签生成**（追踪、量化误差校正）或 **跨域分布对齐**（DDT）实现了不依赖大规模标注的高精度检测。  
- **整数化** 与 **参数映射** 为部署到移动/嵌入式设备提供了计算/存储的双重节约。  
- 这些工作表明，**“少量标注 + 高效算子”** 正成为目标检测与人脸相关任务的主流研究趋势。  

---

## 三、视频理解与语言生成  

### 1. **Dense‑Captioning Events in Videos: SYSU Submission to ActivityNet Challenge 2020**（[2]）  
- **任务**：在长视频中 **密集生成事件描述**（dense video captioning）。  
- **两阶段管线**：① 先产生 **temporal event proposals**；② 使用 **multi‑event captioning model** 融合多模态信息并建模事件之间的时序关系。  
- **成绩**：在 ActivityNet 测试集上获得 **9.28 METEOR**。  

### 2. **Off‑Policy Self‑Critical Training for Transformer in Visual Paragraph Generation**（[5]）  
- **任务**：生成 **视觉段落**（比单句 caption 更长、更结构化的文字）。  
- **挑战**：Transformer 采样成本高，难以与强化学习（RL）结合。  
- **方案**：引入 **off‑policy RL**，行为策略由 **GRU** 负责采样，目标策略为 **Transformer**；采用 **Truncated Relative Importance Sampling（TRIS）** 与 **KL‑control** 减少重要性采样方差。  
- **实验**：在视觉段落生成上刷新 SOTA，且在传统图像 caption 任务也取得提升。  

### 3. **Improving Image Captioning with Better Use of Captions**（[15]）  
- **创新点**：构建 **caption‑guided visual relationship graphs**，通过 **weakly supervised multi‑instance learning** 自动挖掘图像中的关系（object‑predicate）。随后在生成阶段采用 **multi‑task learning** 同时预测词序列与关系标签。  
- **结果**：在 MS‑COCO 上多项评价指标均领先基线，成为当时的 **state‑of‑the‑art**。  

### 4. **Motion Representation Using Residual Frames with 3D CNN**（[25]）  
- **任务**：在不使用光流的前提下，用 3D CNN 捕获动作视频的运动信息。  
- **方法**：把 **残差帧**（相邻帧差）替代传统的 RGB 堆叠作为 3D ConvNet 的输入。  
- **实验**：在 UCF101、HMDB51 上分别提升 **35.6%** 与 **26.6%** 的 Top‑1 准确率，且在仅使用 **ResNet‑18**（从零开始训练）时已达 SOTA。  

#### 共性总结  
- **时序建模** 与 **跨模态信息融合**（文本‑视频、视觉‑关系）是提升长文本生成质量的关键。  
- **采样成本** 与 **运动特征提取** 的轻量化（如残差帧、off‑policy RL）正成为提升真实场景部署可行性的热点。  

---

## 四、人脸与姿态分析  

| 序号 | 关键贡献 | 数据/实验 |
|------|----------|-----------|
| **3** | **Structure Coherence Component** 引入 **动态稀疏图** 进行面部关键点回归；提出 **Soft Wing loss** 提升精度。<br>在 **WFLW、COFW、300W** 上实现 SOTA，COFW 失误率 0%。 | 多个人脸关键点基准 |
| **7** | **Pose Trainer**：基于最新 **pose estimation** 检测运动姿势，利用几何向量特征和机器学习算法给出纠正建议。收集了 100+ 运动视频（正确/错误），支持 Windows/Linux GPU 环境。 | 实用健康应用 |
| **12** | 提出 **Synthetic Face Dataset Generation** 框架：使用 **3D morphable face model** 合成 100 位虚拟身份的多姿态、光照、背景图像，实现大规模、可控的人脸数据生成。 | 生成式数据集工具 |
| **27** | **Deep Image Orientation Angle Detection**：结合 **CNN** 与专用角度损失函数，实现 0‑360° 任意角度的图像/文档方向估计，达到 SOTA。 | 方向校正任务 |
| **10**（已在检测章节） | 用 **RetinaFace + ArcFace** 建立血缘关系识别基线，显著提升 kinship 任务。 | 族谱人脸数据 |

#### 方向小结  
- **结构信息显式建模**（稀疏图、结构一致性）显著提升关键点定位鲁棒性。  
- **合成数据** 与 **姿态评估** 正向实际健康/安全场景渗透，说明学术成果正快速走向落地。  

---

## 五、弱监督 / 自监督学习  

| 序号 | 方法亮点 | 适用场景 |
|------|----------|----------|
| **4** | 通过 **Implicit**（精心设计卷积结构）和 **Explicit**（基于图论/博弈论的模块）两条路线利用上下文信息，取得在 **DeepScore** 目标识别、半监督学习、相似度学习等任务的 SOTA。 | 小样本或无标签的视觉任务 |
| **5** | **Off‑policy self‑critical RL** 让 **Transformer** 在视觉段落生成中可使用离线采样，提高训练效率。 | 长文本生成 |
| **11** | **WSRA**：弱监督（仅视频级文本）+ **Referring Attention** 机制，利用 **intra‑video、inter‑video、cross‑video** 三类信息进行时序‑文本对齐；在弱监督基准上显著领先。 | 视频检索、时序定位 |
| **21** | **DDT** 通过多模态分布迁移实现 **zero/few‑shot** 跨伪造方法的检测。 | 伪造检测的跨域鲁棒性 |
| **4** 中的 **graph‑theoretic modules** 也是弱监督相似度学习的关键实现。  

#### 趋势观察  
- **弱监督** 正从“只要有一点标签”向 **利用全局结构、跨模态关系** 迁移。  
- **图/博弈结构** 与 **离线策略** 为降低标注成本提供了可行路径。  

---

## 六、高效网络与整数化  

| 序号 | 关键技术 | 关键优势 |
|------|----------|-----------|
| **9** | **Bounded ReLU** + 量化机制 | 8‑bit 整数网络精度与浮点相当，显存/算力大幅下降 |
| **16** | **Sequential Feature Filtering Classifier (FFC)**：层级 **LayerNorm + ReLU** 过滤低激活单元，生成多路特征供同一分类器共享 | 在 ImageNet、COCO、Cityscapes、HMDB51 上提升精度，几乎无额外开销 |
| **24** | **Parameter Remapping** + **NAS**（FNA++） | 省去 ImageNet 预训练
