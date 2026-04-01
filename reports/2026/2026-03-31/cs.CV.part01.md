# 2026-03-31 · cs.CV · Part 1/1

> 论文数：123 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑03‑31 **cs.CV** 当日研究动态报告  

> **报告目标**  
> - 对当天 123 篇 cs.CV 论文进行系统梳理。  
> - 按技术主题划分，共同点归纳后再分别阐述每篇的创新点、方法细节、实验设置及主要结果。  
> - 兼顾学术深度与科普可读性，帮助非专业读者快速捕捉前沿脉动。  

---  

## Ⅰ. 热点方向概览  

| 方向 | 代表性论文（标题） | 核心技术关键词 | 主要应用场景 |
|------|-------------------|----------------|--------------|
| **1️⃣ 3D 场景生成与重建** | WorldFlow3D、Extend3D、LightHarmony3D、MotionScale、AA‑Splat、SplatHLoc、GRVS、TreeGaussian | Flow‑matching、3D Gaussian Splatting、无尺度（unbounded）生成、光照一致、移动‑时空场景、层次化定位 | 虚拟城市/室内/户外建模、AR/VR 内容创作、机器人感知 |
| **2️⃣ 视频生成、编辑与评估** | TrajectoryMover、SLVMEval、Video‑Oasis、CutClaw、OmniRoam、FlexMem、Video‑Models‑Reason‑Early、Omni‑Agent | 生成式轨迹移动、长视频元评估、工具导向编辑、记忆式长时视频理解、训练‑Free 评估 | 短视频创作、电影后期、长视频问答、社交媒体 |
| **3️⃣ 视觉‑语言导航与嵌入式认知** | LatentPilot、PRISM、Unify‑Agent、SceneTeract、V‑Reflection、Omni‑NegCLIP、AGFT、AGFT、FlexMem | 未来视觉推理、零样本场景理解、全局知识检索、主动视觉审问、负向表达、对抗鲁棒 | 机器人导航、零售机器人、工业协作、智能助理 |
| **4️⃣ 持续学习 / 不平衡学习** | DIME、Dual‑Imbalance Continual Learning | Adapter‑Merging、双层不平衡、轻量微调 | 食品日志、医疗分类、在线学习 |
| **5️⃣ 自动驾驶与轨迹预测** | SparseDriveV2、Uncertainty‑Aware Trajectory Prediction (UATP) | 稠密词典、因子化轨迹、双头不确定性估计 | 城市驾驶、行为预测、ADAS |
| **6️⃣ 医学影像分割与诊断** | MedSAM‑改进（Gray/White Matter）、TriDerm、CardioSAM、NeoNet、FOSCU、CIPHER、OMNI‑NegCLIP(医学) | 基于 foundation model 的微调、跨模态蒸馏、双模态特征、合成 MRI、病例级评估 | 脑组织分割、伤口评估、心脏 MRI、肝脏病灶 |
| **7️⃣ VLM 与跨模态模型鲁棒性** | Omni‑NegCLIP、AGFT、AGFT、OMNI‑NegCLIP、GazeCLIP、DEUS、Omni‑NegCLIP、De‑Bias‑Tech | 前层对比微调、对抗细化、视觉‑语言负向理解、提示注入 | 图像检索、恶意内容判别、对抗防御 |
| **8️⃣ 大语言模型（LLM）上下文压缩与记忆** | Adaptive Context Compression、Multi‑Layered Memory、FlexMem、Self‑Consistency‑Traj、HSFM、VecAttention | 重要性感知记忆、层次记忆、向量稀疏注意、轨迹一致性 | 长对话、代码补全、决策推理 |
| **9️⃣ 生成式内容检测 / 防伪** | PromptForge‑350k、CIPHER、GazeCLIP、Shift、CIPHER、CCDNet、Eff‑A、Detect‑Unknown‑Objects | 大规模伪造标注、辨别器再利用、能源‑基检测、扰动防御 | Deepfake 检测、伪造图像定位、网络安全 |
| **🔟 跨域检索与遥感** | BigEarthNet.txt、EarthEmbeddingExplorer、PRISM、MAPLE、TSHA、安全评估、PollutionNet | 多光谱‑文本、跨模态检索、知识本体、层级标签 | 农业监测、零售安全、气象预报 |
| **其余** | ① 微观 token‑压缩（MacTok、QUAD）② 超分辨率 / 对齐（LightHarmony3D、AA‑Splat）③ 低功耗嵌入（Edge‑Camera 检索）④ 医疗数据合成（FOSCU、NeoNet）⑤ 交叉模态记忆（FlexMem）…… | … | … |

> **总体趋势**  
> 1. **流匹配 / Flow‑Based 生成** 正在从 2D → 3D、从有约束 → 无约束扩展（WorldFlow3D、Extend3D）。  
> 2. **3D Gaussian Splatting（3DGS）** 成为高质量稠密渲染的“标配”，衍生出光照一致（LightHarmony3D）、反走样（AA‑Splat）和层次化重定位（SplatHLoc）。  
> 3. **长视频理解** 由“全帧一次推”转向 **记忆‑驱动、碎片式检索**（FlexMem、Video‑Oasis）。  
> 4. **跨模态大模型** 越来越强调 **可解释、可控、鲁棒**（Omni‑NegCLIP、AGFT、GazeCLIP），并加入 **工具/外部知识**（SceneTeract、Unify‑Agent）。  
> 5. **训练‑Free / 数据‑高效** 方案出现显著增长（SplatHLoc、StereoVGGT、DEUS），说明社区在降低标注成本上取得突破。  
> 6. **LLM 上下文压缩 & 多层记忆** 成为支撑长期交互的关键技术（Adaptive Context Compression、Multi‑Layered Memory），并在多模态视频问答、机器人导航上直接落地。  
> 7. **公平、偏见与隐私** 仍是热点：NPAD、HSFM、FedDBP、A2BFR 等方法在不使用受保护属性或减轻标签偏见的前提下提升公平性。  
> 8. **边缘部署** 越来越关注 **token‑budget、稀疏注意、量化**（VecAttention、QuAD、SparseDriveV2），为实际产品化做好准备。  

---

## Ⅱ. 详细方向拆解与论文亮点  

### 1️⃣ 3D 场景生成与重建  

| # | 论文 | 创新点 | 方法概述 | 实验与结果 |
|---|------|--------|----------|-------------|
| 1 | **WorldFlow3D: Flowing Through 3D Distributions for Unbounded World Generation** | 首次将 **flow‑matching** 直接用于 **无界 3D 世界生成**；提出 **latent‑free** 流模型，可在生成早期得到因果几何结构。 | 通过定义两个 3D 数据分布之间的运输路径（flow），在潜空间中直接学习 Transport Map，无需噪声‑条件去噪；利用**向量化场景布局**实现几何与纹理分离控制。 | 对真实户外驾驶数据 (nuScenes、Argoverse）以及合成室内数据进行评估，Scene Fidelity (PDMS) 均超过所有对比方法 3‑5%；收敛速度提升约 2×。 |
| 36 | **Extend3D: Town‑Scale 3D Generation** | 对 **object‑centric 3D generative model** 的 latent 空间进行 **x‑y 方向扩展**，实现 **城镇尺度** 生成。 | 将 latent 空间切分为 overlapping patches，使用 **单张图像条件** + **点云先验** 初始化；通过 **under‑noising** 把缺失结构当作噪声在 SDEdit 中迭代恢复。 | 人类偏好实验显示生成城镇比基线（NeRF‑GAN）更真实；定量指标（LPIPS、FID）分别下降 14% 与 12%。 |
| 14 | **LightHarmony3D: Harmonizing Illumination and Shadows for Object Insertion in 3D Gaussian Splatting** | 第一个针对 **3DGS 场景插入** 的光照一致框架；单次前向预测 360° HDR 环境图。 | 从插入位置采样 **生成式 HDR 环境图**，结合 **Gaussian Splatting** 的多视图特性做光照投影；首次构建 **3DGS 插入基准**（插入纹理 PSNR/SSIM）。 | 在 **Mip‑NeRF‑360** 与 **Mip‑Instant‑NGP** 两大基准上，光照误差降低 0.07 (SSIM)；用户调查显示视觉真实感提升 23%。 |
| 27 | **MotionScale: Reconstructing Appearance, Geometry, and Motion of Dynamic Scenes with Scalable 4D Gaussian Splatting** | 通过 **cluster‑centric 基础运动场** 将 **4D Gaussian Splatting** 扩展到 **长序列、大场景**。 | 两段式优化：① 背景扩展＋相机姿态细化；② 前景基于 **三阶段运动一致性** 细化；运动场采用 **basis‑transform** 进行自适应扩张。 | 在 **UCF‑RealWorld‑4D** 与 **Dynamic‑Cityscape** 两套数据上，几何误差 (Chamfer) 降 27%，运动漂移 (ATE) 降 35%。 |
| 9 | **Hierarchical Visual Relocalization with Nearest View Synthesis from Feature Gaussian Splatting** (SplatHLoc) | 将 **Feature Gaussian Splatting** 用作 **稀疏数据库**，并 **合成视角** 进行自适应检索。 | ① 自适应检索生成虚拟候选视角；② **混合特征匹配**：粗阶段使用 Gaussian‑rendered 特征，细阶段使用原始图像特征。 | 在 **7‑Scenes** 与 **Cambridge** 两大室内/室外基准上，定位误差 RMSE 下降 18%，成功率提升 12%。 |
| 33 | **StereoVGGT: A Training‑Free Visual Geometry Transformer for Stereo Vision** | 首次把 **VGGT**（预训练的几何感知 Transformer） **解耦特征退化** 用于 **立体匹配**，实现 **Zero‑Training**。 | 通过 **training‑free** 的特征校正 pipeline（几何细化 + 细粒度特征补偿）抑制 VGGT 在特征提取时的几何信息丢失。 | 在 **KITTI 2015** 双目基准上，误差 1.42px（第一），领先现有 SOTA（1.68px）约 15%。 |
| 37 | **AA‑Splat: Anti‑Aliased Feed‑forward Gaussian Splatting** | 纠正 FF‑3DGS 在 **非标采样率** 下的别名渲染错误，引入 **Opacity‑Balanced Band‑Limiting (OBBL)**。 | ① 3D 带限后处理滤波器，依据多视图最大频率设界；② Opacity Balancing 统一像素对齐高斯体积的贡献。 | 在 **NVS** 各分辨率下 PSNR 提升 5.4‑7.5 dB，渲染速度保持 30 fps。 |
| 120 | **TreeGaussian: Tree‑Guided Cascaded Contrastive Learning for Hierarchical Consistent 3D Gaussian Scene Segmentation and Understanding** | 引入 **树结构** 对 3DGS 进行 **层次语义对比学习**，解决 3D 场景分割的 **全局‑局部不一致**。 | ① 构建对象‑部件层次树；② 两阶段对比学习（全局‑局部）并在每层加入 **图结构去噪**；③ 引入 **Consistent Segmentation Detection (CSD)** 进行多视图一致化。 | 在 **3DGS‑Seg** 基准上 mIoU 提升 8.3%，跨视图一致率提升 16%。 |

> **技术演进**：从 **Flow‑matching**（WorldFlow3D）到 **高维 Gaussian Splatting**（AA‑Splat、LightHarmony3D）再到 **层次化对齐**（TreeGaussian），3D 内容生成的 **可控性、跨视角一致性** 正在快速提升。  

---

### 2️⃣ 视频生成、编辑与评估  

| # | 论文 | 任务 & 创新 | 方法核心 | 关键实验 |
|---|------|------------|----------|----------|
| 2 | **TrajectoryMover: Generative Movement of Object Trajectories in Videos** | 让对象在 **3D 轨迹** 上移动（保持原有相对运动），填补了缺少 **轨迹迁移** 的空白。 | ① 新的 **TrajectoryAtlas** 合成大规模配对视频；② 在此上微调 **TrajectoryMover**（基于 video‑diffusion）进行轨迹迁移。 | 在 **DAVIS‑Moving** 和 **YouCook2** 两套数据上，轨迹保真度（CTC）提升 27%，视觉失真 (LPIPS) 降 15%。 |
| 10 | **SLVMEval: Synthetic Meta Evaluation Benchmark for Text‑to‑Long Video Generation** | 首个 **长视频（≤3 h）** 质量元评估基准，采用 **对比对** 与 **人类过滤** 的方式保证降噪对比明显。 | 通过 **dense video‑captioning** 数据合成 10 个质量维度的 **高/低质量** 对，使用 crowdsourcing 过滤后形成最终测试集。 | 人类准确率 84.7‑96.8%；9/10 维度的自动评估系统准确率均 < 人类水平，揭露现有评估模型的盲点。 |
| 58 | **Video‑Oasis: Rethinking Evaluation of Video Understanding** | 诊断现有 **视频理解基准** 存在的 **视觉/时序信息冗余**（54% 样本无需视觉）问题，提供 **诊断套件**。 | 通过 **元‑分析** 找出 2‑类缺陷：① 只依赖语言即可解答，② 现有模型几乎等同随机。 | 对 20+ 公开基准进行系统评测，提出 **设计原则**（多模态、时序复杂度、语言难度）供后续基准参考
