# 2026-01-20 · cs.CV · Part 1/1

> 论文数：86 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2026‑01‑20 cs.CV 研究动态报告  
（共 86 篇论文，约 13 个主题方向）

---

## 一、热点方向概览  

| 主流研究主题 | 关键技术/模型 | 代表性任务与数据集 | 主要贡献（简要） |
|---|---|---|---|
| **事件相机与神经形态成像** | 线性系统框架、Wiener 逆滤波 | 事件流 → 像素级 Log‑Intensity、星空定位 | 将稀疏异步事件映射到可线性化的光学系统，实现基于频域逆卷积的高动态范围成像（[1]）。|
| **多模态遥感分割与缺失模态补偿** | DIS2（DLKD + CFLM + HF） | 传感器缺失、遥感基准（如 SpaceNet） | 通过解耦特征与知识蒸馏同步补偿缺失信息，首次在类级别上显式建模模态贡献，实现跨尺度鲁棒分割（[2]）。|
| **虚拟试穿 & 服装生成** | GO‑MLVTON（Garment Occlusion Learning + StableDiffusion） | 新建 MLG 数据集、LACD 指标 | 首个多层（内外衣叠加）虚拟试穿系统，显式学习衣物遮挡关系并以 Diffusion 进行形变、纹理映射，显著提升真实感与层次一致性（[3]）。|
| **深度伪造检测 & 数据生成** | DiffFace‑Edit（2 M+ AI‑Fake，8 区域编辑） | 细粒度局部编辑、人脸拼接 | 规模化提供细粒度编辑标签，首度对“检测规避样本”(detector‑evasive) 进行跨域评估，为防御算法提供精准基准（[4]）。|
| **开放词汇 6‑DoF 物体姿态估计** | FiCoP（CPGP + Patch Correlation Predictor） | REAL275、Toyota‑Light | 从全局匹配转向空间受限的 Patch‑Level 对齐，显著抑制背景干扰，实现 8%/6% 的 Recall 增益（[5]）。|
| **视觉–语言模型（VLM）训练/评估数据生成** | ChartVerse（RPE‑驱动程序化合成） | ChartVerse‑SFT‑600K、RL‑40K | 通过信息熵度量自动生成高复杂度图表并以答案先行的逆 QA 方式保证推理真实性，提升 8B 模型在图表推理上的表现（[6]）。|
| **大规模 LVLM 表征平衡** | CARPE（Vision‑Integration Layers + Context‑Aware Ensemble） | 多模态基准（VQAv2、OKVQA） | 通过将原始视觉特征与对齐的语言特征并行融合，显著恢复 LVLM 在纯视觉任务（如分类）上的性能（[7]）。|
| **轻量化视觉定位 / 视觉 grounding** | EGM（令牌数量调度） | RefCOCO、amodal grounding | 通过生成大量中等质量 token 来弥补小型语言模型的理解不足，实现 5.9× 加速同时保持 ≥ 90 IoU（[8]）。|
| **跨模态关联（人脸–声音）** | 类别分离归一化最大类间分离 | VoxCeleb2、VCTK | 将最大类间分离的归纳偏置引入人脸‑声音共同嵌入，取得 SOTA 级别的关联准确率（[9]）。|
| **多视角体素精细修复** | VIAFormer（Image Index + Correctional Flow + Hybrid Stream Transformer） | 多视图 3D 重建（3DGS、NeRF） | 将图像像素索引映射到 3D 空间、利用纠正流实现无监督体素噪声消除，提升 15× 的渲染速度与 0.87 SSIM（[10]）。|
| **多任务农业视觉** | CNN + DeiT / LSTM Fusion | 蔬菜腐败、分类 | 通过 CNN‑LSTM 与 DeiT 的混合，对蔬菜从新鲜至腐烂的视觉演变做端到端检测与保质期预测，分类 F1 达 0.98（[11]）。|
| **主动学习（AL）在 3D 生物医学分割** | ClaSP PE（类分层 + 幂噪声） | BraTS、LiTS 等 4 大数据集 | 首次在 3D 体积分割上系统性超越改进随机采样基准，兼具高效性与跨数据集鲁棒性（[12]）。|
| **线性注意力的 Diffusion Transformer** | DyDiLA（动态投影 + 动态核 + 差分算子） | ImageNet‑1K、FFHQ | 通过三重动态机制缓解线性注意力的平滑化，显著提升生成质量并保持 O(N) 计算（[13]）。|
| **Visual Puzzle 诊断 LVLM 推理** | 统一抽象与分类（归纳 / 类比 / 算法 / 演绎 / 几何） | PuzzleBench（多模） | 首次系统性把视觉谜题划分为五类认知机制，揭示 LVLM 在规则抽象与解释一致性上的系统弱点（[14]）。|
| **流媒体/自动泊车 3D 重建** | ParkingTwin（OSM‑Prior + 四模约束 + CIELAB 融合） | 68 k m² 实际停车场数据 | 训练‑免费、30 FPS 在线流式重建，显著压缩内存与显存需求，输出直接兼容 Unity/Unreal（[15]）。|
| **LVLM 幻觉抑制** | ACG（Attention‑Space Contrastive Guidance） | CHAIR、POPE | 在 self‑attention 层内构建图像‑条件与文字‑仅路径，实现单 Pass 对抗幻觉且比多 Pass 方法快 2×（[16]）。|
| **玻璃表面检测（视频）** | MVGD‑Net（CMFM + HGAM + TCAM + TSD） | 新建 312 场景 19 k 帧数据集 | 利用运动不一致性（反射/穿透层慢）进行显著检测，超过现有 SOTA 方法（[17]）。|
| **长视频理解** | HAVEN（层次化视频索引 + Audiovisual Entity Cohesion + Agentic Search） | LVBench（长视频 QA） | 跨模态实体一致性 + 动态检索，实现 84.1% 总体准确率，显著提升长序列推理的全局连贯性（[18]）。|
| **基于 3D 脸部网格的 rPPG** | STGraph + MeshPhys | UBFC‑rPPG、COHFACE 等 | 将面部颜色信号映射到 3D Mesh 序列上进行图结构卷积，显著提升跨数据集的心率估计鲁棒性（[19]）。|
| **卫星实时洪涝变化检测** | HiT‑Prithvi (History Injection + 小模型) | STTORM‑CD | 在 Jetson Orin Nano 上实现 43 FPS、99% 存储压缩的在线洪涝检测，验证了 Transformer‑style 历史注入的有效性（[20]）。|
| **合成视频检索（CoVR）** | PREGEN（冻结 VLM + 轻量编码器） | CLIP‑encoded 基准 | 利用 VLM 各层最后 token 隐状态生成紧凑检索向量，Recall@1 提升 27/69 点，零样本也保持强鲁棒性（[21]）。|
| **概念层次可解释视觉基础模型** | CFM（概念解耦 + 空间定位） | 多任务基准（Seg、Cap） | 通过概念-空间映射实现对任意下游任务的可解释解释，性能与黑盒模型持平（[22]）。|
| **颜色空间判别学习（风电叶片分割）** | CSDA（深层 LDA） | 风电叶片图像 | 通过深度判别色彩空间显著提升叶片分割的边界准确度，验证前处理在行业任务中的重要性（[23]）。|
| **少量图像生成高保真 3D 高斯头模型** | FastGHA（Transformer‑Encoder + DINOv3 + Stable Diffusion VAE） | 任意头部图像 | 仅 3–5 张图片即可生成实时动画的高斯头模型，跑在 RTX 3060 上 30 fps，显著快于基于 per‑identity 优化的方法（[24]）。|
| **灾害场景 VQA** | DisasterVQA（4 k QA，基于 FEMA + OCHA） | 实际灾害图像 | 揭示现有 VLM 在定量、计数及上下文推理上仍有显著缺口，为安全关键视觉问答设立基准（[25]）。|
| **训练‑免费多类目标计数** | OCCAM（SAM2 + FINCH） | FSC‑147、CARPK | 首个无需任何训练、无额外提示即可进行多类计数的框架，使用 SAM2 生成分割后聚类计数，达到竞争性能（[27]）。|
| **多任务视觉预训练** | MTV（对比 + MAE + 密集伪标签） | ImageNet‑22k、COCO、ADE20K | 通过统一多任务目标并以 Depth Anything V2、OWL‑v2 生成伪标签，实现空间细粒度与全局语义的“最佳组合”，显著提升细粒度定位而不牺牲语义识别（[28]）。|
| **开词汇变化检测** | OmniOVCD（SAM 3 + SFID 融合） | LEVIR‑CD、WHU‑CD、S2Looking、SECOND | 直接利用 SAM3 的实例‑语义‑存在三头输出进行跨视图变化检测，无需 CLIP/额外特征，获得 SOTA IoU（67%‑27%）并显著简化流水线（[29]）。|
| **统计检验可解释化** | 可解释深层两样本检验 + 样本/特征解释 | 医学影像（AD、肺癌） | 在不依赖标签的情况下提供对检验显著性的像素与样本级解释，帮助临床研究定位关键差异区域（[30]）。|
| **单视角 3D 人体姿态的旋转等变性** | 数据增强式 2‑D 旋转等变学习 | Human3.6M、MPI‑INF‑3DHP | 证明仅通过图像旋转增强即可获得等变性优势，优于专门设计的等变网络（[31]）。|
| **白质束段分割（TractSeg）** | TrackletGPT（GPT‑style + 轨迹 Token） | TractoInferno、HCP | 将轨迹细分为 Token 序列并在 GPT 框架中训练，实现跨数据集 DICE 超过 85%（[32]）。|
| **多模态大模型 OOD 检测** | MM‑OOD（多轮对话 + Sketch‑Generate‑Elaborate） | Food‑101、ImageNet‑1K | 通过 LLM 多轮交互生成 OOD 样本图像并进行判别，显著提升近/远 OOD 检测性能（[45]）。|
| **脑肿瘤定位（不使用 decoder）** | SVGFormer（Supervoxel‑GNN） | BraTS‑2024 | 完全去除 decoder，仅用超像素图卷积实现 0.875 F1，提供可解释的层级特征学习路径（[46]）。|
| **3D‑Layout‑引导 Diffusion 生成** | POCI‑Diff（3D‑Bounding‑Box + Blended Latent Diffusion + IP‑Adapter） | COCO‑Objects、OpenImages | 在 Diffusion 过程中直接绑定 3D 包围盒，实现一次性生成、编辑、插入/删除多对象而不产生几何扭曲（[47]）。|
| **细粒度零样本组合检索** | CVSI（视觉‑语义互补） | CIRR、CIRCO、FashionIQ | 通过视觉 token + 多 caption + LLM 生成的组合检索向量，实现显著提升的 ZS‑CIR 性能（[48]）。|
| **异常枚举的脊柱标注** | VERIDAH（多头 + 序列化预测） | T2w MRI、CT 脊柱 | 首次对颈‑胸‑腰枚举异常提供自动标注，整体准确率 99% 以上，对异常检测召回率 ≥ 94%（[49]）。|
| **无监督视频类增量学习** | Deep Embedded Clustering Management | UCF101、HMDB51、SSV2 | 通过连续深度聚类累积特征实现类增量学习，无需标签或任务边界，显著超过所有基线（[50]）。|
| **自然光照的变分编码** | VENI（SO(2)‑Equiv VN‑ViT + 条件神经场） | HDR‑EnvMaps、渲染数据 | 通过 SO(2)‑等变全连接层保持光照旋转等变性，潜在空间更平滑、插值更自然（[51]）。|
| **皮肤科 VQA 基准** | DermaBench（22 类 14.5k 问答） | DDI 图像 | 为 VLM 在皮肤科的诊断与推理提供首个大规模 VQA 基准，揭示现有模型在细粒度临床推理上的不足（[52]）。|
| **两流时空 Transformer** | 双流（光流 + 帧）+ Self‑Attention Encoder | Kinetics‑400、UCF101 | 将光流与 RGB 内容统一进入 Transformer，支持跨流注意力交互，在三大视频动作数据集上取得 SOTA（[53]）。|
| **跨视角动作识别的课程学习** | Curriculum‑Based    (合成空中 + 真实地面) | REMAG、Drone‑Action | 通过两阶段/多阶段课程学习在不使用真实空中数据的情况下缩短 30%‑37% 训练迭代，同时保持 ≤ 3% 的精度差距（[54]）。|
| **3D 纹理形变的插值** | Interp3D（SLAT‑guided 结构插值 + 细粒度纹理融合） | Interp3DData（多难度） | 训练‑免费、结构‑感知的 3D 形变框架，显著提升过渡平滑
