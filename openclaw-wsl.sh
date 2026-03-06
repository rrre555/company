#!/bin/bash
# OpenClaw wrapper for WSL
export OPENAI_API_KEY="401898e6-0b2c-48f1-85ed-50f72ca0e1c3"
export OPENAI_API_BASE="https://ark.cn-beijing.volces.com/api/v3"
export OPENCLAW_MODEL="doubao-seed-code-preview-latest"
cd /mnt/d/OpenClaw/data/temp_npm/node_modules/openclaw
$HOME/.local/node/bin/node openclaw.mjs "$@"
