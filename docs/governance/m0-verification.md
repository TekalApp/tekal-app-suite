# M0 阶段治理基线与 Rulesets 端到端验收记录

- **关联 Issue**：[TekalApp/tekal-app-suite#3](https://github.com/TekalApp/tekal-app-suite/issues/3)
- **验收日期**：2026-12-18
- **适用范围**：`TekalApp` 组织及其 3 个 M0 受管仓库（`TekalApp/.github`、`TekalApp/tekal-gov`、`TekalApp/tekal-app-suite`）
- **基线来源**：[TekalApp/tekal-gov](https://github.com/TekalApp/tekal-gov)（commit `57b59c6`）

---

## 1. 全组织 3 仓 Rulesets 激活状态核验

经 `provision_repo.py --all --dry-run` 与 GitHub REST API（`X-GitHub-Api-Version: 2026-03-10`）实测核验，组织内全部 3 个受管仓库的 `main-protection` 与 `semver-tag-protection` Rulesets 均处于 `active` 状态且无配置漂移：

| 仓库 | Ruleset 名称 | Ruleset ID | Target | Enforcement | 关键规则与 Required Status Checks |
| --- | --- | --- | --- | --- | --- |
| `TekalApp/.github` | `main-protection` | `29891113` | `branch` (`~DEFAULT_BRANCH`) | `active` | `deletion`、`non_fast_forward`、`required_linear_history`、`pull_request`（仅 Squash）、Checks: `acceptance-gate / Acceptance Gate`、`config-lint / Config & Hygiene Lint` |
| `TekalApp/.github` | `semver-tag-protection` | `29891114` | `tag` (`refs/tags/v*.*.*`) | `active` | `deletion`、`non_fast_forward`、`update` |
| `TekalApp/tekal-gov` | `main-protection` | `29891744` | `branch` (`~DEFAULT_BRANCH`) | `active` | `deletion`、`non_fast_forward`、`required_linear_history`、`pull_request`（仅 Squash）、Checks: `acceptance-gate / Acceptance Gate`、`config-lint / Config & Hygiene Lint`、`Governance Tools Unit Tests` |
| `TekalApp/tekal-gov` | `semver-tag-protection` | `29891745` | `tag` (`refs/tags/v*.*.*`) | `active` | `deletion`、`non_fast_forward`、`update` |
| `TekalApp/tekal-app-suite` | `main-protection` | `29891750` | `branch` (`~DEFAULT_BRANCH`) | `active` | `deletion`、`non_fast_forward`、`required_linear_history`、`pull_request`（仅 Squash）、Checks: `acceptance-gate / Acceptance Gate`、`config-lint / Config & Hygiene Lint`、`Project Build & Test` |
| `TekalApp/tekal-app-suite` | `semver-tag-protection` | `29891752` | `tag` (`refs/tags/v*.*.*`) | `active` | `deletion`、`non_fast_forward`、`update` |

---

## 2. 安全开关与 Private Vulnerability Reporting 核验

在当前 `main` 基线（`9d399e8b3bfa7eb44b1c9472ea3175c0bd378c4227f0065d5462cbaa648d07ff`）下，3 仓均已按声明式清单开启以下安全能力（并由 `audit_org_drift.py` 逐项确认）：

| 安全检查项 | `TekalApp/.github` | `TekalApp/tekal-gov` | `TekalApp/tekal-app-suite` | 校验接口 |
| --- | --- | --- | --- | --- |
| `private_vulnerability_reporting` | `enabled: true` | `enabled: true` | `enabled: true` | `GET /repos/TekalApp/<repo>/private-vulnerability-reporting` |
| `secret_scanning` | `enabled` | `enabled` | `enabled` | `GET /repos/TekalApp/<repo>` |
| `secret_scanning_push_protection` | `enabled` | `enabled` | `enabled` | `GET /repos/TekalApp/<repo>` |
| `dependabot_security_updates` | `enabled` | `enabled` | `enabled` | `GET /repos/TekalApp/<repo>` |
| `vulnerability-alerts` | `enabled` (HTTP `204`) | `enabled` (HTTP `204`) | `enabled` (HTTP `204`) | `GET /repos/TekalApp/<repo>/vulnerability-alerts` |
| `automated-security-fixes` | `enabled` (`True`) | `enabled` (`True`) | `enabled` (`True`) | `GET /repos/TekalApp/<repo>/automated-security-fixes` |
| `immutable-releases` | `enabled: true` (`enforced_by_owner: false`) | `enabled: true` (`enforced_by_owner: false`) | `enabled: true` (`enforced_by_owner: false`) | `GET /repos/TekalApp/<repo>/immutable-releases` |
| `object_format.sha256` | 64 位 SHA-256 (`4f2bf682e976...`) | 64 位 SHA-256 (`57b59c69a63f...`) | 64 位 SHA-256 (`9d399e8b3bfa...`) | `commits/main` OID 长度校验 |

---

## 3. 全组织漂移审计（`audit_org_drift.py`）实测摘要

执行 `tekal-gov` 仓库中的只读全组织漂移审计脚本（范围覆盖组织配置 `org:TekalApp` 16 项、`.github` 26 项、`tekal-gov` 26 项、`tekal-app-suite` 26 项）：

```text
Summary: total=94, ok=94, drift=0, skipped=0
```

- **退出码**：`0`
- **结论**：组织级 Actions 安全策略、Issue Types（`Task` / `Bug` / `Feature` / `Design` / `Spike`）、3 仓合并策略、SHA-256 对象格式、安全开关及全部 6 个 Rulesets 均与声明基线零漂移一致。

---

## 4. 本地 `.githooks` 负例验收记录

仓库本地已启用 `core.hooksPath=.githooks`，并在当前 `main`（HEAD `9d399e8b3bfa7eb44b1c9472ea3175c0bd378c4227f0065d5462cbaa648d07ff`）上完成了两项负例拦截实测（测试用临时提交信息文件位于系统临时目录，验证后即行清理）：

1. **[`.githooks/commit-msg`](../../.githooks/commit-msg) 禁用共同作者尾注拦截**
   - **测试输入**：向临时提交信息文件写入包含指向 AI/Anthropic 共同作者尾注与禁用邮箱域的测试信息后执行 `./.githooks/commit-msg <tmpfile>`。
   - **实际输出**：
     ```text
     拦截：提交信息中包含指向 AI / Claude / Anthropic 的 Co-Authored-By 署名。
     请删除该共同作者尾注后再提交（或执行 git commit --amend 修改）。
     ```
   - **退出码**：`1`（成功拦截）

2. **[`.githooks/pre-push`](../../.githooks/pre-push) 禁止直推 `main` 拦截**
   - **测试输入**：
     `printf 'refs/heads/main %s refs/heads/main %s\n' "$HEAD_OID" "$HEAD_OID" | ./.githooks/pre-push origin git@github.com:TekalApp/tekal-app-suite.git`
   - **实际输出**：
     ```text
     拦截：禁止直接向远端 main 分支推送！请基于开发分支提交 Pull Request。
     ```
   - **退出码**：`1`（成功拦截）

---

## 5. 显式安全边界说明

1. **`required_approving_review_count: 0`（单人维护者防死锁设计）**
   - `TekalApp` 当前为单人维护者组织；GitHub 不允许 PR 作者批准自己的 Pull Request，若在单人阶段设置 `required_approving_review_count >= 1` 将导致所有 PR 无法合并而死锁。
   - 因此当前 Ruleset 有意将 `required_approving_review_count` 设为 `0`，同时通过 **强制 Pull Request**、**仅允许 Squash 合并（`allowed_merge_methods: ["squash"]`）**、**强制线性历史（`required_linear_history`）**、**新推送作废旧审阅（`dismiss_stale_reviews_on_push: true`）**、**未解决审阅对话阻断（`required_review_thread_resolution: true`）**、**非归属变更额外审批（`require_extra_approval_for_unattributed_changes: true`）** 与 **3 项 Required Status Checks（`strict_required_status_checks_policy: true`）** 构成等效门禁。待引入第二名具备合并权限的维护者后，再统一上调审批人数。

2. **`required_signatures`（M0 Ruleset 暂缓启用边界）**
   - 制定 M0 Ruleset 基线时，`gh api users/janssenkm/ssh_signing_keys` 尚未登记任何 SSH Signing Key（仅存在 Authentication Keys）；若在未登记 Signing Key 时开启 `required_signatures`，将导致网页端 Squash 合并或本地提交校验链路受阻，因此 M0 阶段在 `tekal-gov` 模板中暂缓启用该规则。
   - 补充实测记录：本地 3 仓均已配置 `gpg.format=ssh`、`commit.gpgsign=true` 与 `user.signingkey=/home/yangsen/.ssh/id_ed25519.pub`；且在本次验收时查询 `gh api users/janssenkm/ssh_signing_keys` 已可见新登记的 Signing Key（`id=1441396`，`title=janssenkm-ed25519-signing`，`created_at=2026-12-18T17:46:35.989+08:00`）。后续可在 `tekal-gov` 仓库评估后统一开启 `required_signatures` 并同步 3 仓 Rulesets。
