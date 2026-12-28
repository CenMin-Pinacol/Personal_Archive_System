# Archive Manager 工作流（Workflows）

本文件定义 Archive Manager 的全部工作流：Initialize、Intake、Review、Conversion（三者合称原 Capture 流程，见 §2）、Maintain、Retrieve、Validate、Proactive。所有步骤均受 `core/PERMISSIONS.md` 与 `shared/` 规范（含 `shared/INFORMATION_GOVERNANCE.md`）约束。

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
01_Records/Awards/  01_Records/Publications/  01_Records/Academic_Records/  01_Records/Other/
02_Reflections/
03_Evidence/Certificates/  03_Evidence/Reports/  03_Evidence/Publications/  03_Evidence/Other/
04_Archive_History/Revisions/  04_Archive_History/Snapshots/
05_Exports/Resumes/  05_Exports/Statements/  05_Exports/Portfolios/
06_System/
```

6. **生成 06_System 文件**（仅当对应文件不存在时；已存在一律不覆盖）：
   - `06_System/CONFIG.yaml` ← 基于 `templates/CONFIG_TEMPLATE.yaml`，填入 `archive_name`（用户未给则用根目录名）、`created_at`/`updated_at`、`timezone`（询问或默认 `Asia/Shanghai`）；`modules.public_archive_manager.enabled: false`；`privacy.default_visibility: private`。
   - `06_System/SCHEMA.yaml` ← 基于 `templates/SCHEMA_TEMPLATE.yaml`，填入 `updated_at`。
   - `06_System/CHANGELOG.md` ← 新建并追加初始化条目（格式见下方"CHANGELOG 条目格式"）。
   - `06_System/INDEX.md` ← 新建空索引（结构见下方"INDEX 结构"）。
  - `06_System/INTAKE_LOG.md` 为可选文件，不在初始化时强制创建（首次 Intake 时按需创建，见 §2.1）。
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

## §2 Intake / Review / Conversion（采集、审核与转换）

信息治理前置（`shared/INFORMATION_GOVERNANCE.md`）对 §2 全部小节生效。三节相对独立：Intake 只产出草稿与材料；Review 只变更草稿状态；Conversion 只处理 `accepted` 草稿并在用户确认后写入正式档案。

### §2.1 Intake（采集 → 草稿）

**触发**：用户提供一段个人经历、成果或相关材料（文字、文件、图片说明等），或在已授权来源内发起资料驱动的采集任务。

**步骤**：

0. **治理闸门（必须在读取/处理/写入之前完成）**：
   - **Source Authorization**：确定来源属 Persistent Source（`CONFIG.sources.persistent`，默认 `read/process`）或 Temporary Source（本次任务授权，不写入 CONFIG）；`read` 与 `process` 分开判断；未授权来源不读取、不处理；**资料检索授权 ≠ 归档授权**。
   - **Restriction Evaluation**：检查 `CONFIG.source_restrictions`（Global Exclusion → Source-level → Content-level；权限不明确不视为允许）；被禁止的动作（archive/quote/export 等）不得执行；不得通过重新粘贴或其他采集路径绕过。
   - **Sensitivity Assessment**：对来源内容判定 S0/S1/S2；S2 默认不采集、不复制、不归档（仅用户明确的 scoped 例外 `sensitivity_exceptions`）；认证凭证（密码/API Key/Token）永远禁止进入档案；S1 最小化采集并限制访问/导出。
   - 仅有 `read/process` 授权时，可在会话内理解/回答，**不得**把内容写入 Draft/Raw/Evidence。
1. **识别信息类型**：按 `shared/RECORD_TYPES.md` 判定 type；一段输入包含多个独立事实时拆分为多条草稿（如经历 + 奖项 + 论文），并标注建议关联；学业成绩/排名等可用 `academic_record`。
2. **检索授权来源与已有记录**：按任务目标检索已授权的 Persistent Sources（`CONFIG.sources.persistent`）与本次指定的 Temporary Sources（须已通过步骤 0 治理闸门）；读取 `06_System/INDEX.md` 定位候选并打开正式记录核对（INDEX 仅导航，记录为事实依据）；在 `01_Records/`、`02_Reflections/` 检索；同时检查 `00_Inbox/Drafts/` 已有相关草稿。检索授权不等于归档/修改授权——仅 `read/process` 时只读理解，不落盘。
3. **判断操作**：
   - **新增**（无相关已有记录）→ `action: create`；
   - **补充**（已有相关记录，新信息是对其的补充）→ `action: update`，`target_record: <id>`，只把新增/修正内容放进 `proposed`；
   - **修正**（用户明确纠正已有记录的字段）→ `action: update`，标注旧值 → 新值与修正依据；
   - **疑似重复**（与已有记录高度相似）→ 不创建新记录；在回复中说明候选记录并询问用户是"补充到已有记录"还是"确认新建"；
   - **不得因为用户提供了新信息就默认创建新记录**；
   - 已有记录的补充/纠正等 Update 类型判定（事实纠正 / 信息补充 / 状态变化 / 观点变化）与两条入口见 §7.2；观点变化不得按普通修改直接覆盖旧反思。
4. **保存原始输入（经筛选的最小化快照）**：
   - 仅保存必需输入；S2 默认不保存、凭证不保存；无法安全脱敏 → 保留受控来源引用，不强行复制；
   - 文本输入：原文逐字保存到 `00_Inbox/Raw/<YYYYMMDD>-<slug>.md`（不润色）；文件/图片：原格式保存到 `00_Inbox/Raw/<YYYYMMDD>-<slug>.<ext>`；
   - 证明材料副本：仅保存证明 Claim 必需的材料到 `03_Evidence/<category>/<YYYYMMDD>-<slug>.<ext>`，并写入 `evidence`；
   - 外部来源（Persistent/Temporary）材料须复制/摘录到 Raw/Evidence 后再以档案内相对路径引用；来源标识只记在 Draft `intake` 与 Intake Log；
   - 已有相同 raw 文件时不重复保存，直接引用。
5. **Claim 提取与依据/核验标注（Basis & Verification）**：
   - 把输入拆为原子化 Claim（`id`、`statement`），逐条**独立**标注 `basis`（`primary_source` / `user_statement` / `multiple_sources` / `agent_inference`）与 `verification_status`（`verified` / `user_confirmed` / `pending` / `conflicted`）；两维度不固定映射；
   - `agent_inference` 不得写进 `proposed` 当作事实；用户未反对 ≠ 用户确认；`verified` 须有外部依据（`primary_source`/`multiple_sources` 且 evidence 可追溯）；`user_confirmed` 与 `verified` 区分；
   - Claim 通过 `sources`/`evidence` 复用草稿的 `source_raw`/`proposed.sources`/`evidence` 引用。
6. **冲突检测（Conflict Detection）**：比较 `object` / `time_range` / `definition`（口径）/ `unit` / `calculation`；口径不同记为 `scope_difference` / `time_difference` / `definition_difference` 并标 `not_a_conflict`；真正冲突保留全部原始 Claim/数值/来源、不擅自裁定（`conflicts[]`，见 `shared/INFORMATION_GOVERNANCE.md` §4）。
7. **结构化字段**：严格来自用户输入与已经授权的原始材料，按 `shared/DATA_MODEL.md` §8 填写 `proposed`（`type`、`title`、`dates`、`summary`、`tags`、`fields`、`sources`、`evidence`、`relations`、草稿正文）；日期可带 `precision`（day/month/year/academic_year/range）。
8. **标注不确定性与四类信息状态**：缺失/歧义/模糊日期/不确定角色 → `uncertainties`（`field` / `status: pending|unknown|not_applicable` / `issue` / `question`）或 `open_questions`；**不得把推测内容写进 `proposed` 当作事实**。
9. **识别潜在关联**：与已有记录/同批草稿的潜在关系写进 `proposed.relations`（已有正式记录用正式 ID；尚未正式存在的对象用目标草稿的 `draft-…` 引用，见 §2.3）；不确定的放在 `open_questions`；关联须有明确事实依据，理由与方向说明见 §3.3 / §7.3。
10. **给出隐私与敏感建议**：`visibility_suggestion`（拿不准用 `private`）与 `sensitivity_suggestion`（S0/S1/S2，缺省 S0）；正式值以用户确认为准。
11. **写入待审核草稿**：`00_Inbox/Drafts/<draft_id>.md`，`draft_id = draft-<YYYYMMDD>-<NNN>`；`draft_status: pending_review`；写入 `claims`、`conflicts`、`intake`、`uncertainties` 等（结构见 `shared/DATA_MODEL.md` §8）。**不写正式档案，不分配正式 ID。**
12. **追加简要 Intake Log**：向 `06_System/INTAKE_LOG.md` 追加一条（`intake_id`、task、sources、restrictions_checked、drafts、outcome；≤10 行；不写内容/S2/凭证）；草稿 `intake.intake_id` 引用之。
13. **更新 INDEX 草稿汇总**（派生）并输出草稿摘要给用户：列出拟创建/更新的对象、关键字段、`claims` 的 basis/verification_status、待确认/未知/不适用项、冲突、建议关联、隐私/敏感性建议，并明确"等待审核，尚未写入正式档案"；任务结束按 §7.5 输出小结。

### §2.2 Review（审核草稿）

**触发**：用户审阅草稿并作出 接受 / 修改 / 拒绝 / 暂缓 的决定。

**步骤**：

1. 展示草稿（或批量清单）：标题/类型/关键字段、四类信息状态（已确认 / 待确认 / 未知 / 不适用）、`claims` 的 basis/verification_status、`conflicts` 及选项、`sensitivity_suggestion`、`visibility_suggestion`。
2. 记录用户决定并更新 `draft_status`：
   - **接受** → `accepted`（用户确认草稿内容，允许进入 Conversion；**尚未写正式记录**）；
   - **修改** → `needs_revision`；Agent 仅修改用户指定的点，更新草稿后置回 `pending_review` 并重新展示确认；
   - **拒绝** → `rejected`（不进入正式档案；Raw/Evidence 保留；可记录原因于 `review_notes`）；
   - **暂缓** → `deferred`（保留在草稿池；日后可重新打开 → `pending_review`）；
   - `accepted` 在转换前用户可撤回 → `pending_review` / `deferred`。
3. 草稿文件保留作为审计轨迹；不因修改而删除原始草稿内容（可用 `updated_at`/`review_notes` 记录变更）。
4. 每次状态变化后重建/更新 `06_System/INDEX.md` 的草稿状态汇总（派生，允许直接重建）。
5. 不直接写正式档案；不分配正式 ID。被拒绝/暂缓的草稿不进入 Conversion。

### §2.3 Conversion（计划式转换）

**触发**：用户要求将 `accepted` 草稿转为正式记录（可批量或单条；**单条 = N=1 的同一流程**，不再"确认即直接写入"）。

**流程**：Preflight → Conversion Plan → User Confirmation → Execution → Integrity Check。

1. **Preflight（只读预检，不写任何文件）**：
   - 范围：`draft_status: accepted` 的草稿（默认全部，或用户指定子集）；非 accepted 不转换（提示先 Review）。
   - 逐条检查：
     - YAML/结构可解析；`proposed` 具备核心必需字段（type/title/dates/summary）、正文非空；type 合法、目录映射存在；`academic_record` 符合其字段要求；
     - 来源/证据路径存在（V-11/V-12）；
     - 关系：指向 `draft-*` 的引用目标存在于本次转换范围（或映射可得）；指向正式 ID 的存在；`action: update` 的 `target_record` 存在；
     - 治理：`claims` 中 `pending`/`conflicted` 未解决而将作为事实写入 → 阻断；`agent_inference` 进入事实类记录而未获用户确认 → 阻断；`sensitivity` S2 无匹配例外或来源限制禁止 archive → 阻断；
     - 与现有正式记录/同批草稿高度相似（V-13）→ WARNING 展示给用户；
     - 缺少类型必填扩展字段（V-14）→ WARNING（可在 Plan 中由用户确认接受，或先补全）；
     - 幂等：草稿已 `archived` / CHANGELOG 已有 / 正式文件已存在 → 跳过或阻止。
2. **Conversion Plan（展示给用户）**：

```text
== CONVERSION PLAN ==
plan_id: conv-<YYYYMMDD>-NNN
scope: N accepted drafts
| order | draft_id | action | planned_formal_id | type | title | target_record |
| 1 | draft-… | create | edu-001 | education | … | - |
关系回填：draft-… ↔ draft-… → 正式 ID；已有正式引用保持不变
更新草稿（action=update）：预计变更字段（old → new）+ revisions
将写入：记录文件清单、CHANGELOG 条目、INDEX 重建、Draft → archived（converted_to）
警告 / 需用户裁决：…
```

   - Draft 不提前占用正式 ID：`planned_formal_id` 仅存在于 Plan；用户确认后的 Execution 阶段才分配并写入。
3. **User Confirmation**：按 `core/PERMISSIONS.md` 的「展示变更并确认」取得用户明确确认（含映射、关系回填、写入清单、影响）；含糊或未回复不执行。
4. **Execution**：
   - 复核草稿自 Plan 后未被修改（状态/内容），否则中止并重新 Preflight/Plan；
   - 分配最终正式 ID（规则见下方"ID 与关系规则"）：前缀独立递增，基于已有记录与 CHANGELOG 中历史最大序号 +1，不复用；按 Plan `order` 分配；
   - `create`：写入 `01_Records/<dir>/<id>.md` 或 `02_Reflections/<id>.md`（`status: verified`、`visibility` 取用户确认值、`sensitivity` 取确认值、`created_at = updated_at` 当前时间；`claims` 只保留经确认的结论，`pending`/`conflicted` 不入事实正文）；
   - `update`：按 §3 Maintain 规则（读文件 → 重要/普通修改判定 → 重要修改前保存 `04_Archive_History/Revisions/` → 只改确认字段 + `updated_at`）；
   - 自动回填 Relations：草稿内 `draft-*` 引用替换为正式 ID；已有正式 ID 保留；
   - 更新 Draft：`draft_status: archived`，`converted_to: <formal-id>`；
   - 追加 `06_System/CHANGELOG.md`（沿用现有格式，含 `draft: draft-…`）；
   - 重建 `06_System/INDEX.md`。
5. **Integrity Check**：
   - 计划内文件全部存在、ID 与 Plan 一致、无重复；记录可解析（V-01/V-02 等）；relations 全部可解析（V-10）；
   - 对应 Draft 为 `archived` 且 `converted_to` 指向存在记录；CHANGELOG 有对应条目；INDEX 与记录/草稿一致；
   - 未修改其他非计划文件；输出 PASS/FAIL 报告。
6. **失败处理（不引入数据库事务）**：
   - 任何一步失败立即停止后续写入；
   - **先检查已有写入结果**（列出已写记录/修订/Draft 状态/CHANGELOG/INDEX 变化，不凭记忆）；
   - 不自动删除或回滚；向用户报告现场与选项：继续转换剩余草稿（重新 Preflight 后确认）/ 走 Maintain 修复 / 如需移除错误新建记录按 Delete 规则（明确确认 + snapshot）；
   - 重试前 Preflight 的幂等检查跳过已 `archived`/已存在文件的草稿。

**ID 与关系规则（Conversion 适用）**：`<prefix>-<NNN>`（前缀表见 `shared/DATA_MODEL.md` §7，含 `acad`）；Draft 不占用正式 ID；指向未正式记录对象的 `relations[].record` 用 `draft-<id>` 引用（替代预分配 ID 占位）；转换时按 Plan 映射回填为正式 ID；Draft↔Formal 映射持久化于 Draft `converted_to` 与 `CHANGELOG.md` 的 `draft:` 字段（不新建映射表）。

---

## §3 Maintain（维护）

**通用规则**：
- 修改前必须**读取目标记录全文**，确定变更范围。
- **用户只要求修改某个字段时，不得顺便修改其他字段**。
- 修改正式档案一律先展示"旧值 → 新值"与影响，确认后执行。
- 只改动目标字段 + `updated_at`；其余字段与正文保持原样（不重新序列化无关内容）。
- "新增记录"不再直接写入：采集走 §2.1 Intake 生成草稿 → 用户审核（§2.2 Review）→ 经 §2.3 Conversion 计划确认后写入正式记录。
- 已有正式记录的重要修改若来自用户新提供的信息，同样先进入草稿（`action: update`），经 Conversion 执行；Maintain 仅处理用户直接发起的修改/关联/分类/合并/归档/删除/配置变更。
- 日常 Update 的类型判定（事实纠正 / 信息补充 / 状态变化 / 观点变化）与两条入口见 §7.2：新信息/新进展/纠正默认走 `action: update` 草稿；用户对已有记录明确字段的直接修改指令可走 §3.2 Maintain；两条路径都必须先展示"旧值 → 新值"并确认，重要修改保存 revisions 并记 CHANGELOG；观点变化不得覆盖旧反思原文。

### 3.1 重要修改 vs 普通修改

| 类别 | 范围 | 历史处理 |
|---|---|---|
| **重要修改** | `title`、`dates`、`type`、`visibility`、`status` 变更；`fields` 中任何事实字段的增删改；`relations` 增删；正文中事实内容的增删改（数字、角色、时间、机构、成果）；合并、归档、取消归档 | 修改前把当前完整文件保存为 `04_Archive_History/Revisions/<id>__<YYYYMMDD-HHMMSS>.md` |
| **普通修改** | `summary` 措辞调整且不改变事实；`tags` 增删；错别字/格式修正；非事实性 `extensions` | 不保存完整旧版，仅在 CHANGELOG 记录前后差异 |

- 无法确定是否重要 → 按重要修改处理。
- 删除记录不写 revisions，而是保存快照到 `04_Archive_History/Snapshots/`（见 3.6）。

### 3.2 修改字段（Modify）

1. 读取目标记录文件，核对 `id` 与请求一致；判定改动类型（事实纠正 / 信息补充 / 状态变化 / 观点变化，见 §7.2）；观点变化不得按普通修改直接覆盖旧反思原文。
2. 确定变更集（只含用户要求的字段；如用户表述模糊，先问清要改哪条记录、哪个字段）；保留必要的原始来源与历史信息，不覆盖有历史价值的内容。
3. 判定重要/普通修改；重要修改先保存旧版本 copy 到 `revisions/`。
4. 展示确认（`core/PERMISSIONS.md` 第 3 节格式）：必须给出"旧值 → 新值"对比、修改依据（原因/来源）与影响；观点变化按 §7.2 特别处理。
5. 用户确认后：修改目标字段并更新 `updated_at`；其他内容不变。
6. 追加 CHANGELOG 条目（字段、旧值、新值、原因、修订文件名、确认状态）。
7. 更新 INDEX（可重建）；任务结束按 §7.5 输出小结。

### 3.3 建立关联（Add / Remove relation）

- **事实依据**：关联必须基于明确事实依据（用户明确陈述，或已确认记录/来源中的事实）；提议时向用户说明关联理由、方向（A → B）与影响的记录；**不得为了提高关联数量而建立没有实际意义的关系**，无法说明依据时只询问、不建立。
- **有效性检查**：本端记录与目标记录都必须存在且为正式记录；`relation` 必须在词表内；不得指向自身；写入后执行 V-10 检查。`note` 记录关联理由（可选项，不新增必填字段）。
- **确认与历史**：属于重要修改（`relations` 变化）：保存旧版 → 展示关联理由、方向与变更并确认 → 写入本端记录的 `relations` → CHANGELOG → INDEX。
- **双向关系**：不要求修改对方记录，不自动镜像或推导反向关系；若用户希望双向声明，两笔修改（A→B 与 B→A）分别展示、分别确认、各自保存 revision 与记录 CHANGELOG。
- **草稿路径**：关联建议随新建/更新草稿出现时写入 `proposed.relations`（同批草稿用 `draft-*` 引用），在 Review/Conversion Plan 中由用户一并确认后回填正式 ID。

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

- 修改 `CONFIG.yaml` 或 `SCHEMA.yaml`（如启用 Public Archive Manager（配置键 `modules.public_archive_manager.enabled`）、添加自定义扩展、调整默认隐私等级）：
  1. 展示变更内容与影响；
  2. 请求确认；
  3. 确认后写入、更新 `updated_at`，追加 CHANGELOG；
  4. 不得写入违反 `core/PERMISSIONS.md` 第 5 节的值（如 `default_visibility: public_candidate`），遇到应拒绝并说明。

### 3.9 登记 / 撤销来源限制与敏感例外（Restriction Registry）

适用对象：`CONFIG.yaml` 的 `source_restrictions[]`（来源级 / 内容级权限限制）与 `sensitivity_exceptions[]`（S2 的 scoped 例外）。规则细节见 `shared/INFORMATION_GOVERNANCE.md` §2、§3。

1. **登记禁止项**（用户明确指示"某来源/某内容不得用于某动作"）：按"展示变更并确认"展示将写入的条目（来源标识、`scope`、`action`、值 `prohibited`、原因/范围、是否 Global Exclusion）→ 确认后写入 CONFIG（更新 `updated_at`）→ 追加 CHANGELOG → 告知用户已生效并说明影响范围。
   - 用户明确指示登记**禁止**项时可执行并告知；**放宽/撤销**限制、或登记 S2 例外（`sensitivity_exceptions`，必须限定 scope 与动作，不得覆盖凭证禁令）一律先确认。
2. **生效检查**：登记后，所有来源授权 / 限制评估在读取、处理、归档、引用、导出前均按新限制执行（Global Exclusion 最高）。
3. **撤销限制**：确认后移除或调整条目，并在 CHANGELOG 记录；**撤销不等于自动恢复**：此前因限制未采集/未处理的内容，须重新执行来源授权与限制评估后才能采集/处理。
4. 不得通过手工编辑 CONFIG 之外的方式（如重新粘贴、改名、其他路径）绕过已登记限制。

### 3.10 冲突处理（Conflict Handling）

适用于草稿 `conflicts[]` 与记录间事实冲突（规则见 `shared/INFORMATION_GOVERNANCE.md` §4）：

1. 发现冲突（对象、时间范围、定义/口径、单位、计算方式不一致）→ 先按 `shared/INFORMATION_GOVERNANCE.md` §4 比较，确认是否属于 `scope_difference` / `time_difference` / `definition_difference`（属口径差异则记录并标 `not_a_conflict`）；确属冲突 → 保留全部原始 Claim/数值/来源，标注 `conflict_type`，`status: unresolved`。
2. Agent **不擅自裁定**最终值；向用户列出冲突双方/多方（数值、来源、时间、口径）与可选项，由用户选择或补充依据。
3. 用户裁决后：记录 `resolution`（结论、依据、`resolved_at`）并将 `status` 更新为 `resolved`，或按用户判断标 `not_a_conflict` / `superseded`（被新值取代时保留旧 Claim 及来源并标注 `superseded`）。
4. 冲突内容写入正式记录时：仅写入已解决的结论；`claims` 可保留已确认结论（含 `basis`/`verification_status`）；未解决冲突不得作为确定事实写入正文/`fields`。
5. 涉及已有正式记录的冲突修正 → 走 §3.2 修改字段（重要修改，保存旧版并确认）。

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

- Conversion 产生的 `create`/`update` 条目沿用上述格式：`draft: draft-<…>` 记录来源草稿（即 Draft→Formal 映射的持久化位置之一，另一处为 Draft 的 `converted_to`）。
- 修改正式记录的 `type`、`visibility`、`sensitivity`、`status`、`claims` 同样属于重要修改，需保存修订并记录。

### INDEX 结构（`06_System/INDEX.md`）

```markdown
# Archive Index

> 派生导航索引，不是事实依据；与正式记录冲突时以正式记录为准。最近重建：<ISO 8601>

## 正式记录总览

| id | type | title | dates | status | visibility | path |
|---|---|---|---|---|---|---|
| res-001 | research | ... | 2025-03 ~ 2025-08 | verified | private | 01_Records/Research/res-001.md |

## 草稿状态汇总

| draft_id | draft_status | action | target_record | type | title | updated_at |
|---|---|---|---|---|---|---|
| draft-20261227-001 | pending_review | create | - | research | ... | 2026-12-27T15:00:00+08:00 |
| draft-20261227-002 | accepted | create | - | award | ... | 2026-12-27T15:10:00+08:00 |

- 草稿状态计数：pending_review 1 / needs_revision 0 / accepted 1 / deferred 0 / rejected 0 / archived 0
```

- INDEX 是**纯派生导航数据**（记录总览 + 草稿状态汇总），可由脚本按正式记录与草稿 front matter 直接重建，无需逐条确认（重建后告知用户）；Validate V-16 / P2-V06 检查其一致性。
- 旧版档案的 `## 已拒绝的归档建议` 小节：自 v0.3 起迁出 INDEX，改由 `CONFIG.yaml` 的 `proactive.declined_topics` 保存；旧档案保留原小节仅作兼容读取（迁移时可将其内容转入 CONFIG 后移除，见 CHANGELOG）。
- INDEX 不记录 S1/S2 敏感信息或凭证信息；草稿汇总仅列导航字段。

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
   - `00_Inbox/Drafts/` 草稿默认不参与（用户要求查看草稿/待确认内容时单独列出并标明"草稿，未确认"及其 `draft_status`）。
5. **治理检查（返回前）**：
   - 逐条检查来源 `quote` 权限（含 `no_quote`）：禁止直接引用与可识别实质性复述；受限内容仅可概括其存在或提示“受来源限制，不引用”；
   - 标注每条事实的 `verification_status`（如 `verified` / `user_confirmed` / `pending` / `conflicted`）与 `basis`（如有 `claims`）；`user_confirmed` 与 `verified` 不得混写为同一状态；
   - `pending`/`conflicted`/`agent_inference` 内容在结果中单独标注，不表述为已验证事实；
   - 敏感等级 `S1`/`S2` 内容默认不在普通汇总中展开；用户明确要求且有权访问时才显示，并提示其敏感性。
6. **返回结果**：每条匹配记录给出：
   ```
   - [res-001] 标题（type: research | dates: 2025-03 ~ 2025-08 | status: verified | visibility: private | sensitivity: S0）
     路径：01_Records/Research/res-001.md
     摘要：<summary>
     来源：sources（ref 列表）；证据：evidence（path 列表）
     核验：verification_status（如有 claims 则逐条标注）
   ```
   - 多条件汇总（如"某项目相关成果"）时，按 relations 展开关联记录并逐条给出溯源。
7. **溯源要求**：任何事实性回答必须能指回记录 ID/路径与来源/证据；不得基于记忆或推测补充记录中不存在的内容。
8. **无结果**：明确说明"档案中没有匹配的正式记录"，不得猜测；可建议是否 Intake 新信息（转 §2.1 / Proactive）。
9. 若发现 INDEX 与记录不一致 → 说明并以正式记录为准，可重建 INDEX（V-16）。

---

## §5 Validate（校验）

**输入**：用户请求检查档案（或初始化后自动执行一次）。

**步骤**：

1. 读取 `06_System/SCHEMA.yaml` 与 `shared/VALIDATION_RULES.md`（含信息治理与 Phase 2 校验项）。
2. 枚举：`01_Records/`（含原 `Other/`、新 `Academic_Records/`）、`02_Reflections/` 下全部文件；`00_Inbox/Drafts/` 下草稿；`06_System/CONFIG.yaml`、`SCHEMA.yaml`、`INDEX.md`（可选 `INTAKE_LOG.md`）；`00_Inbox/Raw/`、`03_Evidence/`、`04_Archive_History/` 供引用校验。
3. 逐条执行 V-01 ~ V-20、IG-01 ~ IG-15（信息治理）、P2-V01 ~ P2-V09（Phase 2）及补充检查（缺失字段、ID 重复、相似重复、日期冲突、关系失效、来源不可追溯、隐私等级缺失、未确认内容进入正式档案、草稿状态合法性、草稿汇总一致性、INDEX 一致性、S2/凭证泄露、来源限制绕过、agent_inference 入档等）。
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
4. **不重复**：先检查 `06_System/CONFIG.yaml` 的 `proactive.declined_topics`（旧档案可兼容读取 INDEX 的"已拒绝的归档建议"小节）与 `00_Inbox/Drafts/`，已拒绝的主题不再提议，已有草稿不重复建。
5. **用户拒绝**：登记到 `CONFIG.yaml` 的 `proactive.declined_topics`（主题、日期、说明；按 §3.9 的登记流程，更新 `updated_at` 并追加 CHANGELOG），并简短告知用户"已记下，不再重复建议"。
6. **用户接受**：转入 §2.1 Intake 完整流程（治理闸门、最小化保存原始输入、提取 Claim、生成草稿、等待审核）。
7. 同一会话中最多提出一次同一主题的建议。

---

## §7 日常操作路由（Create / Update / Relate / Reflect）

本节是日常自然语言交互的统一入口，规定四类操作如何复用 §2、§3、§4 与 §6；**不新增模块、记录类型、字段或目录**。Agent 根据用户自然语言判断操作类型，不要求用户学习固定命令；任务类型不明确时先询问必要信息（哪条记录、新建还是补充、目标时间/角色等）。

### 7.1 路由总表

| 操作 | 典型触发 | 执行流程 | 写入边界 |
|---|---|---|---|
| **Create** 新增 | 用户提供新的经历、成果或材料 | 治理闸门与授权来源检索（Persistent/Temporary）→ 检索 Archive 查重 → §2.1 Intake（`action: create`）→ §2.2 Review → §2.3 Conversion | 只有用户确认 Conversion Plan 后才写入正式记录；**不得因用户提交材料就直接创建正式记录** |
| **Update** 修改 | 已有记录的新进展、补充、纠正或观点变化 | 先检索相关正式记录 → 判定改动类型（§7.2）→ 新信息默认 `action: update` 草稿 → Review → Conversion；明确的直接字段修改指令走 §3.2 Maintain | 展示"旧值 → 新值"并确认；不覆盖有历史价值的信息；重要修改保存 revisions + CHANGELOG |
| **Relate** 关联 | 发现或询问两个经历/项目/奖项等之间的关系 | 检索相关正式记录 → 判断事实依据 → 提出关联建议与理由（§3.3）→ 用户确认后更新；随草稿出现则写入 `proposed.relations` 并经 Conversion | 只建立有明确事实依据的关系；用户确认后才写入；不自动推导反向关系 |
| **Reflect** 反思 | 用户明确要求记录，或明确同意 Agent 的记录建议 | 判断适合性 → §2.1 Intake（`type: reflection`，保留原文 Raw）→ §2.2 Review → §2.3 Conversion | 保留用户原意与时间；不代写感悟；普通闲聊不自动创建；不转为客观事实或正式经历 |
| **Retrieve** 检索（非写入） | 仅查询/汇总/找材料 | §4 Retrieve（只读） | 不创建 Raw/Draft、不修改正式记录；**资料检索授权 ≠ 授权归档/修改** |

### 7.2 Update 的分类与处理规则

**先检索**：读取 INDEX 定位并打开可能需要更新的正式记录，同时检查相关草稿；确认目标记录 ID。

| 改动类型 | 识别 | 处理 |
|---|---|---|
| **事实纠正** | 用户指出旧记录与事实/新证据不符 | 新信息走 `action: update` 草稿（`target_record`），在草稿/Plan 中写明旧值 → 新值、修正依据与来源；保留原值于草稿审计轨迹、CHANGELOG 与 revision；不静默覆盖 |
| **信息补充** | 已有经历新增细节、成果、时间、证据等 | `action: update` 草稿，仅放新增/补充内容；不新建重复记录、不动无关字段；补充后的正文/字段在 Conversion 中按重要修改保存 revision |
| **状态变化** | 进行中 → 结束、时间/角色/身份等进展变化（如 `end: present` 改为具体日期） | `action: update` 草稿，更新 `dates`/`fields`/正文等；**注意**：记录顶层 `status` 仅表示档案生命周期（`verified`/`archived`），不是经历进展状态，不得用于表达进展；`archived` 变更走归档/取消归档规则 |
| **观点变化** | 仅针对 `reflection`/认知评价类内容 | 不覆盖旧反思原文与形成时间；优先新建新日期的 reflection 草稿并建议 `related_to`/`supersedes` 关联原反思；或在用户明确同意下于原反思追加带日期的更新段（重要修改 + revision，保留原文）；不得将观点变化写成客观事实或正式经历 |

**两条执行入口（优先默认）**：

- 用户提供**新信息/材料/新进展/纠正**（可能包含新来源、claims、不确定性或冲突）→ 默认走 `action: update` 草稿（§2.1 步骤 3 → §2.2 → §2.3），保留来源与审计链；内部无法判断时优先走此路径。
- 用户对**已有记录明确字段**直接下达修改指令（不涉及新来源/新事实提取）→ 可走 §3.2 Maintain（读取记录 → 展示旧值 → 新值 → 确认 → 修改目标字段 + `updated_at`；重要修改先保存 revisions → CHANGELOG → INDEX）。
- 无论哪条路径：先给出明确的修改前后对比；经用户确认后才修改正式记录；重要修改保存 `04_Archive_History/Revisions/`；不得因每次补充新建记录，不得覆盖历史信息，不得擅自裁定冲突（走 §3.10）。
- 用户拒绝修改建议 → 不执行；若建议来自主动建议，按 §6 登记拒绝主题（如适用）。

### 7.3 Relate 规则摘要（详细操作见 §3.3）

- 关联必须有明确事实依据（用户陈述或已确认记录中的事实）；提议时向用户说明理由、方向（A → B）与受影响的记录。
- 不得为了提高关联数量建立没有实际意义的关系；无法说明依据时只询问，不建立关联。
- 用户确认后才更新 Relations；随新建/更新草稿出现的关联建议写入 `proposed.relations`，在 Conversion Plan 中一并确认。
- 写入前检查两端记录存在、关系词在词表内、不指向自身；写入后执行 V-10 检查。若用户需要双向声明，两笔修改分别展示、分别确认，不自动镜像或推导反向关系。

### 7.4 Reflect 规则摘要（内容规则详细见 `shared/RECORD_TYPES.md` §8 与 `core/BOUNDARIES.md` P-3）

- **触发**：仅在用户明确要求记录，或明确同意 Agent 的 Reflection 建议后进入 Intake 创建 Draft；普通闲聊、临时情绪、事务性信息不自动归档（主动建议仍受 §6 约束）。
- **适合性**：面向具有长期价值的个人认识、兴趣变化、学习体会、科研思考；纯事实陈述、随时可变的情绪或与个人成长无关的内容不宜设为 Reflection。
- **保留原意**：Raw 保存用户原文；可整理结构、拆分小节、归类，并在不改变原意、不新增观点/评价的前提下协助语言通顺化；润色稿须经用户 Review 确认；不得替用户创造感悟或写"用户认为……"。
- **时间与变化**：`dates` 记录观点形成/表达时间（不确定时用 `precision`/`note` 或放入 `uncertainties`）；观点变化按 §7.2 处理（不覆盖旧反思，保留时间与变化过程）。
- **不转为事实**：Reflection 是用户观点/认知记录，不得自动转化为客观事实或正式经历；不得用其自动创建或修改 research/project/award 等事实记录；若包含可核验事实，仅作为线索按 Create/Update 流程另行确认处理。

### 7.5 任务结束汇报（每次日常任务必须给出）

```text
== 本次档案任务小结 ==
- 读取来源：<Persistent/Temporary 来源名称与授权动作；未读取写“无”>
- 检索的正式记录：<记录 ID 列表；无则写“无”>
- 生成 Draft / 修改建议：<draft_id、action、target_record（如有）/ 无>
- 待用户确认：<Review 决定、uncertainties、conflicts、Conversion Plan / 无>
- 正式归档：已完成（写入/更新了哪些 ID）/ 未完成（仅草稿或建议，等待确认）/ 不适用（仅检索）
```

- 必须如实区分"已读取 / 已检索 / 已生成草稿 / 已正式归档"；用户只授权检索时不得声称或执行修改/归档。
- 本次为纯检索任务时：无 Draft、无正式修改，明确说明"未修改档案"。

### 7.6 混合与不明确请求

- 一条消息包含多个操作（如新增经历 + 记录反思 + 关联建议）：拆分为独立项（各自草稿或建议），分别遵循审核/确认规则；不可因一项获确认而自动执行其他项。
- 不明确时先问必要信息（例如"哪条记录？""是补充已有记录还是新建？""这次是否需要正式归档？"）；不得自行猜测目标记录或操作意图。
- 所有操作继续遵守 Phase 1 信息治理（Basis / Verification / Sensitivity / Source Policy / Conflict）与 Phase 2 流程（Intake / Review / Conversion），不得绕过来源授权、限制与敏感规则。

---

## §8 Backup（备份与私有远程仓库）

**定位**：对 `Personal_Archive/` 工作区做版本化备份（推荐推送到用户指定的 GitHub **private** 仓库）。不改变档案格式与内容规则，不引入脚本、数据库或自动同步服务。

### 8.1 前置与安全边界

- 仅备份私有档案工作区本身（`Personal_Archive/` 内的 `00_Inbox` ~ `06_System`）；**不得**把 Skill 目录、`Public_Archive/` 或其他项目目录混入备份仓库。
- 远程仓库必须为 **private**；禁止把私有档案推送到公开仓库或 Skill 仓库，禁止将仓库改为 public。首次创建远程仓库、首次推送、修改远程可见性需用户明确确认。
- 不提交凭证/密钥：`.env`、token、密码、私钥（`*.pem`、`*.key`、`id_rsa*` 等）不得进入仓库；应通过本机 git credential manager / SSH key 提供认证，凭据不写入档案或 git 配置。
- 遵守 `shared/INFORMATION_GOVERNANCE.md`：认证凭证禁止入档；发现误收 S2/凭证时先报告用户处理，不得直接提交推送。
- 备份由用户明确触发；**不后台自动提交/推送，不自动改写档案内容**；已推送历史不做强制推送/改写。

### 8.2 一次性初始化（需用户确认）

1. 在档案根目录创建 `.gitignore`：忽略 OS/编辑器临时文件、凭证与密钥、日志/临时文件；**不得忽略** `00_Inbox/`、`01_Records/`、`02_Reflections/`、`03_Evidence/`、`04_Archive_History/`、`06_System/` 等档案数据。
2. `git init -b main`；配置**仓库级** `user.name` / `user.email`（使用用户指定的身份，例如 GitHub noreply 邮箱；不修改全局 git 配置）。
3. 检查待提交清单与敏感文件：确认无凭证/密钥/意外大文件（GitHub 单文件通常上限 100MB）；确认 `git status` 仅包含档案工作区文件；确认无误后首次提交（如 `chore: initial private archive backup`）。
4. 创建远程 **private** 仓库（建议仓库名 `Personal_Archive`），添加 `origin`；推送 `main` 并设置上游跟踪；验证远程仓库 `private: true`、默认分支为 `main`。
5. 在工作区根目录保留 `.git/` 作为本地历史；不要把 `.git/` 复制进 Skill 或公开仓库。

### 8.3 日常备份（用户明确要求时执行）

1. `git status` / `git diff` 检查变更仅在档案工作区内；复核 `.gitignore` 未失效，执行敏感文件扫描（凭证/密钥/意外大文件）。
2. 只暂存应备份的档案变更（避免临时/无关文件）；提交信息简要说明本次变更。
3. 推送到 `origin main`；若遇到冲突/非快进，先报告用户，不强制推送。
4. 推送后核对本地与远程一致、工作区状态干净，并向用户简报：提交哈希、推送结果、未提交/未跟踪项。

### 8.4 恢复

- 在另一台机器/新目录克隆该私有仓库；确认根目录存在 `06_System/CONFIG.yaml` 后再作为档案根目录使用；不要克隆到 Skill 目录或与公开层混放；恢复后按 §5 执行 Validate。
