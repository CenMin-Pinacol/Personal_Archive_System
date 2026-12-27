# 来源与证据（Source and Evidence）

**Source 与 Evidence 必须区分**：
- **Source**：信息从哪里来（用户口述、原始文件、文档、链接……）。
- **Evidence**：有什么材料能够证明信息（证书扫描件、报告、论文、照片、链接……）。

一条记录可以只有 Source 而没有 Evidence（例如尚无证明材料的经历），但绝不能没有 Source（信息必须有出处）。

## 1. Source 结构

```yaml
sources:
  - type: user_statement          # user_statement | document | file | url | other
    ref: 用户于 2026-12-27 的口述说明   # file/document：档案根目录相对路径；user_statement：描述+时间；url：链接
    note: ""                      # 可选
    captured_at: 2026-12-27       # 首次获知该信息的日期（ISO 日期）
```

| type | 说明 | `ref` 要求 |
|---|---|---|
| `user_statement` | 用户口述/文字提供 | 描述性文字 + 日期，如"用户于 2026-12-27 的说明"；必须填写 `captured_at` |
| `file` | 档案内原始文件（`00_Inbox/Raw/` 等） | 相对路径，文件必须存在 |
| `document` | 档案内文档 | 相对路径，文件必须存在 |
| `url` | 外部链接 | 非空 URL |
| `other` | 其他来源 | 非空描述 |

## 2. Evidence 结构

```yaml
evidence:
  - type: certificate             # certificate | report | publication | photo | link | other
    path: 03_Evidence/Certificates/20261227-sample-award.pdf   # 档案内相对路径；外部链接用 link 类型并填 URL
    description: 示例大学获奖证书扫描件
```

- 证明材料的副本按类别保存到 `03_Evidence/` 对应子目录：
  - `certificates/`（证书、获奖证明）
  - `reports/`（报告、成绩单、证明信）
  - `publications/`（论文、录用通知）
  - `other/`（照片、其他）
- 命名：`<YYYYMMDD>-<slug>.<ext>`（保留原扩展名）；原始文件仍保留在用户原位置，`03_Evidence/` 中保存副本。
- `evidence.path` 使用相对档案根目录的 POSIX 路径；指向档案内文件但不存在时校验 WARNING（V-12）。

## 3. 原始材料（Raw Input）管理规则

- 位置：`00_Inbox/Raw/`。
- 命名：`<YYYYMMDD>-<slug>.<ext>`；纯文本输入可保存为 `.md` 原文（逐字保留，不润色）。
- **只增不改不删**：原始材料被正式记录引用后不得删除或重命名；确需变更必须经用户确认并同步更新所有引用。
- **不要求转换成 Markdown**：尽量保留原始格式（图片、PDF、docx 等原样保存）。
- 原始材料不被正式记录引用时，可保留在 `00_Inbox/Raw/`，不得自动删除。

## 4. 追溯链

```text
Verified Record
  ├── sources[] ──▶ 00_Inbox/Raw/<file>  /  用户陈述记录  /  URL
  └── evidence[] ─▶ 03_Evidence/<category>/<file>  /  外部链接
```

- 正式记录的每一条 source/evidence 都必须能沿路径回溯到实际存在的文件或明确的陈述记录。
- 引用格式：始终使用相对档案根目录的 POSIX 路径；不得使用绝对路径、盘符路径或 `..` 越出档案根目录。
- 原始材料被正式记录引用后，必须在记录中保留追溯关系（即 `sources[].ref` / `evidence[].path` 指向它）。

## 5. 追溯性校验（配合 `shared/VALIDATION_RULES.md`）

| 校验项 | 级别 | 规则 |
|---|---|---|
| V-11 来源不可追溯 | ERROR / WARNING | `sources` 为空 → ERROR；file/document 引用文件不存在 → ERROR；url 为空 → ERROR；user_statement 缺 `captured_at` → WARNING |
| V-12 证据引用失效 | WARNING | `evidence[].path` 指向档案内路径但文件不存在 |

- 不得为了"通过校验"而编造来源或证据；无法追溯时如实报告，由用户补充。
- 新增/修改 source、evidence 属于修改正式档案，遵循"展示变更并确认"。
