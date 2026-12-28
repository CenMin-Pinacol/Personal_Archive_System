# Install — 跨平台安装说明

`Personal_Archive_System` 是一个纯 Markdown + YAML 的 Skill 文件夹：`SKILL.md`（frontmatter 仅 `name` + `description`）+ `core/`、`shared/`、`modules/`、`templates/`、`tests/`。没有运行时依赖、运行时脚本、数据库或外部 API；由 Agent 按规则直接读写文件（`tests/` 中的文档检查脚本仅为开发期可选工具，只用 Python 标准库，不是运行时依赖）。

## 1. 安装前检查

- [ ] `SKILL.md` 可读；frontmatter 含 `name: Personal_Archive_System` 与非空 `description`。
- [ ] 整个 `Personal_Archive_System/` 目录保持完整（规则文件使用相对路径，从 `SKILL.md` 所在目录解析）。
- [ ] **个人档案工作区位于 Skill 目录之外**（独立目录，建议命名 `Personal_Archive/`）；Skill 目录内不得存放任何用户数据或档案运行时目录。
- [ ] 不要把 `Personal_Archive/` 放进本仓库，也不要把它复制进 Skill 安装副本。
- [ ] 命名约定：私有档案工作区为 `Personal_Archive/`；公开工作区为 `Public_Archive/`（与 `Personal_Archive/` 同级，独立目录、独立 `04_System/`；由 Public Archive Manager 的 Initialize 创建，不放在 Skill 目录或本仓库内）。

## 2. 平台与安装位置

将整个 `Personal_Archive_System/` 目录放入目标 Agent 的 skill 根目录：

| 平台 / 约定 | 项目级（推荐） | 用户级 | 状态 |
|---|---|---|---|
| 共享约定（`.agents`） | `<workspace>/.agents/skills/Personal_Archive_System/` | `~/.agents/skills/Personal_Archive_System/` | 按通用 Agent Skills 约定编写，未在某平台验证 |
| Claude Code | `<workspace>/.claude/skills/Personal_Archive_System/` | `~/.claude/skills/Personal_Archive_System/` | 按 Agent Skills 公开约定编写，未在本机验证 |
| Qoder | `<workspace>/.qoder/skills/Personal_Archive_System/` | `~/.qoder-cn/skills/Personal_Archive_System/` | 未在本机验证 |
| 其他支持 Agent Skills 的 Agent | 以 `<skill-root>/Personal_Archive_System/SKILL.md` 形式放置，根目录查阅对应文档 | — | 通用约定 |

说明：

- 本 Skill 的 `name` 采用首字母大写 + 下划线形式 `Personal_Archive_System`。如果目标平台要求 skill 标识为小写连字符格式，只需修改 `SKILL.md` 的 `name` 与安装目录名，规则文件内容不受影响。
- 也可以不"安装"：直接把本文件夹路径交给任何 Agent，让它从 `SKILL.md` 读取并遵循。
- 不同平台对 "project root" 的定义不同；以**同时包含 Skill 与档案工作区的项目根目录**作为会话 cwd 最稳妥（建议：`<project>/Personal_Archive_System/` 与 `<project>/Personal_Archive/` 同级）。

## 3. 安装方式

本 Skill 不含安装脚本，提供两种手动方式。

### 方式 A：复制（推荐）

把整个 `Personal_Archive_System/` 复制到目标 skill 根目录即可（分发时可去掉 `.git/`）。

### 方式 B：链接（开发期推荐，避免复制漂移）

Windows（PowerShell）：

```powershell
New-Item -ItemType Junction `
  -Path "<workspace>\.agents\skills\Personal_Archive_System" `
  -Target "<repo>\Personal_Archive_System"
```

macOS / Linux：

```bash
ln -s "<repo>/Personal_Archive_System" "<workspace>/.agents/skills/Personal_Archive_System"
```

## 4. 初始化档案工作区

安装好 Skill 后，让 Agent 初始化一个独立的档案工作区（示例：与 Skill 同级的 `Personal_Archive/`）：

1. 告诉 Agent：`使用 Personal_Archive_System 初始化档案，根目录为 <路径>/Personal_Archive`。
2. Agent 按 `modules/personal-archive-manager/WORKFLOWS.md` §1 创建标准目录（`00_Inbox/` … `06_System/`，含 `01_Records/Academic_Records/`）与 `06_System/` 下 4 个文件（`CONFIG.yaml`、`SCHEMA.yaml`、`CHANGELOG.md`、`INDEX.md`；`INTAKE_LOG.md` 在首次 Intake 时按需创建）。
3. 初始化后要求 Agent 执行 Validate，结果应为 `ERROR 0 | WARNING 0 | INFO 0`。
4. 使用约定：任何新信息先进入 `00_Inbox/`（`Raw/` 经筛选的原始输入、`Drafts/` 待审核草稿），经你审核（Review：接受/修改/拒绝/暂缓）后，再经计划式 Conversion（Conversion Plan 需你确认）才写入 `01_Records/` 或 `02_Reflections/`。
5. （可选）需要管理公开内容时：确认启用 Public Archive Manager（在 Personal `06_System/CONFIG.yaml` 中由你确认将 `modules.public_archive_manager.enabled` 设为 `true`），然后让 Agent 初始化 Public 工作区（默认同级 `Public_Archive/`）：
   - 告诉 Agent：`使用 Personal_Archive_System 初始化 Public Archive，Personal 根目录为 <路径>/Personal_Archive，Public 根目录为 <路径>/Public_Archive`。
   - Agent 按 `modules/public-archive-manager/WORKFLOWS.md` §1 创建空工作区（`00_Inbox/{Candidates,Drafts,TypeProposals}`、`01_Records/`、`02_Assets/{Images,Documents}`、`03_Exports/{Resumes,Statements,Website,Portfolios}`、`04_System/{CONFIG.yaml, PUBLIC_SCHEMA.yaml, PUBLIC_TYPES.yaml, PUBLIC_INDEX.md, SOURCE_MAP.yaml, PUBLISH_LOG.md, CHANGELOG.md}`、`README.md`）；**不导入任何个人内容**，不初始化 Git。
   - 之后按 Select → Transform → Review（你明确批准）→ Export 使用；外部发布由你本人执行。运行 Public Validate（PV-01 ~ PV-21）确认结构。
   - 注意：Personal `CONFIG.yaml` 的启用开关为 `false` 时仅允许空工作区 Initialize 与只读 Validate，Select/Transform 等内容流程需先由你确认启用。

## 5. 升级与卸载

- 升级：备份档案工作区 → 用新版本替换 Skill 安装副本（或更新 junction / symlink 目标）→ 阅读 `CHANGELOG.md` → 运行 Validate。若新版本包含目录命名或 Schema 变更，按 CHANGELOG 说明同步档案工作区的 `SCHEMA.yaml`（修改配置 / Schema 前需确认）。
  - 从 v0.2 升级到 v0.3：Skill 规则向后兼容旧档案（旧记录与旧版 `accepted` 草稿不改写也可运行）；如需启用 v0.3 新能力，按 CHANGELOG 0.3.0 的"档案侧可选迁移"说明，经用户确认后增量更新 `CONFIG.yaml`/`SCHEMA.yaml`、重建 INDEX、创建 `Academic_Records/` 与 `INTAKE_LOG.md`（不重写旧记录/旧草稿）。
  - 从 v0.4 升级到 v0.5：Public Archive Manager 模块正式发布；旧 Personal 档案无需强制迁移，模块默认禁用（`modules.public_archive_manager.enabled: false`，启用需用户确认）；如需使用 Public 工作区，按 §4 第 5 步由用户确认启用后初始化空 `Public_Archive/` 工作区（不导入个人内容）。
  - 从 v0.5 升级到 v0.6：Public Archive 治理政策最小增量整合（展示分类、六维准入、生命周期映射、统一审核清单、维护复核建议与工作流引用）；仅规则/文档增量更新，不修改 Schema、类型注册表、模板或既有档案/Public 数据，无需数据迁移；详见 `CHANGELOG.md` 0.6.0。
  - 从 v0.6 升级到 v0.7：Public Archive 工作区目录紧致重编号（`04_Assets/`→`02_Assets/`、`05_Exports/`→`03_Exports/`、`06_System/`→`04_System/`；`00_Inbox/` 与 `01_Records/` 不变）。既有 Public 工作区需经用户确认后按映射重命名目录并同步当前文档路径引用（历史报告/旧日志不追溯改写）；Personal 工作区不需要迁移；详见 `CHANGELOG.md` 0.7.0。
- 卸载：删除 Skill 安装副本 / 链接即可；**不要删除 `Personal_Archive/` 或 `Public_Archive/` 工作区**。

## 6. 验证状态

| 项目 | 状态 | 说明 |
|---|---|---|
| 规则与工作流沙盒测试 | 通过 | `tests/TEST_REPORT.md`：12/12 验收场景通过，V-01 ~ V-20 校验规则全部命中；沙盒数据全为虚构 |
| Public Archive 静态/结构检查 | 通过（见报告） | `tests/PUBLIC_TEST_REPORT.md`：Public 工作区结构/YAML 可解析性、PV 校验夹具、隔离与 Git 边界静态检查；行为级用例见 `tests/PUBLIC_ARCHIVE_TESTS.md`（人工/沙盒执行） |
| Public Archive 端到端沙盒验证 | 完成（独立项目文档） | Stage A–D 沙盒验证与 Stage C 收尾验收完成；正式 Approval/Export/Publish 未执行；验证报告由部署项目维护，不属于本 Skill 仓库 |
| Agent 平台自动发现 | 未验证 | 本仓库按通用 Agent Skills 约定组织；各平台发现方式以其文档为准 |
