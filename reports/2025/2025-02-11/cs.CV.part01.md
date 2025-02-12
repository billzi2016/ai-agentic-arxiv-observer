# 2025-02-11 · cs.CV · Part 1/1

> 论文数：85 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑02‑11 cs.CV 当日研究动态报告  

**报告撰写原则**  
- 所有信息均直接摘自论文摘要，未进行任何推断或捏造。  
- 专有名词、模型名称、数据集名称均保留原英文。  
- 结构层次清晰：热点方向 → 代表性工作 → 方法亮点 → 研究趋势。  
- 对每篇论文均给出核心贡献、技术要点、实验场景/数据集以及取得的关键性能提升。  

---

## 一、热点方向概览  

| 方向 | 核心议题 | 代表性论文（编号） |
|------|----------|-------------------|
| **1. 多模态有害信息检测、检索与解释** | 跨模态（视频/图像+文本）仇恨检测、跨语言/文化检索、基于提示的零样本检索、结构侵权检测 | ①、13、14、28、40 |
| **2. 神经渲染与多人体 3D 重建** | 少量视角下的多人几何/光照恢复、几何约束、隐式表示 | ② |
| **3. 统计形状模型与医学解释** | 无监督统计形状建模、对 3D CT 分类的反事实解释、对心电图的预测式异常检测 | ③、4、33 |
| **4. 超低比特率图像压缩（生成式+扩散）** | 结合 VQ‑GAN 与 Diffusion、双流 LIC 架构 | 5 |
| **5. 新型视觉 Transformer 与高效架构** | Mamba（基于 State‑Space Model）、SparseFormer（稀疏 ViT），Reparameterized Attention，RAViT，Fast‑COS，Squeeze‑Heads KD，Vision‑Mamba | 6、14、37、39、56 |
| **6. 密集/大尺度目标检测** | 解决 NMS 重复/漏检、HRW（gigapixel） 检测、去同质化查询、变形目标 | 11、14、15、18、24、31、34、41、46 |
| **7. 医学图像分割与弱标注** | 半监督手写数学表达式、噪声细胞分割、半监督医学分割、3D 病灶定位、全景组织分割 | 7、25、41、45、48、55 |
| **8. 生成式扩散模型的应用与安全** | 视频/图像生成增强、扩散式抓取、扩散水印、受保护的对抗扰动、Prompt‑Direction‑Vectors、Masking‑Style‑Transfer | 5、12、13、16、42、44、45、46、73 |
| **9. 自监督/主动数据选择与持续学习** | 深伪造检测的增量学习、Active data selection、对抗训练、对抗学习的硬件实现 | 10、20、21、25、36、48 |
| **10. 大规模预训练与跨语言/文化多模态** | 100 B 规模预训练、俄语文化基准、低算力 VLM、Edge VLM、Omnidirectional Vision | 55、56、57、58、64、75、76 |
| **11. 3D 视觉感知与点云处理** | SE(3) 等价卷积、点云配准、3D Gaussian Splatting、透明对象深度补全、3D 多视图注册 | 44、57、61、68、71、72 |
| **12. 机器人与交互** | 目标抓取、姿态规划、运动与语义分离、自监督占据预测、自动驾驶 3D 占据模型 | 17、22、27、30、35、56、69 |
| **13. 其他创新** | 超高分辨率单图多视图生成、视觉‑语言导航、手术相位识别、EEG‑to‑fMRI 合成、图文记忆研究、医学热点实验平台 | 38、47、49、50、51、52、53、54、59、60、63、65、66、67、70、74、77、78、79、80、81、82、83、84、85 |

> **总体趋势**：  
> 1. **跨模态融合**正从单一模态（图像、文本）转向**视频‑文本‑音频**的统一框架，重点在于**跨模态交互机制**（如融合嵌入、提示向量）。  
> 2. **扩散模型**从单纯的图像合成扩展到**压缩、抓取、视频超分、风格转移、隐私保护**等多任务，产生了**混合‑Diffusion**的全新设计思路。  
> 3. **轻量化、能效硬件**（OscNet、RAViT、Fast‑COS）与 **自监督/半监督** 结合，针对实际部署（移动、边缘、自动驾驶）形成了系统性的解决方案。  
> 4. **大规模预训练**与 **文化/语言多样性**（RusCode、100 B 预训练）并行，体现了从**西方中心化**向**多元文化包容**的转变。  
> 5. **医学/生物信息** 领域的**不确定性建模、对抗解释、跨模态推理**正快速成熟，逐步向可解释、临床可用的方向靠拢。  

---

## 二、代表性工作详细解析  

> 为便于阅读，下列内容按“方向 → 论文编号 → 核心贡献/方法 → 实验设置与关键指标”组织，每篇均保留摘要中的原始信息。  

### 1️⃣ 多模态有害信息检测与检索  

| 编号 | 论文标题 | 核心贡献 & 方法 | 数据集 / 实验指标 |
|------|----------|----------------|-------------------|
| **[1]** | *Towards a Robust Framework for Multimodal Hate Detection: A Study on Video vs. Image-based Content* | 系统评估了 **融合嵌入（embedding fusion）** 在 **视频‑HateMM** 与 **图像‑Hateful Memes** 两类数据上的表现；发现 **视频** 场景下该方式提升 **9.9%** F1，图像‑文本 meme 中则受限于复杂跨模态关系。通过 **消融实验** 定位现有融合模型在 **细粒度跨模态交互**（尤其是 benign confounders）上的缺陷。 | HateMM（视频）与 Hateful Memes（图像）数据集；F1 提升 9.9%。 |
| **[13]** | *PDV: Prompt Directional Vectors for Zero-shot Composed Image Retrieval* | 提出 **Prompt Directional Vector (PDV)** 作为 **训练‑free** 的增强模块：① 动态调节文本嵌入的 **缩放因子**；② 将 **文本提示的语义变化** 迁移到 **图像特征**；③ **加权融合** 文本与图像嵌入。| 在多个 ZS‑CIR 基准上显著提升检索效果，兼容现有模型，计算开销极低。 |
| **[14]** | *SparseFormer: Detecting Objects in HRW Shots via Sparse Vision Transformer* | 针对 **HRW（high‑resolution wide）** 场景，提出 **SparseFormer**：仅在可能出现目标的 **稀疏窗口** 上使用 **注意力 token**，实现 **全局+局部** 注意力的高效融合；配套 **Cross‑slice NMS (C‑NMS)** 与 **多尺度策略**。| 在 **PANDA** 与 **DOTA‑v1.0** 两个 HRW 基准上提升 **检测精度 5.8%** 与 **速度 3×**。 |
| **[28]** | *Semantic to Structure: Learning Structural Representations for Infringement Detection* | 首次定义 **结构侵权（structural infringement）**，构建 **SIA（synthetic）** 与 **SIR（real）** 两套标注数据集；提出基于 **Diffusion + LLM** 的 **数据合成‑训练‑检测** 流程，能够捕捉 **艺术创作结构相似性**。| 在手工标注的 **SIA** 与 **SIR** 上显著提升检测准确率，展示对 **AI‑生成内容** 的结构侵权辨识能力。 |
| **[40]** | *RusCode: Russian Cultural Code Benchmark for Text‑to‑Image Generation* | 组织 **19 类俄式文化视觉概念**，收集 **1250 条俄语/英译 prompt**，形成 **RusCode** 基准，用 **人类对比评估** 检验主流生成模型的文化呈现能力。| 对比多款生成模型，展示出 **文化偏差**（西方中心化）在俄语场景下的显著缺失。 |

**亮点对比**  
- **[1]** 与 **[28]** 关注**有害/侵权信息**的**跨模态/跨域**检测，分别从**模型层面融合不足**和**数据合成不足**切入。  
- **[13]** 与 **[14]** 则是 **检索/检测** 场景下的 **增强技巧**：PDV 通过 **向量方向调节** 改善零样本检索，而 SparseFormer 通过 **稀疏注意力** 解决 **高分辨率大尺度** 的计算瓶颈。  

---

### 2️⃣ 神经渲染与多人体 3D 重建  

| 编号 | 论文标题 | 核心贡献 & 方法 | 数据集 / 实验指标 |
|------|----------|----------------|-------------------|
| **[2]** | *Few-Shot Multi-Human Neural Rendering Using Geometry Constraints* | 引入 **SMPL** 预计算网格作为 **几何约束**（签名距离正则化 + 边界框约束），并提出 **Ray regularization** 与 **Saturation regularization** 以在 **稀疏视图**（仅几张图）下恢复 **多人** 的 **形状 + 辐射**。| 在真实与合成多人体数据集上实验，取得 **SOTA** 相比其他神经重建方法。 |

**创新点**  
- **几何约束** 直接将 **显式人体模型** 融入 **隐式神经体**，显著提升 **遮挡、光照变化** 场景的恢复鲁棒性。  

---

### 3️⃣ 统计形状模型与医学解释  

| 编号 | 论文标题 | 核心贡献 & 方法 | 数据集 / 实验指标 |
|------|----------|----------------|-------------------|
| **[3]** | *Mesh2SSM++: A Probabilistic Framework for Unsupervised Learning of Statistical Shape Model of Anatomies from Surface Meshes* | **完全无监督** 从 **表面网格** 学习 **对应关系**，利用 **置换不变表示学习** 估计 **模板 → 目标形变**；**概率框架** 同时学习 **人口模板** 与 **Aleatoric 不确定性**，提升临床决策的可靠性。| 在多解剖结构、多个评价指标以及下游任务（如分割）上 **超越** 传统与深度 SSM 方法。|
| **[4]** | *Explaining 3D Computed Tomography Classifiers with Counterfactuals* | 将 **Latent Shift** 的 **2D Counterfactual** 生成扩展至 **3D CT**；采用 **切片‑基 auto‑encoder** + **梯度阻断** 技术，减轻 **显存压力**；在 **临床表型预测** 与 **肺部分割** 两个模型上验证可解释性。| 生成的 3D counterfactual 对医生可解释性友好，显存占用低。|
| **[33]** | *FADE: Forecasting for Anomaly Detection on ECG* | **自监督** 方式学习 **正常 ECG** 的 **未来预测**（Morphology‑inspired loss），利用 **预测误差** 进行 **异常检测**；无需大量标注异常样本。| 在 **MIT‑BIH NSR** 与 **MIT‑BIH Arrhythmia** 数据集上分别取得 **83.84%** 与 **85.46%** 的异常检测/正常分类准确率，优于传统方法。|

**共性**：均强调 **不确定性建模** 与 **对抗/解释机制**，从 **统计形状** 到 **医学影像** 提供更具可信度的决策依据。  

---

### 4️⃣ 超低比特率图像压缩（Hybrid‑Diffusion）  

| 编号 | 论文标题 | 核心贡献 & 方法 | 关键实验结果 |
|------|----------|----------------|--------------|
| **[5]** | *HDCompression: Hybrid‑Diffusion Image Compression for Ultra‑Low Bitrates* | 双流框架：**传统 LIC** 负责 **低频/结构保留**，**生成式 VQ‑model** 与 **Diffusion** 负责 **高频/感知质量**；Diffusion 使用 **Dense Representative Vector (DRV)**，轻量且采样调度简单；三路协同提升 **index map 预测**、**LIC fidelity** 与 **VQ‑latent 修正**。| 在 **超低比特率** 场景下，同类 **LIC**、**VQ** 与 **Hybrid** 基准的 **PSNR/LPIPS** 均有显著提升，兼顾 **压缩率** 与 **视觉质量**。|

---

### 5️⃣ 新型视觉 Transformer 与高效架构  

| 编号 | 论文标题 | 架构 / 关键技术 | 实验/评估 |
|------|----------|----------------|----------|
| **[6]** | *A Survey on Mamba Architecture for Vision Applications* | 综述 **Mamba（基于 State‑Space Model, SSM）** 在视觉任务中的最新进展，重点 **Vision Mamba (ViM)** 与 **VideoMamba**：双向扫描、选择性扫描、跨时空特征。| 归纳 **线性复杂度** 与 **上下文感知** 的优势，为后续视觉模型提供方向。|
| **[14]** | *SparseFormer: Detecting Objects in HRW Shots via Sparse Vision Transformer* | 已在 **1️⃣** 列出。 |
| **[37]** | *Fast‑COS: A Fast One‑Stage Object Detector Based on Reparameterized Attention Vision Transformer for Autonomous Driving* | 提出 **RAViT**：**RepMSDW**（可重参数化多尺度深度卷积）+ **RepSA**（可重参数化自注意力）；**RepFPN** 结合 **RepMSDW** 实现高效特征金字塔。| 在 **BDD100K** (AP₅₀=57.2%) 与 **TJU‑DHD** (AP₅₀=80.0%) 上实现 **GPU** 最高 **75.9%** 加速，显著领先 FCOS、YOLOF。 |
| **[39]** | *Optimizing Knowledge Distillation in
