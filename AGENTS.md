# TekalApp 客户端套件开发与 AI 协作规范（AGENTS.md）

本文件是 `TekalApp/tekal-app-suite` 仓库唯一的 AI 协作事实来源（Single Source of Truth）。组织级治理基线、Ruleset 模板与合规基线由 [TekalApp/tekal-gov](https://github.com/TekalApp/tekal-gov) 统一维护，组织级通用协作母版见 [TekalApp/.github](https://github.com/TekalApp/.github)。所有在本仓库工作的 AI 助手与编码代理，在分析、编写代码、生成文档或执行 Git 操作前，都必须完整阅读并遵守本规范。

---

## 一、沟通与文档规范

1. **客观真实**：
   - 使用平实、直白的简体中文短句；不夸大效果，不把未经实测的推测说成“已通过”。
   - 只陈述在本会话文件中直接读取或命令实际运行观察到的内容；不确定的 API、版本或平台行为必须先查证。
   - 遇到平台权限、组织策略或规范边界冲突时，立即停止并报告精确错误信息，严禁绕过安全限制强行推进。
2. **链接与格式红线**：
   - 仓库内所有 `.md` 文件**严禁出现 `file` 协议本地绝对路径链接**；引用仓内文件一律使用相对路径（如 `./staging/README.md`），引用外部仓库或文档使用 `https://` 链接。
   - 仓库治理文档与注释以简体中文为主；GitHub 原生协议标识符（Issue Type、Closing Keyword、API 字段名、Status Check 上下文名）保持英文。
   - 编号统一采用不补零自然数（如 `M0`、`M1`、`#1`）；仅 ISO-8601 日期（`YYYY-MM-DD`）与十六进制哈希保留定长格式。

---

## 二、安全红线：`SECURITY_SPEC.md` v2.7 四信任域架构边界

后续 M1+ 客户端架构与实现必须严格遵守 `SECURITY_SPEC.md` v2.7 定义的 `Topo-Brokered` 四信任域进程隔离模型，任何模块不得跨越进程边界、合并密钥权限或静默跳过系统保护检查：

| 信任域进程 | 允许职责 | 明确禁止 |
| --- | --- | --- |
| `KAS`（密钥与策略权威） | 托管设备根 `DMK`、库根 `VMK`、按库分离的设备身份私钥与恢复秘密（应用内唯一可持有此类明文秘密的进程）；验证用户、控制链与类型明确的操作，按会话派生密钥，签发权限与控制事件；密钥内存须检查页锁定与禁用核心转储 | 连接外网、解析业务文档或终端流、导出根密钥、替调用方签任意摘要 |
| `Data-Core`（数据面引擎） | 按授权取得短期域密钥（`DoK` / `DEK`），处理加密索引、分块、清单、CRDT 与 Outbox；以 `WASM-PSW`（Wasmtime 解析沙箱，每文档/每流独立实例，禁用 WASI 网络/文件系统/环境变量，限制内存、指令预算、耗时、输出与并发）承载解析实例 | 直连外网、获取设备身份私钥、向解析实例提供数据密钥 |
| `STW`（同步传输） | 向当前库绑定端点搬运密文；配对、引导与设备核验使用绑定目标和会话的限权传输请求，并校验 `KAS` 签发的短期授权 | 持有或访问数据解密密钥、任意路径读写、公开分享、跨库访问、跨域重定向、决定准入、承担 SSH、安装更新或诊断外发、用无钥进程代验数据 AEAD |
| `UI`（渲染） | 按对象与操作取得短时会话令牌 `CT`，展示必要内容；后台续租，帧循环不阻塞等待授权；所有解析、导入、终端输出与文档渲染结果按不可信内容处理，受保护确认路径与渲染隔离 | 持有持久密钥、直接决定访问范围、用展示内容代替签名授权 |

补充安全约束：
- `Term` 的 SSH 网络子会话与数据面密钥隔离，只连接已确认的主机、账户与会话，不向子会话或用户启动的子进程交付可复用私钥、Vault 密钥或系统代理身份。
- 无密钥独立监督组件与受控启动器不持有库密钥；更新器不继承会话或取得 Vault 权限；同一 `Data-Core` 地址空间内不同工作区仅有逻辑隔离。
- 严禁接入外部安全钥匙（不探测、登记、保存关联信息或调用外部签名代理服务）。
- 页锁定、禁转储、系统凭据保护或传输校验失败时按规范收缩能力或停止受影响操作，严禁静默跳过保护或降级回退。

---

## 三、Git 身份、SSH 签名与禁 AI 署名红线

1. **本地 Git 身份隔离（严禁改全局配置）**：
   - **严禁修改全局 `~/.gitconfig`**，仅在当前仓库配置本地 Git 身份与签名：
     - `user.name = janssenkm`
     - `user.email = 230954673+janssenkm@users.noreply.github.com`
     - `user.signingkey = /home/yangsen/.ssh/id_ed25519.pub`
     - `gpg.format = ssh`
     - `commit.gpgsign = true`
     - `core.hooksPath = .githooks`
2. **严禁任何 AI / Claude / Anthropic 署名**：
   - 严禁在 Git Author/Committer 姓名或邮箱、Commit Message、PR 标题/正文或配置文件中出现 Claude、Anthropic 或任何 AI 署名。
   - 严禁附加 `Co-Authored-By:` 共同作者尾注、Anthropic 域邮箱、AI 工具自动生成署名尾标或任何会话链接（仅 `.githooks/*` 与校验规则中的拦截匹配模式除外）。
   - `.claude/settings.json` 必须保持 `attribution.commit: ""`、`attribution.pr: ""` 与 `sessionUrl: false`。
3. **本地 `.githooks` 防线**：
   - 仓库启用 `core.hooksPath = .githooks`，提供可执行脚本 `.githooks/commit-msg` 与 `.githooks/pre-push`。
   - `commit-msg` 和 `pre-push` 共用 [.githooks/commit-policy.sh](.githooks/commit-policy.sh)，检查作者、提交者、共同作者尾注、自动署名和提交标题。普通提交标题沿用组织的 Conventional Commits 格式，例如 `fix(ui): 修正键盘焦点顺序`。
   - `pre-push` 禁止直推或删除远端 `main`。钩子对开发分支新增的提交逐一执行 `git verify-commit`，无法枚举提交、缺少签名或验签失败时拒绝推送。已在 `origin/main` 或远端目标历史中的提交不重复验签。
   - SSH 验签优先使用 `gpg.ssh.allowedSignersFile`。未配置时，钩子从本仓 `user.signingkey` 指向的 `.pub` 文件临时构建信任清单。多人协作时请先核验公钥并配置可信签名人清单。
   - 执行 `python3 -m unittest discover -s tests -v` 可在隔离仓库中复核钩子。测试仅使用一次性密钥。

---

## 四、Issue 驱动、分支开发与高危 PR 纪律

1. **无 Issue 不开发（严禁擅自建/关 Milestone）**：
   - 任何正式代码、工作流或文档改动必须先有对应 Open 状态的 GitHub Issue（采用组织原生 5 种 Issue Type：`Task`、`Bug`、`Feature`、`Design`、`Spike`）。
   - 除非用户明确指令，**AI 严禁擅自创建、修改或关闭 Milestone**。
   - 开工前先通过 `gh api` 检查目标 Issue 原生 `blocked_by` 列表确认无未关闭阻塞项，并将原生 `status` 更新为 `In progress`。
2. **`gh` CLI `v2.46.0` 使用约束**：
   - 本环境 `gh` CLI 为 `v2.46.0`（`gh issue create` 不支持 `--type`/`--parent`，`gh issue view` 会触发已下线 `projectCards` 报错）。
   - 涉及 Issue Types、Issue Status、Dependencies（`blocked_by`）、Immutable Releases 与 Rulesets 操作时，统一使用 `gh api` 并附带请求头：
     `-H "Accept: application/vnd.github+json" -H "X-GitHub-Api-Version: 2026-03-10"`。
3. **严禁直推 `main` 与高危治理 PR 人工复核**：
   - 必须从最新 `origin/main` 切出短生命周期分支（如 `<issue>-<slug>`），通过 PR 以 Squash Merge 合入 `main`。
   - PR 标题遵守 Conventional Commits（`feat`/`fix`/`docs`/`ci`/`chore`/`refactor`/`test` + 可选 `(scope)` + `: 摘要`），正文必须包含 `Closes #<id>`。
   - **高危治理保护**：凡触及 `.github/workflows/`、`.githooks/`、`.claude/`、`AGENTS.md` 或 `tekal-gov` 策略的 PR，**严禁使用 `gh pr merge --auto`**。必须等待全部 CI 检查通过、人工核验 Diff 与本地校验无误后，再执行 `gh pr merge --squash --delete-branch`。
4. **SHA-256 仓库（64 位 OID）**：
   - 本仓为 Git SHA-256 仓库（64 位十六进制 Commit OID），脚本、Hook 与正则表达式严禁硬编码 40 位 SHA（应兼容 40 与 64 位，如 `[0-9a-fA-F]{40,64}` 或 `^0+$`），严禁混入 SHA-1 Submodule。
5. **`/staging/` 本地暂存区与密钥保护**：
   - M1+ 设计草稿、调研笔记与 L1 POC 实验统一放入 `staging/<Milestone>/<issue-id>-<short-slug>/`（未立项放 `staging/_inbox/`），详见 [staging/README.md](staging/README.md)。
   - 除 `staging/README.md` 外，`/staging/` 下其余文件均被 `.gitignore` 忽略，**严禁 `git add -f` 入库**。
   - 严禁提交任何明文 `.env`、`*.pem`、`*.key`、`*.p12`、API Key 或 Token。

---

## 五、GitHub Actions 2026 安全基线

- TekalApp 组织启用 `sha_pinning_required: true`，所有非本地 `uses:` **必须使用支持 Node.js 24 的版本并锁定至完整 40 位 Commit SHA**（附版本注释，例如 `# v7.0.1`）。
- Linux Runner 统一使用 Ubuntu 24.04 系列（`ubuntu-24.04` / `ubuntu-24.04-arm`）。
- 工作流顶层声明最小 `permissions`（默认 `{}` 或 `contents: read`），只读检出显式设置 `persist-credentials: false`，**严禁使用 `pull_request_target`**。
- `actions/github-script@v9` 为纯 ESM 运行时，脚本内禁止 `require('@actions/github')`。
- 正式发布工作流采用 **Draft-first** 模式以配合 **Immutable Releases**。
