#!/usr/bin/env bash
set -euo pipefail

# 用 tmux 托管 vLLM 服务，并把运行期缓存固定到 vllm/cache。
ROOT_DIR="/data0/projects/fang_lab/agentic-arxiv-observer/vllm"
VENV_DIR="$ROOT_DIR/.venv"
MODEL_DIR="$ROOT_DIR/models/gpt-oss-120b"
CACHE_DIR="$ROOT_DIR/cache"
ENC_DIR="$CACHE_DIR/tiktoken_encodings"
LOG_FILE="$ROOT_DIR/logs/vllm_server.log"
SESSION_NAME="vllm-gpt-oss-120b"

if ! command -v tmux >/dev/null 2>&1; then
  echo "tmux not found" >&2
  exit 1
fi

if ! command -v curl >/dev/null 2>&1; then
  echo "curl not found" >&2
  exit 1
fi

if [ ! -d "$VENV_DIR" ]; then
  echo "missing virtualenv: $VENV_DIR" >&2
  echo "run bash install.sh first" >&2
  exit 1
fi

if [ ! -d "$MODEL_DIR" ]; then
  echo "missing model dir: $MODEL_DIR" >&2
  echo "run bash download_model.sh first" >&2
  exit 1
fi

if tmux has-session -t "$SESSION_NAME" 2>/dev/null; then
  echo "tmux session already exists: $SESSION_NAME" >&2
  echo "stop it with: tmux kill-session -t $SESSION_NAME" >&2
  exit 1
fi

mkdir -p "$ROOT_DIR/logs" "$CACHE_DIR/pip" "$CACHE_DIR/huggingface" "$CACHE_DIR/torch" "$CACHE_DIR/triton" "$ENC_DIR"

# openai_harmony 依赖这两个编码文件；缺失时服务会在 API 初始化阶段直接退出。
if [ ! -f "$ENC_DIR/o200k_base.tiktoken" ]; then
  curl -fL -o "$ENC_DIR/o200k_base.tiktoken" \
    https://openaipublic.blob.core.windows.net/encodings/o200k_base.tiktoken
fi

if [ ! -f "$ENC_DIR/cl100k_base.tiktoken" ]; then
  curl -fL -o "$ENC_DIR/cl100k_base.tiktoken" \
    https://openaipublic.blob.core.windows.net/encodings/cl100k_base.tiktoken
fi

# 固定使用 GPU 0,1,3,5，并强制运行期缓存写到项目目录。
tmux new-session -d -s "$SESSION_NAME" "bash -lc '
  set -euo pipefail
  source \"$VENV_DIR/bin/activate\"
  export CUDA_VISIBLE_DEVICES=0,1,3,5
  export XDG_CACHE_HOME=\"$CACHE_DIR\"
  export PIP_CACHE_DIR=\"$CACHE_DIR/pip\"
  export HF_HOME=\"$CACHE_DIR/huggingface\"
  export HF_HUB_CACHE=\"$CACHE_DIR/huggingface/hub\"
  export TORCH_HOME=\"$CACHE_DIR/torch\"
  export TRITON_CACHE_DIR=\"$CACHE_DIR/triton\"
  export TIKTOKEN_ENCODINGS_BASE=\"$ENC_DIR\"
  vllm serve \"$MODEL_DIR\" \
    --host 0.0.0.0 \
    --port 8000 \
    --tensor-parallel-size 4 \
    --trust-remote-code \
    --gpu-memory-utilization 0.90 \
    --kv-cache-dtype fp8 \
    --max-model-len 131072 \
    --max-num-seqs 16 \
    --max-num-batched-tokens 8192 \
    --no-enable-prefix-caching \
    2>&1 | tee \"$LOG_FILE\"
'"

echo "tmux session started: $SESSION_NAME"
echo "attach: tmux attach -t $SESSION_NAME"
echo "stop:   tmux kill-session -t $SESSION_NAME"
echo "cache root: $CACHE_DIR"
