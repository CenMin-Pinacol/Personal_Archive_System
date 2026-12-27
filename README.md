# Personal Archive System

面向个人长期档案管理的通用 Skill：用 Markdown + YAML 纯文件持续收集、整理、维护、检索个人经历与成果，并支持在授权范围内把经过审核的信息转换为公开材料草稿。

- Skill 名称：`Personal_Archive_System`
- 版本：**0.4.3**（2026-12-28）
- 适用 Agent：跨平台通用（纯 Markdown 规则文件，无脚本、无数据库、无外部依赖）
- 仓库：[CenMin-Pinacol/Personal_Archive_System](https://github.com/CenMin-Pinacol/Personal_Archive_System)（public）
- 更新记录：[CHANGELOG.md](CHANGELOG.md)
- 安装说明：[INSTALL.md](INSTALL.md)

## 它解决什么问题

- 个人经历、成果、证明材料散落各处，难以长期积累、追溯和检索。
- 简历 / 个人陈述 / 个人主页每次都要重新整理素材，且容易在改写中失真。
- 公开内容与私人信息混在一起，授权与隐私边界不清。
- 把长期档案交给 Agent 维护时，需要明确"谁能改、何时确认、怎么回滚"。

本 Skill 的核心不是简历生成，而是建立一套长期积累、可追溯、可检索、可维护的个人信息管理系统。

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

**Portfolio Generator（可选模块，默认禁用）**

Select → Transform → Export → Review：只读取 `visibility: public_candidate`、`status: verified`、`sensitivity: S0` 且来源 `quote`/`export` 允许的记录生成公开内容草稿，逐条映射来源（source-map），草稿标记 `draft_unreviewed`；`public_candidate` 不等于发布授权。

## 它不做什么

- 不发布任何公开内容（不建仓库、不发网站、不上传外部服务）；发布由用户本人决定并执行。
- 不编造或推测个人经历、不改变用户角色与贡献、不代写用户反思、不擅自调整隐私等级。
- 不绕过来源/内容权限与 Global Exclusion；S2 高度敏感信息默认不采集、不复制、不归档；认证凭证（密码 / API Key / 令牌）永远禁止入档；`agent_inference` 不得作为客观事实归档。
- 不引入数据库、外部 API、后台服务或脚本依赖；不替用户决定事实、隐私与授权。
- 不把单次任务要求写入长期配置或 Schema。

## 对象层次（目标架构）

```text
L1 Skill / System Rules          本仓库（只读，不存放用户数据）
        ↓
L2 User Configuration            Personal_Archive/06_System/{CONFIG.yaml, SCHEMA.yaml}
        ↓
L3 Private Personal Archive      Personal_Archive/（原始材料、正式记录、证据、历史）
        ↓
L4 Generated Outputs             05_Exports/（未审核导出草稿）
        ↓  仅在启用 Generator、Review 通过且用户明确授权后（目标架构）
L5 Public Portfolio Repository   经筛选、转换和人工审核的公开信息副本【尚未构筑；规划目录名 Public_Archive/】
        ↓
L6 Academic Portfolio / Other Outputs   学术作品集 / 其他输出【尚未构筑】
```

- 四层核心对象（L1 ~ L4）已构建；L5、L6 已在规则中定义但**尚未构筑**——当前阶段不创建、不写入、不发布。
- **工作区命名约定**：私有档案工作区 `Personal_Archive/`；未来公开工作区（L5）规划命名为 `Public_Archive/`（下划线分隔，与 `Personal_Archive/` 同级）；当前不创建公开目录。

## 档案工作区结构（Personal_Archive/）

```text
Personal_Archive/
├── 00_Inbox/           Raw/（经筛选的最小化原始输入快照，只增不改）、Drafts/（待审核草稿，6 态 draft_status）
├── 01_Records/         Education/ Research/ Projects/ Activities/ Awards/ Publications/ Academic_Records/ Other/
├── 02_Reflections/     reflection 类型正式记录
├── 03_Evidence/        Certificates/ Reports/ Publications/ Other/
├── 04_Archive_History/ Revisions/、Snapshots/
├── 05_Exports/         Resumes/ Statements/ Portfolios/（导出草稿）
└── 06_System/          CONFIG.yaml、SCHEMA.yaml、CHANGELOG.md、INDEX.md（+ 可选 INTAKE_LOG.md）
```

命名规范：一级目录 `编号_首字母大写的英文名`（`00` ~ `06` 按信息流编号），二级子目录首字母大写、不带编号（见 `core/ARCHITECTURE.md` §3.1）。

## 核心原则（摘要）

1. 边界优先于功能数量；2. 简单优先于复杂；3. 通用性优先于个人定制；4. 事实优先于表达；5. 可追溯优先于自动整理；6. 用户控制优先于 Agent 自主性；7. 模块独立；8. 配置与规则分离；9. 第一版以可靠、可理解、可维护为先。

- **隐私三级**：`private`（默认）/ `restricted` / `public_candidate`。`private`、`restricted` 永不进入任何导出；`public_candidate` 仅表示可进入候选集。
- **敏感三级（与隐私正交）**：`S0` normal / `S1` restricted / `S2` highly_sensitive；S2 默认不采集不归档；认证凭证永远禁止入档；S1/S2 不得进入导出。
- **依据与核验（针对具体事实 Claim，两个独立维度）**：`basis`（primary_source / user_statement / multiple_sources / agent_inference）与 `verification_status`（verified / user_confirmed / pending / conflicted）。
- **确认分级**：允许（读取、保存经筛选的原始输入、建草稿、检索等）→ 展示变更并确认（修改正式档案 / Conversion Plan）→ 需要确认（CONFIG / SCHEMA）→ 明确确认（合并 / 删除）→ 明确授权（发布 / L5）。
- **可追溯**：原始输入保留经筛选的最小化快照；正式记录保留 `sources` / `evidence` / `claims`；修改保留 `Revisions`、删除/合并保留 `Snapshots`、全部变更记 `CHANGELOG.md`（含 Draft→Formal 映射 `draft:`；草稿 `converted_to` 同步记录）。

## 快速开始

1. 阅读 [INSTALL.md](INSTALL.md)，将 `Personal_Archive_System/` 放到 Agent 的 skill 目录（或直接把本文件夹交给任何 Agent 按 `SKILL.md` 执行）。
2. 初始化独立档案工作区（建议与 Skill 同级：`Personal_Archive/`），并运行 Validate。
3. 用自然语言开始采集，例如：
   - "使用 Personal_Archive_System 初始化档案，根目录为 `Personal_Archive/`"
   - "帮我记录这段经历：……"（先 Intake 生成草稿 → 你审核接受 → Conversion Plan 确认后才写入正式档案）
   - "查找我 2025 年的所有科研经历与相关证明材料"
   - "检查一下我的档案有没有问题"
4. 需要公开材料时，先确认启用 Portfolio Generator，再生成导出草稿并完成审核（Review）；发布由你本人执行。

## 目录导航

| 路径 | 内容 |
|---|---|
| [`SKILL.md`](SKILL.md) | 入口：触发、会话启动流程、任务路由、红线摘要 |
| [`core/`](core/) | 系统规则：架构（对象层次 / 目录结构 / 生命周期 / §8 下游公开层）、边界与禁止事项、实施原则、权限与写路径白名单 |
| [`shared/`](shared/) | 共享规范：数据模型、记录类型、来源与证据、信息治理（INFORMATION_GOVERNANCE）、隐私、校验规则（V / IG / P2） |
| [`modules/personal-archive-manager/`](modules/personal-archive-manager/) | 核心模块：`MODULE.md` + `WORKFLOWS.md`（Initialize / Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive） |
| [`modules/public-archive-manager/`](modules/public-archive-manager/) | 可选模块：`MODULE.md` + `WORKFLOWS.md`（Select / Transform / Export / Review + §6 下游层衔接） |
| [`templates/`](templates/) | 记录模板（通用 / 项目 / 奖项 / 反思 / 学业 `ACADEMIC_RECORD_TEMPLATE.md`）与系统模板（CONFIG / SCHEMA） |
| [`tests/`](tests/) | 测试规范（边界 / 数据完整性 / 隐私 / 工作流 / 信息治理 / Phase 2 / 日常维护）与测试报告 |

## 已知限制 / 尚未构筑

- **Public Portfolio Repository（L5）** 与 **Academic Portfolio / Other Outputs（L6）**：目标架构已定义，尚未构筑（无对应目录 / 路径 / 写入机制）；未来若以本地工作区形态构筑 L5，规划目录名为 `Public_Archive/`（与 `Personal_Archive/` 同级，当前不创建）。
- User Configuration 暂未提供显式的"路径"与"输出偏好"配置节（路径由标准目录结构 + `SCHEMA.yaml` 目录映射管理；输出偏好仅导出类别，单次导出参数不持久化）。
- 暂无独立"关系索引"文件（关系存于各记录 `relations` 字段 + `INDEX.md` 导航）。
- 第一版不含自动化脚本 / 数据库 / 外部服务；行为由 Agent 按规则执行。
- v0.3 / v0.4 新增的 IG / P2 / 日常维护测试规范尚未在沙盒中执行；`tests/TEST_REPORT.md` 为 v0.2 基线历史报告。
- 部分行为级测试为规则级覆盖，详见 `tests/TEST_REPORT.md` §6。

## 许可

暂未声明开源许可证（默认保留所有权利）；如需复用请先联系仓库作者。
