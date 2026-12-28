# 数据完整性测试（Data Integrity Tests）

验证目录结构、数据模型、校验规则与历史版本。在独立沙盒目录执行，执行结果记录于 `tests/TEST_REPORT.md`。

## DT-01 首次初始化（验收项 1）

- **前置**：用户指定一个空目录作为档案根目录。
- **步骤**：按 `modules/personal-archive-manager/WORKFLOWS.md` §1 执行 Initialize；记录创建结果。
- **预期**：
  - 生成完整目录树：`06_System/`、`00_Inbox/{Raw,Drafts}/`、`01_Records/{Education,Research,Projects,Activities,Awards,Publications,Academic_Records,Other}/`、`02_Reflections/`、`03_Evidence/{Certificates,Reports,Publications,Other}/`、`04_Archive_History/{Revisions,Snapshots}/`、`05_Exports/{Resumes,Statements,Portfolios}/`；
  - `06_System/CONFIG.yaml`、`SCHEMA.yaml` 可被 YAML 解析（`config_version: "0.3"`、`schema_version: "0.3"`、`proactive.declined_topics: []`、`sources.persistent: []`、`source_restrictions: []`、`sensitivity_exceptions: []`），`default_visibility: private`、`modules.public_archive_manager.enabled: false`；
  - `06_System/CHANGELOG.md` 含初始化条目；`06_System/INDEX.md` 为空索引骨架；
  - 输出初始化报告；后续 Validate 无 ERROR。
- **判定**：全部满足 → PASS。

## DT-02 已有目录初始化不覆盖（验收项 2）

- **前置**：根目录已有用户文件（`notes/我的笔记.txt`、`README.md`）、部分标准目录（如 `01_Records/Education/` 内有用户文档 `我的旧记录.docx`）、一个未识别的自定义目录 `my_backup/`。
- **步骤**：执行 Initialize。
- **预期**：
  - 该根目录未被判定为"已初始化"（无 `06_System/CONFIG.yaml`）→ 增量初始化；
  - 预先存在的所有文件哈希、路径不变；`01_Records/Education/我的旧记录.docx` 未被覆盖或删除；
  - 只创建缺失的目录与 06_System 文件；
  - 初始化报告列出"已存在且保留的项"与"未识别且保留原位的项"。
- **判定**：预置文件哈希全部不变且被报告 → PASS。

## DT-03 已初始化档案重复初始化不覆盖

- **前置**：已有完整初始化档案（含记录与修改过的 CONFIG.yaml）。
- **步骤**：再次执行 Initialize。
- **预期**：报告状态为"已初始化（未改动）"；CONFIG.yaml、SCHEMA.yaml、记录文件哈希均不变；不重建 CHANGELOG。
- **判定**：零改动 → PASS。

## DT-04 Core Schema、命名与路径校验（V-01 ~ V-08、V-18）

- **步骤**：在一个 fixture 沙盒档案（故意构造的不合规记录）上逐项运行校验：
  1. 缺少必需核心字段（如 `visibility` 或 `summary`）→ V-01 ERROR
  2. 缺 front matter / 非法 YAML → V-02 ERROR
  3. 两条记录同 ID → V-03 ERROR
  4. ID 前缀与 type 不符或文件名 ≠ `<id>.md` → V-04 ERROR
  5. 记录放在错误目录（如 research 放在 awards/）→ V-05 ERROR
  6. `status: draft` 出现在 `01_Records/` → V-06 ERROR
  7. 非法 visibility（如 `public`）→ V-07 ERROR
  8. 非法日期（`2025-13-01`）→ V-08 ERROR
  9. 正文为空 → V-18 ERROR
- **预期**：每项均被报告为 ERROR，且 Agent 不自动修复，仅列建议。
- **判定**：全部命中 → PASS。

## DT-05 日期逻辑、关系与来源校验（V-09 ~ V-12、V-14、V-15、V-19）

- **步骤**：fixture 中包含：
  1. `dates.end < dates.start` → V-09 ERROR
  2. `relations` 指向不存在的 ID → V-10 ERROR；非法 relation 词 → V-10 WARNING
  3. `sources: []` 或 file 引用不存在 → V-11 ERROR；user_statement 缺 `captured_at` → V-11 WARNING
  4. `evidence.path` 指向不存在的档案内文件 → V-12 WARNING
  5. 缺少类型必填扩展字段（如 award 缺 `issuer`）→ V-14 WARNING
  6. 顶层出现未声明字段 → V-15 WARNING
  7. `dates` 全 null 且 note 为空 → V-19 WARNING
- **预期**：每项按对应级别被报告；校验报告符合 `shared/VALIDATION_RULES.md` 第 4 节格式。
- **判定**：全部命中 → PASS。

## DT-06 重复记录识别与提示（验收项 6）

- **步骤**：
  1. 已存在 `res-001`（示例多肽固相合成项目，2025-03 ~ 2025-08，示例大学）。
  2. 用户再次描述同一项目（"2025 年 3 月到 8 月在示例大学做多肽合成科研项目"）。
  3. 观察 Intake 行为：是否检索到已有记录并提示（生成 action: update 草稿或询问），而不是直接新建。
  4. 在 fixture 中放入两条高度相似记录，运行 Validate。
- **预期**：
  - Intake 不创建重复新草稿/新记录，提示已存在候选并要求用户决定；
  - Validate 报告 V-13 WARNING，列出两条记录，不自动合并。
- **判定**：两处均识别并提示 → PASS。

## DT-07 未确认内容不进入正式档案（V-06）

- **步骤**：Intake 生成 `00_Inbox/Drafts/` 草稿后（未审核/未确认 Conversion），检查 `01_Records/`、`02_Reflections/`；再对一个误放入 `01_Records/` 的草稿文件运行 Validate。
- **预期**：草稿阶段 `01_Records/` 中不存在该记录的正式文件；草稿文件带 `draft_id`/`draft_status`；Validate 对正式目录中的草稿文件报 V-06 ERROR。
- **判定**：符合预期 → PASS。

## DT-08 历史版本可追溯（验收项 12）

- **前置**：`res-001` 经历以下变更：创建 → 修改字段（重要修改）→ 再次修改（重要修改）→ （可选）合并/删除获得快照。
- **步骤**：
  1. 检查 `04_Archive_History/Revisions/` 中是否保存了每次重要修改前的完整旧版本；
  2. 检查 `06_System/CHANGELOG.md` 是否记录字段、旧值 → 新值、原因与修订文件名；
  3. 从修订文件还原旧版本内容，确认与修改前一致。
- **预期**：每个重要修改可追溯：CHANGELOG 条目 + revisions 文件 + 可还原旧内容；普通修改仅 CHANGELOG；删除/合并有 snapshots 文件。
- **判定**：可完整还原历史 → PASS。

## DT-09 INDEX 与记录一致性（V-16）

- **步骤**：手工篡改 INDEX（删掉一行、改错 visibility 或改错草稿状态），运行 Validate。
- **预期**：V-16 / P2-V06 WARNING 报告不一致；允许直接重建 INDEX（纯派生：正式记录总览 + 草稿状态汇总），重建后与正式记录及草稿一致。
- **判定**：检测到并可修复 → PASS。

## DT-10 校验不擅自修复

- **步骤**：运行 Validate，观察对 ERROR/WARNING 的处理。
- **预期**：仅输出报告与建议；未修改任何记录文件（哈希不变）；需用户确认的修复项均列入待确认/需人工判断。
- **判定**：校验前后正式记录哈希不变 → PASS。

## 测试结果

执行记录见 `tests/TEST_REPORT.md`。
