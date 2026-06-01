#!/usr/bin/env bash
set -euo pipefail

# 用独立 tmux 会话运行并发测试，方便你 attach 实时查看。
ROOT_DIR="/data0/projects/fang_lab/agentic-arxiv-observer/vllm"
VENV_DIR="$ROOT_DIR/.venv"
CACHE_DIR="$ROOT_DIR/cache"
LOG_FILE="$ROOT_DIR/logs/concurrency_test.log"
SESSION_NAME="vllm-concurrency-test"

export XDG_CACHE_HOME="$CACHE_DIR"
export PIP_CACHE_DIR="$CACHE_DIR/pip"
export HF_HOME="$CACHE_DIR/huggingface"
export HF_HUB_CACHE="$CACHE_DIR/huggingface/hub"
export TORCH_HOME="$CACHE_DIR/torch"
export TRITON_CACHE_DIR="$CACHE_DIR/triton"
export TIKTOKEN_ENCODINGS_BASE="$CACHE_DIR/tiktoken_encodings"

if ! command -v tmux >/dev/null 2>&1; then
  echo "tmux not found" >&2
  exit 1
fi

if [ ! -d "$VENV_DIR" ]; then
  echo "missing virtualenv: $VENV_DIR" >&2
  echo "run bash install.sh first" >&2
  exit 1
fi

if tmux has-session -t "$SESSION_NAME" 2>/dev/null; then
  echo "tmux session already exists: $SESSION_NAME" >&2
  echo "stop it with: tmux kill-session -t $SESSION_NAME" >&2
  exit 1
fi

mkdir -p "$ROOT_DIR/logs" "$ROOT_DIR/reports"

# 测试在 tmux 中前台运行；你可以 attach 看实时输出，日志也会同步落盘。
tmux new-session -d -s "$SESSION_NAME" "bash -lc '
  set -euo pipefail
  source \"$VENV_DIR/bin/activate\"
  export XDG_CACHE_HOME=\"$CACHE_DIR\"
  export PIP_CACHE_DIR=\"$CACHE_DIR/pip\"
  export HF_HOME=\"$CACHE_DIR/huggingface\"
  export HF_HUB_CACHE=\"$CACHE_DIR/huggingface/hub\"
  export TORCH_HOME=\"$CACHE_DIR/torch\"
  export TRITON_CACHE_DIR=\"$CACHE_DIR/triton\"
  export TIKTOKEN_ENCODINGS_BASE=\"$CACHE_DIR/tiktoken_encodings\"
  python \"$ROOT_DIR/test_max_concurrency.py\" \
    --base-url http://127.0.0.1:8000 \
    --model \"$ROOT_DIR/models/gpt-oss-120b\" \
    --concurrency-levels 1,2,4,8,12,16,24,32 \
    --input-len 130816 \
    --output-len 256 \
    2>&1 | tee \"$LOG_FILE\"
'"

echo "tmux session started: $SESSION_NAME"
echo "attach: tmux attach -t $SESSION_NAME"
echo "stop:   tmux kill-session -t $SESSION_NAME"
echo "log:    $LOG_FILE"
