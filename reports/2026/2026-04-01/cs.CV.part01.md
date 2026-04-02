# 2026-04-01 · cs.CV · Part 1/1

> 论文数：121 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑04‑01 cs.CV 当日研究动态报告  

## 一、总体概览  

- **论文数量**：本日共计 121 篇 cs.CV 论文，覆盖 **视频异常检测、3D 重建、跨模态感知、医学影像、视觉‑语言模型 (VLM) 质量控制、隐私安全、持续学习** 等多个前沿方向。  
- **技术热点**  
  1. **混合建模 + 单任务高效化**：如 VADMamba++、VLM‑in‑the‑Loop 等，把多任务或多模态的优势迁移到单一输入模式，实现 **性能‑效率双提升**。  
  2. **自监督 / 小样本学习**：Mine‑JEPA、MAESIL、PULSAR‑Net 等在 **数据稀缺** 环境下通过领域专属自监督或物理先验取得突破。  
  3. **视觉语言模型的可控性与质量保证**：First Logit Boosting、ACT、ACT‑Now、VLM‑in‑the‑Loop 等聚焦 **降低幻觉、提升可信度**，并提供 **plug‑in** 或 **训练‑free** 的通用方案。  
  4. **高效 3D 表示与渲染**：Gaussian Splatting 系列（ARGS、TRiGS、Diff3R、DirectFisheye‑GS）以及 **自动化多视图几何**（Reliev3R、HIT）在 **大规模动态图形** 与 **稀视图场景** 上实现了 **内存/时间线性或对数** 复杂度。  
  5. **跨域迁移 / 域适应**：COTTA、VAE‑MMD、COTTA、CL‑VISTA、CLeaRS 等针对 **不同地区、不同机构、不同传感器** 的分布偏移提出了 **无标签或轻标签** 的适配框架。  
  6. **隐私与安全**：mmWave‑Anomaly、FecalFed、FADE、Adversarial Attacks on SAR、JAMMEval 等从 **物理层、模型层、系统层** 多维度探索 **对抗鲁棒** 与 **隐私‑preserving** 方案。  

下面按主题对所有论文进行归类、核心贡献解读，并指出每个方向的共性与亮点。

---

## 二、主题细分与代表性工作  

### 1. 视频异常检测、视频对象分割与相关任务  

| 编号 | 论文标题 | 核心贡献 & 方法要点 | 适用场景 |
|------|----------|-------------------|----------|
| **[1] VADMamba++** | 将 **Gray‑to‑RGB** 单通道→三通道重构任务引入 VAD，去除光流依赖；使用 **Mamba‑CNN‑Transformer** 混合 backbone 捕获多样化正样本；**双重不一致**（结构 vs 色彩）提升异常可见度；单任务 **frame‑level** 输入即可超越 SOTA。 | 监控摄像头、工业流水线异常检测，特别是 **只能提供单帧** 时。 |
| **[7] TEP (Tracking‑Enhanced Prompt)** | 为 SAM3 引入 **外部跟踪模型 + 多模态大语言模型 (LLM)** 生成 **tracking‑enhanced prompts**，无需训练即可提升对 **细小/语义主导目标** 的分割；赢得 PVUW 2026 Complex VOS 赛季第一。 | 复杂场景下的目标跟踪‑分割，如体育赛事、无人机视角。 |
| **[12] FADE** | 首个针对 **Tracking‑by‑Query‑Propagation** (TBP) 的对抗攻击框架，提出 **Temporal Query Flooding** 与 **Temporal Memory Corruption** 两大策略；同时提供 **可物理实现的差分管线**。 | 为视频监控、自动驾驶多目标追踪系统提供安全评估基准。 |
| **[31] TF‑SSD** | 完全 **training‑free** 的共显著对象检测 (CoSOD) 方法，结合 **SAM**（提取候选掩码）与 **DINO**（显著性注意）进行跨图像原型选择。 | 快速原型级别的共显著检测，如多图检索、媒体内容审核。 |
| **[13] First Logit Boosting (FLB)** | 训练‑free **长程视觉信息保持** 技术：把第一个生成 token 的 logits 累加到后续 token 的预测中，抑制 LVLM 长文本生成过程中的 **视觉衰减** 与 **对象幻觉**。 | 大语言模型驱动的多模态对话、报告生成等需要长序列输出的场景。 |
| **[24] Think‑Act‑Build (TAB)** | 将 **2D VLM** 与 **多视图几何** 融合，实现 **零样本 3D‑VG**；提出 **Semantic‑Anchored Geometric Expansion** 以在未观测帧中补全视角；对 **ScanRefer / Nr3D** 达到 **超越全监督** 的表现。 | AR/VR 中的自然语言定位、机器人 3D 场景交互。 |
| **[53] Multicentric thrombus segmentation** | 创新 **Attention‑Based Recurrent Network + 渐进模态 Dropout**，针对 **多中心、模态缺失** 的小体积血栓分割任务显著提升稳健性。 | 临床脑卒中影像诊断，跨医院部署。 |
| **[57] DisCo** | 解决 **Subject‑Driven T2I** 中的 **相似度‑可控性悖论**：先 **视觉‑语言解耦**（主体仅从图像抽取、文本仅提供编辑指令），后 **RL‑驱动重新耦合**，实现 **高保真主体 + 精准文本控制**。 | 交互式内容创作、广告生成。 |
| **[58] MotionGrounder** | 首个 **多对象** 可控 **Diffusion‑Transformer** 视频运动迁移框架，使用 **Flow‑based Motion Signal** 与 **Object‑Caption Alignment Loss**；推出 **Object Grounding Score (OGS)** 统一评估空间‑语义一致性。 | 动作捕捉、数字人视频生成。 |
| **[62] 4D Representation for Training‑Free Agentic Reasoning** | 将 **2D VLM** 与 **点云、深度、分割** 结合，构建 **显式 4D 表示**；在 **手术视频** 上展示显著的时空推理提升。 | 手术辅助 AI、医疗机器人。 |
| **[84] Sub‑metre Lunar DEM** | 开源 **全流程** （配准、立体匹配、ICP 对齐）生成 **20‑30 cm** 分辨率的月球 DEM，首次公布 **从 OHRC 多视图到 DEM** 的完整管线。 | 月球探测导航、科研。 |
| **[86] ONE‑SHOT** | **视频合成** 中的 **空间‑解耦运动注入 + Hybrid Context Integration**，实现 **人物‑场景** 的高质量、长时段可编辑合成；突破传统 3D 预处理的效率瓶颈。 | 电影特效、虚拟主播。 |

**共性趋势**：  
- **向单模态/单任务高效化** 迁移（VADMamba++、TF‑SSD、FLB）。  
- **利用外部追踪/语言模型** 作为 “prompt” 提升基模型的 **细粒度理解**（TEP、TAB、ONE‑SHOT）。  
- **对抗安全** 与 **鲁棒评估** 成为视频追踪/检测的必备环节（FADE、FADE、FADE）。  
- **生成‑分割闭环** 通过 **diffusion‑transformer** 与 **motion signal** 实现雨后重构，推进 **多对象运动迁移**（MotionGrounder、ONE‑SHOT、DisCo）。

---

### 2. 多模态感知、雷达/激光 & 声呐  

| 编号 | 论文标题 | 核心创新 | 适用场景 |
|------|----------|----------|----------|
| **[2] PULSAR‑Net** | 利用 **Full‑Waveform LiDAR** 与 **Simultaneous Laser Sensing**，通过 **U‑Net + Axial Spatial Attention** 还原 **jamming 攻击** 下的点云；提供 **physics‑aware 合成数据集**，在真实静态/移动场景中重建率分别达 **92 % / 73 %**。 | 自动驾驶、关键基础设施的激光雷达防护。 |
| **[5] mmAnomaly** | 融合 **mmWave Radar + RGB‑D**，使用 **Conditional Latent Diffusion** 合成期望雷达谱并对比实测，定位 **隐蔽武器 / 穿墙入侵 / 摔倒**，F1 达 **94 %**、定位误差 < 1 m。 | 监控、安防、隐私受限环境的异常检测。 |
| **[6] Mine‑JEPA** | 在 **Side‑Scan Sonar** 上首次采用 **SIGReg**（正则化 SSL）进行 **领域内自监督** 预训练，仅 1,170 张未标注图像即可超越 1.7B 预训练 **DINOv3**；ViT‑Tiny 参数仅 ¼。 | 海底地雷/矿物检测，低资源海军任务。 |
| **[8] VLM‑in‑the‑Loop** | 将任意 **ECG digitization** 后端包裹在 **VLM‑feedback** 循环中，使用 **tool grounding** 将 VLM 评估锚定在 **信号分析工具** 输出上，显著提升 **判读质量**（从 71 % → 89 %）。 | 医疗记录数字化、远程诊断平台。 |
| **[27] MATHENA** | 使用 **Mamba** 替代传统 Conv／Transformer 完成 **牙科 OPG** 四任务（检测、龋齿分割、异常检测、发育阶段）统一框架；通过 **矩形四向 VSS** 实现 **O(N) 全局感受野**。 | 牙科自动化诊断，提升跨任务效率。 |
| **[63] PixelPrune** | 在 **文档 / GUI** VLM 场景中发现 **像素级冗余**，通过 **预测编码** 直接在像素空间剪枝，提升 **ViT 编码** 与 **LLM 推理** 效率（最高 4.2× 加速）。 | 高分辨率文档理解、交互式 UI 检索。 |

**共性趋势**：  
- **全波形 / 物理先验** 在传感器攻击恢复（LiDAR）与 **雷达多模态融合**（mmWave）取得实质性突破。  
- **自监督** 从大模型 (DINOv3) 向 **领域小样本**（Mine‑JEPA）迁移，实现 **更高效的特征学习**。  
- **VLM–Tool 交互**（VLM‑in‑the‑Loop）提供 **可插拔质量保障**，让传统流水线受益于大模型的通用常识。  

---

### 3. 医学影像恢复、分割与诊断  

| 编号 | 论文标题 | 核心贡献 | 关键实验 |
|------|----------|----------|----------|
| **[4] UCMNet** | **Uncertainty‑aware Context‑Memory Network** 对 **Under‑Display Camera (UDC)** 图像进行自适应恢复；利用 **不确定性图** 引导 **Memory Bank** 检索局部上下文，参数比前代少 30%。 | 在 UDC 基准上 SOTA 性能。 |
| **[9] VAE‑MMD** | 结合 **VAE + MMD** 进行跨机构 **脑转移瘤 (BM)** 分割，显著降低域分类器准确率（0.91 → 0.50），提升 **F1 +11.1 %、sDice +7.9 %、HD95 –65.5 %**。 | 四大公开数据集（Stanford、UCSF、UCLM、PKG）。 |
| **[14] 7T‑MS Lesion Segmentation** | 训练 **3D UNETR / SegFormer** 在 **7 T MRI** FLAIR 上，针对小病灶保持高分辨率；Voxel‑Dice=0.61、Lesion‑Dice=0.20，显著超过传统 LST‑LPA（0.39 / 0.02）。 | 公开 7 T MS 数据集，代码已开源。 |
| **[16] CheXOne** | 基于 **14.7 M** 多任务指令/推理样本的 **Chest X‑ray** 生成模型，输出 **诊断 + 解释性推理链**；零样本 VQA、报告生成均领跑医学 & 通用基线。 | 医学评估显示 **55 %** 案例报告优于住院医师；对抗人类评审的高真实性。 |
| **[21] MAESIL** | 3D **Masked Autoencoder** 使用 **superpatch**（3D 块）和 **双层遮挡策略** 捕获体积内部一致性；在三大 CT 数据集上 PSNR/SSIM 超过 AE、VAE、VQ‑VAE。 | 预训练后在下游任务（分割、检测）表现提升 > 5 %（未列出具体数值但显著）。 |
| **[29] Neuropsychiatric Deviations from Norm** | 利用 **3D CNN** 学习 **MRI ↔ NPI‑Q** 映射，计算 **DNPI** 预测早期 AD 转化（OR=2.5），AUC≈0.74 与 CSF AB42 相当。 | 超过 4 k 受试者，提供非侵入式早筛工具。 |
| **[43] TP‑Seg** | **Task‑Prototype** 框架，结合 **Task‑conditioned Adapter** 与 **Prototype‑guided Decoder**，实现 **8 项不同模态的统一病灶分割**，显著优于专用模型。 | 多中心、多模态评测。 |
| **[53] Multicentric thrombus segmentation** | **Attention‑based recurrent网络** + **渐进模态 dropout**，在多中心、缺失模态环境下仍保持 > 90 % 检出率（单中心）与可接受的 Dice（0.35）在多中心。 | 真实卒中 CT 数据。 |
| **[85] IPnP** | **Iterative Prompting + Pseudo‑labeling** 框架，交叉 **专科网络（specialist）** 与 **通用基础模型（generalist）**，在 **AMOS 部分标注** 场景下接近全标注上限。 | 3D 脑部、胸部数据集均验证。 |

**共性趋势**：  
- **不确定性‑感知**（UCMNet）和 **上下文记忆** 成为 **非均
