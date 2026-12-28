# 信息治理（Information Governance）

本文件是 Information Governance 的**单一事实源**（Phase 1 治理规则 + Phase 2 授权接口）。所有工作流（Intake / Review / Conversion / Maintain / Retrieve / Validate / Proactive / Public Archive Manager（Initialize / Select / Transform / Review / Export / Maintain / Validate / Withdraw））在执行前必须遵守本文件；Public Archive 的治理衔接另见 §7。

> 说明：这些是 Agent 行为约定（规则层），**不代表**已实现文件加密或操作系统级访问控制。

## 1. 信息依据与核验（Basis & Verification）

两个**相互独立**的维度，针对**具体 Claim（主张）**，而不是简单针对整份文件。

### 1.1 `basis`（信息依据）

| 值 | 含义 |
|---|---|
| `primary_source` | 原始材料直接支持（成绩单、证书、论文、项目文件等） |
| `user_statement` | 用户明确陈述，尚无原始材料 |
| `multiple_sources` | 多份资料相互印证，但部分信息仍不确定 |
| `agent_inference` | Agent 推断、概括或评价 |

### 1.2 `verification_status`（核验状态）

| 值 | 含义 |
|---|---|
| `verified` | 经外部证据核验：要求 `basis` 为 `primary_source` 或 `multiple_sources` 且有可追溯 evidence/source |
| `user_confirmed` | 用户明确确认（**不等于**外部证据核验） |
| `pending` | 待确认 |
| `conflicted` | 存在未解决冲突 |

### 1.3 Claim 结构（`claims[]`）

草稿 / 正式记录均可携带 `claims`（可选列表）：

```yaml
claims:
  - id: C1
    statement: "2024–2025 学年所有课程学年平均学分绩 4.46"
    basis: primary_source          # primary_source | user_statement | multiple_sources | agent_inference
    verification_status: verified  # verified | user_confirmed | pending | conflicted
    sources: [03_Evidence/Reports/20260822-nju-undergraduate-transcript.jpg]  # 复用已有 sources/source_raw 的 ref 或路径
    evidence: [03_Evidence/Reports/20260822-nju-undergraduate-transcript.jpg] # 可选
    confirmed_at: "2026-12-27T18:00:00+08:00"   # 可选：user_confirmed 时记录
    confirmation_source: "用户于 2026-12-27 的确认"  # 可选：确认来源说明
```

规则：

1. **两个维度独立赋值，不设固定映射**：同一 basis 可以对应不同 verification_status（如 `user_statement` 可 `user_confirmed` 或 `pending`；`primary_source` 证据未归档时可 `pending`）。
2. 依据与核验状态针对具体 Claim；**Draft 完整记录** basis、verification_status 与不确定性；**Formal Record 按记录类型和实际需要**保留（可选 `claims`，不要求每个字段都重复全部元数据）。
3. `agent_inference` **不得直接作为正式事实归档**。
4. **用户未反对 ≠ 用户确认**；`user_confirmed` 需用户明确确认（建议记录 `confirmed_at`/`confirmation_source`）。
5. 用户明确认可 Agent 推断后，可作为 `basis: agent_inference` + `verification_status: user_confirmed` 的**认知/评价记录**（如 `reflection`）保存，但**不得伪装成外部证据支持的客观事实**。
6. **用户确认（user_confirmed）与外部证据核验（verified）必须区分**。
7. 命名消歧：记录生命周期字段 `status: verified | archived` 仅表示"是否已进入正式档案/归档"，与 claim 的 `verification_status: verified` **不同义**，不得混用。
8. `pending` / `conflicted` 的 claim 不得作为确定事实写入正式记录正文（见 `WORKFLOWS.md` Review / Conversion）。

## 2. 来源与内容权限（Source & Content Restrictions）

采用**两级权限**：

- **Source-level**：整份来源材料的使用权限。
- **Content-level**：来源内部特定片段的使用权限（只能进一步收紧，不能突破来源级禁止）。

权限动作：`read` / `process` / `archive` / `quote` / `export`
权限值：`allowed` / `prohibited`

- `no_quote` 即 `quote: prohibited`：**同时禁止直接引用与可识别的实质性复述**。
- **Global Exclusion**（`global_exclusion: true`）优先级最高。

### 2.1 评估顺序（处理前执行，不得绕过）

1. `global_exclusion: true` → 所有动作 `prohibited`（最高优先级，任何其他权限不能覆盖）。
2. Source-level 任一 `prohibited` → 对应动作禁止；Content-level 的 `allowed` 不可突破 Source-level 禁止。
3. Content-level 可在 Source-level 允许的基础上进一步收紧。
4. **权限不明确**（缺字段/未知值）→ **不自动解释为允许**：先询问用户，不处理。
5. 用户明确限制优先于 Agent 默认判断；登记后立即生效。
6. 限制撤销（`revoked_at` 非空）后需**重新授权检查**，不得自动恢复对旧材料的处理。
7. 任何采集路径（包括用户重新粘贴文本、换入口提供）都不得绕过限制。

### 2.2 限制登记（`06_System/CONFIG.yaml` 可选键）

只保存必要的**来源标识、限制范围、权限信息**，**绝不保存被排除材料的内容**：

```yaml
source_restrictions:
  - id: SR-001
    source: "<来源标识：路径模式/描述（不含内容摘录）>"
    scope: source                 # source | content
    selector: null                # content-level 时的定位说明（不含被排除文本）
    global_exclusion: false       # true → 全部动作 prohibited
    permissions:
      read: allowed
      process: allowed
      archive: prohibited
      quote: prohibited
      export: prohibited
    note: "用户于 2026-12-27 明确限制"
    registered_at: "2026-12-27T18:00:00+08:00"
    revoked_at: null

sensitivity_exceptions:           # 用户对指定 S2 信息、指定用途与操作的明确例外
  - id: EX-001
    target: "<S2 信息标识，不含内容>"
    purpose: "<用途>"
    operations: [archive]         # 仅列明确允许的操作；范围外一律不具备权限
    authorized_at: "2026-12-27T18:00:00+08:00"
    revoked_at: null
```

- 旧档案 CONFIG 无这些键 → 视为空列表。
- 修改 CONFIG 需用户确认：用户明确指示"某来源禁止使用"时，登记该禁止项属执行该指令（写入后告知用户）；**放宽/撤销**限制必须重新确认。
- 每次 Intake 前检查限制（`read`/`process`/`archive`/`quote`/`export` 各自动作对应检查）。

## 3. 数据最小化与敏感等级（Sensitivity）

| 等级 | 含义 | 规则 |
|---|---|---|
| `S0` normal | 普通 | 正常处理；仍遵守来源权限 |
| `S1` restricted | 受限 | 最小化采集；限制访问与导出（不得进入导出草稿） |
| `S2` highly_sensitive | 高度敏感 | **默认不采集、不复制、不归档**；仅用户明确的 scoped 例外（`sensitivity_exceptions`）可在指定用途/操作范围内处理 |

规则：

1. **Raw 是经过筛选的原始输入快照**，不是无差别存储区；**Evidence 只保留证明 Claim 所必需的材料**。
2. **密码、API Key、访问令牌等认证凭证始终禁止进入 Personal Archive**（任何等级、任何授权都不例外）。
3. S2 的用户例外授权不得超出明确范围（target / purpose / operations）。
4. 无法安全脱敏时，优先保留**受控来源引用**，不强行复制。
5. 不得把敏感信息写入普通 `INDEX` 或未经授权的导出内容。
6. 若误采 S2/凭证：报告用户；仅经用户明确确认后处理（替换/移除并记 CHANGELOG，不留内容）。
7. S1 / S2 的记录或 claim 不得进入 Public Archive 的候选、草稿、记录、导出或发布（`modules/public-archive-manager/` 同受本节约束，见 §7）。
8. 本规则是行为约定，不实现文件加密或操作系统级权限控制。

## 4. 冲突保留与解决（Conflict Preservation & Resolution）

核心原则：**保留全部版本，不自动覆盖；Agent 不得擅自裁定最终值**。

### 4.1 先比较，再判断是否构成冲突

比较五项：`object`（对象）、`time_range`（时间范围）、`definition`（定义/统计口径）、`unit`（单位）、`calculation`（计算方式）。不同口径不能直接判定为冲突。

冲突类型 `conflict_type`：

| 值 | 含义 |
|---|---|
| `scope_difference` | 对象/范围不同（非冲突） |
| `time_difference` | 时间范围不同（非冲突） |
| `definition_difference` | 定义/统计口径不同（非冲突） |
| `source_conflict` | 来源之间的矛盾 |
| `statement_conflict` | 表述之间的矛盾 |
| `unknown_conflict` | 无法归类 |

冲突处理状态 `conflict_status`：`unresolved` | `resolved` | `not_a_conflict` | `superseded`

### 4.2 冲突结构（Draft `conflicts[]`，可选）

```yaml
conflicts:
  - id: CF-1
    type: definition_difference
    status: not_a_conflict
    question: "大一学年 GPA 出现 4.46 / 4.457 等数值"
    comparison:
      object: "2024–2025 学年平均学分绩"
      time_range: "2024–2025 学年"
      definition: "所有课程学年平均学分绩 vs 公示表 GPA"
      unit: "4 分制数值"
      calculation: "成绩单打印值 / 公示表四舍五入"
    claims:
      - {id: C1, value: "4.46", source: "03_Evidence/Reports/20260822-nju-undergraduate-transcript.jpg"}
      - {id: C2, value: "4.457", source: "03_Evidence/Reports/20250906-year1-grade-ranking.xlsx"}
    resolution: null   # resolved 时：{chosen: ..., note: ..., confirmed_by: user, confirmed_at: ...}
```

规则：

1. 真正冲突时**保留全部原始 Claim、数值和来源**。
2. Agent 不擅自裁定最终值；由用户确认处理结果。
3. 用户确认后保留原始主张与解决过程；**更新值不得导致历史信息被删除**（草稿审计轨迹 + `04_Archive_History/Revisions/`/`Snapshots/` + `CHANGELOG.md`）。
4. 冲突信息通过草稿 `conflicts` 表达并随已接受草稿保留；正式记录保存确认后的结果（+ 可选 `claims`）+ CHANGELOG/revisions。

## 5. 来源授权接口（Phase 2：Persistent / Temporary，Task-driven）

- **Persistent Sources**：长期授权资料库，配置在 `06_System/CONFIG.yaml` 的 `sources.persistent[]`（`name` / `type` / `path` / `access` / `note` / 可选 `id` 供未来可复用 Source ID）。
  - 默认 `access: [read, process]`（检索授权）；**不自动包含** `archive` / `quote` / `export`。
- **Temporary Sources**：用户在具体任务中临时授权的文件/目录/链接；**不写入 CONFIG、不自动变为长期授权来源**；仅在本次任务有效。
- **Task-driven Retrieval**：Agent 根据任务在授权范围内自主判断需要检索的材料，不必逐个文件请示。
- **资料检索授权 ≠ 归档授权**：
  - 仅有 `read`/`process` 授权时：可在会话内理解与回答，**不得**把来源内容写入 Draft（`proposed`/`claims` 文本）、`00_Inbox/Raw/` 或 `03_Evidence/`；
  - `archive`/`quote` 需另行明确授权（用户说"记录/归档"）；用户确认草稿内容 = 对该草稿内容的归档确认；`quote`/`export` 仍受限制登记与权限控制。
- 正式记录 `sources[].ref`/`evidence[].path` 仍使用**档案内相对路径**；外部来源材料须按第 3 节最小化复制/摘录至 Raw/Evidence 后再引用（或记为 `user_statement`）。外部绝对路径不得进入正式记录字段。
- 所有授权都受第 2 节限制（Global Exclusion / source / content）覆盖：**限制优先于授权**。

## 6. 治理接口在流程中的位置

| 阶段 | 治理动作 |
|---|---|
| Intake 前 | Source Authorization → Restriction Evaluation → Sensitivity Assessment |
| Intake 中 | Claim Extraction → Basis & Verification Assessment → Conflict Detection |
| Draft | `claims` / `conflicts` / `sensitivity_suggestion` / `uncertainties[].status` |
| Review | 展示 claims（basis / verification_status）、未决冲突、敏感性；用户接受/修改/拒绝/暂缓 |
| Conversion | 仅 `verified` / `user_confirmed` 的 claim 可作为正式事实；`agent_inference` 仅限 user_confirmed 的认知/评价记录；`pending`/`conflicted` 不入事实正文；S2/限制拦截 |
| Retrieve / Export | 引用/导出前检查 `quote`/`export` 权限与 `sensitivity`（S1/S2 不导出） |
| Validation （Personal） | IG-01~IG-15（见 `shared/VALIDATION_RULES.md`） |
| Public Archive（Select / Transform / Review / Export / Maintain） | 治理闸门与隐私过滤见 §2、§3、§7；校验项 PV-01 ~ PV-21（见 `shared/VALIDATION_RULES.md` §2.3）；每条 Public 内容来源必须可追溯（`SOURCE_MAP.yaml`）且经用户明确批准 |

## 7. Public Archive 治理衔接

Public Archive Manager（`modules/public-archive-manager/`）从 Personal 生成公开内容，必须同时满足本文件与 `shared/PRIVACY.md`：

### 7.1 来源准入（Select / Transform 前）

只有同时满足以下条件的 Personal 记录可作为 Public 来源（全部满足，缺一即排除）：

1. `status: verified`（正式记录）且 `visibility: public_candidate`；
2. `sensitivity: S0`（缺省视为 S0；`S1`/`S2` 排除）；
3. `type` 不为 `reflection`（个人反思不得直接作为公开内容，调整其隐私/敏感等级不构成公开授权；仅可作为事实线索/写作素材，须先在 Personal 独立核实并形成非 `reflection` 正式记录，见 `shared/PRIVACY.md` §3）；
4. 来源/内容 `quote` 与 `export` 均允许：无 Global Exclusion、无 `source_restrictions` 禁止项、无 `no_quote`/受限内容；
5. 所引用信息对应的 Claim 不为 `pending`/`conflicted`（未确认事实不得作为公开确定事实）；
6. `verified` / `user_confirmed` / `agent_inference` 语义不混写：`user_confirmed` 不得写成 `verified`，`agent_inference` 不得写成客观事实。

### 7.2 Transform（公开表达）治理要求

- 允许重组、组合多条来源、概括、翻译、按场景排版，但**不得改变事实**：不得补充未经证实的事实，不得夸大贡献/成果/荣誉，不得改变角色、作者位次、奖项等级、日期、机构名；不得把 `pending`/`conflicted`/`agent_inference` 表述为确定事实。
- **限制不可绕过**：`no_quote` 与来源/内容限制同样约束 Public 表达——不得直接引用，也不得做可识别的实质性复述（包括摘要、改写、翻译、重新组织）；不得通过多条来源拼合绕过限制；Global Exclusion 优先级最高。
- 不确定/待确认内容必须使用占位符 `[待确认：具体问题]`，并在 Review 前解决；`approved` 记录不得残留占位符（PV-13）。
- 无 Personal 来源的公开内容允许存在，但须在 `verification_note` 说明事实核验依据（用户确认 / 外部核验），不得编造来源。
- 来源映射（`SOURCE_MAP.yaml`）必须登记每条 Public 记录的 Personal 来源、关系与检查时间；不得记录受限/被排除内容。
- `reflection` 不得复制或改写入 Public 条目；其中可核验的事实线索须先在 Personal 独立核实并形成规范的非 `reflection` 正式记录，再走 Select → Transform → Review。

### 7.3 Review / 批准治理要求

- 每条 Public 记录须经用户**明确批准**（指向具体 `pub-ID`）才能 `review_status: approved`；`public_candidate`、`verified`、用户曾公开类似内容、用户未反对均不构成批准。
- `approved` 前必须通过：来源仍满足 §7.1 准入；无占位符；无 `pending`/`conflicted` 内容；无 `S1`/`S2` 与凭证信息；隐私检查通过（`shared/PRIVACY.md` §5）。
- `approved` ≠ `published`；外部发布状态独立记录于 `publications[]`，外部发布由用户本人执行。
- 重新审核：修改已批准内容进入 `review`/`draft` 时保留 `publications[]` 历史并将 active（`exported`/`published`）条目 `content_stale: true`；重新批准不自动清除 stale、不自动重新导出/对外更新，需用户决定并确认。

### 7.4 Maintain / 来源变化与限制变更

- Personal 来源记录的更新、撤销或限制登记不自动覆盖 Public 内容：只标记 `SOURCE_MAP.pending_review: true` 并提醒用户复核；不得自动修改/撤回已批准内容（用户确认后走 Maintain / Withdraw 流程）。
- 来源不再满足 §7.1 准入（如隐私降级、敏感等级提升、被列为 `reflection`、限制变更）→ 提示隐私/合规风险，建议用户复核并按需撤回；Agent 不自动删除 Public 或外部内容。
- 公开表达中不得出现 S2 内容、认证凭证或受限来源引用（PV-21 仅启发式扫描，行为约束为准）。

### 7.5 校验

- Public 校验项 PV-01 ~ PV-21 见 `shared/VALIDATION_RULES.md` §2.3；其中 PV-11（来源越界/不可追溯）、PV-13（占位符残留）、PV-17（发布与审核状态冲突）、PV-20（导出仅 approved）、PV-21（隐私模式扫描）为治理相关项。
