<!--
使用说明：Public 类型提案模板（存放于 Public_Archive/00_Inbox/TypeProposals/typeproposal-YYYYMMDD-NNN.md）。
- 当现有 PUBLIC_TYPES.yaml 中的 active 类型无法合理容纳某内容时使用；提案 ≠ 启用。
- 提案处理状态：`pending`（初始待决定；旧称 proposed 兼容视为 pending）/ `deferred`（用户暂缓，decision_note 记原因）/ `approved`（用户明确同意，注册表按决定登记 approved 或 active）/ `rejected`（用户拒绝，注册表不变）。
  允许转换：pending → approved / rejected / deferred；deferred → pending / approved / rejected；approved 与 rejected 为终态（如需再提另建新提案）；所有转换须用户明确决定并记录 decision_at / decision_note。
- Agent 可以创建提案文件（status: pending），但在用户明确同意前：
  1) 不得修改 PUBLIC_TYPES.yaml、PUBLIC_SCHEMA.yaml 或模板；
  2) 不得在记录中使用该未批准类型（可暂用 other 或现有类型并注明）。
- 用户明确同意后：按 Maintain 流程更新 PUBLIC_TYPES.yaml（approved 或 active，记录 approved_at / approved_by: user / introduced_version），递增 registry_version，更新本提案 status 与 decision 字段，并追加 CHANGELOG.md。
- 模板规范：注册表条目必须填 `template`（默认可复用 `templates/PUBLIC_RECORD_TEMPLATE.md`；专用内置模板 `templates/PUBLIC_*_TEMPLATE.md`；工作区本地专用模板 `04_System/Templates/<type_id>_TEMPLATE.md`，文件名须与 type_id 一致，目录按需创建）；路径必须是允许的相对 POSIX 路径；缺失/非法/不存在规则见 WORKFLOWS §3 与 PV-19。
- 建议必须说明：为什么现有类型不适合；新类型定义；适用范围；与现有类型的区别；是否值得长期保留为独立类型；建议模板与字段定义（含新增 required 字段的兼容评估）。
-->
---
proposal_id: typeproposal-<YYYYMMDD>-<NNN>
status: pending               # pending | deferred | approved | rejected（旧 proposed 兼容视为 pending）
proposed_type_id: <新 type_id，小写英文/下划线，如 teaching>
display_name: "<显示名，如 Teaching（教学）>"
proposed_by: agent            # agent | user
proposed_at: <YYYY-MM-DDTHH:MM:SS+08:00>
decision_at: null
decision_note: null
---
# 类型提案：<display_name>

## 1. 为什么现有类型不适合

<逐项说明与现有类型（profile / experience / achievement / publication / project / research / other）的差距；说明为何不能准确匹配>

## 2. 新类型定义

<type_id、display_name、description>

## 3. 适用范围（applicable_content）

<明确哪些内容属于该类型>

## 4. 与现有类型的区别

<与最接近的现有类型逐条对比>

## 5. 是否值得长期保留为独立类型

<说明是长期类型还是偶发内容；若是偶发内容，建议暂用 other>

## 6. 字段定义

### required_fields

- <name>（<type>）：<description>

### optional_fields

- <name>（<type>）：<description>

## 7. 模板与示例（虚构占位）

- 建议模板（二选一，路径须符合规范，见 WORKFLOWS §3 / shared/PUBLIC_DATA_MODEL.md §6.5）：
  - 复用默认模板：`templates/PUBLIC_RECORD_TEMPLATE.md`（或内置专用模板 `templates/PUBLIC_*_TEMPLATE.md`）；
  - 工作区本地专用模板：`04_System/Templates/<type_id>_TEMPLATE.md`（文件名与 type_id 对应；模板文件修改/创建需用户确认）。
- 模板缺失/非法路径时 PV-19 报错（显式非法 → ERROR，Transform 停止，不得静默回退）；默认模板回退仅用于注册表 `template` 缺失/空（WARNING）。
- 虚构示例：<不含任何真实个人信息的示例>

## 8. 用户决定（由用户确认后填写）

- 结论：待决定（pending） / 暂缓（deferred） / 同意（approved） / 拒绝（rejected）
- 若同意，启用方式：选项一 approved（已批准、暂不启用）／选项二 active（批准并正式启用）
- 决定日期（decision_at）：
- 备注（decision_note；暂缓时记录暂缓原因/恢复条件）：
