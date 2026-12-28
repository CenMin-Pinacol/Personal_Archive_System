# 权限（Permissions）

本文件的权限要求是系统级约束，**任何 CONFIG.yaml / SCHEMA.yaml 内容都不能降低本文件规定的要求**。无法确认时默认不执行。

## 1. 权限总表

| 操作 | 权限 |
|---|---|
| 读取档案和配置 | 允许（读取外部来源须先通过 Source Authorization / Restriction Evaluation） |
| 检索和汇总 | 允许（引用/复述前须检查来源 `quote` 权限） |
| 保存原始输入（`00_Inbox/Raw/`） | 允许（须先通过来源权限与敏感评估；仅保存筛选后的必需快照；S2 默认不保存、凭证禁止） |
| 保存用户提供的证明材料副本（`03_Evidence/`） | 允许（仅证明 Claim 必需；受来源权限与敏感评估约束） |
| 创建/更新草稿（`00_Inbox/Drafts/`；含 6 态 `draft_status` 流转） | 允许（草稿层；来源须已授权） |
| 追加采集日志（`06_System/INTAKE_LOG.md`） | 允许（只追加、简要；不写被排除/S2/凭证内容） |
| 旧版导出草稿（legacy，`05_Exports/`） | 保留兼容（新 Public 流程不再写入；新导出见 Public Export） |
| 重建 `06_System/INDEX.md`（纯派生导航数据：记录总览 + 草稿状态汇总） | 允许 |
| 修改正式档案（含新增正式记录、改字段、加关联、改分类、归档/取消归档、改隐私等级） | 先展示变更并确认（批量/单条转换均以用户确认的 Conversion Plan 为准，见 §2） |
| 登记/修改/撤销来源限制与敏感例外（`CONFIG.yaml`：`source_restrictions` / `sensitivity_exceptions`） | 需要确认（用户明确指示登记禁止项可执行并告知；放宽/撤销必须确认） |
| 修改用户配置（`06_System/CONFIG.yaml`） | 需要确认 |
| 修改 Schema（`06_System/SCHEMA.yaml`） | 需要确认 |
| 合并正式记录 | 明确确认 |
| 删除正式记录 | 明确确认 |
| 初始化空 Public 工作区（`Public_Archive/`，L4/L5） | 允许（用户指定/确认根目录并请求初始化；仅创建缺失目录与系统文件；不覆盖；不导入个人内容） |
| Public Select（只读 Personal 筛选候选、生成候选清单） | 允许（可选模块启用；须通过治理与隐私过滤；候选不对外） |
| Public Transform（创建/更新 draft 记录、SOURCE_MAP、INDEX、CHANGELOG） | 允许（可选模块启用；仅基于通过过滤的来源；不得置 approved） |
| Public Review 将记录置为 `approved` | 明确确认（用户明确批准该具体 `pub-ID`；Agent 不得自行批准） |
| Public Export（仅 approved 记录 → `<Public 根>/03_Exports/`） | 允许（可选模块启用；仅 approved；不改变审核状态；不自动发布） |
| 修改已 approved 的 Public 内容 / 撤回 / 归档 Public 记录 | 展示变更并确认 / 明确确认（修改后回到 `review` 并需重新批准；撤回/归档需明确确认） |
| 修改 Public `CONFIG.yaml` / `PUBLIC_SCHEMA.yaml` / `PUBLIC_TYPES.yaml`（含新增类型） | 需要确认（类型提案须用户明确批准；未经批准不得修改） |
| 外部发布 Public 内容（网站上线、平台发布、GitHub 推送、部署等） | 用户本人执行；Agent 不执行、不自动推送/建仓/部署/上传/删除 |

说明：Public Archive 的展示分类、六维准入、生命周期映射与维护复核治理统一见 `shared/PUBLIC_GOVERNANCE.md`；`Eligible`/Review PASS 不等于 Approval，Agent 不得自行批准、修改 Personal `visibility` 或执行 Publish。合并的确认标准按最严格口径执行（与删除一致，需"明确确认"）。`Conversion Plan` 的确认按"展示变更并确认"执行：展示映射、关系回填、写入文件清单与影响；用户含糊或未回复时不执行。

## 2. 确认级别定义

| 级别 | 含义 | 执行要求 |
|---|---|---|
| 允许 | 无需确认 | 可直接执行；只读操作、创建草稿/原始材料与 Public 草稿（不批准） |
| 展示变更并确认 | 展示具体变更后等待用户确认 | 回复中展示：目标文件、变更字段的 旧值 → 新值、影响范围；用户确认后才写入 |
| 需要确认 | 展示变更内容与影响，用户确认后执行 | 用于 CONFIG、SCHEMA 等结构性变更 |
| 明确确认 | 用户以清晰语言明确同意该具体操作 | 必须先展示被操作对象（ID、标题、路径）与后果（如快照位置、不可恢复性、受影响的引用）；用户回复必须明确指向该操作；回复含糊（如"嗯""行吧"）时重新询问，不得执行 |
| 明确授权 | 用户清晰授权某个具体的公开内容与发布行为 | 用于外部实际发布（发布到网站/平台/仓库等）：由用户本人执行；Agent 仅在用户告知后登记 `publications[].status: published`（展示变更并确认）。Public 记录进入 `approved` 使用「明确确认」（用户明确批准具体 `pub-ID`）；批准 ≠ 发布 |

## 3. 确认请求的标准格式

请求确认时，使用类似以下结构（按操作裁剪）：

```text
【需要确认】<操作名称>
目标：<记录 id / 文件路径 / 配置项>
变更：
  - <字段>: <旧值> → <新值>
影响：<受影响文件、引用关系、是否保存旧版本/快照>
可逆性：<可从 revisions/snapshots 恢复 / 其他说明>
请确认是否执行。
```

## 4. 写路径白名单

Agent 只允许写入下表路径（分两个独立工作区：Personal 工作区根 `<Personal 根>`；Public 工作区根 `<Public 根>`，默认 `Public_Archive/` 与 `Personal_Archive/` 同级）。**禁止写入 Skill 目录，禁止写入未列出的路径；Public 工作流对 Personal 根只读。**

### 4.1 Personal 工作区（L3/L4；均为 `<Personal 根>` 内相对路径）

| 操作 | 允许写入的路径 | 前置条件 |
|---|---|---|
| Initialize | 缺失的标准目录（含 `01_Records/Academic_Records/`）+ `06_System/CONFIG.yaml`、`SCHEMA.yaml`、`CHANGELOG.md`、`INDEX.md`（仅当文件不存在时；`INTAKE_LOG.md` 按需创建） | 用户指定根目录并请求初始化 |
| 保存原始输入 | `00_Inbox/Raw/` | 已通过来源权限与敏感评估；仅保存筛选后的必需快照；S2 默认不保存、凭证禁止 |
| 保存证明材料副本 | `03_Evidence/<category>/` | 用户提供且通过来源权限与敏感评估；仅证明 Claim 必需 |
| 创建/更新草稿 | `00_Inbox/Drafts/` | 来源已授权（`read/process/archive` 按需） |
| 追加采集日志 | `06_System/INTAKE_LOG.md` | 采集时（只追加；≤10 行/条；不写内容/S2/凭证） |
| 修改正式档案 / 新增正式记录 / 归档 / 合并 / 删除 / Conversion | 对应记录文件、`04_Archive_History/Revisions/`、`04_Archive_History/Snapshots/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md`、`00_Inbox/Drafts/`（`archived`/`converted_to`） | 已按第 1 节完成对应确认（新增正式记录以确认的 Conversion Plan 为准） |
| 修改 CONFIG / SCHEMA | `06_System/CONFIG.yaml`（含 `sources.persistent`、`source_restrictions`、`sensitivity_exceptions`、`proactive.declined_topics`、`modules.public_archive_manager.enabled`）、`06_System/SCHEMA.yaml`、`06_System/CHANGELOG.md` | 用户确认 |
| 重建 INDEX | `06_System/INDEX.md` | 纯派生数据（记录总览 + 草稿状态汇总），允许直接重建并告知用户 |
| 记录已拒绝的归档建议 | `06_System/CONFIG.yaml` 的 `proactive.declined_topics` | 用户已拒绝该建议（登记后告知用户） |
| 旧版导出草稿（legacy） | `05_Exports/<category>/`（兼容保留，新 Public 流程不再写入） | 仅旧版文件保留；不主动删除 |
| Backup（备份） | 档案根目录 `.gitignore`、`.git/`（git 元数据）；用户指定的 GitHub **private** 仓库（仅通过 git/API 推送） | 用户明确要求备份/推送；远程仓库必须为 private；不修改档案内容与格式 |

### 4.2 Public 工作区（L4/L5/L6；均为 `<Public 根>` 内相对路径）

| 操作 | 允许写入的路径 | 前置条件 |
|---|---|---|
| Public Initialize | 缺失的标准目录；`04_System/CONFIG.yaml`、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`、`PUBLIC_INDEX.md`、`SOURCE_MAP.yaml`、`PUBLISH_LOG.md`、`CHANGELOG.md`、`README.md`（仅不存在时） | 用户指定/确认 Public 根；路径不与 Personal/Skill 冲突；不导入个人内容 |
| Select | `00_Inbox/Candidates/select-*.md` | 可选模块启用；通过治理与隐私过滤 |
| Transform | `01_Records/pub-NNN.md`（`draft`）、`SOURCE_MAP.yaml`、`PUBLIC_INDEX.md`、`CHANGELOG.md`、`00_Inbox/Candidates/`（候选状态）、`02_Assets/{Images,Documents}/`（仅用户提供并确认可公开的资产） | 可选模块启用；来源通过过滤；不得置 approved |
| Review | `01_Records/pub-NNN.md`（`review_status` / `review_note` / `last_reviewed` / `approved_at` / `updated_at`）、`SOURCE_MAP.yaml`（`last_checked`）、`PUBLIC_INDEX.md`、`CHANGELOG.md` | 用户决定；置 `approved` 需用户明确批准该具体 `pub-ID` |
| Export | `03_Exports/{Resumes,Statements,Website,Portfolios}/<YYYYMMDD>-<slug>.md`、`01_Records/pub-NNN.md` 的 `publications[]`/`updated_at`（不改正文/审核状态）、`PUBLISH_LOG.md`、`CHANGELOG.md`、`PUBLIC_INDEX.md` | 可选模块启用；仅 `review_status: approved` 记录 |
| Maintain | `01_Records/`（按规则）、`SOURCE_MAP.yaml`、`PUBLIC_INDEX.md`、`PUBLIC_TYPES.yaml`（经用户明确确认/批准）、`00_Inbox/TypeProposals/`、`PUBLISH_LOG.md`、`CHANGELOG.md`、`03_Exports/`（仅用户确认的移除/重新生成） | 按第 1 节确认级别；approved 内容修改需用户发起并重新 Review |
| Validate | 只读；允许重建 `PUBLIC_INDEX.md`（纯派生，告知用户） | 无 |
| Withdraw | `01_Records/pub-NNN.md`（`withdrawn` / `publications`）、`PUBLISH_LOG.md`、`PUBLIC_INDEX.md`、`CHANGELOG.md` | 明确确认 |
| 类型提案 / 类型启用 | `00_Inbox/TypeProposals/typeproposal-*.md`（提案允许创建）；`PUBLIC_TYPES.yaml`（仅用户明确批准后） | 提案 ≠ 启用；未经批准不得改注册表/Schema/模板 |
| 公开资产 | `02_Assets/{Images,Documents}/` | 用户提供并确认可公开；不自动复制 Personal 证据 |

**禁止写入**：Skill 目录（L1）；Personal 工作区（Public 工作流只读）；`<Public 根>` 之外的任何路径；上表未列出的路径（包括任意 GitHub 远程、网站部署目标、外部服务）；不得修改 Personal Git 配置、不得自动提交/推送、不得自动创建公开仓库或部署网站。

> 旧版 Portfolio Generator 的两级下游架构（L5 Public Portfolio Repository / L6 Academic Portfolio / Other Outputs 为"尚未构筑"）已由 Public Archive（L4/L5）与 External Outputs（L6）替代并构筑；旧版 Personal `05_Exports/` 导出草稿保留为 legacy 兼容，不再作为新流程写入路径。规则见 `core/ARCHITECTURE.md` §8、`shared/PRIVACY.md` §4 与 `modules/public-archive-manager/WORKFLOWS.md`。

## 5. 不可被配置覆盖的边界

无论 `CONFIG.yaml` / `SCHEMA.yaml` 写了什么，以下要求始终生效（出现冲突配置项时视为无效并在 Validate 中报告）：

1. 修改正式档案、CONFIG、SCHEMA、合并、删除、发布的确认/授权要求。
2. `privacy.default_visibility` 仅允许 `private` 或 `restricted`（默认 `private`），不得为 `public_candidate`。
3. `private` / `restricted` 记录不得进入任何导出。
4. `public_candidate` 不等于批准；任何公开内容须经用户明确批准才能 `approved`；`approved` 不等于 `published`（外部发布状态独立，由用户本人执行）；`private` / `restricted` / `S1` / `S2` / `reflection` 永不得进入 Public 候选、草稿、导出或发布。
5. `00_Inbox/Raw/` 已保存的原始材料只增不改不删（保存前须通过来源权限与敏感评估）；无法识别的文件不删除不移动。
6. `core/BOUNDARIES.md` 第 4 节 P-1 ~ P-8 与 4.1 节 G-1 ~ G-4 禁止事项。
7. 风格偏好、阈值等可配置项不得改变 Core Schema 核心字段的语义。
8. 来源/内容限制与 Global Exclusion 优先于一切允许规则；权限不明确不视为允许；不得通过其他采集路径绕过；限制撤销后不得自动恢复对旧材料的处理。
9. S2 默认不采集、不复制、不归档；认证凭证（密码/API Key/访问令牌）永远禁止进入档案（任何授权不例外）；S1/S2 不得进入导出。
10. `agent_inference` 不得作为正式事实归档；`user_confirmed` 与 `verified` 必须区分。
11. 正式 ID 仅在用户确认 Conversion Plan 后分配；Draft 不提前占用正式 ID。
12. Public 记录 `approved` 必须由用户明确批准（指向具体 `pub-ID`），Agent 不得自行批准；修改已 approved 内容须用户发起并回到 `review` 重新批准；不自动覆盖已审核/已发布内容。
13. 不自动向 GitHub 推送 Public 内容、不自动创建公开仓库、不自动部署个人网站、不上传外部服务、不初始化 Public Git 远程；Public 工作流不得写入 Personal 工作区或 Skill 目录；Skill 文档/模板/测试不得包含真实 Personal 事实、私有路径或隐私信息。
14. 类型注册表 `PUBLIC_TYPES.yaml` 的扩展须经提案 → 用户明确批准 → 正式启用（`active`）；`proposed`/`approved` 类型不得用于记录；未经批准不得修改 `PUBLIC_TYPES.yaml`、`PUBLIC_SCHEMA.yaml`、Public `CONFIG.yaml` 或模板。

## 6. 初始化授权范围

用户明确指定根目录并请求初始化，即授权在该根目录内：
- 创建缺失的标准目录；
- 创建不存在的 `06_System/` 四个文件（基于 `templates/CONFIG_TEMPLATE.yaml`、`templates/SCHEMA_TEMPLATE.yaml` 生成）；
- 不覆盖、不删除、不移动任何已存在的文件或目录。

## 7. 未确认 / 含糊时的默认行为

- 用户没有明确要求写入正式档案 → 只创建草稿或给出建议。
- 来源权限或限制不明确 → 不视为允许，先询问用户。
- 确认请求发出后用户未回复或回复含糊 → 不执行写入，必要时用更明确的措辞重新确认。
- 用户确认后要求与规则冲突（如"直接把 private 记录导出"）→ 说明原因并拒绝该部分操作，可建议走合规路径（例如先确认是否将记录隐私等级改为 `public_candidate`）。
