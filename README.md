# tekal-app-suite

TekalApp 终端用户客户端套件仓库，承载后续桌面与移动端加密同步客户端的正式工程实现与仓内协作治理基建。

---

## 1. 项目定位与安全架构红线

- **仓库职责**：管理 `TekalApp/tekal-app-suite` 客户端代码、构建发布流水线及仓内研发治理规范。组织级治理基线与 Ruleset 模板由 [TekalApp/tekal-gov](https://github.com/TekalApp/tekal-gov) 统一维护，跨仓复用工作流与协作母版见 [TekalApp/.github](https://github.com/TekalApp/.github)。
- **四信任域安全边界**：M1+ 客户端设计与实现严格遵循 `SECURITY_SPEC.md` v2.7 定义的 `Topo-Brokered` 四信任域进程隔离模型（详见 [AGENTS.md](./AGENTS.md)）：
  - `KAS`（密钥与策略权威）：唯一可持有设备根 `DMK`、库根 `VMK`、按库分离设备身份私钥与恢复秘密的进程，负责会话密钥派生与控制授权签发。
  - `Data-Core`（数据面引擎）：按授权取得短期域密钥（`DoK` / `DEK`），处理加密索引、分块、清单、CRDT 与 Outbox，并以 `WASM-PSW` 隔离沙箱承载不可信解析实例。
  - `STW`（同步传输）：向当前库绑定端点搬运密文并校验 `KAS` 签发的短期授权，严禁接触数据解密密钥。
  - `UI`（渲染）：按对象与操作取得短时会话令牌 `CT` 展示内容，所有解析与终端输出按不可信内容处理。

---

## 2. SHA-256 仓库说明与本地开发配置

- **Git 对象格式**：本仓库为 **Git SHA-256 仓库**（`extensions.objectformat=sha256`，64 位十六进制 Commit OID）。
  - 仓库脚本、钩子与校验正则表达式必须兼容 40 位与 64 位对象 ID（如 `[0-9a-fA-F]{40,64}`），严禁硬编码 40 位长度校验或混入 SHA-1 Submodule。
  - 跨仓 `uses:` 锁定外部 SHA-256 仓库工作流同样采用完整 64 位 Commit SHA。
- **本地 Git 身份与钩子**：严禁修改全局 `~/.gitconfig`，仅在当前仓库配置本地身份、SSH 提交签名与钩子路径：
  - `user.name = janssenkm`
  - `user.email = 230954673+janssenkm@users.noreply.github.com`
  - `gpg.format = ssh`、`commit.gpgsign = true`、`user.signingkey = /home/yangsen/.ssh/id_ed25519.pub`
  - `core.hooksPath = .githooks`

### 本地提交与推送检查

提交标题遵循组织 [Conventional Commits 规则](https://github.com/TekalApp/tekal-gov/blob/main/docs/governance/issue-and-milestone-spec.md)，例如 `fix(ui): 修正键盘焦点顺序`。`commit-msg` 先检查标题、身份和消息，Git 随后生成签名。`pre-push` 复查新增提交并逐个执行 `git verify-commit`。范围读取或验签失败时停止推送。

SSH 验签优先使用已配置的 `gpg.ssh.allowedSignersFile`。单人开发未设置该项时，钩子使用本仓 `user.signingkey` 指向的 SSH 公钥文件（`.pub`）。如需推送其他维护者的提交，应先核实其公钥并配置可信签名人清单。分支历史不完整时先执行 `git fetch origin` 再重试。

本地和 `Project Build & Test` 都可通过以下命令复现 [Hook 测试](tests/test_hooks.py)。测试需要 Git、Bash、Python 3 和 OpenSSH 的 `ssh-keygen`，使用临时仓库和一次性密钥，不推送到远端。

```bash
python3 -m unittest discover -s tests -v
```

---

## 3. 仓内治理基础设施导航

| 类别 | 仓内路径 / 外部基线 | 用途说明 |
| --- | --- | --- |
| AI 协作事实来源 | [AGENTS.md](./AGENTS.md) | 仓内唯一 AI 协作规范、安全红线与流程基准 |
| 工具路由入口 | [CLAUDE.md](./CLAUDE.md) / [GEMINI.md](./GEMINI.md) / [.github/copilot-instructions.md](./.github/copilot-instructions.md) | 统一指向 `AGENTS.md` 并重申核心开发红线 |
| 禁署名配置 | [.claude/settings.json](./.claude/settings.json) | 保持 `attribution.commit: ""`、`attribution.pr: ""`、`sessionUrl: false` |
| 代码所有权 | [.github/CODEOWNERS](./.github/CODEOWNERS) | 默认所有权路由（`* @janssenkm`） |
| 本地 Git Hooks | [.githooks/commit-msg](./.githooks/commit-msg) / [.githooks/pre-push](./.githooks/pre-push) | 检查标题与署名，推送时验签并阻止直推 `main` |
| 本地暂存区 | [staging/README.md](./staging/README.md) | M1+ 设计草稿、调研笔记与一次性 POC 本地暂存规范（除 `README.md` 外均被忽略） |
| 占位构建与卫生检查 | [.github/workflows/ci.yml](./.github/workflows/ci.yml) | 提供 Required Check `Project Build & Test`（治理文件、文档链接与 Hook 回归检查） |
| 跨仓治理工作流 | [config-lint.yml](./.github/workflows/config-lint.yml) / [issue-governance.yml](./.github/workflows/issue-governance.yml) / [pr-acceptance-gate.yml](./.github/workflows/pr-acceptance-gate.yml) / [release.yml](./.github/workflows/release.yml) | 调用 `TekalApp/.github` 锁定 SHA 的 Reusable Workflows |
| 依赖更新配置 | [.github/dependabot.yml](./.github/dependabot.yml) | `github-actions` 周更分组策略 |
| M0 验收记录 | [docs/governance/m0-verification.md](./docs/governance/m0-verification.md) | 3 仓 Rulesets、安全开关、`audit_org_drift.py` 与本地 Hook 负例实测档案 |
| M0.1 复验记录 | [docs/governance/m0.1-verification.md](./docs/governance/m0.1-verification.md) | 提交签名和范围检查、远端阻断与恢复、单仓审计 |

---

## 4. 治理交付与复验

### M0 首轮验收

Milestone `M0`（`M0: tekal-app-suite 仓内治理基建`）已完成 `#1` ~ `#4` 全部交付与验收闭环：

1. **仓内 AI / Hooks / `/staging` 基建到位（`#1`）**：建立 `AGENTS.md`、多代理入口、`.claude/settings.json` 禁署名配置、`.githooks` 双重防线与 `/staging` 隔离区。
2. **跨仓 CI 与依赖治理接入（`#2`）**：4 套 Reusable Workflow Caller 全部锁定 `TekalApp/.github` 64 位 SHA-256 Commit，配置 `Project Build & Test` 与 Dependabot。
3. **Rulesets 与安全开关零漂移激活（`#3`）**：
   - `main-protection`（ID `29891750`，`active`）：强制 PR、仅 Squash 合并、强制线性历史，并绑定 3 项 Required Status Checks（`acceptance-gate / Acceptance Gate`、`config-lint / Config & Hygiene Lint`、`Project Build & Test`）。
   - `semver-tag-protection`（ID `29891752`，`active`）：保护 `refs/tags/v*.*.*` 禁止删除、更新与非快进修改。
   - 安全能力全开：Private Vulnerability Reporting `enabled: true`，并开启 `secret_scanning`、`secret_scanning_push_protection`、`dependabot_security_updates`、`vulnerability-alerts`、`automated-security-fixes` 与 `immutable-releases`。
   - M0 首轮三仓使用 `audit_org_drift.py` 实测 `Summary: total=94, ok=94, drift=0, skipped=0`。
4. **显式安全边界记录（`#3` / `#4`）**：
   - `required_approving_review_count: 0`：单人维护者防死锁边界，由强制 PR、仅 Squash、线性历史、作废旧审阅、未解决对话阻断、非归属变更额外审批与 3 项 Required Checks 构成等效门禁。
   - `required_signatures`：M0 阶段暂未在 Ruleset 启用；维护者账号已补登 SSH Signing Key（`id=1441396`），是否启用由 `TekalApp/tekal-gov` 评估兼容性后决定。

---

### M0.1 补充验收

[PR #11](https://github.com/TekalApp/tekal-app-suite/pull/11) 已补齐提交标题、身份、消息和推送前验签。5 组隔离回归通过。GitHub 在同一提交的三项必需检查运行时报告 `blocked`，全部通过后报告 `clean`。单仓只读审计 42 项全部通过，详见 [M0.1 复验记录](docs/governance/m0.1-verification.md)。

## 5. 当前活跃阶段指引

- **当前状态**：[M0](https://github.com/TekalApp/tekal-app-suite/milestone/1) 已归档。[M0.1](https://github.com/TekalApp/tekal-app-suite/milestone/2) 已完成提交与合并门禁复验，里程碑关闭由维护者确认。后续 `M1` 计划推进 `PLAN.md` 与 `SECURITY_SPEC.md` 归仓去品牌化梳理及 Phase-1 工程任务拆单。
- **标准研发准入流程**：
  1. 确认目标 Open Issue 的 `blocked_by` 均已关闭，并将其原生 `status` 更新为 `In progress`。
  2. 从最新 `origin/main` 切出短生命周期分支（`<issue>-<short-slug>`），严禁直推 `main`。
  3. 提交时确保 `.githooks` 与本地 SSH 签名生效，不含任何禁用 AI 署名、尾注或 `file` 协议本地链接。
  4. 提交 PR 时遵循 Conventional Commits 标题，正文使用 `Closes #<N>` 并完整勾选模板检查清单。
  5. 等待全部 3 项 Required Status Checks 绿灯且人工复核 Diff 后，执行 `gh pr merge <num> --squash --delete-branch`（触及工作流、Hook、`.claude/`、`AGENTS.md` 或治理策略的高危 PR 严禁使用 `--auto`）。
