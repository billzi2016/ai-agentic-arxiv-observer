# 2022-08-24 · cs.CV · Part 1/1

> 论文数：62 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2022‑08‑24   cs.CV   当日研究动态报告**  
（共 62 篇论文，全文基于摘要原文撰写，未进行任何捏造或推断）

---

## Ⅰ. 本日热点方向概览  

| 序号 | 热点方向 | 涉及论文（标题） |
|------|----------|------------------|
| 1 | **三维重建 / 体素 / 点云** | ① *A new explainable DTM generation algorithm…* ② *E‑NeRF: Neural Radiance Fields from a Moving Event Camera* ③ *PeRFception: Perception using Radiance Fields* ④ *Robust Motion Averaging for Multi‑view Registration…* ⑤ *AGO‑Net: Association‑Guided 3D Point Cloud Object Detection Network* ⑥ *Learning crop type mapping from regional label proportions…* |
| 2 | **图像超分/恢复（包括大气湍流、去模糊）** | ① *SwinFIR* ② *RZSR* ③ *AT‑DDPM* ④ *Event‑based Image Deblurring with Dynamic Motion Awareness* |
| 3 | **生成式模型与人脸编辑** | ① *3D‑FM GAN* ② *3D‑Controllable Face Manipulation* |
| 4 | **多模态视觉‑语言、VQA 与检索** | ① *FashionVQA* ② *Bidirectional Contrastive Split Learning for VQA* ③ *MuMUR* ④ *VISTANet* ⑤ *Symbolic Replay: Scene Graph as Prompt for Continual Learning on VQA* |
| 5 | **动作/情感识别（多模态）** | ① *Modality Mixer for Multi‑modal Action Recognition* ② *ICANet* |
| 6 | **目标检测 / 实例分割的效率与鲁棒性** | ① *Comparison of Object Detection Algorithms for Street‑level Objects* ② *Iterative Multi‑scale Feature Aggregation (IMFA)* ③ *ssFPN* ④ *Motion Robust High‑Speed Light‑Weighted Object Detection With Event Camera* ⑤ *YOLOPv2* ⑥ *Fast and Precise Binary Instance Segmentation of 2D Objects for Automotive Applications* |
| 7 | **半监督 / 无监督 / 自监督学习** | ① *Semi‑Supervised and Unsupervised Deep Visual Learning: A Survey* ② *Self‑Supervised Endoscopic Image Key‑Points Matching* ③ *Mutual Knowledge Distillation (MKD) for Semi‑supervised Semantic Segmentation* |
| 8 | **视觉安全、隐私与对抗** | ① *Discovering Transferable Forensic Features for CNN‑generated Images Detection* ② *On the Design of Privacy‑Aware Cameras* ③ *Unrestricted Black‑box Adversarial Attack Using GAN with Limited Queries* ④ *Trace and Detect Adversarial Attacks on CNNs using Feature Response Maps* |
| 9 | **新颖特征/网络结构、可解释性** | ① *Eigencontours applied to PolarMask* ② *Radial Basis Function Networks for CNNs* ③ *gSwin: Gated MLP Vision Model* ④ *Learnable human mesh triangulation for 3D human pose and shape estimation* ⑤ *K‑Order Graph‑oriented Transformer* |
| 10| **数据增强、标注效率** | ① *Nine‑dot Moving Least Square (ND‑MLS)* ② *Visual Subtitle Feature Enhanced Video Outline Generation* ③ *Weakly Supervised Airway Orifice Segmentation in Video Bronchoscopy* |
| 11| **跨模态检索、跨语言** | ① *MuMUR* |
| 12| **其它有趣应用** | ① *Active Gaze Control for Foveal Scene Exploration* ② *Full Body Video‑Based Self‑Avatars for Mixed Reality* ③ *Automatic detection of faults in race walking* 等。

---

## Ⅱ. 详细工作梳理  

### 1. 三维重建、体素与点云  

| 编号 | 论文标题 | 核心贡献 / 方法亮点 | 任务场景 / 实验 |
|------|----------|--------------------|-----------------|
| 1 | **A new explainable DTM generation algorithm with airborne LIDAR data** | 提出基于“地面平滑连通、非地面具锐度变化”假设的开源 DTM 生成算法，可超越局部邻域限制，解释性强；对复杂地形进行块划分实验，优于多种最新算法。 | 城市、环境、地球科学的数字高程模型构建。 |
| 9 | **E‑NeRF: Neural Radiance Fields from a Moving Event Camera** | 首次利用高速运动事件相机直接估计 NeRF，解决帧相机在高速、HDR 条件下的模糊与曝光问题；在仅事件或事件+帧两种输入下均可恢复高质量渲染。 | 机器人导航、检查、可视化等需要快速、HDR 场景建模的任务。 |
| 40 | **PeRFception: Perception using Radiance Fields** | 基于 Plenoxels 的大规模隐式 3D 表示数据集（对象‑centric 与 scene‑centric），实现分类与分割的统一输入；提出针对背景的增强防止过拟合。 | 3D 感知任务的统一表示学习。 |
| 14 | **Robust Motion Averaging for Multi‑view Registration of Point Sets Based Maximum Correntropy Criterion** | 将 Laplacian kernel‑based maximum correntropy 引入运动平均框架，使用 SOCP 求解全局运动增量；提供自适应 kernel‑width 以在大量离群点下仍保持效率与鲁棒性。 | 多视角点云配准（尤其在噪声/离群点较多的工业或遥感场景）。 |
| 51 | **AGO‑Net: Association‑Guided 3D Point Cloud Object Detection Network** | 通过“概念域”(无遮挡、细节丰富) 与“感知域”(真实、噪声) 的跨域特征关联，使用注意力加权提升远距离、遮挡目标检测；plug‑and‑play、无需推理时额外开销。 | KITTI、nuScenes、Waymo 等自动驾驶点云检测基准。 |
| 46 | **Learning crop type mapping from regional label proportions in large‑scale SAR and optical imagery** | 利用政府提供的作物比例标签做在线深度聚类，结合对比学习得到样本级分类器；在巴西两大地区的 SAR 与光学数据上均表现优于全监督基线。 | 农业遥感作物种类映射，解决像素级标注成本高的问题。 |

**趋势解读**：  
- **事件相机 + NeRF** 正在突破传统帧图像对光照、运动的依赖，向 **高速、HDR 场景** 快速建模迈进。  
- **基于统计鲁棒性（correntropy）或跨域特征关联** 的注册/检测方法提升了在噪声、遮挡严重情况下的可靠性。  
- **大规模隐式 3D 表示数据集**（PeRFception）为 **3D 感知 + 视觉任务** 统一建模提供了新平台。  

---

### 2. 图像超分辨率与恢复  

| 编号 | 论文标题 | 方法要点 | 关键实验结果 |
|------|----------|----------|--------------|
| 2 | **SwinFIR: Revisiting the SwinIR with Fast Fourier Convolution and Improved Training for Image Super‑Resolution** | 将 **Fast Fourier Convolution (FFC)** 替代 SwinIR 中的局部窗口注意力，实现图像宽域感受野；复用数据增强、预训练、特征集合提升效果；不增加推理时延。 | 在 Manga109 上 PSNR 达 **32.83 dB**（比 SwinIR 提升 0.8 dB）。 |
| 11 | **RZSR: Reference‑based Zero‑Shot Super‑Resolution with Depth Guided Self‑Exemplars** | 结合 **Reference‑based SR** 与 **Zero‑Shot SR**：在测试时仅利用输入图像内部跨尺度匹配得到高频参考块；使用深度信息进行参考块检索；网络内部加入非局部注意力。 | 在多种真实低分辨率图像上显著超越传统 ZSSR 且对未见图像比完全监督 SISR 更稳健。 |
| 7 | **AT‑DDPM: Restoring Faces degraded by Atmospheric Turbulence using Denoising Diffusion Probabilistic Models** | 首次将 **DDPM** 用于大气湍流去噪；提出快速采样技术降低条件 DDPM 推理时长；在合成与真实湍流数据上验证高保真度恢复。 | 在真实大气湍流人脸上实现可视化恢复，代码公开。 |
| 24 | **Event‑based Image Deblurring with Dynamic Motion Awareness** | 将 **modulated deformable convolutions** 的偏移与调制掩码从事件中动态估计，形成运动感知层；采用粗‑细多尺度重建；首次提供真实 RGB‑blur 与对应事件对齐的数据集。 | 在合成数据上 PSNR 提升 1.57 dB，真实事件数据提升 1.08 dB。 |

**趋势解读**：  
- **全频域卷积（FFC）** 与 **扩散模型（DDPM）** 成为突破传统 CNN/Transformer 超分辨率感受野的关键手段。  
- **利用自生成参考块（Zero‑Shot）** 与 **深度引导的自示例** 能显著提升在真实低分辨率场景的泛化。  

---

### 3. 生成式模型与人脸编辑  

| 编号 | 论文标题 | 创新点 | 结果亮点 |
|------|----------|--------|----------|
| 5 | **3D‑FM GAN: Towards 3D‑Controllable Face Manipulation** | 条件 GAN 框架，联合 **输入图像编码** 与 **物理渲染的 3D 编辑** 进入 StyleGAN 潜空间；提出 **乘性协同调制 (multiplicative co‑modulation)** 与两套训练策略，端到端学习后无需额外微调。 | 在编辑可控性、身份保持、照片真实感上全面超越前作，尤其在大姿态与域外图像上表现更好。 |
| 3 | **Learnable human mesh triangulation for 3D human pose and shape estimation** | 两阶段：CNN 估计 **网格顶点坐标** → 通过顶点拟合 SMPL 获取关节旋转与形状；利用网格顶点提供更丰富信息，易于学习。 | 在 Human3.6M、MPI‑INF‑3DHP 上显著提升关节旋转与形状估计精度，位置估计保持竞争力。 |

**趋势解读**：  
- **将 3D 渲染信息直接注入 GAN 潜空间** 成为实现精确 3D 控制的有效路径。  
- **中间网格顶点** 作为桥接图像与 SMPL 的中介，解决了关节旋转与形状的歧义问题。

---

### 4. 多模态视觉‑语言、VQA 与跨语言检索  

| 编号 | 论文标题 | 关键技术 | 实验/数据规模 |
|------|----------|----------|----------------|
| 4 | **FashionVQA: A Domain‑Specific Visual Question Answering System** | 自动构建 **1.68 × 10⁸** 条问答对（207 k 张时尚图像）+ 难度均衡模板；使用统一 **Transformer 编码‑解码** 架构；通过大规模专属数据实现超人类准确度。 | 在人类生成的非模板问题上仍保持领先。 |
| 28 | **Bidirectional Contrastive Split Learning for Visual Question Answering** | 将多模态 VQA 任务 **拆分** 为表示模块 + 对比学习模块，支持 **去中心化**（隐私）训练；采用 **对比损失** 加强自监督；在 VQA‑v2 上对 5 种 SOTA VQA 模型均提升。 | 对抗双键后门攻击表现出更强鲁棒性。 |
| 42 | **MuMUR: Multilingual Multimodal Universal Retrieval** | 使用机器翻译生成 **多语言视觉‑文本对**，在 **多语言预训练模型** 上学习统一视觉‑文本嵌入；在 5 大视频检索数据集以及 Flickr30k、Multi30k 上均取得 SOTA。 | 同时提升单语言和跨语言检索性能。 |
| 31 | **VISTANet: Visual Spoken Textual Additive Net for Interpretable Multimodal Emotion Recognition** | 三模态（图像、语音、文本）融合，提出 **K‑Average Additive Explanation (KAAP)** 解释每模态贡献；自建 **IIT‑R MMEmoRec** 数据集（4 类情绪）。 | 在该数据集上整体准确率 **80.11 %**，优于单/双模态配置。 |
| 60 | **Symbolic Replay: Scene Graph as Prompt for Continual Learning on VQA Task** | 为 VQA 连续学习设计 **Scene Graph Prompt Replay**（无真实数据）+ 统一 VQA 网络；构建 **CLOVE** 基准，覆盖 **scene‑incremental** 与 **function‑incremental** 两大场景。 | 实验证明在防止灾难性遗忘的同时保持新任务适应性。 |

**趋势解读**：  
- **大规模领域专属 VQA 数据集**（FashionVQA）展示了 “从模板生成到真实语言” 的闭环训练路径。  
- **去中心化/隐私保护的多模态学习**（BiCSL）正从传统集中式转向 **联邦或分割学习**。  
- **跨语言、多媒体检索** 通过 **机器翻译 + 多语言预训练** 获得统一向量空间，显著提升非英语检索能力。  

---

### 5. 动作识别与情感分析
