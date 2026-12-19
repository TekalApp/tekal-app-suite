# 两库接入验收矩阵

[Suite #13](https://github.com/TekalApp/tekal-app-suite/issues/13) · M1 评审稿。只测试 Vault 和 Sync 的公开契约。案例编号在此定义，运行记录格式见第 6 节。除文末的文档检查，真实集成均未执行。

## 1. 夹具与观察点

A 为在任主控，B 为成员，C 从空白存储开始恢复。每个合成端有独立身份、受保护本机根、缓存和 Outbox，禁止共享身份文件或可信检查点。Local 只创建本机端和独立离线恢复环境。Synced 使用各自受限的模拟或真实测试根，不能携带生产凭据。运行前选择测试作用域，结束后丢弃一次性材料。

| 夹具 | 受控改变 | 只从公开接口取证 |
| --- | --- | --- |
| 小记录和自定义类型 | 换业务类型、增加可选字段、注入未知必需项 | 共同能力往返、原始字节保留或安全拒写 |
| 三块资产、同保护范围的固定资产 | 两者共享中间块，替换第二块或驱逐第一项 | 请求集合、已验证区间、固定资产所需的共享块仍在 |
| 跨域附件及仅本机条目 | 撤销出机许可，引用未授权附件 | 不扩大授权、不传本机明细，缺依赖可查 |
| 甲乙各一个同名资产 | 切换租户、重放旧游标、交换端点、保留旧回调 | 目标根外零发送，旧结果不进新接收端 |
| 缺依赖或分叉 | 隐藏一个块、倒序交付同序不同头 | 已确认本机内容仍可查，远端可读不能误报 |

测试驱动控制虚拟时钟和消息顺序。观察 STW 交付次数、Vault 的可见结果及受限接收端交付量。禁止直接读取密钥、内部缓存或修改两库私有记录。需要额外观测点时先回到定义仓明确接口。

## 2. 用例分组

| 编号与来源 | 操作 | 可观察判据 |
| --- | --- | --- |
| I1 · T01–T04 | 四库型各跑三档建库、保存、重开、备份和 C 空白恢复，另测错卡、签发中断、票据过期、主控复制与交接中断 | 逐组合报告解封、身份、最新性、覆盖及写权。Local 零网络，原事件不重复接纳，双签隔离 |
| I2 · T05–T08 | 盘满、改密中断、重放 CT、关闭 KAS，锁定时让迟到请求返回 | 已保存内容可重开，授权失效，未决写可查，旧视图零交付 |
| I3 · T09–T14 | 空队列后发现离线稿、已知分支遭隐藏、清理时新增引用、对比改密与重建后的旧材料 | 确认失效已知则停签，缺口或新引用阻止清理。旧材料只在承诺范围内可读 |
| I4 · T15–T16 | 换库、预算耗尽、长流暂停、源文件被替换 | 不跨库续租，资源受限，重新验证源后才续作 |
| I5 · T18 | 重放审计事件、丢回执、拒绝宿主持久化 | 结果按操作 ID 查询，缺少必要证据时不继续敏感请求 |
| I6 · T19–T22 | 新旧端往返、附件拒权、迁移中撤权、主控离线后租约到期 | 未知字段保留，域外不可读，越界上传停止，到期暂停发头且草稿保留 |
| I7 · T23–T24 | 同用户伪进程、端点替换、跨客户游标、清理到期 | 拒绝越权，日志无凭据及真实路径，到期不绕过保留义务 |
| I8 · T26 资源输入 | 对测试端点施加低配额并拒绝新写 | 两库返回可区分的待办状态，不覆盖上次完整结果 |
| I9 · 按需加载 | 仅取目录目标页，读单资产局部块，离线读缺块，驱逐缓存 | 不预取无关正文，区间认证后交付，离线缺口可见，固定共享块仍可读 |
| I10 · 同步故障 | 按 Sync F1–F10 回放本机目录，随后换 WebDAV 和 S3 | 各后端独立记录，失败项不得被另一后端成功抵消 |

I1–I10 是场景组。按适用范围叠加在 C1–C24 上，不要求每个组对每个后端机械执行。Local 中的网络场景只断言不会创建传输适配器，不触发配对、发现、同步或诊断外发。需要联网的正例不能用 Local 通过结果替代。

## 3. 固定组合

四种库型各跑严格、均衡和便捷三档，共 12 个逻辑组合。6 个 Local 各跑一次，其余 6 个 Synced 按 LocalFile、WebDAV 和 S3 分开，总计 24 个场景。每行都从空白环境开始。每对上游修订分别建报告，禁止沿用旧结果。

| 编号 | 作用域 | 范围 | 档位 | 后端 |
| --- | --- | --- | --- | --- |
| C1 | Unified | Local | 严格 | 无 |
| C2 | Unified | Synced | 严格 | LocalFile |
| C3 | Unified | Synced | 严格 | WebDAV |
| C4 | Unified | Synced | 严格 | S3 |
| C5 | Unified | Local | 均衡 | 无 |
| C6 | Unified | Synced | 均衡 | LocalFile |
| C7 | Unified | Synced | 均衡 | WebDAV |
| C8 | Unified | Synced | 均衡 | S3 |
| C9 | Unified | Local | 便捷 | 无 |
| C10 | Unified | Synced | 便捷 | LocalFile |
| C11 | Unified | Synced | 便捷 | WebDAV |
| C12 | Unified | Synced | 便捷 | S3 |
| C13 | Dedicated | Local | 严格 | 无 |
| C14 | Dedicated | Synced | 严格 | LocalFile |
| C15 | Dedicated | Synced | 严格 | WebDAV |
| C16 | Dedicated | Synced | 严格 | S3 |
| C17 | Dedicated | Local | 均衡 | 无 |
| C18 | Dedicated | Synced | 均衡 | LocalFile |
| C19 | Dedicated | Synced | 均衡 | WebDAV |
| C20 | Dedicated | Synced | 均衡 | S3 |
| C21 | Dedicated | Local | 便捷 | 无 |
| C22 | Dedicated | Synced | 便捷 | LocalFile |
| C23 | Dedicated | Synced | 便捷 | WebDAV |
| C24 | Dedicated | Synced | 便捷 | S3 |

每行检查创建、恢复材料验证、提交、重开、显式备份、空白恢复、试读及再备份。同步行另查断网、重连、读回和回收预演。Unified 同时放入两类合成资产，Dedicated 仅放一类并验证不会借用另一库权限。任何真实后端未就绪则受阻，模拟通过单列。

- **严格。** 分别移除口令或 RS，均须拒绝恢复，两个因子都在时仍须另验身份和密文。
- **均衡。** 用带 S1 记录的口令配 S2、配 S3、以及 S2 加 S3 各跑一次。重复卡、混代卡、口令缺对应 S1 记录时不能满足依赖它的组合。
- **便捷。** 单卡验证，未批准的无卡入口保持关闭。主控签名依旧单独重验。

每档再分别移除必要密文、替换身份锚点、隐藏最新检查点。区分解封、身份、最新性、覆盖和原库写权。核对备份后存在和不存在未出机稿件的两种全损情形。两者从同一份备份恢复时，都只能证明该快照的覆盖范围。

## 4. 五项结论不能串联为一个成功值

下表每行给定一个证据快照，所有行均已完成同一修订的本机持久提交。后两行在前一行基础上各改变一个条件。已证仅指匹配同一目标和对应时点的事实。冗余副本另有独立证据时才可计算 E5。任何 E5 都不产生远端删除调用。

| 输入 | E1 本机 | E2 原写应答 | E3 发布可读 | E4 独立备份 | E5 本机回收 |
| --- | --- | --- | --- | --- | --- |
| Local 完成提交，尚无备份 | 已证 | 不适用 | 不适用 | 未证 | 未证 |
| Synced 只有本机提交和写应答 | 已证 | 已证 | 未证 | 未证 | 未证 |
| 发头应答丢失，新任务重新核对完整头及依赖并通过授权 | 已证 | 未证 | 已证 | 未证 | 未证 |
| 已应答，发头后发现缺块 | 已证 | 已证 | 未证 | 未证 | 未证 |
| 原写有成功应答、分支可读且独立恢复完成，资产仍要求固定离线 | 已证 | 已证 | 已证 | 已证 | 未证 |
| 解除固定，有独立持久替代且所有保留检查通过 | 已证 | 已证 | 已证 | 已证 | 已证 |
| 上一行批准后新增写任务或保留清单变化 | 已证 | 已证 | 已证 | 已证 | 已失效 |

为同一事件重复投递和重启恢复，核实同一逻辑终态至多登记一次。E2 仅指表中原写，不能用另一次读取成功补造。历史已证事实和当前许可分开查询。未证项需附缺失原因，不能以零代替未知。

## 5. 对照 W1 和 Sync 调度

| 编号 | 结果标签 | 对应调度 | 接收端断言 |
| --- | --- | --- | --- |
| W1-A | Reconcile | F1 | 重启对账只安装一次，原应答未证 |
| W1-B | RejectDrift | F1 后变更同 ID 的摘要 | 冲突拒绝第二个写，不形成新修订 |
| W1-C | Fence | F5、F6 | 撤销先行时零交付，已交付则查原尝试，租约失效时不发头 |
| W1-D | RejectScope | F7、F10 | 跨客户越界零发送，身份错误无降级 |
| W1-E | HoldProof | F2、F4 | 缺依赖、异叉、错轮次或错阶段不确认 E3 |
| W1-F | KeepPartial | F3、F8 | 空页不清空目录，局部区间不推导全库状态 |
| V-Reach | Preserve | F9 | 引用候选已封闭时改用新 ID 或拒绝，真实远端删除调用为零 |

除 V-Reach 取自 Vault 仓 docs/design/verification.md 的保留不变量外，各行断言以 Vault 仓 docs/spec/wire.md 第 7 节共同判例的最低断言为规范来源，接收端断言为其在 Suite 侧的对应观测。

**撤销顺序。** 复用 Sync F5 的 K（排队检查）、S（交付）、A（响应到达）、C（消费）、R（撤销重开）。在 S 前、S 后、A 后分别暂停并等新代次生效后释放。KRSAC 要求后端零请求，KSRAC、KSARC 要求旧尝试至多交付一次，已交付的按原尝试对账，此后旧视图零交付、新视图零交付。首次与重试各跑三条。最后再以正常请求校验不会把全部拒绝误判为正确实现。

**同一任务分轮核验。** 对照 W1-E 与 F2，故意复用同一任务号。给两个不完整的 `round_id` 各交付不同子集，再用前置读取补后置缺口。验证宿主拒绝拼接。当前轮收到重复的 X 不能顶替 Y。只有当前授权下同一轮的头、清单、X、Y 都通过验证才允许记录 E3。

**退休窗口。** 对照 Vault RetireGate，在 B 回复最终挑战后注入未识别旧稿并隐藏失效通知。即使主控已提交决定，B 仍应拒绝本机清理，保留救援路径，接收端不能把“停止分发”映射成“全部清理”。再重放上轮确认、移除本轮 B 确认，主控不得以超时补齐。

**按需读取。** A 目标修订三块各 4096 字节，依次填入 0x41、0x42、0x43。读取 `[4090,4102)`，应交付 12 字节且各取前两块 6 字节，不请求第三块。替换第二块时该次交付为零。固定离线的另一资产共享第二块，仅移除 A 的可替代驻留后仍需以独立授权读到共享内容。

## 6. 运行记录

每个断言登记场景、上游完整修订、测试宿主版本、特性组合、环境、种子、输入变化、交付顺序、期望、实际、证据、负责人和重跑条件。只保存合成代号与脱敏观测。已知失败保留最小反例，重跑不覆盖失败历史。状态分未测、受阻、失败、通过，不适用的操作另附理由。

| 案例 | 组别 | 环境 | 输入与预期 | 实测 | 证据 |
| --- | --- | --- | --- | --- | --- |
| 示例 C7 | I9 | WebDAV | 跨块读取，第二块被替换，交付为零 | 未测 | 待执行 |

## 7. 文档交叉检查

下列脚本只读三仓 Markdown，不执行其中的代码，也不连接端点。核对 W1 的六个结果标签、各类编号、故障映射和 24 行组合。另在内存中分别改错标签、重复用例、遗漏最后一行、交换两组故障和错配来源。五次都应拒绝，即使编号总数不变。它无法判断正文语义、运行时授权或实现是否安全。

<details>
<summary>保存为 check_m1.py，传入 Vault、Sync、Suite 三个仓库根目录</summary>

```sh
python3 -I -B check_m1.py tekal-lib-vault.git tekal-lib-sync.git tekal-app-suite.git
```

```python
import itertools, re, sys
from pathlib import Path

def rows(source, pattern):
    result = {}
    for line in source.splitlines():
        if line.startswith("| ") and line.endswith(" |"):
            fields = [v.strip() for v in line[1:-1].split("|")]
            key = re.sub(r"^(T\d+) .+$", r"\1", fields[0].split(" · ")[0])
            if re.fullmatch(pattern, key):
                if key in result:
                    raise ValueError(("duplicate", key))
                result[key] = fields[1:]
    return result

def require(value, reason):
    if not value:
        raise ValueError(reason)

def check(wire, verification, transfer, backends, faults, suite):
    labels = ["Reconcile", "RejectDrift", "Fence", "RejectScope",
              "HoldProof", "KeepPartial"]
    expected = dict(zip(("W1-" + c for c in "ABCDEF"), labels))
    for name, doc in [("V1", wire), ("S1", transfer),
                      ("S3", faults), ("I1", suite)]:
        got = {k: v[0] for k, v in rows(doc, r"W1-\w+").items()}
        require(got == expected, (name, got))
    for doc, prefix, count in [(wire, "E", 5), (backends, "L", 6),
                               (faults, "F", 10), (suite, "I", 10)]:
        ids = {prefix + str(n) for n in range(1, count + 1)}
        require(set(rows(doc, prefix + r"\d+")) == ids, prefix)
    mapped = rows(verification, r"T\d+")
    require(set(mapped) == {f"T{i:02}" for i in range(1, 27)}, "source coverage")
    by_group = {}
    for group, first, last in re.findall(
            r"(?m)^\| (I\d+) · T(\d+)(?:–T(\d+))?", suite):
        for i in range(int(first), int(last or first) + 1):
            require(i not in by_group, ("overlap", i))
            by_group[i] = group
    require(set(by_group) == set(range(1, 27)) - {17, 25}, "integration scope")
    for i, group in by_group.items():
        refs = re.findall(r"\bI\d+\b", mapped[f"T{i:02}"][-1])
        require(group in refs, ("wrong source", i, group))
    def links(doc):
        return {k: (v[0], set(re.findall(r"\bF\d+\b", v[1])))
                for k, v in rows(doc, r"W1-\w+|V-Reach").items()}
    expected_faults = [("F1",), ("F1",), ("F5", "F6"), ("F7", "F10"),
                       ("F2", "F4"), ("F3", "F8"), ("F9",)]
    mapping = {k: (v, set(group)) for (k, v), group in zip(
        {**expected, "V-Reach": "Preserve"}.items(), expected_faults)}
    require(links(faults) == mapping == links(suite), "fault mapping")
    baselines = rows(suite, r"C\d+")
    expected_cases = {}
    for i, (scope, tier, backend) in enumerate(itertools.product(
            ("Unified", "Dedicated"), ("严格", "均衡", "便捷"),
            ("无", "LocalFile", "WebDAV", "S3")), 1):
        mode = "Local" if backend == "无" else "Synced"
        expected_cases[f"C{i}"] = [scope, mode, tier, backend]
    require(baselines == expected_cases, "24 cases")

v, s, a = (Path(arg) / "docs" for arg in sys.argv[1:])
paths = [v/"spec/wire.md", v/"design/verification.md", s/"spec/transfer.md",
         s/"spec/backends.md", s/"design/faults.md", a/"design/integration.md"]
sources = [p.read_text(encoding="utf-8") for p in paths]
check(*sources)
for index, orig, changed in [(2, "| W1-A | Reconcile |", "| W1-A | Drift |"),
                             (4, "| F8 |", "| F7 |"),
                             (5, "| C24 |", "| OMIT |"),
                             (5, "| F5、F6 |", "| F2、F4 |"),
                             (1, "Vault、Suite I1 |", "Vault、Suite I2 |")]:
    mutant = sources.copy()
    mutant[index] = mutant[index].replace(orig, changed, 1)
    if index == 5 and orig == "| F5、F6 |":
        mutant[index] = mutant[index].replace("HoldProof | F2、F4 |",
                                              "HoldProof | F5、F6 |", 1)
    require(mutant[index] != sources[index], ("mutation not applied", orig))
    try:
        check(*mutant)
    except ValueError:
        continue
    raise AssertionError(orig)
print("W1=6 E=5 F=10 L=6 I=10 T=26 C=24 mutations=5/5")
```

</details>
