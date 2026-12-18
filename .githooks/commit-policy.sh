#!/usr/bin/env bash
# 两个钩子共用同一套身份与消息规则。仅匹配身份字段、署名行和会话尾标。
check_commit() (
  local author="$1" committer="$2" message="$3"
  local name='(claude([[:blank:]]+code)?|anthropic|openai|chatgpt|codex|gemini|copilot|github-copilot|cursor)(\[bot\])?'
  local identity="^[[:blank:]]*${name}[[:blank:]]*<|@anthropic\.com>"
  local trailer=$'(^|\n)[[:blank:]]*co-authored-by[[:blank:]]*:'
  local footer='noreply@anthropic\.com|generated with \[claude code\]|claude\.com/claude-code/session/'
  shopt -s nocasematch
  if [[ "$author" =~ $identity || "$committer" =~ $identity ]]; then
    echo "拦截：作者或提交者包含禁用署名，请核对 Git 身份。" >&2
    exit 1
  fi
  if [[ "$message" =~ $trailer || "$message" =~ $footer ]]; then
    echo "拦截：请移除共同作者尾注、自动署名或会话链接。" >&2
    exit 1
  fi
  shopt -u nocasematch
  local title=${message%%$'\n'*}
  local format='^(feat|fix|docs|ci|chore|refactor|test|perf|style|build|revert)(\([a-z0-9][a-z0-9._/-]*\))?!?: [^[:space:]].{1,100}$'
  if [[ ! "$title" =~ $format ]]; then
    echo "拦截：提交标题须符合 Conventional Commits，例如 fix(ui): 修正焦点顺序。" >&2
    exit 1
  fi
)
