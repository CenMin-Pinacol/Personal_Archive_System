# Public Archive Manager（可选模块，默认禁用；原 Portfolio Generator）

## 定位

在独立的 **Public Archive 工作区（L4/L5）** 中管理个人公开内容的全生命周期：**Initialize → Select → Transform → Review → Export / Maintain / Validate / Withdraw**，并管理开放式内容分类（类型注册表 `PUBLIC_TYPES.yaml`）与受控扩展（类型提案）。

Public Archive 不是 Personal Archive 的公开副本，也不是简单的简历生成器：它保存经过筛选、编辑和**用户明确批准**的公开表达，并独立记录来源映射（`SOURCE_MAP.yaml`）、审核状态（`review_status`）与外部发布状态（`publications[]`）。

数据流（严格单向，禁止 Public 反向修改 Personal）：

```text
L3 Personal Archive（只读）
      │  Select（仅 verified + public_candidate + S0 + quote/export 允许，排除 reflection）
      ▼
Candidates（00_Inbox/Candidates/，不占 pub ID，不对外）
      │  Transform（允许重组/组合多条来源，不得补充未证实事实；不确定用 [待确认：…]）
      ▼
Public Drafts（01_Records/pub-NNN.md，review_status: draft / review）
      │  Review（事实/来源/证据/隐私/资产授权/表达/夸大/分类/类型检查 + 用户明确批准）
      ▼
L5 Public Archive（review_status: approved；保留 withdrawn / archived 历史）
      │  Export（仅 approved；resume / statement / website / portfolio）
      ▼
L6 External Outputs（Public_Archive/03_Exports/<场景>/）── 外部发布由用户本人执行（Skill 不自动发布）
```

**重新审核与发布事实**：`approved` 内容修改后进入 `review` 时，`publications[]` 保留真实历史（不删除/不伪造），active 条目（`exported`/`published`）标 `content_stale: true`，表示外部已有版本仍处于发布状态但可能与当前待审内容不一致；重新批准不自动清除 stale、不自动重新导出或对外更新，由用户决定重新导出或自行更新外部平台后确认（详见 `shared/PUBLIC_DATA_MODEL.md` §4）。

**治理政策入口**：展示分类（Type / Category / Tags / Export Target 分离；推荐 `academic` / `awards` / `activities` / `projects`）、六维 Eligibility（Eligible / Conditional / Ineligible / Already Covered）、生命周期映射（Rejected→`archived`、Published 由 `publications[]` 表达、不新增状态）、审核清单与 6–12 个月维护复核建议统一见 `shared/PUBLIC_GOVERNANCE.md`。**Eligible 与 Review PASS 均不等于 Approval**；Agent 只能检查、评估、建议，不得自行批准、修改 Personal `visibility` 或执行 Publish；不得未经授权自动创建定时任务。

## 工作区与启用条件

- **Public 工作区**：`Public_Archive/`（默认与 `Personal_Archive/` 同级；独立目录、独立 `04_System/`、独立 Schema；结构见 `core/ARCHITECTURE.md` 与 `shared/PUBLIC_DATA_MODEL.md`）。
- **启用条件**：Personal Archive 的 `06_System/CONFIG.yaml` 中 `modules.public_archive_manager.enabled: true`（修改需用户确认，Agent 不得擅自修改）。
  - 未启用时：Select / Transform / Review / Export / Maintain / Withdraw 等涉及内容的工作流应停止并说明"需用户确认启用可选模块"。
  - Initialize（仅创建空工作区）与只读 Validate **不要求**启用开关；Initialize 报告如实说明当前启用状态并提示。
- Archive Manager（`modules/personal-archive-manager/`）不依赖本模块；未启用时 Archive Manager 全部工作流正常。

## 工作流

| 工作流 | 作用 | 详细步骤 |
|---|---|---|
| Initialize | 检查配置与 Personal 路径、检查路径冲突、初始化空 Public 工作区（目录 + 04_System 文件 + README）；不覆盖、不导入个人内容 | `WORKFLOWS.md` §1 |
| Select | 从 Personal 只读筛选可公开候选（用户指定或 Agent 推荐）；治理/隐私过滤；识别隐私风险；生成候选清单 `00_Inbox/Candidates/select-*.md` | `WORKFLOWS.md` §2 |
| Transform | 将候选转换为公开表达草稿 `01_Records/pub-NNN.md`（可组合多条来源、重新组织；不得补充未证实事实/夸大；占位符）；建立 `SOURCE_MAP`；更新 INDEX/CHANGELOG | `WORKFLOWS.md` §3 |
| Review | 展示审核清单（含模板一致/字段合规/重新审核 stale 检查）；用户决定 批准（→ `approved`，明确批准）/ 修改（→ `draft`）/ 拒绝（→ `archived`）；批准前置条件检查；不自动清除 `content_stale`；Agent 不得自行批准 | `WORKFLOWS.md` §4 |
| Export | 仅用 `approved` 记录生成场景输出到 `03_Exports/{Resumes,Statements,Website,Portfolios}/`；按 target 维护 `publications[]`（`exported` 更新 `content_stale: false`；保留 `published`/`withdrawn` 历史）并记 `PUBLISH_LOG.md`；不自动发布 | `WORKFLOWS.md` §5 |
| Maintain | 来源变化检查（`pending_review` 标记与复核提醒，不自动覆盖）；修改记录（approved 修改回到 review、active 发布条目标 `content_stale: true`、需重新 Review）；外部更新确认清除 stale；过时/已发布复核；类型注册表与字段演化；归档/撤回入口；索引与日志 | `WORKFLOWS.md` §6 |
| Validate | 按 Public 校验规则 PV-01 ~ PV-21（含 PV-06 字段/未声明、PV-09 发布状态/content_stale、PV-17 重新审核一致性、PV-19 template 元数据）检查 Schema、ID、来源映射、类型注册表、审核/发布状态、索引、导出与隐私边界，输出 Public 校验报告 | `WORKFLOWS.md` §7 |
| Withdraw | 仅对 approved 记录：从 Public Archive 撤回（`withdrawn`）或从某平台撤回（`publications[].status: withdrawn` + `content_stale: false`）；保留记录/发布历史；不删 Personal 来源；不擅自执行外部删除 | `WORKFLOWS.md` §8 |
| 类型不匹配处理 / 类型提案（横切） | 现有类型不匹配时说明并提交类型提案 `00_Inbox/TypeProposals/typeproposal-*.md`（状态 `pending`/`deferred`/`approved`/`rejected`）；用户明确批准前不得修改 `PUBLIC_TYPES.yaml`/Schema/模板；Transform 按注册表 `template` 字段解析模板；字段演化按 `shared/PUBLIC_DATA_MODEL.md` §6.6 | `WORKFLOWS.md` §9、§6.5.1 |
| Public Retrieve（只读辅助，横切） | 经 `PUBLIC_INDEX.md` 导航只读查询 `01_Records/`、`SOURCE_MAP` 与发布状态；不写入任何文件；`00_Inbox/Drafts/` 为非结构化可选输入区（不对外、不占 ID） | `WORKFLOWS.md` §10 |

> 审核状态（`review_status`: candidate / draft / review / approved / withdrawn / archived）与外部发布状态（`publications[]`: exported / published / withdrawn + `content_stale`）**相互独立**；`approved` ≠ `published`。修改已批准内容回 `review` 时保留发布历史并将 active 条目 `content_stale: true`，重新批准不自动清除、不自动导出/发布。详见 `shared/PUBLIC_DATA_MODEL.md` §3–§4。
>
> **Reflection 边界**：Personal `reflection` 不直接进入 Public（调整隐私/敏感等级不构成公开授权）；仅可作事实线索/写作素材，须先在 Personal 独立核实并形成非 `reflection` 正式记录，再经 Select → Transform → Review 用户批准（`shared/PRIVACY.md` §3）。

## 独立性

- 本模块依赖公共规则：`core/`（ARCHITECTURE、BOUNDARIES、PRINCIPLES、PERMISSIONS）、`shared/`（PUBLIC_GOVERNANCE、PUBLIC_DATA_MODEL、PRIVACY、INFORMATION_GOVERNANCE、VALIDATION_RULES、DATA_MODEL 参考）与 `templates/PUBLIC_*`。
- 本模块**只读** Personal Archive（读取 `06_System/CONFIG.yaml`、`06_System/INDEX.md` 与来源记录）；不写入、不修改、不删除 Personal 任何文件。
- Archive Manager 不依赖本模块；未启用本模块时 Personal 档案管理不受影响。
- Public 工作区不依赖 Personal 的特定目录结构：来源定位通过 Personal `06_System/INDEX.md`（导航）或只读扫描；Personal 不可读时 Validate 来源检查报告 SKIP/INFO，不硬失败。

## 不可违反的边界（摘要）

| 必须 | 禁止 |
|---|---|
| 只读 Personal；仅 `verified` + `visibility: public_candidate` + `sensitivity: S0` + 非 `reflection` + `quote`/`export` 允许的来源可进入 Public | 修改/删除 Personal 任何文件、配置、索引、历史或 Git；把 `private`/`restricted`/`S1`/`S2`/`reflection` 内容自动或手动带入 Public |
| `verified` 不代表可公开；`public_candidate` 不等于批准；每条记录经用户明确批准后才可 `approved`（Agent 不得自行批准） | 自动批准；因用户曾公开类似内容推断新内容可公开；把 `approved` 等同于 `published` |
| 每条 Public 记录可追溯来源（`SOURCE_MAP.yaml`）；无来源内容必须说明核验依据（`verification_note`） | 编造来源、夸大贡献/成果/荣誉、改变角色/作者位次/奖项等级/日期/机构；直接引用或可识别复述 `no_quote`/受限来源 |
| 不确定内容使用 `[待确认：…]` 占位符；`approved` 前必须消除 | 把 `pending`/`conflicted` Claim 或 `agent_inference` 写成确定事实 |
| Export 只使用 `review_status: approved` 记录，写入 `03_Exports/`；`publications` 独立管理并保留 `content_stale`/历史 | 导出 `draft`/`review`/`withdrawn`/`archived`（重新审核中保留的 stale 历史不算可导出）；删除/伪造发布历史；自动向 GitHub 推送、自动创建公开仓库、自动部署网站、自动上传外部服务 |
| 修改已批准内容须用户发起 → 回到 `review`；保留 `publications[]` 历史并将 active 条目 `content_stale: true`；重新批准不自动清除，需用户决定重新导出/外部更新确认 | 自动覆盖已审核/已发布内容；自动删除/重置发布历史；自动清除 `content_stale` 或自动对外更新 |
| 来源变化只标记 `pending_review` 并提醒用户复核 | 自动覆盖已审核/已发布的 Public 内容；自动执行外部平台删除 |
| 类型扩展走提案（`pending`/`deferred`/`approved`/`rejected`）→ 用户明确批准 → 正式启用（`active`）；Transform 按 `PUBLIC_TYPES.yaml` 的 `template` 字段解析模板（内置 `templates/` 或 `04_System/Templates/<type_id>_TEMPLATE.md`）；字段演化按 `PUBLIC_DATA_MODEL` §6.6；注册表/Schema/CONFIG/模板修改需确认 | 未经用户批准修改类型注册表、Public Schema、模板或新增正式类型；按类型名硬编码模板；模板缺失/路径非法时静默回退；未声明字段；自动修改现有记录；为每类内容硬编码目录/path |
| 所有写入仅在 Public 工作区写路径白名单内；Skill 文档/模板/测试不含个人真实信息 | 把 Personal 文件复制进 Skill 仓库；将 Personal 私有路径、个人事实、隐私信息写入 Skill 文档；单次任务参数写入长期配置 |

## 写入路径白名单（Public 工作区）

仅允许写入 Public 根目录（默认 `Public_Archive/`）内的以下路径（相对 Public 根）：

| 操作 | 允许写入 |
|---|---|
| Initialize | 缺失的标准目录；`04_System/CONFIG.yaml`、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`、`PUBLIC_INDEX.md`、`SOURCE_MAP.yaml`、`PUBLISH_LOG.md`、`CHANGELOG.md`、`README.md`（仅当不存在） |
| Select | `00_Inbox/Candidates/select-*.md` |
| Transform | `01_Records/pub-*.md`（`draft`）、`SOURCE_MAP.yaml`、`PUBLIC_INDEX.md`、`CHANGELOG.md`、`00_Inbox/Candidates/`（候选状态） |
| Review | `01_Records/pub-*.md`（状态/审核字段）、`SOURCE_MAP.yaml`（`last_checked`）、`PUBLIC_INDEX.md`、`CHANGELOG.md` |
| Export | `03_Exports/<场景目录>/<YYYYMMDD>-<slug>.md`、`01_Records/pub-*.md` 的 `publications[]`/`updated_at`、`PUBLISH_LOG.md`、`CHANGELOG.md`、`PUBLIC_INDEX.md` |
| Maintain | `01_Records/`、`SOURCE_MAP.yaml`、`PUBLIC_INDEX.md`、`PUBLIC_TYPES.yaml`（经用户确认）、`00_Inbox/TypeProposals/`、`04_System/Templates/<type_id>_TEMPLATE.md`（仅用户确认的新类型模板）、`03_Exports/`（仅用户确认的移除/重新生成）、`CHANGELOG.md`、`PUBLISH_LOG.md` |
| Validate | 只读；允许重建 `PUBLIC_INDEX.md`（派生，告知用户） |
| Withdraw | `01_Records/pub-*.md`（`withdrawn` / `publications`）、`PUBLISH_LOG.md`、`PUBLIC_INDEX.md`、`CHANGELOG.md` |
| 类型提案 / 公开资产 | `00_Inbox/TypeProposals/typeproposal-*.md`（提案允许）；`02_Assets/{Images,Documents}/`（仅用户提供并确认可公开）；`PUBLIC_TYPES.yaml`、`04_System/Templates/<type_id>_TEMPLATE.md` 仅用户明确批准后 |

禁止写入：Skill 目录；Personal Archive 根目录及其任何文件（只读）；Public 根目录之外的任何路径；上述未列出路径；Git 远程/网站部署目标。

## 读取范围

- Personal Archive（只读）：`06_System/CONFIG.yaml`（检查启用与 `source_restrictions`）、`06_System/INDEX.md`（导航）、`01_Records/` 与 `02_Reflections/` 中满足来源资格或来源映射指向的记录（仅用于 Select 筛选与 Maintain 来源检查）。
- Public 工作区：`04_System/*`、`01_Records/`、`00_Inbox/`、`02_Assets/`、`03_Exports/`。
- 规则文件：`core/PERMISSIONS.md`、`core/BOUNDARIES.md`、`shared/PUBLIC_GOVERNANCE.md`、`shared/PUBLIC_DATA_MODEL.md`、`shared/PRIVACY.md`、`shared/INFORMATION_GOVERNANCE.md`、`shared/VALIDATION_RULES.md`、`modules/public-archive-manager/WORKFLOWS.md`、`templates/PUBLIC_*`。

## 输出约定

- 每次写入后向用户简要说明：做了什么、写入了哪些文件、当前状态与未完成项。
- Initialize 输出 `== PUBLIC INITIALIZE REPORT ==`；Select 输出候选摘要（含排除统计）；Transform 输出草稿摘要与待确认事项（明确"未批准，不可导出"）；Review 输出审核清单与用户决定记录（批准/修改/拒绝）；Export 输出导出文件清单与 `source_public_records`（明确"未对外发布"）；Maintain 输出来源复核清单/变更；Validate 输出 `== PUBLIC VALIDATION REPORT ==`；Withdraw 输出撤回记录与外部平台提醒。
- 任何工作流必须如实区分：**候选 / 草稿 / 待审 / 已批准 / 已导出 / 已发布 / 已撤回**，并区分**发布历史状态**与 **`content_stale`（外部内容可能早于当前内容）**；不得把草稿或批准表述为"已发布"，不得把 stale 历史发布条目当作当前内容已批准。
