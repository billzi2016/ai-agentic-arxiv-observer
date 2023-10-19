# 2023-10-18 · cs.CR · Part 1/1

> 论文数：15 | 模型：/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b

# 2023‑10‑18 cs.CR（密码学与安全）当日研究动态报告  

## 一、整体概览  

当日共有 **15 篇** 论文，涵盖**生物特征认证、恶意软件与钓鱼域名检测、对抗样本与多智能体协同感知安全、机器学习隐私防护、区块链/加密货币安全、后量子密码学以及基础代数曲线理论**等多个热点。  
从主题分布看，**隐私保护与对抗攻击**仍是主流研究方向；与此同时，**数据集建设**（如MalDICT）和**链上安全审计**（如Arbitrage‑Bot Scam）为实战安全提供了重要的基础设施。  

以下按研究方向归类，先给出该方向的共性趋势与关键挑战，再逐篇解析每篇论文的核心贡献、技术要点、实验对象与应用场景，最后提出值得关注的未来趋势。

---

## 二、热点方向与代表性工作  

### 1. 生物特征识别与用户认证  
**核心趋势**：利用深度学习（尤其是 Transformer）提升自由文本键盘敲击序列的辨识精度；同时结合传统机器学习（如 one‑class SVM）进一步压低错误率。  

| 论文 | 关键贡献 | 方法亮点 | 实验数据与结果 |
|------|----------|----------|----------------|
| **[1] Free‑text Keystroke Authentication using Transformers** | - 首次将 **Transformer**（自注意力）用于自由文本敲击序列特征提取。<br>- 对 **bi‑encoder** 与 **cross‑encoder** 两种网络结构进行系统比较。<br>- 系统评估 **triplet、batch‑all triplet、WDCL** 三类损失函数以及 **欧氏、曼哈顿、余弦** 距离度量。<br>- 引入 **one‑class SVM** 作为后处理，提高识别精度。 | - **自注意力** 能捕获长程键间依赖，超越传统 RNN。<br>- **bi‑encoder + batch‑all triplet loss + 余弦距离** 达到 **EER = 0.0186 %**，为当前最优。<br>- 在此基础上使用 **one‑class SVM** 进一步降至 **EER = 0.0163 %**。 | - 采用 **Aalto Desktop Keystroke** 数据集（约 4000+ 用户、数十万次敲击）。<br>- 与已有 SOTA（基于 RNN、CNN）进行横向对比，验证显著提升。 |

**非专业读者解读**：该工作让键盘敲击的“指纹”更精准，几乎可以把错误率压到千分之一以下，为基于键盘的无密码登录提供了强有力的技术支撑。

---

### 2. 恶意软件、钓鱼域名与链上诈骗的检测与数据支撑  
**共性挑战**：攻击手法多样化、标签稀缺、实时检测需求高。解决方案集中在 **大规模高质量标签**（MalDICT）与 **语言模型驱动的检测**（PhishReplicant、Arbitrage‑Bot）两条路上。  

| 论文 | 关键贡献 | 数据/方法 | 实验亮点 |
|------|----------|-----------|----------|
| **[2] MalDICT: Benchmark Datasets on Malware Behaviors, Platforms, Exploitation, and Packers** | - 发布 **四大任务**（行为、平台、漏洞、打包器）标签的 **5.5M** 恶意样本数据集。<br>- 开发 **ClarAVy**：能够解析 90 家 AV 产品的 **882 种** 标签格式的高级解析器。<br>- 首次提供 **行为标签**（75 类）和 **平台/打包器** 标签的公开基准。 | - 采用 **AV 标签** 自动抽取 + 手工校验，保证高准确率。<br>- 数据集分为训练/测试，支持多种机器学习模型评估。 | - 相比过去唯一的行为数据集（标签数量少 7 倍），显著提升了分类任务的可行性。 |
| **[3] PhishReplicant: A Language Model‑based Approach to Detect Generated Squatting Domain Names** | - 针对 **Generated Squatting Domains (GSDs)**——外观与正常域名差异大、无品牌词的钓鱼域名，提出基于 **语言模型** 的相似度检测框架。<br>- 搭建全天候数据管道，实时抓取 **Certificate Transparency、Passive DNS、DNS zone** 数据。 | - 使用 **BERT‑style** 语言模型计算域名的语言相似度分数。<br>- 与现有工具（如 **DomainTools、PhishTank**）比较，显著提升 **召回率** 与 **精确率**。 | - 四周实验捕获 **3 498** 攻击域名，**2 821** 在检测后 1 个月内被用于钓鱼站点，验证系统提前拦截能力。 |
| **[14] Towards Understanding and Characterizing the Arbitrage Bot Scam In the Wild** | - 首次对 **Arbitrage Bot**（去中心化交易所套利诈骗）进行大规模自动化分析。<br>- 开发 **CryptoScamHunter**：自动抓取 YouTube 视频、下载源码、抽取诈骗地址。 | - 收集 **10 442** 视频（2022‑2023），提取 **800+** 源码合约、**354** 直接诈骗地址，利用相似合约匹配扩展至 **1 697** 地址。<br>- 在 **Ethereum** 与 **BSC** 主链上追踪交易流向。 | - 揭示 **25 000+** 受害者、累计 **1500 万 USD** 损失。<br>- 归纳出 **虚假账号、垃圾账号、代码混淆** 三大传播手法，为平台监管提供依据。 |

**非专业读者解读**：  
- **MalDICT** 为安全研究者提供了前所未有的大量标注恶意软件样本，是训练更细粒度 malware 分类模型的“燃料”。  
- **PhishReplicant** 通过“语言相似度”捕捉到那些不含著名品牌的钓鱼域名，帮助域名注册局与安全监测系统在域名刚被注册时就发出警报。  
- **Arbitrage Bot Scam** 披露了社区里常见的“套利机器人”骗局，展示了从视频宣传到链上转账的完整犯罪链，提醒用户不要轻信社交媒体的“高收益”宣传。

---

### 3. 对抗样本、跨代理协同感知与电动汽车充电安全  
**共性趋势**：在 **黑盒/多方协同** 环境下，攻击面更广；传统防御（如对抗训练）往往失效，需要 **检测‑响应** 或 **系统层面的安全机制**。  

| 论文 | 关键贡献 | 方法特点 | 实验平台 |
|------|----------|-----------|----------|
| **[5] Revisiting Transferable Adversarial Images** | - 首次对 **23 种** 迁移对抗攻击与 **11 种** 防御（含 Google Cloud Vision）进行系统化、统一超参数评估。<br>- 揭示 **DI**（Diverse Inputs）在早期阶段即能超越后续多数方法。<br>- 对 **隐蔽性** 引入多维度评估（Lp‑约束、感知度量、用户研究）。 | - 将攻击划分为 **5 大类**（输入变换、梯度扰动、生成模型等），并在统一框架下进行对比。 | - 使用 **ImageNet、CIFAR‑10** 等公共数据集；对 **Google Cloud Vision** 进行黑盒测试。 |
| **[6] Malicious Agent Detection for Robust Multi‑Agent Collaborative Perception** | - 在 **MAC（Multi‑Agent Collaborative）感知** 场景下，提出针对 **恶意协作节点** 的 **MADE** 检测框架。<br>- 基于 **双假设检验 + Benjamini‑Hochberg** 过程控制误报率。<br>- 引入 **match loss** 与 **collaborative reconstruction loss** 两个统计量衡量信息一致性。 | - 采用 **半监督异常检测**，只需少量标注恶意样本即可工作。 | - **V2X‑sim**（模拟 3D 场景）与真实道路数据集 **DAIR‑V2X**。<br>- 在加入 MADE 后，AP 下降仅 **1.28 % / 0.34 %**（相较对抗训练的 **8.92 % / 10 %**）。 |
| **[12] Charge Manipulation Attacks Against Smart Electric Vehicle Charging Stations and Deep Learning‑based Detection** | - 揭示 **Charge Manipulation Attacks (CMA)**：攻击者在智能 EV 充电协议中篡改信息，使聚合器的需求在 **DA（Day‑Ahead）** 与 **RT（Real‑Time）** 市场中被错误调度。<br>- 两种攻击均能规避现有通信协议的防护。 | - 提出基于 **无监督深度学习**（如自编码器）实时监测充电参数异常的检测方案。 | - 使用 **真实 EV 充电日志**（包括功率、时间、状态信息）。<br>- 实证显示检测模型能在 95%+ 召回率下保持低误报。 |

**非专业读者解读**：  
- 对抗图像的迁移性让黑盒模型（如云服务）同样可能被攻击。此次系统评估提醒我们，即便是最新防御（如 **DiffPure**）也仍可能被早期的 **DI** 攻击突破。  
- 在协同感知（多车协同）中，单个恶意车辆通过发送伪造感知信息就能破坏整体安全；**MADE** 能在不影响正常协作的前提下，自动剔除可疑车辆。  
- 智能充电站若被篡改，会导致电网负荷错配、经济损失。基于异常检测的实时监控为电力公司提供了可落地的安全防护手段。

---

### 4. 机器学习隐私保护：Prompt、参考数据与大语言模型  
**共性挑战**：提示（Prompt）或训练数据的 **属性/成员信息** 可能泄露；在 **差分隐私** 与 **水印** 两大方向上探索既保留模型效用又防止信息被逆向的平衡。  

| 论文 | 关键贡献 | 方法/评估要点 | 主要实验 |
|------|----------|---------------|----------|
| **[8] Quantifying Privacy Risks of Prompts in Visual Prompt Learning** | - 首次对 **视觉 Prompt Learning**（不改模型权重，仅学习输入扰动）进行 **属性推断** 与 **成员推断** 攻击评估。<br>- 发现在仅学习 **Prompt** 的情况下，依旧能从 Prompt 中恢复训练数据的属性与成员身份。 | - 构造 **属性推断**（如“是否包含人物、场景标签”）和 **成员推断** 两类攻击，分别在 **Prompt** 与 **原模型** 上比较效果。<br>- 初步探讨 **正则化、噪声注入** 等防御。 | - 使用 **Vision‑Transformer** 预训练模型，针对 **CIFAR‑10 / ImageNet** 任务进行实验。<br>- 防御在 **成员推断** 上可降低成功率至 30% 左右，但对 **属性推断** 效果不佳。 |
| **[10] A Cautionary Tale: On the Role of Reference Data in Empirical Privacy Defenses** | - 分析 **参考数据**（与训练集同分布的额外数据）在 **Membership Inference** 防御中的作用与隐私风险。<br>- 提出 **Weighted Empirical Risk Minimization (WERM)** 作为基准防御，兼顾 **模型效用**、**训练数据隐私** 与 **参考数据隐私** 三者平衡。 | - 将 **隐私风险** 形式化为 **三元模型**：效用 / 训练隐私 / 参考隐私。<br>- 在 **CIFAR‑10、CIFAR‑100** 等数据集上，对比 **AdvReg、DP‑SGD、PATE** 等现有防御。 | - 实验显示 **WERM** 在多数隐私配置下均超越 SOTA 防御，且能明确控制参考数据泄露程度。 |
| **[11] InferDPT: Privacy‑Preserving Inference for Closed‑box Large Language Model** | - 首个针对 **黑盒 LLM**（如 ChatGPT）实现 **差分隐私推理** 的框架。<br>- 引入两大模块：<br>1. **Perturbation Module**：使用 **Exponential Mechanism** 与新提出的 **RANTEXT**（随机相邻文本）生成扰动 Prompt。<br>2. **Extraction Module**：结合 **知识蒸馏** 与 **检索增强生成**，从噪声输出中恢复高质量文本。 | - **RANTEXT** 在防止 **Embedding Revision Attack** 上提升 58%‑335% 的保护率。<br>- 在 **Epsilon=6.0** 条件下，生成质量几乎与非隐私 **GPT‑4** 持平（BLEU、ROUGE 等指标差距 < 2%）。 | - 评测数据集：**OpenWebText、WikiText‑2、XSum**。<br>- 对比对象：**SANTEXT+、CUSTEXT+**。 |
| **[15] REMARK‑LLM: A Robust and Efficient Watermarking Framework for Generative Large Language Models** | - 为 LLM 生成文本提供 **可检验的数字水印**，兼顾 **语义完整性** 与 **抗攻击性**。<br>- 三大模块：① **学习型消息编码** 将二进制签名嵌入；② **重新参数化** 把稠密分布映射为稀疏水印 Token 分布；③ **解码** 用于提取签名。<br>- 通过 **优化的 Beam Search** 保证文本流畅。 | - 在未见数据集上，水印位数 **提升 2 倍**，且 **语义相似度**（BLEU、BERTScore）保持在 0.93 以上。<br>- 抗 **检测/去除** 攻击（如 paraphrase、GPT‑2 风格喷射）表现优于前沿方案。 | - 测试数据集：**CNN/DailyMail、XSum、OpenAI‑Summarization**。<br>- 与 **Watermark‑LLM、DetectGPT** 对比，误报率下降约 30%。 |

**非专业读者解读**：  
- **Prompt** 也会泄漏训练数据——就像在纸条上写下的提示，别人仍能推断你原来用了哪些图片。  
- 使用 **参考数据** 进行隐私防御时，如果不
