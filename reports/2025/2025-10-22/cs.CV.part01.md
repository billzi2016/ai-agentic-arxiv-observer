# 2025-10-22 · cs.CV · Part 1/1

> 论文数：83 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑10‑22 cs.CV 每日研究动态报告**  
（共 83 篇论文，按研究热点归类并给出每篇核心贡献、方法要点、实验场景与数据集）

---

## 一、热点方向概览

| 序号 | 热点方向 | 涉及论文（编号） | 关键创新点 |
|------|----------|------------------|-------------|
| 1 | **跨模态大语言模型（MLLM）稳定性、 hallucination 与安全** | 4、14、17、23、41、55、72、82 | ① 通过 KV‑Cache 剪枝（PruneHal）降低视觉 token 冗余；② 把检测器转为可微分的计数 critic（D2D）；③ 统一强化学习＋模仿学习（RIL）提升小模型性能；④ 数据混合优化（DaMo）提升 Mobile‑LLM 多任务表现；⑤ α‑channel 无盒攻击（α‑Cloak）暴露新型安全隐患；⑥ 视觉搜索实验为 MLLM 认知评估提供心理学工具；⑦ 文化偏见评测框架（ECB）揭示 T2I / I2I 的跨文化失衡；⑧ “Modal aphasia” 现象指出模型在视觉记忆↔文本表达间的破碎。 |
| 2 | **多视角 / 多相机感知与协同感知** | 8、10、26、27、42、51、65、67、69 | ① 基于表面拟合的 4D 雷达‑摄像头融合（SFGFusion）；② 通过背景渐进式剪枝（FadeLead）实现低带宽前景共享；③ MV‑RoboBench 为机器人多视角空间推理设基准；④ 宽角畸变校正的物流仓库多摄像头追踪；⑤ VGD 将几何 Gaussian 与视觉特征结合提升环视重建；⑥ GenComm 用生成式特征通讯实现异构协同感知；⑦ ITTO 动态点追踪基准揭示真实运动复杂性；⑧ FutrTrack 融合摄像头‑LiDAR 的 BEV 特征提升 3D MOT；⑨ 鱼眼摄像头专用检测流水线提升交通监控。 |
| 3 | **3D / 4D 场景重建与动态渲染** | 7、11、30、42、70、71 | ① MoE‑GS 将 Mixture‑of‑Experts 引入动态 Gaussian Splatting，实现多变形先验的自适应融合；② 综述 4D 表示（Geometry / Motion / Interaction）梳理 NeRF、3DGS、结构化模型等最新趋势；③ PCP‑GAN 通过多条件 cGAN 精确控制孔隙率与深度，实现属性约束的岩石图像生成；④ VGD 用 3DGS 为环视驾驶提供几何‑语义双分支；⑤ Extreme‑View 过滤器通过梯度敏感度消除 OOD 相机位姿下的噪声；⑥ BrainPuzzle 将物理逆迁移 + Transformer 超分辨率融合，实现跨颅超声 SoS 重建。 |
| 4 | **合成/合成‑驱动数据生成与自监督** | 1、3、5、6、31、43、45、62、64、80 | ① X‑Ego‑CS 数据集与跨‑ego 对比学习（CECL）为电竞多视角决策提供基准；② XceptionNet 等深度网络在血细胞图像上实现 97%+ 精度的自动疟疾诊断；③ Video Consistency Distance (VCD) 通过频域奖励提升 Image‑to‑Video 的时序一致性；④ Dream4Drive 通过 3D‑aware 生成器与 DriveObj3D 资产库为自动驾驶感知提供大规模角点案例；⑤ 预测‑先行的 MRI 加速框架把生成的先验图像注入重建；⑥ 多模态协同学习框架（EO‑Co‑Learning）在遥感单模态推理上实现跨任务提升；⑦ 不确定性评估基准在遥感分割上提供实用度量；⑧ Pico‑Banana‑400K 为大规模文本引导图像编辑提供开放数据；⑨ olmOCR‑2 通过 RL‑Verification Reward 实现高质量文档 OCR；⑩ 通过 VJEPA‑2 作为奖励信号提升视频生成的物理合理性。 |
| 5 | **轻量／高效感知模型** | 2、13、34、35、59、61、71、78、81 | ① FootFormer 用跨模态学习直接从 RGB 估计足底压力、CoM、BoS，实现运动稳定性预测；② MobiAct 采用 MobileNetV4＋对抗蒸馏实现 MAV 动作识别的毫瓦‑级能耗；③ Cauvis 用因果视觉提示摆脱颜色/频率等伪特征，实现单源域目标检测的 15‑30% 增益；④ CARES 通过轻量 VLM 预测足够分辨率，实现 80% 计算削减；⑤ ADQ 通过分位数、EMA 动态码本实现 2.81‑bit 混合精度的 ResNet‑18，保持 71.5% top‑1；⑥ CPL‑NC 在测试时迭代原型缓存和负样本对比，提升 VLM 跨分布鲁棒性；⑦ BrainPuzzle 通过低阵列超声和 Transformer 超分辨率实现可部署的跨颅 SoS 成像；⑧ 采用传统机器学习 + 深度特征的混合垃圾分类方案在三大数据集上均实现近 100% 准确率；⑨ RatioWaveNet 在 EEG‑MI 中加入可学习的 Rational‑Dilated Wavelet 前端，显著提升最差受试者的识别率。 |
| 6 | **医学影像 AI（诊断、配准、解释、可靠性）** | 15、18、21、24、28、30、33、36、49、53、68、71、72 | ① 大规模预训练 CNN + ProtoNet Few‑Shot Ensemble 在 ADNI 与 Kaggle AD 数据上实现 99.8%+ 的阿尔茨海默早筛；② TS‑GATR 通过图‑注意力 + GRU 解决签名时空依赖，显著降低 EER；③ BrainMCLIP 用 CLIP 多层特征对齐 fMRI，省去 VAE，参数下降 71%；④ DARE 引入自适应弹性正则化与折叠防护提升可微形变配准的解剖保真度；⑤ PICK 将层次化绘图分解与知识库注入 MLLM，实现绘画式精神分析；⑥ 对甲烷 plume 检测中缺失像素进行加权重采样与插值，显著降低覆盖偏置；⑦ PoseCrafter 使用混合视频合成改进极端姿态估计，可在无重叠图像对上提升定位精度；⑧ XBench 系统化评估胸片 VLM 的跨模态解释，指出小病灶定位不足；⑨ MedReason‑R1 通过局部 zoom 与 GRPO RL 实现 CT 诊断的显著提升；⑩ 在线标签平滑在 RadImageNet 上提升分类同时改善校准；⑪ BrainPuzzle（同 4）展示超声成像的定量可靠性；⑫ 文化偏见评估（ECB）在医学生成图像上也发现区域失衡。 |
| 7 | **新颖基准、评测与理论分析** | 20、26、31、39、48、52、63、65、70、73、76、79、82、83 | ① ScaleBench 与 Catto 对 crowd‑localization 的尺度漂移进行系统化量化与因果分解；② MV‑RoboBench 为机器人多视角空间推理提供 1.7k QA；③ TIME10k 构建时间标签的 10k 图像基准，揭示 VLM 时间嵌入结构；④ CBDiff 用 Bernoulli‑Diffusion 生成多样化的伪造定位图；⑤ AMR 引入零外部数据的两阶段学习提升时序检索；⑥ 通过对深度估计指标的扰动分析提出基于相对法向的新度量；⑦ ITTO 为动态点追踪提供真实运动、遮挡的挑战集；⑧ Extreme‑Views 过滤器为 OOD 相机姿态下的 3DGS 渲染提供实时质量保证；⑨ FIBAR 展示基于 IIR 与高斯滤波的事件相机图像重建；⑩ STAR‑64K 与 STAR 框架提供多模态关系知识图的推理基准，证明小模型也能超越 GPT‑4o；⑪ ChatGPT‑4o 在肺炎 X‑ray 零样本分类仅 74% 准确，说明通用 VLM 在医学诊断上仍受限；⑫ “Modal aphasia” 揭示统一多模态模型在视觉记忆→文字表达上的系统性缺失；⑬ SCoPE VLM 用 Scroll‑Chain 机制实现文档长上下文的高效导航。 |

---

## 二、详细论文分组与核心贡献

### 1. 跨模态大语言模型（MLLM）安全、鲁棒与效能提升  

| 编号 | 题目 | 方法概述 | 任务 / 数据 | 关键实验结果 |
|------|------|----------|------------|--------------|
| **4** | *PruneHal* | 训练‑免费 KV‑Cache 自适应剪枝，减少冗余视觉 token，以提升注意力集中度并抑制 hallucination。 | 多模态 LLM（4 种）+ 多个 hallucination 评测基准 | 在全部基准上显著降低 hallucination，几乎无额外推理成本，兼容各种解码策略。 |
| **14** | *D2D* | 将检测器 logits 通过自定义激活函数转为软二值指标，使非可微的检测模型可在 T2I 扩散过程中充当可微分 critic，提升数字计数准确度。 | SDXL‑Turbo、SD‑Turbo、Pixart‑DMD 四大生成模型 + 四种计数基准 | 在 400‑prompt 低密度基准上计数准确率提升 13.7%，整体图像质量几乎无损失。 |
| **17** | *Unified Reinforcement and Imitation Learning (RIL)* | 将强化学习与基于 LLM discriminator 的对抗模仿学习结合，对小型 VLM 进行教师‑学生蒸馏；学生模型仅更新自身权重，保持轻量。 | 多个 V‑L 基准（VQAv2、COCO‑Cap 等） | 小模型在多项指标上接近闭源最先进模型，部分任务超越。 |
| **23** | *DaMo* | 通过可学习的数据混合预测网络（Data Mixture Optimizer）预测不同任务数据比例的下游性能，实现最优混合；配套 PhoneAgentBench（1235 条 QA）评测移动端多模态任务。 | 多模态手机任务（OCR、感知、推理等） | 在 PhoneAgentBench 上比传统混合策略提升 3.38%，在 BFCL‑v3、MME‑Reasoning 等公开基准上整体提升 2.57%–12.47%。 |
| **41** | *α‑Cloak* | 利用视频 RGBA 的 alpha 通道进行无模型、无盒子攻击；将
