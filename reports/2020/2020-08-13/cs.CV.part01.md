# 2020-08-13 · cs.CV · Part 1/1

> 论文数：47 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2020‑08‑13 cs.CV（计算机视觉）每日研究动态报告  

**全文概览**  
本日 arXiv 共收录 **47 篇** 计算机视觉论文，题材覆盖 **少样本学习、对比自监督、长尾检测、跨域适配、多模态感知、医学影像、对抗鲁棒、网络结构搜索、视频理解、可解释人工智能、主动学习、数据集构建** 等十余个前沿方向。以下报告把同一研究主题下的工作先行归类，先概括该方向的共性挑战与主要技术路线，再逐篇阐述每篇论文的核心贡献、实验对象与亮点，力求让非专业读者也能把握每项技术的意义与潜在应用。

---

## Ⅰ. 热点方向概览

| 方向 | 关键挑战 | 主流技术思路 | 本日代表性工作 |
|------|----------|--------------|----------------|
| **少样本 / Few‑shot 与自监督** | 标注成本极高、数据分布常随时间漂移 | Few‑shot 元学习、对比学习、多头不变/可变特征空间、视频速率预测 | [1]、[4]、[9]、[14]、[29]、[45] |
| **大规模与专用数据集** | 现有数据集类别覆盖不足、真实场景缺失 | 大规模标注、层次标签、跨模态/动态标签 | ISIA Food‑500 ([2])、DFEW ([32])、Bird‑3D 数据集 ([46])、SkeletonNet 数据集 ([19]) |
| **长尾/大词汇检测** | 类别分布不均、噪声 logits、对小位移敏感 | 分类树/森林、重采样、噪声抑制、对象提议通用性 | Forest R‑CNN ([6])、Object‑Proposal Generalization ([8])、Shift Equivariance ([26]) |
| **跨域适配 & 迁移学习** | 域间分布差异、缺少标签、拓扑结构保持 | NAS 设计、对抗特征对齐、图卷积、顺序特征选择 | NASDA ([9])、Cross‑Domain Pose ([13])、Adversarial Knowledge Transfer ([21]) |
| **多模态感知 & 自动驾驶** | 多摄像头标定误差、城市 GPS 屏蔽、实时规划需求 | 视角投票、Lift‑Splat‑Shoot、端到端感知‑规划、仿真代替传感器 | Visual Localization ([7])、Lift‑Splat‑Shoot ([11])、DSDNet ([40])、安全仿真 ([37]) |
| **医学影像/生物识别** | 隐私保护、低质量图像、细粒度病变定位 | 稀疏编码‑决策树、Explainable AI、弱监督、图模型 | ScD2TE ([3])、ExplAIn ([16])、Caricature Blendshape ([12])、BioMetricNet ([38]) |
| **对抗鲁棒 & 语义过滤** | 对手攻击、滤波失真、模型不确定性 | MixUp‑特征绑定、语义对抗滤波、模型级梯度特征 | Feature‑Binding MixUp ([5])、Semantically Adversarial Filters ([42])、Novelty Detection via Gradients ([43]) |
| **新颖网络结构 / 搜索** | 手工网络不一定最优、计算资源受限 | 可微 NAS、图神经网络、层次迭代、残差‑GAN 简化 | NASDA ([9])、LGNN ([31])、DF‑GAN ([30])、Powers of Layers ([22]) |
| **视频理解 & 动作质量评估** | 时序信息稀缺、长视频标注困难 | 时间维度增强、速率预测、动态‑静态混合注意力 | Temporal Data Augmentation ([14])、Pace Prediction ([29])、ACTION‑NET ([35]) |
| **可解释性与主动学习** | AI 透明度、标注成本、模型可信度 | 上下文多样性、可视化相似度解释、经验影响实验 | Contextual Diversity AL ([15])、ExplAIn ([16])、Towards Visual Explanation ([39]) |
| **系统层面的安全/可靠性评估** | 传感器失效、操作员信任、训练经验差异 | 失效模式库、风险度量、人工经验量化 | Camera Failure Library ([34])、Human Skill Impact ([36]) |

---

## Ⅱ. 代表性工作深度拆解  

### 1. 少样本学习与自监督进阶  

| 论文 | 核心贡献 | 方法要点 | 任务/实验 | 亮点 |
|------|----------|----------|-----------|------|
| **[1] Few shot clustering for indoor occupancy detection** | 将 **few‑shot 学习** 与 **在线聚类** 结合，实现**低功耗电池‑免费摄像头** 的占用检测 | - 用少量标注图像快速初始化模型<br>- 通过聚类持续适应光照、噪声等环境变化 | 真实家庭流媒体、标准 benchmark 数据集 | 首次在 **极低质量、隐私保护** 图像上实现可部署占用检测，证明硬件‑算法协同的低成本可行性 |
| **[4] What Should Not Be Contrastive in Contrastive Learning** | 传统对比学习隐式假设“所有增广都应当不
