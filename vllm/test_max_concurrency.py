#!/usr/bin/env python3
"""Sweep vLLM serving concurrency at the official 131072-token limit."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen


SCRIPT_DIR = Path(__file__).resolve().parent


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--model", default="openai/gpt-oss-120b")
    parser.add_argument("--concurrency-levels", default="1,2,4,8,12,16,24,32")
    parser.add_argument("--input-len", type=int, default=130816)
    parser.add_argument("--output-len", type=int, default=256)
    parser.add_argument("--dataset-name", default="random")
    parser.add_argument("--min-prompts", type=int, default=40)
    parser.add_argument("--prompts-multiplier", type=int, default=5)
    parser.add_argument("--timeout", type=int, default=3600)
    parser.add_argument("--report-dir", default=str(SCRIPT_DIR / "reports"))
    return parser.parse_args()


def check_alive(base_url: str, timeout: int = 10) -> bool:
    url = f"{base_url.rstrip('/')}/v1/models"
    try:
        with urlopen(url, timeout=timeout) as resp:
            return 200 <= resp.status < 300
    except URLError:
        return False


def parse_metric(pattern: str, text: str) -> str | None:
    match = re.search(pattern, text, re.MULTILINE)
    return match.group(1).strip() if match else None


def write_json(path: Path, payload: dict) -> None:
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def append_jsonl(path: Path, payload: dict) -> None:
    with path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(payload, ensure_ascii=False) + "\n")


def run_level(args: argparse.Namespace, concurrency: int) -> dict:
    num_prompts = max(args.min_prompts, concurrency * args.prompts_multiplier)
    host_part = args.base_url.rsplit("://", 1)[-1]
    host, port = host_part.split(":", 1)
    cmd = [
        "vllm",
        "bench",
        "serve",
        "--host",
        host,
        "--port",
        port,
        "--model",
        args.model,
        "--dataset-name",
        args.dataset_name,
        "--random-input-len",
        str(args.input_len),
        "--random-output-len",
        str(args.output_len),
        "--ignore-eos",
        "--max-concurrency",
        str(concurrency),
        "--num-prompts",
        str(num_prompts),
    ]

    started_at = time.time()
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        timeout=args.timeout,
        check=False,
    )
    elapsed = time.time() - started_at
    output = (proc.stdout or "") + "\n" + (proc.stderr or "")

    successful_requests = parse_metric(r"Successful requests:\s+([0-9]+)", output)
    duration_s = parse_metric(r"Benchmark duration \(s\):\s+([0-9.]+)", output)
    req_throughput = parse_metric(r"Request throughput \(req/s\):\s+([0-9.]+)", output)
    output_tok_throughput = parse_metric(r"Output token throughput \(tok/s\):\s+([0-9.]+)", output)
    total_tok_throughput = parse_metric(r"Total Token throughput \(tok/s\):\s+([0-9.]+)", output)
    median_ttft = parse_metric(r"Median TTFT \(ms\):\s+([0-9.]+)", output)
    median_e2el = parse_metric(r"Median E2EL \(ms\):\s+([0-9.]+)", output)

    alive_after = check_alive(args.base_url)
    passed = (
        proc.returncode == 0
        and successful_requests is not None
        and int(successful_requests) == num_prompts
        and alive_after
    )

    input_tok_throughput = None
    if total_tok_throughput is not None and output_tok_throughput is not None:
        input_tok_throughput = float(total_tok_throughput) - float(output_tok_throughput)

    return {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "concurrency": concurrency,
        "num_prompts": num_prompts,
        "returncode": proc.returncode,
        "alive_after": alive_after,
        "passed": passed,
        "elapsed_s": round(elapsed, 2),
        "successful_requests": int(successful_requests) if successful_requests else None,
        "benchmark_duration_s": float(duration_s) if duration_s else None,
        "request_throughput_req_s": float(req_throughput) if req_throughput else None,
        "output_token_throughput_tok_s": float(output_tok_throughput) if output_tok_throughput else None,
        "total_token_throughput_tok_s": float(total_tok_throughput) if total_tok_throughput else None,
        "input_token_throughput_tok_s": input_tok_throughput,
        "median_ttft_ms": float(median_ttft) if median_ttft else None,
        "median_e2el_ms": float(median_e2el) if median_e2el else None,
        "stdout_tail": output[-4000:],
    }


def main() -> int:
    args = parse_args()

    if args.input_len + args.output_len > 131072:
        print("input-len + output-len must be <= 131072", file=sys.stderr)
        return 2

    levels = [int(x) for x in args.concurrency_levels.split(",") if x.strip()]
    report_dir = Path(args.report_dir)
    report_dir.mkdir(parents=True, exist_ok=True)

    if not check_alive(args.base_url):
        print(f"server is not reachable: {args.base_url}", file=sys.stderr)
        return 2

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    append_report = report_dir / f"max_concurrency_{timestamp}.jsonl"
    summary_report = report_dir / f"max_concurrency_{timestamp}.summary.json"
    latest_summary = report_dir / "latest_max_concurrency.summary.json"

    report = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "base_url": args.base_url,
        "model": args.model,
        "input_len": args.input_len,
        "output_len": args.output_len,
        "levels": [],
        "max_safe_concurrency": 0,
        "append_report": str(append_report),
        "summary_report": str(summary_report),
    }

    append_jsonl(
        append_report,
        {
            "type": "meta",
            "timestamp": report["timestamp"],
            "base_url": args.base_url,
            "model": args.model,
            "input_len": args.input_len,
            "output_len": args.output_len,
            "levels": levels,
        },
    )
    write_json(summary_report, report)
    write_json(latest_summary, report)

    print(f"append_report={append_report}")
    print(f"summary_report={summary_report}")

    for level in levels:
        result = run_level(args, level)
        report["levels"].append(result)
        if result["passed"]:
            report["max_safe_concurrency"] = level
            print(
                f"[PASS] concurrency={level} "
                f"success={result['successful_requests']}/{result['num_prompts']} "
                f"req/s={result['request_throughput_req_s']} "
                f"out_tok/s={result['output_token_throughput_tok_s']} "
                f"total_tok/s={result['total_token_throughput_tok_s']}"
            )
        else:
            print(
                f"[FAIL] concurrency={level} "
                f"returncode={result['returncode']} "
                f"alive_after={result['alive_after']} "
                f"success={result['successful_requests']}/{result['num_prompts']} "
                f"out_tok/s={result['output_token_throughput_tok_s']} "
                f"total_tok/s={result['total_token_throughput_tok_s']}",
                file=sys.stderr,
            )

        append_jsonl(append_report, {"type": "level", **result})
        write_json(summary_report, report)
        write_json(latest_summary, report)

        if not result["passed"]:
            break

    print(f"max_safe_concurrency={report['max_safe_concurrency']}")
    print(f"append_report={append_report}")
    print(f"summary_report={summary_report}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
