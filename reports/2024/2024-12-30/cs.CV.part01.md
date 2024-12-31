# 2024-12-30 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑12‑30 cs.CV 研究动态报告  
（共 66 篇论文，涵盖视觉‑语言、扩散生成、检测与分割、视频理解、隐私‑安全、硬件加速等多个前沿方向）

---

## 一、热点方向概览  

| 序号 | 主题 | 代表性子方向 | 关键技术/模型 |
|------|------|--------------|---------------|
| 1 | **视觉‑语言大模型（LVLM / VLM）** | 多模态检索、表格识别、道德评估、跨域遥感、对话可视化、机器人导航 | CLIP、ChatGPT‑4o、LLaVA、RAG‑LLM、Prompt‑Tuning、Adapter |
| 2 | **扩散模型在生成与推理中的新突破** | 医学图像反事实、4D/3D Gaussian Splatting、透明动画贴纸、低光增强、结构设计、实时视频扩散 | Diffusion、Latent Diffusion Model (LDM)、DDIM、E2ED²、VMix、VarFormer |
| 3 | **开放世界 / 开放集合目标检测** | Uni‑OWD、OSOD、遥感多模态检测、LiDAR‑Camera 融合 | YOLO‑UniOW、Adaptive Decision Learning、Wild‑Card Learning、SM3Det、TiGDistill‑BEV |
| 4 | **细粒度人与行为分析** | 文本驱动人物检索、姿态恢复、康复辅助、脚本可视化、步行辅助、面部伪造检测 | VFE‑TPS、MediaPipe、Dialogue‑Director、WalkVLM、Insertable Adaptation Module |
| 5 | **视频/动作理解与压缩** | 时刻检索、点级监督、数据浓缩、层次交互、音视频解析、知识图谱提取 | MomentMix、A‑P​L、Video‑DC、Hierarchical Banzhaf Interaction、LINK |
| 6 | **模型鲁棒性、版权与安全** | AI‑生成图像检测、模型指纹、防伪、对抗转移、性别偏见 | HFI、SAC‑JC、VEGA、Gender‑Bias‑Sora、Deepfake Challenge |
| 7 | **高效推理与硬件加速** | 量化、Token‑Reduction、FPGA 加速、MoD 路由、最小像素相机 | PQD、FrameFusion、A‑MoD、Vitis‑AI FPGA、Minimalist Vision |
| 8 | **新基准/数据集** | 道德评估、立体感知、光谱感知、手写记忆、对话可视化、SNEI、COCO‑PFS | MM‑MoralBench、SCOPE、VS‑TDX、ICMD、Social‑LLaVA 数据集 |

> **趋势洞察**  
- **视觉‑语言模型正从“零样本分类”向** **细粒度推理、道德评估、跨模态检索** **扩展**；  
- **扩散模型正在从单一文本‑图像迁移到** **3D/4D、视频、跨模态、结构化** **任务**，并通过 **端到端训练、少步采样** 大幅提升效率；  
- **开放世界检测成为统一视野，** **“未知”类别的检测与增量词表学习同步进行**；  
- **从大模型向** **资源受限设备、实时系统** **迁移**（FPGA、轻量化 Token 归约、最小像素相机）更受关注；  
- **安全与伦理问题从检测手段蔓延到** **模型选择、道德偏差、性别偏见** **全链路**，相应的 **benchmark 与评估框架** 快速涌现。

---

## 二、代表性工作细分  

### 1. 视觉‑语言大模型（LVLM / VLM）  
#### 1.1 多模态检索与跨域适配  

- **VFE‑TPS (Paper 3)**：通过 **CLIP** 预训练的多模态骨干结合 **Text Guided Masked Image Modeling** 与 **Identity Supervised Global Visual Feature Calibration**，显著提升文本驱动人物检索的 Rank‑1（+1%~9%）。核心在于 **自监督局部细节学习** 与 **身份感知全局特征校准**，突破了传统全局‑局部对齐的瓶颈。  
- **UniRS (Paper 16)**：首个统一处理 **单图、双时序图对、视频** 的遥感 VLM，利用 **统一视觉表示+Change Extraction Module** 以及 **Prompt Augmentation**，在 **VQA、变化描述、视频场景分类** 均达 SOTA。该工作展示了 VLM 在 **多时间尺度遥感** 场景的通用性。  
- **MM‑MoralBench (Paper 12)**：基于 **Moral Foundations Theory** 构建的 **多模态道德评估基准**。通过 **视觉‑语言情境** 与 **角色对话** 融合的方式，评估 20+ LVLM 的道德判断。实验表明 **模型规模或结构的提升对道德对齐的收益递减**，提示需专门的道德对齐策略。  

#### 1.2 任务驱动的 LVLM 框架  

- **Dialogue Director (Paper 14)**：提出 **Dialogue Visualization** 任务，将对话脚本转化为 **多视角故事板**。系统由 **Script Director、Cinematographer、Storyboard Maker** 组成，利用 **Chain‑of‑Thought 推理**、**检索增强生成** 与 **多视角合成**，在脚本理解、物理上下文和电影原则三个维度上均超越既有方法。  
- **Social‑LLaVA (Paper 66)**：构建 **SNEI** 数据集（40 K VQA，2 K 人机交互），通过 **Explainable Interaction** 进行 **人类式推理**，在 **机器人社交导航** 中实现 **语言驱动的行为规划**，并在 15 项人类评分上领先 GPT‑4V、Gemini。  

#### 1.3 模型选择与兼容性  

- **VEGA (Paper 9)**：针对 **无标签下的 VLM 选型**，构造 **视觉‑文本两层图** 并通过 **节点‑边相似度** 计算整体对齐度，实现 **下游任务性能的无监督预测**。  
- **ContCoOp (Paper 34)**：提出 **Class‑conditioned Context Optimization**，在 **CLIP** 上加入 **可适应的类嵌入 + attention**，确保 **Fine‑tuning 参数在基础模型升级后仍保持兼容**，在 15 项数据集上取得最高兼容分数。

### 2. 扩散模型创新  

| 论文 | 关键创新 | 任务/场景 | 主要实验 |
|------|----------|----------|----------|
| **Latent Drift (Paper 4)** | 在 **扩散模型潜空间** 引入 **Latent Drift** 以对抗医学域分布偏移，可用于 **性别、年龄、疾病** 的反事实合成 | 脑 MRI、胸片 | 与多种微调方式结合，显著提升 counterfactual 质量 |
| **4D Gaussian Splatting (Paper 13)** | 使用 **原生 4D Gaussian** 表示时空体积，端到端 **光度监督** + **紧凑变体**，实现 **实时渲染**（交互帧率） | 动态场景、室内/驾驶 | 超越 NeRF 系列，在新视角渲染、4D 生成上均保持最高 PSNR |
| **KeyGS (Paper 20)** | 先粗略 **SfM** 获取相机姿态，再在 **3DGS** 中进行 **密集+细粒度金字塔式** 细化，**训练时间从小时降到分钟** | 稀疏单目序列 | 在 **NeRF‑Synthetic** 等数据集上保持更准姿态与更快收敛 |
| **VMix (Paper 22)** | **Cross‑Attention Value Mixing**：将 **美学嵌入** 与 **内容描述** 分离，用 **零初始化线性层** 融入 **Cross‑Attention**，提升 **美观属性**（光照、配色） | 文本‑图像生成 | 在 **Aesthetic‑Score** 与主观评测上均超越 LoRA/ControlNet |
| **E2ED² (Paper 46)** | **端到端可微分扩散**，直接从 **噪声→数据** 学习并可加入 **感知/对抗损失**，在 **<4 步采样** 下仍达 FID‑COCO‑30K SOTA | 通用图像生成 | FID 与 CLIP‑Score 均显著提升，训练/推理成本降低 100× |
| **LTX‑Video (Paper 56)** | **视频‑VAE+Transformer** 同时完成 **压缩+去噪**，压缩比 1:192，直接在 **像素空间** 完成 **最后去噪**，实现 **5 s·24 fps 768×512** 视频 **2 s** 生成（H100） | 文本‑视频、图像‑视频 | 与 **Video‑LDM、Make‑A‑Video** 对比，速度提升 3‑5×，画质保持 |
| **Prometheus (Paper 51)** | **3D‑aware LDM**：在 **latent diffusion** 中加入 **RGB‑D latent space**，实现 **Feed‑Forward 多视角 3D Gaussian** 生成，支持 **文本‑到‑3D 场景** 且 **秒级** | 对象/场景 3D 生成 | 与 DreamFusion、Magic3D 对比，在 **几何误差、渲染质量** 上领先 |
| **TIGDistill‑BEV (Paper 38)** | 用 **Inner‑Depth + Inner‑Feature BEV** 两阶段蒸馏，把 **LiDAR** 的深度/BEV 信息转移到 **相机‑BEV** 检测器，提升 **NuScenes NDS** 至 62.8% | 多视角 3D 检测 | 与 **BEV‑Fusion、LiDAR‑KD** 相比显著提高 |
| **PQD (Paper 58)** | **后训练量化** 并加入 **时间感知校准**，可在 **8‑bit/4‑bit** 下保持 ImageNet/FID 近似，首次针对 **512×512 文本引导** 进行实验 | 扩散生成加速 | 与 **Quant‑Diffusion** 对比，FID 下降 < 0.5，推理加速 2‑3× |

### 3. 开放世界 / 开放集合检测  

- **YOLO‑UniOW (Paper 2)**：在 **CLIP latent space** 中进行 **Adaptive Decision Learning** 替代传统跨模态融合，**Wildcard Learning** 将 OOD 对象标记为 **“unknown”** 并支持 **词表增量**（无需增量学习），在 **LVIS/AP 34.6**、**APr 30.0**、**69.6 FPS** 上设置新标杆。  
- **Open‑Set Object Detection (Paper 10)**：基于 **语义聚类** 与 **类去相关模块**，配合 **Object Focus** 预测目标性得分，提出 **HMP（harmonic‑mean precision）** 评估指标，显著提升 COCO、VOC 上的 **未知检测**。  
- **SM3Det (Paper 7)**：面向 **多模态遥感（光学、SAR、LiDAR）** 与 **横向/倾斜目标** 的 **M2Det** 任务，引入 **稀疏 MoE Backbone** + **Consistency‑Sync 学习率**，实现单模型跨多个数据集的 **统一检测**，在 **每个专用模型上均有 2‑5%** 提升。  
- **LiDAR‑Camera Fusion for Video Panoptic Segmentation (Paper 33)**：提出 **轻量特征融合模块** + **两项小改动**，实现 **不使用视频训练** 的 **VPS**，在 **Cityscapes‑VPS**、**NuScenes‑VPS** 上提升 **5** 个指标点。  

### 4. 人体/健康相关细粒度任务  

| 论文 | 核心贡献 | 实验场景 |
|------|----------|----------|
| **VFE‑TPS (3)** | CLIP 预训练 + **Mask‑ITM** + **Identity Calibration**，提升人物检索 | CUHK‑PETS、PRW、RoboFlow |
| **Knee Rehab (15)** | 使用 **MediaPipe Pose** 将 **移动端视频** 转换为 **隐私保护的膝关节角度时间序列**，兼容 **前/侧视**，识别率 91.7‑100% | 实际康复数据集 |
| **WalkVLM (37)** | 12 K **视频‑标注** 数据集 + **Chain‑of‑Thought 分层规划** + **Temporal‑aware Adaptive Prediction**，在实时流式视频中生成 **简洁提醒**，显著优于其它 VLM | 盲人行走辅助实验 |
| **Linguistic‑based Person Retrieval (3)** 与 **Identity‑aware CLIP (44)**：后者在 **COCO‑PFS**（使用 DeepFake 换脸）上展示 **长尾身份检索** 能力，表明 **视觉‑语言模型亦可用于细粒度身份检索**。 

### 5. 视频/动作理解与数据压缩  

- **MomentMix + Length‑Aware DETR (26)**：针对 **短时段** 检索数据稀缺，通过 **ForegroundMix / BackgroundMix** 合成短时段样本，并在 **DETR** 中加入 **Length‑Aware Decoder**，在 **QVHighlights** 等数据集上 R1 提升 **9.62%**、mAP 提升 **16.9%**。  
- **A‑P​L (54)**：**Action‑agnostic Point‑Level** 监督，仅让标注员为随机抽取帧打标签，显著降低标注成本，且在 **THUMOS‘14、ActivityNet** 上的检测性能接近全监督
