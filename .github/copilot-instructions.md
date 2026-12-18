# GitHub Copilot 协作核心规范

完整规范请见仓库根目录 `AGENTS.md`，组织级治理基线维护于 [TekalApp/tekal-gov](https://github.com/TekalApp/tekal-gov)。核心铁律如下：

- **语言与风格**：仓库文档、PR 说明与注释以简洁平实的简体中文为主；客观真实、不确定先查证。
- **链接禁区**：仓库内任何 `.md` 文件严禁出现 `file` 协议本地绝对路径链接，仅使用相对路径或 `https://` 链接。
- **安全红线**：严格遵守 `SECURITY_SPEC.md` v2.7 四信任域边界（`KAS`、`Data-Core`、`STW`、`UI`），禁止越权持有密钥、直连外网或静默跳过安全检查。
- **Issue 驱动与流程**：正式变更先核对 `blocked_by` 并更新 Issue Status 为 `In progress`，从最新 `origin/main` 切分支并通过 PR（`Closes #<id>`）合入，严禁直推 `main`；高危治理 PR 严禁 `gh pr merge --auto`。
- **暂存与禁区**：M1+ 设计草稿与调研放 `/staging/`（禁止 `git add -f` 入库）；严禁提交任何密钥或凭据。
- **禁 AI 署名**：严禁将 Claude / Anthropic / 任何 AI 写入 Git Author/Committer、Commit Message、PR 标题/正文或配置文件，禁止添加共同作者尾注或会话链接。
- **SHA-256 仓库**：本仓使用 64 位 SHA-256 对象 ID，禁止硬编码 40 位 Commit SHA，禁止混入 SHA-1 Submodule。
- **Actions 安全基线**：仅使用支持 Node 24 的 Action 完整 40 位 Commit SHA（`sha_pinning_required: true`）与 `ubuntu-24.04` 系列 Runner，最小 `permissions`，禁用 `pull_request_target`，只读检出设 `persist-credentials: false`。
