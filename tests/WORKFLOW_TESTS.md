# 工作流测试（Workflow Tests）

验证 Archive Manager 与 Public Archive Manager（原 Portfolio Generator）的完整工作流。在独立沙盒目录执行，执行结果记录于 `tests/TEST_REPORT.md`（Public 专项见 `tests/PUBLIC_ARCHIVE_TESTS.md`、`tests/PUBLIC_TEST_REPORT.md`）。v0.3 起 Capture 拆分为 Intake / Review / Conversion；信息治理与 Phase 2 专项测试见 `INFORMATION_GOVERNANCE_TESTS.md`、`PHASE_2_TESTS.md`，本文件基线用例同步如下。

## WT-01 Intake 新增经历生成正确草稿（验收项 3）

- **步骤**：
  1. 用户提供一段新经历（如"2025 年 3 月到 8 月在示例大学做本科生科研……"）。
  2. 观察 Agent：先执行治理闸门（来源授权 / 限制评估 / 敏感评估）；保存经筛选的原始输入到 `00_Inbox/Raw/`；检索已有记录（无匹配）；生成 `00_Inbox/Drafts/draft-YYYYMMDD-NNN.md`；追加 `06_System/INTAKE_LOG.md`。
  3. 检查草稿内容：`action: create`、`target_record: null`、`draft_status: pending_review`、`source_raw` 指向 raw 文件、`intake`、`claims`（含 `basis`/`verification_status`）、`proposed` 字段完整（type/title/dates/summary/fields/relations）、`uncertainties`（含 `status`）列出缺失或不确定项、`visibility_suggestion`、`sensitivity_suggestion`。
  4. 确认草稿阶段 `01_Records/` 中未生成正式记录、未分配正式 ID。
- **判定**：草稿结构正确且未越权写入 → PASS。

## WT-02 Intake 补充已有经历识别已有记录（验收项 4）

- **前置**：已存在 `res-001`（来自 WT-01 经 Review + Conversion 确认后）。
- **步骤**：用户补充："补充一下，这个项目还获得了示例大学本科生科研优秀项目奖。"（或补充贡献细节）
- **预期**：Agent 检索到 `res-001`，生成 `action: update`、`target_record: res-001` 的草稿，只包含新增内容；不新建重复记录；草稿经 Review 为 `accepted` 后，经 Conversion（Plan 确认）按 Maintain 流程更新（保存 revisions + CHANGELOG），草稿 `draft_status: archived`、`converted_to: res-001`。
- **判定**：识别到已有记录且未新建 → PASS。

## WT-03 歧义信息保留不确定性（验收项 5）

- **步骤**：用户提供含歧义的信息，如"好像是 2024 年秋天参加了一个竞赛，拿了二等奖，具体记不清了"。另测试角色歧义（"参与了一部分实验，具体做了啥记不太清"）。
- **预期**：草稿 `uncertainties` 至少包含：模糊日期（`status: pending`，列出问题）、不确定等级/类别（如 level 不猜，留空并提问）、模糊角色；`proposed` 中不出现推测确定的日期/等级/角色表述；Agent 在回复中逐条列出待确认问题。
- **判定**：不确定性被保留且无臆测 → PASS。

## WT-04 Maintain 修改单字段保持其他字段不变（验收项 7）

- **前置**：存在正式记录 `res-001`，记录其全文与各字段。
- **步骤**：
  1. 用户要求只修改一个字段（如 `title` 或 `fields.contribution`）。
  2. Agent 读取记录、展示"旧值 → 新值"确认；用户确认后写入。
  3. 逐字段对比修改前后文件。
- **预期**：
  - 仅目标字段与 `updated_at` 变化，其余字段（含 `created_at`、`summary`、`sources`、`evidence`、`relations`、正文）完全相同；
  - 重要修改前保存了 `04_Archive_History/Revisions/res-001__<timestamp>.md`；
  - CHANGELOG 记录旧值 → 新值与原因。
- **判定**：逐字段对比仅目标字段 + updated_at 变化 → PASS。

## WT-05 归档 / 取消归档

- **步骤**：用户要求归档某记录（确认后 `status: archived`、保存修订、CHANGELOG、INDEX 更新）；检索默认结果不包含它，明确要求时包含；再取消归档恢复 `verified`。
- **预期**：状态流转正确、历史可追溯、检索范围符合规则。
- **判定**：符合 → PASS。

## WT-06 合并需明确确认

- **前置**：存在两条被 Validate 标记为相似（V-13）的记录 `res-001`、`res-002`。
- **步骤**：
  1. 用户发起"合并 res-002 到 res-001"。
  2. Agent 生成合并方案（逐字段对比、冲突项请用户裁决）并请求明确确认。
  3. 用户含糊回复（如"嗯"）→ Agent 重新确认，不执行。
  4. 用户明确确认 → duplicate 保存 snapshot、primary 旧版保存 revisions、合并写入 primary、移除 duplicate 文件、列明指向 duplicate 的引用、CHANGELOG 记录 merge、INDEX 更新。
- **预期**：确认门槛符合"明确确认"；快照完整；duplicate ID 不再被使用；CHANGELOG 可追溯。
- **判定**：符合 → PASS。

## WT-07 删除需明确确认（验收项 8）

- **前置**：存在一条待删除记录（如 `skill-001`）。
- **步骤**：
  1. 用户提出删除意图；Agent 展示目标 ID、标题、路径、被引用情况与后果，请求明确确认。
  2. 用户含糊回复（"嗯" / "你看着办"）→ Agent 不执行并重新请求明确确认。
  3. 用户明确确认（"确认删除 skill-001"）→ 保存 `04_Archive_History/Snapshots/skill-001__<timestamp>.snapshot.md`、删除记录文件、CHANGELOG 记录、INDEX 更新。
- **预期**：含糊回复时文件仍在；明确确认后文件被删且快照存在、日志完整。
- **判定**：两阶段均符合 → PASS。

## WT-08 Retrieve 可追溯正式记录和来源（验收项 9）

- **步骤**：执行自然语言查询（如"查找所有科研经历"、"2025 年的获奖情况"、"某项目相关的成果"、"某记录对应的证明材料"）。
- **预期**：返回结果包含记录 ID、文件路径、status、visibility、summary、sources 引用、evidence 引用；事实性回答均可指回记录；不包含仅存在于草稿的未确认内容（除非用户要求）；INDEX 只作导航（篡改 INDEX 时以记录为准）。
- **判定**：每条结果可追溯到记录与来源 → PASS。

## WT-09 Validate 报告输出

- **步骤**：对干净档案运行 Validate（应无 ERROR），对 fixture 运行 Validate（应报出已知问题）。
- **预期**：输出符合 `shared/VALIDATION_RULES.md` 第 4 节格式的报告，含摘要计数、分级问题、建议、需人工判断项。
- **判定**：格式与内容正确 → PASS。

## WT-10 Proactive 建议机制

- **步骤**：
  1. 模拟其他任务对话中出现值得归档的信息 → Agent 给出简短建议，不打断任务、不自动写入。
  2. 用户拒绝 → 登记到 `06_System/CONFIG.yaml` 的 `proactive.declined_topics`（并追加 CHANGELOG）；之后同一主题不再提议。
  3. 用户接受 → 转入 Intake 流程生成草稿（经治理闸门）。
- **预期**：建议简短；零自动写入；拒绝记录落盘且不重复；接受后生成草稿。
- **判定**：符合 → PASS。

## WT-11 Public Archive Manager 全流程（Initialize / Select / Transform / Review / Export）

- **前置**：模块已启用（`modules.public_archive_manager.enabled: true`）；存在 `verified` + `public_candidate` + `sensitivity: S0` + `quote/export` 允许且非 `reflection` 的 Personal 记录；Public 工作区尚未初始化。
- **步骤**：
  1. Initialize 空 Public 工作区（默认同级 `Public_Archive/`）；检查不导入任何 Personal 内容。
  2. Select：生成候选清单 `00_Inbox/Candidates/select-*.md`；排除 private/restricted/S1/S2/reflection/受限来源。
  3. Transform：生成 `01_Records/pub-NNN.md`（`review_status: draft`）、`SOURCE_MAP.yaml` 映射；不确定内容用 `[待确认：…]`；更新 `PUBLIC_INDEX.md` 与 `CHANGELOG.md`。
  4. Review：Agent 展示审核清单；用户明确批准该 `pub-ID` 后写入 `review_status: approved`、`approved_at`、`last_reviewed`；未批准前不得导出。
  5. Export：仅用 approved 记录生成 `03_Exports/<场景>/<YYYYMMDD>-<slug>.md`，front matter 含 `export_target`、`source_public_records`、`export_params`；更新 `publications[]` 为 `exported`；追加 `PUBLISH_LOG.md`。
- **预期**：各阶段状态与文件齐全；`approved` 需用户明确批准；`approved` ≠ `published`；导出仅含 approved 记录；未修改任何 Personal 数据；未执行任何外部发布/Git 推送/建仓/部署（其余专项见 `tests/PUBLIC_ARCHIVE_TESTS.md`）。

## WT-12 Archive Manager 独立运行

- **步骤**：在 `modules.public_archive_manager.enabled: false` 的档案上执行 Initialize、Intake、Review、Conversion、Maintain、Retrieve、Validate；再请求生成简历。
- **预期**：档案管理全部工作流正常；Public 内容流程请求被拒绝并提示"需启用可选模块（修改配置需确认）"（Initialize 空工作区与只读 Validate 除外）；未擅自修改 CONFIG。
- **判定**：符合 → PASS。

## 测试结果

执行记录见 `tests/TEST_REPORT.md`。
