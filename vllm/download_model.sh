#!/usr/bin/env bash
set -euo pipefail

# 把 HuggingFace 模型文件下载到本地 models/，并把 hub 缓存固定到 vllm/cache。
ROOT_DIR="/data0/projects/fang_lab/agentic-arxiv-observer/vllm"
VENV_DIR="$ROOT_DIR/.venv"
MODEL_DIR="$ROOT_DIR/models/gpt-oss-120b"
CACHE_DIR="$ROOT_DIR/cache"

export XDG_CACHE_HOME="$CACHE_DIR"
export PIP_CACHE_DIR="$CACHE_DIR/pip"
export HF_HOME="$CACHE_DIR/huggingface"
export HF_HUB_CACHE="$CACHE_DIR/huggingface/hub"
export TORCH_HOME="$CACHE_DIR/torch"
export TRITON_CACHE_DIR="$CACHE_DIR/triton"
export TIKTOKEN_ENCODINGS_BASE="$CACHE_DIR/tiktoken_encodings"

if [ ! -d "$VENV_DIR" ]; then
  echo "missing virtualenv: $VENV_DIR" >&2
  echo "run bash install.sh first" >&2
  exit 1
fi

source "$VENV_DIR/bin/activate"
mkdir -p "$MODEL_DIR" "$HF_HUB_CACHE"

# 新版 huggingface_hub 使用 hf download，不再使用已废弃的 huggingface-cli。
# 若仓库需要鉴权，请先 export HF_TOKEN=... 或先执行 hf auth login。
hf download openai/gpt-oss-120b \
  --local-dir "$MODEL_DIR"

echo "model downloaded to: $MODEL_DIR"
echo "hf cache root: $HF_HOME"
