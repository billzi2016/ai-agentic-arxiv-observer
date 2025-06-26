# 2025-06-25 · cs.CV · Part 1/1

> 论文数：66 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑25  cs.CV  当日研究动态报告  

**报告撰写原则**  
- 全文基于提供的标题与摘要，杜绝任何推测或捏造。  
- 专有名词、模型、数据集、方法均保持原英文，避免译名混淆。  
- 结构化展示：**热点方向 → 代表性工作 → 新颖方法 → 发展趋势**。  
- 每篇论文都在对应章节中得到概括，兼顾技术细节与科普解释，使非专业读者也能把握核心贡献。  

---  

## 1. 当日热点方向概览  

| 编号 | 方向 | 关键技术关键词 | 主要应用场景 |
|------|------|----------------|--------------|
| 1、17、27、38、41 | **生成式视觉模型 + 高分辨率/时空一致性** | Diffusion、Ctrl‑Z Sampling、HiWave、WonderFree、Shape2Animal | 高分辨率图像/视频合成、3D 场景交互、创意艺术 |
| 2、9、44、51、55、64 | **大规模多模态/视觉语言基础模型** | World Models、UniCode²、MMSearch‑R1、VLM‑guided SR 可信度、ThirdEye、WaRA | 通用视觉理解、跨模态检索、图像超分辨率、深度估计 |
| 3、6、30、59 | **视觉大模型安全与可信度** | 概念擦除 (EAR)、OCR 幻觉抑制 (KIE‑HVQA)、压缩 DeepFake 检测 (PLADA)、视觉‑语义知识冲突 (OR‑VSKC) | 内容审查、隐私保护、医疗安全 |
| 4、12、13、43、53、52 | **自监督 / 对比学习在医学/细粒度视觉的突破** | Windowed Gradient Accumulation、Early‑fusion 手写、HMDRN、Disentangled Representation、Vector‑CL (COVER)、FixCLR | 医学影像诊断、细粒度分类、手写识别 |
| 5、7、8、15、16、39、60 | **遥感 / 地球观测的基础模型与融合** | FOUNDATION MODEL 组合、PADM、DenseWorld、光谱域注册、SFNet、SpatialNet‑ViT | 场景分类、全色锐化、波段融合、伪造检测 |
| 9、10、24、31、45、47、56 | **视频/多帧感知与时空推理** | 事件‑RGB 带宽分配、HiT/DyHiT、轻量多帧 YOLO、IPFormer、StereoDiff、MultiHuman‑Testbench | 实时跟踪、动作识别、3D 重建、多人生成 |
| 11、22、33、35、37、40 | **视频理解‑生成一体化** | 少样本手术相位适配、特征幻觉 (Self‑supervised Action)、密集视频字幕 (DaS / GPaS)、TRIM 自监督视频摘要、VIPScene | 手术工作流、动作识别、视频摘要、3D 场景合成 |
| 14、18、19、23、24、28、29、46、49、57、62、63 | **行业/任务特化的视觉系统** | 画布纺织相似度、Diffusion‑Transformer 去噪、Radiomic Fingerprint、Zero‑Watermark、DeepBolt、AI‑牙科骨流失、OT‑Surv、MRI 脑肿瘤分割基准、床离床预测、Patch2Loc、WSOS | 文物鉴定、图像增强、医学诊断、结构安全、智能护理 |

> **整体趋势**：  
1. **高分辨率/时空一致的生成** 正在突破“训练‑推理”成本瓶颈（Ctrl‑Z、HiWave、WonderFree）。  
2. **多模态大模型** 趋向于**解耦视觉编码**（UniCode²、WaRA）与**任务适配**（MMSearch‑R1、VLM‑SR 可信度）。  
3. **安全‑可信度** 漂亮的模型也必须**识别并抑制幻觉、冲突与伪造**（EAR、KIE‑HVQA、PLADA、OR‑VSKC）。  
4. **遥感/地理空间** 正在从“大模型独立训练”转向**模型组合/蒸馏**（GEO‑Bench 实验），实现算力与数据的“双赢”。  
5. **自监督与对比学习** 继续在**医学、细粒度与跨域**任务中提供 **标签极度稀缺** 的有效监督（AdvMIM、Vector‑CL、FixCLR）。  
6. **视频与时空推理** 通过**轻量多帧、事件‑RGB 整合** 与 **协同光谱/深度** 方法提升实时性与鲁棒性（HiT、DyHiT、StereoDiff、IPFormer）。  

---  

## 2. 代表性工作细分  

### 2.1 生成式视觉模型与高分辨率合成  

| 编号 | 方法/数据集 | 主要贡献 | 实验亮点 |
|------|-------------|----------|----------|
| **1** | **BrokenVideos**（3 254 段 AI‑生成视频 + 像素级腐蚀掩码） | 首个专门用于**视频级细粒度 artifact 定位**的基准，提供人类核查的高质量标注。 | 在该集合上训练 SOTA artifact 检测模型、MLLM，显著提升局部错误定位能力。 |
| **17** | **Ctrl‑Z Sampling** | 在 diffusion 推理阶段动态检测“质量平台”，若陷入局部最优则回滚至噪声更高的状态并探索多条分支；兼容任意 diffusion 模型。 | 在多模型、多 NFE（采样步数）下均超越传统 re‑noise、DDIM + classifier‑guided 等采样，提升视觉质量与结构一致性。 |
| **27** | **HiWave**（Training‑free 超高分辨率 Diffusion） | 两阶段：① 基础模型生成低分辨率全局图；② 基于 **DDIM‑inversion + wavelet‑detail enhancer** 在波段上注入高频细节，保持全局结构不变。 | 在 Stable Diffusion XL 上对 1024‑4096 px 图像生成，用户研究 80%+ 首选，显著降低对象重复、局部失真。 |
| **38** | **WonderFree**（3D 场景交互） | 将 **WorldRestorer**（视频修复）用于 novel‑view 去漂浮、去伪像；**ConsistView** 用多视角联合恢复保证跨视角几何一致。 | CLIP‑based 评价 + 人类偏好实验 77.2% 优胜，支持任意角度、前进式探索。 |
| **41** | **Shape2Animal** | 将自然轮廓（云、石、火焰）经 **open‑vocab segmentation → VLM 文本理解 → Diffusion 生成** 转化为动物图像，自动混合回原场景。 | 多种实景输入均可生成逼真动物，展示“机器 pareidolia”。 |

> **科普解释**：这些工作本质上是在让机器“想象”和“绘画”。传统的生成模型只能在固定分辨率下产生图片，若直接放大就会出现失真。Ctrl‑Z、HiWave、WonderFree 等通过在 **噪声空间** 或 **频域** 里“回溯”与“补细”，让放大或新视角的图像既保留原来的整体结构，又填上细致的纹理，像是给粗糙的草图上色、加细节。  

### 2.2 多模态大模型与视觉‑语言对齐  

| 编号 | 方法/数据集 | 关键技术 | 任务/场景 |
|------|-------------|----------|-----------|
| **2** | **World Models Survey** | 提出 3D 认知的概念框架，归纳 **3D 场景生成 / 3D 空间推理 / 3D 交互** 三大能力；指出 3D 表征与世界知识为技术驱动。 | 为 **AGI‑级 3D 认知** 提供系统化路线图。 |
| **9** | **UniCode²** | **500 K** 视觉 codebook（基于 SigLIP 序列嵌入聚类）+ **级联设计**（冻结基准 + 可训练子码本）实现 **大规模、语义对齐、训练稳定** 的离散化。 | 支持高质量视觉生成（配合扩散解码），提升 MLLM 对图像的理解与生成能力。 |
| **44** | **MMSearch‑R1** | **RL‑驱动的多轮多模态搜索** 框架，集成图文搜索工具；推出 **多模态搜索 VQA 数据集** 供 RL 训练。 | 在信息密集 VQA 场景中 **降低检索次数 30%**，实现与大型 RAG 模型相近的性能。 |
| **51** | **VLM‑guided SR Sample Selection** | 使用 **BLIP‑2 / GPT‑4o** 等 VLM 对多样 diffusion‑SR 样本进行 **语义‑质量评估**，构造 **Trustworthiness Score (TWS)** 统一度量。 | 在歧义/自然图像上显著提升选取的 SR 样本质量，克服 PSNR/LPIPS 等传统指标的局限。 |
| **55** | **ThirdEye** | **Cue‑aware深度估计**：冻结的 **四种视觉线索网络**（遮蔽、 shading、透视等）→ 三级皮层层级 (V1‑V2‑V3) + **Key‑Value 工作记忆** 融合 → 自适应的 **Adaptive‑Bins Transformer** 输出。 | 与人类视觉线索对应的结构提升单目深度估计的解释性与精度。 |
| **64** | **WaRA / Tiny‑WaRA** | **Wavelet‑Domain LoRA**：在离散小波域对 token 网格进行低秩适配，兼顾粗结构与细节；Tiny‑WaRA 进一步仅学习 SVD‑derived 基底系数。 | 在四类医学影像上超越 LoRA、Adapter 等 PEFT 基线，保持极低显存占用。 |

> **科普解释**：  
- **视觉代码本 (codebook)** 就像把图像拆成词汇表中的“单词”，UniCode² 把词汇表扩大到 50 万个并保持文字‑图像的语义对应，使得模型能更细致地“说”与“画”。  
- **MMSearch‑R1** 相当于让模型自己学会“什么时候该去 Google 搜、什么时候可以直接回答”，从而在真实网页环境中更高效地获取外部知识。  
- **ThirdEye** 借鉴人脑的层级处理：先让专门网络分别抓取**遮挡、光照、透视**等线索，再像大脑的工作记忆一样加权融合，得到更可信的深度图。  

### 2.3 模型安全、可信度与防御  

| 编号 | 核心问题 | 方法亮点 | 实验结论 |
|------|----------|----------|----------|
| **3** | **概念擦除**（从 AR 模型中删除不良概念） | 引入 **Windowed Gradient Accumulation (WGA)** 与 **Thresholded Loss Masking (TLM)**，实现细粒度‑保留‑擦除；构建 **ECGVF**（概念擦除评
