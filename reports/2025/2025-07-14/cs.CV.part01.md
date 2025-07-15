# 2025-07-14 · cs.CV · Part 1/1

> 论文数：88 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑07‑14  cs.CV  研究动态报告（第 1 部分，共 88 篇）**  
（全文采用中文撰写，所有模型、数据集、方法名称均保留原文，严格依据摘要内容，不进行任何臆测）

---

## 1. 当日热点方向概览

| 序号 | 热点方向 | 代表论文（序号） | 关键技术/创新点 |
|------|----------|------------------|----------------|
| ①   | **多模态大语言模型（MLLM）在视觉任务中的深化** | 1、3、34、35、37、68、71 | 多模态特征融合、Chain‑of‑Thought、检索增强、跨模态不平衡学习、梯度解耦、记忆‑增强自蒸馏 |
| ②   | **视频理解与 video‑LLM** | 3、49、41、24、62、41、53 | Video‑Text Interleaved CoT、视觉概念判别器、时序聚焦校准、全链路视角合成、动态视图合成 |
| ③   | **3D/4D 人体与场景重建** | 4、11、14、24、62、71 | Open‑Vocabulary 4D Parsing、低剂量 4D‑STEM 超分辨率、3D Gaussian Adversarial Attack、Pixel‑aligned Gaussian Primitives |
| ④   | **对抗攻击与安全** | 14、45、46、70 | 3D Gaussian Splatting 攻击、Kaleidoscopic Background Attack、Fuzzy Token Clustering、相机姿态编码 |
| ⑤   | **数据稀缺、合成与强化学习** | 9、15、25、56、71、78、80、86 | “Crucial‑Diff”关键样本生成、频率调节减曝光偏差、Test‑time Canonicalization、强化学习 + 代理、Inversion‑DPO |
| ⑥   | **医学/生物图像分析** | 11、15、68、71、77、78 | 低剂量电子显微镜 MISR、Alzheimer 诊断 Swin Transformer、置信度自蒸馏分割、FER 种族偏差审计 |
| ⑦   | **轻量/高效模型与推理加速** | 20、23、24、40、52、72、81、84、85、86 | 选择性优化、颜色空间特征、空间提升、量化感知、ReVQ、思考式 ViT、稀疏微调 |
| ⑧   | **自监督、持续学习与知识蒸馏** | 12、21、31、70、74、76 | Hӧlder 不确定性、样本回放+Prompt、递归反馈、相机相对位置编码、无标签自监督面部嵌入 |
| ⑨   | **人脸/情感、细粒度识别** | 47、48、55、65、77、78 | 参考‑引导身份保持、面部专用 MLLM、细粒度零样本检测、参考‑选择‑传输‑重建、FER 种族偏差 |
| ⑩   | **跨模态学习的优化与结构创新** | 35、37、44、46、57、59、60、63、70 | 不平衡学习、梯度解耦、风格转移降低纹理偏差、模糊 Token 聚类、拓扑特征融合、统一语义空间、相机位置编码 |
| ⑪   | **新数据集与基准** | 2、41、63、71、79、80、86 | 大规模音视频交互数据、跨平台假肢步态、珊瑚 VQA、国家级作物田块、航天器分割、仓库空间 QA、Composition‑Image DPO数据集 |
| ⑫   | **生成模型的训练与推理改进** | 13、25、39、45、46、52、72、84、86 | 变分掩码自编码、频率调节、直线流、噪声优化、Fuzzy Token Clustering、Prompt‑Guided Quantization、Quantize‑then‑Rectify、稀疏微调、逆向‑DPO |

> **总体趋势**：  
> - **MLLM** 正从“文本‑驱动的视觉理解”向**视觉‑文本‑交叉推理**快速演进，出现了**视频‑CoT**、**高分辨率图像**专用的两段式框架（ECP）。  
> - **数据稀缺**仍是制约各子领域的核心瓶颈，**关键样本合成（Crucial‑Diff）**与**检索‑增强（SynOOD）**等技术成为热点。  
> - **轻量化**与**边缘部署**（选择性优化、量化、稀疏微调）在实际系统（AR/VR、工业机器人、医疗）中的需求进一步驱动模型设计。  
> - **安全 & 对抗** 方向从2D纹理攻击向**几何兼容的3D Gaussian 攻击**迁移，提示逆向几何约束的重要性。  
> - **多模态跨域适配**（如**跨模态纹理不平衡、梯度解耦、随机图适配**）正逐步成为提升大模型实用性的关键。

---

## 2. 代表性工作按主题（每篇核心贡献、方法特点、任务场景与实验对象）

### 2.1 多模态大语言模型（MLLM）在视觉任务中的深化  

| # | 论文 | 核心贡献 | 方法亮点 | 任务场景 & 数据 |
|---|------|----------|----------|-----------------|
| 1 | **A Survey on MLLM‑based Visually Rich Document Understanding** | 首次系统化梳理 MLLM 在 **VRDU**（文档图像）中的 **文本‑视觉‑布局** 三模特征表示与 **预训练 / 指令微调** 训练范式。 | 分析 OCR‑based 与 OCR‑free 两大流派，提出检索增强生成与 agentic 框架的未来方向。 | 文档图像（含多页、多语言），应用于信息抽取、表格识别。 |
| 3 | **ViTCoT: Video‑Text Interleaved Chain‑of‑Thought** | 将 **CoT** 思维链从纯文本拓展到 **视频‑文本交叉**，显著提升大模型的视频推理能力。 | 建立 **Video‑Text Interleaved Benchmark (ViTIB)**，使用 MLLM 自动挑选关键帧；实验显示激活更多神经元，提升指标。 | 视频理解（自动驾驶、具身 AI），依据 **M​LLM** 推理。 |
| 34 | **Extract Candidate then Predict (ECP)** | **训练‑免费** 两阶段框架，用粗糙下采样预测的 **候选区域** 参照高分辨率图像，实现 **4K/8K** MLLM 推理提升。 | 将高分辨率图像的细粒度信息转化为局部候选框，再交给 MLLM 完成最终预测。 | 高分辨率 GUI 定位、视觉问答等需要细粒度定位的任务。 |
| 35 | **Improving Multimodal Learning via Imbalanced Learning** | 提出 **Asymmetric Representation Learning (ARL)**，通过 **模态方差逆比** 动态加权，实现跨模态的 **最优不平衡** 学习。 | 通过无额外参数的正则化项在任意多模态融合网络上生效。 | 多模态分类、检索等场景。 |
| 37 | **Boosting Multimodal Learning via Disentangled Gradient Learning** | 证明 **跨模态融合模块** 会削弱单模态梯度传播，提出 **DGL**：解耦 **模态编码器梯度** 与 **融合模块梯度**。 | 通过截断与替换梯度提升单模态表现，实验覆盖多任务、多模态架构。 | 视觉‑语言、视觉‑声学等全模态任务。 |
| 68 | **Memory‑Efficient Personalization of Text‑to‑Image Diffusion Models** | 设计 **BP‑low / ZO‑high** 双策略自适应选择，兼顾记忆占用与高分辨率细节保留。 | 引入 **timestep‑aware 概率函数** 动态切换，两阶段互补。 | 文本‑到‑图像个性化（用户隐私保护）。 |
| 71 | **National level satellite‑based crop field inventories** | 将 **高分‑遥感 + 深度迁移学习** 用于 **小农田分割**，覆盖 **21M** 田块（莫桑比克），并提供 **国家级** 数据集。 | 采用 **SegFormer** 双阶段迁移，显著提升 IoU（25.5%→64.8%）。 | 农业遥感、灾害评估。 |

### 2.2 视频理解与 Video‑LLM  

| # | 论文 | 核心贡献 | 方法亮点 | 实验/数据 |
|---|------|----------|----------|-----------|
| 3 | **ViTCoT**（同上） | Video‑Text CoT，提升推理层次。 | ViTIB 基准，显著激活 MLLM。 |
| 24 | **MoVieS** | **Motion‑aware 4D View Synthesis**，在 **1 s** 内完成 **单目‑视频 → 4D 动态场景** 重建。 | 像素‑对齐 Gaussian 原语 + 时间‑运动监督；支持 **视图合成、点云跟踪**。 | 大规模单目视频，多任务（重建、流估计）。 |
| 41 | **ProGait** | 首个 **跨平台假肢步态** 多任务视频数据集（对象分割、姿态估计、步态分析）。 | 3任务基准，提供 **VidChatBench** 类似的评估。 | 4 名跨膝截肢者 412 clip。 |
| 49 | **DisCo** | 为 **Video‑MLLM** 设计 **Visual Concept Discriminator** + **Temporal Focus Calibrator**，提升视觉 token 的 **语义唯一性** 与 **时序一致性**。 | 大幅提升多视频理解基准，降低 token 重复度。 |
| 62 | **4D‑Animal** | 无关键点、仅 **密集特征 → SMAL 参数**，实现 **视频→可动画 3D 动物**。 | 层级对齐（轮廓、部件、像素、时序），省去人工关键点。 |
| 63 | **CoralVQA** | 首个 **珊瑚礁 VQA** 数据集（12 k 图像，277 k QA），兼顾生态与健康问答。 | 评价 LVLM 在特定生态领域的跨模态推理。 |
| 70 | **Cameras as Relative Positional Encoding** | 将相机内外参 **Projective Positional Encoding (PRoPE)** 注入多视角 Transformer；在 **novel view synthesis、depth estimation** 中提升。 | 证明相对位置编码对视角感知的强推动力。 |

### 2.3 3D/4D 人
