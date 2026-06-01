"""
LLM 调用模块：封装 ollama chat，生成 Part 报告和 Merge 摘要。
"""

import ollama

from tokenizer import chunk_papers, PART_INPUT_LIMIT, PROMPT_OVERHEAD

MODEL            = "gpt-oss:120b"
PART_MAX_TOKENS  = 4_000   # Part 报告输出 token 上限
MERGE_MAX_TOKENS = 8_000   # Merge 摘要输出 token 上限

# ── System Prompts ───────────────────────────────────────────────────────────

SYSTEM_PART = (
    "你是一名 arXiv 学术舆情分析师。\n"
    "你将收到某一天、某一类别下所有论文的标题与摘要。\n"
    "请基于这些内容，生成一份当日研究动态报告。\n\n"
    "要求：\n"
    "- 全程使用中文输出\n"
    "- 严格依据提供的摘要，禁止捏造或推断未出现的内容\n"
    "- 保留所有专有名词、模型名称、数据集名称、方法名称（保留英文原词，不翻译）\n"
    "- 结构清晰：热点方向、代表性工作、新颖方法、值得关注的趋势\n"
    "- 带科普性质：让非专业读者也能理解核心贡献\n"
    "- 信息密度高：避免空话，每句话都要有实质内容"
)

SYSTEM_MERGE = (
    "你是一名 arXiv 学术舆情分析师。\n"
    "你将收到同一天、同一类别的若干份分段报告。\n"
    "请将它们合并为一份完整的当日综合报告。\n\n"
    "要求：\n"
    "- 全程使用中文输出\n"
    "- 保留所有分段报告中出现的关键词、专有名词、模型名称、方法名称（保留英文原词，不翻译）\n"
    "- 去除重复内容，保持信息不损失\n"
    "- 结构：热点方向 → 代表性工作 → 新颖方法 → 趋势展望\n"
    "- 详细、有科普性质、信息密度高"
)


def _chat(system: str, user: str, max_tokens: int) -> str:
    """底层 ollama chat 调用。"""
    resp = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user",   "content": user},
        ],
        options={
            "num_ctx":     256_000,   # 完整上下文窗口
            "num_predict": max_tokens,
        },
    )
    return resp["message"]["content"]


def _fmt_papers(papers: list[dict]) -> str:
    """将论文列表格式化为 [序号] Title / Abstract 结构。"""
    return "\n\n".join(
        f"[{i+1}] Title: {p['title']}\n    Abstract: {p['abstract']}"
        for i, p in enumerate(papers)
    )


def generate_part(
    date: str,
    category: str,
    papers: list[dict],
    part_idx: int,
    total_parts: int,
) -> str:
    """生成单个 Part 报告。"""
    user = (
        f"日期：{date}\n"
        f"类别：{category}（第 {part_idx}/{total_parts} 部分，共 {len(papers)} 篇）\n\n"
        f"以下是论文列表（标题 + 摘要）：\n\n"
        f"{_fmt_papers(papers)}"
    )
    return _chat(SYSTEM_PART, user, PART_MAX_TOKENS)


def generate_merge(date: str, category: str, part_reports: list[str]) -> str:
    """将多个 Part 报告合并为最终综合摘要。"""
    parts_text = "\n\n---\n\n".join(
        f"【第 {i+1} 部分】\n{r}" for i, r in enumerate(part_reports)
    )
    user = (
        f"日期：{date}\n"
        f"类别：{category}（共 {len(part_reports)} 个分段报告）\n\n"
        f"{parts_text}"
    )
    return _chat(SYSTEM_MERGE, user, MERGE_MAX_TOKENS)


def process_category(
    date: str,
    category: str,
    papers: list[dict],
) -> tuple[list[tuple[list[dict], str]], str]:
    """
    处理一个 (日期, 类别) 的全部论文。

    返回：
        chunks_and_reports : [(chunk中的论文列表, part内容), ...]
        summary            : 最终综合摘要（单 part 时即为 part 本身）
    """
    # 按 token 上限切块（扣除 prompt 模板固定开销）
    chunks = chunk_papers(papers, MODEL, limit=PART_INPUT_LIMIT - PROMPT_OVERHEAD)
    total  = len(chunks)

    chunks_and_reports: list[tuple[list[dict], str]] = []
    part_texts: list[str] = []

    for i, chunk in enumerate(chunks, 1):
        content = generate_part(date, category, chunk, i, total)
        chunks_and_reports.append((chunk, content))
        part_texts.append(content)

    # 只有一个 part 时无需 merge，summary 留空由调用方忽略
    summary = "" if total == 1 else generate_merge(date, category, part_texts)

    return chunks_and_reports, summary
