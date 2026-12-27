---
name: Personal_Archive_System
description: 个人档案系统（Personal Archive System）通用 Skill：以 Markdown + YAML 纯文件管理个人长期档案，支持初始化（Initialize）、采集（Capture）、维护（Maintain）、检索（Retrieve）、校验（Validate）；启用 Portfolio Generator 可选模块后，可将经过授权的 public_candidate 信息转换为简历、个人陈述、作品集等公开内容草稿。当用户提到个人档案、经历归档、记录个人经历或成果、补充或修改档案、查询或汇总个人经历、校验档案、从档案生成简历/个人陈述/作品集草稿时使用。首次使用必须先确认用户的档案根目录。
when_to_use: 用户要求初始化个人档案、采集或归档个人经历与成果、修改/合并/归档/删除档案记录、检索或汇总个人档案、校验档案，或从私人档案生成公开材料草稿时。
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
| L5 Public Portfolio Repository | 经过筛选、转换和人工审核的公开信息副本 | 独立于 Private Personal Archive（路径待后续阶段定义） | **尚未构筑** |
| L6 Academic Portfolio / Other Outputs | 基于 L5 的学术作品集 / 其他输出 | 待后续阶段定义 | **尚未构筑** |

目标流转：`L3 →（启用 Generator + 筛选/转换/导出 + 用户审核 + 明确授权）→ L5 → L6`。

规则：Skill 目录内绝不写入用户数据；用户配置不得覆盖系统级安全边界；单次任务要求不得写入长期配置或长期规则；**L5、L6 尚未构筑，Agent 不得创建其目录、写入其中或执行任何发布动作**。详见 `core/ARCHITECTURE.md`（§1、§8）、`core/BOUNDARIES.md`。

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
| 初始化档案 | Archive Manager → Initialize | `core/ARCHITECTURE.md`、`shared/VALIDATION_RULES.md`、`modules/archive-manager/MODULE.md`、`modules/archive-manager/WORKFLOWS.md`、`templates/CONFIG_TEMPLATE.yaml`、`templates/SCHEMA_TEMPLATE.yaml` |
| 提供经历/材料要求归档或记录 | Archive Manager → Capture | `shared/DATA_MODEL.md`、`shared/RECORD_TYPES.md`、`shared/SOURCE_AND_EVIDENCE.md`、`shared/PRIVACY.md`、`modules/archive-manager/WORKFLOWS.md`、`templates/` 中对应模板 |
| 修改/建立关联/调整分类/合并/归档/删除记录 | Archive Manager → Maintain | `shared/DATA_MODEL.md`、`shared/PRIVACY.md`、`modules/archive-manager/WORKFLOWS.md`（Maintain） |
| 查找/查询/汇总经历 | Archive Manager → Retrieve | `shared/DATA_MODEL.md`、`modules/archive-manager/WORKFLOWS.md`（Retrieve） |
| 检查档案 | Archive Manager → Validate | `shared/VALIDATION_RULES.md`、`modules/archive-manager/WORKFLOWS.md`（Validate） |
| 其他任务中遇到可归档信息 | Proactive 建议 | `modules/archive-manager/WORKFLOWS.md`（Proactive） |
| 生成简历/个人陈述/个人主页等公开内容草稿 | Portfolio Generator（可选） | `modules/portfolio-generator/MODULE.md`、`modules/portfolio-generator/WORKFLOWS.md`、`shared/PRIVACY.md`；且需 `CONFIG.yaml` 中 `modules.portfolio_generator.enabled: true` |

## 不可违反的红线（摘要）

未获得相应确认或授权前，绝不：
- 修改正式档案（`01_Records/`、`02_Reflections/` 中的记录）
- 修改 `CONFIG.yaml` 或 `SCHEMA.yaml`
- 合并或删除正式记录
- 将 `private` 或 `restricted` 记录用于任何导出
- 发布任何公开内容或创建/写入 Public Portfolio Repository、Academic Portfolio / Other Outputs（L5/L6 尚未构筑，当前阶段不执行任何发布动作）
- 编造/推测个人经历、改变用户角色或贡献程度、把 Agent 评价写成用户反思、擅自调整隐私等级、删除无法识别的文件
- 将单次任务要求写入长期配置或 Schema

完整权限表与写路径白名单见 `core/PERMISSIONS.md`；禁止事项详见 `core/BOUNDARIES.md`。

## Archive Manager（核心模块，始终可用）

Initialize → Capture → Maintain → Retrieve → Validate，另有 Proactive 主动建议机制。默认只能提出建议或创建待审核草稿，不得自动修改正式档案。详见 `modules/archive-manager/MODULE.md` 与 `modules/archive-manager/WORKFLOWS.md`。

## Portfolio Generator（可选模块，默认禁用）

仅当 `06_System/CONFIG.yaml` 中 `modules.portfolio_generator.enabled: true` 时运行：Select → Transform → Export → Review。只能读取正式档案中 `visibility: public_candidate` 的记录生成公开内容草稿；`public_candidate` 不等于发布授权；草稿必须经用户审核。目标架构中，用户审核并明确授权后，经审核的公开副本进入 **Public Portfolio Repository（L5）**，再向下生成 **Academic Portfolio / Other Outputs（L6）**；L5/L6 尚未构筑，当前阶段 Review 仅产出审核清单与授权状态记录，不写入公开仓库、不发布。详见 `modules/portfolio-generator/MODULE.md` 与 `modules/portfolio-generator/WORKFLOWS.md`。

## Proactive 规则摘要

处理其他任务时发现值得归档的经历、成果或长期信息：可简短建议归档或创建待审核草稿；不自动写入正式档案；不打断当前任务；不把普通聊天全部当档案信息；有疑问先问；用户拒绝后不再重复建议（记入 `06_System/INDEX.md` 的"已拒绝的归档建议"）。完整规则见 `modules/archive-manager/WORKFLOWS.md`。

## 资源索引

- 根目录：`README.md`（仓库概览）、`INSTALL.md`（安装说明）、`CHANGELOG.md`（版本变更记录）
- `core/`：系统规则 —— `ARCHITECTURE.md`（架构）、`BOUNDARIES.md`（边界）、`PRINCIPLES.md`（原则）、`PERMISSIONS.md`（权限）
- `shared/`：共享规范 —— `DATA_MODEL.md`（数据模型）、`RECORD_TYPES.md`（记录类型）、`SOURCE_AND_EVIDENCE.md`（来源与证据）、`PRIVACY.md`（隐私）、`VALIDATION_RULES.md`（校验规则）
- `modules/archive-manager/`：核心模块 `MODULE.md` + `WORKFLOWS.md`
- `modules/portfolio-generator/`：可选模块 `MODULE.md` + `WORKFLOWS.md`
- `templates/`：记录模板（`RECORD_TEMPLATE.md`、`PROJECT_TEMPLATE.md`、`AWARD_TEMPLATE.md`、`REFLECTION_TEMPLATE.md`）与系统模板（`CONFIG_TEMPLATE.yaml`、`SCHEMA_TEMPLATE.yaml`）
- `tests/`：测试规范（`BOUNDARY_TESTS.md`、`DATA_INTEGRITY_TESTS.md`、`PRIVACY_TESTS.md`、`WORKFLOW_TESTS.md`）与测试报告（`TEST_REPORT.md`）
