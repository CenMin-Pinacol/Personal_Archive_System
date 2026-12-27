# Changelog

本文件记录 Personal Archive System Skill 的版本变更。版本号约定参照 `Learning_System`：开发迭代不逐次改版本号，未发布改动累积在 `## Unreleased`；每次上传/发布（推送）时统一修改 `SKILL.md`「版本」段、`README.md` 顶部版本号与本文件的正式条目，每次推送递增一次版本号。

## 0.4.3 — 2026-12-28

- **新增 Backup 备份操作规范**：`modules/personal-archive-manager/WORKFLOWS.md` §8（定位与安全边界、`.gitignore` 与敏感文件检查、本地 Git 初始化、日常备份与恢复）；明确仅备份 `Personal_Archive/` 工作区、远程仓库必须为 **private**、禁止提交凭证/密钥、不得把 Skill 或 `Public_Archive/` 混入备份、不强制推送、不自动后台同步。
- 同步 `SKILL.md` 任务路由（Backup 行与说明）、`README.md` 工作流表、`modules/personal-archive-manager/MODULE.md`（工作流与写入路径）、`core/PERMISSIONS.md` 写路径白名单（Backup 行）及 `core/ARCHITECTURE.md` 目录树说明。
- 版本号按约定递增 0.4.2 → 0.4.3。

## 0.4.2 — 2026-12-28

- **模块目录重命名（与 personal / public 对应）**：`modules/archive-manager/` → `modules/personal-archive-manager/`；`modules/portfolio-generator/` → `modules/public-archive-manager/`。目录内 `MODULE.md`、`WORKFLOWS.md` 的规则内容与模块名称（Archive Manager / Portfolio Generator）不变；`CONFIG.yaml` 配置键 `modules.portfolio_generator.enabled` 保持原键名。
- 同步更新 `SKILL.md`、`README.md`、`INSTALL.md`、`core/`、`shared/`、`tests/` 与项目根 Phase 设计/执行文档中的路径引用；未修改 `Personal_Archive/` 档案数据。
- 版本号按约定递增 0.4.1 → 0.4.2。

## 0.4.1 — 2026-12-28

- **`SKILL.md` frontmatter 描述对齐 v0.4.0 工作流**：`description` 增加日常操作路由（Create 新增 / Update 更新 / Relate 关联 / Reflect 反思）与对应触发描述（审阅/转换草稿、建立记录关联、记录个人反思等）；`when_to_use` 同步补充新增/修改/关联/反思、审阅/转换草稿等触发词；不改变规则语义与正文工作流。
- 版本号按约定递增 0.4.0 → 0.4.1。

## 0.4.0 — 2026-12-27

Phase 3 Stage 3：日常档案维护（Create / Update / Relate / Reflect）流程补齐与最小规则调整；不新增记录类型、字段、目录、脚本或自动化机制。

### 新增

- **`WORKFLOWS.md` §7 日常操作路由**：
  - §7.1 路由总表：Create（Intake → Review → Conversion）、Update（update 草稿或 Maintain）、Relate（§3.3）、Reflect（Intake + 反思规则）、Retrieve（只读）；不要求用户学习固定命令。
  - §7.2 Update 分类：事实纠正 / 信息补充 / 状态变化 / 观点变化及处理；明确记录顶层 `status` 是档案生命周期而非经历进展状态；观点变化不覆盖旧反思原文与时间；两条入口（新信息默认 `action: update` 草稿；明确字段直接指令走 Maintain §3.2），均需旧值→新值对比、确认、revisions 与 CHANGELOG。
  - §7.3 Relate 规则摘要：明确事实依据与理由、禁止无意义关联、用户确认后才写入、写入前后检查（两端存在/词表/自身/V-10）、双向关系分别确认不自动镜像。
  - §7.4 Reflect 规则摘要：触发（用户明确要求或明确同意建议）、适合性、保留原意（可结构/语言整理但不新增观点且经 Review 确认）、时间与观点变化处理、不转为客观事实/正式经历。
  - §7.5 任务结束汇报：读取来源 / 检索记录 / Draft 或修改建议 / 待用户确认 / 正式归档状态五项；纯检索不写档案。
  - §7.6 混合与不明确请求：多操作拆分并分别确认；不明确先问；继续遵守 Phase 1 治理与 Phase 2 流程。
- **`tests/DAILY_MAINTENANCE_TESTS.md`**：T3-01 ~ T3-10 日常维护场景测试（Create / Update / Update 分类 / Relate / Reflect / 纯检索 / 拒绝停止 / 不代写反思 / 不明确与混合请求 / 任务小结）。

### 变更

- **`WORKFLOWS.md`**：§2.1（Update 分类引用、关联依据引用、§7.5 小结）、§3 通用规则（Update 两条入口）、§3.2（改动类型判定、旧值→新值对比、观点变化特别处理）、§3.3（事实依据、有效性检查、双向关系独立确认、草稿路径）。
- **`shared/RECORD_TYPES.md` §8 reflection**：补充触发、保留原意与语言润色边界、时间与观点变化保留、不得转为客观事实/正式经历。
- **`core/BOUNDARIES.md` P-3**：允许在不改变原意、不新增观点/评价前提下协助语言润色（润色稿须用户确认）；不得将个人观点自动转为客观事实或正式经历。
- **`templates/REFLECTION_TEMPLATE.md`**：同步触发、语言润色、时间与变化、不转为事实说明。
- **`SKILL.md`、`README.md`、`modules/personal-archive-manager/MODULE.md`**：增加日常操作路由入口、红线（检索授权≠修改/归档授权；观点≠事实）、任务结束汇报约定与测试文件索引；版本 0.3.1 → 0.4.0。

### 说明

- 兼容 Phase 1 信息治理（Basis / Verification / Sensitivity / Source Policy / Conflict）与 Phase 2（Intake / Review / Conversion / 六态草稿）；不改变现有记录类型与 Schema；未修改 `Personal_Archive/` 任何文件；Portfolio Generator 保持禁用；L5/L6 仍未构筑。

## 0.3.1 — 2026-12-27

- **目录命名统一**：私有档案工作区示例/引用目录名 `PersonalArchive/` → `Personal_Archive/`（下划线分隔，与 Skill 目录 `Personal_Archive_System/` 风格一致）；未来公开工作区（L5）规划命名为 `Public_Archive/`（与 `Personal_Archive/` 同级；尚未构筑，不创建）。同步更新 `SKILL.md`、`README.md`、`INSTALL.md`、`core/ARCHITECTURE.md`、`tests/INFORMATION_GOVERNANCE_TESTS.md` 与 `.gitignore`（忽略 `/Personal_Archive/`、`/Public_Archive/`）。
- 本次为文档/命名约定更新，不改动档案数据与规则语义；按版本约定递增版本号 0.3.0 → 0.3.1。

## 0.3.0 — 2026-12-27

Phase 1 信息治理（Information Governance）+ Phase 2 采集/审核/转换与学业记录。仅修改 Skill 规则、模板与测试规范；不重写已有个档案记录与草稿。

### 新增

- **`shared/INFORMATION_GOVERNANCE.md`**（信息治理唯一规则来源）：
  - 依据（`basis`：`primary_source` / `user_statement` / `multiple_sources` / `agent_inference`）与核验状态（`verification_status`：`verified` / `user_confirmed` / `pending` / `conflicted`）两个独立维度，附着于 Claim 级 `claims`；
  - 来源/内容两级权限（`read` / `process` / `archive` / `quote` / `export`；`allowed` / `prohibited`），评估顺序 Global Exclusion > 来源级 > 内容级；权限不明确不视为允许；`no_quote`；撤销限制后须重新授权；
  - 敏感等级 `S0` / `S1` / `S2`（与 `visibility` 正交）：S2 默认不采集/不复制/不归档，认证凭证永远禁止入档；
  - 冲突检测（object / time_range / definition / unit / calculation）与冲突类型/状态、`conflicts[]` 结构（不擅自裁定）；
  - 来源授权：Persistent Sources（`CONFIG.sources.persistent[]`）与 Temporary Sources；**资料检索授权 ≠ 归档授权**。
- **`templates/ACADEMIC_RECORD_TEMPLATE.md`** 与 `academic_record` 类型（前缀 `acad`，目录 `01_Records/Academic_Records/`；字段 `institution`、`academic_year` 必填，`term`、`gpa`、`rank`、`ranking_scope`、`credits_total`、`courses` 可选）。
- **`templates/CONFIG_TEMPLATE.yaml` → `config_version: "0.3"`**：新增 `proactive: { enabled, declined_topics }`、`sources: { persistent: [] }`、`source_restrictions: []`、`sensitivity_exceptions: []`。
- **`templates/SCHEMA_TEMPLATE.yaml` → `schema_version: "0.3"`**：`record_types.academic_record`；`core_fields` 新增可选 `claims`、`sensitivity`；新增枚举（`draft_status` 6 态、`sensitivity`、`date_precision`、`basis`、`verification_status`、`conflict_type`、`conflict_status`、`restriction_action`、`permission_value`、`restriction_scope`）。
- **测试规范**：`tests/INFORMATION_GOVERNANCE_TESTS.md`（IG-01 ~ IG-15 静态校验 + IG-T01 ~ IG-T14 行为测试）、`tests/PHASE_2_TESTS.md`（P2-T01 ~ P2-T13）；`shared/VALIDATION_RULES.md` 新增 IG-01 ~ IG-15 与 P2-V01 ~ P2-V09。

### 变更

- **工作流重构（原 Capture → Intake / Review / Conversion）**：
  - Intake：治理闸门（Source Authorization → Restriction Evaluation → Sensitivity Assessment）→ 最小化 Raw/Evidence 快照 → Claim 提取（basis/verification_status）→ 冲突检测 → 草稿（`claims`/`conflicts`/`intake`/`uncertainties[].status`/`sensitivity_suggestion`）→ 追加 `06_System/INTAKE_LOG.md`（≤10 行/条，无内容/S2/凭证）→ INDEX 草稿汇总；
  - Review：接受（`accepted`）/修改（`needs_revision`）/拒绝（`rejected`）/暂缓（`deferred`）/重新打开（`pending_review`）；`accepted` 仅表示可进入 Conversion，不写正式记录；
  - Conversion：Preflight（只读）→ Conversion Plan → 用户确认 → 执行（确认后才分配正式 ID；create/update；保存 revisions；关系回填 `draft-*` → 正式 ID）→ Draft `archived` + `converted_to` → CHANGELOG（含 `draft:`）→ INDEX → Integrity Check；失败不引入事务，先检查已写入结果、不自动回滚；单条转换 = N=1 同一流程；Draft 不预占正式 ID。
- **草稿状态 6 态**：`pending_review` / `needs_revision` / `accepted` / `rejected` / `deferred` / `archived`；旧版草稿 `accepted`（legacy）视为已转换等价，不改写；`confidence_marks` 为 legacy 字段。
- **日期可选精度** `precision: day | month | year | academic_year | range`（`academic_year`: `YYYY-YYYY`）；无 precision 旧记录继续有效。
- **INDEX 纯派生**：结构改为「正式记录总览 + 草稿状态汇总」；原「已拒绝的归档建议」迁至 `CONFIG.proactive.declined_topics`（旧档案兼容读取）。
- **默认不改写旧档案**：旧版 CONFIG（缺 `sources` 等）与 SCHEMA（v0.2）继续可用；缺失枚举回退 Skill 内置定义。
- **Portfolio Generator 治理过滤**：仅 `sensitivity: S0`、来源 `quote`/`export` 允许且遵守 `no_quote` 的内容；标注 `verification_status`；S1/S2 与认证凭证不得进入导出。
- **校验规则**：V-08（日期 precision）、V-16（INDEX / 草稿汇总）、V-20（非终态草稿滞留：`pending_review` / `needs_revision` / `deferred`）同步更新；Retrieve 增加 `quote` 权限检查与核验状态展示。
- **文档**：`SKILL.md`、`core/`、`shared/`、`modules/`、`README.md`、`INSTALL.md` 与既有测试规范同步至 v0.3（Capture 命名、草稿 6 态、declined topics 等）；`tests/TEST_REPORT.md` 标注为 v0.2 历史报告。

### 档案侧可选迁移（未在本版本自动执行；需用户确认后在具体档案中按其规则执行）

- `CONFIG.yaml` 增加 `proactive`、`sources`、`source_restrictions`、`sensitivity_exceptions`（并修正旧模板遗留的无效注释键）；
- `SCHEMA.yaml` 升级到 v0.3 枚举与 `academic_record`；
- 创建 `01_Records/Academic_Records/`；首次 Intake 时创建 `06_System/INTAKE_LOG.md`；
- 重建 INDEX（正式记录总览 + 草稿状态汇总；将旧「已拒绝的归档建议」内容转入 CONFIG 后移除旧小节）；
- 旧记录/旧草稿（legacy `accepted`）**不做重写**。

### 说明

- **版本号约定（参照 `Learning_System`）**：开发迭代不逐次改版本号，未发布改动累积在 `## Unreleased`；每次推送/发布时统一修改 `SKILL.md`「版本」段、`README.md` 顶部版本号与 CHANGELOG 正式条目，每次推送递增版本号（本次 0.2.0 → 0.3.0 为 Phase 1 + Phase 2 发布）。
- 新增 IG / P2 测试规范为规则与场景定义，尚未在沙盒中执行并生成新测试报告。
- 仍不含自动化脚本、数据库或外部服务；L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 仍为"已定义、尚未构筑"。

## 0.2.0 — 2026-12-27

首个公开版本（设计基线 v0.2）。

### 新增

- **Skill 规则体系**：`SKILL.md`（入口、会话启动流程、任务路由、红线摘要）+ `core/`（架构 / 边界 / 原则 / 权限）+ `shared/`（数据模型 / 记录类型 / 来源与证据 / 隐私 / 校验规则）+ `modules/`（Archive Manager 核心模块、Portfolio Generator 可选模块）。
- **Archive Manager 工作流**：Initialize、Capture（原始输入 → 待审核草稿 → 用户确认 → 正式记录）、Maintain（修改 / 关联 / 分类 / 合并 / 归档 / 删除）、Retrieve、Validate（V-01 ~ V-20）、Proactive 主动建议。
- **Portfolio Generator 工作流（可选，默认禁用）**：Select → Transform → Export → Review；只读取 `visibility: public_candidate` 的 `verified` 记录，导出草稿标记 `draft_unreviewed` / `pending_user_review`；单次任务参数只写入导出草稿，不写入长期配置。
- **对象层次与下游公开层**：定义 L1 Skill / L2 User Configuration / L3 Private Personal Archive / L4 Generated Outputs / L5 Public Portfolio Repository / L6 Academic Portfolio / Other Outputs；其中 L5、L6 为目标架构，**尚未构筑**（不创建、不写入、不发布）。
- **数据模型**：Core Schema（id / type / title / dates / status / visibility / summary / content / sources / evidence / relations / tags / fields / extensions / created_at / updated_at）、9 种记录类型（education、research、project、activity、award、publication、skill、reflection、other）、三层扩展模型（Core / Record Type `fields` / Custom `extensions`）。
- **隐私与权限**：三级隐私（private / restricted / public_candidate）；5 级确认（允许 / 展示变更并确认 / 需要确认 / 明确确认 / 明确授权）；写路径白名单；不可被配置覆盖的系统级边界。
- **历史与索引**：档案级 `CHANGELOG.md`、`04_Archive_History/Revisions/`、`04_Archive_History/Snapshots/`、派生导航 `06_System/INDEX.md`。
- **模板**：记录模板（通用 / 项目 / 奖项 / 反思）、`CONFIG_TEMPLATE.yaml`、`SCHEMA_TEMPLATE.yaml`。
- **测试**：4 类测试规范（BT / DT / PT / WT，共 38 个用例）与沙盒测试报告（12/12 验收场景通过，V-01 ~ V-20 校验规则全部命中）。
- **仓库根文件**：`README.md`、`INSTALL.md`、`CHANGELOG.md`、`.gitattributes`、`.gitignore`。

### 变更

- **Skill 名称**：统一为 `Personal_Archive_System`（目录名、`SKILL.md` 的 `name`、GitHub 仓库名）；早期名称已弃用。
- **档案目录命名规范（强制）**：一级目录 `编号_首字母大写的英文名`（`00_Inbox`、`01_Records`、`02_Reflections`、`03_Evidence`、`04_Archive_History`、`05_Exports`、`06_System`）；二级子目录首字母大写、不带编号（如 `Raw`、`Education`、`Certificates`）。`SCHEMA.yaml` 的 `record_types.<type>.directory` 与全部规则文档已同步。
- **发布相关规则**：从"不提供发布动作"明确为——下游公开层 L5/L6 已定义但尚未构筑；目标架构中经筛选、转换、人工审核并获用户明确授权的公开副本才可进入 Public Portfolio Repository。

### 说明

- 第一版不含自动化脚本、数据库或外部服务；由 Agent 直接按规则执行文件读写与校验。
- 个人档案工作区（`Personal_Archive/`，采用 `00_Inbox` … `06_System` 结构）独立于 Skill 目录，不随本仓库分发。
