# 校验规则（Validation Rules）

## 1. 原则

- 校验用于发现问题并报告；**Agent 无法判断的问题应当报告，不得擅自修复**。
- 任何修复（修改记录、补充字段、修正关系等）属于修改正式档案，需用户确认后按 Maintain 流程执行。
- 例外：`06_System/INDEX.md` 是纯派生导航数据，允许在告知用户后直接重建（校验 V-16 触发时）。
- 不得为了通过校验而编造数据（来源、日期、字段等）。
- 校验只读扫描 `01_Records/`、`02_Reflections/`、`00_Inbox/Drafts/`、`06_System/`、`03_Evidence/`、`00_Inbox/Raw/`、`04_Archive_History/`。

## 2. 校验项清单

| 编号 | 校验项 | 级别 | 检查内容 |
|---|---|---|---|
| V-01 | 必需核心字段缺失 | ERROR | 正式记录缺 `id`、`type`、`title`、`dates`、`status`、`visibility`、`summary`、`sources`、`evidence`、`relations`、`fields`、`created_at`、`updated_at` 任一（`content` 见 V-18） |
| V-02 | front matter 解析失败 | ERROR | YAML 无法解析、缺少 front matter、字段类型明显错误（如 `relations` 不是列表） |
| V-03 | ID 重复 | ERROR | 两条及以上正式记录使用同一 `id` |
| V-04 | ID / 文件名不合规 | ERROR | `id` 不符合 `<prefix>-<NNN>`；前缀与 `type` 不匹配；文件名 ≠ `<id>.md` |
| V-05 | 存放目录与类型不符 | ERROR | 记录实际所在目录与 `SCHEMA.record_types.<type>.directory` 不一致（`reflection` 必须在 `02_Reflections/`） |
| V-06 | 状态非法 / 未确认内容进入正式档案 | ERROR | `status` 不是 `verified`/`archived`（如 `draft`、`pending_review`、缺失）；`01_Records/` 或 `02_Reflections/` 中出现带 `draft_id`/`draft_status` 的草稿文件 |
| V-07 | 隐私等级缺失或非法 | ERROR | `visibility` 缺失或不属于 `private`/`restricted`/`public_candidate` |
| V-08 | 日期格式非法 | ERROR | `dates.start`/`dates.end` 不符合 `YYYY`、`YYYY-MM`、`YYYY-MM-DD`、`present`（仅 end）、`null`；`YYYY-MM-DD` 不是真实日期 |
| V-09 | 日期逻辑冲突 | ERROR / WARNING | `end` 早于 `start` → ERROR；`start` 晚于当前日期且无说明 → WARNING；`dates` 不是对象或缺少 `start`/`end` 键 → ERROR |
| V-10 | 关系引用失效 | ERROR / WARNING | `relations[].record` 不存在于正式记录 ID 集合 → ERROR；`relation` 不在词表 → WARNING；记录引用自身 → ERROR |
| V-11 | 来源不可追溯 | ERROR / WARNING | `sources` 为空 → ERROR；file/document 的 `ref` 文件不存在或不是相对路径 → ERROR；url 为空 → ERROR；user_statement 缺 `captured_at` → WARNING |
| V-12 | 证据引用失效 | WARNING | `evidence[].path` 指向档案内相对路径但文件不存在；`evidence[].type` 不在枚举 |
| V-13 | 高度相似重复记录 | WARNING | 同类型两条记录标题高度相似（或相同）且日期重叠/一致，或标题与主要实体（机构/角色）重叠 → 提示用户人工判断，**不得自动合并** |
| V-14 | 类型必填扩展字段缺失 | WARNING | `fields` 缺少该类型在 SCHEMA 中 `required: true` 的字段（或值为 `null`） |
| V-15 | 未声明字段 / 扩展 | WARNING | 正式记录出现 Core Schema 与类型 Schema 之外的顶层字段；`extensions` 中的键未在 `SCHEMA.custom_extensions` 声明 |
| V-16 | INDEX 与正式档案不一致 | WARNING | INDEX 缺少/多出记录条目，或记录的 id/title/status/visibility 与索引不符 → 可重建 INDEX |
| V-17 | 缺少变更记录 | INFO | 记录 `updated_at` 晚于 `created_at` 但 CHANGELOG 中找不到对应 `id` 的修改条目（仅提示，人工核查） |
| V-18 | 正文 content 为空 | ERROR | front matter 之后的 Markdown 正文为空或仅空白 |
| V-19 | 日期完全未知且无说明 | WARNING | `dates.start` 与 `dates.end` 均为 `null` 且 `dates.note` 为空 |
| V-20 | 待审核草稿滞留 | INFO | `00_Inbox/Drafts/` 中存在 `draft_status: pending_review` 的草稿（提示用户处理，不视为错误） |

补充检查（非编号，若发现直接报告）：
- 档案内不得出现指向档案根目录之外的路径（`..`、绝对路径、盘符路径）。
- `00_Inbox/Drafts/` 中的草稿不得带 `status: verified` 或出现在 `01_Records/`。
- `CONFIG.yaml` 若出现企图放宽边界的值（如 `privacy.default_visibility: public_candidate`）→ ERROR（违反 `core/PERMISSIONS.md` 第 5 节）。

## 3. 重复相似度判定指引（V-13）

满足以下任意两条即提示，等待人工确认：
1. `type` 相同；
2. `title` 完全相同，或规范化（去除空格/标点/括号补充）后相同，或字符相似度很高（如仅差"（重复录入）"等尾缀）；
3. `dates.start` 或 `dates.end` 相同，或时间段重叠；
4. 关键实体重叠：`fields.organization` / `fields.issuer` / `fields.venue` 等相同或高度相似。

处理：仅提示；合并需走 Maintain 的 Merge 流程（明确确认）。

## 4. 校验报告格式

```text
== VALIDATION REPORT ==
根目录：<path>
时间：<ISO 8601>
范围：正式记录 N 条（01_Records: a，02_Reflections: b），草稿 M 条

摘要：ERROR x | WARNING y | INFO z | 需人工判断 w

[ERROR] V-07 隐私等级缺失 — 01_Records/Research/res-003.md（id: res-003）
  说明：visibility 字段缺失
  建议：请用户确认该记录的隐私等级后由 Maintain 修改

[WARNING] V-13 高度相似重复记录 — res-001 与 res-002
  说明：同类型 research，标题高度相似，日期均为 2025-03 ~ 2025-08
  建议：请用户人工判断是否合并（需明确确认）

[INFO] V-20 待审核草稿滞留 — 00_Inbox/Drafts/draft-20261227-002.md
  说明：pending_review，等待用户确认

需人工判断：
  - <无法自动判断的问题，如实列出，不修复>
```

## 5. 修复策略

| 情况 | 处理 |
|---|---|
| 明确且可由用户一键确认的（如补 needed 字段、修正关系） | 展示具体修复建议与变更，经用户确认后按 Maintain 执行 |
| 需要用户提供信息（缺日期、缺来源） | 报告并提问，不猜测 |
| 模糊/冲突无法判断（如重复是否合并、日期以哪个为准） | 列为"需人工判断"，不处理 |
| INDEX 不一致（V-16） | 允许直接重建 INDEX 并告知用户 |
