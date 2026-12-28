# 数据模型（Data Model）

本文件定义 **Personal Archive（L3）** 正式记录的文件格式、三层数据模型、Core Schema、字段语义、命名与存放规则，以及草稿文件结构。

> **适用范围**：本文件仅适用于 Personal Archive。**Public Archive（L4/L5）使用独立 Schema 与独立数据模型**，见 `shared/PUBLIC_DATA_MODEL.md`（不扩展、不复用本文件的 Personal Schema 与记录类型）。

## 1. 文件格式约定

- 每条正式记录是一个 Markdown 文件：YAML front matter + Markdown 正文。
- **正文即 `content` 字段**：不在 front matter 中重复写入 `content`；正文为空视为缺失（校验 V-18）。
- 文件使用 UTF-8 编码，换行为 LF。
- YAML 中的路径一律使用相对于档案根目录的 POSIX 风格路径（如 `00_Inbox/Raw/20261227-xxx.md`），不得使用绝对路径。
- 时间戳使用带时区偏移的 ISO 8601：`YYYY-MM-DDTHH:MM:SS+08:00`。

## 2. 三层数据模型

1. **Core Schema**：所有正式记录必须遵循的核心字段（见第 3 节）。
2. **Record Type Schema**：不同记录类型的扩展字段，统一放在 front matter 的 `fields:` 块内，定义见 `shared/RECORD_TYPES.md` 与 `SCHEMA.yaml`。
3. **Custom Extensions**：用户自定义字段，统一放在 `extensions:` 块内，并必须先在 `06_System/SCHEMA.yaml` 的 `custom_extensions` 中声明（修改 Schema 需用户确认）。

约束：
- 核心字段名是保留字，不得重定义或改变其原有语义。
- 自定义扩展不得绕过隐私规则与确认/审核规则。
- 未在 `extensions:` 中声明的字段、或未在 SCHEMA 声明的扩展字段 → 校验 WARNING（V-15）。
- `type` 为 `other` 之外的类型，字段必须来自该类型在 SCHEMA 中的定义。
- 信息治理字段（`claims`、`conflicts`、`sensitivity` 等）的语义以 `shared/INFORMATION_GOVERNANCE.md` 为准；旧记录可缺省这些可选字段。
- 命名消歧：记录生命周期 `status`（`verified`/`archived`）与 claim 的 `verification_status`（外部证据核验状态）不同义；`visibility`（保密/导出维度）与 `sensitivity`（内容敏感等级 S0/S1/S2）为正交维度，不可混用。

## 3. Core Schema（正式记录，`01_Records/` 与 `02_Reflections/`）

| 字段 | 类型 | 必填 | 语义 |
|---|---|---|---|
| `id` | string | 是 | 记录唯一标识，格式 `<prefix>-<NNN>`（如 `res-001`），全档案唯一，分配后永不变更、永不复用 |
| `type` | enum | 是 | `education` / `research` / `project` / `activity` / `award` / `publication` / `skill` / `reflection` / `other` |
| `title` | string | 是 | 简短事实性标题 |
| `dates` | object | 是 | `{start, end, note}`，见第 4 节 |
| `status` | enum | 是 | 正式记录仅允许 `verified` / `archived`（草稿不写 `status`，而使用 `draft_status`，仅存于 `00_Inbox/Drafts/`） |
| `visibility` | enum | 是 | `private` / `restricted` / `public_candidate`，含义见 `shared/PRIVACY.md` |
| `summary` | string | 是 | 1~2 句事实性摘要，不含评价性夸张、不做推断 |
| `content` | Markdown 正文 | 是 | Front matter 之后的正文部分，按二级标题组织事实性小节 |
| `sources` | list | 是 | 信息来源，至少 1 条，结构见 `shared/SOURCE_AND_EVIDENCE.md` |
| `evidence` | list | 是 | 证明材料，无则为空列表 `[]`，结构见 `shared/SOURCE_AND_EVIDENCE.md` |
| `relations` | list | 是 | 与其他记录的关系，无则为 `[]`，结构见第 5 节 |
| `tags` | list<string> | 否 | 辅助检索标签（非事实内容），默认 `[]` |
| `fields` | object | 是 | 记录类型专属扩展字段（无内容写 `{}`），定义见 `shared/RECORD_TYPES.md` |
| `extensions` | object | 否 | 用户自定义扩展字段（需在 SCHEMA.yaml 的 `custom_extensions` 声明），默认 `{}` |
| `claims` | list | 否 | Claim 级依据与核验元数据（可选；结构见 `shared/INFORMATION_GOVERNANCE.md` §1；旧记录缺省视为 legacy；仅保留经确认的 claim） |
| `sensitivity` | enum | 否 | `S0` / `S1` / `S2`（缺省按 `S0`；与 `visibility` 正交，见 `shared/INFORMATION_GOVERNANCE.md` §3） |
| `created_at` | datetime | 是 | 首次成为正式记录的时间（置为 verified 的时刻） |
| `updated_at` | datetime | 是 | 最近一次修改时间；每次修改只与目标字段一并更新 |

说明：`status: verified|archived` 是记录生命周期，与 claim 的 `verification_status`（`verified` = 外部证据核验）不同义；`visibility`（private/restricted/public_candidate）与 `sensitivity`（S0/S1/S2）正交，不可混用。

## 4. `dates` 结构

```yaml
dates:
  start: 2024-2025      # YYYY | YYYY-MM | YYYY-MM-DD | YYYY-YYYY（academic_year）| null
  end: 2025-08          # 同上，或 present（进行中），或 null
  note: ""              # 可选：模糊时间描述，如“2025 年春季学期”
  precision: range      # 可选：day | month | year | academic_year | range
```

- 精度取值：`day`（`YYYY-MM-DD`）、`month`（`YYYY-MM`）、`year`（`YYYY`）、`academic_year`（`YYYY-YYYY`，如 `2024-2025`）、`range`（start/end 可用上述任一格式，可混合精度）。
- **向后兼容**：旧记录无 `precision` 时按值的格式表达粒度（原规则）；start 与 end 同时存在视为区间。
- `end: present` 表示当前仍在进行。
- 起止时间均未知时，必须填写 `note` 说明；`note` 也不可得 → 校验 WARNING（V-19），并且草稿阶段必须列入 `uncertainties`。
- `end` 早于 `start` → 日期逻辑冲突（校验 V-09）；有 `precision` 时格式须与精度一致（校验 V-08）。
- 无法确定的日期不得臆测填入；在草稿 `uncertainties` 中标注，用户确认后按确认结果填写或留 `null`。
- `academic_year` 的学期/季度细化写在 `note` 或记录 `fields.term` 中，不扩展日期值格式。

## 5. `relations` 结构

```yaml
relations:
  - record: proj-001
    relation: part_of
    note: ""            # 可选
```

关系类型词表（第一版固定）：

| relation | 含义（A → B 表示写在 A 的记录里） |
|---|---|
| `part_of` | A 是 B 的一部分（如某段研究经历属于某科研项目） |
| `contributes_to` | A 对 B 有贡献（如项目促成某奖项） |
| `derived_from` | A 派生自 B（如论文来源于项目） |
| `supports` | A 为 B 提供支持（如某记录佐证另一记录） |
| `related_to` | 一般关联 |
| `supersedes` | A 取代 B |

规则：关系只在本端声明即可，不要求目标记录声明反向关系；`record` 必须指向本档案中存在的记录 ID（否则校验 V-10 ERROR）；关系增删属于重要修改，需展示并确认。

## 6. 正式记录文件示例

```markdown
---
id: res-001
type: research
title: 示例多肽固相合成方法研究（本科生科研）
dates:
  start: 2025-03
  end: 2025-08
  note: ""
status: verified
visibility: private
summary: 在示例大学实验室参与多肽固相合成方法研究，负责固相合成实验。
tags: [多肽, 固相合成]
fields:
  role: 本科生科研助理
  organization: 示例大学化学系示例实验室
  research_area: 多肽化学
  methods: [固相合成, HPLC]
  contribution: 负责固相合成实验与产物纯化
  outcomes: []
relations:
  - record: proj-001
    relation: part_of
    note: ""
sources:
  - type: user_statement
    ref: 用户于 2026-12-27 的说明
    captured_at: 2026-12-27
  - type: file
    ref: 00_Inbox/Raw/20261227-sample-research.md
    captured_at: 2026-12-27
evidence: []
extensions: {}
created_at: 2026-12-27T15:30:00+08:00
updated_at: 2026-12-27T15:30:00+08:00
---

## 概述

（已确认的事实描述）

## 我的角色与贡献

（仅用户确认的角色与贡献）

## 具体工作

（细节）

## 成果与产出

（已确认的成果）
```

（以上仅为格式示例，示例内容为虚构占位。）

## 7. 文件命名与存放位置映射

目录命名遵循 `core/ARCHITECTURE.md` §3.1（一级目录 `编号_首字母大写`，二级子目录首字母大写不带编号）。记录文件与目录的对应关系如下：

| type | ID 前缀 | 存放目录 |
|---|---|---|
| education | `edu` | `01_Records/Education/` |
| research | `res` | `01_Records/Research/` |
| project | `proj` | `01_Records/Projects/` |
| activity | `act` | `01_Records/Activities/` |
| award | `award` | `01_Records/Awards/` |
| publication | `pub` | `01_Records/Publications/` |
| skill | `skill` | `01_Records/Other/` |
| academic_record | `acad` | `01_Records/Academic_Records/` |
| reflection | `refl` | `02_Reflections/` |
| other | `oth` | `01_Records/Other/` |

- 记录文件名 = `<id>.md`（如 `01_Records/Research/res-001.md`）。
- ID 序号按同前缀创建顺序递增（3 位起，超过 999 自然进位）；删除/合并的 ID 永不复用。
- 存放目录与类型映射以 `06_System/SCHEMA.yaml` 的 `record_types.<type>.directory` 为准，默认值与上表一致。

## 8. 草稿文件结构（`00_Inbox/Drafts/<draft_id>.md`）

草稿不是正式记录，只是待审核提案。文件名为 `<draft_id>.md`，`draft_id` 格式 `draft-<YYYYMMDD>-<NNN>`。**草稿不占用正式 ID**。

```markdown
---
draft_id: draft-20261227-001
draft_status: pending_review          # pending_review | needs_revision | accepted | rejected | deferred | archived
action: create                        # create | update
target_record: null                   # action=update 时填目标记录 ID
created_at: 2026-12-27T15:00:00+08:00
updated_at: 2026-12-27T15:00:00+08:00   # 可选
source_raw:
  - 00_Inbox/Raw/20261227-sample-research.md
visibility_suggestion: private        # Agent 建议值，以用户确认为准
sensitivity_suggestion: S0            # 可选：S0 | S1 | S2（缺省 S0）
intake:                               # 可选：本次采集来源信息（Phase 2）
  intake_id: intake-20261227-001
  persistent_sources: []
  temporary_sources: []
claims: []                            # 可选但推荐：Claim 级依据/核验（见 shared/INFORMATION_GOVERNANCE.md）
conflicts: []                         # 可选：冲突/口径差异（见 shared/INFORMATION_GOVERNANCE.md §4）
proposed:
  type: research
  title: ...
  dates: {start: 2025-03, end: 2025-08, note: ""}
  summary: ...
  tags: []
  fields: {...}
  sources: [...]
  evidence: [...]
  relations: [...]
uncertainties:
  - field: dates.start
    status: pending                   # pending（缺省）| unknown | not_applicable
    issue: 用户只说明“2025年3月”，未提供具体日期
    question: 开始日期是 2025-03（月份精度）吗？
open_questions: []
converted_to: null                    # 转换成功后填正式记录 ID（archived 时必填）
---

（草稿正文：仅基于输入提取的 content，待用户确认）
```

规则：
- `proposed` 中不得出现 `id`（新记录 ID 在确认后的 Conversion 阶段分配）、`status`、`created_at`、`updated_at`；`proposed` 不含 `content`，草稿 front matter 之后的正文即提议的 `content`。`proposed` 可包含 `tags`、`sources`、`evidence`、`relations`。
- 来源与核验：Draft 应记录 `claims`（basis / verification_status，针对具体 Claim）、`conflicts`、`uncertainties`、`sensitivity_suggestion`（详见 `shared/INFORMATION_GOVERNANCE.md`）。`proposed` 只包含依据支持的信息；推断/缺失/歧义不得写进 `proposed` 当作事实。
- 四类信息状态：
  - 已确认 → `proposed` 有值且 claims 的 `verification_status` ∈ {`verified`, `user_confirmed`}，不在 `uncertainties` 中；
  - 待确认 → `uncertainties[].status: pending`（缺省）或 claim `pending`；
  - 未知 → `uncertainties[].status: unknown`（对应值为 null/省略）；
  - 不适用 → `uncertainties[].status: not_applicable`（不得用猜测值填充）。
- 草稿生命周期 6 状态：`pending_review`（待审）→ `needs_revision`（需修改，Agent 修订后回 `pending_review`）；`accepted`（用户已接受，待转换）→ Conversion 成功后 `archived`（终态，`converted_to` 必填）；`rejected`（拒绝）；`deferred`（暂缓，可重新打开）。旧版草稿的 `accepted` 视为已转换终态（legacy），不改写；`confidence_marks` 为 legacy 字段，新草稿不生成。
- 转换（Conversion）遵循 `modules/personal-archive-manager/WORKFLOWS.md` §2.3 计划式转换：
  - `action: create` → 分配正式 ID、写入正式记录（`status: verified`、`visibility` 取用户确认值、`sensitivity` 取确认值），草稿 `draft_status: archived` 且 `converted_to: <formal-id>`；
  - `action: update` → 按 Maintain 规则修改目标记录，草稿 `draft_status: archived` 且 `converted_to: <target-id>`；
  - 用户拒绝 → `draft_status: rejected`。
- 草稿文件保留作为审计轨迹，不自动删除。
