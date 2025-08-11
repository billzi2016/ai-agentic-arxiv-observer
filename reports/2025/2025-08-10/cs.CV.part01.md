# 2025-08-10 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑08‑10 cs.CV 研究动态报告  
**共 45 篇论文**（第 1/1 部分）  

> 本报告严格依据摘要内容撰写，所有专有名词、模型、数据集、方法均保留原英文，避免任何未出现的推断。结构上先对同一方向的共性进行归纳，再逐篇阐述各自的创新与实验亮点，力求信息密度高、条理清晰，并对非专业读者给出简要科普解释。

---

## Ⅰ 热点方向概览

| 方向 | 代表性论文（篇号） | 关键技术 | 应用场景 |
|------|-------------------|----------|----------|
| **生成模型（GAN / Diffusion）在医学、艺术、动画等领域的质量评估与控制** | 1、4、5、15、30、31、33、42 | GAN、Diffusion、Score Distillation Sampling、Linear Attention、Gaussian Splatting | 医学 X‑ray 合成、行人轨迹预测、草图动画、JPEG 去噪、建筑三维重建 |
| **轻量化、高效网络设计** | 7、22、25、34、45 | LMF、Large Kernel Attention、Linear Attention、Efficient Video‑Text、轻量卷积 | 显著目标检测、实时语义分割、移动端视频‑文本、事件相机长序列、动漫上色 |
| **多模态/视觉语言模型（VLM）能力提升、个性化、开放世界学习** | 18、19、24、26、28、38、41 | 小‑大协同、OOD + 增量学习、Continual Instruction Tuning、Planner‑Refiner、Bias 诊断、AuraScore | 大模型个性化、开放世界增量、跨语言文档检索、视频‑语言对齐、性别偏差剖析、音视频推理 |
| **3D/4D 动态交互感知（HOI、点云、Gaussian Splatting、Pansharpening）** | 6、17、31、32、33、36、44 | Decoupled Diffusion, Contact‑consistent, 4D‑QA, Feature‑Tailor, DIP‑GS, 4D Gaussian Splatting | 人‑物交互预测、第一人称动态问答、城市建筑重建、跨传感器全色增强、稀疏视角 3D 重建、角色动画 |
| **医学图像恢复与分割** | 2、9、10、21、23、27、34 | Mask‑aware上/下采样、Depth‑Guided、Rectified Flow、Synthetic‑Match、轻量 CNN、基于检索的 Captioning | 壁画数字修复、植物图像恢复、真实世界超分辨、少标注分割、龙果质量检测、图像描述 |
| **模型解释、可靠性与安全** | 11、20、35、37、39、40 | 多模态边界保留、Activation Maximization、Forgery Experts、LoRA + RF、学习偏差利用 | 图像篡改定位、特征可视化、对抗鲁棒检测、基于扩散的伪造证据、噪声异常检测、医疗废物分类 |
| **预训练 & 知识蒸馏** | 3、13、14、16、29、30 | 动态模式对齐、Landmark‑guided、Adaptive Scan Mamba、Spatial‑Spectral Union‑Intersection、深层概念注入 | 轻量人形视觉、视觉语音识别、细粒度分割、光谱目标跟踪、个性化文本‑图像、JPEG 去噪 |
| **行业落地与工具库** | 41、43、44、45 | Audio‑Visual Reasoning Bench、Multimodal Continual Instruction Tuning、FormCoach、GANime | 多模态推理评估、持续学习基准、AI 健身教练、动漫上色流水线 |

> **总体趋势**：  
> 1. **Diffusion → 医学合成** 与 **质量感知** 相结合，出现了系统化的“医师阅片”评估（篇 1）。  
> 2. **轻量化模型** 与 **移动端部署** 继续渗透到实时分割、视频‑文本等任务，显著提升了帧率（篇 7、22、25）。  
> 3. **多模态大模型的可控化**（小‑大协同、Test‑time Reflection）和 **开放‑世界学习** 正在成为大模型实用化的关键（篇 18、19）。  
> 4. **Gaussian Splatting** 与 **Deep Image Prior** 成为稀疏视角 3D 重建的热点，配合语义先验（篇 31、33）。  
> 5. **对抗安全与偏差诊断** 逐步从单一检测向 **统一框架** 迁移，融合专家模块、检验器和自适应激活（篇 35、37）。  

---

## Ⅱ 生成模型与合成图像

### 1. 医学影像合成质量评估  
**[1] Perceptual Evaluation of GANs and Diffusion Models for Generating X‑rays**  
- **任务**：在 MIMIC‑CXR 数据集上，以四种异常（AT、LO、PE、ECS）为条件，合成胸片。  
- **方法**：对比 **GAN**（未指明具体架构）与 **Diffusion Model（DM）**，并组织 3 位经验不同的放射科医生进行真实/合成判别及异常一致性评分。  
- **发现**：  
  - DMs 在整体视觉真实感上领先；  
  - 对于“无 ECS”这一具体异常，GAN 的准确率更高。  
  - 通过观察放射科医生使用的视觉线索（如解剖结构细节）揭示了当前模型在“感知空洞”上的不足。  
- **意义**：为医学数据增强提供了客观的感知评估基准，指出了 GAN 与 DM 的互补优势，提醒后续工作在提升临床可用性时需结合专家感知特征。

### 2. 行人轨迹预测的意图感知  
**[4] Intention‑Aware Diffusion Model for Pedestrian Trajectory Prediction**  
- **任务**：在 ETH、UCY、SDD 三个基准上预测行人未来轨迹。  
- **创新**：  
  - **短期意图**：使用残差极坐标表示（方向 + 幅度）捕获细粒度运动。  
  - **长期意图**：可学习的 token‑based 终点预测器，生成多候选目标并估计概率。  
  - **扩散过程**：加入自适应引导和残差噪声预测器，提高去噪精度。  
- **实验**：在所有基准上取得与最新方法竞争的误差指标，验证了意图建模对多模态轨迹预测的价值。

### 3. Sketch‑to‑Video 动画  
**[5] SketchAnimator: Animate Sketch via Motion Customization of Text‑to‑Video Diffusion Models**  
- **任务**：将单张草图转换为符合参考视频运动的动画（“一跳的汽车”）。  
- **三阶段框架**：  
  1. **Appearance Learning**：用 LoRA 将草图外观信息注入预训练 T2V（Text‑to‑Video）模型。  
  2. **Motion Learning**：同样使用 LoRA 融入参考视频的运动特征。  
  3. **Video Prior Distillation**：通过 **Score Distillation Sampling (SDS)** 优化每帧贝塞尔曲线的参数，使其运动轨迹与参考视频对齐。  
- **优势**：仅需一次参考视频（one‑shot）即可实现自定义运动，实验显示在保持草图外观的同时成功复现复杂运动模式。

### 4. 图像动画的线性注意力与运动残差  
**[15] Consistent and Controllable Image Animation with Motion Linear Diffusion Transformers**  
- **背景**：现有图像动画仍以 U‑Net 为主，计算复杂且难以保持外观一致。  
- **核心**：  
  - 替换 **vanilla self‑attention** 为 **Linear Attention**（降低二次复杂度），构建 **Text‑to‑Video** 骨干网络。  
  - **Motion Residual Learning**：模型仅学习运动残差，而非完整帧，提升时序一致性。  
  - **DCT‑based Noise Refinement** + **Dynamics Control**：在推理阶段抑制突发运动噪声，兼顾平滑与表达力。  
- **实验**：在多项动画基准上实现更高的视觉质量（FPS = ≈ 30 +），并展示了在 **运动迁移** 与 **视频编辑** 中的通用性。

### 5. JPEG 压缩伪影去除  
**[30] SODiff: Semantic‑Oriented Diffusion Model for JPEG Compression Artifacts Removal**  
- **任务**：从高压缩率 JPEG 中恢复细节。  
- **方法**：  
  - **Semantic‑Aligned Image Prompt Extractor (SAIPE)** 将低质量图像特征投射到与文本编码器语义空间对齐的嵌入。  
  - **Quality‑Factor‑aware Time Predictor**：学习图像的实际 QF，以动态决定扩散去噪的起始时间步。  
- **结果**：在 PSNR/SSIM/LPIPS 上显著超过最新的卷积/Transformer 方法，证明语义引导可显著提升单步 Diffusion 的修复能力。

### 6. Gaussian Splatting 与建筑重建  
**[31] GS4Buildings: Prior‑Guided Gaussian Splatting for 3D Building Reconstruction**  
- **创新**：不依赖 SfM，而是直接从 LoD2 **语义建筑模型** 初始化 3D Gaussian。随后利用 **先验深度 / 法线图** 进行约束，提升几何一致性。  
- **可选模式**：仅对建筑区域进行重建，显著削减 Gaussian 数目（‑71.8 %）并保持高精度。  
- **实验**：在城市数据集上提升 **完整度 + 20.5 %**、**几何误差 ‑32.8 %**，展示了语义先验对大规模城市建模的价值。

### 7. 稀疏视角下的 3DGS  
**[33] DIP‑GS: Deep Image Prior For Gaussian Splatting Sparse View Recovery**  
- **关键点**：借助 **Deep Image Prior (DIP)** 的内部结构先验，采用 **粗‑细两级** 优化方式，使 3D Gaussian 在仅有少量视角时仍可恢复。  
- **不依赖** 任何预训练的深度模型（如深度估计或生成模型），纯粹利用输入帧的自信息。  
- **实验**：在多套稀疏视角基准上实现 SOTA 级别的重建质量，证实了 DIP 对 3DGS 的有效增强。

### 8. 其它生成类工作  
| 论文 | 任务 | 核心技术 | 主要实验/数据 |
|------|------|----------|----------------|
| **[15]** | 图像动画 | Linear Attention + Motion Residual + DCT噪声精炼 | 多平台动画、运动转移 |
| **[30]** | JPEG 去噪 | 语义引导 + QF‑aware 时间预测 | JPEG‑LS、DIV2K |
| **[31]** | 城市建筑 3D 重建 | 语义先验 Gauss. Splatting | 大规模城市数据 |
| **[33]** | 稀疏视角 3D 重建 | Deep Image Prior | 稀疏视角对比集 |
| **[42]** | Novel View Synthesis 对比 Photogrammetry | 修改版 Gaussian Splatting + Blender | SSIM/PSNR/LPIPS/分辨率对比 |

> **科普解释**：  
> - **GAN** 通过两个网络（生成器‑判别器）相互竞争来学习分布；**Diffusion** 则先向噪声“扩散”，再逆向“去噪”，更擅长捕捉细节、但采样慢。本期多数工作在 **质量‑效率**、**语义‑控制** 两方面展开权衡。

---

## Ⅲ 轻量化与高效网络

### 1. 多尺度特征的轻量模块  
**[7] Lightweight Multi‑Scale Feature Extraction with Fully Connected LMF Layer for Salient Object Detection**  
- **LMF 层**：使用 **Depthwise separable dilated convolutions** 形成全连接结构，实现多尺度特征聚合。  
- **网络 LMFNet**：仅 0.81 M 参数，却在 5 大显著目标检测基准上达到或逼近 SOTA，显示轻量化多尺度提取仍可保持竞争力。

### 2. 双边大核注意力（Real‑Time 语义分割）  
**[22] BEVANet: Bilateral Efficient Visual Attention Network for Real‑Time Semantic Segmentation**  
- 引入 **Large Kernel Attention (LKA)** 与 **Sparse Decomposed Large Separable Kernel Attentions (SDLSKA)**，构建 **双边**（视觉‑结构）注意力流。  
- **CKS** 动态调节感受野；**DLKPPM** 融合膨胀卷积与大核池化。  
- **性能**：在 Cityscapes 上 33 FPS、mIoU = 81.0 %（预训练），实现实时且高精度分割。

### 3. 移动端视频‑文本（跨模态）  
**[25] MobileViCLIP: An Efficient Video‑Text Model for Mobile Devices**  
- 将 **Temporal Structural Reparameterization** 融入轻量图像‑文本基座，配合大规模高质量 **Video‑Text** 语料进行预训练。  
- **速度**：MobileViCLIP‑Small 比 InternVideo2‑L14 快 **55.4×**，比 InternVideo2‑S14 快 **6.7×**；而 **零样本检索** 表现仍与大模型相当甚至优于后者（MSR‑VTT 上 +6.9 %）。

### 4. 轻量化 3D 角色动画  
**[36] CharacterShot: Controllable and Consistent 4D Character Animation**  
- 先基于 **DiT‑based** 2D 动画模型预训练，再通过 **Dual‑Attention + Camera Prior** 生成多视角 3D 视频。  
- 使用 **Neighbor‑Constrained 4D Gaussian Splatting** 优化，
