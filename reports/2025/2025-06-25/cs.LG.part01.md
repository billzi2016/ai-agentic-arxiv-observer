# 2025-06-25 · cs.LG · Part 1/1

> 论文数：77 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2025‑06‑25 cs.LG 当日研究动态报告  

**报告概览**  
本报告基于 2025‑06‑25 当日 cs.LG 分类下的 77 篇论文（标题 + 摘要），对主要研究热点、代表性工作、技术创新以及出现的趋势进行系统梳理。为便于阅读，报告分为若干主题板块，每个板块先给出共性概括，再逐篇指出各论文的具体贡献、方法特色、实验设置及应用场景。文中所有模型、数据集、方法名均保持原英文形式，保证信息的完整与可追溯性。

---

## 1. 关键热点方向概览  

| 主题 | 涉及篇数 | 研究核心 | 主要应用/任务 |
|------|----------|----------|----------------|
| **工业预测维护与可靠性 AI** | 1、4、13、18、38、69 | 预测维修（PdM）、燃料湿度、长时序功耗合成、熔池模拟、过程稳定化 | 工业设备寿命预测、野火风险、能源消费合成、激光熔融、温度控制 |
| **边缘推理弹性与模型压缩** | 2、7、22、25、27、31、45、59、67 | 多层集成学习、双稀疏、SVD 保护、无负采样自监督、轻量化 P2P、LoRA 放置、GPU kernel 预测 | 边缘 AI、LLM 部署、图学习、资源受限设备 |
| **多模态/遥感大模型与基准** | 3、4、18、23、26、33、54 | 农业专家对话、燃料湿度地图、作物病害、iEEG 基础模型、像素级 EO 表征、通用多模态学习、材料科学 FM | 农业决策、野火监测、医学信号、遥感分析、材料发现 |
| **因果结构与系统方程发现** | 5、6、21、43、44 | LTI‑DAE 因果发现、因果 PDE、Granger 因果、Hamiltonian 符号学习、闭环学习 | 动态系统建模、气候/肿瘤/海洋 PDE、时序因果推断 |
| **LLM 安全、归因与压缩** | 8、12、16、55、56、66 | 零样本归属、量化安全补丁、QR 解码、动态权重迁移、低精度训练不稳定、LoRA 记忆削弱 | 代码生成归属、模型安全、符号解码、解释性、训练稳健 |
| **联邦学习、知识蒸馏与隐私** | 11、15、29、34、35、46、48、57、64 | 双向蒸馏、通用专家蒸馏、非均衡数据蒸馏、批大小协同优化、代币激励、加密数据共享、梯度泄露检测、时序生成模型、资源分配 | 跨机构模型协同、隐私保护、工业 IoT、能源通信 |
| **图神经网络 & OOD / 链路预测** | 10、25、41、42、63、70 | 方向链接、谱自监督、图 Transformer OOD、核化图索引、分布式链路训练、工业碳排放图学习 | 推荐系统、图搜索、分布式训练、碳排放预测 |
| **强化学习 / 资源调度** | 17、28、36、64、65 | 双重探索模仿学习、未来 OPE、非对称 REINFORCE、雷达/通信时分配 | Atari/MuJoCo、推荐系统、认知雷达 |
| **时序预测、数字孪生 & 能源** | 13、30、37、70、71 | 长时序功耗合成、残差 Hessian 采样、工业 NILM、变分数字孪生、油井异常 | 能耗合成、数值求解、能耗分解、数字孪生、油井事件检测 |
| **模型解释、对抗检测、辩证推理** | 14、55、58、62、68、74、75 | 参数争论集成、动态权重 graft、随机参数分解、层级冲击检测、类忘记重新加权、二元网络验证、记忆体 Transformer | 解释性、对抗检测、模型忘记、可验证 AI |
| **工具链、自动化与系统化** | 30、51、52、59、67、76、77 | 二阶残差采样、树式扩散采样、LID 正确性、GPU kernel 科学家、LLM 性能预测、无监督 POI 聚类、概念建模 | 优化工具、采样理论、性能预测、城市空间学习 |

> **总体趋势**  
1. **跨模态大模型向真实行业任务迁移**（MIRAGE、LFMC、TESSERA、MVPA、V‑DT）体现了“从 benchmark 到生产”的跃迁。  
2. **弹性与资源感知的模型架构**（MEL、DuoGPT、DipSVD、Hellsemble、ARG‑Ensemble）在资源受限环境和多模型共存场景中日益重要。  
3. **因果结构与可解释 AI 融合**（PoV、Causal Operator Discovery、Emergent Granger、H‑FEX、Dynamic Weight Grafting）标志着从“黑盒”到“可解释/可因果”转变。  
4. **联邦学习向“数据‑free、加密、去中心化”进化**（FedBKD、FedEDS、P4、KDIA、Client Clustering）表明隐私与异构性的双重挑战正在被系统性解决。  
5. **LLM 量化/安全/记忆研究保持高速**（Q‑resafe、Anubis、LoRA‑related works）随着大模型部署实用化，安全与效率的平衡成为核心议题。  

下面按主题逐篇展开。

---

## 2. 预测维护与工业 AI  

### 2.1 综述 – 预测维护方法对比  
**[1] A Survey of Predictive Maintenance Methods**  
- **核心贡献**：系统梳理 **分类** 与 **回归** 两大 PdM 方向；通过文献计量分析揭示 RUL 估计（回归） vs 故障概率区间（分类）的优势与局限。  
- **技术要点**：指出数据不平衡、高维特征空间、混合模型（classification + regression）与 AI‑enabled prognostic 系统是未来重点。  
- **实验/评估**：无新实验，仅对公开数据集、benchmark 平台提出需求。  

### 2.2 多源遥感 LFMC 地图  
**[4] High‑Resolution Live Fuel Moisture Content (LFMC) Maps**  
- 使用 **pretrained multimodal earth‑observation model** 生成 **wall‑to‑wall** LFMC 大幅提升（RMSE 降低 20%），对比传统随机初始化模型。  
- **数据**：美国多地区公开卫星数据；**实验**：Eaton、Palisades 两个火灾热点验证。  

### 2.3 长时序能源消费合成  
**[13] Time‑series surrogates from energy consumers**  
- 对 **WGAN、DDPM、HMM、MABF** 四种生成模型进行 **系统对比**，使用德国 15 min 住宅用电数据。  
- 关注 **长期依赖、概率转移** 的保持，兼顾 **隐私匿名化**。  

### 2.4 农业作物病害迁移学习  
**[18] Comparative Analysis of Deep Learning Models for Crop Disease Detection**  
- **模型**：EfficientNet、ResNet101、MobileNetV2、定制 CNN；最高验证准确率 95.76%。  
- 任务：在资源受限农村环境中进行 **迁移学习**，验证了 **模型轻量化 + 迁移** 的可行性。  

### 2.5 激光粉床熔融（LPBF）过程的物理‑AI 框架  
**[38] Physics‑Informed Machine Learning Regulated by Finite Element Analysis**  
- **FEA‑PINN** 双向耦合：在 PINN 中引入相变、Marangoni、自然对流；在推理时通过 **校正 FEA** 防止误差漂移。  
- **实验**：单轨道扫描基准，精度接近全 FEA，计算成本显著降低。  

### 2.6 过程控制与时序稳定化  
**[69] Stabilization of industrial processes with time series machine learning**  
- 提出 **oracle predictor + optimizer** 双网络管线，将 **点式优化** 替换为 **端到端神经优化**，在温度控制实验中提升 3 倍。  

---

## 3. 边缘推理弹性与模型压缩  

### 3.1 多层集成学习（MEL）  
**[2] MEL: Multi‑level Ensemble Learning**  
- 训练 **多轻量备份模型**，通过 **多目标优化**（准确率 + 多样性）实现 **40%** 原模型体积、95.6% 故障情况下的集成准确率。  
- 评估覆盖 **视觉、语言、音频** 数据集，证明 **边缘容错** 与 **部署灵活性**。  

### 3.2 双稀疏（DuoGPT）  
**[7] DuoGPT: Training‑free Dual Sparsity**  
- 将 **运行时激活稀疏** 映射为 **结构化权重稀疏**，结合 **OBC** 校准与 **输出残差** 修正。  
- 在 **LLaMA‑2/3** 上实现 **1.39×** 等速加速且 **最高 9.17%** 绝对精度提升。  

### 3.3 受保护的 SVD 压缩（DipSVD）  
**[22] DipSVD**  
- 引入 **局部**（通道加权数据白化）与 **全局**（层级重要度分配）两级重要度保护，显著提升高压缩比下的性能。  
- 在多个 LLM 基准上均优于传统 SVD 方法。  

### 3.4 自监督图学习（LaplaceGNN）  
**[25] LaplaceGNN**  
- **谱引导** 的自监督框架，无负样本、无需手工增强，利用 **拉普拉斯中心性** 预计算的光谱信号进行 **正对齐**。  
- 实验显示在多种图基准上超越 **对比学习** 方法，且 **线性** 复杂度适合资源受限设备。  

### 3.5 轻量化 P2P 学习（P4）  
**[27] Client Clustering Meets Knowledge Sharing**  
- 针对 **IoT** 场景的 **差分隐私蒸馏** 与 **轻量化对等学习**，在 **恶意客户端比例 ≤30%** 时仍保持 5‑30% 准确率提升。  

### 3.6 LoRA 放置（PLoP）  
**[45] PLoP**  
- 基于 **理论梯度分析** 自动识别对 **LoRA** 最有贡献的模块（Query/Key vs MLP），在 **监督微调** 与 **RL reasoning** 两类任务上均取得 **稳健** 改进。  

### 3.7 GPU Kernel 优化框架（GPU Kernel Scientist）  
**[59] GPU Kernel Scientist**  
- 使用 LLM 驱动的 **进化式代码改写** + **黑盒性能反馈**，在 **AMD MI300** 上实现 **显著** 的性能提升，展示 LLM 在 **系统层面** 自动化的潜力。  

### 3.8 LLM 性能预测（Omniwise）  
**[67] Omniwise**  
- 将 **LLM** 微调至 **GPU kernel 预测**（带宽、缓存命中、GFLOPs 等），在 **AMD MI250/MI300X** 上 90% 预测误差 <10%。  
- 提供 VS Code 插件与在线服务，面向 **开发者** 的即时性能评估。  

---

## 4. 多模态与遥感大模型  

### 4.1 农业专家对话基准（MIRAGE）  
**[3] MIRAGE**  
- **35k** 条真实问答 + 图像，涵盖 **7k+** 植物、害虫、疾病实体；提供 **长文本生成、图文推理、澄清策略** 三大评估维度。  
- 强调 **开放‑world、稀有实体、主动交互**，填补了现有多模态对话基准的空白。  

### 4.2 LFMC 高分辨率映射（已见 2.2）  

### 4.3 iEEG 基础模型（MVPA / MVPFormer）  
**[23] A foundation model with multi‑variate parallel attention**  
- 提出 **MVPA**（内容‑时间‑空间三路并行注意），构建 **MVPFormer**，在 **SWEC**（≈10k 小时）及 **MAYO / FNUSA** 上实现 **癫痫检测** 与 **四项 Brain‑TreeBank 解码** 的 **SOTA**。  
- 通过 **通道感知** 的注意力处理不同数量的脑电导联，实现 **跨受试者泛化**。  

### 4.4 像素级 EO 时间序列嵌入（TESSERA）  
**[26] TESSERA**  
- **Sentinel‑1/2** 多模态 EO 数据，使用 **Barlow Twins + 随机时间抽样** 学得 **像素级 int8** 嵌入。  
- 在 **分类/分割/回归** 三大任务上表现 **SOTA**，并提供 **FAIR** 的开源权重 / 代码。  

### 4.5 多模态表示学习综述（Multimodal Representation Learning and Fusion）  
**[33]**（综述）概括 **表示学习、对齐、融合** 三大核心技术，并指出 **模态不匹配、缺失输入、对抗鲁棒** 为当前难点。为后续工作提供 **研究路线图**。  

### 4.6 材料科学基础模型（Survey）  
**[54] A Survey of AI for Materials Science**  
- 对 **Foundation Models、LLM agents、数据集、工具** 进行 **任务驱动的六大类** 梳理；指出 **跨模态、可解释性、安全性** 为瓶颈。  

---

## 5. 因果发现与系统方程  

### 5.1 LTI‑DAE 因果发现（PoV）  
**[5] Causal discovery in deterministic discrete LTI‑DAE systems**  
- 通过 **动态迭代 PCA (DIPCA)** 首先估计代数/动态约束数量
