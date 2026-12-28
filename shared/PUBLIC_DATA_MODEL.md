# Public Archive 数据模型（Public Data Model）

本文件定义 **Public Archive（L4/L5）** 的独立数据模型、审核状态机、发布状态、类型注册表与来源映射规范。Public Archive 使用独立 Schema（`<Public 根>/06_System/PUBLIC_SCHEMA.yaml`），**不扩展也不复用** Personal Archive 的 `SCHEMA.yaml`；Personal 数据模型见 `shared/DATA_MODEL.md`（仅适用于 L3 私有档案）。

相关规则：`modules/public-archive-manager/MODULE.md`、`modules/public-archive-manager/WORKFLOWS.md`、`shared/PUBLIC_GOVERNANCE.md`、`shared/PRIVACY.md`、`shared/INFORMATION_GOVERNANCE.md`、`shared/VALIDATION_RULES.md` §2.3（PV 校验）。

## 1. 文件格式约定

- 每条 Public 记录是一个 Markdown 文件：YAML front matter + Markdown 正文，存放于 `<Public 根>/01_Records/<id>.md`（平铺，无类型子目录；分类由 `type` / `category` 表达，见 §6）。
- **正文即 `content` 字段**：不在 front matter 中重复写入 `content`；正文为空视为缺失（校验 PV-18）。
- 文件使用 UTF-8 编码，换行 LF。
- 路径一律使用相对于 Public 工作区根目录的 POSIX 风格路径（如 `04_Assets/Images/example.jpg`）；不得使用绝对路径、盘符或 `..` 越出工作区。
- 时间戳使用带时区偏移的 ISO 8601：`YYYY-MM-DDTHH:MM:SS+08:00`；`last_reviewed`、`dates` 使用日期格式 `YYYY-MM-DD`（`dates` 可为 `YYYY-MM` / `YYYY`）。
- **ID 命名空间**：Public 记录 ID 统一为 `pub-<NNN>`（如 `pub-001`）；`sources` 与 `SOURCE_MAP` 中 `record` 字段一律是 Personal 记录 ID（如 `res-001`）。两者属于独立命名空间（Personal 的 `publication` 记录也使用 `pub` 前缀，请注意字段语义区分）。

## 2. Core Schema（Public 记录）

```markdown
---
id: pub-001
type: experience
category: research
title: <公开标题>
summary: <1~2 句公开摘要>
dates:
  start: 2025-03
  end: 2025-08
  note: ""
review_status: draft
fields:
  role: <角色>
  organization: <机构>
sources:
  - res-001
verification_note: null
assets: []
tags: []
publications: []
last_reviewed: null
review_note: null
approved_at: null
created_at: 2026-12-28T03:00:00+08:00
updated_at: 2026-12-28T03:00:00+08:00
---

（正文即公开内容 content）
```

| 字段 | 类型 | 必填 | 语义 |
|---|---|---|---|
| `id` | string | 是 | `pub-<NNN>`，全 Public 工作区唯一，永不变更、永不复用 |
| `type` | string | 是 | 内容类型 `type_id`，必须是 `PUBLIC_TYPES.yaml` 中 `status: active` 的类型 |
| `category` | string / null | 否 | 开放内容领域标签（如 `research`、`academic`、`leadership`、`service`、`teaching`、`media`、`other`）；不固定枚举 |
| `title` | string | 是 | 公开标题（简短事实性，不夸大） |
| `summary` | string / null | 否 | 1~2 句公开摘要 |
| `dates` | object / null | 否 | `{start, end, note}`；值格式 `YYYY` / `YYYY-MM` / `YYYY-MM-DD`，`end` 可为 `present`，未知为 `null`；不臆测 |
| `review_status` | enum | 是 | `candidate` / `draft` / `review` / `approved` / `withdrawn` / `archived`（审核状态，见 §3） |
| `fields` | object | 是 | 类型专属扩展字段（按 `PUBLIC_TYPES.yaml` 该类型定义；无内容写 `{}`） |
| `sources` | list<string> | 是 | 关联 Personal 记录 ID 列表；可为 `[]`（无 Personal 来源） |
| `verification_note` | string / null | 条件 | `sources` 为空时必须说明事实核验依据（如"用户于 2026-12-28 确认"），不得编造来源 |
| `assets` | list | 是 | 公开资产引用；无则 `[]`；每项 `{type: image\|document\|other, path: 04_Assets/..., description: ""}` |
| `tags` | list<string> | 否 | 辅助标签（默认 `[]`） |
| `publications` | list | 是 | 外部发布/导出状态（每个条目结构见 §4，含 `content_stale`）；无则 `[]` |
| `last_reviewed` | date / null | 是（键存在） | 最近审核/复核日期；未审核为 `null` |
| `review_note` | string / null | 否 | 最近审核/修改/撤回的简要备注 |
| `approved_at` | datetime / null | 否 | 用户批准时间；仅 `approved` 状态可非空（见 §3） |
| `created_at` | datetime | 是 | 创建时间 |
| `updated_at` | datetime | 是 | 最近修改时间（仅与目标字段一并更新） |

说明：
- Core 字段名是 Public 保留字；`fields` 中不得重定义核心字段语义。`fields` 仅允许使用该类型在 `PUBLIC_TYPES.yaml` 中声明的 `required_fields` / `optional_fields`（未声明字段不允许，见 §6.6 与 PV-06）。
- **Reflection 边界**：Personal 中 `type: reflection` 的记录永不作为 Public 来源；调整其隐私/敏感等级不构成公开授权。Reflection 可作为事实线索或写作素材，但须先在 Personal Archive 中独立核实并形成适当的非 `reflection` 正式记录，再经 Select → Transform → Review 用户明确批准。
- 公开表达内容规则（不得夸大、不得编造、不得直接引用受限来源、`[待确认：…]` 占位符等）见 `modules/public-archive-manager/WORKFLOWS.md` §3 与 `shared/INFORMATION_GOVERNANCE.md` §7。
- 枚举集中声明在 `PUBLIC_SCHEMA.yaml` 的 `enums`：`review_status`、`publication_status`、`publication_target`、`export_target`、`source_relation`、`type_status`、`asset_type`。

## 3. 审核状态机（`review_status`）

> 治理概念映射（**不新增或替换状态**）：Candidate = 候选清单层概念（不占 `pub-ID`，正常流程不产出带 `candidate` 状态的记录）；Pending Review = `draft`（编辑/退回）与 `review`（已提交待审核）；Rejected = 映射现有 `archived`（`review_note` 记录原因）；Published = 由 `publications[]` 表达的外部发布事实，不是审核状态；Withdrawn/Archived 沿用现行。完整政策见 `shared/PUBLIC_GOVERNANCE.md` §4。

| 状态 | 含义 | 存放/使用 |
|---|---|---|
| `candidate` | 候选（已识别但尚未形成公开表达） | 仅作为 `00_Inbox/Candidates/` 候选清单的逻辑状态（不占 `pub` ID）；`01_Records/` 记录从 `draft` 开始（历史遗留 `candidate` 骨架记录按同规则校验） |
| `draft` | 公开表达草稿（未提交/已退回修改） | `01_Records/pub-NNN.md`；可编辑；不可导出/发布 |
| `review` | 已提交、待用户审核 | `01_Records/pub-NNN.md`；不可导出/发布 |
| `approved` | 用户明确批准，可作为公开内容使用 | `01_Records/pub-NNN.md`；可被 Export；**不等于已发布** |
| `withdrawn` | 已从 Public Archive 撤回 | `01_Records/pub-NNN.md`；保留历史；不可导出；重新启用需重新 Review |
| `archived` | 归档终态（拒绝/退役） | `01_Records/pub-NNN.md`；保留历史；不再使用 |

允许流转（`01_Records/` 正常从 `draft` 开始；`candidate` 仅存在于 `00_Inbox/Candidates/` 候选清单）：

```text
draft ──▶ review ──▶ approved ──▶ withdrawn ──▶ archived
  ▲          │            │            │
  │          ├──▶ draft   ├──▶ review（内容修改：清除 approved_at；active publications 置 content_stale=true）
  │          └──▶ archived└──▶ archived
  └──（Review 要求修改退回 draft；draft 可重新提交 review）
withdrawn ──▶ review（重新启用；如存在 active publications 同样置 content_stale=true，需重新批准）
archived 为终态（需要再次使用时新建记录并走完整流程）
```

规则：
1. **Agent 永远不能自行将记录置为 `approved`**：只有 Review 工作流在用户明确批准该具体 `pub-ID` 后才可写入 `approved` 与 `approved_at`（禁止把 `public_candidate`、来源可核验或用户曾公开类似内容当作批准）。
2. `approved`/`withdrawn`/`archived` 的 `last_reviewed` 必须非空；`approved` 的 `approved_at` 必须非空。
3. 非 `approved` 状态（`candidate`/`draft`/`review`/`withdrawn`/`archived`）的 `approved_at` 必须为 `null`；从 `approved` 修改内容回到 `review` 或撤回时清除 `approved_at`。
4. 只有 `approved` 可进入 Export；其余状态（含 `withdrawn`/`archived`）一律排除。**重新审核期间保留的 `publications[]` 仅是历史发布事实记录，不代表当前内容已批准或可再次导出**（PV-17）。
5. **重新审核与外部发布**：`approved` 内容经用户发起修改后回到 `review`（Review 要求修改时可为 `draft`）时：**不得删除、伪造或重置 `publications[]` 历史**；将所有 `status ∈ {exported, published}` 的条目 `content_stale` 置为 `true`，保留原 `status`/`url`/`published_at`/`withdrawn_at`/`note`。这表达：① 当前内容需要重新审核；② 外部已有版本仍存在（状态不变）；③ 外部版本可能与当前待审内容不一致。
   - 重新审核批准（`review → approved`）**不自动清除** `content_stale`，也不自动重新导出或对外更新；批准输出中必须提示 stale 条目，由用户决定重新导出（WORKFLOWS §5）或自行更新外部平台并确认（WORKFLOWS §6.4）后清除。
   - `draft`/`review` 记录仅当所有 `exported`/`published` 条目均 `content_stale: true` 时才允许保留 active 发布条目；`candidate` 不得有 active 发布条目；未标记 stale 的 active 条目出现在未批准记录中按 PV-17 ERROR 处理。
6. **Withdraw 前置**：从 Public Archive 撤回仅适用于 `review_status: approved` 的记录（草稿/待审放弃走 Review 拒绝 → `archived`；`archived` 为终态）。撤回不删除记录文件与 `publications[]` 历史；重新启用需经 `withdrawn → review → 用户重新批准`。
7. 状态变化属于写入：追加 `CHANGELOG.md`，必要时更新 `PUBLIC_INDEX.md`、`PUBLISH_LOG.md`。

## 4. 外部发布状态（`publications[]`）

与 `review_status` **相互独立**。`publications[]` 记录真实发生过的导出、发布与撤回事实/状态（事件历史另见 `PUBLISH_LOG.md`），不应因为内容进入重新审核而删除或伪造历史。一条 Public 内容可以：尚未发布（`publications: []`）、已导出为文件、已发布到个人网站、同时发布到多个外部平台、从某个平台撤回而仍保留在 Public Archive、或从 Public Archive 撤回整条。

```yaml
publications:
  - target: website          # resume | statement | website | portfolio | github | linkedin | other
    status: published        # exported | published | withdrawn
    content_stale: false     # 可选（缺省 false）；true = 外部/导出内容可能早于当前记录内容
    url: null
    published_at: 2026-12-28
    withdrawn_at: null
    note: ""
```

| 字段 | 说明 |
|---|---|
| `target` | 场景/平台：`resume`（简历）、`statement`（个人陈述）、`website`（个人网站/主页内容）、`portfolio`（作品集）、`github`、`linkedin`、`other` |
| `status` | `exported`（已导出到 `05_Exports/`；仅允许 `resume/statement/website/portfolio`）/ `published`（已对外发布，由用户本人执行后登记）/ `withdrawn`（已从该平台撤回） |
| `content_stale` | boolean，可选，缺省 `false`；`true` 表示该 target 的导出/已发布内容可能早于当前记录内容（例如记录修改后进入重新审核、或重新批准后尚未重新导出/更新外部内容）；仅对 `exported`/`published` 条目有意义，`withdrawn` 条目忽略/应为 `false` |
| `url` | 可选：发布链接 |
| `published_at` | 可选；`status: published` 时建议填写 |
| `withdrawn_at` | 撤回时间（`status: withdrawn` 时填写） |
| `note` | 可选备注 |

规则：
- 无条目 = 尚未导出/发布。
- **正常导出/发布**：Export 生成的本地导出条目 `status: exported`、`content_stale: false`；`published` 条目仅在用户告知已实际发布后登记（展示变更并确认；`content_stale: false`）；Agent 不执行任何外部发布动作。
- **内容修改重新审核**：`approved` → `review`（或 `draft`）时，保留所有既有条目与状态/日期，仅将所有 `status ∈ {exported, published}` 条目的 `content_stale` 置为 `true`；不得删除历史条目，也不得把 `published` 改成 `exported` 或 `withdrawn`。
- **重新批准后**：`review_status: approved` 不自动清除 `content_stale`。如有 `content_stale: true` 的 active 条目，工作流必须提示用户：外部/导出内容可能为旧版本，需按 WORKFLOWS §5 重新导出和/或由用户自行更新外部平台后确认（WORKFLOWS §6.4）再清除 `content_stale`。
- **重新导出（WORKFLOWS §5）**：
  - 目标条目 `status: exported` → 更新同条目 `content_stale: false`（本次导出为新版本）；
  - 目标条目 `status: published` → 保留其 `status: published`、`url`、`published_at` 与 stale 标记（本地导出不会更新外部平台；外部版本仍需用户更新后确认）；
  - 目标条目 `status: withdrawn` 或无同 target 条目 → 追加新条目 `{target: <export_target>, status: exported, content_stale: false, url: null, published_at: null, withdrawn_at: null, note: ""}`（保留 withdrawn 历史）。
- **外部平台更新确认**：用户告知已更新外部平台内容 → 展示变更并确认后，将对应 `published` 条目 `content_stale: false`、`published_at` 更新为本次日期（可在 `note` 注明）并追加 `PUBLISH_LOG.md`；`review_status` 不变。
- **平台撤回**：条目 `status: withdrawn`、`withdrawn_at: <日期>`、`content_stale: false`，**保留该条目及历史字段**；`review_status` 可保持 `approved`；不执行外部删除；如后续重新发布同 target，经用户确认后更新为 `published`（新 `published_at`）或追加新条目并在 `PUBLISH_LOG.md` 留痕。
- **从 Public Archive 撤回整条**：`review_status: withdrawn`；**不自动删除或修改 `publications[]` 条目**（active 条目保持原状态；PV-17 对 `withdrawn`/`archived` 仍有 active 条目报 WARNING，提醒外部内容可能仍在）。仅当用户确认外部已撤下后，逐条更新为 `status: withdrawn`、`withdrawn_at`、`content_stale: false` 并记 `PUBLISH_LOG.md`。
- **合法性**：`candidate` 不得有 `exported`/`published` 条目；`draft`/`review` 仅允许全部 active 条目 `content_stale: true`（重新审核中的历史发布）；`approved` 允许 active 条目，其中 `content_stale: true` → WARNING（需重新导出/更新外部）；`withdrawn`/`archived` 仍有 active 条目 → WARNING（见 PV-17）。
- 所有导出/发布/更新确认/撤回/归档事件追加记录到 `06_System/PUBLISH_LOG.md`（只追加、不含敏感内容；格式见 §7）。

## 5. 来源映射（`06_System/SOURCE_MAP.yaml`）

```yaml
source_map_version: "0.1"
updated_at: 2026-12-28T03:00:00+08:00
mappings:
  pub-001:
    sources:
      - record: res-001        # Personal 记录 ID
        relationship: primary  # primary | supporting | reference | derived
        note: ""
    last_checked: 2026-12-28T03:00:00+08:00
    pending_review: false
    change_note: null
```

- 每条 `01_Records/` 记录必须有映射条目（即使 `sources: []`）；记录 `sources` 集合须与映射 `sources[].record` 集合一致。
- 支持一条 Public 关联多条 Personal 记录（多条 `sources` 项）；支持多条 Public 共享同一 Personal 记录（多个映射条目）。
- `pending_review: true` 表示 Personal 来源发生变化、需要用户复核；Maintain 只标记与提醒，**不自动覆盖**已审核/已发布内容。
- 无 Personal 来源的公开内容：`sources: []`，同时在记录 `verification_note` 说明核验方式。
- 来源变化检测、复核与校验规则见 `modules/public-archive-manager/WORKFLOWS.md` §6 与 `shared/VALIDATION_RULES.md` PV-10 ~ PV-12。

## 6. 类型注册表（`06_System/PUBLIC_TYPES.yaml`）

开放式分类体系的核心：**目录不是分类体系的唯一来源**；所有 Public 记录平铺在 `01_Records/`，分类由 `type`（受控类型注册表）与 `category`（开放标签）表达。

### 6.1 四个概念的区别

1. **Type**（`type`）：受控类型集合，登记于 `PUBLIC_TYPES.yaml`；初始 7 个 `active` 类型：`profile`、`experience`、`achievement`、`publication`、`project`、`research`、`other`。新增类型须提案 + 用户明确批准。
2. **Category**（`category`）：开放内容领域标签（如 `research`、`academic`、`leadership`、`service`、`teaching`、`media`、`other`）；不设永久固定枚举，可自由标注，不阻断记录使用。
3. **Fields**（`fields`）：类型专属字段，由类型注册表 `required_fields` / `optional_fields` 定义（每项 `{name, type, description}`）。
4. **Export Target**（`export_target` / `publications[].target`）：输出场景/平台，见 §4 与 WORKFLOWS §5。

> **展示分类治理**：四个概念须保持独立，`export_target` 不得当作 `category` 使用。展示主分类（`category`）推荐值为 `academic`（学术/科研/学术成果）、`awards`（奖项/荣誉/奖学金）、`activities`（学生工作/组织/社会实践/志愿服务）、`projects`（科研/竞赛/个人项目）；`profile` 为可选概览，`other` 仅兜底。`category` 仍为开放标签，不因展示分类新增 `type`、Schema 枚举或分类目录；同一条记录用单一主 `category` + 多 `tags` 表达多个展示维度，不得复制记录；展示分类不绑定单份简历/申请。既有记录（如示例 `pub-001` 使用 `category: academic`）不自动更改；展示分类完整规则与不适配/新增提案流程见 `shared/PUBLIC_GOVERNANCE.md` §2（含 §2.1）。

### 6.2 类型条目结构

```yaml
- type_id: experience
  display_name: "Experience（经历）"
  description: "..."
  applicable_content: "..."
  required_fields:
    - {name: role, type: string, description: "..."}
  optional_fields:
    - {name: location, type: string, description: "..."}
  template: templates/PUBLIC_RECORD_TEMPLATE.md
  status: active               # proposed | approved | active | deprecated
  introduced_version: "0.1"
  approved_at: "2026-12-28T02:45:00+08:00"
  approved_by: "initial_template"   # 用户批准的类型为 user
  deprecated_at: null
  notes: ""
```

### 6.3 类型状态（提案 / 批准 / 正式启用的区别）

| 状态 | 存放 | 可否用于新建/更新记录 | 说明 |
|---|---|---|---|
| `pending`（提案文件；旧称 `proposed` 兼容视为 `pending`） | `00_Inbox/TypeProposals/typeproposal-YYYYMMDD-NNN.md`（提案文件，不在注册表） | 否 | 提案待决定/可转 `deferred`/`approved`/`rejected`（见 §6.4）；不得修改注册表/Schema/模板 |
| `approved` | `PUBLIC_TYPES.yaml` | 否（校验 ERROR） | 用户已明确批准纳入体系但暂未启用 |
| `active` | `PUBLIC_TYPES.yaml` | 是 | 用户明确同意后正式启用 |
| `deprecated` | `PUBLIC_TYPES.yaml` | 否（旧记录保留，校验 WARNING） | 停止新增 |

- 类型注册表顶层：`registry_version`、`updated_at`、`policy`、`types`。
- 修改 `PUBLIC_TYPES.yaml` / `PUBLIC_SCHEMA.yaml` / `CONFIG.yaml` 属"需要确认"操作；新增类型须用户明确同意；启用时递增 `registry_version`（minor）、更新 `updated_at`、记 `CHANGELOG.md`，提案文件状态同步。
- 分类不匹配处理机制与提案模板见 `modules/public-archive-manager/WORKFLOWS.md` §9 与 `templates/PUBLIC_TYPE_PROPOSAL_TEMPLATE.md`。
- 校验：PV-05（类型未注册/未正式启用）、PV-06（类型字段合规/未声明字段）、PV-19（注册表结构、template 元数据与路径）。

> 说明：注册表条目自身的 `status` 使用 `approved / active / deprecated`（`proposed` 仅作为枚举保留值，不应出现在 `PUBLIC_TYPES.yaml`；出现时校验按 WARNING 提示）。`00_Inbox/TypeProposals/` 提案文件的处理状态使用 **`pending` / `deferred` / `approved` / `rejected`**（见 §6.4；旧称 `proposed` 兼容视为 `pending`）。

### 6.4 类型提案处理状态（Proposal Status）

| 状态 | 含义 | 允许的转换 |
|---|---|---|
| `pending` | 待用户决定（初始状态；旧称 `proposed` 兼容视为 `pending`） | `→ approved`（用户明确同意）；`→ rejected`（用户明确拒绝）；`→ deferred`（用户暂缓决定，记录原因） |
| `deferred` | 用户暂缓决定，保留提案待日后评估 | `→ pending`（用户要求重新评估/恢复待决定）；`→ approved`（用户直接同意）；`→ rejected`（用户拒绝） |
| `approved` | 用户已明确同意（按用户选择在注册表登记为 `approved` 暂不启用或 `active` 正式启用；提案文件归档） | 终态（如需修改另提新提案） |
| `rejected` | 用户明确拒绝（注册表不变） | 终态（如需重新提出另提新提案） |

- 转换均需用户明确决定并记录 `decision_at` / `decision_note`；`deferred` 时在 `decision_note` 记录暂缓原因；
- 提案文件本身不占 `pub` ID、不对外；具体操作步骤见 `WORKFLOWS.md` §9.2。

### 6.5 模板管理与解析（Template Resolution）

- **存放位置与命名**：
  - Skill 内置模板：`Personal_Archive_System/templates/PUBLIC_*_TEMPLATE.md`（如 `templates/PUBLIC_RECORD_TEMPLATE.md` 通用默认、`templates/PUBLIC_PROFILE_TEMPLATE.md` profile 专用）；`template` 值相对 Skill 根目录。
  - Public 工作区本地专用模板：`<Public 根>/06_System/Templates/<type_id>_TEMPLATE.md`（`type_id` 小写/下划线，文件名必须与 `type_id` 对应；目录按需创建）；`template` 值相对 Public 根目录。
  - 路径必须为相对 POSIX 路径；禁止绝对路径、盘符或 `..`。
- **解析规则（Transform 必须遵守；不得按类型名硬编码模板）**：
  1. 先确认目标 `type` 在 `PUBLIC_TYPES.yaml` 中已注册且 `status: active`；未注册/未启用 → 停止写记录，按分类不匹配/提案处理（§6.3/§6.4 与 WORKFLOWS §9），不得选择默认模板绕过。
  2. 读取该类型条目 `template` 字段并**严格使用该路径**：
     - 路径合法且文件存在 → 使用该模板；
     - 路径非法（不在允许位置/命名不符/绝对路径/`..`）或文件不存在 → **停止写入并报告 ERROR（PV-19）**，不得静默退回默认模板或其他类型模板。
  3. 条目的 `template` 字段缺失/为空 → 使用默认模板 `templates/PUBLIC_RECORD_TEMPLATE.md`，并在 Transform 输出摘要与校验报告中明示（PV-19 WARNING）；显式 `template` 配置优先，默认模板不得覆盖显式配置。
  4. 新增类型只要按规范填写 `template`（可复用默认模板或提供本地专用模板），无需修改核心 Transform 工作流。
- 校验：PV-19 检查 `template` 元数据（缺失 WARNING；显式非法/不存在 ERROR）；PV-05 检查类型注册状态。

### 6.6 字段演化规则（Field Evolution）

适用于修改已有 `active` 类型的 `required_fields` / `optional_fields`（包括新增、删除、重命名、修改字段类型或语义）。所有类型注册表变更属"需要确认"级，经用户确认后写入并更新 `updated_at`、递增 `registry_version`（minor）、追加 `CHANGELOG.md`；**现有记录不得被自动修改**。

| 变更 | 规则 |
|---|---|
| 新增 optional 字段 | **允许**；注册表登记后即可使用；已有记录不受影响（缺该字段不报错、无需迁移） |
| 新增 required 字段 | **需要用户明确批准**；变更前必须逐条评估该类型现有记录是否满足（列出缺失记录清单），并给出迁移/补齐方案（经 Maintain 逐条用户确认补齐）或明确暂缓；不得自动写入/修改已有记录；生效后缺失字段的既有记录由 PV-06 WARNING 报告且 Review 前置阻断批准 |
| 删除字段 | **需要用户批准 + 明确迁移方案**（受影响记录清单、保留/清空/迁移方式）；不得静默删除；未迁移的旧字段将由 PV-06 报告为未声明字段 |
| 重命名字段 | **需要用户批准 + 明确迁移方案**（old → new 映射、受影响记录清单与逐条确认更新方式）；不得直接静默改名；迁移完成前按未声明字段/缺必填字段被 PV-06 报告 |
| 修改字段类型或语义 | **需要兼容性评估与迁移要求**（新旧类型/语义兼容性、受影响记录清单、迁移步骤与用户确认）；不得自动转换已有值；校验对声明类型与实际值不符报告 PV-06 |
| 未声明字段 | **不允许**；`fields` 仅可包含该类型已声明的 `required_fields` / `optional_fields`；`other` 类型如需额外字段须先加入其 `optional_fields`；由 PV-06 报告 |

- 最小规则；不引入复杂迁移引擎。迁移操作走 `WORKFLOWS.md` §6.5.1，展示变更并获用户确认后逐条执行；详见 PV-06。

## 7. 其他工作区文件

| 文件 | 说明 |
|---|---|
| `06_System/CONFIG.yaml` | Public 工作区配置：`config_version`、`workspace_name`、`language`、`timezone`、`personal_archive: {path, access: read_only}`、`exports.targets`、`created_at`/`updated_at`；不可覆盖安全边界；修改需确认 |
| `06_System/PUBLIC_SCHEMA.yaml` | Public Schema：`schema_version`、`core_fields`、`required_core_fields`、`enums`、与 `PUBLIC_TYPES.yaml`/`SOURCE_MAP.yaml`/`PUBLIC_INDEX.md` 的指针；修改需确认 |
| `06_System/PUBLIC_INDEX.md` | 纯派生导航索引：记录总览 + 审核状态计数 + 待复核来源；可由记录/SOURCE_MAP 重建（重建后告知用户） |
| `06_System/PUBLISH_LOG.md` | 追加式公开活动事件日志（`export`/`publish`/`withdraw`/`withdraw_platform`/`archive`/`reconfirm`）；最小字段约定见下方注；不写敏感内容 |
| `06_System/Templates/` | 可选本地类型专用模板目录：`<type_id>_TEMPLATE.md`（按需创建；见 §6.5） |
| `06_System/CHANGELOG.md` | 工作区变更日志（初始化、创建、修改、批准、导出、撤回、类型变更等） |
| `00_Inbox/Candidates/` | Select 候选清单（`select-YYYYMMDD-NNN.md`，模板 `templates/PUBLIC_SELECTION_TEMPLATE.md`）；不占 `pub` ID，不对外 |
| `00_Inbox/Drafts/` | 可选的自由草稿/待整理摘录输入区（非记录模型；不对外；不占 `pub` ID；不得直接复制 Personal 私有/受限材料；经 Transform 且通过来源准入与用户确认后才进入 `01_Records/`） |
| `00_Inbox/TypeProposals/` | 类型提案（`typeproposal-YYYYMMDD-NNN.md`，模板 `templates/PUBLIC_TYPE_PROPOSAL_TEMPLATE.md`） |
| `04_Assets/Images/`、`04_Assets/Documents/` | 经用户授权公开的资产；记录在 `assets[]` 引用 |
| `05_Exports/{Resumes,Statements,Website,Portfolios}/` | 仅由 approved Public 记录生成的导出文件（L6）；不自动对外发布 |

**PUBLISH_LOG.md 最小事件格式（追加式，不改写历史）**：

```markdown
## <ISO 8601> — <event>
- event: export | publish | withdraw | withdraw_platform | archive | reconfirm
- pub: [pub-001, ...]
- target: <target 或 archive>
- output: <导出文件相对路径；export 时>
- url: <发布链接；publish 时可选>
- reason: <撤回/归档/原因，可空>
- confirmed: <user_requested | explicit | user_confirmed>
```

- `publish`/`reconfirm` 也用于"用户确认外部平台已按新版本更新"时清除 `content_stale` 的登记；历史只追加不改写；不含敏感内容。

## 8. 占位符与不确定信息

- 不确定/待确认的公开内容必须使用显式占位符：`[待确认：具体问题]`（或 `[待确认: ...]`），禁止编造或模糊带过。
- `approved` 记录不得残留占位符（PV-13 ERROR）；`draft`/`review` 可含占位符（WARNING 提醒）。
- 信息不足以写出公开表达时，向用户列出缺失项，不得补写。
