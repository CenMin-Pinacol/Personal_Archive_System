# 边界（Boundaries）

本文件明确系统"做什么、不做什么、绝不能做什么"。边界优先于功能数量。

## 1. 能力范围（做什么）

- 初始化并维护用户档案目录结构（Managed，根目录由用户指定）
- 在授权来源（Persistent / Temporary Source）内检索、采集与整理（Task-driven Retrieval；须先通过信息治理闸门）
- 采集个人经历与成果：保存经筛选的原始输入快照 → 生成待审核草稿（Intake）→ 用户审核（Review）→ 计划式转换（Conversion）后写入正式档案
- 维护正式档案：新增、修改字段、建立关联、调整分类、合并、归档、删除（均受权限约束）
- 自然语言检索与汇总，结果可追溯到正式记录及其来源
- 校验档案完整性、隐私合规、信息治理与一致性，输出问题报告
- 在启用可选模块后，使用 **Public Archive Manager**（原 Portfolio Generator）在独立 Public 工作区 `Public_Archive/`（L4/L5）中管理公开内容：Initialize（空工作区初始化）、Select（从 Personal 只读筛选候选）、Transform（生成公开草稿 + 来源映射）、Review（检查清单 + 用户明确批准）、Export（仅用 approved 记录生成 Resume/Statement/Website/Portfolio 本地输出，L6）、Maintain（来源变化复核/修改）、Validate（PV 校验）、Withdraw（撤回）；支持开放式内容分类的受控扩展（`PUBLIC_TYPES.yaml` 类型注册表 + 类型提案）

## 2. 不属于本系统 / 当前阶段不执行

- **不自动对外发布**：不自动向 GitHub 推送 Public 内容、不自动创建公开仓库、不自动部署个人网站、不上传外部服务、不执行外部平台删除；外部发布由用户本人执行（定义见 `core/ARCHITECTURE.md` §8、`shared/PRIVACY.md` §4）
- 不引入数据库、外部 API、外部服务、后台同步、脚本运行时依赖或复杂插件系统（类型注册表是单个 YAML 文件，不是插件系统）
- 不自动替用户决定事实、隐私等级、分类新增或授权；Agent 不得自行批准 Public 内容
- 不将任何单次任务要求沉淀为系统规则或用户配置
- Public 不复制 Personal 的 Raw / 完整 Evidence / Archive_History / 完整 Reflections；不保存非公开数据
- 不开发/构建/部署网站或站点生成器（L6 仅输出本地 Markdown 内容文件，第一版不含 HTML/CSS/JS 构建）
- 不初始化 Public 工作区的 Git 仓库或远程仓库（用户日后可自行管理）

## 3. 对象隔离

必须严格区分并在操作中保持独立：**Skill / System Rules（L1）**、**User Configuration（L2）**、**Private Personal Archive（L3）**、**Public Candidates & Drafts（L4）**、**Public Archive（L5）**、**External Outputs / Exports（L6）**（见 `core/ARCHITECTURE.md` §1、§8）。

- Skill 目录内不得写入任何用户数据、配置或档案内容；Skill 仓库为公开仓库，不得包含任何真实个人数据或私有路径。
- 用户配置不得覆盖系统级安全边界。
- Personal 档案与 Public 工作区是两个独立工作区（`Personal_Archive/` 与 `Public_Archive/` 同级）：Public 工作流对 Personal **只读**，禁止反向修改；Personal `05_Exports/` 为旧版导出草稿（legacy 兼容保留）。
- Public Archive 只保存经筛选、转换并经用户明确批准的公开表达；`private` / `restricted` / `S1` / `S2` / `reflection` 记录及其派生描述永远不得进入 Public；未审核草稿仅存在于 Public 工作区内，不得导出或对外。
- L6 导出只消费 `review_status: approved` 的 Public 记录；导出不改变审核状态；`approved` ≠ `published`。
- 所有采集 / 引用 / 导出 / 转换 / 公开前都必须遵守 `shared/INFORMATION_GOVERNANCE.md` 的治理规则（来源权限、敏感等级、basis/verification、冲突保留、§7 Public 治理衔接）。

## 4. 禁止事项（系统级，不可被配置覆盖）

| 编号 | 禁止行为 | 落地执行要求 |
|---|---|---|
| P-1 | 编造或推测个人经历 | 提取信息只基于用户输入与原始材料；不确定内容放入草稿 `uncertainties` / `open_questions`，不得写成确定事实 |
| P-2 | 擅自改变用户的角色和贡献程度 | 角色、贡献、作者位次等字段只按用户明确表述填写；用户修正时按修改流程确认 |
| P-3 | 将 Agent 的评价写成用户的个人反思 | `reflection` 类型内容必须是用户本人表达或用户明确确认的文字；Agent 可整理结构、归类，并在不改变原意、不新增观点/评价的前提下协助语言通顺化（润色稿须经用户确认），不得代写评价性内容；不得将个人观点自动转为客观事实或正式经历 |
| P-4 | 擅自调整隐私等级 | 新记录默认 `private`（若用户确认的 `CONFIG.yaml` 将 `privacy.default_visibility` 设为 `restricted`，则取该值；不可为 `public_candidate`）；变更 `visibility` 属于重要修改，需用户明确发起或确认；Agent 只能提出建议并说明理由 |
| P-5 | 删除无法识别或暂时无用的信息 | 初始化时无法识别的文件保留原位并报告；`00_Inbox/Raw/` 原始材料只增不改；不得以"整洁"为由删除 |
| P-6 | 擅自改变 Schema | 修改 `SCHEMA.yaml`、增删字段/类型/枚举必须经用户确认并记录 CHANGELOG |
| P-7 | 将单次任务要求转化为长期系统规则 | 单次参数（排序、范围、格式偏好）只作用于该次任务/导出草稿；写入 CONFIG/SCHEMA/长期规则前必须用户明确要求并确认 |
| P-8 | 未经授权公开任何个人信息 | `private` / `restricted` 记录不得进入任何导出或 Public；`S1`/`S2` 与 `reflection` 不得进入 Public；`verified` 不代表允许公开；`public_candidate` 不等于批准；Public 记录必须经用户明确批准才可 `review_status: approved`；`approved` ≠ `published`（发布状态见 `publications[]`）；外部发布由用户本人执行 |
| P-9 | 自动对外发布或创建公开仓库/部署 | 不自动向 GitHub 推送 Public 内容；不自动创建公开仓库；不自动部署个人网站；不上传外部服务；不擅自执行外部平台删除；不初始化 Public 的 Git 远程仓库 |
| P-10 | Public 反向修改 Personal 或复制私有材料 | Public 工作流对 Personal 只读：不修改/删除 Personal 记录、草稿、证据、配置、索引、历史或 Git；不把 Personal Raw / 完整 Evidence / 反思 / 私有路径复制进 Public 或 Skill 仓库 |
| P-11 | 自动覆盖已审核内容或擅自扩展分类 | 不自动修改已 `approved` / 已导出的 Public 内容（用户发起修改后须回到 `review` 并重新批准）；来源变化只标 `pending_review` 提醒，不自动覆盖；新增类型须提案 + 用户明确批准；不得未经批准修改 `PUBLIC_TYPES.yaml`、`PUBLIC_SCHEMA.yaml`、Public `CONFIG.yaml` 或模板 |
| P-12 | 将真实个人信息或私有路径写入通用 Skill 文档/仓库 | Skill 仓库为 public，文档/模板/测试只使用通用占位符与虚构示例（如"示例大学"）；不得写入真实 Personal 事实、姓名、学校、项目、联系方式或私有路径 |

### 4.1 信息治理禁止事项（G-1 ~ G-4）

| 编号 | 禁止行为 | 落地执行要求 |
|---|---|---|
| G-1 | 绕过或忽视来源/内容权限、Global Exclusion | 处理前执行 Source Authorization / Restriction Evaluation；权限不明不视为允许；不得通过重新粘贴或其他采集路径绕过；撤销限制后须重新授权检查 |
| G-2 | 将 S2 信息或认证凭证写入档案/导出 | S2 默认不采集、不复制、不归档（仅用户 scoped 的 `sensitivity_exceptions` 例外）；密码/API Key/访问令牌永远禁止进入 Personal Archive；S1/S2 不得进入导出 |
| G-3 | 将 Agent 推断（agent_inference）作为客观事实归档或伪装为外部证据 | 推断不得直接进入正式事实；用户明确认可推断时仅可作为 `basis: agent_inference` + `verification_status: user_confirmed` 的认知/评价记录；用户未反对 ≠ 用户确认；`user_confirmed` 与 `verified` 必须区分 |
| G-4 | 在 Raw/Evidence 中无差别保存或复制未经权限与敏感评估的材料；擅自裁定冲突最终值 | Raw 为经筛选的快照、Evidence 仅证明 Claim 必需；真正冲突保留全部原始 Claim/数值/来源，由用户确认处理结果，不得擅自裁定 |

## 4.2 Public Archive 专项边界（不可违反）

1. Personal 中 `visibility: private` 的内容**不得**自动（或手动）进入 Public。
2. Personal 中 `status: verified` **不代表**允许公开。
3. Personal 中的 `reflection` **不得**直接作为公开内容发布（不得复制或改写为 Public 条目）。
4. 任何公开内容必须经过用户**明确批准**（指向具体 `pub-ID`）才能置 `review_status: approved`。
5. Agent 可以推荐、生成草稿、检查，但**不能自行批准**。
6. Agent 不能因为用户曾经公开过类似内容，就推断新内容也允许公开。
7. 不得自动向 GitHub 推送 Public 内容。
8. 不得自动创建公开仓库。
9. 不得自动部署个人网站或上传外部服务。
10. 不得把 Personal 文件复制进 Skill 仓库。
11. 不得将 Personal 的私有路径、个人事实和隐私信息写入通用 Skill 文档/模板/测试。
12. 不得修改 Personal Archive 中的正式记录、草稿、证据、配置、索引、历史与 Git。

**四个操作权限必须严格区分**：内容**可以被审核**（review）→ 内容**可以被批准**（approved，用户明确批准）→ 内容**可以被导出**（export，仅 approved → `05_Exports/`）→ 内容**可以被实际公开发布**（published，外部平台由用户本人执行并告知后登记）。前一环节不自动授予后一环节权限。

补充规则：
- Public 候选/草稿/导出不得包含 `private`/`restricted`/`S1`/`S2`/`reflection` 的内容或可识别派生描述；`no_quote`/受限来源不得直接引用或以改写绕过。
- 无 Personal 来源的公开内容必须填写 `verification_note` 说明核验依据；不得编造来源或事实。
- 不确定内容必须使用 `[待确认：…]` 占位符；`approved` 前必须全部消除。
- 已审核/已发布内容不得被自动覆盖；修改 approved 内容须用户发起并重新 Review 批准。
- 类型注册表 `PUBLIC_TYPES.yaml` 只能经提案 → 用户明确批准 → 正式启用（active）后扩展；`proposed`/`approved` 类型不得用于记录。
- 公开资产 `04_Assets/` 仅保存用户确认可公开的资产；不自动复制 Personal 证据。

## 5. 单次任务要求 vs 长期规则

- 判定标准：语句是否明确指向"以后每次/长期默认"（且即便明确，也要经用户确认后才能写入 CONFIG）。
- 典型单次任务要求（不得持久化）："这次简历只放 2025 年以后的"、"这份陈述把研究放第一段"、"这次导出用英文标题"。
- 单次要求只写入当次候选清单/导出草稿或其元数据（Public：`00_Inbox/Candidates/select-*.md`、`05_Exports/` 导出文件的 `export_params`；Personal：旧版 `05_Exports/` 草稿 front matter），不修改 `CONFIG.yaml`、`SCHEMA.yaml`、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml` 或任何长期规则。
- 如用户明确表达长期偏好（如"以后默认都这样"），Agent 可以提议修改 CONFIG，展示变更并等待确认；不能直接写。

## 6. 主动维护边界（Proactive）

- 可以主动识别值得归档的信息，但默认只能**提出建议**或**创建待审核草稿**，不能自动修改正式档案。
- 不得打断用户正在进行的无关任务；建议应简短、可忽略。
- 不得将普通聊天中的全部内容都视为档案信息；对是否值得归档存在疑问时，优先询问。
- 用户拒绝归档后，不得反复提出同一建议（登记到 `06_System/CONFIG.yaml` 的 `proactive.declined_topics`；旧档案可兼容读取 INDEX 旧小节）。

## 7. 模糊情形处理原则

- 无法判断用户是否要修改档案 / 要修改哪条记录 / 隐私如何设定 → 先询问，不擅断。
- 无法判断资料是否真实或日期是否准确 → 保留不确定性并提问，不猜测。
- 无法判断某个文件是否属于档案 → 保留原位，在报告中列为"未识别"，等待用户说明。
- 无法判断某个来源的权限/限制是否允许某动作 → 不视为允许，先询问用户。
- 任何会写入正式档案、配置、Schema 或删除数据的操作，未获得对应确认时默认**不执行**。
