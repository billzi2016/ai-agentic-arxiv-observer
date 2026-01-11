# 2026-01-10 · cs.CV · Part 1/1

> 论文数：25 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑10 **cs.CV** 当日研究动态报告  

> 本报告基于当天公开的 25 篇论文标题与摘要，严格遵循原文信息，不做任何捏造。所有模型、数据集、方法名均保留英文原词。报告按照技术热点进行归类，并在每一类下先概括共性，再逐篇展开核心贡献、方法特性、实验设置以及值得关注的创新点，力求让非专业读者亦能把握技术要旨。

---

## Ⅰ. 热点方向概览  

| 序号 | 方向 | 代表性论文（数量） | 关键技术趋势 |
|------|------|-------------------|--------------|
| 1 | **视频编辑 / 生成 (对象去除、边缘扩展、超低光/去模糊增强)** | Object‑WIPER、GlobalPaint、Attention U‑Net GAN、GLOWDeblur、SRFlow、QCaption | ① **训练‑free / Diffusion‑based** 方案借助大型预训练扩散模型实现高质量、时序一致的编辑；② **轻量‑GAN 与混合注意力** 让生成式纹理恢复兼顾实时性；③ **多任务统一框架**（如 QCaption 融合关键帧提取 + LMM + LLM）提升视频理解与文字生成的协同效果。 |
| 2 | **视觉‑语言模型 (VLM) 的安全、鲁棒与时序理解** | Tone Matters、On the Adversarial Robustness of 3D Large Vision‑Language Models、ArrowGEV、LLMTrack、BabyVision | ① **Prompt‑style 诱导**（Tone Matters）会显著影响 Hallucination，但并非线性递增；② **3D VLM** 在视觉‑语言对齐上易受 **Vision Attack** 与 **Caption Attack** 的扰动；③ **时间方向性 (ArrowGEV)** 和 **宏观‑理解‑优先 (LLMTrack)** 通过强化时序约束或跨模态融合显著提升事件定位与语义推理的稳健性。 |
| 3 | **多模态模型在专业科学/社会领域的落地** | VVTRec（射电干涉）、How to Build Robust, Scalable Models for GSV‑Based Indicators、Quantification and Classification of Carbon Nanotubes、Boosting Overlapping Organoid Instance Segmentation | ① **跨模态特征融合**（可视‑文本、可视‑信号）为天文成像、街景健康指标、纳米材料表征提供 **训练‑free** 或 **少标注** 方案；② **半监督 + 合成数据**（Organoid）显著降低标注需求，实现近全监督水平。 |
| 4 | **点云与三维场景理解 / SLAM** | WHU‑PCPR、3D CoCa v2、PointSLAM++、SparseOccVLA、Learning Domain‑agnostic Latent Embeddings of 3D Faces | ① **跨平台、跨传感器点云数据集**（WHU‑PCPR）推动跨 LiDAR 场景的鲁棒定位；② **对比学习 + 测试时搜索**（3D CoCa v2）提升 OOD 场景的 3D caption 能力；③ **稀疏占用‑语言桥接**（SparseOccVLA）实现统一场景理解、占用预测与轨迹规划；④ **神经高斯点云 SLAM**（PointSLAM++）通过层次化高斯体保持结构一致性，提升大规模 AR/机器人建图。 |
| 5 | **行为/姿态感知在教育、交互领域的应用** | Context‑Matters: Peer‑Aware Student Behavioral Engagement Measurement、V‑HPOT（手势姿态） | ① **少样本 VLM + LLM 序列分类** 实现基于同伴行为的学生参与度自动评估；② **相机‑无关深度归一化 + 测试时自监督优化** 让 egocentric 手势估计在跨域场景中保持高精度。 |
| 6 | **风格迁移、图像合成的“零样本”技巧** | Sissi、SISI（未列出） | 通过 **in‑context learning** 与 **动态语义‑风格注意力权重**，在不进行任何微调的前提下实现高保真、语义‑风格平衡的图像合成。 |

---

## Ⅱ. 代表性工作详细解读  

### 1️⃣ 视频编辑与生成  

#### 1.1 Object‑WIPER  
- **任务**：**训练‑free** 去除视频中动态对象及其伴随视觉特效，并用时空一致的内容填补。  
- **核心思路**：利用预训练的 **text‑to‑video diffusion transformer (DiT)**。  
  1. 通过 **视觉‑文本跨注意力** 与 **视觉自注意力** 定位与用户提供掩码对应的视觉 token；  
  2. 生成 **中间效果掩码** 与用户掩码融合得到最终前景 token 掩码。  
  3. **逆向扩散** 将视频映射到结构化噪声；在此噪声空间中，用高斯噪声替换前景 token，同时保留背景 token（从逆向过程保存）。  
  4. 去噪阶段拷贝背景 token 以保证场景忠实度。  
- **新指标**：提出 **object removal metric**，三大维度——前景 token 时序一致性、前景‑背景局部一致性、前景变化度。  
- **实验**：在 **DAVIS** 与新构建的 **WIPER‑Bench**（实景伴随效应）上，显著超越训练型和其他训练‑free 基线，且无需任何微调。  

#### 1.2 GlobalPaint  
- **任务**：**视频外延（outpainting）**——在视频边缘生成自然且时空连贯的内容。  
- **技术路线**：  
  - **层次化管线**：先对关键帧进行大范围外延，后用 **插值模型** 对中间帧进行细化，降低累计误差。  
  - **模型层面**：在 **预训练图像修补 backbone** 上加入  
    1. **Enhanced Spatial‑Temporal (EST) 模块**：3D 窗口注意力强化跨帧交互；  
    2. **全局特征引导**：利用 **OpenCLIP** 提取所有帧观测区域的全局 token，提供跨帧一致的语义指引。  
- **成果**：在公开基准上显著提升 **PSNR / SSIM** 与运动自然性，尤其在摄像机/目标运动导致的边缘内容长期可见时表现突出。  

#### 1.3 Attention U‑Net GAN (低光图像增强)  
- **痛点**：扩散模型虽能恢复细节，但推理耗时 2‑4 s；传统 CNN 过平滑。  
- **创新**：在轻量 **U‑Net** 框架中嵌入 **Attention Gates**，并在 **conditional GAN** 框架下训练，单次前向即可实现 **纹理恢复**。  
- **结果**：在 SID 数据集上 LPIPS = **0.112**（高效模型最佳），推理仅 **0.06 s**，相当于扩散模型的 **1/40** 速度，保持了细节与真实感的平衡。  

#### 1.4 GLOWDeblur (通用去模糊)  
- **挑战**：现有去模糊模型在真实场景中泛化差；主要原因是 **模糊模式覆盖不足** 与 **像素‑层损失** 忽视结构语义。  
- **解决方案**：  
  1. **Blur Pattern Pretraining (BPP)**：在大规模模拟数据上学习多样化模糊先验；随后 **joint fine‑tuning** 于真实数据。  
  2. **Motion & Semantic Guidance (MoSeG)**：在 **GLOW**（轻量 diffusion）的主干中注入运动信息与语义提示，提升对严重模糊的恢复能力。  
- **模型**：**GLOWDeblur** 采用 **卷积‑预重建 + 域对齐 + 轻量 diffusion** 三段式结构。  
- **实验**：在六个公开 benchmark 与两套真实数据上，实现 **+1.5 CIDEr**（对比 GLOW）以及 **EPE** 降低 **42%**，并保持轻量实时性。  

#### 1.5 SRFlow (高分辨率面部光流)  
- **数据**：首次发布 **SRFlow** 数据集，采用 **Splatting Rasterization** 渲染得到高分辨率面部光流。  
- **模型**：**SRFlowNet** 引入 **基于 mask 与梯度的正则化损失**（差分或 Sobel），抑制纹理稀疏区的噪声与大尺度错误。  
- **性能**：在同类模型上 **EPE** 从 **0.5081 → 0.2953**（下降 42%），并在微表情识别任务上 **F1** 提升 **48%**。  

#### 1.6 QCaption (视频 Caption & QA 融合)  
- **框架**：  
  1. **关键帧提取** → 抽取视觉信息；  
  2. **Large Multimodal Model (LMM)** 进行图像‑文本分析；  
  3. **Large Language Model (LLM)** 对文字进行深层推理。  
- **优势**：全链路 **自闭环**（无需外部服务），适合 on‑premise 部署。  
- **提升**：在视频 Caption 任务上 **+44.2%**，在 Video QA 上 **+48.9%**。  

---

### 2️⃣ 视觉‑语言模型的安全、鲁棒与时序理解  

#### 2️⃣1 Tone Matters  
- **研究问题**：不同 **Prompt Tone**（中性 → 毒性 → 强硬格式）对 VLM 幻觉（hallucination）的影响。  
- **数据**：新构建的 **Ghost‑100**（合成场景，关键视觉元素被手动删除）。  
- **实验**：在 **MiniCPM‑V 2.6‑8B / Qwen2‑VL‑7B / Qwen3‑VL‑8B** 上评测，发现幻觉率随 Prompt 强度**非单调**上升；在高强度下部分模型出现幻觉下降，说明 **安全对齐** 对语义敌意检测更敏感，而对 **结构性强迫** 的抵抗力仍不足。  

#### 2️⃣2 On the Adversarial Robustness of 3D Large Vision‑Language Models  
- **对象**：最新的 3D VLM（如 **PointLLM**, **GPT4Point**）。  
- **攻击**：  
  - **Vision Attack**：扰动 3D 编码器输出的视觉 token；  
  - **Caption Attack**：直接扰动语言输出 token 序列。  
- **发现**：在 **untargeted** 攻击下 3D VLM 显露显著脆弱性；在 **targeted** 攻击（强制产生有害输出）时表现出比 2D VLM 更高的鲁棒性。提示在安全部署前必须加强视觉‑语言对齐的对抗训练。  

#### 2️⃣3 ArrowGEV  
- **核心概念**：借鉴 **时间之箭（arrow of time）**，区分 **时间敏感**（前后颠倒意义改变） 与 **时间无关** 事件。  
- **方法**：基于强化学习，给 VLM **奖励**：  
  - 对敏感事件，鼓励模型区分 **正向/逆向** 视频；  
  - 对无关事件，要求在两种方向上 **保持一致** 的 grounding。  
- **效果**：在多个视频事件定位基准上，**grounding precision** 与 **方向性识别** 均有显著提升，表明时序约束是提升 VLM 视频理解的关键方向。  

#### 2️⃣4 LLMTrack (Semantic MOT)  
- **任务**：从传统的 **几何多目标跟踪** 向 **语义多目标跟踪 (SMOT)** 迁移。  
- **创新**：  
  - **Grand‑SMOT** 基准提供 **双流叙事**（行为 + 环境）的大规模标注，填补语义轨迹数据缺口。  
  - **Macro‑Understanding‑First** 策略：先用 **Spatio‑Temporal Fusion Module** 将轨迹几何信息映射为连续语义向量，再交给 **MLLM** 进行高层推理。  
- **结果**：在几何追踪指标上保持 SOTA，且在 **复杂社交交互**（如抢夺、排队）语义推理上实现“认知跃迁”。  

#### 2️⃣5 BabyVision (核心视觉能力基准)  
- **动机**：现有 MLLM 依赖语言先验，缺乏对 **纯视觉原始能力** 的评估。  
- **Benchmark**：388 项任务，22 类，覆盖 **颜色、形状、空间关系、计数、遮挡** 等四大核心视觉维度。  
- **发现**：顶尖模型（如 **Gemini‑3‑Pro‑Preview**）分数仅 **49.7**（约 6 岁儿童水平），远低于成人 **94.1**，凸显 MLLM 在基本视觉原语上的显著不足。  
- **进一步工作**：提出 **BabyVision‑Gen** 与自动评估工具，以促进视觉原语的生成式学习。  

---

### 3️⃣ 多模态模型在专业科学/社会领域的落地  

#### 3️⃣1 VVTRec (射电干涉成像)  
- **难点**：传统射电干涉成像仅利用 **稀疏可见度（visibility）**，导致残余伪影。  
- **方法**：将稀疏可见度同时映射为 **图像特征** 与 **文本特征**，并利用 **Vision‑Language Models**（如 CLIP）进行 **训练‑free** 增强。  
- **优势**：实现 **多模态信息互补**，在保留原始天文信息的前提下提升图像结构完整性，且计算开销不显著增加。  

#### 3️⃣2 How to Build Robust, Scalable Models for GSV‑Based Indicators  
- **背景**：街景图像（Google Street View）在公共健康、城市规划等领域被广泛使用。  
- **实验**：系统比较 **Image
