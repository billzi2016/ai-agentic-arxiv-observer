# 2025-07-02 · cs.CV · Part 1/1

> 论文数：92 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑07‑02 cs.CV 当日研究动态报告  
（共 92 篇论文，按研究主题聚类、先概览共性再逐篇阐释核心贡献）

---

## 一、热点主题概览  

| 主题 | 代表性论文 | 核心创新点 |
|------|------------|------------|
| **多模态医学影像分割与缺失模态容错** | 1、17、62、63、65 | 用 **Holder divergence / Mutual‑Information**、**多实例学习（MIL）**、**自监督 Vision‑Transformer（MAE）**、**自监督 SAR 预训练** 以及对 **ViT 表征语义性** 的系统评估，显著提升在模态缺失或噪声干扰下的分割鲁棒性。 |
| **AI‑生成视频/图像评估与解释** | 2、29、83 | 通过 **AIGVE‑MACS**、**AVC‑DPO** 引入 **多维度语言评论** 与 **人类偏好对齐**；对 **GPT‑4o、Gemini 等多模态大模型** 在传统 CV 任务上的基准化评测，提供了“分数+解释”双向评价范式。 |
| **扩散模型在图像恢复/合成中的新方向** | 4、6、20、21、25、40、43、48、64 | **频域‑Diffusion**、**Chrome‑ball Inpainting**、**水印‑DiffMark**、**Representation‑Entanglement (REG)**、**DiT‑SketchColour**、**DepthSync**、**DepthAnything‑AC**、**DisCon** 等，围绕 **频谱‑/相位‑校正**、**多帧/多曝光融合**、**条件‑连续token** 等技术，突破了传统扩散模型在 **去雾、光照估计、文档去阴影、鲁棒水印、长序列深度** 等任务中的性能瓶颈。 |
| **Transformer / Mamba 系列高效架构** | 5、10、13、19、27、32、36、49、52、55、58、84 | 提出 **KT‑Adapter（知识Token）**、**LTDR（长尾路由）**、**GTTA（广义测试时增强）**、**Gradient‑Short‑Circuit（OOD 检测）**、**Active‑Control‑Points Pose Tracking**、**SPoT（子像素 Token）**、**TrackingMiM（Mamba‑in‑Mamba）**、**SAILViT（渐进特征细化）**、**AdaGCD（自适应 Slot）**、**When‑Pruning‑Helps**、**LPD（并行自回归）**，系统性地针对 **计算效率、长尾分布、跨模态对齐、稀疏/子像素 token** 进行改进，展示了在 **大模型、实时跟踪、少样本推理** 等场景中的明显优势。 |
| **几何感知与人体/运动分析** | 7、15、34、46、59、68、69、70、71、72、73、79、86 | **基于物理约束的地面反作用力估计**、**身份泄漏消除的Talking‑Head生成**、**Mamba‑驱动的边界先验（SAM‑MaGuP）**、**人‑对象接触预测（P3HOT）**、**异常分割（OoDDINO）**、**长尾轨迹预测（AMD）**、**多视角高光谱重建（MI‑HSR）**、**极轻量化图像增强 MobileIE**、**动态对象发现（DTST）**、**终身行人再识别（SPRED）**、**多段视频生成（CI‑VID）**、**水下度量深度估计**，形成了从 **运动捕捉 → 细粒度姿态 → 多模态交互 → 长时序生成** 的完整技术链。 |
| **自动驾驶感知与地图构建** | 12、14、16、22、28、31、44、45、50、57、60、66、77、81、84 | 包括 **混合 HD‑Map（标准‑定义地图）**、**点云快速配准 TurboReg**、**多模态鲁棒 HD‑Map 融合**、**异常检测协同（OO‑DINO）**、**全局‑局部并行自回归**、**系统级后门安全（SoK）**、**感知‑语义压缩编码（POLC）**、**线性注意力 LASAD**、**弱监督 CRF‑松弛（Soft Self‑labeling）**、**交互动力学（HOI‑Dyn）**、**多尺度对抗迁移（SGP）**、**工业级图像定制（IC‑Custom）**、**短视频大模型（Kwai Keye‑VL）**、**并行解码 LPD**，体现了 **感知‑推理‑鲁棒‑安全‑效率** 四大驱动因素在真实车路场景中的迭代升级。 |
| **农业、生态与环境遥感** | 3、30、31、32、38、39、41、47、53、54、58、60、71、78、89 | **除草/杂草 Mapping 系统综述**、**作物害虫分类综述**、**基于事件相机的噪声过滤**、**传统‑深度学习树冠检测融合**、**文档阴影去除（DocShaDiffusion）**、**自动曝光‑white‑balance 学习**、**大规模 3D‑NeRF 卫星观测（Snake‑NeRF）**、**图像目标导航的策略与瓶颈**、**3D 表情识别（FACET‑VLM）**、**ViT 剪枝可解释性**、**3D 动作生成（HOI‑Dyn）**、**实时移动端图像增强 MobileIE**、**事件驱动 MLP（evMLP）**、**医学图像 HOG vs TDA 对比**，整体呈现 **传感‑大模型‑跨模态‑端到端** 的趋势。  

---

## 二、主题细分与代表性工作（按论文编号顺序）

### 1. 多模态医学影像分割与缺失模态容错  

| 号 | 论文 | 任务 | 创新方法 | 数据/实验 |
|----|------|------|----------|-----------|
| **1** | **Robust Brain Tumor Segmentation with Incomplete MRI Modalities Using Hölder Divergence and Mutual Information-Enhanced Knowledge Transfer** | 脑肿瘤分割（缺少部分 MRI 序列） | - **Holder Divergence** 量化预测‑标签差异  <br> - **Mutual‑Information** 损失保留模态特征  <br> - **单模态并行处理框架** 能动态调整网络参数 | BraTS 2018/2020，缺失模态实验显示显著优于已有缺失模态方法 |
| **17** | **Medical‑Knowledge Driven Multiple Instance Learning for Classifying Severe Abdominal Anomalies on Prenatal Ultrasound** | 产前超声胎儿腹部异常分类（案例级） | - **Mixture‑of‑Attention‑Experts (MoAE)** 对不同平面自适应加权 <br> - **Medical‑Knowledge‑Driven Feature Selection (MFS)** 实现医学知识和自监督的 token 选择 <br> - **Prompt‑based Prototype Learning (PPL)** 用于原型增强 | 2 419 例、24 748 张超声图，9 类异常；在各项指标上领先同类 |
| **62** | **Calibrated Self‑supervised Vision Transformers Improve Intracranial Arterial Calcification Segmentation from Clinical CT Head Scans** | CT‑IAC（颅内动脉钙化）分割 | - **MAE‑预训练 + 低补丁大小** 提升局部细节捕获 <br> - **插值上采样+卷积** 替代转置卷积避免伪影 <br> - **校准层** 消除分布偏移 | IST‑3 大规模临床试验数据；Dice 提升 3.2%，对厚切 CT 更稳健 |
| **63** | **SSL4SAR: Self‑Supervised Learning for Glacier Calving Front Extraction from SAR Imagery** | SAR 冰川前缘提取 | - **双模态 (Sentinel‑1/2) SSL 预训练** <br> - **Swin+CNN 混合解码器** <br> - **多视角融合** | CaFFe 基准指标误差 293 m（比前最佳 67 m），ensemble 75 m，接近人工 38 m |
| **65** | **Are Vision Transformer Representations Semantically Meaningful? A Case Study in Medical Imaging** | 医学图像 ViT 表征语义性评估 | - **投影梯度算法** 检测语义不一致 <br> - 实验证明 **细微扰动导致表征大幅变**，跨类表征相近 | 证明 ViT 在医学分类中存在“语义空洞”，提醒后续安全部署需谨慎 |

> **共性**：均围绕 **“缺失或噪声模态下的鲁棒特征学习”**，采用 **自监督、知识蒸馏或信息论损失** 来提升模型对不完整医学数据的适应性。  
> **差异**：① 1 侧重 **跨模态（MRI）衔接**；② 17 通过 **MIL 框架** 把案例级标签映射到帧级特征；③ 62 强调 **大规模 MAE 预训练的 Patch‑size 设计**；④ 63 将 **自监督迁移到 SAR**；⑤ 65 提供 **诊断性分析** 而非新模型。

---

### 2. AI 生成内容的评估与对齐  

| 号 | 论文 | 任务 | 创新方式 |
|----|------|------|----------|
| **2** | **AIGVE‑MACS: Unified Multi‑Aspect Commenting and Scoring Model for AI‑Generated Video Evaluation** | AI 生成视频质量评估（分数 + 自然语言评论） | - 构建 **AIGVE‑BENCH 2**（2 500 段视频、22 500 条评论） <br> - **Vision‑Language Model + token‑wise weighted loss** <br> - **动态帧抽样** 提升与人类评审一致性 <br> - **多代理反馈循环** 将评估结果用于生成模型改进（提升 53.5%） |
| **29** | **AVC‑DPO: Aligned Video Captioning via Direct Preference Optimization** | 视频字幕（符合人类偏好） | - **Direct Preference Optimization** 直接在同一模型上进行 Preference‑aware 微调 <br> - 设计 **时间‑空间两类 Prompt** 引导模型关注关键动态与空间信息 | 在 LOVE@CVPR’25 视频详细字幕赛中夺冠（VDCSCORE） |
| **83** | **How Well Does GPT‑4o Understand Vision? Evaluating Multimodal Foundation Models on Standard Computer Vision Tasks** | 多模态大模型通用 CV 能力基准 | - 将 **Segmentation / Detection / Depth** 等任务统一转化为 **文本 Prompt → API** 形式 <br> - 系统对 **GPT‑4o、Gemini‑1.5‑Pro、Claude‑3.5‑Sonnet、Qwen2‑VL** 等进行对齐评估 | 结论：多模态模型仍落后专用 CV 模型，但在 **语义任务** 表现相对更好，提示后续需强化 **几何推理** 与 **prompt 稳定性** |

> **共性**：均关注 **“可解释、对齐、人与模型的交互闭环”**，从 **大规模标注基准**
