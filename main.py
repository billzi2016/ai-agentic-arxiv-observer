"""
主入口：
- 启动后自动检测索引是否就绪，按需建库
- 使用 16 个生成进程并发调用本地 vLLM
- 使用 1 个独立 commit 进程线性写文件和 git commit
- 通过 part_01.md 存在性实现断点续传

和旧版串行实现相比，现在的核心变化是：
- LLM 生成阶段并发
- 文件写入 / git 提交阶段串行
- 生成结果先写入临时 JSON 文件，再把“文件名”发给 commit 进程

这样做的原因：
- 让 vLLM 能同时吃到多请求，尽量喂满服务端
- 避免多个进程同时碰 git，打坏 index.lock
- 通过临时文件而不是巨大 Python 对象跨进程传输，降低 Queue 压力
"""

from __future__ import annotations

import json
import multiprocessing as mp
import os
import queue
import random
import shutil
import sqlite3
import subprocess
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path


from llm import MODEL, process_category
from preprocess import DB_PATH, JSONL_PATH, build_db

REPORTS_DIR = Path("reports")
TEMP_RESULTS_DIR = Path("tmp_generation_results")
# 从 2017-06-12 开始处理，对齐 Attention Is All You Need 的发布日期。
START_DATE = "2017-06-12"
GENERATION_WORKERS = 16
COMMIT_WINDOW_DAYS = 7


# ── Git 工具 ─────────────────────────────────────────────────────────────────


def git_setup():
    """若项目尚未初始化 git，则执行 git init。"""
    if not Path(".git").exists():
        subprocess.run(["git", "init"], check=True)
        print("已初始化 git 仓库。")


def _random_date_str(date: str) -> str:
    """在 date 当天生成一个随机时刻（UTC），用于 commit 时间戳。"""
    h = random.randint(0, 23)
    m = random.randint(0, 59)
    s = random.randint(0, 59)
    return f"{date}T{h:02d}:{m:02d}:{s:02d}+0000"


def _format_commit_date_str(commit_dt: datetime) -> str:
    """将 UTC datetime 格式化为 git commit 时间字符串。"""
    return commit_dt.strftime("%Y-%m-%dT%H:%M:%S+0000")


def git_commit_file(path: Path, date: str, msg: str):
    """
    将单个文件单独 commit，时间戳为 date 当天的随机时刻。

    注意：
    这个函数只允许在 commit 进程中串行调用，
    不应该被多个生成进程同时执行。
    """
    subprocess.run(["git", "add", str(path)], check=True)
    date_str = _random_date_str(date)
    result = subprocess.run(
        ["git", "commit", "-m", msg],
        capture_output=True,
        text=True,
        env={
            **os.environ,
            "GIT_AUTHOR_DATE": date_str,
            "GIT_COMMITTER_DATE": date_str,
        },
    )
    if result.returncode != 0 and "nothing to commit" not in result.stdout:
        print(f"  [git 错误] {result.stderr.strip()}")


def git_commit_paths(paths: list[Path], commit_date_str: str, msg: str):
    """
    将同一个 (date, category) 生成的多个文件一次性提交。

    这里仍然只允许 commit 进程串行调用，避免触发 git index.lock 冲突。
    """
    for path in paths:
        subprocess.run(["git", "add", str(path)], check=True)

    result = subprocess.run(
        ["git", "commit", "-m", msg],
        capture_output=True,
        text=True,
        env={
            **os.environ,
            "GIT_AUTHOR_DATE": commit_date_str,
            "GIT_COMMITTER_DATE": commit_date_str,
        },
    )
    if result.returncode != 0 and "nothing to commit" not in result.stdout:
        print(f"  [git 错误] {result.stderr.strip()}")


# ── SQLite 查询 ───────────────────────────────────────────────────────────────


def get_dates(conn: sqlite3.Connection) -> list[str]:
    """获取 START_DATE 之后所有有论文的日期，升序排列。"""
    rows = conn.execute(
        "SELECT DISTINCT v1_date FROM papers WHERE v1_date >= ? AND primary_category LIKE ? ORDER BY v1_date",
        (START_DATE, "cs.%"),
    ).fetchall()
    return [r[0] for r in rows]


def get_categories(conn: sqlite3.Connection, date: str) -> list[str]:
    """获取某天所有主类别，升序排列。"""
    rows = conn.execute(
        "SELECT DISTINCT primary_category FROM papers WHERE v1_date = ? AND primary_category LIKE ? ORDER BY primary_category",
        (date, "cs.%"),
    ).fetchall()
    return [r[0] for r in rows]


def get_papers(conn: sqlite3.Connection, date: str, category: str) -> list[dict]:
    """获取某天某类别的全部论文。"""
    rows = conn.execute(
        "SELECT title, abstract FROM papers WHERE v1_date = ? AND primary_category = ?",
        (date, category),
    ).fetchall()
    return [{"title": r[0], "abstract": r[1]} for r in rows]


# ── 断点续传与输出路径 ────────────────────────────────────────────────────────


def get_part_01_path(date: str, category: str) -> Path:
    """返回某个 (date, category) 对应的 part01 文件路径。"""
    year = date[:4]
    return REPORTS_DIR / year / date / f"{category}.part01.md"



def is_category_done(date: str, category: str) -> bool:
    """
    判断某个任务是否已经完成。

    当前策略保持和旧版一致：
    - 只要对应的 part01 文件已存在，就视为该 (date, category) 已处理完

    这是一种比较粗但非常实用的断点续传方式：
    - 已生成的内容不重复跑
    - 中断后重启时可以快速跳过历史结果
    """
    return get_part_01_path(date, category).exists()


# ── 文件写入 ──────────────────────────────────────────────────────────────────


def save_results(
    date: str,
    category: str,
    chunks_and_reports: list[tuple[list[dict], str]],
    summary: str,
    commit_date_str: str,
):
    """
    将同一个 (date, category) 生成的文件写入后统一 commit，时间戳为预先分配的读取时刻。

    这里不做并发写入；它只应当由单独的 commit 进程调用。
    """
    year = date[:4]
    out_dir = REPORTS_DIR / year / date
    out_dir.mkdir(parents=True, exist_ok=True)

    total = len(chunks_and_reports)
    # 收集同一学科当天生成的全部文件，最后一次性提交。
    written_paths: list[Path] = []

    for i, (chunk, content) in enumerate(chunks_and_reports, 1):
        path = out_dir / f"{category}.part{i:02d}.md"
        path.write_text(
            f"# {date} · {category} · Part {i}/{total}\n\n"
            f"> 论文数：{len(chunk)} | 模型：{MODEL}\n\n"
            f"{content}\n",
            encoding="utf-8",
        )
        written_paths.append(path)

    # 只有多 part 才生成并 commit summary。
    if total > 1:
        summary_path = out_dir / f"{category}.summary.md"
        summary_path.write_text(
            f"# {date} · {category} · Daily Summary\n\n"
            f"> 总论文数：{sum(len(c) for c, _ in chunks_and_reports)} "
            f"| Parts：{total} | 模型：{MODEL}\n\n"
            f"{summary}\n",
            encoding="utf-8",
        )
        written_paths.append(summary_path)

    # 同一 (date, category) 只做一次 git commit，减少碎片化提交。
    git_commit_paths(written_paths, commit_date_str, f"obs: {date} {category} reports ({total} parts)")


# ── 索引就绪检测 ──────────────────────────────────────────────────────────────


def ensure_db():
    """
    检查 SQLite 索引是否已就绪：
      - DB 文件不存在 → 全量建库
      - DB 存在但表为空（建库中断）→ 删除后重建
      - DB 存在且有数据 → 直接跳过
    """
    if not JSONL_PATH.exists():
        raise FileNotFoundError(
            f"原始数据不存在：{JSONL_PATH}\n"
            "请先运行 python download_arxiv.py"
        )

    if DB_PATH.exists():
        try:
            conn = sqlite3.connect(DB_PATH)
            count = conn.execute("SELECT COUNT(*) FROM papers").fetchone()[0]
            conn.close()
            if count > 0:
                print(f"索引已就绪（{count:,} 条），跳过预处理。")
                return
            print("检测到索引不完整，重新建库...")
            DB_PATH.unlink()
        except sqlite3.OperationalError:
            print("索引文件损坏，重新建库...")
            DB_PATH.unlink()

    print("首次运行，开始建立 SQLite 索引（约 10–20 分钟）...")
    build_db()


# ── 任务收集与临时结果文件 ────────────────────────────────────────────────────


def collect_tasks(conn: sqlite3.Connection) -> tuple[list[tuple[str, str]], int, list[str]]:
    """
    收集所有待处理任务。

    返回：
    - tasks: [(date, category), ...]
    - skipped_existing: 启动时就被断点续传逻辑跳过的任务数
    - dates: 所有待处理日期（仅用于展示范围）
    """
    dates = get_dates(conn)
    tasks: list[tuple[str, str]] = []
    skipped_existing = 0

    for date in dates:
        for category in get_categories(conn, date):
            if is_category_done(date, category):
                skipped_existing += 1
                continue
            tasks.append((date, category))

    return tasks, skipped_existing, dates


def plan_commit_schedule(tasks: list[tuple[str, str]]) -> list[dict]:
    """
    为每个 (date, category) 预先分配一个 7 天阅读窗口内的 commit 时间。

    这里把同一天的不同学科打散到 7 天阅读窗口里，模拟真实读取时间；
    commit 进程再严格按这个时间顺序提交，避免时间线乱序。
    """
    scheduled: list[dict] = []
    idx = 0

    while idx < len(tasks):
        date = tasks[idx][0]
        same_day: list[tuple[str, str]] = []
        while idx < len(tasks) and tasks[idx][0] == date:
            same_day.append(tasks[idx])
            idx += 1

        total = len(same_day)
        day_start = datetime.strptime(date, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        window_start = day_start + timedelta(hours=8)
        window_seconds = COMMIT_WINDOW_DAYS * 24 * 60 * 60

        for pos, (_, category) in enumerate(same_day):
            slot_start_offset = (window_seconds * pos) // total
            slot_end_offset = max((window_seconds * (pos + 1)) // total - 1, slot_start_offset)
            slot_start = window_start + timedelta(seconds=slot_start_offset)
            slot_size = slot_end_offset - slot_start_offset
            commit_dt = slot_start + timedelta(seconds=random.randint(0, slot_size))
            scheduled.append({
                "date": date,
                "category": category,
                "commit_dt": commit_dt,
            })

    scheduled.sort(key=lambda item: (item["commit_dt"], item["date"], item["category"]))

    for seq, item in enumerate(scheduled):
        item["seq"] = seq
        item["commit_date_str"] = _format_commit_date_str(item["commit_dt"])
        del item["commit_dt"]

    return scheduled


def prepare_temp_dir():
    """
    准备临时结果目录。

    这里直接清掉旧的临时目录，避免上次异常中断留下的残余文件干扰本轮任务。
    注意：这不会碰 old/，也不会碰 reports/。
    """
    if TEMP_RESULTS_DIR.exists():
        shutil.rmtree(TEMP_RESULTS_DIR)
    TEMP_RESULTS_DIR.mkdir(parents=True, exist_ok=True)



def build_temp_result_path(date: str, category: str) -> Path:
    """
    为单个任务构造一个唯一的临时结果文件路径。

    文件名里带上：
    - date
    - category
    - pid
    - ns 级时间戳

    这样可以避免多个生成进程同时写同名文件。
    """
    safe_category = category.replace("/", "_")
    unique = f"{os.getpid()}_{time.time_ns()}"
    return TEMP_RESULTS_DIR / f"{date}__{safe_category}__{unique}.json"


# ── 多进程 Worker ────────────────────────────────────────────────────────────


def generation_worker(task_queue: mp.Queue, result_queue: mp.Queue):
    """
    生成进程。

    职责：
    - 从 task_queue 拿预先排好提交时间的任务
    - 查询数据库拿论文
    - 调用 process_category() 走 vLLM
    - 把结果写到临时 JSON 文件
    - 只把“结果文件路径 + 元信息”放进 result_queue

    这里不写 reports/，也不碰 git。
    """
    conn = sqlite3.connect(DB_PATH)
    try:
        while True:
            task = task_queue.get()
            if task is None:
                break

            seq = task["seq"]
            date = task["date"]
            category = task["category"]
            commit_date_str = task["commit_date_str"]
            try:
                # 再做一次断点检查，防止同一任务在极端情况下被重复处理。
                if is_category_done(date, category):
                    result_queue.put({
                        "type": "skipped",
                        "seq": seq,
                        "date": date,
                        "category": category,
                    })
                    continue

                papers = get_papers(conn, date, category)
                chunks_and_reports, summary = process_category(date, category, papers)

                temp_path = build_temp_result_path(date, category)
                payload = {
                    "date": date,
                    "category": category,
                    "chunks_and_reports": [
                        {"chunk": chunk, "content": content}
                        for chunk, content in chunks_and_reports
                    ],
                    "summary": summary,
                }
                temp_path.write_text(
                    json.dumps(payload, ensure_ascii=False),
                    encoding="utf-8",
                )

                result_queue.put({
                    "type": "result_file",
                    "seq": seq,
                    "date": date,
                    "category": category,
                    "commit_date_str": commit_date_str,
                    "result_path": str(temp_path),
                })
            except Exception as exc:  # pragma: no cover - worker side error path
                result_queue.put({
                    "type": "error",
                    "seq": seq,
                    "stage": "generate",
                    "date": date,
                    "category": category,
                    "error": repr(exc),
                })
    finally:
        conn.close()


def commit_worker(result_queue: mp.Queue, status_queue: mp.Queue, total_tasks: int):
    """
    串行写入 / commit 进程。

    这是全局唯一允许碰 git 的进程。
    它会先缓存乱序到达的生成结果，再按预先分配好的提交时间顺序写入和 commit，
    用这种方式模拟真实读取时间。
    """
    pending: dict[int, dict] = {}
    next_seq = 0
    processed = 0

    while processed < total_tasks:
        item = result_queue.get()
        pending[item["seq"]] = item

        while next_seq in pending:
            current = pending.pop(next_seq)
            item_type = current["type"]
            date = current["date"]
            category = current["category"]

            if item_type == "skipped":
                status_queue.put(current)
                next_seq += 1
                processed += 1
                continue

            if item_type == "error":
                status_queue.put(current)
                next_seq += 1
                processed += 1
                continue

            result_path = Path(current["result_path"])
            try:
                # commit 前再检查一次断点，防止极端情况下重复写入。
                if is_category_done(date, category):
                    if result_path.exists():
                        result_path.unlink()
                    status_queue.put({
                        "type": "skipped",
                        "date": date,
                        "category": category,
                    })
                    next_seq += 1
                    processed += 1
                    continue

                payload = json.loads(result_path.read_text(encoding="utf-8"))
                chunks_and_reports = [
                    (entry["chunk"], entry["content"])
                    for entry in payload["chunks_and_reports"]
                ]
                save_results(
                    date=payload["date"],
                    category=payload["category"],
                    chunks_and_reports=chunks_and_reports,
                    summary=payload["summary"],
                    commit_date_str=current["commit_date_str"],
                )

                result_path.unlink(missing_ok=True)
                status_queue.put({
                    "type": "completed",
                    "date": date,
                    "category": category,
                    "parts": len(chunks_and_reports),
                })
            except Exception as exc:  # pragma: no cover - commit side error path
                status_queue.put({
                    "type": "error",
                    "stage": "commit",
                    "date": date,
                    "category": category,
                    "error": repr(exc),
                })
            finally:
                next_seq += 1
                processed += 1


# ── 主循环 ────────────────────────────────────────────────────────────────────


def main():
    # 1. 先保证数据库可用。
    ensure_db()

    # 2. 再保证 git 仓库存在。
    git_setup()

    # 3. 清理并重建本轮临时结果目录。
    prepare_temp_dir()

    # 4. 收集任务，并在主进程层面先做一轮断点续传过滤。
    conn = sqlite3.connect(DB_PATH)
    tasks, skipped_existing, dates = collect_tasks(conn)
    tasks = plan_commit_schedule(tasks)
    conn.close()

    print(f"待处理天数：{len(dates):,}  ({dates[0]} → {dates[-1]})")
    print(f"已完成并跳过：{skipped_existing:,}")
    print(f"待生成任务数：{len(tasks):,}")
    print(f"生成进程数：{GENERATION_WORKERS}")

    if not tasks:
        print("没有待处理任务。")
        return

    # Queue 的 maxsize 保守一点，避免结果和任务无限堆积到内存里。
    task_queue: mp.Queue = mp.Queue(maxsize=GENERATION_WORKERS * 2)
    result_queue: mp.Queue = mp.Queue(maxsize=GENERATION_WORKERS * 2)
    status_queue: mp.Queue = mp.Queue()

    # commit 进程只开一个，保证 git 永远线性执行。
    commit_proc = mp.Process(
        target=commit_worker,
        args=(result_queue, status_queue, len(tasks)),
        daemon=False,
        name="commit-worker",
    )
    commit_proc.start()

    # 生成进程固定开 16 个。
    workers = [
        mp.Process(
            target=generation_worker,
            args=(task_queue, result_queue),
            daemon=False,
            name=f"generation-worker-{idx+1}",
        )
        for idx in range(GENERATION_WORKERS)
    ]
    for worker in workers:
        worker.start()

    # 先把所有待处理任务投进队列。
    for task in tasks:
        task_queue.put(task)

    # 再给每个生成进程一个结束信号。
    for _ in workers:
        task_queue.put(None)

    completed = 0
    skipped = 0
    errors = 0
    total = len(tasks)

    while completed + skipped + errors < total:
        try:
            status = status_queue.get(timeout=1)
        except queue.Empty:
            continue

        status_type = status["type"]

        if status_type == "completed":
            completed += 1
        elif status_type == "skipped":
            skipped += 1
        else:
            errors += 1
            print(
                f"[{status['stage']} 错误] "
                f"{status['date']} {status['category']} -> {status['error']}"
            )

    # 等所有生成进程退出。
    for worker in workers:
        worker.join()

    # commit 进程会在处理完全部任务后自行退出。
    commit_proc.join()

    print("全部完成。")


if __name__ == "__main__":
    main()
