---
name: Personal_Archive_System
description: 个人档案系统（Personal Archive System）通用 Skill：以 Markdown + YAML 纯文件管理个人长期档案，支持初始化（Initialize）、采集（Intake）、审核（Review）、计划式转换（Conversion）、维护（Maintain）、检索（Retrieve）、校验（Validate）及日常操作路由（Create 新增 / Update 更新 / Relate 关联 / Reflect 反思）；启用 Portfolio Generator 可选模块后，可将经过授权的 public_candidate 信息转换为简历、个人陈述、作品集等公开内容草稿。当用户提到个人档案、新增经历或成果、补充或修改已有记录、建立记录关联、记录个人反思、审阅或转换草稿、归档个人经历、查询或汇总个人经历、校验档案，或从档案生成简历/个人陈述/作品集草稿时使用。首次使用必须先确认用户的档案根目录。
when_to_use: 用户要求初始化个人档案，新增/修改/关联/记录反思，采集或归档个人经历与成果，审阅或转换草稿，修改/合并/归档/删除档案记录，检索或汇总个人档案，校验档案，或从私人档案生成公开材料草稿时。
---

# Personal Archive System

## 概览

本 Skill 管理用户的长期个人档案：持续收集、整理、维护、检索个人经历与成果，并支持在授权范围内把信息转换为公开展示材料。核心不是简历生成，而是建立一套长期积累、可追溯、可检索、可维护的个人信息管理系统。

响应语言默认跟随用户语言。

## 对象层次：四层核心对象 + 下游公开层（必须严格区分）

| 层 | 内容 | 位置 | 状态 |
|---|---|---|---|
| L1 Skill / System Rules | 通用能力、规则、工作流 | 本 Skill 目录（只读，不存放用户数据） | 已构建 |
| L2 User Configuration | 用户个人配置 | `<档案根目录>/06_System/CONFIG.yaml`、`06_System/SCHEMA.yaml` | 已构建 |
| L3 Private Personal Archive | 用户私人档案数据 | `<档案根目录>/00_Inbox`、`01_Records`、`02_Reflections`、`03_Evidence`、`04_Archive_History` | 已构建 |
| L4 Generated Outputs（导出草稿） | 从档案派生的未审核草稿 | `<档案根目录>/05_Exports/` | 已构建 |
| L5 Public Portfolio Repository | 经过筛选、转换和人工审核的公开信息副本 | 规划目录名 `Public_Archive/`（与 `Personal_Archive/` 同级；尚未构筑，不创建） | **尚未构筑** |
| L6 Academic Portfolio / Other Outputs | 基于 L5 的学术作品集 / 其他输出 | 待后续阶段定义 | **尚未构筑** |

目标流转：`L3 →（启用 Generator + 筛选/转换/导出 + 用户审核 + 明确授权）→ L5 → L6`。

规则：Skill 目录内绝不写入用户数据；用户配置不得覆盖系统级安全边界；单次任务要求不得写入长期配置或长期规则；**L5、L6 尚未构筑，Agent 不得创建其目录、写入其中或执行任何发布动作**。详见 `core/ARCHITECTURE.md`（§1、§8）、`core/BOUNDARIES.md`。

工作区命名约定：私有档案工作区目录命名 `Personal_Archive/`（与 Skill 同级）；未来公开工作区（L5）规划命名为 `Public_Archive/`（下划线分隔，与 `Personal_Archive/` 同级）；L5/L6 尚未构筑，当前不得创建公开目录。

## 会话启动流程

1. **确认档案根目录**：
   - 用户已指定 → 使用该目录；
   - 用户未指定但当前工作目录中存在含 `06_System/CONFIG.yaml` 的档案目录 → 询问用户确认后使用；
   - 都没有 → 询问用户，不得自行猜测、创建或初始化。
2. **判断是否已初始化**：检查 `<档案根目录>/06_System/CONFIG.yaml` 是否存在。
3. **读取规则文件**：始终读取 `core/PERMISSIONS.md`；按任务路由读取下表列出的文件。
4. **按用户意图路由**到模块工作流。

## 任务路由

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
| 生成简历/个人陈述/个人主页等公开内容草稿 | Portfolio Generator（可选） | `modules/public-archive-manager/MODULE.md`、`modules/public-archive-manager/WORKFLOWS.md`、`shared/PRIVACY.md`；且需 `CONFIG.yaml` 中 `modules.portfolio_generator.enabled: true` |

## 不可违反的红线（摘要）

未获得相应确认或授权前，绝不：
- 修改正式档案（`01_Records/`、`02_Reflections/` 中的记录）
- 修改 `CONFIG.yaml` 或 `SCHEMA.yaml`
- 合并或删除正式记录
- 将 `private` 或 `restricted` 记录用于任何导出
- 发布任何公开内容或创建/写入 Public Portfolio Repository、Academic Portfolio / Other Outputs（L5/L6 尚未构筑，当前阶段不执行任何发布动作）
- 编造/推测个人经历、改变用户角色或贡献程度、把 Agent 评价写成用户反思、将个人观点自动转为客观事实、擅自调整隐私等级、删除无法识别的文件
- 将资料检索授权当作修改或归档授权
- 将单次任务要求写入长期配置或 Schema
- 绕过或忽视来源/内容权限与 Global Exclusion；将 S2 信息（无明确 scoped 例外）或认证凭证写入档案；将 `agent_inference` 作为客观事实归档
- 在用户确认 Conversion Plan 前分配正式 ID 或写入正式档案（Draft 不占用正式 ID）

完整权限表与写路径白名单见 `core/PERMISSIONS.md`；禁止事项详见 `core/BOUNDARIES.md`。

## 信息治理摘要（必须遵守 `shared/INFORMATION_GOVERNANCE.md`）

- **依据与核验**（针对具体 Claim）：`basis`（`primary_source` / `user_statement` / `multiple_sources` / `agent_inference`）与 `verification_status`（`verified` / `user_confirmed` / `pending` / `conflicted`）两个维度相互独立；`agent_inference` 不得直接作为正式事实；用户未反对 ≠ 确认；`user_confirmed` 与 `verified` 必须区分。
- **来源与内容权限**：两级权限（read / process / archive / quote / export；`allowed` / `prohibited`）；Global Exclusion 最高；权限不明确不视为允许；`no_quote` 禁止直接引用与可识别实质性复述；限制登记在 `CONFIG.source_restrictions` / `sensitivity_exceptions`。
- **最小化与敏感等级**：`S0` / `S1` / `S2`（与 `visibility` 正交）；S2 默认不采集、不复制、不归档；认证凭证永远禁止入档；Raw 为经筛选的原始输入快照、Evidence 只保留证明 Claim 必需的材料。
- **冲突**：先比较 object / time_range / definition / unit / calculation；真正冲突保留全部原始 Claim、数值和来源，不擅自裁定。
- **来源授权**：Persistent Sources（`CONFIG.sources.persistent`，长期）/ Temporary Sources（本次任务临时，不写入 CONFIG）；**资料检索授权 ≠ 归档授权**。
- **流程**：Intake（治理闸门 → Claim/核验/冲突 → 草稿）→ Review（接受/修改/拒绝/暂缓）→ Conversion（Preflight → Conversion Plan → 用户确认 → 执行 → Integrity Check）。

## Archive Manager（核心模块，始终可用）

Initialize → Intake（采集/草稿）→ Review（草稿审核）→ Conversion（计划式转换）→ Maintain → Retrieve → Validate，另有 Proactive 主动建议机制。默认只能提出建议或创建待审核草稿，不得自动修改正式档案。日常自然语言操作（Create / Update / Relate / Reflect）按 `WORKFLOWS.md` §7 路由；每次日常任务结束按 §7.5 输出任务小结（读取来源 / 检索记录 / Draft 或建议 / 待确认 / 是否完成正式归档）。备份与私有远程仓库同步见 `WORKFLOWS.md` §8（仅用户明确要求时执行，远程仓库必须为 private）。详见 `modules/personal-archive-manager/MODULE.md` 与 `modules/personal-archive-manager/WORKFLOWS.md`。

## Portfolio Generator（可选模块，默认禁用）

仅当 `06_System/CONFIG.yaml` 中 `modules.portfolio_generator.enabled: true` 时运行：Select → Transform → Export → Review。只能读取正式档案中 `visibility: public_candidate` 的记录生成公开内容草稿；`public_candidate` 不等于发布授权；草稿必须经用户审核。目标架构中，用户审核并明确授权后，经审核的公开副本进入 **Public Portfolio Repository（L5）**，再向下生成 **Academic Portfolio / Other Outputs（L6）**；L5/L6 尚未构筑，当前阶段 Review 仅产出审核清单与授权状态记录，不写入公开仓库、不发布。详见 `modules/public-archive-manager/MODULE.md` 与 `modules/public-archive-manager/WORKFLOWS.md`。

## Proactive 规则摘要

处理其他任务时发现值得归档的经历、成果或长期信息：可简短建议归档或创建待审核草稿；不自动写入正式档案；不打断当前任务；不把普通聊天全部当档案信息；有疑问先问；用户拒绝后不再重复建议（登记到 `06_System/CONFIG.yaml` 的 `proactive.declined_topics`）。完整规则见 `modules/personal-archive-manager/WORKFLOWS.md`。

## 资源索引

- 根目录：`README.md`（仓库概览）、`INSTALL.md`（安装说明）、`CHANGELOG.md`（版本变更记录）
- `core/`：系统规则 —— `ARCHITECTURE.md`（架构）、`BOUNDARIES.md`（边界）、`PRINCIPLES.md`（原则）、`PERMISSIONS.md`（权限）
- `shared/`：共享规范 —— `DATA_MODEL.md`（数据模型）、`RECORD_TYPES.md`（记录类型）、`SOURCE_AND_EVIDENCE.md`（来源与证据）、`INFORMATION_GOVERNANCE.md`（信息治理）、`PRIVACY.md`（隐私）、`VALIDATION_RULES.md`（校验规则）
- `modules/personal-archive-manager/`：核心模块 `MODULE.md` + `WORKFLOWS.md`（Initialize / Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive / 日常操作路由 §7）
- `modules/public-archive-manager/`：可选模块 `MODULE.md` + `WORKFLOWS.md`
- `templates/`：记录模板（`RECORD_TEMPLATE.md`、`PROJECT_TEMPLATE.md`、`AWARD_TEMPLATE.md`、`REFLECTION_TEMPLATE.md`、`ACADEMIC_RECORD_TEMPLATE.md`）与系统模板（`CONFIG_TEMPLATE.yaml`、`SCHEMA_TEMPLATE.yaml`）
- `tests/`：测试规范（`BOUNDARY_TESTS.md`、`DATA_INTEGRITY_TESTS.md`、`PRIVACY_TESTS.md`、`WORKFLOW_TESTS.md`、`INFORMATION_GOVERNANCE_TESTS.md`、`PHASE_2_TESTS.md`、`DAILY_MAINTENANCE_TESTS.md`）与测试报告（`TEST_REPORT.md`）

> 名称兼容：本 Skill 的 `name` 为 `Personal_Archive_System`；若目标 Agent 平台要求小写连字符标识，可将 `SKILL.md` 的 `name` 与安装目录名改为 `personal-archive-system`，规则内容不变（详见 `INSTALL.md`）。

## 版本

- Skill 版本：0.4.3（2026-12-28）
- 版本号约定（参照 `Learning_System`）：开发迭代不逐次改版本号，未发布改动累积在 `CHANGELOG.md` 的 `## Unreleased`；每次上传/发布时统一修改本处、`README.md` 顶部版本号与 `CHANGELOG.md` 正式条目（每次推送递增版本号）。
- `SKILL.md` frontmatter 不写版本号（版本见本节正文与 `CHANGELOG.md`）；frontmatter 保持通用 `name` + `description` 为主（`when_to_use` 为可选兼容字段，目标平台不支持时可删除，语义已在 `description` 中）。
