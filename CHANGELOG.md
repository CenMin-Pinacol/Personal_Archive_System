# Changelog

本文件记录 Personal Archive System Skill 的版本变更。版本号约定参照 `Learning_System`：开发迭代不逐次改版本号，未发布改动累积在 `## Unreleased`；每次上传/发布（推送）时统一修改 `SKILL.md`「版本」段、`README.md` 顶部版本号与本文件的正式条目，每次推送递增一次版本号。

## 0.7.0 — 2026-12-28

- **Public Archive 工作区目录紧致重编号**：将 Public 工作区一级目录由 `00_Inbox` / `01_Records` / `04_Assets` / `05_Exports` / `06_System` 调整为连续编号 `00_Inbox` / `01_Records` / `02_Assets` / `03_Exports` / `04_System`（`04_Assets → 02_Assets`、`05_Exports → 03_Exports`、`06_System → 04_System`）；`00_Inbox`、`01_Records` 不变，消除从未分配使用的 02/03 空号。
- **现行规则 / 模板 / 测试路径同步**：更新 `README.md`、`SKILL.md`、`INSTALL.md`、`core/ARCHITECTURE.md`、`core/BOUNDARIES.md`、`core/PERMISSIONS.md`、`modules/public-archive-manager/{MODULE.md,WORKFLOWS.md}`、`shared/{PRIVACY.md,VALIDATION_RULES.md,PUBLIC_DATA_MODEL.md,PUBLIC_GOVERNANCE.md}`、`templates/PUBLIC_*` 与活动测试规范（`tests/PUBLIC_ARCHIVE_TESTS.md`、`BOUNDARY_TESTS.md`、`PRIVACY_TESTS.md`、`WORKFLOW_TESTS.md`、`PUBLIC_FIX_TESTS.md`）中的 Public 路径引用；`.gitignore` 增加 `/02_Assets/`、`/03_Exports/`、`/04_System/` 安全忽略，保留旧 `/05_Exports/`、`/06_System/`（Personal/legacy）。
- **边界保持**：Personal 工作区目录（含 `05_Exports/` legacy 与 `06_System/`）及 Skill 中 Personal 规则/模板引用保持不变；Public `PUBLIC_SCHEMA.yaml` / `PUBLIC_TYPES.yaml` / `CONFIG.yaml` 仅更新路径指针/注释及 `updated_at`（迁移时间），其余字段值、Schema/Types/Config 语义与真实业务数据不变；历史日志、历史测试报告（`tests/PUBLIC_TEST_REPORT.md`、`tests/PUBLIC_FIX_TEST_REPORT.md`、`tests/TEST_REPORT.md`）与项目历史报告不追溯改写。
- **项目 Public 工作区同步**：用户确认后在项目 `Public_Archive/` 执行目录重命名，更新当前 README 与 `04_System` 下配置/Schema/Types 的路径指针/注释及 `updated_at`（迁移时间）并追加 Public CHANGELOG 迁移条目；`pub-001` 业务内容/状态、`SOURCE_MAP.yaml`、`PUBLIC_INDEX.md`、`PUBLISH_LOG.md` 保持未变；未执行 Approval / Export / Publish，未修改 Personal 文件。
- **版本**：0.6.0 → 0.7.0（Public Archive 工作区路径契约迁移；规则、模板与测试同步）。

## 0.6.0 — 2026-12-28

- **Public Archive 治理政策最小增量整合（D3.2）**：将 D3.1 公开档案治理政策（分类、准入、生命周期、维护与审核边界）整合为 Skill 正式规则；属于功能/规则增量（Minor：0.5.0 → 0.6.0），不涉及架构重构、Schema/类型注册表/模板变更或真实业务数据修改。
- **新增治理入口**：`shared/PUBLIC_GOVERNANCE.md`（统一规则来源）：
  - 展示分类：Type / Category / Tags / Export Target 分离；推荐主分类 `academic` / `awards` / `activities` / `projects`（开放标签，不新增 Type/Schema 枚举/目录；多维展示用 tags、不复制记录、不绑定单份简历/申请）；既有记录 category 不自动修改。
  - 准入：保留原有硬性来源门；新增六维内容评估（Authenticity / Completeness / Relevance / Privacy / Consistency / Evidence）与统一结果 `Eligible` / `Conditional` / `Ineligible` / `Already Covered`；明确 **Eligible ≠ Approved**，Agent 仅可检查/评估/建议，不得自行批准、修改 Personal `visibility` 或执行 Publish。
  - 生命周期映射：Candidate=候选清单层、Pending Review=`draft`/`review`、Approved、Rejected→现有 `archived`、Published→`publications[]` 发布事实（非审核状态）、Withdrawn/Archived 沿用；不新增状态/字段；保留来源变化 `pending_review`、approved 修改重审 + `content_stale`、撤回历史保留；定期复核建议 6–12 个月，不自动创建定时任务。
  - 审核与 Export 边界：统一审核清单与人工批准边界；批量导出摘要区分本次导出/已导出/不符合条件/需用户进一步确认四类记录（原 D3.1 OBS-02 文档清晰度）。
- **工作流同步**：
  - `modules/public-archive-manager/WORKFLOWS.md`：顶部约束与 §0 新增治理政策引用；§2 Select 加入六维 Eligibility 与四类结果；§3 Transform 明确分类分离规则；§4 Review 将唯一操作清单扩展为覆盖九方面的 12 项清单并分离 Agent 审核建议/用户决定，明确 Rejected→archived、Published→publications[] 映射；§5 Export 增加批量四分类摘要要求；§6 Maintain 补充生命周期映射与 6–12 个月定期复核建议（仅报告、不自动任务）；§8 Withdraw 补充历史保留/映射引用。
  - `shared/PUBLIC_DATA_MODEL.md`：新增 §3 治理概念映射说明与 §6.1 展示分类治理说明（不修改 Schema/核心字段/枚举）。
  - `shared/PRIVACY.md`：§3/§5 引用治理 Eligibility 与统一审核清单（不降低隐私/来源门）。
  - `modules/public-archive-manager/MODULE.md`：新增治理政策入口、依赖/读取规则与边界摘要引用。
  - `core/ARCHITECTURE.md`：目录树与 §8 增补 `shared/PUBLIC_GOVERNANCE.md` 入口说明。
- **入口与文档同步**：
  - `SKILL.md`：任务路由新增公开档案治理政策行；Public Archive Manager 段与资源索引增补治理规则摘要/入口；版本 0.6.0。
  - `README.md`：版本 0.6.0；Public 工作流表与治理政策概览更新；目录导航/已知限制同步。
  - `INSTALL.md`：新增 v0.5 → v0.6 升级说明（无需数据迁移）。
  - 部署项目文档同步：Public Archive 工作区 README 的状态描述、旧术语与人工审核原则已同步（项目级细节与实例数据不写入本 Skill 仓库）。
- **未变更边界**：未修改 Personal 任何原始记录/Schema/CONFIG；未修改 Public `PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`、`CONFIG.yaml`、模板、现有记录/状态/`SOURCE_MAP`/`INDEX`/`CHANGELOG`/`PUBLISH_LOG`；未执行 Approval/Export/Publish、未创建定时任务、未进行 Git commit/push/Release；D3.1 治理文档与历史报告保留不动。仍保留的后续项：OBS-03（项目根遗留报告）、OBS-04（Personal 并发 Inbox/数据质量观察）、OBS-06（未来可选 Schema 增强）。
- 说明：本次为本地版本声明更新（未提交/未推送）；按既有约定实际推送发布时沿用同一版本号提交。
- **D3.3-R 治理整改（未发布，保持 0.6.0）**：
  - 修复 `WORKFLOWS.md` §4 Markdown 多余代码围栏并新增轻量文档检查脚本 `tests/check_markdown_fences.py`（支持反引号/波浪号围栏与合法嵌套示例；仅开发期可选工具，非运行时依赖）。
  - 通用 Skill 文档脱敏：`PUBLIC_GOVERNANCE.md` / `PUBLIC_DATA_MODEL.md` 使用通用合成示例，不再引用部署实例 Personal ID 映射；`CHANGELOG` 移除部署实例状态细节。
  - Conditional 持久化：`templates/PUBLIC_SELECTION_TEMPLATE.md` 增加可选 `needs_confirmation[]`（字段/状态仅候选清单内部管理语义，不改 Public Schema/Types），`WORKFLOWS.md` §2.1 定义补充信息后重新评估、转 Candidate/继续 Conditional/转 Ineligible 的闭环，禁止 Conditional 直接转 Draft。
  - 展示分类提案：`PUBLIC_GOVERNANCE.md` §2.1 与 `WORKFLOWS.md` §3 明确展示分类不适配时说明/建议/暂用 `other` 标注/等待用户确认的流程，与 §9 Type Proposal 区分，不改 Schema/Types/Config。
  - 路由与检查：`SKILL.md` 任务路由上方新增 Public 任务统一读取治理规则说明；`tests/PUBLIC_ARCHIVE_TESTS.md` 增加文档完整性检查说明；保留 0.6.0 版本声明，未执行发布/提交。

## 0.5.0 — 2026-12-28

- **Public Archive Manager（`modules/public-archive-manager/`，原 Portfolio Generator）**：升级为独立 Public 工作区（L4/L5）的完整管理模块，工作流扩展为 Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw + §9 分类不匹配处理与类型注册表扩展；配置键统一为 `modules.public_archive_manager.enabled`（个人配置默认禁用；Initialize 与只读 Validate 不要求启用，内容流程要求启用；旧键 `modules.portfolio_generator.enabled` 不再使用）。
- **配置键更名**：所有生效规则、模板、测试、Public 工作区 README 与 Personal `06_System/CONFIG.yaml` 统一更名为 `modules.public_archive_manager.enabled`（旧键 `modules.portfolio_generator.enabled` 不再使用）；`templates/CONFIG_TEMPLATE.yaml` 与 Personal `CONFIG.yaml` 同步移除旧版废弃 `outputs` 字段（导出场景由 Public `CONFIG.yaml` 的 `exports.targets` 管理）；历史 CHANGELOG 条目与历史阶段报告保留原记录不追溯改写。
- **Stage C 收尾验收规则澄清（2026-12-28）**：
  - **R-01 重新导出**：`WORKFLOWS.md` §5 明确每次重新导出默认生成独立新版本文件、不覆盖旧导出；使用新 `export_id`，并在 `export_params.supersedes_export` 指向被替代旧 `export_id`；旧导出继续保留；仅导出成功后清除对应 `exported` 条目 `content_stale`；重新导出不等于外部发布/部署；同步 `templates/PUBLIC_EXPORT_TEMPLATE.md` 注释示例。
  - **R-02 字段缺失与 Review 阻断**：`WORKFLOWS.md` §4 明确 PV-06 为 WARNING 级但 Review 批准前置必须阻断必填缺失/未声明字段；补齐后须重新通过 PV-06 及全部前置检查方可批准，不得手动修改 `review_status`/`approved_at` 绕过。
  - **R-03 确认来源与模拟标记**：`WORKFLOWS.md` §0 新增规则 16，区分真实用户确认、测试模拟输入与 Agent 推演；`synthetic_simulated` 仅为测试标记、非生产授权枚举，不得写入真实档案；生产授权枚举不变。
- **Post-Review 最小修复（对应 `PUBLIC_POST_IMPLEMENTATION_REVIEW.md` R-01 ~ R-10，2026-12-28）**：
  - **R-01**：`publications[]` 条目增加可选 `content_stale` 布尔字段；修改已批准内容回 `review`/`draft` 时保留发布历史并将 active（`exported`/`published`）条目标 `content_stale: true`；重新批准不自动清除，需重新导出或由用户更新外部平台后确认（WORKFLOWS §5/§6.4）；重写 PV-17/撤回与发布状态规则；`PUBLIC_SCHEMA` schema_version `0.1 → 0.2`（模板与 Public 工作区同步）。
  - **R-02**：Transform 按 `PUBLIC_TYPES.yaml` 类型的 `template` 字段解析模板（内置 `templates/PUBLIC_*_TEMPLATE.md` 或工作区 `06_System/Templates/<type_id>_TEMPLATE.md`），移除 profile 硬编码；显式非法/不存在模板 → PV-19 ERROR 并停止（不静默回退）；`template` 缺失 → WARNING 回退默认模板 `templates/PUBLIC_RECORD_TEMPLATE.md`；注册表 `applicable_content`/`template` 元数据纳入 PV-19。
  - **R-04**：新增字段演化规则（`shared/PUBLIC_DATA_MODEL.md` §6.6、WORKFLOWS §6.5.1）：新增 optional 允许且不影响已有记录；新增 required/删除/重命名/类型或语义变更需用户批准 + 兼容/迁移评估，不得自动修改已有记录；未声明字段不允许；PV-06 扩展检查必填/未声明/类型。
  - **R-06**：拆分 `shared/PRIVACY.md` §3 中 Reflection 与隐私等级调整的合规路径；明确 Reflection 不直接进入 Public、调整隐私/敏感等级不构成授权，仅可作事实线索/写作素材，须先在 Personal 独立核实并形成非 reflection 正式记录；同步 IG §7、WORKFLOWS §0/§2/§3、MODULE/SKILL/README/模板。
  - **R-03**：类型提案状态规范为 `pending`/`deferred`/`approved`/`rejected` 及转换条件（旧 `proposed` 兼容视为 pending），同步模板、PUBLIC_DATA_MODEL §6.4、WORKFLOWS §9.2 与校验补充检查。
  - **R-05**：完善 `templates/PUBLIC_CONFIG_TEMPLATE.yaml` 注释/默认值/模块启用说明（启用键位于 Personal `modules.public_archive_manager.enabled`），同步 Public 工作区 `CONFIG.yaml`（仅注释/时间戳）；记录 Public 工作区 CHANGELOG。
  - **R-07/R-09**（最小文档补充）：明确 Withdraw 仅针对 approved、`candidate` 状态定位、PV-09 限制 `exported` 仅搭配 `resume/statement/website/portfolio`、`PUBLISH_LOG` 最小事件字段、归档事件口径；新增 WORKFLOWS §10 Public Retrieve（只读）与 `00_Inbox/Drafts/` 用途。
  - **R-10**：新增 `tests/PUBLIC_FIX_TESTS.md`（可复验夹具构造/步骤/预期/分类）与 `tests/PUBLIC_FIX_TEST_REPORT.md`（实测结果），更新 `tests/PUBLIC_ARCHIVE_TESTS.md`/`tests/PUBLIC_TEST_REPORT.md` 说明；报告严格区分静态规范检查、静态夹具断言、模拟行为检查与实际工作流执行。
  - **未变更/未扩展**：R-08 审计结构化历史（不新增 `review_history` 字段；继续以 CHANGELOG/PUBLISH_LOG 为审计日志，见后续建议）；不引入数据库/复杂迁移引擎/自动发布；Personal Archive 文件未修改。
- **Public 独立数据模型（`shared/PUBLIC_DATA_MODEL.md`）**：
  - 独立 Public Schema（`PUBLIC_SCHEMA.yaml`，`schema_version: "0.2"`），不扩展 Personal Schema；记录 ID 统一 `pub-NNN`，平铺存放 `<Public 根>/01_Records/`（目录不承担分类职责）。
  - 审核状态 `review_status`: `candidate` / `draft` / `review` / `approved` / `withdrawn` / `archived`（移除 `published`，因其属发布状态）；外部发布状态 `publications[]`（`exported` / `published` / `withdrawn`）与审核状态相互独立；`approved` ≠ `published`，`approved` 必须经用户明确批准（Agent 不得自行批准）。
  - 来源映射 `SOURCE_MAP.yaml`（Public ID → Personal IDs、关系、`last_checked`、`pending_review`、`change_note`）；支持多来源、多 Public 共享来源、无来源内容（须 `verification_note`）。
  - 开放式内容分类：类型注册表 `PUBLIC_TYPES.yaml`（初始 7 个 `active` 类型：`profile`、`experience`、`achievement`、`publication`、`project`、`research`、`other`）；提案文件状态 `pending`/`deferred`/`approved`/`rejected`（旧 `proposed` 兼容视为 pending），注册表条目状态 `approved`（已批准未启用）/ `active`（正式启用）/ `deprecated`（停止新增）；未经用户明确批准不得修改注册表/Schema/模板；`category` 为开放标签（不固定枚举）。
  - 占位符规范 `[待确认：…]`（approved 前必须消除）；Public 校验项 PV-01 ~ PV-21（`shared/VALIDATION_RULES.md` §2.3 + §4.1 报告格式）。
- **Public 专用模板**：`templates/PUBLIC_CONFIG_TEMPLATE.yaml`、`PUBLIC_SCHEMA_TEMPLATE.yaml`、`PUBLIC_TYPES_TEMPLATE.yaml`、`PUBLIC_RECORD_TEMPLATE.md`、`PUBLIC_PROFILE_TEMPLATE.md`、`PUBLIC_SELECTION_TEMPLATE.md`、`PUBLIC_EXPORT_TEMPLATE.md`、`PUBLIC_TYPE_PROPOSAL_TEMPLATE.md`。
- **规则文档同步**：`SKILL.md`（对象层次、路由、红线、Public 模块段、资源索引；描述与触发词更新）、`core/ARCHITECTURE.md`（L1–L6 与 §8 Public Archive 工作区结构/数据流/导出规范）、`core/BOUNDARIES.md`（P-9 ~ P-12 与 §4.2 Public 专项边界）、`core/PERMISSIONS.md`（Public 操作权限、§4.2 Public 写路径白名单、§5 不可覆盖边界新增项）、`core/PRINCIPLES.md`（模块独立措辞）、`shared/PRIVACY.md`（§3 Public 输入过滤、§4 发布规则与 L5/L6、§5 检查清单）、`shared/INFORMATION_GOVERNANCE.md`（§7 Public 治理衔接）、`shared/DATA_MODEL.md`（适用范围指引）、`README.md`、`INSTALL.md`。
- **既有措辞同步（不重写 Personal 模块）**：`modules/personal-archive-manager/MODULE.md`、`WORKFLOWS.md`（可选模块名称）；`tests/BOUNDARY_TESTS.md`（BT-02 P-8~P-11、BT-04、BT-04b）、`tests/PRIVACY_TESTS.md`（PT-04 ~ PT-07）、`tests/WORKFLOW_TESTS.md`（WT-11、WT-12）预期对齐新 Public 流程/边界。
- **测试**：新增 `tests/PUBLIC_ARCHIVE_TESTS.md`（PV 静态夹具 + PUB-T01 ~ PUB-T16 行为场景 + 覆盖矩阵 + 人工测试规范标记）与 `tests/PUBLIC_TEST_REPORT.md`（Stage 4 实际静态/结构检查记录）；`tests/TEST_REPORT.md` 仍为 v0.2 基线历史报告。Public Archive 模块另已在独立项目沙盒完成端到端验证（Stage A–D 沙盒验证与 Stage C 收尾验收；不包含正式 Approval/Export/Publish；验证报告由部署项目维护，不属于本仓库）。
- **兼容与边界**：
  - Personal `05_Exports/` 保留为旧版导出草稿（legacy 兼容，不再由新 Public 流程写入）；新导出位于 `<Public 根>/05_Exports/`（`Resumes/`、`Statements/`、`Website/`、`Portfolios/`）。
  - 第一版 Export 只定义输出规范与基本模板（Markdown 文件），不构建/部署网站、不推送 GitHub、不自动创建公开仓库、不上传外部服务；外部发布由用户本人执行。
  - 版本号按约定递增 0.4.3 → 0.5.0（Public Archive 模块正式发布）。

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
