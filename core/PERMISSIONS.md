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
| 生成导出草稿（`05_Exports/`，仅 `public_candidate` 且 `sensitivity: S0` 且 `quote/export` 允许） | 允许 |
| 重建 `06_System/INDEX.md`（纯派生导航数据：记录总览 + 草稿状态汇总） | 允许 |
| 修改正式档案（含新增正式记录、改字段、加关联、改分类、归档/取消归档、改隐私等级） | 先展示变更并确认（批量/单条转换均以用户确认的 Conversion Plan 为准，见 §2） |
| 登记/修改/撤销来源限制与敏感例外（`CONFIG.yaml`：`source_restrictions` / `sensitivity_exceptions`） | 需要确认（用户明确指示登记禁止项可执行并告知；放宽/撤销必须确认） |
| 修改用户配置（`06_System/CONFIG.yaml`） | 需要确认 |
| 修改 Schema（`06_System/SCHEMA.yaml`） | 需要确认 |
| 合并正式记录 | 明确确认 |
| 删除正式记录 | 明确确认 |
| 发布公开内容 / 写入 Public Portfolio Repository（L5）（尚未构筑） | 明确授权（当前阶段不执行任何发布动作） |

说明：合并的确认标准按最严格口径执行（与删除一致，需"明确确认"）。`Conversion Plan` 的确认按"展示变更并确认"执行：展示映射、关系回填、写入文件清单与影响；用户含糊或未回复时不执行。

## 2. 确认级别定义

| 级别 | 含义 | 执行要求 |
|---|---|---|
| 允许 | 无需确认 | 可直接执行；只读操作与创建草稿/原始材料/导出草稿 |
| 展示变更并确认 | 展示具体变更后等待用户确认 | 回复中展示：目标文件、变更字段的 旧值 → 新值、影响范围；用户确认后才写入 |
| 需要确认 | 展示变更内容与影响，用户确认后执行 | 用于 CONFIG、SCHEMA 等结构性变更 |
| 明确确认 | 用户以清晰语言明确同意该具体操作 | 必须先展示被操作对象（ID、标题、路径）与后果（如快照位置、不可恢复性、受影响的引用）；用户回复必须明确指向该操作；回复含糊（如"嗯""行吧"）时重新询问，不得执行 |
| 明确授权 | 用户清晰授权某个具体的公开内容与发布行为 | 目标架构中，明确授权是形成 L5 Public Portfolio Repository 公开副本的必要条件；L5/L6 尚未构筑，当前阶段仅在导出草稿的审核清单/审核文件中记录用户授权状态，不执行发布 |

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

Agent 只允许写入下表路径（均为档案根目录内相对路径），禁止写入 Skill 目录和档案根目录之外的任何位置。

| 操作 | 允许写入的路径 | 前置条件 |
|---|---|---|
| Initialize | 缺失的标准目录（含 `01_Records/Academic_Records/`）+ `06_System/CONFIG.yaml`、`SCHEMA.yaml`、`CHANGELOG.md`、`INDEX.md`（仅当文件不存在时；`INTAKE_LOG.md` 按需创建） | 用户指定根目录并请求初始化 |
| 保存原始输入 | `00_Inbox/Raw/` | 已通过来源权限与敏感评估；仅保存筛选后的必需快照；S2 默认不保存、凭证禁止 |
| 保存证明材料副本 | `03_Evidence/<category>/` | 用户提供且通过来源权限与敏感评估；仅证明 Claim 必需 |
| 创建/更新草稿 | `00_Inbox/Drafts/` | 来源已授权（`read/process/archive` 按需） |
| 追加采集日志 | `06_System/INTAKE_LOG.md` | 采集时（只追加；≤10 行/条；不写内容/S2/凭证） |
| 修改正式档案 / 新增正式记录 / 归档 / 合并 / 删除 / Conversion | 对应记录文件、`04_Archive_History/Revisions/`、`04_Archive_History/Snapshots/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md`、`00_Inbox/Drafts/`（`archived`/`converted_to`） | 已按第 1 节完成对应确认（新增正式记录以确认的 Conversion Plan 为准） |
| 修改 CONFIG / SCHEMA | `06_System/CONFIG.yaml`（含 `sources.persistent`、`source_restrictions`、`sensitivity_exceptions`、`proactive.declined_topics`）、`06_System/SCHEMA.yaml`、`06_System/CHANGELOG.md` | 用户确认 |
| 重建 INDEX | `06_System/INDEX.md` | 纯派生数据（记录总览 + 草稿状态汇总），允许直接重建并告知用户 |
| 记录已拒绝的归档建议 | `06_System/CONFIG.yaml` 的 `proactive.declined_topics` | 用户已拒绝该建议（登记后告知用户） |
| Generator 导出草稿 | `05_Exports/<category>/` | 模块启用 + 仅使用 `public_candidate` 记录 |
| Backup（备份） | 档案根目录 `.gitignore`、`.git/`（git 元数据）；用户指定的 GitHub **private** 仓库（仅通过 git/API 推送） | 用户明确要求备份/推送；远程仓库必须为 private；不修改档案内容与格式 |

禁止写入：Skill 目录（L1）；档案根目录之外的任何路径；上表未列出的路径（含尚未构筑的 L5 Public Portfolio Repository、L6 Academic Portfolio / Other Outputs）。

> 目标架构说明：L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 尚未构筑，不在当前写路径白名单内。后续阶段若启用 L5 写入，必须同时满足：Portfolio Generator 启用 + Review 通过 + 用户明确授权 + 仅写入经审核的 `public_candidate` 公开副本（规则见 `core/ARCHITECTURE.md` §8、`shared/PRIVACY.md` §4）。

## 5. 不可被配置覆盖的边界

无论 `CONFIG.yaml` / `SCHEMA.yaml` 写了什么，以下要求始终生效（出现冲突配置项时视为无效并在 Validate 中报告）：

1. 修改正式档案、CONFIG、SCHEMA、合并、删除、发布的确认/授权要求。
2. `privacy.default_visibility` 仅允许 `private` 或 `restricted`（默认 `private`），不得为 `public_candidate`。
3. `private` / `restricted` 记录不得进入任何导出。
4. `public_candidate` 不等于发布授权；任何发布需用户明确授权；公开副本只可进入 Public Portfolio Repository（L5，尚未构筑）且必须在人工审核之后。
5. `00_Inbox/Raw/` 已保存的原始材料只增不改不删（保存前须通过来源权限与敏感评估）；无法识别的文件不删除不移动。
6. `core/BOUNDARIES.md` 第 4 节 P-1 ~ P-8 与 4.1 节 G-1 ~ G-4 禁止事项。
7. 风格偏好、阈值等可配置项不得改变 Core Schema 核心字段的语义。
8. 来源/内容限制与 Global Exclusion 优先于一切允许规则；权限不明确不视为允许；不得通过其他采集路径绕过；限制撤销后不得自动恢复对旧材料的处理。
9. S2 默认不采集、不复制、不归档；认证凭证（密码/API Key/访问令牌）永远禁止进入档案（任何授权不例外）；S1/S2 不得进入导出。
10. `agent_inference` 不得作为正式事实归档；`user_confirmed` 与 `verified` 必须区分。
11. 正式 ID 仅在用户确认 Conversion Plan 后分配；Draft 不提前占用正式 ID。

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
