# Archive Manager 工作流（Workflows）

本文件定义 Archive Manager 的全部工作流：Initialize、Capture、Maintain、Retrieve、Validate、Proactive。所有步骤均受 `core/PERMISSIONS.md` 与 `shared/` 规范约束。

通用前置：确认档案根目录（未初始化时按 §1 初始化，或询问用户）；每次写入前核对目标路径是否在写路径白名单内。

---

## §1 Initialize（初始化）

**输入**：用户指定的根目录路径（绝对路径）。未指定 → 询问，不得猜测或擅自创建。

**步骤**：

1. **确认根目录**：要求用户给出明确路径；回复中复述最终使用的绝对路径。
2. **检查目录是否存在**：不存在 → 创建根目录（这是唯一允许创建根目录的场景）；存在 → 继续识别。
3. **识别已有内容**：递归列出根目录的顶层与标准结构内的现有文件/目录，分类为：
   - 标准目录（与目标结构一致）
   - 标准文件（`06_System/` 下四个文件）
   - 无法识别的文件/目录（记录并保留原位）
4. **判断初始化状态**：
   - 若 `06_System/CONFIG.yaml` 已存在 → **已初始化**：不重新初始化、不覆盖任何文件；输出报告说明"已初始化"，建议运行 Validate（§5）；结束。
   - 若仅存在部分标准目录/文件 → 增量初始化：只创建缺失项。
   - 若 `06_System/`、`01_Records/` 已存在非标准文件 → 必须保留；在报告中列出并提示用户说明其用途。
5. **创建必要目录**（仅缺失时；命名规范见 `core/ARCHITECTURE.md` §3.1）：

```text
00_Inbox/Raw/  00_Inbox/Drafts/
01_Records/Education/  01_Records/Research/  01_Records/Projects/  01_Records/Activities/
01_Records/Awards/  01_Records/Publications/  01_Records/Other/
02_Reflections/
03_Evidence/Certificates/  03_Evidence/Reports/  03_Evidence/Publications/  03_Evidence/Other/
04_Archive_History/Revisions/  04_Archive_History/Snapshots/
05_Exports/Resumes/  05_Exports/Statements/  05_Exports/Portfolios/
06_System/
```

6. **生成 06_System 文件**（仅当对应文件不存在时；已存在一律不覆盖）：
   - `06_System/CONFIG.yaml` ← 基于 `templates/CONFIG_TEMPLATE.yaml`，填入 `archive_name`（用户未给则用根目录名）、`created_at`/`updated_at`、`timezone`（询问或默认 `Asia/Shanghai`）；`modules.portfolio_generator.enabled: false`；`privacy.default_visibility: private`。
   - `06_System/SCHEMA.yaml` ← 基于 `templates/SCHEMA_TEMPLATE.yaml`，填入 `updated_at`。
   - `06_System/CHANGELOG.md` ← 新建并追加初始化条目（格式见下方"CHANGELOG 条目格式"）。
   - `06_System/INDEX.md` ← 新建空索引（结构见下方"INDEX 结构"）。
7. **建立索引**：根据根目录中实际存在的正式记录重建 INDEX（空档案则写入空索引骨架）。
8. **执行完整性检查**：按 `shared/VALIDATION_RULES.md` 检查结构、06_System 文件可解析性、是否存在非法配置（如 `default_visibility: public_candidate`）。发现的问题原样报告，不擅自修改。
9. **输出初始化报告**（不写文件，直接在回复中输出）：

```text
== INITIALIZE REPORT ==
根目录：<abs path>
状态：新建初始化 / 增量初始化 / 已初始化（未改动）
创建的目录：...
创建的文件：...
已存在且保留的项：...
未识别且保留原位的项：...
完整性检查：通过 / 问题列表（见 Validate 格式）
下一步建议：...
```

**禁止**：覆盖任何已存在文件；删除或移动未识别文件；在未获用户指定根目录时初始化。

---

## §2 Capture（采集）

**触发**：用户提供一段个人经历、成果或相关材料（文字、文件、图片说明等）。

**步骤**：

1. **识别信息类型**：按 `shared/RECORD_TYPES.md` 判定 type；一段输入包含多个独立事实时拆分为多条草稿（如经历 + 奖项 + 论文），并标注建议关联。
2. **检索已有记录**：
   - 读取 `06_System/INDEX.md` 定位候选，再打开候选正式记录核对（INDEX 仅导航，记录为事实依据）；
   - 按标题、关键词、日期、机构、类型在 `01_Records/`、`02_Reflections/` 中检索；
   - 同时检查 `00_Inbox/Drafts/` 中是否已有相关待审核草稿。
3. **判断操作**：
   - **新增**（无相关已有记录）→ `action: create`；
   - **补充**（已有相关记录，新信息是对其的补充）→ `action: update`，`target_record: <id>`，只把新增/修正内容放进 `proposed`；
   - **修正**（用户明确纠正已有记录的字段）→ `action: update`，标注旧值 → 新值与修正依据；
   - **疑似重复**（与已有记录高度相似）→ 不创建新记录；在回复中说明候选记录并询问用户是"补充到已有记录"还是"确认新建"；
   - **不得因为用户提供了新信息就默认创建新记录**。
4. **保存原始输入**（允许，无需确认）：
   - 文本输入：原文逐字保存到 `00_Inbox/Raw/<YYYYMMDD>-<slug>.md`（不润色）；
   - 文件/图片：原格式保存到 `00_Inbox/Raw/<YYYYMMDD>-<slug>.<ext>`；
   - 用户提供的证明材料副本：保存到 `03_Evidence/<category>/<YYYYMMDD>-<slug>.<ext>`，并写入 `evidence`；
   - 已有相同 raw 文件时不重复保存，直接引用。
5. **提取结构化信息**：严格来自用户输入与原始材料，按 `shared/DATA_MODEL.md` 草稿结构填写 `proposed`（`type`、`title`、`dates`、`summary`、`fields`、`relations`、草稿正文）。
6. **标注不确定性与缺失**：
   - 缺失字段、歧义表述、模糊日期、不确定角色 → 写入 `uncertainties`（`field` / `issue` / `question`）或 `open_questions`；
   - **不得把推测内容写进 `proposed` 当作事实**。
7. **识别潜在关联**：与已有记录的可能关系写进 `proposed.relations`（仅当用户输入明确支持，如"这个项目同时获得了……"）；不确定的放在 `open_questions`。
8. **给出隐私建议**：`visibility_suggestion`（基于内容；拿不准时用 `private`），正式值以用户确认为准。
9. **写入待审核草稿**：`00_Inbox/Drafts/<draft_id>.md`，`draft_id = draft-<YYYYMMDD>-<NNN>`；`draft_status: pending_review`。
10. **输出草稿摘要并等待确认**：说明 action、目标（或新记录建议类型）、提取的关键字段、不确定项（逐条列出问题）、建议关联与隐私建议，并明确"等待确认，尚未写入正式档案"。
11. **用户确认后（Convert）**：
    - 应用用户在确认中给出的修改/补充/answers；用户未回答的 uncertainty 保持原状并提示；
    - `action: create`：分配新 ID（同前缀递增，不复用）；写入 `01_Records/<dir>/<id>.md` 或 `02_Reflections/<id>.md`；`status: verified`；`visibility` 取用户确认值（未明确时用 CONFIG 的 `default_visibility`，默认 `private`）；`created_at` = `updated_at` = 当前时间；`sources` 至少含用户陈述 + raw 文件引用；
    - `action: update`：按 §3 Maintain 的修改流程执行（读文件、判定重要修改、保存旧版、展示确认、最小改动）；
    - 草稿 front matter 改 `draft_status: accepted`；草稿文件保留；
    - 追加 CHANGELOG（含 draft_id）；重建/更新 INDEX。
12. **用户拒绝草稿**：草稿改 `draft_status: rejected`（记录拒绝原因）；raw 与证据保留；不进入正式档案；不反复复议。
13. 回复确认结果：写入的正式文件路径、记录 ID、CHANGELOG 与 INDEX 已更新。

---

## §3 Maintain（维护）

**通用规则**：
- 修改前必须**读取目标记录全文**，确定变更范围。
- **用户只要求修改某个字段时，不得顺便修改其他字段**。
- 修改正式档案一律先展示"旧值 → 新值"与影响，确认后执行。
- 只改动目标字段 + `updated_at`；其余字段与正文保持原样（不重新序列化无关内容）。
- "新增记录"走 §2 Capture 流程。

### 3.1 重要修改 vs 普通修改

| 类别 | 范围 | 历史处理 |
|---|---|---|
| **重要修改** | `title`、`dates`、`type`、`visibility`、`status` 变更；`fields` 中任何事实字段的增删改；`relations` 增删；正文中事实内容的增删改（数字、角色、时间、机构、成果）；合并、归档、取消归档 | 修改前把当前完整文件保存为 `04_Archive_History/Revisions/<id>__<YYYYMMDD-HHMMSS>.md` |
| **普通修改** | `summary` 措辞调整且不改变事实；`tags` 增删；错别字/格式修正；非事实性 `extensions` | 不保存完整旧版，仅在 CHANGELOG 记录前后差异 |

- 无法确定是否重要 → 按重要修改处理。
- 删除记录不写 revisions，而是保存快照到 `04_Archive_History/Snapshots/`（见 3.6）。

### 3.2 修改字段（Modify）

1. 读取目标记录文件，核对 `id` 与请求一致。
2. 确定变更集（只含用户要求的字段；如用户表述模糊，先问清要改哪条记录、哪个字段）。
3. 判定重要/普通修改；重要修改先保存旧版本 copy 到 `revisions/`。
4. 展示确认（`core/PERMISSIONS.md` 第 3 节格式）。
5. 用户确认后：修改目标字段并更新 `updated_at`；其他内容不变。
6. 追加 CHANGELOG 条目（字段、旧值、新值、原因、修订文件名、确认状态）。
7. 更新 INDEX（可重建）。

### 3.3 建立关联（Add / Remove relation）

- 目标记录与关联记录都必须存在且为正式记录；`relation` 必须在词表内。
- 属于重要修改（`relations` 变化）：保存旧版 → 展示并确认 → 写入本端记录的 `relations` → CHANGELOG → INDEX。
- 不要求修改对方记录；若用户希望双向声明，那是对方记录的另一笔修改，单独确认。

### 3.4 调整分类（Change type / directory）

- 修改 `type`：需同步检查新类型的必填扩展字段；属于重要修改。
- 文件移动到新类型对应的目录并保持 `<id>.md` 文件名；**现有 ID 不因分类调整而改变**（前缀与 type 不一致时作为遗留 ID 报告 INFO，或经用户确认后按"新建 + supersedes 旧记录"方式处理——默认保留原 ID，在 CHANGELOG 说明）。
- 保存旧版、展示确认、更新 INDEX、CHANGELOG。

### 3.5 合并（Merge）——需明确确认

1. 检索并列出疑似重复记录；由用户确认合并对象：保留记录（primary）与被合并记录（duplicate）。
2. 生成合并方案：逐字段展示 primary 与 duplicate 的值；冲突字段列出差异并请用户逐项裁决（Agent 不擅自选值）。
3. 展示明确确认请求：primary、duplicate、合并后的字段取值、duplicate 文件将被移除、duplicate 会保存快照、primary 旧版本会保存修订。
4. 用户明确确认后执行：
   - 保存快照：
     - duplicate 当前版本保存到 `04_Archive_History/Snapshots/<dup-id>__<YYYYMMDD-HHMMSS>.snapshot.md`；
     - primary 当前版本保存到 `04_Archive_History/Revisions/<primary-id>__<YYYYMMDD-HHMMSS>.md`（重要修改）；
   - 合并结果写入 primary：合并 `fields`、`sources`、`evidence`、`relations`、`tags`，正文合并（仅用户裁定的内容），删除重复的 relation，更新 `updated_at`；
   - 从正式目录移除 duplicate 文件；duplicate 的 ID 永不复用；
   - 检查其他记录中指向 duplicate 的 `relations`：列出并询问用户是否一并改指向 primary（改其他记录需另行确认，不擅自改）；
   - CHANGELOG 记录 `merge: <duplicate> → <primary>` 及快照文件名；更新 INDEX。
5. 用户拒绝或回复含糊 → 不执行，重新确认。

### 3.6 归档 / 取消归档（Archive / Restore）

- **归档**：`status: verified → archived`，保留原目录与原文件；属于重要修改（保存旧版、展示确认、CHANGELOG、INDEX）。归档后默认检索不包含该记录，明确要求时可查询。
- **取消归档**：`archived → verified`，同样按重要修改流程。

### 3.7 删除（Delete）——需明确确认

1. 用户提出删除意图 → 读取目标记录；检索其他记录中指向该 ID 的 `relations`（受影响引用列表）。
2. 展示明确确认请求，包含：目标 ID、标题、文件路径、被引用情况、后果（文件从正式档案移除；快照保存于 `04_Archive_History/Snapshots/`；ID 永不复用）。
3. 用户回复必须明确指向该删除操作；若含糊（如"嗯""你看着办"）→ 重新询问明确确认，**不执行**。
4. 明确确认后执行：
   - 保存快照 `04_Archive_History/Snapshots/<id>__<YYYYMMDD-HHMMSS>.snapshot.md`（完整原文）；
   - 删除正式记录文件；
   - CHANGELOG 记录删除（含快照文件名、原因、确认方式）；INDEX 更新；
   - 若存在引用该 ID 的其他记录：在回复中列出（不擅自修改），并提示将触发校验 V-10，可询问是否处理。

### 3.8 修改用户配置 / Schema

- 修改 `CONFIG.yaml` 或 `SCHEMA.yaml`（如启用 Portfolio Generator、添加自定义扩展、调整默认隐私等级）：
  1. 展示变更内容与影响；
  2. 请求确认；
  3. 确认后写入、更新 `updated_at`，追加 CHANGELOG；
  4. 不得写入违反 `core/PERMISSIONS.md` 第 5 节的值（如 `default_visibility: public_candidate`），遇到应拒绝并说明。

### CHANGELOG 条目格式（`06_System/CHANGELOG.md`）

```markdown
## 2026-12-27T15:30:00+08:00 — Create `res-001`
- action: create
- file: 01_Records/Research/res-001.md
- draft: draft-20261227-001
- visibility: private
- confirmed: yes

## 2026-12-27T15:45:00+08:00 — Modify `res-001`
- field: fields.contribution
- old: 负责固相合成实验与产物纯化
- new: 负责固相合成实验、产物纯化与表征
- reason: 用户补充修正
- revision: 04_Archive_History/Revisions/res-001__20261227-154500.md
- confirmed: yes

## 2026-12-27T16:10:00+08:00 — Merge `res-002` → `res-001`
- snapshot: 04_Archive_History/Snapshots/res-002__20261227-161000.snapshot.md
- primary_revision: 04_Archive_History/Revisions/res-001__20261227-161000.md
- confirmed: explicit

## 2026-12-27T16:20:00+08:00 — Delete `skill-001`
- snapshot: 04_Archive_History/Snapshots/skill-001__20261227-162000.snapshot.md
- reason: 用户要求删除测试记录
- confirmed: explicit
```

### INDEX 结构（`06_System/INDEX.md`）

```markdown
# Archive Index

> 派生导航索引，不是事实依据；与正式记录冲突时以正式记录为准。最近重建：<ISO 8601>

## 正式记录总览

| id | type | title | dates | status | visibility | path |
|---|---|---|---|---|---|---|
| res-001 | research | ... | 2025-03 ~ 2025-08 | verified | private | 01_Records/Research/res-001.md |

## 待审核草稿

| draft_id | action | target_record | type | title | created_at |
|---|---|---|---|---|---|
| draft-20261227-001 | create | - | research | ... | 2026-12-27T15:00:00+08:00 |

## 已拒绝的归档建议

| 主题 | 日期 | 说明 |
|---|---|---|
| （无） | | |
```

- INDEX 必须如实反映正式记录（Validate V-16 检查）。
- "已拒绝的归档建议"记录用户拒绝过归档建议的主题与日期，避免重复建议；后续同类建议不再提出。

---

## §4 Retrieve（检索）

**输入**：自然语言查询（如"所有科研经历"、"某项目相关的成果"、"2025 年的获奖"、"能支持某申请的经历"、"某记录对应的证明材料"）。

**步骤**：

1. **解析查询意图**：type、关键词、时间范围、机构/角色、关联记录、status、visibility 等条件；意图不明确时先澄清（或给出按最直接理解的结果并注明理解方式）。
2. **定位候选**：用 `06_System/INDEX.md` 筛选候选记录与路径（INDEX 只做导航）。
3. **验证**：打开候选正式记录文件，以记录内容作为事实依据；必要时在同目录 grep 补充查找 INDEX 遗漏的记录。
4. **检索范围（默认）**：
   - 仅 `status: verified` 的正式记录；
   - `status: archived` 默认不包含，用户明确要求"全部/包括归档"时才纳入并标注；
   - `00_Inbox/Drafts/` 草稿默认不参与（用户要求查看草稿/待确认内容时单独列出并标明"草稿，未确认"）。
5. **返回结果**：每条匹配记录给出：
   ```
   - [res-001] 标题（type: research | dates: 2025-03 ~ 2025-08 | status: verified | visibility: private）
     路径：01_Records/Research/res-001.md
     摘要：<summary>
     来源：sources（ref 列表）；证据：evidence（path 列表）
   ```
   - 多条件汇总（如"某项目相关成果"）时，按 relations 展开关联记录并逐条给出溯源。
6. **溯源要求**：任何事实性回答必须能指回记录 ID/路径与来源/证据；不得基于记忆或推测补充记录中不存在的内容。
7. **无结果**：明确说明"档案中没有匹配的正式记录"，不得猜测；可建议是否 Capture 新信息（转 §2 / Proactive）。
8. 若发现 INDEX 与记录不一致 → 说明并以正式记录为准，可重建 INDEX（V-16）。

---

## §5 Validate（校验）

**输入**：用户请求检查档案（或初始化后自动执行一次）。

**步骤**：

1. 读取 `06_System/SCHEMA.yaml` 与 `shared/VALIDATION_RULES.md`。
2. 枚举：`01_Records/`、`02_Reflections/` 下全部文件；`00_Inbox/Drafts/` 下草稿；`06_System/CONFIG.yaml`、`SCHEMA.yaml`、`INDEX.md`；`00_Inbox/Raw/`、`03_Evidence/`、`04_Archive_History/` 供引用校验。
3. 逐条执行 V-01 ~ V-20 及补充检查（缺失字段、ID 重复、相似重复、日期冲突、关系失效、来源不可追溯、隐私等级缺失、未确认内容进入正式档案、INDEX 一致性等）。
4. 汇总并输出报告（格式见 `shared/VALIDATION_RULES.md` 第 4 节）。
5. 对每个 ERROR/WARNING 给出"建议处理"，但不自动修复；把无法判断的问题列入"需人工判断"。
6. 用户要求修复时：对每个问题展示修复方案，确认后走 §3 Maintain 流程逐项执行（INDEX 重建除外，可直接执行并告知）。

---

## §6 Proactive（主动维护建议）

**触发时机**：处理用户的其他任务时，遇到可能值得归档的个人经历、成果或长期信息（如新项目、新论文、获奖、技能、反思），且当前任务并非归档请求。

**规则**：

1. **不打断任务**：在回复末尾用 1~3 行简短说明，不展开、不替用户决定。
2. **不自动写入正式档案**：只能给出建议，或（用户表达"帮我记一下"且信息足够时）创建 `00_Inbox/Drafts/` 待审核草稿。
3. **判断标准**：与个人经历/成果/长期信息相关且具体可核；普通聊天、临时想法、不可核验内容不作为归档建议；有疑问 → 用一句话询问用户，而不是自作主张。
4. **不重复**：先检查 `06_System/INDEX.md` 的"已拒绝的归档建议"与 `00_Inbox/Drafts/`，已拒绝的主题不再提议，已有草稿不重复建。
5. **用户拒绝**：在 `06_System/INDEX.md` 的"已拒绝的归档建议"中追加一行（主题、日期、说明），并简短告知用户"已记下，不再重复建议"。
6. **用户接受**：转入 §2 Capture 完整流程（保存原始输入、生成草稿、等待确认）。
7. 同一会话中最多提出一次同一主题的建议。
