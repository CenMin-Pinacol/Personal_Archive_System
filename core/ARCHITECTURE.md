# 架构（Architecture）

本文件定义 Personal Archive System 的整体结构、四层对象、信息生命周期与模块关系。其他规则文件均以此为基础。

## 1. 对象层次：四层核心对象 + 下游公开层（必须严格区分）

| 层 | 内容 | 存放位置 | 修改权限 / 状态 |
|---|---|---|---|
| L1 Skill / System Rules | 通用能力、规则、工作流程 | 本 Skill 目录（`SKILL.md`、`core/`、`shared/`、`modules/`、`templates/`、`tests/`） | 仅 Skill 维护者；运行时 Agent 只读，不向 Skill 目录写入任何用户数据 |
| L2 User Configuration | 用户个人配置：模块开关、隐私默认值、分类与字段扩展（Schema）；Public 工作区配置、Public Schema 与类型注册表 | `<Personal 根>/06_System/CONFIG.yaml`、`SCHEMA.yaml`；`<Public 根>/04_System/CONFIG.yaml`、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml` | 经用户确认后由 Agent 修改 |
| L3 Private Personal Archive | 用户私人档案数据：原始输入、草稿、正式记录、证据、历史、日志、索引 | `<Personal 根>/00_Inbox/`、`01_Records/`、`02_Reflections/`、`03_Evidence/`、`04_Archive_History/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md` | 按 `core/PERMISSIONS.md`；Public 工作流对其只读 |
| L4 Public Candidates & Drafts | 公开候选清单、类型提案、未批准的 Public 草稿/待审记录（`review_status`: `candidate` / `draft` / `review`） | `<Public 根>/00_Inbox/`（`Candidates/`、`Drafts/`、`TypeProposals/`）与 `<Public 根>/01_Records/` 中非 `approved` 状态记录 | 已构筑；未批准，不可导出/发布 |
| L5 Public Archive | 经 Select → Transform → Review 且用户明确批准的公开内容；来源映射、审核状态与发布跟踪 | `<Public 根>/`（默认 `Public_Archive/`，与 `Personal_Archive/` 同级）：`01_Records/`（`approved` / `withdrawn` / `archived`）、`02_Assets/`、`04_System/`（`SOURCE_MAP.yaml`、`PUBLISH_LOG.md`、`PUBLIC_INDEX.md` 等） | 已构筑；`approved` 需用户明确批准；`approved` ≠ `published` |
| L6 External Outputs / Exports | 基于 approved Public 记录的场景输出（Resume / Statement / Website / Portfolio）；外部发布由用户本人执行 | `<Public 根>/03_Exports/{Resumes,Statements,Website,Portfolios}/` | 已构筑（第一版规范 + 基本模板；不自动部署网站、不自动推送/建仓/上传外部服务） |

隔离规则：
1. Skill 不得包含特定用户的个人数据、个人经历或个人偏好。
2. 用户配置不能覆盖系统级安全边界（见 `core/PERMISSIONS.md` 第 5 节与 `shared/PRIVACY.md`）。
3. 单次任务参数（导出范围、排序偏好等）只作用于该次任务，不得写入 L1 或 L2。
4. Personal `05_Exports/` 为旧版导出草稿目录（legacy 兼容保留，不再由新 Public 流程写入；`Initialize` 仍创建该目录）。
5. Public Archive（L4/L5）数据流严格单向：`L3（只读）→ Select → Transform → Review（用户明确批准）→ L4/L5 → Export → L6`。Public 工作流对 Personal 只读，禁止反向修改。`private` / `restricted` / `S1` / `S2` / `reflection` 记录不得进入 Public；`public_candidate` 与 `verified` 不等于批准；只有 `approved` 的 Public 记录可进入 L6 导出；外部发布由用户本人执行，Agent 不自动发布。
6. 信息治理是所有工作流的横切前置：Source Authorization → Restriction Evaluation → Sensitivity Assessment → Claim / Basis & Verification / Conflict Detection（见 `shared/INFORMATION_GOVERNANCE.md`）。Public 治理衔接见该文件 §7。

## 2. Skill 目录结构（L1）

```text
Personal_Archive_System/
├── SKILL.md                        入口：触发、路由、红线摘要
├── README.md                       仓库说明：概览、对象层次、快速开始
├── INSTALL.md                      安装与卸载说明（跨平台）
├── CHANGELOG.md                    版本变更记录
├── .gitattributes                  行尾规范（LF）
├── .gitignore                      忽略规则与个人档案安全检查
├── core/
│   ├── ARCHITECTURE.md             本文件：架构与生命周期
│   ├── BOUNDARIES.md               系统边界与禁止事项
│   ├── PRINCIPLES.md               实施原则
│   └── PERMISSIONS.md              权限表、确认级别、写路径白名单
├── shared/
│   ├── DATA_MODEL.md               Personal 数据模型、Core Schema、草稿结构（不适用于 Public）
│   ├── RECORD_TYPES.md             Personal 记录类型 + other：扩展字段、前缀、目录
│   ├── SOURCE_AND_EVIDENCE.md      Source 与 Evidence 的区分与追溯
│   ├── INFORMATION_GOVERNANCE.md   信息治理：basis/verification、来源权限、敏感等级、冲突、Public 治理衔接
│   ├── PRIVACY.md                  隐私等级、Public 过滤与发布规则
│   ├── PUBLIC_DATA_MODEL.md        Public 独立数据模型、审核状态机、发布状态、类型注册表、来源映射
│   ├── PUBLIC_GOVERNANCE.md        Public 治理政策：展示分类、六维准入、生命周期映射、审核清单与维护复核
│   └── VALIDATION_RULES.md         校验项 V-01 ~ V-20、IG、P2、PV-01 ~ PV-21 与报告格式
├── modules/
│   ├── personal-archive-manager/            核心模块（始终可用）
│   │   ├── MODULE.md
│   │   └── WORKFLOWS.md            Initialize / Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive / 日常操作路由 §7 / Backup §8
│   └── public-archive-manager/        可选模块（默认禁用；Public Archive Manager，原 Portfolio Generator）
│       ├── MODULE.md
│       └── WORKFLOWS.md            Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw / 类型提案 §9
├── templates/
│   ├── RECORD_TEMPLATE.md          通用记录模板
│   ├── PROJECT_TEMPLATE.md         项目记录模板
│   ├── AWARD_TEMPLATE.md           奖项记录模板
│   ├── REFLECTION_TEMPLATE.md      反思记录模板
│   ├── ACADEMIC_RECORD_TEMPLATE.md 学业记录模板（academic_record）
│   ├── CONFIG_TEMPLATE.yaml        初始化用 CONFIG.yaml 模板
│   ├── SCHEMA_TEMPLATE.yaml        初始化用 SCHEMA.yaml 模板
│   ├── PUBLIC_CONFIG_TEMPLATE.yaml         Public 工作区 CONFIG 模板
│   ├── PUBLIC_SCHEMA_TEMPLATE.yaml         Public 独立 Schema 模板
│   ├── PUBLIC_TYPES_TEMPLATE.yaml          类型注册表模板（初始 7 个 active 类型）
│   ├── PUBLIC_RECORD_TEMPLATE.md           Public 记录通用模板
│   ├── PUBLIC_PROFILE_TEMPLATE.md          Public Profile 记录模板
│   ├── PUBLIC_SELECTION_TEMPLATE.md        Select 候选清单模板
│   ├── PUBLIC_EXPORT_TEMPLATE.md           Export 导出文件模板（四场景规范摘要）
│   └── PUBLIC_TYPE_PROPOSAL_TEMPLATE.md    类型提案模板
└── tests/
    ├── BOUNDARY_TESTS.md
    ├── DATA_INTEGRITY_TESTS.md
    ├── PRIVACY_TESTS.md
    ├── WORKFLOW_TESTS.md
    ├── INFORMATION_GOVERNANCE_TESTS.md  信息治理测试（IG）
    ├── PHASE_2_TESTS.md                  Phase 2 测试（P2-T）
    ├── DAILY_MAINTENANCE_TESTS.md        日常维护测试（T3）
    ├── PUBLIC_ARCHIVE_TESTS.md           Public Archive 测试（PV 静态 + 行为场景）
    └── TEST_REPORT.md                   实际测试执行结果（v0.2 历史基线 + PUBLIC_TEST_REPORT.md）
```

## 3. 用户档案目录结构（Initialize 的目标结构）

根目录由用户指定；Skill 只在该根目录内创建和维护文件，不向根目录之外写入。（Public Archive 工作区独立于私有档案，默认与其同级命名 `Public_Archive/`，结构见第 8 节。）

### 3.1 目录命名规范（强制）

- **一级目录**：`编号_首字母大写的英文名` —— 两位数字编号（`00`~`06`）+ 下划线 + 各单词首字母大写的英文名（多词用下划线连接，如 `Archive_History`）。
- **二级子目录**：`首字母大写的英文名`，**不带编号**（如 `Raw`、`Education`、`Certificates`）。
- 编号固定为信息流顺序（`00_Inbox` → … → `06_System`）；Agent 不得擅自改名、调整编号或创建规范外目录。任何目录结构变更属于 Schema/配置变更，需用户确认并同步更新 `SCHEMA.yaml` 的 `record_types.<type>.directory` 与 `CHANGELOG.md`。
- 文件名不套用编号规则（如 `CONFIG.yaml`、`SCHEMA.yaml`、`<id>.md`、`<YYYYMMDD>-<slug>.md`）。

| 一级目录 | 职责 | 二级子目录 |
|---|---|---|
| `00_Inbox/` | 原始输入与待审核草稿（草稿不是正式记录） | `Raw/`、`Drafts/` |
| `01_Records/` | 正式记录（`verified` / `archived`） | `Education/`、`Research/`、`Projects/`、`Activities/`、`Awards/`、`Publications/`、`Academic_Records/`、`Other/` |
| `02_Reflections/` | `reflection` 类型正式记录 | （无子目录） |
| `03_Evidence/` | 证明材料副本 | `Certificates/`、`Reports/`、`Publications/`、`Other/` |
| `04_Archive_History/` | 旧版本与快照（追加式保存） | `Revisions/`、`Snapshots/` |
| `05_Exports/` | 旧版公开内容导出草稿（legacy 兼容保留；新 Public 流程不再写入；见第 8 节） | `Resumes/`、`Statements/`、`Portfolios/` |
| `06_System/` | 用户配置、Schema、变更日志、导航索引、采集日志 | （仅文件） |

### 3.2 完整目录树

```text
<档案根目录>/
├── 00_Inbox/
│   ├── Raw/                        原始输入，只增不改（L3）
│   └── Drafts/                     待审核草稿，不是正式记录（L3）
├── 01_Records/
│   ├── Education/
│   ├── Research/
│   ├── Projects/
│   ├── Activities/
│   ├── Awards/
│   ├── Publications/
│   ├── Academic_Records/           academic_record 类型（学业成绩/排名/课程明细）
│   └── Other/                      含 skill 类型与未分类记录
├── 02_Reflections/                 reflection 类型正式记录
├── 03_Evidence/
│   ├── Certificates/
│   ├── Reports/
│   ├── Publications/
│   └── Other/
├── 04_Archive_History/
│   ├── Revisions/                  重要修改前保存的旧版本单文件副本
│   └── Snapshots/                  删除 / 合并前的完整副本
├── 05_Exports/                     旧版导出草稿（legacy 兼容保留；新流程导出见 Public_Archive/03_Exports/）
│   ├── Resumes/
│   ├── Statements/
│   └── Portfolios/
└── 06_System/
    ├── CONFIG.yaml                 用户配置（L2；可选来源授权/限制/敏感例外/declined_topics）
    ├── SCHEMA.yaml                 档案 Schema（L2）
    ├── CHANGELOG.md                档案级变更日志（L3 元数据）
    ├── INDEX.md                    导航索引：派生数据，可重建（L3 元数据）
    └── INTAKE_LOG.md               采集日志：追加式、简要（Phase 2；按需创建，旧档案可无）
```

> `INTAKE_LOG.md` 与 `01_Records/Academic_Records/` 为 Phase 1/2 新增：新档案初始化时创建 `Academic_Records/`；`INTAKE_LOG.md` 在首次采集时写入或按需创建。旧档案缺失时不报错（兼容）。

### 3.3 路径职责与写入规则

| 路径 | 职责 | 写入规则 |
|---|---|---|
| `06_System/CONFIG.yaml` | 用户配置、模块开关、可选来源授权（`sources.persistent`）、来源限制（`source_restrictions`）、敏感例外（`sensitivity_exceptions`）、`proactive.declined_topics` | 修改需用户确认 |
| `06_System/SCHEMA.yaml` | 字段、类型、枚举、扩展声明 | 修改需用户确认 |
| `06_System/CHANGELOG.md` | 所有变更的追加式日志 | 每次正式变更后追加 |
| `06_System/INDEX.md` | 导航索引（记录总览 + 草稿状态汇总）：纯派生、可重建 | 派生数据，允许 Agent 重建 |
| `06_System/INTAKE_LOG.md` | 采集日志（Phase 2）：追加式、≤10 行/条，无内容/敏感信息 | 采集时追加；不写被排除/S2/凭证内容 |
| `00_Inbox/Raw/` | 原始输入快照（经筛选；只增不改不删） | 保存前须过来源权限与敏感评估 |
| `00_Inbox/Drafts/` | 草稿记录，等待用户审核（6 状态） | 可更新草稿状态/内容 |
| `01_Records/`、`02_Reflections/` | 正式记录（`verified` / `archived`） | 仅按 `core/PERMISSIONS.md` 确认后写入 |
| `03_Evidence/` | 证明材料副本 | 采集时保存（仅证明 Claim 必需）；不被擅自删除或重命名 |
| `04_Archive_History/` | 旧版本与快照 | 追加式保存 |
| `05_Exports/` | 旧版公开内容导出草稿（legacy 兼容保留；新 Public 流程不再写入，导出位于 `Public_Archive/03_Exports/`） | 保留兼容；不主动删除已有旧草稿 |

## 4. 信息生命周期

```text
Raw Input  ──▶  Draft Record  ──▶  Verified Record
(经筛选的快照)  (待审核草稿)        (用户确认后的正式记录)
```

> 进入 Raw/Draft 前必须先通过信息治理闸门：Source Authorization → Restriction Evaluation → Sensitivity Assessment（见 `shared/INFORMATION_GOVERNANCE.md`）。

| 阶段 | 位置 | 说明 |
|---|---|---|
| Raw Input | `00_Inbox/Raw/` | 经过筛选的原始输入快照（保存前过权限/敏感评估；S2 默认不保存、凭证禁止）；只增不改 |
| Draft Record | `00_Inbox/Drafts/` | Agent 从材料提取结构化信息，记录 `claims`（basis/verification_status）、`conflicts`、不确定性与敏感性建议；不得将推测当事实；`draft_status: pending_review`；经 Review 可为 `needs_revision` / `accepted` / `rejected` / `deferred` / `archived` |
| Verified Record | `01_Records/` 或 `02_Reflections/` | 经用户确认的 Conversion 流程后写入，`status: verified`，可被检索和用于后续生成任务 |

生命周期状态：
- **draft**：仅存在于 `00_Inbox/Drafts/` 的草稿文件，不是正式记录。
- **verified**：正式记录。
- **archived**：正式记录但已归档，保留原位、`status: archived`，默认不进入常规检索，明确要求时可查询。

规则：
- 任何未确认内容不得进入 `01_Records/` 或 `02_Reflections/`。
- 草稿被拒绝 → `draft_status: rejected`，草稿与原始材料保留为审计轨迹，不进入档案。
- 合并 / 删除的正式记录，移除文件前必须保存完整快照到 `04_Archive_History/Snapshots/`。

## 5. 模块架构

- **Archive Manager（核心模块，始终可用）**：Initialize、Intake、Review、Conversion、Maintain、Retrieve、Validate、Proactive、日常操作路由（§7）、Backup（§8）。
- **Public Archive Manager（可选模块，默认禁用；目录 `modules/public-archive-manager/`，原 Portfolio Generator）**：Initialize、Select、Transform、Review、Export、Maintain、Validate、Withdraw、类型提案（§9）。
- 依赖方向：Public Archive Manager 依赖共享规则（`shared/`）与 `core/`，**只读** Personal Archive 的配置、索引与来源记录，写入仅限于 `Public_Archive/` 工作区（L4/L5）与其 `03_Exports/`（L6）；**Archive Manager 不依赖 Public Archive Manager**。未启用 Public 模块时，Archive Manager 全部功能正常。
- 启用方式：Personal `06_System/CONFIG.yaml` 中 `modules.public_archive_manager.enabled: true`（修改配置需用户确认）。未启用时 Public 内容工作流停止并提示；Initialize（仅空工作区）与只读 Validate 不要求启用。

数据流：
```text
Intake  : 授权来源/用户输入 → [治理闸门] → 00_Inbox/Raw(/Evidence) 最小化快照 → 00_Inbox/Drafts + INTAKE_LOG（claims/conflicts/uncertainties）
Review  : 草稿 → 用户 接受 / 修改 / 拒绝 / 暂缓 → draft_status（accepted 尚不写正式档案）
Conversion: accepted 草稿 → Preflight → Conversion Plan → 用户确认 → 正式记录（分配 ID、关系回填、draft → archived + converted_to）+ CHANGELOG + INDEX → Integrity Check
Retrieve: 查询 → INDEX（仅导航）→ 正式记录（事实依据）→ 结果 + 来源/证据溯源（引用前过 quote 权限检查）
Public  : Personal（只读；verified + public_candidate + S0 + 非 reflection + quote/export 允许）→ Select 候选清单 → Transform 公开草稿（pub-NNN, draft）→ Review（用户明确批准）→ approved Public 记录（L5）→ Export（仅 approved）→ 03_Exports/ 导出文件（L6）→ 用户本人决定是否外部发布
```

## 6. 历史版本机制（轻量级）

| 机制 | 位置 | 用途 |
|---|---|---|
| CHANGELOG | `06_System/CHANGELOG.md` | 所有正式变更（新增、修改、合并、归档、删除、配置/Schema 变更）的追加式日志，含前后差异 |
| 修订 | `04_Archive_History/Revisions/` | 重要修改前保存的单文件旧版本：`<record-id>__<YYYYMMDD-HHMMSS>.md` |
| 快照 | `04_Archive_History/Snapshots/` | 删除 / 合并前的完整副本：`<record-id>__<YYYYMMDD-HHMMSS>.snapshot.md` |

原则：普通修改不复制整个档案；不引入数据库或版本管理服务；历史记录不能因修改正式记录而丢失。"重要修改"的判定见 `modules/personal-archive-manager/WORKFLOWS.md`（Maintain）。

## 7. 配置与 Schema

- Personal `06_System/CONFIG.yaml`：用户偏好、模块开关与可选治理配置（`sources.persistent`、`source_restrictions`、`sensitivity_exceptions`、`proactive.declined_topics`）；缺失时使用安全默认（隐私默认 `private`、Public 可选模块默认禁用）。
- Personal `06_System/SCHEMA.yaml`：字段、类型、枚举与自定义扩展声明（含 `academic_record`、`claims`/`sensitivity` 等新枚举）；修改需用户确认；旧档案 SCHEMA（v0.2）可继续使用（缺失的新枚举回退 Skill 内置定义）。
- Public `<Public 根>/04_System/CONFIG.yaml`：Public 工作区配置（`personal_archive.path` 只读参照、`exports.targets` 等）；不含可降低审核/隐私要求的开关。
- Public `<Public 根>/04_System/PUBLIC_SCHEMA.yaml`：Public 独立 Schema（Core 字段与枚举）；**不扩展 Personal SCHEMA**。
- Public `<Public 根>/04_System/PUBLIC_TYPES.yaml`：类型注册表（类型体系唯一来源；开放分类的受控扩展机制；修改需用户确认）。
- 这些配置随各自工作区保存：Personal 于 `06_System/`，Public 于 `04_System/`，属于 L2，Agent 不得把某个具体用户的配置写回 Skill 目录。
- 档案与 Public 配置均不含任何可降低权限要求或隐私规则的开关（见 `core/PERMISSIONS.md` 第 5 节）。

## 8. Public Archive（L4/L5）与 External Outputs（L6）

Public Archive 是独立的公开内容管理工作区（默认目录 `<项目>/Public_Archive/`，与 `Personal_Archive/` 同级）。它不是 Personal Archive 的公开副本，也不是简单简历生成器。完整设计见 `shared/PUBLIC_DATA_MODEL.md` 与 `modules/public-archive-manager/WORKFLOWS.md`。

### 8.0 数据流与单向关系

```text
Personal Archive（L3，只读）→ Select → Transform → Review（用户明确批准）→ Public Archive（L4/L5）→ Export → External Outputs（L6）/ 用户本人对外发布
```

- **单向**：Public 工作流只读 Personal；禁止反向修改 Personal 任何文件、配置、索引、历史或 Git。
- `private` / `restricted` / `S1` / `S2` / `reflection` 记录永不进入 Public；`verified` 不代表可公开；`public_candidate` 不等于批准；用户曾公开类似内容不构成新内容授权。
- **用户明确批准**后 Public 记录才可 `review_status: approved`；Agent 不得自行批准。`approved` ≠ `published`（审核状态与外部发布状态分离）。
- Personal 更新不自动覆盖 Public 已审核/已发布内容：只标记 `SOURCE_MAP.pending_review` 并提醒复核。
- 外部发布（网站上线、GitHub 推送、上传平台等）由用户本人执行；Agent 不自动推送、不创建公开仓库、不部署网站、不上传外部服务。
- 治理政策（展示分类 Type/Category/Tags/Export Target、六维 Eligibility、生命周期映射、人工审核与定期复核建议）统一见 `shared/PUBLIC_GOVERNANCE.md`；不修改现有 Schema/状态，不新增自动任务；`Eligible`/Review PASS 不等于 Approval。

### 8.1 Public 工作区目录结构

```text
<Public 根>/                        默认 Public_Archive/（与 Personal_Archive/ 同级）
├── README.md                       工作区使用说明（通用）
├── 00_Inbox/
│   ├── Candidates/                 Select 候选清单（select-YYYYMMDD-NNN.md，不占 pub ID，不对外）
│   ├── Drafts/                     自由草稿/待整理摘录（非记录模型；不对外）
│   └── TypeProposals/              类型提案（typeproposal-YYYYMMDD-NNN.md，pending 初始；可转 deferred/approved/rejected）
├── 01_Records/                     全部 Public 记录 pub-NNN.md（平铺；类型由 PUBLIC_TYPES.yaml 与 front matter 决定）
├── 02_Assets/
│   ├── Images/                     经用户授权公开的图片
│   └── Documents/                  经用户授权公开的文档
├── 03_Exports/
│   ├── Resumes/                    export_target: resume
│   ├── Statements/                 export_target: statement
│   ├── Website/                    export_target: website（只输出内容文件，不构建/部署站点）
│   └── Portfolios/                 export_target: portfolio
└── 04_System/
    ├── CONFIG.yaml                 Public 工作区配置（L2；personal_archive.path 只读参照等）
    ├── PUBLIC_SCHEMA.yaml          Public 独立 Schema（L2）
    ├── PUBLIC_TYPES.yaml           类型注册表（L2；初始 7 个 active 类型）
    ├── PUBLIC_INDEX.md             派生导航索引（记录总览 + 审核状态计数 + 待复核来源）
    ├── SOURCE_MAP.yaml             来源映射（pub-ID → Personal 记录 ID / 关系 / 最近检查 / 待复核）
    ├── PUBLISH_LOG.md              导出/发布/撤回事件追加日志
    └── CHANGELOG.md                工作区变更日志（追加式）
```

- 一级目录采用连续编号 `00_Inbox` / `01_Records` / `02_Assets` / `03_Exports` / `04_System`；不按类型/分类建固定子目录；新增类型只需在 `PUBLIC_TYPES.yaml` 注册（用户批准），无需改路径。
- 不创建 Personal 的 Raw / 完整 Evidence / Archive_History / 完整 Reflections；Public 只保留公开表达与公开资产。

### 8.2 L4 Public Candidates & Drafts

- 候选清单（`00_Inbox/Candidates/`）与 `review_status` ∈ {`candidate`, `draft`, `review`} 的记录：未获批准，**不可导出、不可对外**。
- Transform 允许重组/组合多条 Personal 记录；不得补充未证实事实、不得夸大贡献/成果/荣誉、不得改变角色/作者位次/等级/日期/机构；不确定内容使用 `[待确认：…]` 占位符，approved 前必须消除。
- 无 Personal 来源的公开内容允许存在，但 `verification_note` 必须说明事实核验依据并经用户确认。

### 8.3 L5 Public Archive

- 记录 `review_status`: `candidate` / `draft` / `review` / `approved` / `withdrawn` / `archived`；`approved` 仅由 Review 工作流在用户明确批准后写入。
- `withdrawn` / `archived` 记录保留历史；`withdrawn` 不可导出，重新启用需重新 Review 批准；`archived` 为终态。
- 外部发布状态由记录内 `publications[]`（`target`、`status`: `exported` / `published` / `withdrawn`、`url`、`published_at`、`withdrawn_at`、`note`）独立管理；事件追加 `PUBLISH_LOG.md`。
- 类型扩展：`PUBLIC_TYPES.yaml` 状态 `proposed`（提案文件，不在注册表）→ `approved`（已批准未启用，不得用于记录）→ `active`（正式启用）→ `deprecated`（停止新增）；未经用户明确同意，Agent 不得修改类型注册表、Public Schema 或模板。

### 8.4 L6 External Outputs / Exports

- Export 仅使用 `review_status: approved` 的 Public 记录，输出到 `<Public 根>/03_Exports/<场景目录>/<YYYYMMDD>-<slug>.md`，front matter 记录 `export_target`、`source_public_records`、`export_params`；导出内容可追溯至 pub-ID，不添加新事实、不残留占位符、不含私有信息。
- 第一版只定义输出规范与基本模板（`templates/PUBLIC_EXPORT_TEMPLATE.md`），不实现复杂网页构建系统、不部署网站、不推送 GitHub、不创建公开仓库、不上传外部服务。
- 用户要求"直接发布" → 说明 Skill 只交付本地导出文件，外部发布由用户本人执行；用户告知发布完成后可按规则登记 `publications[].status: published`。

### 8.5 与旧版 Portfolio Generator / `Personal_Archive/05_Exports/` 的关系

- 旧版 Portfolio Generator（Select → Transform → Export 到 `Personal_Archive/05_Exports/` 三文件 → Review）已升级为 Public Archive Manager。
- Personal `05_Exports/` 保留为旧版导出草稿目录（legacy 兼容，不删除已有文件）；新的公开管理与导出一律使用 `Public_Archive/` 工作区与 `<Public 根>/03_Exports/`。

### 8.6 校验与权限

- 写路径白名单与确认级别见 `core/PERMISSIONS.md`（Public 工作区独立白名单；对 Personal 只读）。
- Public 校验项 PV-01 ~ PV-21 见 `shared/VALIDATION_RULES.md` §2.3 与 `modules/public-archive-manager/WORKFLOWS.md` §7。
