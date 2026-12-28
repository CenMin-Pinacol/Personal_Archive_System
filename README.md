# Personal Archive System

面向个人长期档案与公开内容管理的通用 Skill：用 Markdown + YAML 纯文件持续收集、整理、维护、检索个人经历与成果，并在启用可选模块后，于独立 `Public Archive` 工作区管理经筛选、编辑与用户明确批准的公开内容（来源映射、审核状态、发布状态）及其场景导出。

- Skill 名称：`Personal_Archive_System`
- 版本：**0.7.0**（2026-12-28）（Public Archive 目录编号统一为 `00_Inbox` / `01_Records` / `02_Assets` / `03_Exports` / `04_System`；整合 D3.1 治理政策；详见 `CHANGELOG.md` 的 `## 0.7.0` 与 `shared/PUBLIC_GOVERNANCE.md`）
- 适用 Agent：跨平台通用（规则文件为纯 Markdown + YAML，无运行时脚本、数据库或外部依赖；`tests/` 中可含仅开发期使用的纯标准库文档检查脚本，不参与工作流运行时）
- 仓库：[CenMin-Pinacol/Personal_Archive_System](https://github.com/CenMin-Pinacol/Personal_Archive_System)（public）
- 更新记录：[CHANGELOG.md](CHANGELOG.md)
- 安装说明：[INSTALL.md](INSTALL.md)

## 它解决什么问题

- 个人经历、成果、证明材料散落各处，难以长期积累、追溯和检索。
- 简历 / 个人陈述 / 个人主页每次都要重新整理素材，且容易在改写中失真。
- 公开内容与私人信息混在一起，授权与隐私边界不清。
- 公开内容的分类体系与字段会随场景扩展，第一版分类不应成为永久限制。
- 把长期档案交给 Agent 维护时，需要明确"谁能改、何时确认、怎么回滚"。

本 Skill 的核心不是简历生成，而是建立一套长期积累、可追溯、可检索、可维护、隐私默认的个人信息与公开内容管理系统。

## 它做什么

**Archive Manager（核心模块，始终可用）**

| 工作流 | 作用 |
|---|---|
| Initialize | 在用户指定根目录初始化档案结构、配置、Schema、索引 |
| Intake | 治理闸门（来源授权 / 限制评估 / 敏感评估）→ 保存最小化原始输入 → 提取 Claim、依据/核验与冲突 → 生成待审核草稿与 Intake Log |
| Review | 用户审核草稿：接受 / 修改 / 拒绝 / 暂缓，更新 `draft_status`（6 态）与 INDEX 草稿汇总 |
| Conversion | 计划式转换：Preflight → Conversion Plan → 用户确认 → 分配正式 ID、写入/更新记录、回填关系 → Integrity Check |
| Maintain | 修改字段、建立关联、调整分类、合并、归档、删除、登记/撤销来源限制、处理冲突（受权限约束） |
| Retrieve | 自然语言检索与汇总，结果带记录 ID、来源/证据溯源与核验状态 |
| Validate | 按 V-01 ~ V-20、IG-01 ~ IG-15、P2-V01 ~ P2-V09 校验完整性、隐私、治理与一致性，只报告不擅修 |
| Proactive | 在其他任务中主动建议归档（不自动写入、不打断、不重复建议；拒绝主题记入 `CONFIG.proactive.declined_topics`） |
| Backup | 私有档案工作区的 Git 备份（`.gitignore`、本地提交与 GitHub **private** 仓库推送；仅在用户明确要求时执行；远程必须 private） |

> 日常自然语言操作 **Create / Update / Relate / Reflect** 复用上述流程：路由总表、Update 四类改动（事实纠正 / 信息补充 / 状态变化 / 观点变化）、Relate 依据与双向检查、Reflect 触发与时间/变化规则、任务结束小结模板见 `modules/personal-archive-manager/WORKFLOWS.md` §7。

**Public Archive Manager（可选模块，默认禁用；原 Portfolio Generator）**

在独立 `Public Archive` 工作区（L4/L5，默认与 `Personal_Archive/` 同级的 `Public_Archive/`）管理公开内容：

| 工作流 | 作用 |
|---|---|
| Initialize | 检查配置/Personal 路径与路径冲突，初始化空 Public 工作区（目录 + 04_System 文件），不覆盖、不导入个人内容 |
| Select | 从 Personal 只读筛选可公开候选（硬性来源门：`verified` + `public_candidate` + `S0` + 非 `reflection` + `quote/export` 允许 + Claim 非 pending/conflicted）；按治理政策执行六维 Eligibility 评估并分类为 `Eligible`/`Conditional`/`Ineligible`/`Already Covered`（Eligible 不等于批准），识别隐私风险，生成候选清单 |
| Transform | 生成公开表达草稿 `01_Records/pub-NNN.md`（可组合多条来源、重新组织；不得补充未证实事实或夸大；不确定项用 `[待确认：…]`）；按治理分类政策区分 Type/Category/Tags/Export Target，建立 `SOURCE_MAP.yaml` 映射 |
| Review | 统一扩展审核清单（身份/事实/来源可信度/完整性/隐私/Schema/分类与长期展示价值/状态发布/日志完整性 12 项）；Agent 仅给出审核建议（PASS / PASS WITH NOTES / FAIL，不等于 Approval），用户明确批准后才可置 `approved`；状态映射沿用现有 Schema（Rejected→`archived`、Published 由 `publications[]` 表达）；重新审核不自动清除 `content_stale` |
| Export | 仅使用 `approved` 记录生成 `03_Exports/{Resumes,Statements,Website,Portfolios}/` 本地输出；按 target 维护 `publications[]`（`exported` 更新 `content_stale: false`，保留 `published`/`withdrawn` 历史）；记 `PUBLISH_LOG.md`；不自动对外发布。重新导出默认生成独立新版本文件、不覆盖旧导出，使用新 `export_id` 并通过 `export_params.supersedes_export` 指向被替代的旧 `export_id`；仅导出成功后清除对应 `exported` 条目的 `content_stale`，重新导出不等于外部发布/部署。批量导出摘要明确区分本次导出 / 已导出 / 不符合条件 / 需用户进一步确认四类记录 |
| Maintain | 来源变化检查（`pending_review` 提醒，不自动覆盖）、修改（approved 修改回到 review 并将 active 发布条目 `content_stale: true`，需重新 Review 批准）、外部更新确认清除 stale、过时/已发布复核（建议 6–12 个月定期复核，不自动创建定时任务）、类型注册表与字段演化、归档/撤回入口；遵循 `shared/PUBLIC_GOVERNANCE.md` 生命周期映射 |
| Validate | 按 Public 校验项 PV-01 ~ PV-21 校验 Schema、ID、来源映射、类型注册表、审核/发布状态、索引、导出与隐私边界 |
| Withdraw | 仅对 approved 记录：从 Public Archive 撤回（`withdrawn`）或从某平台撤回（`publications[].status: withdrawn` + `content_stale: false`）；保留记录/发布历史、不删 Personal 来源、不擅自外部删除 |
| 类型提案（§9） | 分类不匹配时说明并提交提案 `00_Inbox/TypeProposals/`（`pending`/`deferred`/`approved`/`rejected`）；用户明确批准前不得修改 `PUBLIC_TYPES.yaml` / Schema / 模板；模板路径/命名见 `shared/PUBLIC_DATA_MODEL.md` §6.5 |
| Public Retrieve（§10） | 经 `PUBLIC_INDEX.md` 导航只读查询 `01_Records/`、`SOURCE_MAP.yaml` 与发布状态；`00_Inbox/Drafts/` 为可选非结构化输入区（不对外、不占 ID） |

- **开放式分类**：类型注册表 `<Public 根>/04_System/PUBLIC_TYPES.yaml`（初始 7 个 active 类型：`profile`、`experience`、`achievement`、`publication`、`project`、`research`、`other`），支持"提案（pending/deferred/approved/rejected）→ 批准 → 正式启用"受控扩展；Transform 按注册表 `template` 字段选模板（内置 `templates/PUBLIC_*_TEMPLATE.md` 或工作区 `04_System/Templates/<type_id>_TEMPLATE.md`；显式缺失/非法报错停止，不静默回退；`template` 缺失时 WARNING 回退默认模板）；字段演化（optional 可加；required/删除/重命名/类型语义变更需批准与迁移评估；未声明字段不允许）；PV-06 报告为 WARNING 但 Review 批准前置必须阻断必填缺失/未声明字段，补齐后须重新验证且不得手动改状态绕过；`category` 为开放标签；记录平铺 `01_Records/`，目录不承担分类职责。
- **审核与发布分离**：`review_status`（`candidate`/`draft`/`review`/`approved`/`withdrawn`/`archived`）与 `publications[]`（`exported`/`published`/`withdrawn` + `content_stale`）独立；`approved` ≠ `published`；`approved` 需用户明确批准；修改已批准内容回 `review` 时保留发布历史并将 active 条目 `content_stale: true`，重新批准不自动清除，需重新导出/外部更新确认。
- **来源可追溯**：`04_System/SOURCE_MAP.yaml` 记录 Public ID → Personal IDs / 关系 / 最近检查时间 / 待复核标记；Personal 更新只提醒复核，不自动覆盖已审核/已发布内容。
- **确认来源边界**：严格区分真实用户确认（`user_requested`/`explicit`/`user_confirmed`）、测试模拟输入与 Agent 推演；`synthetic_simulated` 仅为测试标记、不是生产授权枚举，不得作为真实授权凭证或写入真实 Personal/Public。
- **公开档案治理政策（`shared/PUBLIC_GOVERNANCE.md`）**：统一整合展示分类（Type / Category / Tags / Export Target 分离；推荐展示主分类 `academic` / `awards` / `activities` / `projects`，`category` 仍为开放标签，不新增 Type/Schema 枚举/目录；多维展示用 tags、不复制记录、不绑定单份简历/申请）、六维准入（Authenticity/Completeness/Relevance/Privacy/Consistency/Evidence；`Eligible`/`Conditional`/`Ineligible`/`Already Covered`；硬门不降低，**Eligible ≠ Approved**）、生命周期映射（Candidate=候选清单层、Pending Review=`draft`/`review`、Rejected=`archived`、Published=`publications[]`、Withdrawn/Archived 沿用；不新增状态）、统一 Review 检查清单与人工批准边界、6–12 个月维护复核建议（不自动创建定时任务）。Agent 仅可检查/评估/建议，不得自行批准、修改 Personal `visibility` 或执行 Publish。

## 它不做什么

- **不自动对外发布**：不自动向 GitHub 推送 Public 内容、不自动创建公开仓库、不自动部署个人网站、不上传外部服务、不擅自执行外部平台删除；外部发布由用户本人执行。
- 不把 `private` / `restricted` / `S1` / `S2` / `reflection` 内容带入 Public；`verified` 不代表可公开；`public_candidate` 不等于批准；Agent 不得自行批准 `approved`；Reflection 不直接进入 Public，仅可作事实线索/写作素材，须先在 Personal 独立核实并形成非 `reflection` 正式记录（调整隐私/敏感等级不构成授权）。
- 不修改 Personal 档案（Public 工作流对 Personal 只读）；不改写事实、不夸大贡献/成果/荣誉、不代写用户反思、不擅自调整隐私等级。
- 不绕过来源/内容权限与 Global Exclusion；S2 高度敏感信息默认不采集、不复制、不归档；认证凭证（密码 / API Key / 令牌）永远禁止入档或进入 Public；`agent_inference` 不得作为客观事实归档。
- 不引入数据库、外部 API、后台服务或脚本依赖；不引入插件系统（类型注册表为单个 YAML）；不替用户决定事实、隐私、分类新增或授权。
- 不把单次任务要求写入长期配置或 Schema。
- 不将真实 Personal 事实、私有路径或隐私信息写入 Skill 文档/模板/测试（Skill 仓库为 public）。

## 对象层次

```text
L1 Skill / System Rules          本仓库（只读，不存放用户数据）
        ↓
L2 User Configuration            Personal: Personal_Archive/06_System/{CONFIG.yaml, SCHEMA.yaml}
                                 Public:   Public_Archive/04_System/{CONFIG.yaml, PUBLIC_SCHEMA.yaml, PUBLIC_TYPES.yaml}
        ↓
L3 Private Personal Archive      Personal_Archive/（Source of Truth：原始材料、正式记录、证据、历史）
        ↓  只读 + Select / Transform
L4 Public Candidates & Drafts    Public_Archive/00_Inbox/ + 01_Records/ 中 candidate/draft/review 记录【未批准，不可导出/发布】
        ↓  Review（用户明确批准）
L5 Public Archive                Public_Archive/（approved/withdrawn/archived 记录、SOURCE_MAP.yaml、PUBLISH_LOG.md）
        ↓  Export（仅 approved）
L6 External Outputs / Exports    Public_Archive/03_Exports/{Resumes,Statements,Website,Portfolios}/ ── 外部发布由用户本人执行
```

- 数据流严格单向：`Personal（只读）→ Public → External Outputs`；禁止 Public 反向修改 Personal。
- 工作区命名约定：私有档案 `Personal_Archive/`；公开工作区 `Public_Archive/`（下划线分隔，同级）；二者各自独立管理（包括各自的 Git 仓库，Skill 不自动初始化 Public 的 Git）。
- Personal `05_Exports/` 为旧版导出草稿（legacy 兼容保留）；新公开管理与导出一律在 `Public_Archive/`。

## 档案工作区结构（Personal_Archive/）

```text
Personal_Archive/
├── 00_Inbox/           Raw/（经筛选的最小化原始输入快照，只增不改）、Drafts/（待审核草稿，6 态 draft_status）
├── 01_Records/         Education/ Research/ Projects/ Activities/ Awards/ Publications/ Academic_Records/ Other/
├── 02_Reflections/     reflection 类型正式记录
├── 03_Evidence/        Certificates/ Reports/ Publications/ Other/
├── 04_Archive_History/ Revisions/、Snapshots/
├── 05_Exports/         Resumes/ Statements/ Portfolios/（旧版导出草稿，legacy 兼容保留）
└── 06_System/          CONFIG.yaml、SCHEMA.yaml、CHANGELOG.md、INDEX.md（+ 可选 INTAKE_LOG.md）
```

## Public 工作区结构（Public_Archive/）

```text
Public_Archive/
├── README.md           工作区使用说明（通用）
├── 00_Inbox/
│   ├── Candidates/     Select 候选清单（select-*.md，不占 pub ID，不对外）
│   ├── Drafts/         自由草稿/待整理摘录（非记录模型）
│   └── TypeProposals/  类型提案（typeproposal-*.md，pending 初始；可转 deferred/approved/rejected）
├── 01_Records/         全部 Public 记录 pub-NNN.md（平铺；type/category 由 front matter 决定）
├── 02_Assets/          Images/、Documents/（用户确认可公开的资产）
├── 03_Exports/         Resumes/ Statements/ Website/ Portfolios/（仅 approved 记录导出）
└── 04_System/          CONFIG.yaml、PUBLIC_SCHEMA.yaml、PUBLIC_TYPES.yaml、PUBLIC_INDEX.md、SOURCE_MAP.yaml、PUBLISH_LOG.md、CHANGELOG.md
```

命名规范（Personal 工作区）：一级目录 `编号_首字母大写的英文名`（`00` ~ `06` 按信息流编号），二级子目录首字母大写、不带编号（见 `core/ARCHITECTURE.md` §3.1）。Public 工作区采用连续编号（`00_Inbox` / `01_Records` / `02_Assets` / `03_Exports` / `04_System`）。

## 核心原则（摘要）

1. 边界优先于功能数量；2. 简单优先于复杂；3. 通用性优先于个人定制；4. 事实优先于表达；5. 可追溯优先于自动整理；6. 用户控制优先于 Agent 自主性；7. 模块独立；8. 配置与规则分离；9. 第一版以可靠、可理解、可维护为先。

- **隐私三级**：`private`（默认）/ `restricted` / `public_candidate`。`private`、`restricted` 永不进入任何导出或 Public；`public_candidate` 仅表示可进入候选集；`verified` 不代表允许公开；`reflection` 不得直接作为公开内容。
- **敏感三级（与隐私正交）**：`S0` normal / `S1` restricted / `S2` highly_sensitive；S2 默认不采集不归档；认证凭证永远禁止入档；S1/S2 不得进入 Public。
- **依据与核验（针对具体事实 Claim，两个独立维度）**：`basis`（primary_source / user_statement / multiple_sources / agent_inference）与 `verification_status`（verified / user_confirmed / pending / conflicted）。
- **确认分级**：允许（读取、保存经筛选的原始输入、建草稿/候选、检索、Public 草稿与 Export）→ 展示变更并确认（修改正式档案 / Conversion Plan / 修改已 approved Public 内容）→ 需要确认（CONFIG / SCHEMA / PUBLIC_SCHEMA / PUBLIC_TYPES）→ 明确确认（合并 / 删除 / Public 记录置 approved / 撤回 / 归档）→ 明确授权（外部实际发布，由用户本人执行）。
- **可追溯**：原始输入保留经筛选的最小化快照；正式记录保留 `sources` / `evidence` / `claims`；Public 记录保留 `SOURCE_MAP.yaml` 来源映射与 `PUBLISH_LOG.md`；修改保留 `Revisions`、删除/合并保留 `Snapshots`、全部变更记 `CHANGELOG.md`；Public 以 `CHANGELOG.md`、`PUBLISH_LOG.md` 与 `withdrawn`/`archived` 状态保留历史（不建 Archive_History）。

## 快速开始

1. 阅读 [INSTALL.md](INSTALL.md)，将 `Personal_Archive_System/` 放到 Agent 的 skill 目录（或直接把本文件夹交给任何 Agent 按 `SKILL.md` 执行）。
2. 初始化独立档案工作区（建议与 Skill 同级：`Personal_Archive/`），并运行 Validate。
3. 用自然语言开始采集，例如：
   - "使用 Personal_Archive_System 初始化档案，根目录为 `Personal_Archive/`"
   - "帮我记录这段经历：……"（先 Intake 生成草稿 → 你审核接受 → Conversion Plan 确认后才写入正式档案）
   - "查找我 2025 年的所有科研经历与相关证明材料"
   - "检查一下我的档案有没有问题"
4. 需要公开内容时：
   - 先在 Personal `CONFIG.yaml` 中确认启用可选模块（`modules.public_archive_manager.enabled: true`，需你确认修改）；
   - 初始化 Public 工作区（默认同级 `Public_Archive/`，空工作区）；
   - 按 Select → Transform → Review（你明确批准）管理 Public 记录；再按 Export 生成本地导出；外部发布由你本人执行。

## 目录导航

| 路径 | 内容 |
|---|---|
| [`SKILL.md`](SKILL.md) | 入口：触发、会话启动流程、任务路由、红线摘要、Public 模块摘要 |
| [`core/`](core/) | 系统规则：架构（对象层次 / 目录结构 / 生命周期 / §8 Public Archive）、边界与禁止事项（含 §4.2 Public 专项边界）、实施原则、权限与写路径白名单（含 §4.2 Public 白名单） |
| [`shared/`](shared/) | 共享规范：Personal 数据模型与记录类型、来源与证据、信息治理（含 §7 Public 治理衔接）、隐私（含 Public 规则）、Public 独立数据模型（`PUBLIC_DATA_MODEL.md`）、Public 治理政策（`PUBLIC_GOVERNANCE.md`：分类/准入/生命周期/复核）、校验规则（V / IG / P2 / PV） |
| [`modules/personal-archive-manager/`](modules/personal-archive-manager/) | 核心模块：`MODULE.md` + `WORKFLOWS.md`（Initialize / Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive / 日常操作路由 / Backup） |
| [`modules/public-archive-manager/`](modules/public-archive-manager/) | 可选模块：`MODULE.md` + `WORKFLOWS.md`（Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw / 类型提案 / Public Retrieve §10） |
| [`templates/`](templates/) | Personal 模板（记录 / 项目 / 奖项 / 反思 / 学业 / CONFIG / SCHEMA）与 Public 模板（`PUBLIC_*` 系统模板、记录/Profile/候选清单/导出/类型提案模板） |
| [`tests/`](tests/) | 测试规范（边界 / 数据完整性 / 隐私 / 工作流 / 信息治理 / Phase 2 / 日常维护 / Public Archive / Public 修复夹具 `PUBLIC_FIX_TESTS.md`）与测试报告（`TEST_REPORT.md`、`PUBLIC_TEST_REPORT.md`、`PUBLIC_FIX_TEST_REPORT.md`） |

## 已知限制 / 第一版边界

- Public Archive 第一版只提供导出规范与基本模板（`templates/PUBLIC_EXPORT_TEMPLATE.md`）：**不实现复杂网页构建/部署系统**、不自动推送 GitHub、不自动创建公开仓库、不上传外部服务；外部发布由用户本人执行。
- Public 工作区不初始化 Git 仓库；用户日后可独立作为公开/私有仓库管理（注意 `.gitignore` 与敏感检查）。
- Public 的 `Export` 输出为 Markdown 文件（`03_Exports/<场景>/`）；`website` 场景只输出内容文件，不生成 HTML/CSS/JS。
- Public 来源变化检测基于 Personal 来源记录 `updated_at` 与 `SOURCE_MAP.last_checked` 的轻量比较（不复制来源数据、不做内容 diff 快照）；Personal 不可读时报告 SKIP/INFO。
- User Configuration 未提供显式"个人路径/输出偏好"配置节（路径由工作区根与 `CONFIG.yaml` 管理；单次导出参数不持久化）。
- 第一版不含自动化脚本 / 数据库 / 外部服务 / 定时任务；行为由 Agent 按规则执行（`tests/PUBLIC_TEST_REPORT.md` 记录初始静态结构检查，`tests/PUBLIC_FIX_TEST_REPORT.md` 记录 Post-Review 修复的静态夹具结果；行为级用例在 `tests/PUBLIC_ARCHIVE_TESTS.md` / `tests/PUBLIC_FIX_TESTS.md` 中以可执行/人工规范区分，未执行的行为项标记为 NOT TESTED）。Public Archive 模块另已在独立项目沙盒完成端到端验证（Stage A–D 沙盒验证与 Stage C 收尾验收；不包含正式 Approval/Export/Publish），验证报告由部署项目维护、不属于本 Skill 仓库。v0.6.0 治理政策整合为规则与文档层增量，不修改 Schema/现有记录，不新增自动化/定时任务。v0.7.0 目录重编号仅调整 Public 工作区目录与现行文档路径引用，不改变 Schema、业务记录或工作流语义；历史报告与旧日志不追溯改写。
- v0.3 / v0.4 新增的 IG / P2 / 日常维护测试规范尚未在沙盒中执行；`tests/TEST_REPORT.md` 为 v0.2 基线历史报告。

## 许可

暂未声明开源许可证（默认保留所有权利）；如需复用请先联系仓库作者。
