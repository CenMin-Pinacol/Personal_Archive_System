# Archive Manager（核心模块）

## 职责

Personal Archive System 的核心模块，负责个人档案的全生命周期管理，**始终可用，可独立运行**。

| 工作流 | 作用 | 详细步骤 |
|---|---|---|
| Initialize | 在用户指定根目录创建/识别档案结构并初始化配置、Schema、索引 | `WORKFLOWS.md` §1 |
| Capture | 保存原始输入、提取结构化信息、生成待审核草稿、确认后写入正式记录 | `WORKFLOWS.md` §2 |
| Maintain | 修改字段、建立关联、调整分类、合并、归档、删除 | `WORKFLOWS.md` §3 |
| Retrieve | 自然语言检索与汇总，结果带溯源 | `WORKFLOWS.md` §4 |
| Validate | 按校验规则检查档案并输出报告 | `WORKFLOWS.md` §5 |
| Proactive（横切） | 在其他任务中主动建议归档 | `WORKFLOWS.md` §6 |

## 独立性

- 本模块不依赖 `modules/portfolio-generator/`；未启用 Generator 时全部工作流正常。
- 本模块依赖的公共文件：`core/`（ARCHITECTURE、BOUNDARIES、PRINCIPLES、PERMISSIONS）、`shared/`（DATA_MODEL、RECORD_TYPES、SOURCE_AND_EVIDENCE、PRIVACY、VALIDATION_RULES）、`templates/`。

## 核心约束（摘要，完整见 `core/PERMISSIONS.md`）

- 只读操作、保存原始输入、保存证明材料副本、创建草稿、检索、重建 INDEX：允许。
- 修改正式档案 / 新增正式记录：先展示变更并确认。
- 修改 CONFIG / SCHEMA：需要确认。
- 合并 / 删除：明确确认。
- 任何写入只能落在 `core/PERMISSIONS.md` 第 4 节的写路径白名单内；不得写入 Skill 目录或档案根目录之外。

## 写入路径一览

| 工作流 | 写入 |
|---|---|
| Initialize | 缺失的标准目录；`06_System/CONFIG.yaml`、`SCHEMA.yaml`、`CHANGELOG.md`、`INDEX.md`（仅当不存在） |
| Capture | `00_Inbox/Raw/`、`03_Evidence/<category>/`（用户提供的证明材料）、`00_Inbox/Drafts/`；确认后：记录文件、`04_Archive_History/Revisions/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md` |
| Maintain | 记录文件、`04_Archive_History/Revisions/`、`04_Archive_History/Snapshots/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md`、`00_Inbox/Drafts/`（处理草稿时）；CONFIG/SCHEMA（用户确认后） |
| Retrieve | 只读 |
| Validate | 只读；允许重建 `06_System/INDEX.md`（纯派生，告知用户） |
| Proactive | `00_Inbox/Drafts/`、`06_System/INDEX.md` 的"已拒绝的归档建议"小节 |

## 输出约定

- 每次写入后向用户简要说明：做了什么、写入了哪些文件、确认状态。
- Capture / Maintain 必须明确说明"等待确认"或"已确认并写入"。
- Validate 输出固定格式报告（见 `shared/VALIDATION_RULES.md` 第 4 节）。
