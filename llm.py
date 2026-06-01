"""
LLM 调用模块。

当前版本已经从 Ollama 切到本地 vLLM OpenAI 兼容接口：
- 默认访问 http://127.0.0.1:8000/v1
- 默认模型名使用本地 gpt-oss-120b 路径
- 仍然保留旧版 Ollama 代码作为注释，方便回滚和对照
"""

import json
import os
import time
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

# 旧版 Ollama 实现保留作参考，不删除。
# import ollama

from tokenizer import chunk_papers, PART_INPUT_LIMIT, PROMPT_OVERHEAD

# 默认模型名直接对齐你本地 vLLM 服务暴露的模型 ID。
# 如需切换，可以通过环境变量覆盖。
MODEL = os.getenv(
    "VLLM_MODEL",
    "/data0/projects/fang_lab/agentic-arxiv-observer/vllm/models/gpt-oss-120b",
)
VLLM_API_BASE = os.getenv("VLLM_API_BASE", "http://127.0.0.1:8000/v1")
VLLM_TIMEOUT = int(os.getenv("VLLM_TIMEOUT", "3600"))
VLLM_MAX_RETRIES = int(os.getenv("VLLM_MAX_RETRIES", "3"))

PART_MAX_TOKENS = 4_000   # Part 报告输出 token 上限
MERGE_MAX_TOKENS = 8_000  # Merge 摘要输出 token 上限

# ── System Prompts ───────────────────────────────────────────────────────────

SYSTEM_PART = (
    "你是一名 arXiv 学术舆情分析师。\n"
    "你将收到某一天、某一类别下所有论文的标题与摘要。\n"
    "请基于这些内容，生成一份当日研究动态报告。\n\n"
    "要求：\n"
    "- 全程使用中文输出\n"
    "- 严格依据提供的摘要，禁止捏造或推断未出现的内容\n"
    "- 保留所有专有名词、模型名称、数据集名称、方法名称（保留英文原词，不翻译）\n"
    "- 输出要明显更详细、更充分，不要为了简洁而省略重要信息\n"
    "- 尽可能覆盖每一篇论文的核心贡献、方法特点、任务场景、实验对象或应用方向\n"
    "- 如果同一方向下有多篇论文，先总结共性，再分别指出它们的差异和亮点\n"
    "- 结构清晰：热点方向、代表性工作、新颖方法、值得关注的趋势\n"
    "- 每个部分都要展开写，避免只有一句话带过；能解释清楚的就解释清楚\n"
    "- 带科普性质：让非专业读者也能理解核心贡献\n"
    "- 信息密度高：避免空话，每句话都要有实质内容\n"
    "- 在保证真实性的前提下，宁可写得更完整一些，也不要过度压缩"
)

SYSTEM_MERGE = (
    "你是一名 arXiv 学术舆情分析师。\n"
    "你将收到同一天、同一类别的若干份分段报告。\n"
    "请将它们合并为一份完整的当日综合报告。\n\n"
    "要求：\n"
    "- 全程使用中文输出\n"
    "- 保留所有分段报告中出现的关键词、专有名词、模型名称、方法名称（保留英文原词，不翻译）\n"
    "- 去除重复内容，保持信息不损失\n"
    "- 输出要比单个分段报告更完整、更系统，不要只是做一个简略汇总\n"
    "- 尽量把不同分段中的相关论文、相近主题、相似方法串联起来，形成更有条理的全景总结\n"
    "- 对重点方向要展开说明，明确该方向下有哪些代表性工作、分别解决了什么问题、方法上有什么不同\n"
    "- 如果能看出若干趋势、分支路线或研究共性，要明确写出来\n"
    "- 结构：热点方向 → 代表性工作 → 新颖方法 → 趋势展望\n"
    "- 详细、有科普性质、信息密度高\n"
    "- 在不丢信息的前提下，尽量写得充分、具体、易读"
)


def _extract_message_content(result: dict) -> str:
    """
    从 OpenAI 兼容返回体里提取 message.content。

    vLLM 的 OpenAI 兼容接口通常返回：
    result["choices"][0]["message"]["content"]

    这里额外兼容 content 为 list 的情况，避免后续接口细节变化时直接炸掉。
    """
    message = result["choices"][0]["message"]
    content = message.get("content", "")

    if isinstance(content, list):
        parts: list[str] = []
        for item in content:
            if isinstance(item, dict):
                parts.append(item.get("text", ""))
            else:
                parts.append(str(item))
        return "".join(parts).strip()

    return str(content).strip()


def _chat(system: str, user: str, max_tokens: int) -> str:
    """
    底层 vLLM chat/completions 调用。

    这里使用标准库 urllib，避免为了本地服务再额外引入 SDK 依赖。
    同时保留旧版 Ollama 调用作为注释，便于后续回滚。
    """
    # 旧版 Ollama 调用保留作参考，不删除。
    #
    # resp = ollama.chat(
    #     model=MODEL,
    #     messages=[
    #         {"role": "system", "content": system},
    #         {"role": "user",   "content": user},
    #     ],
    #     options={
    #         "num_ctx":     256_000,
    #         "num_predict": max_tokens,
    #     },
    # )
    # return resp["message"]["content"]

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        "max_tokens": max_tokens,
        "stream": False,
        # gpt-oss 在 vLLM 的 chat/completions 下可以显式关闭 reasoning 输出，
        # 避免把中间推理内容带回到最终报告正文里。
        "include_reasoning": False,
    }

    body = json.dumps(payload).encode("utf-8")
    request = Request(
        f"{VLLM_API_BASE}/chat/completions",
        data=body,
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    last_error = None
    for attempt in range(1, VLLM_MAX_RETRIES + 1):
        try:
            with urlopen(request, timeout=VLLM_TIMEOUT) as response:
                result = json.load(response)
            return _extract_message_content(result)
        except HTTPError as exc:
            detail = exc.read().decode("utf-8", errors="replace")
            last_error = RuntimeError(f"vLLM HTTP {exc.code}: {detail}")
        except URLError as exc:
            last_error = RuntimeError(f"vLLM 连接失败: {exc}")
        except (KeyError, IndexError, json.JSONDecodeError) as exc:
            last_error = RuntimeError(f"vLLM 返回格式异常: {exc}")

        # 简单指数退避，给服务端一点恢复时间。
        if attempt < VLLM_MAX_RETRIES:
            time.sleep(min(2 ** (attempt - 1), 5))

    raise last_error if last_error else RuntimeError("vLLM 调用失败")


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
        summary            : 最终综合摘要（单 part 时即为空字符串）
    """
    # 按 token 上限切块。这里的 limit 会自动跟随 tokenizer.py 中的 128k 预算。
    chunks = chunk_papers(papers, MODEL, limit=PART_INPUT_LIMIT - PROMPT_OVERHEAD)
    total = len(chunks)

    chunks_and_reports: list[tuple[list[dict], str]] = []
    part_texts: list[str] = []

    for i, chunk in enumerate(chunks, 1):
        content = generate_part(date, category, chunk, i, total)
        chunks_and_reports.append((chunk, content))
        part_texts.append(content)

    # 只有一个 part 时无需 merge，summary 留空由调用方忽略。
    summary = "" if total == 1 else generate_merge(date, category, part_texts)

    return chunks_and_reports, summary
