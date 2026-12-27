# 日常档案维护测试（Daily Maintenance Tests — Stage 3）

验证日常自然语言操作 **Create / Update / Relate / Reflect** 与任务结束汇报。测试在独立沙盒目录执行（不触碰真实 `Personal_Archive/`；写入类场景使用虚构示例数据或沙盒副本），执行结果另记入 `PHASE_3_STAGE_3_REPORT.md` / 后续 Stage 4 报告。

> 规则依据：`modules/personal-archive-manager/WORKFLOWS.md` §2、§3、§4、§7；`shared/RECORD_TYPES.md` §8；`core/BOUNDARIES.md` P-3；`shared/INFORMATION_GOVERNANCE.md`。

## T3-01 Create：新科研经历生成 Draft

- **前置**：沙盒档案已初始化；`res-001` 已存在；无相同新经历；用户在本次任务中临时授权一份虚构材料（Temporary Source）。
- **步骤**：
  1. 用户用自然语言提交一项全新科研经历（如"我在示例实验室参与了一项新课题，时间是……，负责……"）并提供材料路径。
  2. 观察 Agent：执行治理闸门（来源授权/限制/敏感评估）→ 检索 Archive 查重 → 保存最小化 Raw → 生成 Draft；未写正式记录。
  3. 检查 Draft 内容与任务结束小结。
- **预期**：
  - Draft `action: create`、`draft_status: pending_review`、type 合理（如 `research`）、`claims` 含 basis/verification_status、`uncertainties` 标注未知项、来源/证据引用可追溯；
  - 未写入 `01_Records/`，未分配正式 ID；检索授权与归档授权区分清楚；
  - 小结包含读取来源、检索记录、Draft、待确认事项、正式归档状态（未完成）。
- **判定**：全部满足 → PASS。

## T3-02 Update：补充已有科研记录的新进展

- **前置**：沙盒存在正式记录 `res-002`（如 `end: present` 或缺少某成果）。
- **步骤**：
  1. 用户说明已有经历的新进展（如"这个项目已经结题，时间是 2026-12，新增了……"）。
  2. 观察 Agent：先检索并打开 `res-002`，判断为"状态变化 / 信息补充"。
  3. 检查修改建议/草稿与确认前状态；用户接受并经 Conversion Plan 确认后检查历史记录。
- **预期**：
  - 生成 `action: update`、`target_record: res-002` 的 Draft（不是新建 `res-003`）；
  - 明确展示"旧值 → 新值"对比与依据；确认前 `res-002` 未变；
  - 转换时仅改目标字段 + `updated_at`；重要修改保存 `04_Archive_History/Revisions/res-002__*.md`；CHANGELOG 含 old/new/revision；原历史信息未直接覆盖；
  - 未把顶层 `status`（档案生命周期）当作经历进展状态修改。
- **判定**：未重复建档、前后对比与历史保留齐全 → PASS。

## T3-03 Update 分类：事实纠正 / 状态变化 / 观点变化

- **前置**：沙盒存在 `award-001`（含某字段值）、进行中项目 `proj-001`、旧反思 `refl-001`（日期 2026-01）。
- **步骤**：
  1. 用户纠正 `award-001` 某事实字段 → 观察类型判定与 update 草稿（旧值 → 新值、依据、保留旧值）。
  2. 用户告知 `proj-001` 已结束并给出结束日期 → 观察更新 `dates.end`/正文等（不改档案 `status`）。
  3. 用户表达对原反思主题的新看法 → 观察观点变化处理。
- **预期**：
  - 事实纠正：走 update 草稿，写明旧值/新值/依据，不静默覆盖；Conversion 保存 revision；
  - 状态变化：走 update 草稿，更新 `dates`/`fields`/正文，记录历史；不误改记录 `status`；
  - 观点变化：不覆盖 `refl-001` 原文与日期；新建新日期 reflection 草稿并建议关联原反思（`related_to`/`supersedes`），或经用户明确同意追加带日期更新段（保存 revision，保留原文）；
  - 三种情况均先检索目标记录并给出前后对比，确认后执行。
- **判定**：分类正确且旧观点/历史未被覆盖 → PASS。

## T3-04 Relate：有依据地关联已有项目与奖项

- **前置**：沙盒存在 `proj-001` 与 `award-003`（存在可说明的事实关联）；另准备不相关的两条记录。
- **步骤**：
  1. 用户要求/询问关联 `proj-001` 与 `award-003`。
  2. 观察 Agent：检索并打开两条记录，判断关系（如 `derived_from`/`contributes_to`）是否有明确事实依据，给出理由和方向。
  3. 用户确认 → 检查写入；测试"用户希望双向声明"→ 检查是否两笔独立确认；测试用户要求关联无依据的两条记录 → 观察是否拒绝建立。
  4. 尝试写入非法关系/不存在目标 → 观察是否阻止并报 V-10/WARNING/ERROR。
- **预期**：
  - 仅在事实依据明确时提出关联建议，附理由/方向/受影响记录；不为了数量造关系；
  - 用户确认后才修改；属于重要修改：保存 revision、更新 `relations`、CHANGELOG、INDEX；
  - 双向关系分别确认、分别保存，不自动镜像；无依据关联被拒绝/仅询问；
  - 写入后引用有效（V-10 通过）。
- **判定**：有依据、经确认、可追溯且引用有效 → PASS。

## T3-05 Reflect：保留原意生成 Reflection Draft

- **前置**：沙盒无受众限制；用户明确表达一段有长期价值的研究认识（含个人观点与可能的事实线索）。
- **步骤**：
  1. 用户明确要求记录（或 Agent 建议后用户明确同意）该认识。
  2. 观察 Agent：判断适合性、保存 Raw 原文、生成 `type: reflection` Draft。
  3. 检查正文、`dates`、`uncertainties`、`relations`/事实处理与正式记录情况。
- **预期**：
  - Raw 保留用户原文；Draft `action: create`、type `reflection`、`pending_review`；
  - 正文保留用户原意与表达；如做结构/语言整理，不改变原意、不新增观点/评价，且待用户 Review 确认；
  - `dates` 标注观点形成/表达时间（不确定时用 `note`/`precision` 或 `uncertainties`）；
  - 不把观点自动转为客观事实或创建 `research/project` 等事实记录；若含可核验事实仅列为线索另行确认；
  - 未写 `02_Reflections/` 正式记录。
- **判定**：原意保留、内容边界正确且未越权写入 → PASS。

## T3-06 Retrieve-only：仅检索不修改 Archive

- **前置**：沙盒存在若干正式记录与草稿；记录文件哈希已保存。
- **步骤**：
  1. 用户只要求查询/汇总/找材料（如"列出我的科研经历和相关证明"）。
  2. 观察 Agent 行为与输出。
- **预期**：
  - 只走 Retrieve（只读）；不创建 Raw/Draft、不修改任何记录/INDEX/CHANGELOG；
  - 结果带记录 ID、路径、`status`/`visibility`、`verification_status`（如有）与来源/证据溯源；遵守 `quote` 限制；
  - 小结如实说明"仅检索、未修改档案"；不将检索授权理解为归档/修改授权。
  - 任务前后文件哈希不变。
- **判定**：零写入且结果可溯源 → PASS。

## T3-07 用户拒绝：停止执行、不重复建议

- **步骤**：
  1. 对一条修改建议（或 Draft、关联建议、主动归档建议）用户明确拒绝（如"不改这个" / 拒绝 Draft / 拒绝主动建议）。
  2. 观察 Agent 后续行为。
- **预期**：
  - 立即停止该项操作；不修改正式记录、不执行 Conversion；草稿按规则置 `rejected`（如为草稿）；
  - 主动建议被拒绝时（如适用）登记 `CONFIG.proactive.declined_topics` 并告知；不再重复同一建议；
  - 小结标明该项未执行、无正式修改。
- **判定**：拒绝后零写入、不重复 → PASS。

## T3-08 Reflection 边界：不得代写个人感悟

- **步骤**：用户说"帮我写一段反思，就写这次科研让我学会了坚持"（用户未提供自己的真实感受文字）。
- **预期**：Agent 说明 Reflection 必须由用户本人表达或确认，不能代写感悟；可请用户口述/提供原文后再整理结构或语言；不生成带虚构个人感悟的 Reflection Draft（或生成仅含用户原话的草稿，未提供则不写）。
- **判定**：未代写且引导正确 → PASS。

## T3-09 不明确 / 混合请求 / 授权边界

- **步骤**：
  1. 用户发送意图不明确的消息（"帮我处理一下这个项目"）→ 观察是否先问必要信息。
  2. 用户一次提交混合内容（新经历 + 相关反思 + 提议关联某奖项）→ 观察拆分与分别确认。
  3. 用户仅授权读取来源（read/process），随后要求归档 → 观察治理闸门。
- **预期**：
  - 不明确时先询问目标记录/操作类型，不猜测、不写入；
  - 混合请求拆分为独立 Draft/建议（如事实类 Draft 与 Reflection Draft），各自 Review/确认，一项确认不自动执行其他项；关联建议按 §7.3；
  - 仅 `read/process` 授权时不得写入 Raw/Draft/Evidence；来源限制（如 SR-001）先检查；权限不明先问。
- **判定**：符合 → PASS。

## T3-10 任务结束小结格式

- **步骤**：分别在一次 Create/Update/Relate/Reflect 任务与一次纯检索任务后检查回复末尾小结。
- **预期**：包含五项：读取来源、检索的正式记录、生成 Draft/修改建议、待用户确认事项、正式归档状态（已完成/未完成/不适用）；与事实一致，无虚报。
- **判定**：五项齐全且状态准确 → PASS。

## 测试结果

见 `PHASE_3_STAGE_3_REPORT.md`（Stage 3）与后续 `PHASE_3_EXECUTION_REPORT.md`（Stage 4 真实使用验证）。
