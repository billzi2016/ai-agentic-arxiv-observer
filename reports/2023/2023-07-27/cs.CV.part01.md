# 2023-07-27 · cs.CV · Part 1/1

> 论文数：79 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑07‑27 计算机视觉 (cs.CV) 当日研究动态报告**  
（共 79 篇论文，全文基于摘要原文，未进行任何推断或增删）

---

## 一、热点概览

| 序号 | 研究热点 | 代表性论文（标题） | 关键创新点 |
|------|----------|--------------------|-----------|
| 1 | **基于隐式神经表示的三维重建与感知** | ① *Physically Plausible 3D Human‑Scene Reconstruction…* ② *NeRF‑Det* ③ *GET3D‑‑* ④ *MapNeRF* ⑤ *Seal‑3D* ⑥ *Take‑A‑Photo* ⑦ *Improved Neural Radiance Fields Using Pseudo‑depth* | • 通过对抗学习、图结构、或可学习相机采样，实现 **单目 RGB / 多视图** 场景的 3D 结构恢复，无需每帧优化 ②；<br>• 引入 **几何先验**（NeRF‑Det、MapNeRF）或 **双模态生成**（Seal‑3D）提升几何一致性；<br>• 兼顾 **姿态/形体**（GET3D‑‑）与 **多尺度体素特征**（Take‑A‑Photo）实现更通用的 3D 生成。 |
| 2 | **多模态/跨模态大模型与Few‑Shot学习** | ① *GenCo* ② *Med‑Flamingo* ③ *CITE* ④ *PromptStyler* ⑤ *GFSLT‑VLP* ⑥ *TextManiA* ⑦ *GaitMorph* ⑧ *GADER* | • 把 **对比学习/生成器** 与 **少样本微调** 结合（GenCo）提升遥感/医学少样本分类/分割；<br>• **视觉‑语言预训练**（Med‑Flamingo、CITE、PromptStyler）实现 **零/少样本** 诊断、域适应；<br>• **文本驱动特征增强**（TextManiA）和 **离散码最优传输**（GaitMorph）为无标注数据提供强大语义/姿态变换；<br>• **双向知识蒸馏**（GADER）实现从 RGB 到轮廓的跨模态迁移。 |
| 3 | **鲁棒检测／异常检测与安全防御** | ① *Robust Detection, Association, and Localization of Vehicle Lights* ② *FakeTracer* ③ *Unified Adversarial Patch* ④ *Self‑Supervised Graph Transformer for Deepfake Detection* ⑤ *MIM‑OOD* ⑥ *R‑LPIPS* ⑦ *EnSolver* ⑧ *When Measures are Unreliable* | • 从 **上下文‑级联 CNN** 到 **图‑Transformer**，针对 **车辆灯光、DeepFake、跨模态攻击** 提出高精度定位或可检测的对抗样本；<br>• **无监督异常检测**（MIM‑OOD）用 Masked Image Modeling 取代 Auto‑Regressive 方案，大幅加速；<br>• **感知鲁棒性**（R‑LPIPS）通过对抗训练提升感知相似度度量安全性。 |
| 4 | **自监督、对比学习与记忆增强** | ① *MAMTCF* ② *Memory‑augmented Multi‑Task Collaborative Framework* ③ *vox2vec* ④ *Mixture of Self‑Supervised Learning* ⑤ *Online Clustered Codebook* ⑥ *R‑Block* | • 引入 **记忆库** 与 **多任务协同**（MAMTCF）捕获外观+运动变化，提高交通事故检测；<br>• **跨层对比、聚类 VQ‑VAE**（Online Codebook）解决码本崩溃问题；<br>• **结构化 Dropout+互学习**（R‑Block）提升卷积网络正则化效果。 |
| 5 | **点云 / 3D 语义理解** | ① *Clustering based Point Cloud Representation Learning* ② *pCTFusion* ③ *P2C* ④ *PointOdyssey* ⑤ *Rotation‑Invariant Random Features* | • **类内聚类** 与 **子类模式**（Clustering）提升点云分割/检测鲁棒性；<br>• **卷积‑Transformer 融合**（pCTFusion）兼顾局部与全局依赖；<br>• **自监督单视图补全**（P2C）无需完整数据即可恢复形状；<br>• 大规模 **合成长期点追踪数据集**（PointOdyssey）为长时序点云跟踪提供基准；<br>• **随机特征旋转不变** 为 3D 点云提供轻量但强效的基线。 |
| 6 | **深度估计与 HDR / 低光** | ① *FS‑Depth* ② *LLDiffusion* ③ *High Dynamic Range Imaging via Visual Attention Modules* | • 同时建模 **焦距‑尺度模糊**（FS‑Depth）显著提升跨相机深度泛化；<br>• **扩散模型 + 退化表征**（LLDiffusion）实现低光增强；<br>• **视觉注意力模块**（VAM）聚焦最显著区域，提升 HDR 重建质量。 |
| 7 | **医学图像/放射学自动标注与领域适应** | ① *MIM‑OOD* ② *Taxonomy Adaptive Cross‑Domain Adaptation* ③ *CITE* ④ *Fed‑MAS* ⑤ *RadiologyNET* ⑥ *Mask Tuning (R‑AMT)* | • **Masked Image Modeling** 与 **生成式对比学习** 解决 OOD 异常检测；<br>• **优化轨迹蒸馏** 同时处理 **域漂移** 与 **标签集不一致**（Taxonomy Adaptive）；<br>• **文本嵌入注入**（CITE）提升病理图像少样本分类；<br>• **联邦自监督先验**（Fed‑MAS）缓解医学数据极端不平衡；<br>• **无监督聚类**（RadiologyNET）实现 130 万放射图像自动标注。 |
| 8 | **姿态、动作与行为分析** | ① *HTNet*（微表情） ② *Sample Less, Learn More*（高效动作识别） ③ *TEDi*（长序列动作生成） | • **层级 Transformer** 捕获细粒度肌肉运动（HTNet）；<br>• **帧特征恢复** 大幅降低采样帧数，同时保持 >99% 的精度；<br>• **时间轴‑扩散**（TEDi）实现任意长度的动作合成。 |
| 9 | **文本/语言驱动的视觉任务** | ① *Gloss‑Free Sign Language Translation* ② *Retrieval‑augmented Pseudo Sentence Generation* ③ *PromptStyler* ④ *Text‑ManiA* | • **跨模态 CLIP+掩码学习** 打通手语视觉‑语言桥梁；<br>• **检索增强伪句生成** 让无标注图像自动获得高质量描述；<br>• **Prompt‑驱动风格生成**（PromptStyler）实现无图像的源‑自由风格化；<br>• **语言模型向视觉特征迁移**（TextManiA）提升稀少样本与不平衡分布下的特征表达。 |
| 10| **其他应用与工具** | ① *360VOT*（全景目标跟踪基准） ② *EFLNet*（红外小目标） ③ *Semantic Image Completion*（GAN） ④ *Fast Dust Sand Image Enhancement* ⑤ *EnSolver*（CAPTCHA） | • **全景跟踪基准**（360VOT）提出 **视场‑框** 表示与新评价指标；<br>• **红外小目标检测** 引入 **自适应阈值聚焦损失** 与 **归一化高斯沃瑟斯坦距离**；<br>• **GAN‑逆向与多样化修复** 为图像恢复提供新思路；<br>• **去雾‑颜色校正** 专用于沙尘环境；<br>• **不确定性‑驱动 CAPTCHA 求解**（EnSolver）提供 OOD 检测保障。 |

---

## 二、主题深度解析

### 1. 隐式神经场（NeRF）与三维生成的快速突破
- **对抗学习取代优化**：论文① 用 **图结构 + 对抗训练** 学习人‑物理交互的可行姿态，实现 **单帧** 3D 重建，摆脱传统的 **多帧优化**。
- **几何感知的NeRF**：NeRF‑Det（②）在检测分支共享 MLP，利用 **几何先验** 让 NeRF 在 **检测/视点合成/深度估计** 三任务间共享特征，省去每场景的昂贵优化；在 ScanNet 与 ARKITScenes 上提升 3~4 mAP。
- **不确定性驱动的跨轨道合成**：MapNeRF（④）把 **地图语义**（路面、车道）注入 NeRF，使用 **不确定性密度监督** 与 **深度 warping**，实现 **非轨道视角** 合成，突破仅限于已行驶路径的限制。
- **单视图 3D 生成**：GET3D‑‑（⑤）引入 **可学习相机采样器**，面对未知姿态与尺度仍能生成 **对齐且纹理清晰** 的 3D 形体；Take‑A‑Photo（⑥）通过 **跨模态 2D‑视图生成** 用图像指导点云特征学习，显著提升 ScanObjectNN 与 ShapeNetPart 的精度。
- **多尺度体素与深度引导**：Improved NeRF（⑦）通过 **多尺度编码体积** 与 **深度‑监督** 同时学习，进一步提升新视点合成与稠密几何恢复，且不依赖每场景优化。

> **趋势**：从“单场景优化 → 端到端可学习的几何先验 → 跨模态/多尺度融合”，未来研究可能聚焦 **实时 NeRF‑检测**、**跨任务共享**（检测+分割+深度）以及 **通用相机/姿态估计**。

### 2. 多模态大模型与少样本学习
- **对比学习 + 生成器**（GenCo）在遥感数据上通过 **特征空间扩增**（生成器）提升 **few‑shot classification/segmentation**；在 Agriculture‑Vision、EuroSAT 上分别超过全监督基准。
- **Med‑Flamingo** 基于 **OpenFlamingo-9B** 继续在医学图文对齐数据上预训练，实现 **few‑shot 医学 VQA** 与 **理由生成**，在 USMLE‑style 数据上提升 20% 的医生评分。
- **CITE** 将 **生物医学文本嵌入** 注入病理图像特征，使在 **少标注** 情况下实现领先性能；同样思路在 **PromptStyler** 通过 **文本 style token** 实现 **source‑free** 域泛化。
- **GaitMorph** 与 **GADER** 通过 **离散码本 + 最优传输** 或 **双螺旋签名 + 蒸馏**，在 **无标注/弱标注** 环境下生成丰富的 gait 变体，极大提升 **远距离、户外** 行人识别（提升 25.2%）。
- **TextManiA** 证明 **大语言模型（BERT/GPT）** 隐含视觉语义，可通过 **特征映射** 为视觉空间提供 **语义扰动**，在 **类不平衡/稀缺样本** 场景中显著提升准确率。

> **趋势**：**跨模态知识渗透**（文本→视觉、视觉→语言）正成为提升 **few‑shot/zero‑shot** 能力的主流手段。未来可能出现 **多任务统一的跨模态蒸馏框架**，让单一模型兼顾视觉、语言、3D 与医学等多种感知需求。

### 3. 鲁棒检测与安全防御
- **Vehicle Light Corner Detection**（②）采用 **上下文级联 CNN** 与 **中心近似**，在 LISA Lights 数据集上实现 **4.77 px** 平均误差，适配车道变更推断。
- **FakeTracer**（⑦）在 **训练阶段植入可持续/可抹除的 trace**，让面部换脸模型在生成时保留 **可检测的水印**，在多种 DeepFake 场景下实现高检测率。
- **Unified Adversarial Patch**（⑨）通过 **形状优化 + 分数感知迭代** 同时欺骗 **可见光与红外** 检测器，攻击成功率 >80%，并具备角度鲁棒性。
- **Self‑Supervised Graph Transformer**（⑨）结合 **对比学习** 与 **图‑Transformer**，在 **跨数据集、压缩/模糊** 场景下保持领先的 DeepFake 检测效果。
- **MIM‑OOD**（⑩）用 **Transformer‑Masked Image Modeling** 替代 AR 模型，实现 **25×** 推理加速，DICE 提升至 0.458，显示对 **医学 OOD** 的高效检测能力。

> **趋势**：对抗防御正从 **像素层面隐蔽** 向 **跨模态、全局图结构** 迁移，且 **速度与精度** 双提升已成为新标配。

### 4. 自监督、记忆与对比学习的融合
- **MAMTCF**（③）构建 **光流重建 + 未来目标定位** 双任务，并加入 **记忆增强的运动表征**，显著提升对 **ego‑vehicle 与非 ego** 事故的检测。
- **vox2vec**（
