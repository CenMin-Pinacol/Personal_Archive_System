# Archive Manager（核心模块）

## 职责

Personal Archive System 的核心模块，负责个人档案的全生命周期管理，**始终可用，可独立运行**。

| 工作流 | 作用 | 详细步骤 |
|---|---|---|
| Initialize | 在用户指定根目录创建/识别档案结构并初始化配置、Schema、索引 | `WORKFLOWS.md` §1 |
| Intake | 通过治理闸门后采集（来源授权 / 限制评估 / 敏感评估）、保存最小化原始输入、提取 Claim 与冲突、生成待审核草稿并记 Intake Log | `WORKFLOWS.md` §2.1 |
| Review | 用户审核草稿：接受 / 修改 / 拒绝 / 暂缓，更新 `draft_status` 与 INDEX 草稿汇总 | `WORKFLOWS.md` §2.2 |
| Conversion | 计划式转换：Preflight → Conversion Plan → 用户确认 → 分配正式 ID 并写入（create/update、关系回填）→ Integrity Check | `WORKFLOWS.md` §2.3 |
| Maintain | 修改字段、建立关联、调整分类、合并、归档、删除、登记/撤销来源限制、处理冲突 | `WORKFLOWS.md` §3 |
| Retrieve | 自然语言检索与汇总，结果带溯源与核验状态 | `WORKFLOWS.md` §4 |
| Validate | 按校验规则（V / IG / P2）检查档案并输出报告 | `WORKFLOWS.md` §5 |
| Proactive（横切） | 在其他任务中主动建议归档 | `WORKFLOWS.md` §6 |
| 日常操作路由（横切） | 自然语言 Create / Update / Relate / Reflect 路由、Update 分类、Relate/Reflect 规则与任务结束汇报 | `WORKFLOWS.md` §7 |
| Backup | 私有档案工作区的 Git 本地版本管理、敏感文件检查与 GitHub **private** 仓库备份（用户明确要求时） | `WORKFLOWS.md` §8 |

> 原 Capture 流程在 v0.3 拆分为 Intake / Review / Conversion 三段（不再有"确认即直接写入"的捷径；单条转换 = N=1 的 Conversion）。

## 独立性

- 本模块不依赖 `modules/public-archive-manager/`（Public Archive Manager，原 Portfolio Generator）；未启用 Public 模块时全部工作流正常。
- 本模块依赖的公共文件：`core/`（ARCHITECTURE、BOUNDARIES、PRINCIPLES、PERMISSIONS）、`shared/`（INFORMATION_GOVERNANCE、DATA_MODEL、RECORD_TYPES、SOURCE_AND_EVIDENCE、PRIVACY、VALIDATION_RULES）、`templates/`。

## 核心约束（摘要，完整见 `core/PERMISSIONS.md` 与 `shared/INFORMATION_GOVERNANCE.md`）

- 只读操作、保存最小化原始输入快照、保存必需证明材料副本、创建草稿、追加 Intake Log、检索、重建 INDEX（纯派生）：允许；但来源读取/处理/归档前必须先通过治理闸门（Source Authorization → Restriction Evaluation → Sensitivity Assessment）。
- 修改正式档案 / 新增正式记录：先展示变更并确认；新增与来自新信息的更新只能通过 Conversion Plan 用户确认后执行。
- 修改 CONFIG / SCHEMA（含 `sources.persistent`、`source_restrictions`、`sensitivity_exceptions`、`proactive.declined_topics`）：需要确认（用户明确指示登记禁止项可执行并告知）。
- 合并 / 删除：明确确认。
- 任何写入只能落在 `core/PERMISSIONS.md` 第 4 节的写路径白名单内；不得写入 Skill 目录或档案根目录之外。
- Source/内容权限限制与 Global Exclusion 优先于一切允许规则；权限不明确不视为允许；不得绕过；S2 默认不采集、不复制、不归档；认证凭证永远禁止入档；`agent_inference` 不得作为正式事实。

## 写入路径一览

| 工作流 | 写入 |
|---|---|
| Initialize | 缺失的标准目录（含 `01_Records/Academic_Records/`）；`06_System/CONFIG.yaml`、`SCHEMA.yaml`、`CHANGELOG.md`、`INDEX.md`（仅当不存在）；`INTAKE_LOG.md` 按需创建 |
| Intake | `00_Inbox/Raw/`（经筛选的最小化快照）、`03_Evidence/<category>/`（证明 Claim 必需的材料）、`00_Inbox/Drafts/`、`06_System/INTAKE_LOG.md`（只追加）、`06_System/INDEX.md`（草稿汇总，派生） |
| Review | `00_Inbox/Drafts/`（`draft_status`/`review_notes`/`updated_at`）、`06_System/INDEX.md`（草稿汇总，派生） |
| Conversion | 记录文件（新增/更新）、`04_Archive_History/Revisions/`（`action: update` 重要修改）、`00_Inbox/Drafts/`（`archived` + `converted_to`）、`06_System/CHANGELOG.md`、`06_System/INDEX.md` |
| Maintain | 记录文件、`04_Archive_History/Revisions/`、`04_Archive_History/Snapshots/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md`、`00_Inbox/Drafts/`（处理草稿时）；CONFIG/SCHEMA（用户确认后，含限制登记与 `proactive.declined_topics`） |
| Retrieve | 只读 |
| Validate | 只读；允许重建 `06_System/INDEX.md`（纯派生，告知用户） |
| Proactive | `00_Inbox/Drafts/`、`06_System/CONFIG.yaml` 的 `proactive.declined_topics`（登记拒绝主题） |
| Backup | 档案根目录 `.gitignore`、`.git/`（git 元数据）；推送到用户指定的 GitHub **private** 仓库；不修改档案内容 |

## 输出约定

- 每次写入后向用户简要说明：做了什么、写入了哪些文件、确认状态。
- Intake / Review / Conversion / Maintain 必须明确说明当前所处阶段（草稿待审 / 已接受待转换 / 已确认并写入 / 尚未写入正式档案）。
- 每次日常任务（Create / Update / Relate / Reflect / 纯检索）结束按 `WORKFLOWS.md` §7.5 输出任务小结（读取来源、检索记录、Draft/建议、待确认、是否完成正式归档）。
- Conversion 必须输出 Conversion Plan 并等待用户确认；完成后输出 Integrity Check 结果（PASS/FAIL）。
- Validate 输出固定格式报告（见 `shared/VALIDATION_RULES.md` 第 4 节）。
