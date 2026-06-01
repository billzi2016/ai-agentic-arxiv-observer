# Agentic arXiv Observer — PRD

## 1. 项目概述

对 arXiv 全量论文数据做**逐日、逐类别**的舆情观察，产出每日各学科领域的研究动态报告，并以 git commit 形式归档。

---

## 2. 数据来源

| 项目 | 说明 |
|------|------|
| 数据集 | [Kaggle: Cornell-University/arxiv](https://www.kaggle.com/datasets/Cornell-University/arxiv) |
| 格式 | JSONL，每行一篇论文，共 **3,050,852** 行 |
| 大小 | ~4 GB |
| 关键字段 | `id`, `title`, `abstract`, `categories`, `versions`（含提交日期） |

### 2.1 ID 格式与过滤

arXiv 存在两种 ID 格式：

| 格式 | 示例 | 数量 | 处理 |
|------|------|------|------|
| 新格式 `YYMM.NNNNN` | `0704.0001` | **2,636,713** | ✅ 保留 |
| 旧格式 `archive/id` | `acc-phys/9411001`、`hep-ph/9501001` | 414,139 | ❌ 跳过 |

过滤规则：
```python
import re
if not re.match(r'^\d{4}\.\d+', paper['id']):
    continue  # 跳过上古格式
```

### 2.2 日期提取规则

- 取 `versions[0]['created']` 作为**首次提交日期**（v1 日期）
- 格式为 RFC 2822（如 `"Mon, 2 Apr 2007 19:18:42 GMT"`），需用 `email.utils.parsedate_to_datetime` 解析
- 新格式论文实际日期范围：**2007-03-31 → 2026-05-21**
- 起始日期：**2007-03-31**（新格式论文最早一天）
- 终止日期：数据集最后一篇论文的 v1 日期

### 2.3 其他字段注意事项

- `categories`：空格分隔的多类别字符串（如 `"math.CO cs.CG"`），取**第一个**作为主类
- `abstract`：有前后空格和行内 `\n`，需 `.strip().replace('\n', ' ')` 清洗
- `abstract` 可能为 `null` 或空字符串，需跳过这类论文

---

## 3. 处理流程

```
JSONL
  │
  ├─ 按 v1 日期分组
  │     └─ 按 categories 分组（取第一个主类，如 cs.CV、cs.CL、math.ST …）
  │
  ├─ 每个 (日期, 类别) 分块
  │     ├─ 若总 token 数 ≤ 阈值 → 单次生成
  │     └─ 若超出 → 切成若干 Part，逐 Part 生成
  │
  ├─ Part 报告生成（ollama gpt-oss:120b）
  │
  ├─ Merge 摘要生成（同一模型，汇总所有 Part）
  │
  └─ 写入文件 + git commit（以日期为粒度）
```

---

## 4. LLM 调用规范

### 4.1 模型

- **Ollama 本地模型**：`gpt-oss:120b`
- **最大上下文**：256 000 tokens（输入 + 输出共享）
- **输出预留**：4 000 tokens（Part 报告）/ 8 000 tokens（Merge 摘要）
- **输入上限**：256 000 − 输出预留

### 4.2 System Prompt（Part 报告）

```
你是一名 arXiv 学术舆情分析师。
你将收到某一天、某一类别下所有论文的标题与摘要。
请基于这些内容，生成一份当日研究动态报告。

要求：
- 全程使用中文输出
- 严格依据提供的摘要，禁止捏造或推断未出现的内容
- 保留所有专有名词、模型名称、数据集名称、方法名称（保留英文原词，不翻译）
- 结构清晰：热点方向、代表性工作、新颖方法、值得关注的趋势
- 带科普性质：让非专业读者也能理解核心贡献
- 信息密度高：避免空话，每句话都要有实质内容
```

### 4.3 User Prompt（Part 报告）

```
日期：{date}
类别：{category}（第 {part_idx}/{total_parts} 部分，共 {n} 篇）

以下是论文列表（标题 + 摘要）：

{papers}
```

`{papers}` 格式：
```
[1] Title: {title}
    Abstract: {abstract}

[2] ...
```

### 4.4 System Prompt（Merge 摘要）

```
你是一名 arXiv 学术舆情分析师。
你将收到同一天、同一类别的若干份分段报告。
请将它们合并为一份完整的当日综合报告。

要求：
- 全程使用中文输出
- 保留所有分段报告中出现的关键词、专有名词、模型名称、方法名称（保留英文原词，不翻译）
- 去除重复内容，保持信息不损失
- 结构：热点方向 → 代表性工作 → 新颖方法 → 趋势展望
- 详细、有科普性质、信息密度高
```

### 4.5 User Prompt（Merge 摘要）

```
日期：{date}
类别：{category}（共 {total_parts} 个分段报告）

{part_reports}
```

---

## 5. 输出结构

```
reports/
  {year}/                          # e.g. 2014/  ← 避免单层超 1000 项
    {date}/                        # e.g. 2014-09-04/
      {category}/                  # e.g. cs.CV/
        part_01.md
        part_02.md
        ...
        summary.md                 # merge 后的综合报告
```

### 5.1 Part 文件格式（`part_XX.md`）

```markdown
# {date} · {category} · Part {idx}/{total}

> 论文数：{n} | 模型：gpt-oss:120b

{LLM 生成内容}
```

### 5.2 Summary 文件格式（`summary.md`）

```markdown
# {date} · {category} · Daily Summary

> 总论文数：{n} | Parts：{total} | 模型：gpt-oss:120b

{LLM 生成内容}
```

---

## 6. Git Commit 规范

- **粒度**：每个自然日一次 commit（不是每篇论文，不是每个类别）
- **Message 格式**：

```
obs: {date} daily report ({n_categories} categories, {n_papers} papers)
```

示例：
```
obs: 2014-09-04 daily report (12 categories, 347 papers)
```

---

## 7. 进度控制

```python
for date in tqdm(all_dates, desc="Days"):
    for category in tqdm(daily_categories, desc=f"{date} categories", leave=False):
        ...
```

- 外层 tqdm：日期（从 2014-09-04 到最后一天）
- 内层 tqdm：当日各类别
- 支持**断点续传**：若 `reports/{year}/{date}/{category}/summary.md` 已存在则跳过

---

## 8. Token 计数与分块逻辑

### 8.1 Token 计数方式

使用 Ollama 原生 `/api/tokenize` 端点精确计数（只加载词表，不加载模型权重，速度极快）：

```
POST http://localhost:11434/api/tokenize
{"model": "gpt-oss:120b", "content": "<text>"}
→ {"tokens": [...]}  // len(tokens) 即为 token 数
```

封装在 `tokenizer.py`，避免 chars/4 粗估带来的截断风险。

### 8.2 上下文预算

| 参数 | 值 | 说明 |
|------|----|------|
| 模型上下文窗口 | 256 000 tokens | 输入 + 输出共享 |
| 安全系数 | 60% | 预留 thinking 链 + 模板 overhead |
| 可用总量 | **153 600 tokens** | = 256 000 × 0.6 |
| Part 输出预留 | 4 000 tokens | 单段报告 |
| Merge 输出预留 | 8 000 tokens | 综合摘要 |
| Part 输入上限 | **149 600 tokens** | = 153 600 − 4 000 |
| Merge 输入上限 | **145 600 tokens** | = 153 600 − 8 000 |

```python
MAX_CONTEXT      = 256_000
SAFETY_FACTOR    = 0.6
USABLE           = int(MAX_CONTEXT * SAFETY_FACTOR)   # 153_600
PART_OUT_RESERVE = 4_000
MERGE_OUT_RESERVE= 8_000
PART_INPUT_LIMIT = USABLE - PART_OUT_RESERVE          # 149_600
MERGE_INPUT_LIMIT= USABLE - MERGE_OUT_RESERVE         # 145_600
```

---

## 9. 技术栈

| 组件 | 选型 |
|------|------|
| 语言 | Python 3.11+ |
| LLM 调用 | `ollama` Python SDK（`ollama.chat`） |
| 进度显示 | `tqdm` |
| 数据读取 | `ijson`（流式解析 4GB JSONL，不全量加载） |
| Git 操作 | `subprocess` 调用 `git` |
| 环境变量 | `python-dotenv` |
| Token 计数 | Ollama `/api/tokenize` 精确计数（`tokenizer.py`） |

---

## 10. 实现阶段

| 阶段 | 任务 | 产出 |
|------|------|------|
| 0 | 下载数据集 | `data/arxiv-metadata-oai-snapshot.json` |
| 1 | 数据预处理 | 按日期+类别索引，存为 SQLite 或分组文件 |
| 2 | LLM 调用模块 | `llm.py`：封装 ollama 调用 + 分块逻辑 |
| 3 | 报告生成主循环 | `main.py`：双层 tqdm + 断点续传 |
| 4 | Git 归档 | 每日 commit |

---

## 11. .gitignore 补充

```
data/
reports/
*.json
*.jsonl
```

（reports/ 体量过大，建议单独推到另一个仓库或对象存储）
