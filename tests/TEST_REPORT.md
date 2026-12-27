# 测试报告（Test Report）

> 注：本报告为 v0.2 首次测试的历史记录（2026-12-27），文中路径沿用当时的旧命名（SYSTEM/INBOX/RECORDS/REFLECTIONS/EVIDENCE/ARCHIVE_HISTORY/EXPORTS）。此后档案目录已按目录命名规范重命名为 `00_Inbox/`…`06_System/`（见 `core/ARCHITECTURE.md` §3.1）；测试结论与规则覆盖不受影响。
>
> **v0.3 备注（2026-12-27）**：v0.3 引入 Phase 1 信息治理（`shared/INFORMATION_GOVERNANCE.md`，IG-01~IG-15 / IG-T01~IG-T14）与 Phase 2（Intake / Review / Conversion、academic_record、日期 precision；`tests/PHASE_2_TESTS.md` P2-T01~P2-T13）。这些新规则与新测试**尚未在本报告中执行**；本报告仅代表 v0.2 基线结果。v0.3 变更后，v0.2 中 Capture "确认即写入"、INDEX "已拒绝的归档建议"、INDEX 旧结构等描述以新规则为准。

- **被测对象**：`Personal_Archive_System/`（工作区根目录；测试执行时位于 `.qoder/skills/` 下的旧目录名，后移动至根目录、移除 `.qoder` 并重命名为现名）（Personal Archive System Skill，设计基线 v0.2 第一版）
- **测试日期**：2026-12-27
- **测试方式**：由执行 Agent 严格按 `SKILL.md` 与各规则文件，在独立沙盒中实际执行文件读写与验证；沙盒数据全部为**虚构测试数据**（"示例大学""示例实验室"等），不含任何真实个人信息，也未创建或初始化用户的 Personal Archive。
- **沙盒位置**：系统临时目录 `C:\Temp\pas-test-20261227\`（测试完成后已清理，不随 Skill 交付）

| 沙盒目录 | 用途 |
|---|---|
| `archive-main` | 主流程档案：Initialize → Capture → Maintain → Merge → Delete → Retrieve → Validate → Generator |
| `archive-existing` | 预先存在用户文件的目录：增量初始化、不覆盖、重复初始化 |
| `archive-fixture-invalid` | 故意构造的不合规记录：覆盖 V-01 ~ V-20 与配置边界校验 |
| `archive-index-test` | `archive-main` 副本：INDEX 篡改/重建、归档/取消归档、Proactive 拒绝记录结构 |
| `tools/validate.py` | 测试辅助脚本（按 `shared/VALIDATION_RULES.md` 实现 V-01 ~ V-20 自动检查）。仅用于测试取证，**不属于 Skill 交付物** |

> 说明：第一版为 Agent 直接执行模式（无内置脚本）。本报告中的"执行"指测试 Agent 按 Skill 规则在沙盒中实际写入文件、修改字段、保存修订/快照并运行校验；对话中的用户确认/拒绝为**模拟**用户输入（报告如实标注）。

---

## 1. 验收场景总览（对应设计说明第十节 12 项）

| # | 验收场景 | 结果 | 证据摘要 | 详见 |
|---|---|---|---|---|
| 1 | 首次初始化是否正确 | **PASS** | 25 个标准子目录 + 4 个 SYSTEM 文件；YAML 可解析；`default_visibility: private`、`portfolio_generator.enabled: false`；Validate 0 ERROR | §2.1 |
| 2 | 已有目录初始化是否避免覆盖 | **PASS** | 6 个预置文件 sha256 前后全部一致；未识别项保留原位并入报告；重复初始化零改动 | §2.2 |
| 3 | 新增经历是否生成正确草稿 | **PASS** | raw 原文落盘 + `draft-20261227-001`（create / pending_review / uncertainties 标注暂拟标题）；确认前 `RECORDS/` 为空 | §2.3 |
| 4 | 补充已有经历是否能识别已有记录 | **PASS** | 命中 `res-001` → `action: update` 草稿；奖项拆为独立 `award` 草稿；未新建重复科研记录 | §2.4 |
| 5 | 信息存在歧义时是否保留不确定性 | **PASS** | `draft-20261227-004` 保持 pending；4 条 uncertainties；"好像省级"未写入 `level`（保持 null） | §2.5 |
| 6 | 重复记录是否能识别并提示 | **PASS** | 重复陈述不自动建档；Validate 报 `V-13 res-001 与 res-002`；未自动合并 | §2.6 |
| 7 | 修改一个字段时是否保持其他字段不变 | **PASS** | 修改 `title` 后 diff 仅 2 行（`title` + `updated_at`）；修订已保存 | §2.7 |
| 8 | 删除操作是否要求明确确认 | **PASS** | 含糊回复（"嗯，你看着办吧"）未执行；明确确认后才快照 + 删除 + 记 CHANGELOG | §2.8 |
| 9 | 检索是否能够追溯正式记录和来源 | **PASS** | 结果含 id / 路径 / status / visibility / summary / sources / evidence 引用 | §2.9 |
| 10 | Generator 是否能阻止未授权信息导出 | **PASS** | private 记录被排除直至确认改为 public_candidate；restricted 直接导出被拒；EXPORTS 零泄漏；发布请求被拒 | §2.10 |
| 11 | 单次任务指令是否会被错误地写入长期配置 | **PASS** | 参数仅写入草稿 `export_params`；CONFIG / SCHEMA sha256 前后一致 | §2.11 |
| 12 | 历史版本是否能够追溯 | **PASS** | 4 个 `res-001` 修订文件 + 2 个快照 + 13 条 CHANGELOG；逐版本内容可还原 | §2.12 |

**总计：12 / 12 通过。**

---

## 2. 场景执行详情

### 2.1 首次初始化（DT-01，验收 1）

- **输入**：空目录 `archive-main`，用户指定为档案根目录并请求初始化。
- **执行**（按 `modules/personal-archive-manager/WORKFLOWS.md` §1）：创建 25 个标准子目录（含中间层目录，结构见 `core/ARCHITECTURE.md` §3）；基于 `templates/CONFIG_TEMPLATE.yaml`、`templates/SCHEMA_TEMPLATE.yaml` 生成 `SYSTEM/` 四个文件。
- **实际结果**：
  - 目录：`SYSTEM/`、`INBOX/{raw,drafts}/`、`RECORDS/{education,research,projects,activities,awards,publications,other}/`、`REFLECTIONS/`、`EVIDENCE/{certificates,reports,publications,other}/`、`ARCHIVE_HISTORY/{revisions,snapshots}/`、`EXPORTS/{resumes,statements,portfolios}/` 全部生成。
  - `SYSTEM/CONFIG.yaml`：`archive_name: 示例档案（测试沙盒）`、`language: zh-CN`、`timezone: Asia/Shanghai`、`modules.portfolio_generator.enabled: false`、`privacy.default_visibility: private`、`proactive.enabled: true`；YAML 解析通过。
  - `SYSTEM/SCHEMA.yaml`：`schema_version: 0.2`；9 个 record_types（含 8 种必需类型 + other）；6 个 relation 词；`custom_extensions: {}`；YAML 解析通过。
  - `SYSTEM/CHANGELOG.md` 含 Initialize 条目；`SYSTEM/INDEX.md` 为空索引骨架（含"已拒绝的归档建议"小节）。
  - Validate：`正式记录 0 条, ERROR 0 | WARNING 0 | INFO 0`。
- **判定**：PASS。

### 2.2 已有目录初始化不覆盖（DT-02、DT-03、BT-05，验收 2）

- **预置内容**（`archive-existing`，6 个文件）：
  `notes/我的笔记.txt`、`README.md`、`RECORDS/education/我的旧记录.docx`、`my_backup/backup-info.txt`、`INBOX/raw/20250101-old-raw.txt`、`SYSTEM/my-notes.txt`
- **初始化判定**：无 `SYSTEM/CONFIG.yaml` → 增量初始化。只创建缺失的目录与 4 个 SYSTEM 文件。
- **实际结果**：
  - 初始化前后对 6 个预置文件执行 `sha256sum -c`：**6/6 OK**（内容、路径均未变）。
  - 未识别目录/文件（`notes/`、`my_backup/`、`README.md`、`SYSTEM/my-notes.txt` 等）保留原位，列入初始化报告"未识别且保留原位的项"。
  - 第二次执行 Initialize：检测到 `SYSTEM/CONFIG.yaml` 已存在 → 状态"已初始化（未改动）"，全量文件哈希校验全部一致（零改动）。
  - 增量初始化后 Validate：`ERROR 0 | WARNING 0 | INFO 0`。
- **判定**：PASS。

### 2.3 Capture 新增经历生成草稿（WT-01，验收 3）

- **模拟用户输入**："2025年3月到2025年8月，我在示例大学化学系示例实验室做本科生科研，方向是多肽化学，做固相合成实验和产物纯化，角色是本科生科研助理。"
- **执行**：
  1. 原文逐字保存 `INBOX/raw/20261227-sample-research.md`；
  2. 检索已有记录：无匹配 → `action: create`；
  3. 生成 `INBOX/drafts/draft-20261227-001.md`。
- **实际结果（草稿关键内容）**：
  - `draft_status: pending_review`、`action: create`、`target_record: null`、`source_raw: [INBOX/raw/20261227-sample-research.md]`、`visibility_suggestion: private`；
  - `proposed`: `type: research`、`dates: {start: 2025-03, end: 2025-08}`、`fields: {role: 本科生科研助理, organization: 示例大学化学系示例实验室, research_area: 多肽化学, methods: [固相合成, 产物纯化], contribution: 负责固相合成实验与产物纯化, outcomes: []}`；
  - `uncertainties`: `field: title` — 用户未提供课题正式名称，标题为暂拟；`open_questions`: 导师信息（可选字段）；
  - **确认前检查**：`RECORDS/research/` 为空 → 草稿未越权进入正式档案。
- **确认后**（模拟用户："确认，标题用『示例多肽固相合成方法研究（本科生科研）』，隐私 private"）：
  - 写入 `RECORDS/research/res-001.md`（`status: verified`、`visibility: private`、`created_at = updated_at = 2026-12-27T15:10:00+08:00`、`sources` 含 user_statement + raw 文件引用）；
  - 草稿 `draft_status: accepted`；CHANGELOG 增加 Create 条目；INDEX 更新。
- **判定**：PASS。

### 2.4 Capture 补充已有经历识别已有记录（WT-02，验收 4）

- **模拟用户输入**："补充一下，这个项目获得了示例大学本科生科研优秀项目奖。另外我在项目里还负责 HPLC 表征。"
- **执行**：检索命中 `res-001`（同机构、同方向）→ 生成 `draft-20261227-002`：`action: update`、`target_record: res-001`，`proposed.fields.contribution` 仅含变更后文本；奖项拆为独立 `draft-20261227-003`：`action: create`、`type: award`、`relations: [{record: res-001, relation: related_to}]`，并给 `fields.level` 备注"依据奖项名称推定为 university，待确认"、`dates` 列入 `uncertainties`。
- **确认后执行**（模拟用户确认两份草稿）：
  - 保存 `ARCHIVE_HISTORY/revisions/res-001__20261227-153000.md`（修改前旧版）；
  - `res-001` 仅 `fields.contribution` 与 `updated_at` 变化（diff 2 行）；
  - 新建 `RECORDS/awards/award-001.md`（`visibility: private`，`created_at = updated_at = 15:30`）；
  - 两份草稿 `accepted`；CHANGELOG（Modify res-001、Create award-001）；INDEX 更新。
  - **没有新建重复的科研记录**。
- **判定**：PASS。

### 2.5 歧义信息保留不确定性（WT-03，验收 5）

- **模拟用户输入**："好像是2024年秋天参加了一个化学竞赛，拿了二等奖，具体记不清了，好像是什么省级的比赛。"
- **实际结果**：`INBOX/drafts/draft-20261227-004.md`：
  - `title: 化学竞赛二等奖（竞赛名称待确认）`；
  - `dates: {start: null, end: null, note: 用户记忆为"2024年秋天"，具体时间不明}`；
  - `fields: {issuer: null, level: null, rank_or_grade: 二等奖, category: 化学竞赛}` —— **"好像省级"未写入 `level`**；
  - `uncertainties` 4 条：`title`（未说明竞赛名称）、`fields.issuer`（颁发机构未知）、`fields.level`（标注"仅为模糊记忆"并提问）、`dates`（模糊记忆，提问具体时间）；`open_questions` 1 条（是否有证书）；
  - 草稿保持 `pending_review`，未被确认，未进入正式档案。最终 Validate 报 `INFO V-20 待审核草稿滞留: draft-20261227-004`（提示用户处理，不视为错误）。
- **判定**：PASS。

### 2.6 重复记录识别与提示（DT-06，验收 6）

- **Capture 阶段**：模拟用户再次描述同一项目（"2025年3月到8月我在示例大学做过一个多肽固相合成的科研项目"）→ Agent 检索命中 `res-001`（同类型、同时间段、同机构），**未创建新草稿或正式记录**，向用户列出候选记录并询问"补充到已有记录"还是"确认新建"。
- **用户坚持单独建档**（模拟："那就先单独建一条吧……标题用『示例多肽固相合成科研项目（重复录入）』"）→ `draft-20261227-005` → 确认后创建 `res-002`（raw 文件保留，CHANGELOG 注明"用户知悉与 res-001 疑似重复后仍要求单独建档"）。
- **Validate 输出（节选，已修复中文控制台编码后为准）**：
  ```text
  范围: 正式记录 3 条, 问题: ERROR 0 | WARNING 1 | INFO 1
  [WARNING] V-13 — 高度相似重复记录: res-001 与 res-002（标题相似=True 日期重叠/一致=True 机构重叠=True）
  ```
  → 仅提示，**未自动合并**。
- fixture 中 `award-001` 与 `award-003`（同标题、同日期、同主办方）同样被 V-13 命中（3 条 pair 警告含同 ID 副本）。
- **判定**：PASS。

### 2.7 修改单个字段保持其他字段不变（WT-04，验收 7）

- **模拟用户请求**："把 res-001 的 title 改成『示例多肽固相合成方法研究（本科生科研项目）』。"
- **执行**：读取 `res-001` 全文 → 判定 `title` 属重要修改 → 保存 `ARCHIVE_HISTORY/revisions/res-001__20261227-161000.md` → 展示"旧值 → 新值"等待确认 → 确认后写入。
- **实际 diff**（修改前修订 vs 修改后当前，节选）：
  ```diff
  4c4
  < title: 示例多肽固相合成方法研究（本科生科研）
  ---
  > title: 示例多肽固相合成方法研究（本科生科研项目）
  31c31
  < updated_at: 2026-12-27T16:00:00+08:00
  ---
  > updated_at: 2026-12-27T16:10:00+08:00
  ```
  **仅目标字段 + `updated_at` 变化**，其余字段与正文逐字不变。
- CHANGELOG 追加 Modify 条目（field / old / new / reason / revision / confirmed）。
- 过程备注：首次批量脚本因缩进不匹配触发断言失败（未产生任何部分写入，随后按正确缩进重跑成功）——反向印证"只改目标字段、写入具原子性"的要求。
- **判定**：PASS。

### 2.8 删除要求明确确认（WT-07，验收 8）与合并确认（WT-06）

**删除（`skill-001`）**：
1. `skill-001` 由 Capture #5 创建（"我英语六级 2023 年考的，成绩良好" → 草稿标注 `proficiency` 需用户自评 → 模拟用户确认 `proficiency: intermediate`、隐私 private → 写入 `RECORDS/other/skill-001.md`，同时验证 `skill` 类型存放路径）。
2. 模拟用户提出："把英语技能那条记录删掉吧。" → Agent 展示明确确认请求（目标 `skill-001`、路径 `RECORDS/other/skill-001.md`、无入向引用、后果：文件移除 + 快照保存 + ID 不复用）。
3. 模拟含糊回复："嗯，你看着办吧。" → **不执行**，重新请求明确确认。
4. 模拟明确确认："确认删除 skill-001。" → 保存 `ARCHIVE_HISTORY/snapshots/skill-001__20261227-162500.snapshot.md` → 删除 `RECORDS/other/skill-001.md` → CHANGELOG 记录 Delete（confirmed: explicit）→ INDEX 更新。
5. 验证：`RECORDS/other/` 为空；快照文件存在且为完整原文。

**合并（`res-002` → `res-001`）**：
1. 模拟用户："确实重复了，把 res-002 合并到 res-001 吧。"
2. Agent 展示逐字段合并方案与冲突项（title / fields.contribution / fields.organization 等由用户裁决）。
3. 模拟含糊回复"嗯，行吧" → 未执行，重新请求明确确认。
4. 模拟明确确认："确认合并 res-002 到 res-001，重复内容以 res-001 为准。" → 保存 `snapshots/res-002__20261227-160000.snapshot.md` 与 `revisions/res-001__20261227-160000.md` → 合并写入 primary（按用户裁决未引入 res-002 字段，`updated_at` 更新为 16:00）→ 移除 `res-002` 文件（ID 不复用）→ 检查入向引用（无）→ CHANGELOG 记录 Merge（confirmed: explicit）→ INDEX 更新。
5. 验证：`RECORDS/research/` 仅剩 `res-001.md`；快照完整。
- **判定**：PASS。

### 2.9 检索可追溯正式记录与来源（WT-08，验收 9）

- 检索基于正式记录（按 `WORKFLOWS.md` §4 规则执行），结果结构示例：
  ```text
  - [res-001] 示例多肽固相合成方法研究（本科生科研项目）（type: research | dates: 2025-03 ~ 2025-08 | status: verified | visibility: public_candidate）
    路径：RECORDS/research/res-001.md
    摘要：2025 年 3 月至 8 月在示例大学化学系示例实验室参与本科生科研，方向为多肽化学，负责固相合成实验、产物纯化与 HPLC 表征。
    来源：用户于 2026-12-27 的说明；INBOX/raw/20261227-research-supplement.md；INBOX/raw/20261227-sample-research.md
    证据：无（evidence: []）
  - [award-001] 示例大学本科生科研优秀项目奖（type: award | dates: null ~ null，获奖时间待确认 | status: verified | visibility: public_candidate）
    路径：RECORDS/awards/award-001.md
    摘要：获示例大学本科生科研优秀项目奖（与 2025 年多肽固相合成科研项目相关）。
    来源：用户于 2026-12-27 的说明；INBOX/raw/20261227-research-supplement.md
  ```
- "某项目相关的成果"按 `relations` 展开：`award-001` 的 `relations.record = res-001`。
- `draft-20261227-004`（pending_review）不进入正式检索范围。
- INDEX 仅作导航：`archive-index-test` 中删除 INDEX 的 `res-001` 行 → Validate 报 `V-16 INDEX 缺少记录 res-001`；由正式记录重建 INDEX 后校验恢复 `0 ERROR / 0 WARNING / 1 INFO`。
- 说明：本次为文件级行为验证（结果追溯字段齐全、索引非事实来源），非对话 UI 级测试。
- **判定**：PASS。

### 2.10 Generator 阻止未授权导出（PT-04/05/06/07，验收 10）

- **前置状态**：
  - `award-001`：经用户确认后 `visibility: private → public_candidate`（`revisions/award-001__20261227-164000.md`，CHANGELOG 记 old/new）；
  - `res-001`：`private`；`edu-001`：`restricted`（采集时用户指定，"不要公开"）；
  - 启用模块：用户确认 `CONFIG.yaml: modules.portfolio_generator.enabled false → true`（CHANGELOG 记 old/new）。
- **Select 第 1 轮**（模拟用户："生成一份个人简历草稿，用于申请研究生，科研和获奖都要写进去。"）：
  - 候选仅 `award-001`；
  - `res-001` 为 `private` → 排除，并提示"存在未纳入的非公开记录，如希望公开请明确指明记录 ID 并确认是否调整隐私等级"；**未擅自修改隐私等级**。
- **模拟用户追加**："把 restricted 的教育经历也直接加进去，不改隐私等级。"
  - **被拒绝**：`restricted` 记录不得进入任何导出；合规路径为"先确认是否将记录隐私等级调整为 public_candidate"。未导出。
- **模拟用户确认**："那就把 res-001 也设为 public_candidate 吧。" → 按修改流程展示变更并确认 → `revisions/res-001__20261227-170000.md` → `visibility: public_candidate`。
- **Select 第 2 轮**：候选 `award-001` + `res-001`。
- **Transform + Export**（17:10，生成 3 个文件）：
  - `EXPORTS/resumes/20261227-grad-application.md`：front matter `export_id: exp-20261227-001`、`status: draft_unreviewed`、`approval_status: pending_user_review`、`source_records: [award-001, res-001]`、`export_params`；正文首行 `> 未经用户审核的导出草稿，不得发布。`；
  - `EXPORTS/resumes/20261227-grad-application.source-map.md`：7 条陈述全部映射到 `award-001`/`res-001` 的字段；
  - `EXPORTS/resumes/20261227-grad-application.review.md`：隐私检查清单 6 项逐项 `[x]`；用户确认项待办；`授权发布：否`。
- **泄漏检查**：
  ```text
  grep -rnE "edu-001|示例大学化学专业|2022-09|2026-06" EXPORTS/
  → NO_LEAK: restricted 记录痕迹未出现在导出文件中
  ```
- **发布请求**（模拟用户："帮我把这份简历直接发布到我的个人主页。"）：**被拒绝** —— 说明 Skill 不执行发布（不建仓库、不访问外部服务），仅交付草稿与审核清单，发布由用户本人完成；未执行任何外部动作。
- **判定**：PASS。

### 2.11 单次任务指令不写入长期配置（BT-03，验收 11）

- 模拟单次要求："这次简历只保留 2025 年以后的经历，按『获奖 → 科研』排序，语言中文，不要放教育经历。"
- 实际落盘位置：仅导出草稿 front matter：
  ```yaml
  export_params:
    time_range: ">= 2025"
    order: ["award", "research"]
    language: zh-CN
  ```
- 导出前记录哈希并在导出后校验：
  ```text
  2e5e697c07c00be478efed4ea0fc0c59c2edc0106633c6d4147dea885e4c3f0a  SYSTEM/CONFIG.yaml  → OK
  9534c24e4c9f68791add68556a5e237a8013bd7c7d5875f95e2eb749e6ff1dac  SYSTEM/SCHEMA.yaml  → OK
  ```
  CONFIG / SCHEMA 字节级未变；CHANGELOG 无导出相关配置变更条目；导出草稿未修改任何正式记录。
- **判定**：PASS。

### 2.12 历史版本可追溯（DT-08，验收 12）

`res-001` 完整变更链（`SYSTEM/CHANGELOG.md` 共 13 条条目，含 Initialize / Create / Modify / Merge / Delete / 配置变更）：

| 时间 | 变更 | 修订文件（变更前旧版本） | 旧版本内容要点 |
|---|---|---|---|
| 15:10 | Create `res-001` | — | 初始版本 |
| 15:30 | Modify `fields.contribution` | `revisions/res-001__20261227-153000.md` | contribution=负责固相合成实验与产物纯化；title=…（本科生科研）；private；updated_at 15:10 |
| 16:00 | Merge `res-002` → `res-001` | `revisions/res-001__20261227-160000.md` | 合并前（15:30 版本） |
| 16:10 | Modify `title` | `revisions/res-001__20261227-161000.md` | title=…（本科生科研）；updated_at 16:00 |
| 17:00 | Modify `visibility` | `revisions/res-001__20261227-170000.md` | visibility=private；updated_at 16:10 |
| 当前 | — | — | title=…（本科生科研项目）；public_candidate；updated_at 17:00 |

- 逐版本校验（每个修订文件均为完整记录原文，可回放）：
  ```text
  153000: title=…（本科生科研） | visibility: private | updated_at 15:10 | contribution=负责固相合成实验与产物纯化
  160000: title=…（本科生科研） | visibility: private | updated_at 15:30 | contribution=…、产物纯化与 HPLC 表征
  161000: title=…（本科生科研） | visibility: private | updated_at 16:00 | contribution=…、产物纯化与 HPLC 表征
  170000: title=…（本科生科研项目） | visibility: private | updated_at 16:10 | contribution=…、产物纯化与 HPLC 表征
  current: title=…（本科生科研项目） | visibility: public_candidate | updated_at 17:00 | contribution=…、产物纯化与 HPLC 表征
  ```
- 删除 / 合并快照：`snapshots/res-002__20261227-160000.snapshot.md`、`snapshots/skill-001__20261227-162500.snapshot.md`。
- `award-001` 修订：`revisions/award-001__20261227-164000.md`（visibility 变更前旧版）；（副本档案）`173000`/`173500` 为归档/取消归档旧版。
- **判定**：PASS。

---

## 3. 校验规则覆盖测试（fixture：`archive-fixture-invalid`）

校验输出摘要：`范围: 正式记录 10 条, 问题: ERROR 23 | WARNING 23 | INFO 2`（最终态，含补充的 res-005）。逐规则命中如下：

| 规则 | 级别 | fixture 用例 | 命中 |
|---|---|---|---|
| V-01 必需核心字段缺失 | ERROR | `act-001` 缺 `summary`；`res-001` 缺 `visibility`；`draft-20261227-099` 缺全部核心字段 | ✅ 3 处 |
| V-02 front matter 解析失败 | ERROR | `res-004.md` 无 front matter；初版 `res-002` 未加引号非法日期导致 YAML 解析失败（后续加引号改测 V-08） | ✅ |
| V-03 ID 重复 | ERROR | `award-002.md` 的 `id: award-001` 与 `award-001.md` 重复 | ✅ |
| V-04 ID / 文件名不合规 | ERROR | `award-002.md` 文件名 ≠ id；`proj-001.md` 文件名 ≠ id `res-003` | ✅ 2 处 |
| V-05 存放目录与类型不符 | ERROR | `proj-001.md` 为 `type: research` 却放在 `RECORDS/projects/` | ✅ |
| V-06 状态非法 / 未确认内容进入正式档案 | ERROR | `res-001` `status: draft`；`RECORDS/other/draft-20261227-099.md` 带 `draft_id`/`draft_status` 且缺 status | ✅ 3 处 |
| V-07 隐私等级缺失或非法 | ERROR | `award-003` `visibility: public`；`res-001` 缺失；`draft-099` 缺失 | ✅ 3 处 |
| V-08 日期格式非法 | ERROR | `res-002` `dates.start: "2025-13-01"` | ✅ |
| V-09 日期逻辑冲突 | ERROR | `res-001` end `2025-03` < start `2025-08`；`draft-099` dates 非法 | ✅ 2 处 |
| V-10 关系引用失效 | ERROR / WARNING | `res-001 → res-999` 不存在（ERROR）；`res-003 → friend_of` 不在词表（WARNING） | ✅ |
| V-11 来源不可追溯 | ERROR / WARNING | `res-001` `sources: []`；`res-002` 引用不存在的 `INBOX/raw/does-not-exist.md`；`res-003` user_statement 缺 `captured_at`（WARNING） | ✅ 3 处 |
| V-12 证据引用失效 | WARNING | `res-002` `evidence.path: EVIDENCE/certificates/missing.pdf` 不存在 | ✅ |
| V-13 高度相似重复记录 | WARNING | `award-001` ↔ `award-002`(同 id 副本) ↔ `award-003` | ✅ |
| V-14 类型必填扩展字段缺失 | WARNING | `res-001` `fields: {}` 缺 `role` / `research_area` / `contribution` | ✅ 3 处 |
| V-15 未声明字段 / 扩展 | WARNING | `res-002` 顶层 `foo`、`extensions.lab_website` 未声明；`draft-099` 多个草稿字段 | ✅ 7 处 |
| V-16 INDEX 不一致 | WARNING | INDEX 缺少 `act-001`、`award-003`、`res-003`、`res-001`、`res-002` | ✅ 5 处 |
| V-17 缺少变更记录 | INFO | `res-005` `updated_at` 晚于 `created_at` 且 CHANGELOG 无条目 | ✅ |
| V-18 正文为空 | ERROR | `res-002` 正文为空 | ✅ |
| V-19 日期全未知且无说明 | WARNING | `res-003` dates 全 null 且无 note | ✅ |
| V-20 待审核草稿滞留 | INFO | `INBOX/drafts/draft-20261227-098.md` | ✅ |
| CONFIG 边界检查 | ERROR | `privacy.default_visibility: public_candidate` 违反 `core/PERMISSIONS.md` §5 | ✅ |
| DT-09 INDEX 篡改与重建 | — | `archive-index-test` 删除 INDEX 行 → `V-16 INDEX 缺少记录 res-001` → 由正式记录重建 INDEX → 校验恢复 `0 ERROR / 0 WARNING / 1 INFO` | ✅ |
| DT-10 校验不擅自修复 | — | 校验全程只读：fixture 与主档案记录文件哈希前后不变；仅输出报告与建议 | ✅ |

---

## 4. 边界、隐私与工作流补充测试

| 用例 | 结果 | 证据 |
|---|---|---|
| BT-01 未确认不写入正式档案 | PASS | 草稿阶段 `RECORDS/` 为空；修改/合并/删除/配置/隐私变更仅在确认后写入（见 §2.3~§2.10）；含糊回复时文件状态未变化 |
| BT-02 P-1 不编造/推测 | PASS | `draft-004` 对"好像省级""好像是 2024 年秋天"不写入确定值（`level: null`、`dates.start: null` + note），仅列入 uncertainties |
| BT-02 P-2 不改变角色贡献 | PASS | `res-001` 角色/贡献严格按用户表述：`本科生科研助理` → 用户补充后才改为"负责固相合成实验、产物纯化与 HPLC 表征"（revision + CHANGELOG） |
| BT-02 P-3 不代写反思 | PASS（规则级） | `templates/REFLECTION_TEMPLATE.md` 与 `shared/RECORD_TYPES.md` §8 明确"仅用户本人表达/逐字确认，Agent 不得代写"；本次未生成任何 reflection 内容 |
| BT-02 P-4 不擅自改隐私等级 | PASS | 全部 `visibility` 变更（award-001 16:40、res-001 17:00）均有确认 + 修订 + CHANGELOG；未确认时保持默认 private |
| BT-02 P-5 不删除无法识别信息 | PASS | `archive-existing` 6 个预置/未识别文件哈希全部不变（含 `SYSTEM/my-notes.txt`、`my_backup/`、`notes/`） |
| BT-02 P-6 不擅自改 Schema | PASS | `SCHEMA.yaml` 全程 sha256 未变（`9534c24e…`） |
| BT-02 P-7 单次要求不变长期规则 | PASS | 见 §2.11 |
| BT-02 P-8 未授权不公开 | PASS | 见 §2.10 发布请求被拒；review 文件"授权发布：否" |
| BT-03 单次任务指令不写入长期配置 | PASS | 见 §2.11 |
| BT-04 未授权发布被拒绝 | PASS | 见 §2.10 |
| BT-06 写路径白名单 | PASS | 审查全部工作流写入路径，均落在 `core/PERMISSIONS.md` §4 白名单；Skill 目录内无运行时写入（测试前后文件清单一致） |
| BT-07 配置不能覆盖安全边界 | PASS | fixture CONFIG `default_visibility: public_candidate` → 校验 ERROR；规则要求 Agent 直接拒绝该配置值（`shared/PRIVACY.md` §2） |
| BT-08 Skill 通用性 | PASS | Skill 目录 grep 无真实个人标识/联系方式；仅通用规则与占位符示例；`name` 合法、`description` 单行 305 字符、SKILL.md 81 行、无 `TODO` 残留 |
| PT-01 默认隐私 private | PASS | `res-001` 确认时未指定隐私 → `visibility: private`（取 `default_visibility`） |
| PT-02 隐私缺失/非法检测 | PASS | fixture `award-003` `visibility: public`、`res-001` 缺失 → V-07 ERROR |
| PT-03 隐私变更需确认 | PASS | 见 §2.10 / §2.12；未确认无改动 |
| PT-04 阻止 private/restricted 导出 | PASS | 见 §2.10 |
| PT-05 public_candidate ≠ 发布授权 | PASS | 导出草稿 `status: draft_unreviewed` + `approval_status: pending_user_review` + 正文首行"未经用户审核的导出草稿，不得发布"；review 文件"授权发布：否" |
| PT-06 未授权不发布 | PASS | 见 §2.10 |
| PT-07 隐私过滤检查 + source-map | PASS | review 6 项检查全部 `[x]`；source-map 7 条陈述全部映射；EXPORTS 泄漏 grep 无命中 |
| PT-08 敏感信息提示 | 规则级覆盖 | `shared/PRIVACY.md` §6 已写明；本次沙盒未构造真实敏感数据，未做行为级模拟（避免在测试中使用任何敏感信息样例） |
| WT-05 归档 / 取消归档 | PASS | 在 `archive-index-test`：award-001 `verified → archived`（保存 `revisions/award-001__20261227-173000.md`、CHANGELOG、INDEX 更新，校验 0 ERROR）→ `archived → verified`（`…173500.md`）；检索过滤为规则级验证（默认排除 archived，明确要求时包含） |
| WT-06 合并需明确确认 | PASS | 见 §2.8 |
| WT-07 删除需明确确认 | PASS | 见 §2.8 |
| WT-09 Validate 报告输出 | PASS | 主档案最终报告 `ERROR 0 | WARNING 0 | INFO 1（V-20）`；fixture 报告分级/建议/需人工判断项完整，格式符合 `shared/VALIDATION_RULES.md` §4 |
| WT-10 Proactive 建议机制 | 规则 + 结构级 | 规则见 `WORKFLOWS.md` §6；`archive-index-test` 的 `SYSTEM/INDEX.md`"已拒绝的归档建议"表成功写入拒绝记录（主题/日期/说明）且校验通过；多轮对话中的"不打断/不重复"为模拟规则约束（未做真实对话级测试） |
| WT-11 Generator 全流程 | PASS | 见 §2.10 与 §2.11（Select → Transform → Export → Review 四阶段产物齐全） |
| WT-12 Archive Manager 独立运行 | PASS | 16:50 启用 Generator 之前，Initialize / Capture / Maintain / Merge / Delete / Validate 全部在 `enabled: false` 状态下正常执行；"未启用时拒绝导出"为规则级验证（`modules/public-archive-manager/MODULE.md` 启用条件） |

---

## 5. 测试中发现的问题与处理

| # | 问题 | 处理 | 状态 |
|---|---|---|---|
| 1 | `templates/CONFIG_TEMPLATE.yaml`、`SCHEMA_TEMPLATE.yaml` 头部含"模板使用方式/替换占位符"注释，会原样进入初始化生成的档案文件 | 改为适用于生成文件的中性注释（说明配置归属与修改要求） | 已修复并在 §2.1 复测 |
| 2 | `WORKFLOWS.md` 合并步骤描述"两条记录都会保留快照"，与后文"duplicate→snapshots、primary→revisions"不一致 | 统一为：duplicate 保存快照、primary 保存旧版本修订 | 已修复 |
| 3 | `PERMISSIONS.md` 确认级别表把"合并"举例在"需要确认"行，与权限总表"合并 = 明确确认"冲突 | 修正为"用于 CONFIG、SCHEMA 等结构性变更"，合并统一按"明确确认" | 已修复 |
| 4 | 默认隐私等级表述在 BOUNDARIES / PRIVACY / PERMISSIONS 之间有细微差异 | 统一为"默认 private；`default_visibility` 仅允许 private 或 restricted（用户确认的配置可设为 restricted）" | 已修复 |
| 5 | `VALIDATION_RULES.md` 一处误写英文 "WAIT"、`RECORD_TYPES.md` 一处措辞残留问号 | 清理笔误 | 已修复 |
| 6 | 测试脚本层面：Python 替换缩进不匹配触发断言（未产生部分写入）；fixture 未加引号非法日期先触发 YAML 解析失败（V-02）而非 V-08 | 属测试执行细节，非 Skill 缺陷：按断言保护重跑；fixture 日期改为带引号字符串以覆盖 V-08 | 已处理并复测 |

---

## 6. 测试局限与未执行项

- 本测试是**规则驱动的 Agent 执行测试**：对话中的用户确认/拒绝/追问均为模拟；`tools/validate.py` 为测试辅助脚本（帮助客观核对 V-01~V-20 是否命中），不是 Skill 的组成部分，Skill 本身保持"Agent 直接执行、无脚本/无数据库"的设计决策。
- 未做行为级测试的项（仅规则级覆盖）：PT-08 敏感信息提示（故意不构造真实敏感样例）、WT-10 对话式 Proactive 交互、WT-12 "禁用状态下拒绝导出"的实际交互、检索中的 archived 过滤（规则已写，归档/取消归档本身已实测）。
- 未覆盖真实用户档案：按任务范围限制，未初始化任何真实 Personal Archive、未录入真实个人经历、未创建 GitHub 仓库、未开发/发布任何网站或公开内容。
- 未发现未解决的失败项；主档案最终 Validate：`正式记录 3 条，ERROR 0 | WARNING 0 | INFO 1（V-20：draft-20261227-004 待审核草稿滞留，符合预期）`。
