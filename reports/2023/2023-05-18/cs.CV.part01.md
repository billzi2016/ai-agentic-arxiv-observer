# 2023-05-18 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2023‑05‑18 计算机视觉（cs.CV）每日研究动态报告**  
（共 66 篇论文，核心贡献、方法亮点、实验对象、应用场景已全部罗列；同一方向的工作已归类并先行概括共性，再逐篇对比）

---

## 一、热点方向概览

| 方向 | 关注点 | 代表性技术 | 应用场景 |
|------|--------|------------|----------|
| **1. 生成式扩散模型的可控、轻量化与安全** | ① 高质量文本/图像/视频生成 ② 低位宽量化与高效采样 ③ 对抗与后门安全风险 | PTQD、DiffUTE、TextDiffuser、UniControl、SlotDiffusion、LDM3D、Swap‑Attention、DragGAN | 文本‑图像编辑、文字渲染、视频生成、模型压缩、对抗/后门防御 |
| **2. 多模态（视觉‑语言/3D）大模型与跨模态对齐** | 跨模态特征对齐、开放词汇、3D 场景理解、医学影像 | 3DVLP、OpenShape、MedBLIP、VisionLLM、ONE‑PEACE、Paxion、XFormer、RoomDreamer | 3D 检索、零样本分类、医学诊断、人体姿态捕获、室内场景合成 |
| **3. 长尾分布与不平衡学习** | 类别不均导致的特征压缩、分类偏置 | GCLLoss（Logit 调整）、Feature‑Balanced Loss、Tuned Contrastive Learning（TCL） | 真实世界视觉分类、稀有类检测 |
| **4. 视觉模型的鲁棒性、对抗防御与安全评估** | 对抗扰动检测、补丁认证、后门攻击、质量评估可解释化 | Krawtchouk‑based检测、IBC‑Patch‑Certified、X‑IQE、LLMScore、Content‑based Unrestricted Attack、Personalization‑Backdoor | 自动驾驶、安防、生物识别、生成模型质量评估 |
| **5. 3D/点云和几何重建** | 稀疏视角、点云配准、姿态估计、稠密 3D 表征 | ConsistentNeRF、MAC‑3D‑Registration、MonoTDP、MVPSNet、Progressive 3D‑GAN、LDM3D、RoomDreamer | AR/VR、自动驾驶、机器人感知、建筑设计 |
| **6. 医学影像与跨域自监督** | 跨模态 UDA、有效连接、因果分析 | BIGG、SDC‑UDA、MedBLIP、CDIDN、MALM、UMDFood‑VL | 疾病早诊、手术规划、营养成分自动标注 |
| **7. 弱监督/少标注分割与检测** | 稀疏标注、结构约束、异常检测 | ISC‑TE（scribble‑supervised）、SAA+（零‑shot异常分割）、MSCCNet（伪造定位）、WSCOS（concealed object）、SDA‑UDA、URUR‑Benchmark、CoorTransformer | 遥感目标提取、工业缺陷检测、深伪造定位 |
| **8. 轻量化与硬件友好加速** | 结构稀疏、量化、GPU‑friendly、知识蒸馏 | GPUSQ‑ViT、Boost Vision Transformer、SKD、Student‑friendly KD、GPUSQ‑ViT、FG‑LD、GPUSQ‑ViT variants | 移动端/边缘推理、实时检测 |

---

## 二、细分方向深度解析

### 1. 生成式扩散模型：可控、轻量化与安全

#### 共性挑战  
- **采样效率**：扩散模型需上百步迭代，难以满足低延迟需求。  
- **文本/文字渲染**：生成图像中嵌入精准可读文字仍是瓶颈。  
- **安全隐患**：后门/对抗攻击通过个性化或提示注入可轻易实现。  

#### 代表性工作  

| 编号 | 论文 | 方法亮点 | 关键实验/数据 |
|------|------|----------|----------------|
| **3** | **PTQD**：Accurate Post‑Training Quantization for Diffusion Models | - 对量化噪声进行 **相关/残差分离**，校正均值偏差并校准方差调度  <br>- **混合位宽** 按步骤自适应选取  <br>- 只增 0.06 FID 即可实现 **19.9×** 位运算压缩 | LDM‑4 on ImageNet‑256：FID 仅略升；显著加速采样 |
| **22** | **DiffUTE**：Universal Text Editing Diffusion Model | - 引入 **glyph 与位置信息** 使模型能绘制多语言字符 <br>- 大规模 **自监督** 学习，利用网络爬取的网页图像 | 在野外图像上实现高保真文字替换，代码即将开源 |
| **26** | **TextDiffuser**：Diffusion Models as Text Painters | - 两阶段：① **Transformer** 生成关键词布局；② 扩散模型 **条件渲染** <br>- 首发 **MARIO‑10M** 文本图像数据集（10M 带 OCR 标注） <br>- 提供 **MARIO‑Eval** 评测基准 | 在文字渲染质量、用户调控性上显著优于 Stable Diffusion 基线 |
| **30** | **Swap Attention in Spatiotemporal Diffusions**（文本‑视频生成） | - **3D 窗口** 交叉注意力交替 Query，强化空间‑时间互相促进 <br>- 构建 **HD‑VG‑130M**（130M 文本‑视频对）公开数据集 | 在帧质量、时序一致性、文本对齐均领先现有方法 |
| **54** | **UniControl**：统一可控扩散模型 | - 用 **Task‑aware HyperNet** 调制预训练扩散模型，实现 9 种条件生成（边缘、深度、姿态等） <br>- **Zero‑shot** 跨任务迁移能力突出 | 在 9 项 C2I 任务上整体超越单任务专用模型 |
| **60** | **SlotDiffusion**：Object‑Centric Generative Modeling | - 将 **Slot‑based 表征** 与 **Latent Diffusion** 融合，实现高质量 **无监督对象分割 + 生成** <br>- 支持图像/视频统一建模 | 在六个数据集上实现最先进的无监督对象分割与图像生成 |
| **40** | **DragGAN**：交互式点拖拽编辑 | - **特征驱动运动监督** 与 **点跟踪** 双模块，实现像素级精确拖拽 <br>- 可对 **真实图像** 通过 GAN 逆向进行同样控制 | 在图像编辑、点追踪任务上显著超过先前交互式 GAN 方法 |
| **31** | **StawGAN**：结构感知红外‑彩色图像翻译 | - 引入 **结构感知模块**，提升目标形状和细节保真度 <br>- 专注夜间热红外到白天彩色的 **跨模态翻译** | 在 DroneVehicle 数据集上比同类翻译模型提升显著 |

#### 趋势解读  
- **量化‑噪声建模**（PTQD）正在成为降低扩散模型推理成本的主流路径。  
- **文字/文本渲染专用布局+扩散**（TextDiffuser、DiffUTE）为细粒度内容控制提供可行方案。  
- **跨模态统一框架**（UniControl、SlotDiffusion）把“多任务、多条件”统一在同一扩散网络，降低研发与部署成本。  
- **安全防护**：个人化后门（Personalization Backdoor）和无限制对抗攻击（Content‑based Unrestricted Attack）揭示了扩散模型在开放环境下的潜在风险，驱动后续的防御研究。

---

### 2. 多模态（视觉‑语言 / 3D）大模型与开放世界理解

#### 共性难点  
- **跨模态对齐**：视觉特征、文本语义、3D 结构之间的共同嵌入空间构建仍是瓶颈。  
- **开放词汇 & 零样本**：需要在未见概念上保持鲁棒。  
- **跨域数据稀缺**：3D/医学等场景缺少大规模标注数据。  

#### 代表性工作  

| 编号 | 论文 | 创新点 | 评价/实验 |
|------|------|--------|-----------|
| **8** | **Paxion**：Patch Action Knowledge in VidLM | - **ActionBench** 两项任务（Action Antonym、Video Reversal）曝光视频语言模型在动作理解上的缺失 <br>- **Knowledge Patcher** + **DVDM**（Discriminative Video Dynamics Modeling）显著提升动作知识 (~50%→80%) | 在多模态动作基准上大幅提升，同时保持对象任务性能 |
| **10** | **3DVLP**：Vision‑Language Pre‑training for 3D Scene Understanding | - **Object‑level IoU‑guided Detection (OID)** 产生高质量 3D 提议 <br>- **Object‑level Cross‑Contrastive (OCC)** 与 **Self‑Contrastive (OSC)** 对齐对象与描述 <br>- 在 3D‑VQA、3D‑Grounding、3D‑Caption 三任务上均为 SOTA | Demonstrated通用 3D‑VL 表征的强迁移能力 |
| **15** | **OpenShape**：Scaling Up 3D Shape Representation | - **大规模多模态数据**（Objaverse‑LVIS、ModelNet 等） + **自动噪声过滤** <br>- **硬负样本挖掘** 加速训练 <br>- 零样本分类在 1,156 类 Objaverse‑LVIS 上达 **46.8%**（10% 以上提升） | 零样本 3D 认知表现接近全监督基准 |
| **18** | **MedBLIP**：Bootstrapping VLP from 3D Medical Images | - **MedQFormer** 将 3D 医学体积映射到 2D 预训练图像编码器+LLM <br>- 在 30K+ ADNI 等 5 大 AD 数据集上实现 **零样本 AD/MCI 诊断** 新纪录 | 为医学 VLP 设立新范式 |
| **56** | **ONE‑PEACE**：Unlimited Modalities | - **Modality adapters + 共享自注意力层** 兼容视觉、音频、语言 <br>- 两种 **跨模态对齐对比** 与 **模态内部去噪对比** 任务实现统一预训练 <br>- 4B 参数模型，在 **ImageNet、ADE20K、AudioCaps、MS‑COCO** 等多任务上均为 SOTA | 展示“一体化多模态表示”可在不依赖单模态预训练的情况下跨领域领先 |
| **58** | **VisionLLM**：LLM as Open‑Ended Decoder for Vision Tasks | - 将图像视作“外语”，通过 **LLM Decoder** 直接输出多样化任务答案（检测、分割、问答） <br>- 通过 **语言指令** 控制任务粒度，实现 **60%+ mAP** 在 COCO 检测上 | 开创了 LLM‑驱动的通用视觉系统思路 |
| **57** | **Going Denser with Open‑Vocabulary Part Segmentation** | - **多粒度对齐**（图像‑对象‑部件）+ **稠密语义对应**，实现 **开放词汇部件分割** <br>- 在 PartImageNet、Pascal‑Part 上跨数据集泛化提升 3‑7 mAP | 推动细粒度开放词汇视觉理解 |

#### 趋势解读  
- **对象/部件层级对齐**（3DVLP、OpenShape、Going Denser）正在取代仅有图像‑文本对齐的粗粒度方式，提升细粒度理解和零样本能力。  
- **多模态统一架构**（ONE‑PEACE、VisionLLM）展示了只用少量适配层即可把新模态无缝接入，大幅降低跨模态模型的开发成本。  
- **特殊域适配**（MedBLIP、BIGG）表明在医学、因果分析等垂直领域，通过 **桥接模块**（MedQFormer、Generator‑Discriminator）即可迁移通用 VLP 能力。  

---

### 3. 长尾分布与不平衡学习

| 编号 | 论文 | 方法要点 | 实验结果 |
|------|------|----------|----------|
| **2** | **Adjusting Logit in Gaussian Form for Long‑Tailed Visual Recognition** | - **Gaussian‑形式特征扰动** 平衡嵌入空间 <br>- 两种 **Logit 调整**（均值校正 + 方差校准） <br>- 只需 **类均衡采样** 重新训练分类器 | 在 ImageNet‑LT、Places‑LT 超过所有 SOTA |
| **16** | **Feature‑Balanced Loss for Long‑Tailed Visual Recognition** | - 通过 **Curriculum‑style 刺激** 强化 **尾类特征范数** <br>- 随训练进度逐步提升刺激强度 | 在多个长尾基准（CIFAR‑LT、iNaturalist）取得显著增益 |
| **7** | **Tuned Contrastive Learning (TCL)** | - 在 **SupCon** 基
