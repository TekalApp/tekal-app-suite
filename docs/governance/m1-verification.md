# M1 两库接入契约与联验设计验证记录

- **关联 Issue**：[TekalApp/tekal-app-suite#13](https://github.com/TekalApp/tekal-app-suite/issues/13)
- **设计 PR**：[TekalApp/tekal-app-suite#16](https://github.com/TekalApp/tekal-app-suite/pull/16)
- **结项 Issue**：[TekalApp/tekal-app-suite#14](https://github.com/TekalApp/tekal-app-suite/issues/14)
- **验收日期**：2026-12-19
- **适用范围**：本仓 M1 设计文档，以及 Vault #11 到 #14、Sync #11 到 #13 的契约来源
- **基线版本**：2026-12-19 的 `PLAN.md` 与 `SECURITY_SPEC.md` v2.8

---

## 1. 审核范围与基线核对

本次审核覆盖 [m1.md](../design/m1.md) 与 [integration.md](../design/integration.md)。重点是四信任域宿主职责、两库调用方向、接入约束、验收矩阵、场景组、证据判定、故障对照与归责关系。

`PLAN.md` 与 `SECURITY_SPEC.md` 于 2026-12-19 由 v2.7 升到 v2.8。来源核对覆盖五处澄清：

1. `SECURITY_SPEC.md` §4.1 明确签发中断的举证方向。仅见 `SIGNING` 意图不得推断未签名；`RECOVERY_REQUIRED` 的出口以正向证据对账为准。
2. `SECURITY_SPEC.md` §4.1 明确单 Owner 库未列明门限的控制操作保持阻断。
3. `SECURITY_SPEC.md` §2.3 明确主控离线时，成员发布须有可独立核验的有效租约与当前授权。
4. `PLAN.md` Phase-1 交付物采用分阶段口径，即首发表、套件表、保留期限表。
5. `PLAN.md` Phase-2 退出条件中的无卡身份改为无卡直登候选的负例与关闭态验证。

## 2. 逐批执行结果审核、返工复审与复跑记录

两份设计文档的逐批执行结果审核、返工复审与复跑记录见 PR #16 评论区。PR #16 首轮审核通过，带 5 条不阻断的 P3（见本记录第 3 节）；返工复审结论为通过，未发现 P0。

首轮通过后，曾按其中一条备忘把 `integration.md` 第 105 行的 `round_id` 改成 `round`。返工复审发现 Vault `wire.md` 第 42 行的规范类型形状和第 55 行的正文均使用 `round_id`，第 7 节 W1-E 实验的元组定义中的 `round` 只是缩写，于是撤回。

PR #16 的提交列表显示三次提交：

| 提交 | 作用 |
| --- | --- |
| `166d1ebaf30fdf6600bc85757ed2e270c733ad98e15d237132fddde3c65fcddb` | 首轮提交 |
| `e74112e43685109ecc7930be71bf4f19c8e236c1f113ba7a9588cdb6aaa2f053` | 临时把 `round_id` 改为 `round` |
| `33b1d33043baf4aaff288c09ff000b53bc54a2711ccf2a6867d94d6bef64438e` | 撤回临时改动，恢复 `round_id` |

首轮提交、撤回后的头提交和合并提交 `4b92d84da7822ed0a0e30e8cf8977e8d821f5a18fb6d1ce0698a02ed2e5ef148` 中，两份文档的 blob 哈希逐项相同：

| 文件 | blob 哈希 |
| --- | --- |
| `docs/design/integration.md` | `bf46c77f29d19447f17c129872dfbddbe5ae01ac5df5c1f0e8bddc49657de9d1` |
| `docs/design/m1.md` | `78f7e80f742d9e83a60b6a2a416df61b7cf1c33305497dffc042afb58e88f6c6` |

因此，最终入仓的两份文档与首轮审核通过的版本逐字节相同。

## 3. P3 备忘

以下事项均不阻断本阶段交付。

1. `integration.md` 没有任何带条款号的基线引用。建议后续文档修订时补章节号。
2. `m1.md` 没有任何带条款号的基线引用。建议后续文档修订时补章节号。
3. `m1.md` 第 14 行把 Sync 的两份契约并在一行，没写文件名。建议后续补为 `docs/spec/backends.md` 与 `docs/design/faults.md`。
4. `integration.md` 第 113 行的运行状态词表没有基线“结果待核实”的对应槽位。建议后续联测记录设计时增加该状态，或明确记录映射。
5. Vault `wire.md` 第 7 节 W1-E 实验的元组定义使用缩写 `round`，与第 42 行和第 55 行的正式字段名 `round_id` 不一致。这一处在 Vault 仓，需要另行开 Issue 修正；本仓不处理，本次也未创建 Issue。

## 4. 跨仓对照与文档交叉检查

跨仓对照覆盖 Vault #11 到 #14、Sync #11 到 #13。三仓 W1-A 到 W1-F 的结果标签一致：

| 编号 | Vault `wire.md` | Sync `transfer.md` / `faults.md` | Suite `integration.md` |
| --- | --- | --- | --- |
| W1-A | Reconcile | Reconcile | Reconcile |
| W1-B | RejectDrift | RejectDrift | RejectDrift |
| W1-C | Fence | Fence | Fence |
| W1-D | RejectScope | RejectScope | RejectScope |
| W1-E | HoldProof | HoldProof | HoldProof |
| W1-F | KeepPartial | KeepPartial | KeepPartial |

2026-12-19 复跑使用以下三仓 `main` 的六份文档：

| 仓库 | main 提交 | 文档 |
| --- | --- | --- |
| Vault | `79a5cee149f6a334ece4819665546f7a2c5c7a42597cd9a2d6a41ba3c2df9731` | `docs/spec/wire.md`、`docs/design/verification.md` |
| Sync | `ae8c5fe8dae7b254cdc4910f188a1b7bc063f9f2278f7081dae5846dc84c05b7` | `docs/spec/transfer.md`、`docs/spec/backends.md`、`docs/design/faults.md` |
| Suite | `4b92d84da7822ed0a0e30e8cf8977e8d821f5a18fb6d1ce0698a02ed2e5ef148` | `docs/design/integration.md` |

脚本取自 `integration.md` 第 7 节，在临时目录中以 Vault、Sync、Suite 三仓根目录为参数运行。脚本只读 Markdown，不执行其中的代码，也不连接端点。输出为：

```text
W1=6 E=5 F=10 L=6 I=10 T=26 C=24 mutations=5/5
```

结果表明 W1-A 到 W1-F、E1 到 E5、F1 到 F10、L1 到 L6、I1 到 I10、T01 到 T26、C1 到 C24 的编号与映射闭合，五种故意改错的样本全部被拒绝。

`check_m1.py` 只核对文档之间的编号和映射，不能判断正文语义、运行时授权或实现是否安全。

## 5. Python 代码块统计

Suite 入仓文档中的 Python 代码块共 1 个：`integration.md` 1 个，`m1.md` 0 个。统计对象为三仓交叉检查所用的 Suite `main` 版本，匹配行首三个反引号加 `python` 的代码围栏。

Vault 与 Sync 的代码块数目见各仓 PR 的验证记录，本记录不代记。

## 6. 验证边界

- M1 只有文档评审，真实集成未执行。
- 24 个集成场景全部未测。
- 真实进程隔离、平台保护、WebDAV 与 S3 均未验证。
- Vault 与 Sync 两库尚无可编译实现，本仓的测试宿主还没有可接入的对象。
- `check_m1.py` 只核对文档之间的编号和映射，不能判断语义和实现是否安全。
- 产品开发不在 M1 范围内，启动条件没有定义。

## 7. 未决项索引

- C1 到 C24：全部未测，建议在两库可编译实现、Suite 测试宿主与运行环境就绪后，由后续联验里程碑逐项执行。
- I1 到 I10：全部未测，按适用范围叠加到 C1 到 C24，不与每个后端机械组合。
- 真实后端就绪条件：`integration.md` 第 67 行要求真实后端未就绪时保持受阻，模拟通过单列。
- 撤销顺序观测：`m1.md` 第 54 行要求只能观测网络返回时间时标记受阻，不能据此宣称发送与撤销有确定顺序。
- 真实进程隔离与平台保护：`m1.md` 第 27 行明确同进程模拟不能作为进程隔离实证。
- 失败项：两份文档当前没有已记录的实测失败项；文中的失败是预期拒绝判据，不是已经复现的运行失败。
- P3：见第 3 节，均不阻断；Vault `wire.md` 的缩写问题留在 Vault 仓另行处理。

## 8. 结项状态

2026-12-19 读取 GitHub 实际状态：M1 里程碑 [#3](https://github.com/TekalApp/tekal-app-suite/milestone/3) 为 `open`，#13 已关闭并为 `Done`，#14 在结项 PR 合并前保持开放。M1 设计文档已全部入仓；M2 尚未开始规划。该里程碑已于 2026-12-19 关闭。

M2 及后续阶段的规划草稿不入库，由各里程碑自行处理。期间建过的规划页入仓 Task [#15](https://github.com/TekalApp/tekal-app-suite/issues/15) 已按 `Not planned` 关闭。
