# 2024-01-05 · cs.CV · Part 1/1

> 论文数：45 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2024‑01‑05 计算机视觉（cs.CV）每日研究动态报告  

**报告撰写原则**  
- 仅依据论文标题与摘要提炼信息，避免任何未出现的推断。  
- 所有模型、数据集、方法名称均保留原英文形式。  
- 结构化呈现，围绕热点方向、代表性工作、新颖方法、值得关注的趋势展开，兼具科普解释，帮助非专业读者把握核心贡献。  

---  

## Ⅰ. 热点方向概览  
1. **大规模多模态模型（Large Multimodal Models, LMM）**：提升多图像感知、对比链式思考（CoCoT）等新型 prompting；极化感知在自动驾驶中的应用。  
2. **3D 视觉与几何建模**：3D Gaussian Splatting 用于在轨卫星几何表征、基于局部分区的非刚性配准、动态 NeRF 脸部编辑、体素融合的 LiDAR‑Camera 检测、局部自适应的 3D Morphable Model（LAMM）。  
3. **安全与鲁棒性**：图像字幕模型的后门攻击、对抗样本的特征空间微调、Vision Transformer 的网格噪声去除、CLIP 系列在病理图像上的鲁棒性评估。  
4. **多模态医学影像分割**：互补信息互学习（CIML）在跨模态肿瘤分割中的表现、SAR 图像可解释的目标识别框架（PAHD）。  
5. **生成与扩散模型**：Stable Diffusion XL 知识蒸馏、Latte‑DLT 视频生成、DiffBody 人体姿态与形状编辑、非平稳纹理合成的自校正（Self‑Rectification）。  
6. **质量评估与感知**：Scaling‑and‑Masking（SAMA）用于图像/视频质量评估、对 OOD 检测的 Masked Image Modeling（MOODv2）。  
7. **目标检测、跟踪与跨视角 Re‑ID**：极化图像的车辆检测（RGB‑Polarization）、VoxelNextFusion 的多模态 3D 检测、CRSOT 跨分辨率 RGB‑Event 跟踪、AG‑ReID.v2 航空‑地面行人再识别、CrisisViT 应急图像分类。  
8. **遥感、环境与交通监测**：多源 Sentinel‑1/2 水体映射、交通摄像头检测内陆水运驳船、Fus‑MAE 融合 SAR 与多光谱。  
9. **生物识别与隐私**：逆向生物特征（Inverse Biometrics）综述、离线手写签名的同步学习与特征选择、基于 CNN 的离线签名验证。  
10. **其他创新**：基于超像素的 Vision Transformer（SPFormer）、自监督点云图网络（DHGCN）、多阶段对比回归的动作质量评估（MCoRe）、多模态抑郁检测（Video‑based）、纹理合成、图像去马赛克（UnDeM）等。  

下面详细拆解每篇论文的核心贡献、技术要点与实验场景。  

---  

## Ⅱ. 大规模多模态模型与提示工程  

### 1. **CoCoT: Contrastive Chain‑of‑Thought Prompting for Large Multimodal Models with Multiple Image Inputs**  
- **背景**：大型多模态模型在处理多图像任务时常出现细粒度感知不足、信息混叠两大问题。  
- **方法**：提出 **Contrastive Chain‑of‑Thought (CoCoT)** 提示策略，要求模型先比较多图像间的相似/差异（对比学习），再基于这些对比结果回答细粒度问答。  
- **实验**：在 **GPT‑4V、Gemini、OpenFlamingo、MMICL** 等开源/闭源模型上进行 **图像‑图像匹配** 与 **多图‑文本匹配** 两类评估，CoCoT 明显提升了模型的多图理解能力。  
- **意义**：为 LMM 的多图输入提供了系统化的提示设计思路，展示了“思考链+对比”在提升细粒度推理中的潜力。  

### 2. **Exploiting Polarized Material Cues for Robust Car Detection**  
- **背景**：传统 RGB 车辆检测在强光、雨雾等极端天气下颜色信息失真。  
- **方法**：构建 **RGB‑Polarization** 数据集，利用 **三色线性偏振** 作为额外物理特征。提出 **request‑and‑complement** 多模态融合网络，动态在 RGB 与偏振特征之间请求互补信息。  
- **实验**：在多样化天气/光照场景下显著超越 SOTA 检测器，验证偏振特征在车辆材质（金属、玻璃）区分上的强判别力。  
- **科普解释**：偏振光记录了光波的振动方向，可反映材质属性，像“光的指纹”，帮助模型在颜色模糊时仍能辨认车辆。  

---  

## Ⅲ. 3D 视觉、几何建模与渲染  

### 3. **Characterizing Satellite Geometry via Accelerated 3D Gaussian Splatting**  
- **任务**：在轨道上对未知卫星进行几何建模，以支撑自主近邻操作（OOS、ADR）。  
- **技术**：把 **3D Gaussian Splatting** 用作替代传统 NeRF，能够在航天硬件上实现 **在机上训练 + 渲染**，速度提升约 100 倍。  
- **实验**：在硬件‑in‑the‑loop 模拟平台上，对不同光照、运动条件的卫星模型进行训练与 novel view 渲染，展示了高质量视图与实时性。  

### 4. **Partition-based Nonrigid Registration for 3D Face Model**  
- **贡献**：针对 **3DMM** 中模板 → 捕获模型的非刚性配准，利用 **landmark‑driven分区** → 局部尺度调整 → 边界平滑，显著降低大形变下的局部极小陷阱。  

### 5. **FED‑NeRF: Achieve High 3D Consistency and Temporal Coherence for Face Video Editing on Dynamic NeRF**  
- **问题**：在动态 NeRF 中编辑人脸视频时，需要同时保持 **多视角一致性** 与 **时间连贯性**。  
- **方案**：在 **GAN‑NeRF** 框架上加入 **latent‑code恢复 + 3D几何恢复**，并设计 **时序稳定器** 防止帧间抖动，实现首次 4D（时空）人脸编辑。  

### 6. **VoxelNextFusion: A Simple, Unified and Effective Voxel Fusion Framework for Multi‑Modal 3D Object Detection**  
- **场景**：LiDAR‑Camera 融合的 3D 检测，尤其远距目标的稀疏‑密集特征融合难题。  
- **创新**：基于 **voxel‑based image pipeline**：先将点云投影至图像获得 **像素‑和‑patch‑级特征**，再用 **self‑attention** 融合；加入 **feature importance module** 抑制背景噪声。  
- **结果**：在 KITTI、nuScenes 上提升约 **+3.2% AP@0.7**（hard）于 Voxel R‑CNN 基线。  

### 7. **Locally Adaptive Neural 3D Morphable Models (LAMM)**  
- **目标**：实现 **局部可控** 的 3D 网格生成与编辑。  
- **方法**：自监督训练方式让稀疏控制点的位移直接覆盖编码几何，实现一次前向传播即可完成 **稀疏→稠密** 形变。  
- **性能**：在 12k 顶点网格上 **>60 fps**（单 CPU 线程），并支持部件交换、局部采样等高层编辑。  

### 8. **Learning Multimodal Volumetric Features for Large‑Scale Neuron Tracing**  
- **背景**：EM 数据的神经元自动追踪仍需大量人工校正。  
- **数据**：构建 **FlyTracing**（上千万对 segment 连接），规模比现有数据高三倍。  
- **模型**：**连接感知对比学习** 生成体积 EM 嵌入，可与点/体素形态特征任意组合，用于自动检测分割错误，尤其在缺片、错位等严重成像缺陷处表现突出。  

---  

## Ⅳ. 多模态模型安全与鲁棒性  

### 9. **Object‑oriented backdoor attack against image captioning**  
- **攻击场景**：对 **image‑captioning**（视觉‑语言）模型进行后门植入，攻击者全权控制训练数据但不干预模型结构。  
- **技巧**：在 **对象区域** 周围进行细微像素修改，修改幅度与对象规模成比例；训练后模型在干净图像上保持正常，在被植入的图像上输出 **与图像无关** 的句子。  
- **提示**：首次系统性展示图像字幕模型的后门脆弱性，呼吁防御研究。  

### 10. **Enhancing targeted transferability via feature space fine‑tuning**  
- **挑战**：针对性的对抗样本在跨模型迁移时往往失效。  
- **策略**：在源模型的 **中间层特征** 上进行 **目标类特征增强、原类特征抑制** 的微调，显著提升 **目标转移成功率**，且只需少量迭代。  

### 11. **Denoising Vision Transformers**  
- **观察**：ViT 在 **dense预测任务**（分割、深度）中出现 **网格状伪影**，源于输入层的 **positional embedding**。  
- **两步方案**：① 通过 **神经场** 强制跨视角特征一致，分离干净特征；② 训练轻量 **Transformer block** 把原始特征映射为去噪特征。  
- **结果**：在 **DINO、DeiT‑III、EVA02、CLIP、DINOv2** 等多种 ViT 上均实现显著性能提升，且不需要重新预训练原模型。  

### 12. **Benchmarking PathCLIP for Pathology Image Analysis**  
- **模型**：针对病理学的 **PathCLIP**（基于 CLIP 的对比语言‑图像预训练），使用 20 万图文对进行训练。  
- **评估**：在 **Osteosarcoma、WSSS4LUAD** 数据集上加入七种常见图像腐蚀（亮度、对比度、模糊、分辨率、饱和度、色调、标注），验证 **鲁棒性**。  
- **结论**：PathCLIP 对 **模糊、分辨率** 敏感，但整体在 **零样本分类** 与 **图像检索** 上优于 OpenAI‑CLIP 与 PLIP。提示在临床使用前需确保图像质量。  

---  

## Ⅴ. 多模态医学影像分割与可解释性  

### 13. **Complementary Information Mutual Learning for Multimodality Medical Image Segmentation**  
- **难点**：多模态（如 MRI + CT）之间信息冗余导致分割误判、过拟合。  
- **思路**：采用 **CIML** 框架：① **任务分解**（专家先验）降低模态间信息依赖；② **互补信息学习** 通过 **变分信息瓶颈** 与 **跨模态空间注意力** 来滤除冗余。  
- **结果**：在标准医学分割基准上超过最新 SOTA，验证了“加而不是减” 的互学习策略。  

### 14. **PAHD: Perception‑Action based Human Decision Making using Explainable Graph Neural Networks on SAR Images**  
- **任务**：SAR 图像的 **自动目标识别（ATR）**，需要对军事指挥员提供可解释的决策依据。  
- **模型**：基于 **GNN** 的 ATR 框架，输出 **分类结果、置信度、跨类概率、贡献特征图**。在 **MSTAR** 数据集上达到 **99.2%** 的整体精度，超过前沿 GNN 方法。  
- **价值**：首次在 SAR ATR 中提供全链路解释，有助于指挥员快速判断友敌。  

---  

## Ⅵ. 生成模型、扩散与纹理合成  

### 15. **Progressive Knowledge Distillation Of Stable Diffusion XL Using Layer Level Loss**  
- **目标**：在资源受限环境（移动端、边缘）部署 **SDXL**。  
- **方法**：逐层 **layer‑level loss** 蒸馏，剔除 **残差网络与 Transformer 块**，得到 **SSD‑1B（1.3B 参数）** 与 **Segmind‑Vega（0.74B）** 两个轻量 UNet，保持与原 SDXL 接近的生成质量。  

### 16. **Latte: Latent Diffusion Transformer for Video Generation**  
- **框架**：先在视频上 **切分时空 token**，再用 **Transformer** 在 **latent diffusion** 空间中建模。推出四种 **空间‑时间分解** 变体，以降低 token 数量。  
- **实验**：在 **FaceForensics、SkyTimelapse、UCF101、Taichi‑HD** 四大视频生成基准上均实现 SOTA；对 **文本‑到‑视频（T2V）** 任务也具竞争力。  

### 17. **DiffBody: Diffusion‑based Pose and Shape Editing of Human Images**  
- **难点**：大幅编辑人体姿态/形体时容易失去身份特征。  
- **流程**：① 基于 **3D人体模型** 进行姿态/形体预编辑并渲染；② 采用 **迭代弱噪声扩散** 对全身与面部分别细化；③ 通过 **自监督文本嵌入微调** 增强真实感与身份保持。  

### 18. **Generating Non‑Stationary Textures using Self‑Rectification**  
- **任务**：非平稳（结构不均匀）纹理的例子驱动合成。  
- **核心**：两步——用户用普通编辑工具提供粗糙目标，随后 **Self‑Rectification** 利用 **预训练 diffusion 网络 + 自注意力** 自动将目标细化为连贯无缝纹理，同时保留原始结构特征。  

### 19. **Learning Image Demoireing from Unpaired Real Data** (UnDeM)  
- **传统**：去除相机 **摩尔条纹**（moiré）通常需要 **配对** 数据。  
- **创新**：使用 **无配对** 真实 moiré 与干净图像，先把真实 moiré 按复杂度划分为 patch，生成 **伪 moiré**（多样化生成），再利用 **自适应去噪** 过滤低质量伪样本，最终在 **FHDMi**、**UHDM** 上超越已有方法。  

---  

## Ⅶ. 图像/视频质量评估与感知  

### 20. **Scaling and Masking: A New Paradigm of Data Sampling for Image and Video Quality Assessment** (SAMA)  
- **瓶颈**：传统 **resize / crop / grid** 难兼顾局部细节与全局语义，导致需要多分支模型。  
- **方案**：**Scale‑and‑Mask (SAMA)**：先 **金字塔缩放** 再 **掩码** 降维至统一输入尺寸，保留多尺度信息。实现 **单分支** 模型在 **图像/视频质量评估** 上的显著提升，且无需额外模型复杂度。  

### 21. **MOODv2: Masked Image
