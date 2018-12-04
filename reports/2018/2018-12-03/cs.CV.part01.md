# 2018-12-03 · cs.CV · Part 1/1

> 论文数：48 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

## 2018‑12‑03 计算机视觉（cs.CV）当日研究动态报告  

**数据来源**：本日 arXiv 报告共收录 48 篇论文（标题 + 摘要），全部在摘要层面进行了细致梳理。报告遵循 **“严格依据摘要，不增添未出现信息”** 的原则，保留所有模型、数据集、方法英文原名，力求信息密度高、结构清晰、面向非专业读者的科普化表达。

---  

### 一、热点方向概览  

| 方向 | 涉及论文（编号） | 研究动机 / 关键问题 | 代表性贡献 |
|------|-----------------|----------------------|------------|
| **1. 域适应 / 随机化** | 1、25、26、27、28、30 | 真实‑合成域差距大、标注昂贵；如何让模型在目标域上保持性能 | • **Adversarial Domain Randomization (ADR)**（1）将随机采样改为“对抗式”采样；<br>• **Similarity‑Constrained Alignment (SCA)**（25）加入三元组约束，实现类内紧凑、类间分离；<br>• **Boosted Inverse Perspective Mapping**（26）利用对抗学习提升鸟瞰视图质量；<br>• **SPLAT**（27）通过像素级变换实现检测器的跨域迁移；<br>• **Visual Memory for Robust Path Following**（28）结合路径抽象与视觉记忆，实现跨域路径复现；<br>• **Self‑Adaptive Visual Navigation (SAVN)**（30）用元学习让导航策略在未见环境中快速适应。 |
| **2. 多任务统一网络** | 2、12、16、30、46 | 视觉‑语言、时空、几何等任务常被分别训练，导致知识难共享、推理成本高 | • **Multi‑task Hierarchical Vision‑Language Representation**（2）层次化共享表征，一层对应一种任务；<br>• **Deep Hierarchical Machine (DHM)**（12）融合决策树式路由与深度特征，支持分类/回归；<br>• **SUSiNet**（16）同一个 CNN 同时输出显著图、动作分类、视频摘要；<br>• **SAVN**（30）把“学习‑学习”元学习框架视作一种跨任务自适应机制；<br>• **Towards Accurate Generative Models of Video**（46）提出 **FVD** 评价指标，兼顾画质、时序、 diversity，推动视频生成任务的统一评估。 |
| **3. 医学图像分割 & 诊断** | 3、4、5、7、8、29、42、45、48 | 病灶标注成本高、3D 体积大、训练数据稀缺 | • **Elastic Boundary Projection (EBP)**（3）在 3D 体数据上仅用 2D 网络预测“弹性壳”实现高效分割；<br>• **Deformable Multi‑path Ensemble Model (D‑MEM)**（4）结合可变形卷积、DenseBlock 与集成，刷新 Herlev 数据集 ZSI=0.933；<br>• **XNet**（5）专为小规模 X‑ray 数据设计的轻量网络，达到 92% 准确率；<br>• **SUSAN**（7）用 CycleGAN + 分割网络实现跨 MRI 对比度的无标注分割；<br>• **Window Setting Optimization (WSO)**（8）端到端学习 CT 窗宽窗位，提升脑出血与结石检测；<br>• **Context Encoding Chest X‑rays**（29）基于 GAN‑inpainting 学习健康组织的上下文，对异常区域进行差分可视化；<br>• **Disease Detection in Weakly Annotated Volumetric Images**（42）用 Conv‑LSTM 处理 3D CT，二分类 AUC=0.83；<br>• **Learning to Unlearn**（45）提出去除医学数据集偏差的“unlearning”框架，提升跨研究通用性；<br>• **Bayesian DNN for Brain Segmentation**（48）采用 spike‑and‑slab dropout 进行贝叶斯推断，提供像素级不确定性。 |
| **4. 对抗攻击 & 鲁棒性** | 6、21、23、39 | 研究对抗扰动在非分类任务（检索、生成）中的威力，或者改进 GAN 训练稳定性 | • **Universal Perturbation Attack Against Image Retrieval**（6）首次针对检索系统构造通用扰动，使排名显著下降；<br>• **Disentangling Adversarial Robustness and Generalization**（21）从流形视角阐释“对抗 vs 泛化”并提出 on‑manifold 攻击可提升准确率；<br>• **Wasserstein GAN with Total Variational Regularization**（23）用 TV 正则代替梯度惩罚，提升训练稳定性并控制多样性‑质量权衡；<br>• **Semantic Image Inpainting Through Improved WGAN**（39）改进 WGAN 生成器/判别器结构并加入感知/上下文损失，提升大面积缺失区域的恢复质量。 |
| **5. 视觉特征跨域、低秩张量 & 3D 点云** | 9、14、15、24、31、34、41、44、47 | ① 传统特征难在新系统间复用；② 高阶张量建模受限于 3‑way；③ 点云/表面几何缺少统一卷积框架 | • **Hybrid Auto‑Encoder (HAE) + Undirected Affinity Measurement (UAM)**（9）实现 SIFT、DELF 等 16 种特征之间的翻译与相似度度量；<br>• **Tensor N‑tubal Rank & WSTNN**（14）提出 N‑way 张量展开与加权核范数，实现多模态低秩恢复；<br>• **Nesti‑Net**（15）用 多尺度点统计 (MuPS) + MoE 估计 3D 点云法向；<br>• **What can I do here?**（24）将几何表示 + 3D saliency 网络统一，实现快速多实例 affordance 检测（4× 效率提升、7× 加速）；<br>• **Disentangling Latent Hands (dVAE)**（31）利用离散化 VAE 实现手部图像合成与 3D 手势估计；<br>• **ZerNet**（41）用 Zernike 多项式在任意曲面上实现卷积，从而推广 CNN 到非欧几里得结构；<br>• **Deep Learning for Classical Japanese Literature**（47）发布 **Kuzushiji‑MNIST / Kuzushiji‑49 / Kuzushiji‑Kanji** 三套手写日文数据集，促进文化类视觉任务；<br>• **Deep Learning Architect: Classification for Architectural Design**（44）把建筑作品的风格划分为 34 类，利用 CNN 发现建筑师之间的视觉相似性；<br>• **Identification and Recognition of Rice Diseases and Pests**（34）对比 VGG16、InceptionV3 与轻量化 CNN，取得 93.3% 精度并大幅压缩模型体积。 |
| **6. 视频 / 行为 / 生成** | 10、33、46、32、35 | ① 行为识别需要时空特征融合；② 视频生成需分离动作与内容；③ 评估视频生成质量缺乏统一度量 | • **Spatial‑Temporal Fusion CNN**（10）双流（帧‑光流）并探索多种融合策略，构建 6 类模拟驾驶行为数据集（1237 条）并取得显著提升；<br>• **Two‑StreamVAN**（33）用动作标签驱动的两条流（内容+运动）生成高质量人类动作视频；<br>• **Fréchet Video Distance (FVD)**（46）提出面向视频的统计距离并提供 **StarCraft‑2 Videos (SCV)** 基准；<br>• **DeepVoxels**（32）学习 3D 持久特征体素，直接在 2D 重渲染 loss 下实现新视角合成；<br>• **Brain Tumor Segmentation Ensemble**（35）用 3D U‑Net 集成提升多模态 MRI 子区划分，同时给出基于辐射特征的生存时间回归。 |
| **7. 其他创新** | 11、13、17、18、19、20、22、35、36、37、38、40、43、49 (*) | 包括遥感变化检测、光学心率活动识别、文本去除、低成本机器人视觉、未知混合失真恢复、头部姿态、光谱估计、手语大数据、QR 码去噪、Sinogram‑直接诊断、主动学习标注、数据驱动服装模拟等 | 详细内容见下文 **每篇论文核心贡献**。  

> (*) 由于篇幅限制，编号 49 在原列表中并不存在，故本报告仅覆盖 1‑48 号。  

---

### 二、每篇论文的核心贡献（按编号顺序）  

#### 1. **Adversarial Domain Randomization (ADR)**
- **问题**：传统 Domain Randomization 在模拟参数上均匀采样，导致大量无信息样本，训练成本高。  
- **方法**：将采样视作强化学习策略；奖励 = 负的 learner 损失，使采样“对抗”当前模型。  
- **亮点**：在 CLEVR、Syn2Real、VIRAT 上，仅用更少合成图像即可得到比 DR 更好的目标检测、分类效果，尤其生成 **截断/遮挡目标** 和 **混淆类别** 等“难样本”。  

#### 2. **Multi‑task Learning of Hierarchical Vision‑Language Representation**
- **问题**：视觉‑语言任务（图像检索、VQA、视觉定位）多独立训练，缺乏共享语义表征。  
- **方法**：层次化多任务网络；底层学习通用视觉‑语言嵌入，高层专门化对应任务；采用注意力可视化解释学习过程。  
- **结果**：在三大基准上均超过单任务模型，且对注意力图的可视化展示了任务间的语义关联。  

#### 3. **Elastic Boundary Projection (EBP)**
- **问题**：3D 医学分割要么使用 2D 切片（上下文不足），要么使用 3D 网络（显存、缺少预训练）。  
- **创新**：把 **“寻找 3D 边界 = 2D 曲面”** 重新表述为在 3D 空间放置枢轴点、沿密集方向测距；用 2D 网络判断每条射线是否落在目标内部，迭代收敛到真实边界。  
- **优势**：不切片、无需 3D 卷积；在腹部器官分割上取得竞争性 Dice 分数，代码已开源。  

#### 4. **Deformable Multi‑path Ensemble Model (D‑MEM)**
- **问题**：Pap smear 细胞核形状多样，单一网络难兼顾形变与大小变化。  
- **技术**：基于 U‑Net 引入 **DenseBlock** 传递特征；使用 **可变形卷积** 适应不规则核形；构建 **多路径 ensemble**（不同超参）降低偏差。  
- **成绩**：在 Herlev 数据集上 ZSI=0.933，刷新 SOTA。  

#### 5. **XNet – 小数据集的 X‑Ray 分割**
- **场景**：医院常缺乏大规模标注 X‑Ray 数据。  
- **方案**：整体端到端 CNN，专为 **小样本** 设计（网络轻量、参数正则化）。  
- **结果**：整体准确率 92%，F1=0.92，AUC=0.98，显著超过传统聚类/熵方法以及在非医学领域预训练的网络。  

#### 6. **Universal Perturbation Attack Against Image Retrieval**
- **攻击目标**：让检索系统返回 **不相关图像**（破坏特征邻域关系）。  
- **方法**：生成 **retrieval‑agnostic UAP**；采用 **多尺度随机 resize** 兼容不同输入大小；使用 **ranking distillation** 让攻击在黑盒设置下仍有效。  
- **实验**：四大检索数据集（如 Oxford5k）上 mAP、mP@10 均出现显著下降；对 Google Images 实际搜索亦有效。  

#### 7. **SUSAN – Segment Unannotated image Structure using Adversarial Network**
- **难点**：跨 MRI 对比度训练分割模型，需要大量配对标注。  
- **核心**：利用 **CycleGAN** 完成不同对比度之间的图‑图翻译；在翻译网络旁加入 **joint segmentation branch**，实现只用单套公开标注即可分割两套本地 MRI（骨骼/软骨）。  
- **意义**：显著降低标注成本，提升跨序列医学分割通用性。  

#### 8. **Practical Window Setting Optimization (WSO)**
- **背景**：CT 诊断依赖 **window/level** 调整，深度学习往往忽略此步骤。  
- **方案**：在 CNN 前加入可训练的 **window selection module**，端到端学习最优窗口范围。  
- **实验**：在脑出血和泌尿结石检测任务上，WSO‑优化模型均超越全 Hounsfield 范围训练及固定窗口基线。  

#### 9. **Towards Visual Feature Translation**
- **问题**：不同检索系统使用的特征（SIFT、DELF、NetVLAD…）无法直接迁移。  
- **方法**：**Hybrid Auto‑Encoder (HAE)** 同时最小化 **translation loss**（源→目标特征）和 **重构 loss**；再基于 HAE 设计 **Undirected Affinity Measurement (UAM)** 量化特征之间的相似度。  
- **结果**：在 16 种公开特征上实现跨特征检索；首次给出 SIFT 与 DELF 等特征的相似度矩阵。  

#### 10. **Spatial
