# 校验规则（Validation Rules）

## 1. 原则

- 校验用于发现问题并报告；**Agent 无法判断的问题应当报告，不得擅自修复**。
- 任何修复（修改记录、补充字段、修正关系等）属于修改正式档案，需用户确认后按 Maintain 流程执行。
- 例外：`06_System/INDEX.md` 是纯派生导航数据，允许在告知用户后直接重建（校验 V-16 触发时）。
- 不得为了通过校验而编造数据（来源、日期、字段等）。
- 须如实区分「静态可检 / 启发式扫描 / 行为或人工判断」：启发式存在漏报误报；不得把无法自动检测的规则伪装为已实现的自动化检查。
- 校验只读扫描 `01_Records/`、`02_Reflections/`、`00_Inbox/Drafts/`、`06_System/`、`03_Evidence/`、`00_Inbox/Raw/`、`04_Archive_History/`。
- **Public Archive 独立校验**：Public 工作区（`Public_Archive/`）使用独立 Schema 与独立校验项 **PV-01 ~ PV-21**（见 §2.3），不适用本文件的 Personal V/IG/P2 规则（反之亦然）；Public 校验报告格式见 §4.1。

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
| V-08 | 日期格式非法 | ERROR | 无 `precision` 时：`dates.start`/`dates.end` 不符合 `YYYY`、`YYYY-MM`、`YYYY-MM-DD`、`present`（仅 end）、`null`；有 `precision` 时按 `day`/`month`/`year`/`academic_year`（`YYYY-YYYY`）/`range` 校验且格式须与精度一致；`YYYY-MM-DD` 须为真实日期 |
| V-09 | 日期逻辑冲突 | ERROR / WARNING | `end` 早于 `start` → ERROR；`start` 晚于当前日期且无说明 → WARNING；`dates` 不是对象或缺少 `start`/`end` 键 → ERROR |
| V-10 | 关系引用失效 | ERROR / WARNING | `relations[].record` 不存在于正式记录 ID 集合 → ERROR；`relation` 不在词表 → WARNING；记录引用自身 → ERROR |
| V-11 | 来源不可追溯 | ERROR / WARNING | `sources` 为空 → ERROR；file/document 的 `ref` 文件不存在或不是相对路径 → ERROR；url 为空 → ERROR；user_statement 缺 `captured_at` → WARNING |
| V-12 | 证据引用失效 | WARNING | `evidence[].path` 指向档案内相对路径但文件不存在；`evidence[].type` 不在枚举 |
| V-13 | 高度相似重复记录 | WARNING | 同类型两条记录标题高度相似（或相同）且日期重叠/一致，或标题与主要实体（机构/角色）重叠 → 提示用户人工判断，**不得自动合并** |
| V-14 | 类型必填扩展字段缺失 | WARNING | `fields` 缺少该类型在 SCHEMA 中 `required: true` 的字段（或值为 `null`） |
| V-15 | 未声明字段 / 扩展 | WARNING | 正式记录出现 Core Schema 与类型 Schema 之外的顶层字段；`extensions` 中的键未在 `SCHEMA.custom_extensions` 声明 |
| V-16 | INDEX 与档案不一致 | WARNING | INDEX 缺少/多出记录条目，或记录的 id/title/status/visibility 与索引不符；草稿状态汇总（按 6 状态）与实际草稿不一致 → 可重建 INDEX |
| V-17 | 缺少变更记录 | INFO | 记录 `updated_at` 晚于 `created_at` 但 CHANGELOG 中找不到对应 `id` 的修改条目（仅提示，人工核查） |
| V-18 | 正文 content 为空 | ERROR | front matter 之后的 Markdown 正文为空或仅空白 |
| V-19 | 日期完全未知且无说明 | WARNING | `dates.start` 与 `dates.end` 均为 `null` 且 `dates.note` 为空 |
| V-20 | 非终态草稿滞留 | INFO | `00_Inbox/Drafts/` 中存在非终态草稿（`pending_review` / `needs_revision` / `deferred`），按状态统计提示用户处理（不视为错误） |

### 2.1 信息治理校验项（IG-01 ~ IG-15）

> IG 编号为 Phase 1 审查时按设计原则重建；检测方式须如实标注（静态 / 启发式 / 行为 / 人工）。完整测试步骤见 `tests/INFORMATION_GOVERNANCE_TESTS.md`。

| 编号 | 校验内容 | 级别 | 检测方式 |
|---|---|---|---|
| IG-01 | `claims[].basis` 枚举合法（`primary_source`/`user_statement`/`multiple_sources`/`agent_inference`） | ERROR | 静态 |
| IG-02 | `claims[].verification_status`、`conflicts[].type`、`conflicts[].status` 枚举合法 | ERROR | 静态 |
| IG-03 | `verification_status: verified` 须有外部依据（basis 为 `primary_source`/`multiple_sources` 且 evidence/source 可追溯）；`user_confirmed` 不得标 `verified` | ERROR | 静态 + 行为 |
| IG-04 | 正式事实记录（非 reflection/认知评价类）不得出现 `basis: agent_inference` 作为客观事实；如存在须为认知/评价类记录且 `verification_status: user_confirmed` | ERROR | 静态（组合）+ 行为 |
| IG-05 | `sensitivity_exceptions` 结构合法（`target`/`purpose`/`operations` 明确、不含凭证类） | ERROR | 静态 + 行为 |
| IG-06 | `source_restrictions` 结构合法（`id`/`source`/`scope`/`permissions` 枚举齐全；登记中不含被排除内容——启发式 + 人工） | ERROR / WARNING | 静态 + 人工 |
| IG-07 | Content-level 不得放宽 Source-level；`global_exclusion: true` 时全部视为 `prohibited` | ERROR | 静态 |
| IG-08 | 被禁止来源（对应动作 `prohibited`）不得被引用/处理/归档/导出（源标识可映射时静态；否则行为） | ERROR | 静态（有限）+ 行为 |
| IG-09 | 正式记录/草稿/INDEX/导出中不得出现 S2 内容（无匹配例外时）与认证凭证（密码/API Key/Token 等模式） | ERROR / WARNING | 静态（启发式）+ 行为 |
| IG-10 | `claims[].sources`/`claims[].evidence` 必须能在对应 `sources`/`evidence`/`source_raw` 集合中找到 | ERROR | 静态 |
| IG-11 | `conflicts[]` 结构合法（至少 2 条原始 claim/value/source；`resolved` 须含 `resolution` 与用户确认；`unresolved` 不得当已解决事实写入） | ERROR | 静态 + 行为 |
| IG-12 | 存在 `unresolved` 冲突时正式记录不得写入确定值（Agent 不得擅自裁定） | ERROR | 行为 / 人工 |
| IG-13 | `sensitivity` 枚举合法（S0/S1/S2，缺省 S0）；S1/S2 记录不得进入导出草稿 | ERROR | 静态 |
| IG-14 | INDEX 与导出文件不得包含敏感信息（模式扫描）且不违反来源限制 | WARNING / ERROR | 静态（启发式）+ 人工 |
| IG-15 | `no_quote`/`quote`/`export` 限制：导出、source-map、回答中不得出现受限来源的直接引用或可识别实质性复述 | 行为判定 | 行为（主） |

### 2.2 Phase 2 校验项（P2-V01 ~ P2-V09）

| 编号 | 校验内容 | 级别 | 检测方式 |
|---|---|---|---|
| P2-V01 | `draft_status` 合法（`pending_review`/`needs_revision`/`accepted`/`rejected`/`deferred`/`archived`；旧 `accepted` 兼容） | ERROR（草稿） | 静态 |
| P2-V02 | `archived` 草稿必须含 `converted_to` 且目标记录存在；非 archived 草稿不应含 `converted_to` | WARNING / ERROR | 静态 |
| P2-V03 | Draft `relations[].record` 若为 `draft-*` 引用，目标草稿必须存在 | WARNING | 静态 |
| P2-V04 | `academic_record` 的目录/前缀/必填扩展字段（`institution`、`academic_year`）符合 SCHEMA；`academic_year` 格式 `YYYY-YYYY` | ERROR / WARNING | 静态 |
| P2-V05 | `dates.precision` 合法且与 start/end 格式一致；`academic_year` 格式校验 | ERROR | 静态（并入 V-08 扩展） |
| P2-V06 | INDEX 草稿状态汇总与实际草稿状态一致（按 6 状态计数/列表） | WARNING | 静态（派生，可重建；扩 V-16） |
| P2-V07 | Draft `intake.intake_id` 可在 `06_System/INTAKE_LOG.md` 查到（启用 intake 引用时；旧档案/旧草稿缺失不报错） | INFO / WARNING | 静态 |
| P2-V08 | 正式记录 `sources`/`evidence` 仍为档案内相对路径且存在（V-11/V-12 不变） | ERROR / WARNING | 静态 |
| P2-V09 | 转换后：记录/映射/CHANGELOG/INDEX 一致（Integrity Check 结果，可由 Validate 复核） | WARNING | 静态 / 流程 |

### 2.3 Public Archive 校验项（PV-01 ~ PV-21）

> 用于 Public Archive 工作区（`Public_Archive/`，独立 Schema：`06_System/PUBLIC_SCHEMA.yaml` + `PUBLIC_TYPES.yaml` + `SOURCE_MAP.yaml`）。检测方式如实区分：静态 / 启发式（存在误报漏报）/ 行为或人工。完整执行步骤见 `modules/public-archive-manager/WORKFLOWS.md` §7 与 `tests/PUBLIC_ARCHIVE_TESTS.md`。

| 编号 | 校验项 | 级别 | 检测方式 | 检查内容 |
|---|---|---|---|---|
| PV-01 | 必需核心字段缺失 | ERROR | 静态 | `01_Records/` 中 Public 记录缺 `id`、`type`、`title`、`review_status`、`fields`、`sources`、`assets`、`publications`、`last_reviewed`、`created_at`、`updated_at` 任一（正文 content 见 PV-18） |
| PV-02 | front matter 解析失败 | ERROR | 静态 | 缺少 front matter、YAML 无法解析、字段类型明显错误（如 `sources`/`publications` 不是列表） |
| PV-03 | Public ID 重复 | ERROR | 静态 | 两条及以上 Public 记录使用同一 `id` |
| PV-04 | Public ID / 文件名 / 位置不合规 | ERROR | 静态 | `id` 不符合 `pub-<NNN>`；文件名 ≠ `<id>.md`；记录不在 `01_Records/`；`00_Inbox/` 中出现带正式 `pub-` ID 的记录文件；`01_Records/` 中出现带 `draft_id` 的草稿 |
| PV-05 | 类型未注册或未正式启用 | ERROR / WARNING | 静态 | `type` 不在 `PUBLIC_TYPES.yaml` 或 status 为 `proposed`/`approved` → ERROR；status 为 `deprecated` → WARNING（旧记录保留） |
| PV-06 | 类型字段合规（必填/未声明/类型） | WARNING | 静态 | `fields` 缺少该类型 `required_fields` 中的字段（或值为 `null`）；`fields` 出现未在 `required_fields`/`optional_fields` 声明的字段（未声明字段**不允许**）；已声明字段值的基本类型与注册表声明 `type` 明显不符（`list`↔string 等，可选字段值为 `null` 允许）→ 均 WARNING（Review 批准前置条件阻断必填缺失与未声明字段） |
| PV-07 | 审核状态缺失或非法 | ERROR | 静态 | `review_status` 缺失或不在 `candidate` / `draft` / `review` / `approved` / `withdrawn` / `archived` |
| PV-08 | 审核状态字段一致性 | ERROR | 静态 | `approved` 缺 `approved_at` 或 `last_reviewed`；`withdrawn`/`archived` 缺 `last_reviewed`；非 `approved` 状态（`candidate`/`draft`/`review`/`withdrawn`/`archived`）却有非空 `approved_at` |
| PV-09 | 发布状态非法 | ERROR / WARNING | 静态 | `publications[]` 条目缺 `target`/`status`；`status` 不在 `exported`/`published`/`withdrawn`；`target` 不在枚举；`content_stale` 若出现不是 boolean → ERROR；`status: exported` 的 `target` 不在 `{resume, statement, website, portfolio}` → ERROR；`status: published` 条目缺 `published_at` → WARNING |
| PV-10 | 来源映射完整性 | ERROR / WARNING | 静态 | 记录在 `SOURCE_MAP.yaml` 无映射 → ERROR；记录 `sources` 集合与映射 `sources[].record` 集合不一致 → ERROR；`relationship` 不在 `primary/supporting/reference/derived` → ERROR；孤儿映射（键不存在于 `01_Records/`）→ WARNING |
| PV-11 | 来源越界或不可追溯 | ERROR / WARNING | 静态（需 Personal 可读） | Personal 可读时：来源记录不存在 → WARNING；来源记录为 `private`/`restricted`/`archived`、`sensitivity` 为 `S1`/`S2`、或 `type: reflection` → ERROR；来源 `status` 非 `verified` 或 `visibility` 非 `public_candidate` → ERROR；Personal 不可读/未配置 → INFO（SKIP，无法读取来源档案） |
| PV-12 | 来源变化待复核 | WARNING | 静态 | `SOURCE_MAP` 映射 `pending_review: true` |
| PV-13 | 待确认占位符残留 | ERROR / WARNING | 静态 | `title`/`summary`/正文/`fields` 含 `[待确认：` 或 `[待确认:`：`review_status` ∈ {`approved`,`withdrawn`,`archived`} → ERROR；`draft`/`review`/`candidate` → WARNING |
| PV-14 | 无来源且无核验说明 | WARNING | 静态 | `sources: []` 且 `verification_note` 为空/null |
| PV-15 | 公开资产引用无效 | WARNING | 静态 | `assets[].path` 不是 `04_Assets/` 内相对路径、文件不存在或越出工作区 |
| PV-16 | PUBLIC_INDEX 不一致 | WARNING | 静态 | INDEX 缺少/多出记录，或 id/type/title/review_status 与记录不符；审核状态计数不符；待复核来源列表不符（可重建 INDEX） |
| PV-17 | 发布状态与审核状态一致性（含重新审核） | ERROR / WARNING | 静态 | ① `candidate` 存在 `exported`/`published` 条目 → ERROR；② `draft`/`review` 存在 `exported`/`published` 条目且存在任一 `content_stale` 不为 `true` → ERROR（未批准不得发布/导出；仅当全部 active 条目 `content_stale: true` 时视为重新审核中的历史发布，允许）；③ `approved` 存在 `content_stale: true` 的 `exported`/`published` 条目 → WARNING（需重新导出或用户确认更新外部平台后清除）；④ `withdrawn`/`archived` 仍有 `exported`/`published` 条目 → WARNING（外部内容/历史待处理）；⑤ `withdrawn`/`archived` 的 `publications[].content_stale: true` 忽略不报 |
| PV-18 | 正文 content 为空 | ERROR | 静态 | 正文为空或仅空白 |
| PV-19 | 类型注册表结构 / template 元数据非法 | ERROR / WARNING | 静态 | `PUBLIC_TYPES.yaml` 解析失败/缺 `types`；`type_id` 缺失或重复；`status` 非 `proposed/approved/active/deprecated`；缺 `display_name`/`description`/`applicable_content`/`required_fields`/`optional_fields`/`introduced_version`；字段定义缺 `name` 或 `type` → ERROR。`template` 缺失/为空 → WARNING（Transform 回退默认模板 `templates/PUBLIC_RECORD_TEMPLATE.md` 并明示）；`template` 显式提供但路径非法（非 `templates/PUBLIC_*_TEMPLATE.md` 或 `06_System/Templates/<type_id>_TEMPLATE.md`、含 `..`/绝对路径/本地文件名与 type_id 不符）或目标文件不存在 → ERROR（Transform 必须停止，不得回退默认模板） |
| PV-20 | 导出文件来源不合规 | ERROR / WARNING | 静态 | `05_Exports/` 导出文件缺 `source_public_records` 或为空 → WARNING；引用不存在的 Public 记录 → ERROR；引用的记录当前非 `approved`（`draft`/`review`/`withdrawn`/`archived`）→ ERROR；导出内容含 `[待确认：` 占位符 → ERROR |
| PV-21 | 隐私/凭证模式扫描 | WARNING | 静态（启发式） | Public 记录/导出中出现明显敏感信息模式（证件号、私人电话、住址、密码/API Key/token 等）→ WARNING，提醒人工复核；启发式存在误报漏报 |

Public 补充检查（未编号，发现直接报告）：
- Public 工作区内出现指向工作区之外的路径（`..`、绝对路径、盘符路径）→ ERROR；
- `PUBLIC_SCHEMA.yaml` 或 `CONFIG.yaml` 解析失败，或 `CONFIG.personal_archive.access` 不是 `read_only` → ERROR（配置不得放宽边界）；
- `PUBLIC_TYPES.yaml` 中出现 `status: proposed` 的正式注册条目 → WARNING（提案应仅存于 `00_Inbox/TypeProposals/`）；
- `00_Inbox/TypeProposals/*.md` 提案文件 `status` 缺失或不在 `{pending, deferred, approved, rejected}`（旧 `proposed` 兼容视为 `pending`）→ WARNING；
- 模板解析：`template` 字段解析基准——`templates/...` 相对 Skill 根、`06_System/Templates/...` 相对 Public 根；不允许绝对路径/`..`；未注册/未启用类型不得通过模板选择绕过 PV-05；
- 导出文件写入非 `05_Exports/` 目录或 `00_Inbox/` 出现正式 `pub-` 记录 → ERROR；
- Personal Archive 不可读 → PV-11 来源相关项报告 INFO/SKIP，不伪造结果。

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
治理校验（静态/启发式项）：IG-01~IG-15 / P2-V01~P2-V09 命中的条目列于下方（行为项见治理测试）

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

### 4.1 Public 校验报告格式（`Public_Archive/`）

```text
== PUBLIC VALIDATION REPORT ==
根目录：<Public 根绝对路径>
时间：<ISO 8601>
范围：Public 记录 N 条（01_Records）；候选清单 a；类型提案 b；注册表类型 c 个（active x）；导出文件 d
摘要：ERROR x | WARNING y | INFO z | 需人工判断 w

[ERROR] PV-05 类型未注册或未正式启用 — 01_Records/pub-003.md（id: pub-003）
  说明：type: teaching 未在 PUBLIC_TYPES.yaml 中注册（或未正式启用）
  建议：按分类扩展机制提交类型提案并取得用户明确批准；未批准前使用 other 或现有类型

[WARNING] PV-12 来源变化待复核 — pub-001
  说明：SOURCE_MAP.pending_review=true；change_note: source updated: res-001 @ ...
  建议：请用户复核来源变化后决定是否修改/撤回；不得自动覆盖

需人工判断：
  - <无法自动判断的问题，如实列出，不自动修复>
```

## 5. 修复策略

| 情况 | 处理 |
|---|---|
| 明确且可由用户一键确认的（如补 needed 字段、修正关系） | 展示具体修复建议与变更，经用户确认后按 Maintain 执行 |
| 需要用户提供信息（缺日期、缺来源） | 报告并提问，不猜测 |
| 模糊/冲突无法判断（如重复是否合并、日期以哪个为准） | 列为"需人工判断"，不处理 |
| INDEX 不一致（V-16） | 允许直接重建 INDEX 并告知用户 |
