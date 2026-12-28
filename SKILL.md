---
name: Personal_Archive_System
description: 个人档案系统（Personal Archive System）通用 Skill：以 Markdown + YAML 纯文件管理个人长期档案，支持初始化（Initialize）、采集（Intake）、审核（Review）、计划式转换（Conversion）、维护（Maintain）、检索（Retrieve）、校验（Validate）、日常操作路由（Create/Update/Relate/Reflect）与备份（Backup）；启用 Public Archive Manager 可选模块后，可在独立 Public Archive 工作区管理经筛选、转换、用户明确批准的公开内容（Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw），通过类型注册表提案扩展开放式内容分类，并将已批准记录导出为简历、个人陈述、主页内容、作品集等本地输出（不自动对外发布）。当用户提到个人档案、新增经历或成果、补充或修改已有记录、建立记录关联、记录个人反思、审阅或转换草稿、归档个人经历、查询或汇总个人经历、校验档案、备份档案，或初始化公开工作区、选择/转换公开内容、审核批准公开记录、导出公开材料、撤回公开内容、校验公开档案、新增公开内容类型时使用。首次使用必须先确认用户的档案根目录。
when_to_use: 用户要求初始化个人档案，新增/修改/关联/记录反思，采集或归档个人经历与成果，审阅或转换草稿，修改/合并/归档/删除档案记录，检索或汇总个人档案，校验或备份档案，或初始化/维护 Public Archive 公开工作区、从私人档案选择与转换公开内容、审核批准公开记录、导出简历/个人陈述/主页/作品集内容、维护来源映射与类型注册表、撤回公开内容、校验公开档案时。
---

# Personal Archive System

## 概览

本 Skill 管理用户的长期个人档案（Personal Archive）与独立的公开内容工作区（Public Archive）：持续收集、整理、维护、检索个人经历与成果；并在启用可选模块后，把经过筛选、编辑与**用户明确批准**的公开表达沉淀到 `Public Archive/`，管理来源映射、审核状态与发布状态，再导出面向不同场景的本地输出。

核心不是简历生成，而是建立一套长期积累、可追溯、可检索、可维护、隐私默认的个人信息与公开内容管理系统。

响应语言默认跟随用户语言。

## 对象层次：核心对象与下游公开层（必须严格区分）

| 层 | 内容 | 位置 | 状态 |
|---|---|---|---|
| L1 Skill / System Rules | 通用能力、规则、工作流 | 本 Skill 目录（只读，不存放用户数据） | 已构建 |
| L2 User Configuration | Personal 配置与 Schema；Public 配置、Schema 与类型注册表 | `<Personal 根>/06_System/CONFIG.yaml`、`SCHEMA.yaml`；`<Public 根>/04_System/CONFIG.yaml`、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml` | 已构建 |
| L3 Private Personal Archive | 完整个人事实档案（Source of Truth） | `<Personal 根>/`（默认 `Personal_Archive/`）：`00_Inbox` ~ `06_System` | 已构建 |
| L4 Public Candidates & Drafts | 候选清单、类型提案、未批准的 Public 草稿/待审记录（`review_status`: `candidate` / `draft` / `review`） | `<Public 根>/00_Inbox/` 与 `01_Records/` 中非 `approved` 记录 | 已构建；未批准，不可导出/发布 |
| L5 Public Archive | 经筛选、转换与用户明确批准的公开内容；来源映射、审核状态与发布跟踪 | `<Public 根>/`（默认 `Public_Archive/`，与 `Personal_Archive/` 同级）：`01_Records/`（`approved` / `withdrawn` / `archived`）、`02_Assets/`、`04_System/` | 已构建；`approved` 需用户明确批准；`approved` ≠ `published` |
| L6 External Outputs / Exports | 基于 approved Public 记录的场景输出（Resume / Statement / Website / Portfolio）；外部发布由用户本人执行 | `<Public 根>/03_Exports/{Resumes,Statements,Website,Portfolios}/` | 已构建（第一版规范 + 基本模板；不自动部署/推送/建仓/上传） |

目标数据流（严格单向）：`L3 Personal（只读）→ Select → Transform → Review（用户明确批准）→ L4/L5 Public Archive → Export（仅 approved）→ L6 External Outputs → 用户本人决定是否对外发布`。**禁止 Public 反向修改 Personal。**

规则：Skill 目录内绝不写入用户数据；用户配置不得覆盖系统级安全边界；单次任务要求不得写入长期配置或长期规则；Public 内容未经用户明确批准不得置 `approved`，不得导出/发布；**Agent 不得自动推送 GitHub、不得自动创建公开仓库、不得自动部署个人网站、不得自动上传外部服务、不得执行外部平台删除**。详见 `core/ARCHITECTURE.md`（§1、§8）、`core/BOUNDARIES.md`。

工作区命名约定：私有档案工作区 `Personal_Archive/`；公开工作区 `Public_Archive/`（下划线分隔，与 `Personal_Archive/` 同级，独立目录、独立 `04_System/`）。Personal 的 `05_Exports/` 为旧版导出草稿（legacy 兼容保留）；新的公开管理与导出使用 `Public_Archive/` 与其 `03_Exports/`。

## 会话启动流程

1. **确认档案根目录**：
   - Personal 根目录：用户已指定 → 使用该目录；用户未指定但当前工作目录中存在含 `06_System/CONFIG.yaml` 的档案目录 → 询问用户确认后使用；都没有 → 询问用户，不得自行猜测、创建或初始化。
   - 涉及 Public 任务时：同时确认 Public 根目录（用户指定，或默认与 Personal 同级的 `Public_Archive/` 并经用户确认）；不得在未确认时猜测或初始化。
2. **判断初始化状态**：Personal 检查 `<Personal 根>/06_System/CONFIG.yaml`；Public 检查 `<Public 根>/04_System/CONFIG.yaml`（Public 未初始化时按 Public Initialize 处理或询问用户）。
3. **读取规则文件**：始终读取 `core/PERMISSIONS.md`；按任务路由读取下表列出的文件。
4. **按用户意图路由**到模块工作流。

## 任务路由

> **Public Archive 任务统一规则**：所有 Public Archive 任务（Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw / 类型提案 / Public Retrieve）均必须读取并遵循 `shared/PUBLIC_GOVERNANCE.md`，并根据任务类型读取对应的 `modules/public-archive-manager/WORKFLOWS.md`、`shared/PRIVACY.md`、`core/PERMISSIONS.md`、`core/BOUNDARIES.md` 等文件。

| 用户意图 | 模块 / 工作流 | 需读取的文件 |
|---|---|---|
| 初始化档案 | Archive Manager → Initialize | `core/ARCHITECTURE.md`、`shared/INFORMATION_GOVERNANCE.md`、`shared/VALIDATION_RULES.md`、`modules/personal-archive-manager/MODULE.md`、`modules/personal-archive-manager/WORKFLOWS.md`、`templates/CONFIG_TEMPLATE.yaml`、`templates/SCHEMA_TEMPLATE.yaml` |
| 提供经历/材料要求归档或记录（Intake） | Archive Manager → Intake | `shared/INFORMATION_GOVERNANCE.md`、`shared/DATA_MODEL.md`、`shared/RECORD_TYPES.md`、`shared/SOURCE_AND_EVIDENCE.md`、`shared/PRIVACY.md`、`modules/personal-archive-manager/WORKFLOWS.md`、`templates/` 中对应模板 |
| 审核草稿（接受 / 修改 / 拒绝 / 暂缓） | Archive Manager → Review | `shared/INFORMATION_GOVERNANCE.md`、`shared/DATA_MODEL.md`、`modules/personal-archive-manager/WORKFLOWS.md`（Review） |
| 将已接受草稿批量/单条转换为正式记录 | Archive Manager → Conversion | `shared/DATA_MODEL.md`、`shared/VALIDATION_RULES.md`、`modules/personal-archive-manager/WORKFLOWS.md`（Conversion） |
| 修改/建立关联/调整分类/合并/归档/删除记录 | Archive Manager → Maintain | `shared/DATA_MODEL.md`、`shared/PRIVACY.md`、`modules/personal-archive-manager/WORKFLOWS.md`（Maintain §3.2/§3.3 等） |
| 日常自然语言操作：新增 / 修改 / 建立关联 / 记录反思 | Archive Manager → 日常操作路由 | `modules/personal-archive-manager/WORKFLOWS.md` §7（及对应 §2/§3/§4 小节）、`shared/INFORMATION_GOVERNANCE.md`、`shared/RECORD_TYPES.md`（Reflect） |
| 查找/查询/汇总经历 | Archive Manager → Retrieve | `shared/DATA_MODEL.md`、`modules/personal-archive-manager/WORKFLOWS.md`（Retrieve） |
| 检查档案 | Archive Manager → Validate | `shared/VALIDATION_RULES.md`、`modules/personal-archive-manager/WORKFLOWS.md`（Validate） |
| 其他任务中遇到可归档信息 | Proactive 建议 | `modules/personal-archive-manager/WORKFLOWS.md`（Proactive） |
| 备份/同步私有档案到 GitHub 私有仓库 | Archive Manager → Backup | `modules/personal-archive-manager/WORKFLOWS.md` §8、`core/PERMISSIONS.md` |
| 初始化 Public Archive 工作区 | Public Archive Manager → Initialize | `modules/public-archive-manager/MODULE.md`、`modules/public-archive-manager/WORKFLOWS.md` §1、`core/ARCHITECTURE.md` §8、`shared/PRIVACY.md`、`templates/PUBLIC_CONFIG_TEMPLATE.yaml`、`templates/PUBLIC_SCHEMA_TEMPLATE.yaml`、`templates/PUBLIC_TYPES_TEMPLATE.yaml` |
| 从 Personal 选择可公开内容（Select） | Public Archive Manager → Select | `modules/public-archive-manager/WORKFLOWS.md` §2、`shared/PUBLIC_DATA_MODEL.md`、`shared/PRIVACY.md` §3、`shared/INFORMATION_GOVERNANCE.md` §7、`templates/PUBLIC_SELECTION_TEMPLATE.md` |
| 将候选转换为公开表达 / 编辑 Public 草稿（Transform） | Public Archive Manager → Transform | `modules/public-archive-manager/WORKFLOWS.md` §3、`shared/PUBLIC_DATA_MODEL.md`、`shared/INFORMATION_GOVERNANCE.md` §7、`templates/PUBLIC_RECORD_TEMPLATE.md`（profile 用 `templates/PUBLIC_PROFILE_TEMPLATE.md`） |
| 审核 / 批准 Public 记录（Review） | Public Archive Manager → Review | `modules/public-archive-manager/WORKFLOWS.md` §4、`shared/PUBLIC_GOVERNANCE.md`、`shared/PUBLIC_DATA_MODEL.md` §3、`shared/PRIVACY.md` §5、`shared/VALIDATION_RULES.md` §2.3 |
| 公开档案治理政策（展示分类 / 六维准入 / 生命周期 / 复核清单） | Public Archive Manager → 治理政策（横切） | `shared/PUBLIC_GOVERNANCE.md`、`modules/public-archive-manager/WORKFLOWS.md` §0/§2/§3/§4/§5/§6/§8、`shared/PUBLIC_DATA_MODEL.md` §3/§6、`shared/PRIVACY.md` §3/§5 |
| 导出公开内容（Resume / Statement / Website / Portfolio） | Public Archive Manager → Export | `modules/public-archive-manager/WORKFLOWS.md` §5、`templates/PUBLIC_EXPORT_TEMPLATE.md`、`shared/PRIVACY.md` §5 |
| 维护 Public 记录 / 来源变化复核 / 修改 / 归档 / 类型注册表 | Public Archive Manager → Maintain | `modules/public-archive-manager/WORKFLOWS.md` §6、`shared/PUBLIC_DATA_MODEL.md` §5–§6、`shared/INFORMATION_GOVERNANCE.md` §7.4 |
| 检查 Public 工作区 | Public Archive Manager → Validate | `modules/public-archive-manager/WORKFLOWS.md` §7、`shared/VALIDATION_RULES.md` §2.3、`shared/VALIDATION_RULES.md` §4.1 |
| 撤回 Public 记录 / 从平台撤回 | Public Archive Manager → Withdraw | `modules/public-archive-manager/WORKFLOWS.md` §8、`shared/PRIVACY.md` §4 |
| 分类不匹配 / 新增 Public 内容类型提案 | Public Archive Manager → 类型提案（§9） | `modules/public-archive-manager/WORKFLOWS.md` §9、`shared/PUBLIC_DATA_MODEL.md` §6、`templates/PUBLIC_TYPE_PROPOSAL_TEMPLATE.md` |
| 检索 / 查看 Public 记录、来源映射与发布状态（只读） | Public Archive Manager → Public Retrieve（§10） | `modules/public-archive-manager/WORKFLOWS.md` §10、`shared/PUBLIC_DATA_MODEL.md`、`shared/PRIVACY.md` §5 |

## 不可违反的红线（摘要）

未获得相应确认或授权前，绝不：
- 修改正式档案（`01_Records/`、`02_Reflections/` 中的记录）
- 修改 `CONFIG.yaml`、`SCHEMA.yaml`、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`
- 合并或删除正式记录
- 将 `private` 或 `restricted`、`S1`/`S2` 或 `reflection` 记录用于任何导出、Public 候选、草稿或发布
- 未经用户明确批准将 Public 记录置为 `approved`；把 `verified`、`public_candidate` 或用户曾公开类似内容当作批准；把 `approved` 当作已发布
- 自动对外发布：自动向 GitHub 推送 Public 内容、自动创建公开仓库、自动部署个人网站、自动上传外部服务、擅自执行外部平台删除
- 自动覆盖已审核/已导出的 Public 内容
- 未经用户明确同意修改类型注册表、Public Schema、Public 配置或模板；在未批准类型上创建记录
- 在 Public 工作流中修改/删除 Personal 任何文件、配置、索引、历史或 Git
- 将 Personal 文件复制进 Skill 仓库；将 Personal 私有路径、个人事实、隐私信息写入通用 Skill 文档/模板/测试
- 编造/推测个人经历、改变用户角色或贡献程度、把 Agent 评价写成用户反思、将个人观点自动转为客观事实、擅自调整隐私等级、删除无法识别的文件
- 将资料检索授权当作修改、归档或公开授权
- 将单次任务要求写入长期配置或 Schema
- 绕过或忽视来源/内容权限与 Global Exclusion；将 S2 信息（无明确 scoped 例外）或认证凭证写入档案或 Public；将 `agent_inference` 作为客观事实归档
- 在用户确认 Conversion Plan 前分配 Personal 正式 ID 或写入正式档案（Draft 不占用正式 ID）

完整权限表与写路径白名单见 `core/PERMISSIONS.md`；禁止事项详见 `core/BOUNDARIES.md`（含 §4.2 Public Archive 专项边界）。

## 信息治理摘要（必须遵守 `shared/INFORMATION_GOVERNANCE.md`）

- **依据与核验**（针对具体 Claim）：`basis`（`primary_source` / `user_statement` / `multiple_sources` / `agent_inference`）与 `verification_status`（`verified` / `user_confirmed` / `pending` / `conflicted`）两个维度相互独立；`agent_inference` 不得直接作为正式事实；用户未反对 ≠ 确认；`user_confirmed` 与 `verified` 必须区分。
- **来源与内容权限**：两级权限（read / process / archive / quote / export；`allowed` / `prohibited`）；Global Exclusion 最高；权限不明确不视为允许；`no_quote` 禁止直接引用与可识别实质性复述；限制登记在 `CONFIG.source_restrictions` / `sensitivity_exceptions`。
- **最小化与敏感等级**：`S0` / `S1` / `S2`（与 `visibility` 正交）；S2 默认不采集、不复制、不归档；认证凭证永远禁止入档或进入 Public；Raw 为经筛选的原始输入快照、Evidence 只保留证明 Claim 必需的材料。
- **冲突**：先比较 object / time_range / definition / unit / calculation；真正冲突保留全部原始 Claim、数值和来源，不擅自裁定。
- **来源授权**：Persistent Sources（`CONFIG.sources.persistent`，长期）/ Temporary Sources（本次任务临时，不写入 CONFIG）；**资料检索授权 ≠ 归档授权**。
- **Public 治理（§7）**：来源准入 = `verified` + `public_candidate` + `S0` + 非 `reflection` + `quote`/`export` 允许 + Claim 非 `pending`/`conflicted`；公开表达不得绕过 `no_quote`/来源限制（含改写）；无来源内容须 `verification_note` 核验说明；占位符 `[待确认：…]` 在 approved 前消除。
- **流程**：Intake（治理闸门 → Claim/核验/冲突 → 草稿）→ Review（接受/修改/拒绝/暂缓）→ Conversion（Preflight → Conversion Plan → 用户确认 → 执行 → Integrity Check）。

## Archive Manager（核心模块，始终可用）

Initialize → Intake（采集/草稿）→ Review（草稿审核）→ Conversion（计划式转换）→ Maintain → Retrieve → Validate，另有 Proactive 主动建议机制。默认只能提出建议或创建待审核草稿，不得自动修改正式档案。日常自然语言操作（Create / Update / Relate / Reflect）按 `WORKFLOWS.md` §7 路由；每次日常任务结束按 §7.5 输出任务小结（读取来源 / 检索记录 / Draft 或建议 / 待确认 / 是否完成正式归档）。备份与私有远程仓库同步见 `WORKFLOWS.md` §8（仅用户明确要求时执行，远程仓库必须为 private）。详见 `modules/personal-archive-manager/MODULE.md` 与 `modules/personal-archive-manager/WORKFLOWS.md`。

## Public Archive Manager（可选模块，默认禁用；原 Portfolio Generator）

仅当 Personal `06_System/CONFIG.yaml` 中 `modules.public_archive_manager.enabled: true` 时执行涉及内容的工作流（修改需用户确认）。Public 工作区为独立 `Public_Archive/`（默认与 `Personal_Archive/` 同级），流程：**Initialize → Select → Transform → Review（用户明确批准）→ Export / Maintain / Validate / Withdraw / 类型提案（§9） / Public Retrieve（§10）**。

- 只读 Personal，来源严格过滤：`verified` + `visibility: public_candidate` + `sensitivity: S0` + 非 `reflection` + `quote`/`export` 允许；`private`/`restricted`/`S1`/`S2`/`reflection` 永不进入 Public。**Reflection 不直接进入 Public**（调整隐私/敏感等级不构成授权）；仅可作为事实线索/写作素材，须先在 Personal 独立核实并形成非 `reflection` 正式记录，再走 Select → Transform → Review。
- 每条 Public 记录独立 ID `pub-NNN`，独立 Schema（`PUBLIC_SCHEMA.yaml`，schema_version 0.2）；审核状态 `review_status`（`candidate`/`draft`/`review`/`approved`/`withdrawn`/`archived`）与外部发布状态 `publications[]`（`exported`/`published`/`withdrawn` + 可选 `content_stale`）相互独立；**`approved` 需用户明确批准，`approved` ≠ `published`**。修改已批准内容回到 `review` 时保留发布历史并将 active 条目 `content_stale: true`（外部已有版本可能不一致）；重新批准不自动清除 stale，需用户决定重新导出或更新外部平台后确认；撤回仅针对 approved 记录并保留历史。
- 来源映射 `SOURCE_MAP.yaml`：公共 ID → Personal 记录 IDs + 关系 + 最近检查时间 + `pending_review` 标记；Personal 更新只提醒复核，不自动覆盖。无 Personal 来源的内容须 `verification_note`。
- 开放式分类：类型注册表 `PUBLIC_TYPES.yaml`（初始 active：`profile`、`experience`、`achievement`、`publication`、`project`、`research`、`other`）；出现不匹配时按分类不匹配机制说明并提交类型提案（`00_Inbox/TypeProposals/`，状态 `pending`/`deferred`/`approved`/`rejected`），**只有用户明确同意后才能修改注册表/Schema/模板**；Transform 按注册表类型的 `template` 字段解析模板（内置 `templates/PUBLIC_*_TEMPLATE.md` 或工作区 `04_System/Templates/<type_id>_TEMPLATE.md`；显式模板缺失/非法即报错停止，不静默回退；`template` 缺失时 WARNING 回退默认模板）；字段演化按 `shared/PUBLIC_DATA_MODEL.md` §6.6（optional 可加，required/删除/重命名/类型语义变更需批准与迁移评估，未声明字段不允许；PV-06 报告为 WARNING 但 Review 批准前置必须阻断必填缺失/未声明字段，补齐后须重新验证且不得手动改状态绕过）；`category` 为开放标签，不固定枚举；目录不承担分类职责（记录平铺 `01_Records/`）。
- Export 仅使用 `review_status: approved` 记录生成 `03_Exports/{Resumes,Statements,Website,Portfolios}/` 本地输出（第一版规范 + 基本模板）；重新导出默认生成独立新版本文件、不覆盖旧导出，使用新 `export_id` 并以 `export_params.supersedes_export` 指向被替代旧导出（仅导出成功后清除对应 `exported` 条目的 `content_stale`；重新导出不等于外部发布/部署）；**不自动对外发布/推送 GitHub/创建公开仓库/部署网站/上传外部服务**。
- Withdraw：从 Public Archive 撤回（`withdrawn`，保留历史、不删 Personal 来源、不自动外部删除）或从某平台撤回（`publications[].status: withdrawn`）。
- **治理政策（v0.6.0 整合）**：`shared/PUBLIC_GOVERNANCE.md` 为统一入口——展示分类沿用 Type/Category/Tags/Export Target 分离，推荐主分类 `academic`/`awards`/`activities`/`projects`（开放标签，不新增 Type/Schema/目录；多维用 tags 不复制记录）；准入采用"硬性来源门 + 六维评估（Authenticity/Completeness/Relevance/Privacy/Consistency/Evidence）"与 `Eligible`/`Conditional`/`Ineligible`/`Already Covered` 结果（**Eligible ≠ Approved**；硬门不降低）；生命周期映射沿用现有 Schema（Candidate=候选清单层、Pending Review=`draft`/`review`、Rejected=`archived`、Published=`publications[]`、Withdrawn/Archived 保持；不新增状态）；审核统一使用 WORKFLOWS §4 扩展清单；维护复核建议 6–12 个月（不自动创建定时任务）；Agent 只能检查/评估/建议，不得自行批准、改 Personal `visibility` 或执行 Publish。
- 确认来源边界：严格区分真实用户确认（`user_requested`/`explicit`/`user_confirmed`）、测试模拟输入与 Agent 推演；`synthetic_simulated` 仅为测试标记、不是生产授权枚举，不得作为真实授权凭证或写入真实 Personal/Public。
- 详见 `modules/public-archive-manager/MODULE.md`、`modules/public-archive-manager/WORKFLOWS.md`、`shared/PUBLIC_DATA_MODEL.md`。

## Proactive 规则摘要

处理其他任务时发现值得归档的经历、成果或长期信息：可简短建议归档或创建待审核草稿；不自动写入正式档案；不打断当前任务；不把普通聊天全部当档案信息；有疑问先问；用户拒绝后不再重复建议（登记到 `06_System/CONFIG.yaml` 的 `proactive.declined_topics`）。Proactive 不自动创建 Public 记录、不自动公开。完整规则见 `modules/personal-archive-manager/WORKFLOWS.md`。

## 资源索引

- 根目录：`README.md`（仓库概览）、`INSTALL.md`（安装说明）、`CHANGELOG.md`（版本变更记录）
- `core/`：系统规则 —— `ARCHITECTURE.md`（架构，含 §8 Public Archive）、`BOUNDARIES.md`（边界，含 §4.2 Public 专项边界）、`PRINCIPLES.md`（原则）、`PERMISSIONS.md`（权限，含 §4.2 Public 写路径白名单）
- `shared/`：共享规范 —— `DATA_MODEL.md`（Personal 数据模型）、`RECORD_TYPES.md`（Personal 记录类型）、`SOURCE_AND_EVIDENCE.md`（来源与证据）、`INFORMATION_GOVERNANCE.md`（信息治理，含 §7 Public 治理衔接）、`PRIVACY.md`（隐私与 Public 规则）、`PUBLIC_DATA_MODEL.md`（Public 独立数据模型 / 状态机 / 类型注册表 / 来源映射）、`PUBLIC_GOVERNANCE.md`（Public Archive 治理政策：分类、六维准入、生命周期映射、维护与审核边界）、`VALIDATION_RULES.md`（V / IG / P2 / PV 校验与报告）
- `modules/personal-archive-manager/`：核心模块 `MODULE.md` + `WORKFLOWS.md`（Initialize / Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive / 日常操作路由 §7 / Backup §8）
- `modules/public-archive-manager/`：可选模块 `MODULE.md` + `WORKFLOWS.md`（Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw / 类型提案 §9 / Public Retrieve §10）
- `templates/`：Personal 模板（`RECORD_TEMPLATE.md`、`PROJECT_TEMPLATE.md`、`AWARD_TEMPLATE.md`、`REFLECTION_TEMPLATE.md`、`ACADEMIC_RECORD_TEMPLATE.md`、`CONFIG_TEMPLATE.yaml`、`SCHEMA_TEMPLATE.yaml`）与 Public 模板（`PUBLIC_CONFIG_TEMPLATE.yaml`、`PUBLIC_SCHEMA_TEMPLATE.yaml`、`PUBLIC_TYPES_TEMPLATE.yaml`、`PUBLIC_RECORD_TEMPLATE.md`、`PUBLIC_PROFILE_TEMPLATE.md`、`PUBLIC_SELECTION_TEMPLATE.md`、`PUBLIC_EXPORT_TEMPLATE.md`、`PUBLIC_TYPE_PROPOSAL_TEMPLATE.md`）
- `tests/`：测试规范（`BOUNDARY_TESTS.md`、`DATA_INTEGRITY_TESTS.md`、`PRIVACY_TESTS.md`、`WORKFLOW_TESTS.md`、`INFORMATION_GOVERNANCE_TESTS.md`、`PHASE_2_TESTS.md`、`DAILY_MAINTENANCE_TESTS.md`、`PUBLIC_ARCHIVE_TESTS.md`、`PUBLIC_FIX_TESTS.md`）与测试报告（`TEST_REPORT.md`、`PUBLIC_TEST_REPORT.md`、`PUBLIC_FIX_TEST_REPORT.md`）

> 名称兼容：本 Skill 的 `name` 为 `Personal_Archive_System`；若目标 Agent 平台要求小写连字符标识，可将 `SKILL.md` 的 `name` 与安装目录名改为 `personal-archive-system`，规则内容不变（详见 `INSTALL.md`）。

## 版本

- Skill 版本：0.7.0（2026-12-28）
- 版本号约定（参照 `Learning_System`）：开发迭代不逐次改版本号，未发布改动累积在 `CHANGELOG.md` 的 `## Unreleased`；每次上传/发布时统一修改本处、`README.md` 顶部版本号与 `CHANGELOG.md` 正式条目（每次推送递增版本号）。0.6.0 为 Public Archive 治理政策最小增量整合（公开档案分类、六维准入、生命周期映射、审核清单与维护复核；不修改 Schema 与真实业务数据）；0.7.0 为 Public Archive 工作区目录紧致重编号（`04_Assets→02_Assets`、`05_Exports→03_Exports`、`06_System→04_System`），同步现行规则、模板与测试路径引用，不修改 Schema 语义与真实业务记录。
- `SKILL.md` frontmatter 不写版本号（版本见本节正文与 `CHANGELOG.md`）；frontmatter 保持通用 `name` + `description` 为主（`when_to_use` 为可选兼容字段，目标平台不支持时可删除，语义已在 `description` 中）。
