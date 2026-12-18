# 本地暂存区（staging）

本目录专门用于存放 M1+ 阶段的设计草稿、前置调研记录、原型对比笔记与本地一次性 POC 实验代码。

## 推荐目录骨架（按 Milestone / Issue 组织）

```text
staging/
├── README.md                         # 本说明文件（唯一被 Git 跟踪）
├── _inbox/                           # 尚未立项建 Issue 的零散想法与草稿
└── M1/                               # 对应里程碑编号（如 M1、M1.1、M2）
    └── 10-trust-domain-ipc/          # 命名格式: <issue-id>-<short-slug>/
        ├── notes.md                  # 过程草稿、接口对比笔记
        ├── design/                   # 界面设计稿与交互草图
        └── poc/                      # L1 本地一次性 POC 实验代码
```

## 规则说明

1. 除本 `README.md` 外，本目录下的所有文件与子目录均已通过根目录 `.gitignore`（`/staging/*`）忽略，不会提交到 Git 仓库。
2. 严禁使用 `git add -f` 将本目录下的临时草稿或实验文件强行纳入版本控制。
3. **过程与沉淀分离**：`staging/` 仅作本地过程工作台（不随仓库同步）；需要长期保留的架构决策、接口契约与调研结论，必须在对应 Issue 关闭前整理沉淀至正式文档目录（如 `docs/adr/`、`docs/design/` 或 `docs/spikes/`）。
4. 严禁在本目录存放任何明文 `.env`、私钥（`*.pem`、`*.key`）、API Key 或恢复秘密。
