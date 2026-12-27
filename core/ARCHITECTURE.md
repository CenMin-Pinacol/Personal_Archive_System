# 架构（Architecture）

本文件定义 Personal Archive System 的整体结构、四层对象、信息生命周期与模块关系。其他规则文件均以此为基础。

## 1. 对象层次：四层核心对象 + 下游公开层（必须严格区分）

| 层 | 内容 | 存放位置 | 修改权限 / 状态 |
|---|---|---|---|
| L1 Skill / System Rules | 通用能力、规则、工作流程 | 本 Skill 目录（`SKILL.md`、`core/`、`shared/`、`modules/`、`templates/`、`tests/`） | 仅 Skill 维护者；运行时 Agent 只读，不向 Skill 目录写入任何用户数据 |
| L2 User Configuration | 用户个人配置：模块开关、隐私默认值、分类与字段扩展（Schema） | `<档案根目录>/06_System/CONFIG.yaml`、`06_System/SCHEMA.yaml` | 经用户确认后由 Agent 修改 |
| L3 Private Personal Archive | 用户私人档案数据：原始输入、草稿、正式记录、证据、历史、日志、索引 | `<档案根目录>/00_Inbox/`、`01_Records/`、`02_Reflections/`、`03_Evidence/`、`04_Archive_History/`、`06_System/CHANGELOG.md`、`06_System/INDEX.md` | 按 `core/PERMISSIONS.md` |
| L4 Generated Outputs（导出草稿） | 从档案派生的未审核草稿：简历、个人陈述、作品集内容等 | `<档案根目录>/05_Exports/` | 仅 Portfolio Generator 写入导出草稿 |
| L5 Public Portfolio Repository | 经过筛选（Select）、转换（Transform）和人工审核（Review）的公开信息副本 | 规划目录名 `Public_Archive/`（与 `Personal_Archive/` 同级，尚未构筑） | **尚未构筑**；只有 L4 草稿经用户审核并明确授权后才可形成 L5 副本 |
| L6 Academic Portfolio / Other Outputs | 基于 L5 公开副本的最终展示与输出（学术作品集、个人主页等） | 待后续阶段定义 | **尚未构筑**；仅消费 L5 |

隔离规则：
1. Skill 不得包含特定用户的个人数据、个人经历或个人偏好。
2. 用户配置不能覆盖系统级安全边界（见 `core/PERMISSIONS.md` 第 5 节与 `shared/PRIVACY.md`）。
3. 单次任务参数（导出范围、排序偏好等）只作用于该次任务，不得写入 L1 或 L2。
4. L4 只来源于 L3 中 `visibility: public_candidate` 的记录，且只是未审核草稿；发布需用户另行明确授权。
5. L5/L6 尚未构筑：当前阶段任何工作流不得创建、写入 L5/L6 或执行发布；L5 的规则（目标架构）见第 8 节。
6. 信息治理是所有工作流的横切前置：Source Authorization → Restriction Evaluation → Sensitivity Assessment → Claim / Basis & Verification / Conflict Detection（见 `shared/INFORMATION_GOVERNANCE.md`）。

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
│   ├── DATA_MODEL.md               三层数据模型、Core Schema、草稿结构
│   ├── RECORD_TYPES.md             9 种记录类型 + other：扩展字段、前缀、目录
│   ├── SOURCE_AND_EVIDENCE.md      Source 与 Evidence 的区分与追溯
│   ├── INFORMATION_GOVERNANCE.md   信息治理：basis/verification、来源权限、敏感等级、冲突
│   ├── PRIVACY.md                  隐私等级与导出/发布规则
│   └── VALIDATION_RULES.md         校验项 V-01 ~ V-20、IG、P2 与报告格式
├── modules/
│   ├── personal-archive-manager/            核心模块（始终可用）
│   │   ├── MODULE.md
│   │   └── WORKFLOWS.md            Initialize / Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive / 日常操作路由 §7 / Backup §8
│   └── public-archive-manager/        可选模块（默认禁用）
│       ├── MODULE.md
│       └── WORKFLOWS.md            Select / Transform / Export / Review
├── templates/
│   ├── RECORD_TEMPLATE.md          通用记录模板
│   ├── PROJECT_TEMPLATE.md         项目记录模板
│   ├── AWARD_TEMPLATE.md           奖项记录模板
│   ├── REFLECTION_TEMPLATE.md      反思记录模板
│   ├── ACADEMIC_RECORD_TEMPLATE.md 学业记录模板（academic_record）
│   ├── CONFIG_TEMPLATE.yaml        初始化用 CONFIG.yaml 模板
│   └── SCHEMA_TEMPLATE.yaml        初始化用 SCHEMA.yaml 模板
└── tests/
    ├── BOUNDARY_TESTS.md
    ├── DATA_INTEGRITY_TESTS.md
    ├── PRIVACY_TESTS.md
    ├── WORKFLOW_TESTS.md
    ├── INFORMATION_GOVERNANCE_TESTS.md  信息治理测试（IG）
    ├── PHASE_2_TESTS.md                  Phase 2 测试（P2-T）
    └── TEST_REPORT.md                   实际测试执行结果
```

## 3. 用户档案目录结构（Initialize 的目标结构）

根目录由用户指定；Skill 只在该根目录内创建和维护文件，不向根目录之外写入。（L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 不在此目录结构内：它们独立于私有档案，且尚未构筑，见第 8 节。）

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
| `05_Exports/` | 公开内容导出草稿（仅 Portfolio Generator 写入） | `Resumes/`、`Statements/`、`Portfolios/` |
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
├── 05_Exports/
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
| `05_Exports/` | 公开内容导出草稿 | 仅 Portfolio Generator 写入 |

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

- **Archive Manager（核心模块，始终可用）**：Initialize、Intake、Review、Conversion、Maintain、Retrieve、Validate，以及 Proactive 主动建议。
- **Portfolio Generator（可选模块，默认禁用）**：Select、Transform、Export、Review。
- 依赖方向：Portfolio Generator 依赖共享规则（`shared/`）并只读 Archive Manager 的正式记录；**Archive Manager 不依赖 Portfolio Generator**。未启用 Generator 时，Archive Manager 全部功能正常。
- 启用方式：`06_System/CONFIG.yaml` 中 `modules.portfolio_generator.enabled: true`（修改配置需用户确认）。

数据流：
```text
Intake  : 授权来源/用户输入 → [治理闸门] → 00_Inbox/Raw(/Evidence) 最小化快照 → 00_Inbox/Drafts + INTAKE_LOG（claims/conflicts/uncertainties）
Review  : 草稿 → 用户 接受 / 修改 / 拒绝 / 暂缓 → draft_status（accepted 尚不写正式档案）
Conversion: accepted 草稿 → Preflight → Conversion Plan → 用户确认 → 正式记录（分配 ID、关系回填、draft → archived + converted_to）+ CHANGELOG + INDEX → Integrity Check
Retrieve: 查询 → INDEX（仅导航）→ 正式记录（事实依据）→ 结果 + 来源/证据溯源（引用前过 quote 权限检查）
Generate: 正式记录（仅 public_candidate + S0 + quote/export 允许）→ Select → Transform → Export（05_Exports/ 草稿）→ Review → 用户审核 + 明确授权 →（目标架构，尚未构筑）Public Portfolio Repository（L5）→ Academic Portfolio / Other Outputs（L6）
```

## 6. 历史版本机制（轻量级）

| 机制 | 位置 | 用途 |
|---|---|---|
| CHANGELOG | `06_System/CHANGELOG.md` | 所有正式变更（新增、修改、合并、归档、删除、配置/Schema 变更）的追加式日志，含前后差异 |
| 修订 | `04_Archive_History/Revisions/` | 重要修改前保存的单文件旧版本：`<record-id>__<YYYYMMDD-HHMMSS>.md` |
| 快照 | `04_Archive_History/Snapshots/` | 删除 / 合并前的完整副本：`<record-id>__<YYYYMMDD-HHMMSS>.snapshot.md` |

原则：普通修改不复制整个档案；不引入数据库或版本管理服务；历史记录不能因修改正式记录而丢失。"重要修改"的判定见 `modules/personal-archive-manager/WORKFLOWS.md`（Maintain）。

## 7. 配置与 Schema

- `06_System/CONFIG.yaml`：用户偏好、模块开关与可选治理配置（`sources.persistent`、`source_restrictions`、`sensitivity_exceptions`、`proactive.declined_topics`）；缺失时使用安全默认（隐私默认 `private`、Generator 禁用）。
- `06_System/SCHEMA.yaml`：字段、类型、枚举与自定义扩展声明（含 `academic_record`、`claims`/`sensitivity` 等新枚举）；修改需用户确认；旧档案 SCHEMA（v0.2）可继续使用（缺失的新枚举回退 Skill 内置定义）。
- 二者随档案保存于 `06_System/`，属于 L2，Agent 不得把某个具体用户的配置写回 Skill 目录。
- 归档配置不含任何可降低权限要求或隐私规则的开关（见 `core/PERMISSIONS.md` 第 5 节）。

## 8. 下游公开层：Public Portfolio Repository 与 Academic Portfolio / Other Outputs（目标架构，尚未构筑）

本 Skill 的目标逻辑包含两级下游公开层（对应 `SKILL.md` 对象层次表 L5、L6）。**当前阶段两层均尚未构筑**：Agent 不得创建其目录/仓库、写入其中或执行任何发布动作。本节仅固定目标架构的定义与边界，供后续阶段实现时遵守。

### L5 Public Portfolio Repository（公开作品集仓库）

- **定义**：保存"经过筛选、转换和人工审核的公开信息副本"的公开仓库；独立于 Private Personal Archive，不包含任何非公开数据。
- **准入条件（全部满足）**：
  1. Portfolio Generator 已启用（`CONFIG.yaml` 中 `modules.portfolio_generator.enabled: true`）；
  2. 来源仅为 L4 导出草稿（`05_Exports/`）中已经 Select → Transform → Review 的内容；
  3. 用户已完成 Review 并**明确授权**发布该具体内容。
- **内容边界**：只保存审核通过的公开副本；`private` / `restricted` 记录及其派生描述永远不得进入；未审核草稿、审核清单不进入。
- **关系规则**：单向（L3 → L4 → L5）。公开仓库不得反向修改私有档案；对私有记录的后续修改不自动同步到 L5。
- **规划目录命名**：未来若以本地工作区形态构筑 L5，命名约定为与私有档案 `Personal_Archive/` 同级的 `Public_Archive/`（下划线分隔）；名称仅作约定，当前不得创建。
- **当前阶段**：尚未构筑，无对应目录/路径（规划命名 `Public_Archive/`）；写入 L5 不属于现有写路径白名单。

### L6 Academic Portfolio / Other Outputs（学术作品集 / 其他输出）

- **定义**：基于 L5 公开副本构建的最终展示输出（如学术作品集、个人主页、简历展示页等）。
- **输入**：仅来自 L5 Public Portfolio Repository。
- **当前阶段**：尚未构筑；不开发、不部署、不生成任何具体站点或输出。

### 当前阶段执行约束（L5/L6 尚未构筑期间）

- 导出链路终止于 `05_Exports/<category>/` 的草稿、source-map 与 review 文件；Review 通过后仅在 review 文件中记录授权状态。
- 不创建公开仓库目录，不创建 GitHub 仓库，不开发/部署网站，不上传外部服务。
- 用户要求"直接发布" → 说明 L5/L6 尚未构筑、当前阶段不执行发布，仅交付已审核导出草稿。
