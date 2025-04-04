# 2025-03-31 · cs.HC · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

**2025‑03‑31 cs.HC（Human‑Computer Interaction）每日研究动态报告**  
（共 15 篇论文）  

---

## 一、整体热点概览

| 主题 | 论文数量 | 关键技术/概念 |
|------|----------|--------------|
| **AI‑赋能的交互设计与可视化** | 4 | 大语言模型（LLM）辅助绘图、眼动预测模型、视觉注意‑驱动的多模态 LLM、可视化评估框架 |
| **人‑机协同决策与信任** | 4 | 生成式 AI 对专家认知的支持、逆向算法厌恶、数字孪生‑人协作框架、远程操作中心状态机 |
| **情感调节、心理健康与行为改变** | 4 | 数字 Nudges、语音特征客观测评、AI‑增强日记、合作体感游戏（Exergame） |
| **AI 在娱乐/游戏中的交互创新** | 1 | 生成式 AI 驱动的“神造”游戏 |
| **AI 辅助的临床风险预测** | 1 | 大规模多中心 XGBoost 风险模型（MySurgeryRisk） |

> **趋势判断**：  
> 1. **AI 生成与人类专家的协同** 正在从“工具”向“合作伙伴”转变，研究重点从单纯的自动化走向**保留人类主导、提升人类认知**的设计原则。  
> 2. **眼动/注意信息的融合** 成为降低多模态大模型计算成本的关键思路，**GazeLLM** 和 **scanpath 预测模型** 展示了把人类自然注意信号转化为模型输入的可行路径。  
> 3. **情感与心理层面的干预** 越来越依赖**可解释、可量化的界面手段**（如情绪 Nudges、语音分析、AI‑augmentation），说明 HCI 正向健康/行为科学深度跨界。  
> 4. **工业/公共空间 HCI** 正在探索“机器人家具”“数字孪生＋人”两大方向，以提升安全性、可操作性和协作效率。  

---

## 二、代表性工作细分与核心贡献

### 1. AI‑赋能的交互设计与可视化  

| 编号 | 论文标题 | 核心贡献 | 关键方法/数据 | 实验/评估 |
|------|----------|----------|----------------|-----------|
| **[1]** | **IntelliCircos**: A Data‑driven and AI‑powered Authoring Tool for Circos Plots | • 首个面向 **Circos**（基因组环形可视化）的大语言模型（LLM）辅助设计系统。<br>• 构建 **4396 例 Circos** 图的标注数据集，提炼 **track 组合模式**。<br>• 系统在 UI 中实时提供“设计建议 + 配置参考”。 | • 使用 **LLM**（ChatGPT/GPT‑4 类）进行 **自然语言 → 可视化配置** 的映射。<br>• 数据集公开，包含图像、标注、代码配置三要素。 | • 8 位生物信息学分析师的 **用户研究**：任务完成时间缩短、满意度提升，证明工具的 **可用性** 与 **效率**。 |
| **[5]** | A Comparative Study of Scanpath Models in Graph‑Based Visualization | • 首次在 **数字取证** 场景下对 **DeepGaze、UMSS、Gazeformer** 三类眼动预测模型进行系统对标。<br>• 揭示 **问题复杂度** 与 **图节点数** 对模型预测误差的交互影响。 | • 收集 **40 名受试者** 的 Eye‑tracking 数据，执行 **图形分析任务**（不同难度）。<br>• 计算 **路径相似度、漏检率、注视时间** 等指标。 | • **DeepGaze** 在低复杂度任务上表现最佳，**Gazeformer** 对大规模图更稳健。结果为 InfoVis 设计提供 **模型选型指南**。 |
| **[9]** | GazeLLM: Multimodal LLMs incorporating Human Visual Attention | • 将 **眼动信息** 软嵌入 **第一人称视频** 的多模态 LLM 输入流，显著压缩视频像素量（降至 1/10）。<br>• 通过 **视线聚焦子区域** 替代全帧处理，实现 **等效或更佳的任务理解**。 | • 采用 **region‑based decomposi­tion**：先用 eye‑tracker 标记关注区域 → 只对这些子图送入 MLLM。<br>• 兼容现有 **GPT‑4V、Flamingo** 等多模态架构。 | • 在 **人类活动识别** 与 **技能转移** 两个基准上验证：准确率提升 3%~5%，GPU 显存使用下降约 70%。 |
| **[13]** | Translating Multimodal AI into Real‑World Inspection: TEMAI Evaluation Framework | • 将 **Translational Research** 思路迁移到 **工业检验**，提出 **TEMAI** 框架（Capability‑Adoption‑Utility 三维评估）。<br>• 引入 **Value Density Coefficient** 量化价值实现密度。 | • 框架包括 **技术可行性测评**、**组织准备度调查**、**价值实现路径图**。<br>• 实际部署在 **零售** 与 **光伏** 检查两条产业链。 | • 两案例在 **Capability** 降低率相近（≈12%），但 **Utility** 差异显著（零售 0.68 vs 光伏 0.42），验证 **Adoption** 为关键瓶颈。 |

**共性总结**  
- **数据驱动**：均依赖大规模标注数据集（Circos 图、Eye‑tracking、行业检验样本）来训练/评估模型。  
- **“人‑机协同”**：通过把 **人类注意**（眼动）或 **领域规则**（Circos 轨道模式）注入 AI，既提升模型效率，又保留人类直观性。  
- **评估方式**：结合 **定量指标**（AUROC、路径相似度、显存占用）与 **用户/现场研究**，强调实用性。

---

### 2. 人‑机协同决策、信任与操作框架  

| 编号 | 论文标题 | 核心贡献 | 关键方法/概念 | 实验/评估 |
|------|----------|----------|----------------|-----------|
| **[7]** | Augmenting Expert Cognition in the Age of Generative AI | • 通过 **两类文档工作**（学术综述、商业文档）揭示专家在 **信息获取** 与 **复杂合成** 环节的 **AI 委派偏好**。<br>• 提出 **“选择性委派 + 元认知校准”** 设计原则。 | • 实证调研 + 任务实验（专家 vs. 初学者）。<br>• 设计 **AI‑assist** 界面，允许用户标记 **“委派” 与 “保留”** 步骤。 | • 专家更倾向于让 AI 完成 **信息检索/粗过滤**，但在 **论点构建、解释** 上坚持人工掌控。 |
| **[11]** | Human aversion? Do AI Agents Judge Identity More Harshly Than Performance | • 揭示 **逆向算法厌恶**：LLM‑驱动的 AI 代理对 **人类预测** 的惩罚力度大于对 **算法预测**。<br>• 分析 **身份披露** 与 **人类顺序**（第二位）对偏差的放大效应。 | • 构建 **控制实验**：预测任务 → 人类+AI 双输入 → LLM 决策层输出权重。<br>• 变量：身份信息显露、位置（first/second）。 | • 结果显示：当 **人类身份被标注且置后** 时，AI 对人类错误的 **惩罚系数** 增至 1.7 倍。 |
| **[10]** | Digital Twins in Biopharmaceutical Manufacturing: Review & Collaborative Intelligence | • 系统评估 **数字孪生** 在 **生物制药** 生产中的 **人‑机交互缺失**。<br>• 提出 **Collaborative Intelligence 框架**：强调 **透明度、信任、交互式培训**。 | • 框架包括 **交互式可视化仪表盘**、**操作员‑孪生对话模型**、**情境模拟训练**。 | • 文献综述 + 案例分析（无实地实验），提出 **六项设计准则**（如“可解释的异常提示”）。 |
| **[6]** | Control Center Framework for Teleoperation Support of Automated Vehicles | • 为 **自动驾驶车队远程操作** 搭建 **任务层次化框架**，划分 **Remote Operator** 与 **Fleet Manager** 两类角色。<br>• 通过 **状态机** 描述 **车辆脱离自动模式** 时的 **远程介入流程**。 | • 采集文献中 **远程操作需求**，归纳为 **30+ 任务**。<br>• 建立 **状态转移图**（10 种车辆状态、对应操作）。 | • 框架已在 **模拟平台** 中实现，准备在 **公共道路实车** 上验证。 |

**共性总结**  
- **权重与信任机制**：两篇聚焦 **AI 对人类输入的加权**（[11]）与 **专家对 AI 的选择性使用**（[7]），都指出 **透明的权重说明** 与 **可控的委派界面** 是提升协同的关键。  
- **角色分离与流程建模**：在 **自动驾驶** 与 **数字孪生** 场景中，**角色职责明确化**（Remote Operator / Fleet Manager / Operator‑Twin 对话）以及 **状态机/工作流图** 成为实现安全人‑机交互的标准工具。  
- **跨领域迁移**：从 **制造** 到 **交通** 再到 **文档工作**，都在探索 **“AI 作为助理而非裁判”** 的设计哲学。  

---

### 3. 情感调节、心理健康与行为改变  

| 编号 | 论文标题 | 核心贡献 | 方法/测量 | 实验/结果 |
|------|----------|----------|----------|-----------|
| **[2]** | Digital Nudges Using Emotion Regulation to Reduce Online Disinformation Sharing | • 首次将 **情绪调节（Emotion Regulation）** 作为 **数字 Nudges** 的核心，针对 **愤怒驱动的错误传播**。<br>• 设计 **分散注意（Distraction）** 与 **视角转化（Perspective‑taking）** 两类 nudges。 | • Nudges 通过 UI 弹窗展示 “情绪信息 + 调节提示”。<br>• 对照组使用 **平台功能类 nudges**（如 “是否确认分享？”）。 | • 所有 nudges 显著降低分享意图，其中 **Distraction** 效果最佳（p < 0.01）。 |
| **[3]** | Measuring User Experience Through Speech Analysis: Insights from HCI Interviews | • 将 **声学特征（RMS、ZCR、jitter、shimmer）** 与 **社交特征（活跃度、参与度）** 用于 **客观 UX 评估**。<br>• 证明这些特征在 **正向 vs 中性** 体验间有统计显著差异。 | • 采集 **40 位受访者** 的访谈音频，利用 **开源声学库** 进行特征提取。<br>• 采用 **t‑test / ANOVA** 检验差异。 | • RMS、jitter 在正向体验组显著更高；社交特征（如 pause‑frequency）在正向组更活跃。 |
| **[4]** | Resonance: Drawing from Memories to Imagine Positive Futures through AI‑Augmented Journaling | • 基于 **用户过去记忆** 生成 **面向行动的未来建议**，并配以 “想象执行” 引导。<br>• 通过 **两周随机对照实验**（N=55）验证对 **抑郁（PHQ‑8）** 与 **每日正向情感** 的提升。 | • AI 使用 **检索增强生成（RAG）** 结合用户记忆库生成建议。<br>• 记录 **建议个性化、创新度、记忆关联度** 的主观评分。 | • PHQ‑8 平均下降 2.8 分（p < 0.001），正向情感提升 0.4 分/天（p < 0.01）。<br>• **个人化 + 新颖性** + **记忆引用** 三因素显著提升效果。 |
| **[8]** | From Solo to Social: Exploring the Dynamics of Player Cooperation in a Co‑located Cooperative Exergame | • 设计 **三种合作模式**（Free、Coupled、Concurrent）并在 **同屏体感游戏** 中进行对比。<br>• 评估 **社交体验、动机、运动表现**。 | • 实验 N=24（within‑participant），收集 **问卷、行为日志、运动数据**。<br>• 采用 **混合方法**（定量 + 主题分析）。 | • **Cooperative** 模式提升 **团队认同感** 与 **相关性**（p < 0.05），并带来略高的运动强度。<br>• 定性
