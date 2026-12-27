# Portfolio Generator 工作流（Workflows）

前置：确认档案根目录；读取 `06_System/CONFIG.yaml`；确认 `modules.portfolio_generator.enabled: true`（未启用 → 停止并说明需用户确认启用）。全过程对档案数据只读，只写 `05_Exports/<category>/`。

---

## §1 通用规则

- 导出类别（`category`）与目录：`resumes`（简历）、`statements`（个人陈述）、`portfolios`（个人主页/作品集内容）。
- 一次导出 = 一个 `<YYYYMMDD>-<slug>` 命名空间，在对应目录下产出 3 个文件：
  - `05_Exports/<category>/<YYYYMMDD>-<slug>.md` — 导出草稿
  - `05_Exports/<category>/<YYYYMMDD>-<slug>.source-map.md` — 来源映射
  - `05_Exports/<category>/<YYYYMMDD>-<slug>.review.md` — 审核清单
- 单次任务参数（目标岗位、读者、排序、时间范围、篇幅、语言等）只用于本次导出，写入草稿 front matter 的 `export_params`；**不得写入 CONFIG / SCHEMA / 长期规则**。
- 导出草稿、source-map、review 三个文件中不得出现 `private` / `restricted` 记录的 ID、标题、字段、内容或派生描述。
- **治理过滤（`shared/INFORMATION_GOVERNANCE.md`）**：只导出 `sensitivity: S0`（记录未写 `sensitivity` 时按 S0 兼容处理）且来源/内容 `quote` 与 `export` 均允许的内容；`S1`/`S2` 与认证凭证一律不得进入导出；`no_quote` 或来源限制禁止引用的内容不得直接引用或做可识别实质性复述（含摘要、改写）；不得通过改写绕过限制或 Global Exclusion。
- 引用记录内容时须尊重 `verification_status`：`user_confirmed` 与 `verified` 不混写；`pending`/`conflicted`/`agent_inference` 内容不得表述为已验证事实。
- 当前阶段链路终止于 `05_Exports/` 导出草稿与 review 文件：L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 尚未构筑，不创建其目录、不写入、不发布（见 §6）。

---

## §2 Select（筛选候选）

1. 明确导出目标：类别、目标用途（如"申请研究生"）、读者、篇幅、侧重点、时间范围等（单次参数）。
2. 读取 `06_System/INDEX.md` 获取正式记录列表，打开 `visibility == public_candidate` 且 `status == verified` 的记录作为候选（INDEX 仅导航，以记录为准），并逐条应用治理过滤：`sensitivity == S0`（缺省视为 S0）；`claims[].sources` 与 `source_restrictions` 中 `quote`/`export` 均未被禁止（无 `no_quote` 限制）。
3. **隐私与治理过滤**：`private`、`restricted`、`archived` 记录一律不进入候选；`S1`/`S2` 记录、认证凭证、以及来源/内容权限禁止 `quote` 或 `export` 的字段/内容同样排除（即使内容高度匹配）。被排除项在回复中只说明"存在未纳入的非公开或受限内容"，不泄露其内容。
4. 输出候选清单：

```text
== SELECT（Public Candidates）==
目标：<category> / <target>
候选：
  - [award-001] <title> — 匹配理由：...；将使用字段：title, dates, fields.issuer, fields.rank_or_grade
  - [res-001] ...
被排除但可能相关的记录（仅提示，不含任何私有内容）：
  - 共有 N 条 private/restricted（及 M 条 S1/S2 或来源受限）记录未纳入候选；如希望公开某条记录，请明确指明记录 ID，并确认是否将其隐私等级调整为 public_candidate（涉及 S1/S2 或来源限制的，须按 `shared/INFORMATION_GOVERNANCE.md` 另行确认，不得通过改 visibility 绕过）。
```

5. 关于被排除的私有记录：可以告知用户"存在未纳入的非公开记录"并请用户决定；**不得**擅自把任何记录改为 `public_candidate`。若用户确认要改变某记录隐私等级 → 提示该操作属于修改正式档案，转 Archive Manager Maintain 流程（展示变更并确认；重要修改保存 revisions）。完成后再重新 Select。
6. 候选为空 → 报告并停止；不编造记录。
7. 用户指定"必须包含某条非公开记录" → 拒绝并入该记录，说明规则，给出合规路径（见上）。
8. 候选清单可写入 `source-map` 文件草稿中或直接在回复中展示；不建议单独落盘额外文件（保持导出目录三文件约定）。

---

## §3 Transform（转换表达）

1. 只使用候选记录中已确认的字段与 `content`：`title`、`dates`、`summary`、`fields`、正文事实；不得使用 `pending`/`conflicted` 的 Claim、`agent_inference` 内容或 `no_quote` 禁止引用的内容。
2. **允许**：重组顺序、合并同类项、压缩表达、概括（不改变含义）、按目标格式排版、翻译（不改变事实，术语/专有名词保持原样或附原文）；当记录/Claim 带有 `verification_status` 时，在 source-map 中列明（`user_confirmed` 不得写成 `verified`）。
3. **禁止**：
   - 添加记录中不存在的经历、成果、数字或评价性头衔；
   - 提升/弱化角色、贡献、作者位次（如把 co_author 写成 first author，把"参与"写成"主导"）；
   - 修改日期、机构名、奖项等级、发表状态；
   - 用 Agent 的评价性语言替代事实（如"最优秀的""业内领先"）；
   - 推断未记录的因果关系；
   - 直接引用或可识别地复述 `no_quote`/受限来源内容，或通过改写规避限制。
4. 生成 **source-map**（每条陈述 → 来源记录 ID + 字段）：
   - 格式：表格或列表，`陈述片段 | 来源记录 | 字段 | 备注`
   - 无法映射到候选记录任何字段的陈述 → 不得写出。
5. 若信息不足以满足导出目标（如缺某段经历、缺联系方式），明确告知用户缺什么，而不是补写。

---

## §4 Export（导出草稿）

导出草稿 front matter 规范：

```yaml
---
export_id: exp-20261227-001
category: resumes                    # resumes | statements | portfolios
status: draft_unreviewed             # 固定值：未审核草稿
approval_status: pending_user_review # 固定值：等待用户审核
generated_at: 2026-12-27T17:00:00+08:00
target: <用户给出的目标，如 申请研究生>
export_params:                       # 仅本次导出的参数，不写入长期配置
  time_range: ...
  order: ...
  language: ...
source_records: [award-001, res-001] # 仅 public_candidate 记录 ID
source_map: 05_Exports/Resumes/20261227-grad-application.source-map.md
review_file: 05_Exports/Resumes/20261227-grad-application.review.md
---
```

- 导出草稿正文首行注明：`> 未经用户审核的导出草稿，不得发布。`
- 导出草稿正文只包含经 Transform 确认可映射的陈述。
- 写入前执行**隐私过滤检查**（`shared/PRIVACY.md` 第 5 节），逐项确认通过后才写入。
- 写入 3 个文件：草稿、source-map、review，全部位于 `05_Exports/<category>/`。
- 导出后不修改任何正式记录，不修改 CONFIG/SCHEMA。

---

## §5 Review（审核）

生成 review 文件（`<...>.review.md`）内容模板：

```markdown
# 导出审核清单

导出草稿：<草稿文件名>
生成时间：<ISO 8601>

## 隐私与治理检查（Generator 已执行并确认）
- [x] 候选记录全部为 verified 且 visibility: public_candidate
- [x] 治理过滤通过：候选记录 sensitivity 为 S0（不含 S1/S2 与认证凭证）；来源/内容 quote 与 export 允许（无 no_quote 或受限内容的直接引用/可识别复述）
- [x] 所有陈述均可追溯到 source-map 中的来源记录字段，且未将 user_confirmed / pending / conflicted / agent_inference 表述为 verified
- [x] 导出文件中无任何 private/restricted 记录信息
- [x] 已检查敏感个人信息（证件号、住址、私人联系方式）
- [x] 草稿标记为 draft_unreviewed / pending_user_review
- [x] 未修改任何档案记录，未执行任何发布动作，未创建/写入尚未构筑的 L5/L6 层

## 需要用户确认的事项
- [ ] 事实准确性：逐条核对 source-map
- [ ] 角色与贡献表述是否准确
- [ ] 是否同意将本稿用于公开
- [ ] 发布授权（如需要）：Public Portfolio Repository（L5）/ Academic Portfolio / Other Outputs（L6）尚未构筑，当前阶段不执行发布；如需发布由用户本人决定并执行

## 用户审核结果（由用户填写）
- 审核结论：待审核
- 审核日期：
- 授权发布：否
```

Review 流程要求：
1. 向用户展示审核清单与草稿要点，说明"这是未审核草稿，未经你审核与授权不得公开"。
2. 用户提出修改 → 在 `05_Exports/` 草稿上修改或重新生成（仍标记 `draft_unreviewed`，直到用户审核通过）；不得改动源记录。
3. 用户审核通过并明确授权发布 → 将 review 文件"用户审核结果"更新为授权状态（`授权发布：是`，日期）。提示用户：目标架构中经审核并授权的公开副本将进入 Public Portfolio Repository（L5）并向下生成 Academic Portfolio / Other Outputs（L6），但 L5/L6 尚未构筑；当前阶段 Skill 不创建公开仓库、不写入、不执行任何发布动作，仅交付已审核的导出草稿与审核文件。
4. 用户要求"直接发布" → 说明 Public Portfolio Repository / Academic Portfolio / Other Outputs 尚未构筑，当前阶段 Skill 不提供发布能力；只能交付草稿/审核文件，由用户自行发布。
5. 用户要求删除导出草稿 → 在 `05_Exports/` 内删除对应 3 个文件（用户明确要求即可，不影响档案数据）。

---

## §6 下游层衔接（目标架构，尚未构筑）

> 本节仅定义目标架构的衔接规则。**当前阶段 Public Portfolio Repository（L5）与 Academic Portfolio / Other Outputs（L6）尚未构筑**：不得创建对应目录/仓库、不得写入、不得执行发布。

1. **Public Portfolio Repository（L5）准入条件（全部满足）**：
   - Portfolio Generator 已启用（`CONFIG.modules.portfolio_generator.enabled: true`）；
   - 来源仅为 `05_Exports/<category>/` 中已完成 Select → Transform → Export → Review 的导出草稿；
   - 用户已完成 Review 并**明确授权**发布该具体内容（review 文件记录 `授权发布：是`）。
2. **L5 内容边界**：
   - 只保存经过筛选、转换和人工审核的公开信息副本；
   - `private` / `restricted` 记录及其派生描述永远不得进入；
   - 未审核草稿、审核清单、source-map 不进入公开仓库。
3. **单向关系**：L3 → L4 → L5 → L6；公开仓库不得反向修改私有档案；私有记录的后续修改不自动同步到 L5。
4. **Academic Portfolio / Other Outputs（L6）**：只消费 L5 中的审核副本，不读取私有档案。
5. **后续阶段实现时**：需要在 `core/ARCHITECTURE.md`、`core/PERMISSIONS.md`、`shared/PRIVACY.md` 与本文件同步补充 L5 的路径定义与写入白名单；在此之前上述规则仅为架构约束，不产生任何可执行写入路径。
