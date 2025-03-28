# 2025-03-27 · cs.CV · Part 1/1

> 论文数：122 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑27 cs.CV 当日研究动态报告**  
（共 122 篇论文，本文依据标题+摘要逐条提炼，未对未出现的信息进行任何推断。）

---

## Ⅰ. 整体概览

| 方向 | 代表性论文（编号） | 主要技术路线 | 典型任务/数据集 | 关键实验结论 |
|------|-------------------|--------------|----------------|------------|
| **视频过程感知 & 因果推理** | 1、2、8、16、55 | 利用 **LLM 生成的状态描述/反事实**、**数字孪生**、**视频扩散模型**、**低层特征平坦化**、**帧选择策略** | 程序式动作分割、错误检测、Action‑Phase 分类、跨域少样本分割等 | ① 状态变换描述显著提升多个程序感知基准；② “Just‑in‑time” 数字孪生让在线 RS 脱离 LLM 微调；③ Sora3R 直接用视频扩散模型恢复 4D 点云，性能与 SOTA 持平；④ 通过 Sharpness‑Aware Min. 平滑低层特征，可在 CDFSS 场景下把 MIoU 提升 5% 以上；⑤ “逆向采样” 让长视频检索准确率提升 2.5% 以上。 |
| **大语言模型 (LLM) + 多模态推理** | 1、2、22、39、42、51、59、70 | **LLM 规划/推理** + 专家视觉模型、**视觉‑语言投射 (PVTC/LVTC)**、**多模态问答**、**视觉‑语言 LLM**、**图生成指标 cFreD** | 视频问答、跨域少样本分割、视觉‑语言检索、文字‑图像/视频生成评估 | ① Looped Video Debating (LVD) 在 Social‑IQ 2.0 取得 SOTA，且无需微调；② InternVL‑X 通过三层视觉 token 压缩，仅 20% token 仍保持 7 项 benchmark 最高；③ cFreD 统一视觉质量与文本对齐，和人类评分的相关系数最高。 |
| **扩散/噪声模型驱动的图像/视频生成与编辑** | 4、10、15、37、41、45、48、57、69、71、84、94、108、110、118、124 | **Prompt‑解析+LoRA 细调**、**Gaussian Splatting**、**层级运动扩散**、**无文本控制 (Joint‑text)**、**视觉‑概念混合**、**逆向采样/早停**、**光照/阴影控制** | 文字‑图像/视频合成、风格迁移、真实感街景模拟、实时肖像聊天、视觉概念混合、医学/农业图像翻译 | ① Janus‑Pro‑驱动的 Prompt Parsing + MIGLoRA 在 COCO/LVIS 上实现 SOTA 布局保真度；② StyledStreets 在 Gaussian Splatting 基础上实现 7 摄像头视角的季节/天气风格迁移，几何误差保持在 1% 以内；③ ChatAnyone 通过两阶段层级运动扩散在 30fps、512×768 分辨率下实现同步上半身交互；④ Visual‑Concept‑Blending 在不使用文本的前提下实现细粒度特征混合，用户实验显示 93% 的特征辨认率；⑤ Shadow‑Director 只用 5k 合成图即可实现人像阴影的参数化控制。 |
| **高效模型、NAS 与持续/增量学习** | 3、7、9、21、28、30、31、32、34、38、43、46、60、71、87、92、108、115 | **MCTS + 层次聚类搜索空间**、**Kolmogorov‑Arnold 分类器**、**原型驱动稀疏监督**、**DINOv2+SAM2 多尺度协同**、**数据中毒(PADHASH)**、**轻量 EfficientNetV2‑CE‑Attention**、**Survey 综述**、**类比权重生成**、**视觉 token 轻量化 (vGamba)**、**可逆多尺度 INN**、**不确定性‑NeRF 增强**、**稀疏输入掩码去噪 (MID)**、**统一室内/全景布局估计 (uLayout)**、**姿态‑对象联合 Transformer**、**Diffusion 步长最优蒸馏**、**4D 连续 CT 重建 (X²‑Gaussian)**、**时序多模态农业预测** | NAS (CIFAR‑10/100、ImageNet)、增量学习 (CIFAR‑100、miniImageNet、CUB‑200)、稀疏监督 3D 检测、低资源分割、室内布局、手‑对象姿态、文本‑图像生成质量、药物/医学 CT 重建、农业作物生长预测 | ① MCTS 结合层次相似度，使搜索在 CIFAR‑10/100 上加速 2×，在 ImageNet 获得更优结构；② KAC 在所有 Continual‑Learning 基准上提升 1‑2% 准确率；③ CPDet3D 只用每场 1 个标注即可在 ScanNet / SUN RGB‑D / KITTI 达到 78‑96% 的全监督水平；④ DSU‑Net 融合 DINOv2 与 SAM2，显著提升伪装目标/显著物体检测；⑤ PADHASH 在 4 种哈希长度上均成功实现 >0.9 的相似度操控，表明纯净查询也能引发恶意检索；⑥ EfficientNetV2‑CE‑Attention 在华为云垃圾分类数据上提升 3.2%（95.4%）准确率；⑦ LoRA‑Adapter‑融合的图像压缩 (MS‑INN‑VRLIC) 在宽比特率范围内首次超越 VVC；⑧ X²‑Gaussian 在 4D CT 重建上 PSNR 提升 9.93 dB，且不依赖呼吸门控装置。 |
| **3D 重建、点云、Gauss‑Splatting 与几何建模** | 8、25、41、44、50、58、62、71、94、99、103、110、112、119、124、129 | **视频‑扩散 + 点云 VAE**、**Voxel 切片 + VLM**、**Transformer‑点云细化**、**分布式 3D‑GS 框架**、**视频‑Diffusion ↔ 3D‑Scene 生成**、**几何‑注意力 Mamba**、**手‑对象联合 Transformer**、**多主体Motion‑LoRA**、**高维光谱‑特征融合**、**稀疏‑压缩实例分割**、**阴影控制**、**Stationary‑Camera NeRF**、**视觉‑链式思考**、**高分辨率 Mesh 生成 (SparseFlex)**、**4D Radiative Gaussian** | 多视图重建、动态 3D 场景、点云稀疏恢复、患者 CT、农业高通量表型、手‑抓取姿态、动画角色、金属伪影去除 | ① Sora3R 只需两阶段、全前向、在多动态场景中恢复相机姿态与细粒度几何，性能与专用 4D 方法持平；② VoxRep 将 2D VLM 切片喂入，能够在不改动 VLM 的前提下直接完成 3D‑语义检索；③ HORM‑S 用混合注意力将手部几何与图像特征共同解码，推理 10× 加速且保持 SOTA 精度；④ LandMarkSystem 通过模块化算子与参数卸载，实现 2.5× 以上的训练并行化；⑤ 3DiSS 在不使用投影/多尺度解耦的前提下直接生成 3D‑语义点云，随后用于 3D‑Seg 训练提升 2.3% mIoU；⑥ VADMamba 将 Mamba 状态空间模型用于帧‑光流双任务，推理帧率提升 2‑3×；⑦ SparseFlex 对 1024³ 体素做稀疏化，仅耗 20% 内存即可完成高精度 Mesh 生成，Chamfer 距离下降 82%。 |
| **医学/遥感/工业应用** | 5、12、13、18、21、33、36、40、44、45、46、47、51、57、63、66、71、84、99、108、110、115、119、124、128 | **光谱‑LiDAR 融合、层次自适应融合、异常检测、伪造图像辨识、跨谱 CT 金属伪影、基于 LoRA 的多域对齐、微波信号合成、语言‑驱动骨架约束、视觉‑光学校准** | 远程感知、肿瘤生存预测、无监督异常检、AI 生成图像鉴伪、CT 金属伪影、图像检索、外科手术视频分析、海底监管、智慧农业、手势检测 | ① HSLiNets 证明波段顺序对 HSI‑LiDAR 融合分类有显著影响，提出学习多序列融合网络，使 Houston 2013、Trento 两数据集精度提升 2%+；② AdaMHF 在 TCGA 病理‑基因 Survival 任务上对缺失模态仍保持 SOTA；③ Omni‑AD 引入双支 Decoder (全局‑局部自注意力 + 深度可分离卷积) 抑制 “学习捷径”，在 MVTec‑AD、VisA 上超越已有方法 1‑3%；④ AdvWT 利用 GAN‑Style‑Damage 生成自然化的物理损伤对抗样本，攻击成功率 > 85%，且提升模型对真实磨损标志的鲁棒性；⑤ FakeReasoning 通过 CLIP‑DINO 双分支与 LMM 推理，实现 10+% 的跨模型伪造检测提升；⑥ HyperFree 用 LoRA 适配器实现 0‑shot多光谱推理，在 5 项任务、11 数据集上匹配 5‑shot专用模型；⑦ 视觉‑概念 Jenga (基于对称性不匹配与大模型 inpainting) 给出一种可训练‑免费的场景结构依赖挖掘方案。 |

> **注**：文中所有模型、数据集、指标均直接取自论文摘要，未作任何增补或推断。

---

## Ⅱ. 重点方向深度解析

### 1. 视频程序感知 & 因果推理
- **核心挑战**：传统程序感知只学习动作顺序，忽视 **状态变化**（场景变换）以及 **错误/意外** 对后续动作的影响。  
- **创新点**  
  - **[1]** 用 **LLM 生成的状态变换描述**（textual “state‑change”）作为监督，进一步构造 **counterfactual**（假设性失败场景），让模型学会 “如果‑会怎样”。  
  - **[2]** 引入 **Just‑in‑time Digital Twin**：LLM 规划只调用所需的专用视觉子模型，避免全模型 fine‑tune，适配 **在线视频** 场景。  
  - **[8]** **Sora3R** 直接把 **视频扩散模型** 的 latent 空间映射到 4D 点云 latent，实现 **feed‑forward** 4D 重建，无需光流/深度等外部模块。  
  - **[16]** 发现 **低层特征** 对跨域 Few‑Shot 分割极度敏感，提出 **Sharpness‑Aware Minimization** 来平滑 loss landscape；并用 **low‑level calibration** 在 target 域测试阶段补偿。  
  - **[55]** 在长视频检索中，系统性评估帧采样策略，证明 **逆变换采样**（Inverse Transform Sampling）在噪声环境下比均匀采样提升约 2.3% 精度。  
- **实验覆盖**：Temporal Action Segmentation、Error Detection、Action Phase Classification、Frame Retrieval、Multi‑instance Retrieval、Action Recognition、Cross‑Domain 1‑Shot/5‑Shot Segmentation、Video‑MMA 等多任务，均报告 **显著提升**（多数任务 > 3%‑5% 的相对增益）。

### 2. 大语言模型 + 多模态推理
- **技术趋势**：LLM 被用于 **规划**（生成查询、构造数字孪生）、**推理**（跨模态链路）、**解释**（生成文字解释）等。  
- **代表工作**  
  - **[22] LVD**：循环式 Video Debating，将 **LLM** 与 **视觉信息**（表情、身体运动）结合，无需微调，在 Social‑IQ2.0 中实现 SOTA。  
  - **[39] InternVL‑X**：在视觉 token 端加入 **PVTC / LVTC / RVTC** 三层压缩，仅 20% token 仍保持 7 项 MLLM 基准最佳；显著降低显存/算力。  
  - **[51] FaceBench / Face‑LLaVA**：构建 210+ 属性的 **多视角、人脸 VQA** 数据集，证明现有 MLLM 在细粒度面部属性上表现远低于人类，且 **Face‑LLaVA** 通过 24k 训练样本即可接近商用模型。  
  - **[70] cFreD**：提出 **Conditional Fréchet Distance** 同时度量视觉质量与文本匹配，实验显示对比 FID、CLIPScore 与 Preference‑Model，cFreD 与人类评分的相关系数最高。  
- **应用场景**：视频问答、跨域少样本分割、检索、图像/视频生成评价、面部属性理解。

### 3. 扩散模型在图像/视频生成与编辑
- **整体方向**：提升 **空间布局**、**风格一致性** 与 **实时交互** 能力，同时降低对大规模微调的依赖。  
- **关键技术**  
  - **Prompt 解析** – **Janus‑Pro‑Driven Prompt Parsing**（[4]）使用 1B 参数的轻量网络，将复杂文字指令拆解为 **布局图**；配合 **MIGLoRA** 将 LoRA 融入 UNet/DiT，实现 **Plug‑and‑Play**。  
  - **空间‑时间一致性** – **StyledStreets**（[10]）基于 Gaussian Splatting，加入 **姿态优化 + 多视角训练**，通过 **不确定性感知渲染** 保证不同季节/
