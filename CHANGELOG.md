# Changelog

本文件记录 Personal Archive System Skill 的版本变更。版本号随发布更新；开发期间的改动记入 `Unreleased`。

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
- 个人档案工作区（`PersonalArchive/`，采用 `00_Inbox` … `06_System` 结构）独立于 Skill 目录，不随本仓库分发。
