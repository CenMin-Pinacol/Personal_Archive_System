# 隐私（Privacy）

隐私规则是系统级安全边界的一部分，**任何用户配置都不能放宽本文件规定的底线**。

## 1. 隐私等级

| 等级 | 含义 | 检索/内部整理 | 进入 Public Archive 候选/草稿（L4） | 成为 Public approved 记录（L5）/ 导出（L6） |
|---|---|---|---|---|
| `private` | 私密信息，仅本人与用户授权的 Agent 会话可见 | 允许 | **禁止** | 禁止 |
| `restricted` | 档案内部可用（如用于整理、检索、校验），但不对外 | 允许 | **禁止** | 禁止 |
| `public_candidate` | 允许进入公开内容候选集 | 允许 | 允许作为候选（仍须通过治理与隐私过滤） | 仍需用户明确批准才能 `approved`；导出仅限 approved；外部发布由用户本人执行 |

**`public_candidate` 只代表可以进入公开内容候选集，不代表已经获得批准或发布授权；`verified` 也不代表允许公开；`reflection` 不得直接作为公开内容。**

## 1.1 敏感等级（S0 / S1 / S2；与 visibility 正交）

`visibility` 描述保密/导出资格；`sensitivity` 描述内容本身的敏感程度，两者独立、不可混用（详见 `shared/INFORMATION_GOVERNANCE.md` §3）。

| 等级 | 含义 | 规则 |
|---|---|---|
| `S0` normal | 普通 | 正常处理；仍遵守来源权限 |
| `S1` restricted | 受限 | 最小化采集；限制访问与导出（不得进入导出草稿） |
| `S2` highly_sensitive | 高度敏感 | **默认不采集、不复制、不归档**；仅用户明确的 scoped 例外（`CONFIG.sensitivity_exceptions`）可在指定用途/操作内处理 |

- **认证凭证（密码、API Key、访问令牌等）始终禁止进入 Personal Archive**（任何等级、任何授权都不例外）。
- 无法安全脱敏时，优先保留受控来源引用，不强行复制。
- 不得把敏感信息写入普通 `INDEX` 或未经授权的导出内容。
- 来源/内容限制（`CONFIG.source_restrictions`，两级权限 + Global Exclusion）优先于一切授权与常规流程。
- 以上为行为规则，不代表已实现文件加密或操作系统级访问控制。

## 2. 默认与变更规则

- 新记录默认 `private`；若用户确认的 `CONFIG.yaml` 将 `privacy.default_visibility` 设为 `restricted`，则取该值。`privacy.default_visibility` 仅允许 `private` 或 `restricted`，不得设为 `public_candidate`。
- 草稿中 Agent 可以给出 `visibility_suggestion` 并说明理由，但正式记录的 `visibility` 以用户确认值为准。
- **不得擅自调整隐私等级**（禁止事项 P-4）：
  - Agent 可以建议调整并说明理由；
  - 任何 `visibility` 变更（尤其是升级到 `public_candidate` 或降级）属于重要修改，必须由用户发起或明确确认，保存旧版本到 `04_Archive_History/Revisions/` 并记录 CHANGELOG。
- 用户拒绝升级隐私等级后，不得反复提出同一升级建议。

## 3. Public Archive 输入过滤规则（Select / Transform / Export）

Public Archive Manager（`modules/public-archive-manager/`）与旧版导出流程同受本节及 `shared/INFORMATION_GOVERNANCE.md` §7 约束；硬性来源准入门不因治理政策降低，硬门通过后的六维准入评估（Authenticity/Completeness/Relevance/Privacy/Consistency/Evidence）与 Eligible/Conditional/Ineligible/Already Covered 口径见 `shared/PUBLIC_GOVERNANCE.md` §3：

1. **只读取** Personal 中 `status: verified`、`visibility: public_candidate`、`sensitivity: S0`（缺省视为 S0）、`type` 非 `reflection` 的记录作为 Public 候选；`private` 与 `restricted` 记录一律排除，即使内容匹配用户需求。
2. **治理过滤**：`sensitivity` 为 `S1`/`S2` 的记录不得进入 Public；来源/内容权限中 `quote` 或 `export` 为 `prohibited`（含 `no_quote`、来源限制、Global Exclusion）的内容不得被 Public 引用或做可识别实质性复述（不得通过改写/概括绕过）。
3. Public 候选清单、草稿、记录、导出文件与日志中不得出现 `private` / `restricted` 记录的：ID、标题、字段、正文、摘要、`relations` 指向内容或任何可识别的派生描述（被排除项只统计数量与原因类别）。
4. 用户要求把 `private` / `restricted` / `S1` / `S2` 内容放入 Public 或导出时 → 说明规则并拒绝该部分；可提示合规路径："如希望公开，需先在 Personal Archive 按 Maintain 流程经你确认调整该记录的隐私等级/敏感等级（属修改正式档案，需展示变更并确认）"，Public 模块不自动执行该修改。
   - **Reflection 特殊规则**：Personal 中 `type: reflection` 的记录**不直接进入 Public Archive**，调整其 `visibility`/`sensitivity` 不构成公开授权（Select 按 `type` 单独排除）。Reflection 只能作为**事实线索或写作素材**；如需使用其中信息，必须先在 Personal Archive 中独立核实并经用户确认形成适当的正式记录（非 `reflection` 类型），再经 Public 的 Select → Transform → Review（用户明确批准）流程；不得复制或改写 Reflection 原文作为 Public 条目。
5. **无 Personal 来源的公开内容**：允许存在，但必须在 `verification_note` 说明事实核验依据（如用户确认），经用户 Review 核对；不得编造来源或事实。
6. **公开资产最小化**：Public 不保存 Personal Raw / 完整 Evidence / 完整 Reflections；公开资产仅保存到 `02_Assets/` 且须用户提供并确认可公开；不得自动从 Personal `03_Evidence/` 复制。
7. 公开表达不得夸大贡献、成果或荣誉，不得把 `pending`/`conflicted` Claim 或 `agent_inference` 写成确定事实；不确定内容使用 `[待确认：…]` 占位符，`approved` 前必须消除。
8. 隐私与治理过滤检查（见第 5 节）未通过不得生成/更新 Public 记录或导出文件。

## 4. 发布规则与 Public Archive / External Outputs

- 未经用户**明确批准**，任何内容不得成为 Public `approved` 记录或进入导出/发布（禁止事项 P-8）。
- `public_candidate` ≠ 批准；`status: verified` ≠ 公开授权；用户曾公开类似内容 ≠ 新内容授权。
- 数据流与层级（见 `core/ARCHITECTURE.md` §8）：
  `Personal Archive（L3，只读）→ Select → Transform → Public Drafts（L4）→ Review（用户明确批准）→ Public Archive（L5，approved）→ Export → External Outputs（L6，03_Exports/）→ 用户本人对外发布`
- **Public Archive（L5）规则**：
  1. 只保存经过筛选、转换且用户明确批准的公开信息副本（`review_status: approved`；另保留 `withdrawn` / `archived` 历史）；
  2. `private` / `restricted` / `S1` / `S2` / `reflection` 记录及其派生描述永远不得进入；
  3. Public 工作流对 Personal 只读；不得从 Public 反向修改私有档案；私有记录的后续修改不自动同步/覆盖 Public 已审核内容（只标记 `SOURCE_MAP.pending_review` 并提醒复核）；
  4. Public 不保存未批准的候选/草稿为"已公开"内容；`candidate` / `draft` / `review` 记录仅在工作区内，不可导出/对外。
- **审核状态与外部发布状态分离**：`review_status`（`candidate` / `draft` / `review` / `approved` / `withdrawn` / `archived`）表达审核生命周期；`publications[]`（`target`、`status: exported / published / withdrawn`、`content_stale`、`url`、`published_at`、`withdrawn_at`、`note`）表达导出/外部发布状态。`approved` ≠ `published`；一条 approved 内容可尚未发布、已导出、发布到多个平台或从某平台撤回而保留在 Public Archive。内容修改重新审核时保留发布历史并将 active 条目 `content_stale: true`（外部版本可能不一致）；重新批准不自动清除，需用户决定重新导出或自行更新外部平台后确认。
- **外部发布由用户本人执行**：
  1. Skill 不自动向 GitHub 推送 Public 内容；不自动创建公开仓库；不自动部署个人网站；不上传外部服务；不擅自执行外部平台删除；
  2. Agent 仅在用户告知已发布后（展示变更并确认）登记 `publications[].status: published`（及 URL/日期）；从某平台撤回由用户本人执行，Agent 仅更新状态并记录 `PUBLISH_LOG.md`；
  3. 导出（Export）只生成本地文件到 `<Public 根>/03_Exports/`，不是对外发布。
- 用户说"直接帮我发布" → 说明 Skill 只交付导出文件与状态管理，不执行外部发布；外部平台/网站/仓库由用户本人发布；可协助准备导出与登记状态。

## 5. Public Review / Export 隐私与治理检查清单（逐项确认并写入 Review 记录/回复）

> 统一操作清单以 `modules/public-archive-manager/WORKFLOWS.md` §4 为唯一执行版本（已按 `shared/PUBLIC_GOVERNANCE.md` 扩展覆盖身份/事实/来源/完整性/隐私/Schema/分类/状态发布/日志九方面）；本节列出隐私与治理底线，不另建冲突清单。

- [ ] 候选与来源记录全部满足：`status: verified`、`visibility: public_candidate`、`sensitivity: S0`、`type` 非 `reflection`、`quote`/`export` 允许（无 `no_quote`/来源限制/Global Exclusion）
- [ ] Public 记录/导出中不包含任何 `private` / `restricted` / `S1` / `S2` / `reflection` 记录或可识别派生描述
- [ ] `SOURCE_MAP.yaml` 映射完整且与记录 `sources` 一致；无 Personal 来源内容已填 `verification_note` 并经用户确认
- [ ] 无 `pending`/`conflicted` Claim 或 `agent_inference` 被写成确定事实；`user_confirmed` 与 `verified` 未混写
- [ ] 未包含敏感个人信息（证件号、住址、私人联系方式等）及第三方未授权信息；发现时提醒用户确认移除
- [ ] 占位符 `[待确认：…]` 已全部消除（仅 `approved` 记录进入导出；草稿可保留但须明示未批准）
- [ ] 公开资产经用户确认可公开、来源合法、不含私有信息
- [ ] 记录经用户**明确批准**（指向具体 `pub-ID`）后 `review_status: approved` 且 `approved_at` 非空；Agent 未自行批准
- [ ] 导出仅使用 `review_status: approved` 记录（`source_public_records` 全部为 approved）；导出文件不含未批准/已撤回/已归档记录
- [ ] 若记录处于重新审核/修改流程：`publications[]` 历史条目未被删除/伪造；所有 active 条目 `content_stale: true`；重新批准后已提示用户旧外部版本需重新导出或外部更新确认
- [ ] 若使用 Reflection 线索：已在 Personal Archive 独立核实并形成非 `reflection` 正式记录，未复制/改写 Reflection 原文；未以调整 Reflection 隐私等级替代授权
- [ ] 未执行任何外部发布/推送/建仓/部署/上传/平台删除；未修改任何 Personal 文件；未自动覆盖已审核/已发布内容

## 6. 敏感信息提示与入档边界

- 认证凭证（密码、API Key、访问令牌等）**始终禁止**进入档案（任何等级、任何授权都不例外）。采集时如发现，不保存、不复制，提醒用户；已误存则报告并按 `shared/INFORMATION_GOVERNANCE.md` §3 处理。
- 高度敏感信息（证件号、住址、私人电话等）按 `S2` 处理：默认不采集、不复制、不归档；仅用户明确的 scoped 例外（`CONFIG.sensitivity_exceptions`）可在声明的用途/操作内处理。
- 不得替用户把敏感信息"自动脱敏后放进导出或 Public"，除非用户明确确认脱敏后的具体文本。
- 普通（S0）材料也须遵守来源权限与最小化规则；Public 工作区的候选/草稿/导出同样不得包含认证凭证与高度敏感信息；详见 `shared/INFORMATION_GOVERNANCE.md` 与 §3。

## 7. 检索与展示中的隐私提示

- Retrieve 返回结果时默认包含 `visibility` 字段，便于用户知晓每条结果的隐私等级；如记录/claim 带 `verification_status`，一并展示。
- 在摘要性回答中展示 `restricted`/`private` 内容仅限于当前用户会话（属于内部使用）；但仍需在结果中标明记录 ID 与隐私等级。
- 引用/复述来源内容前须遵守来源/内容权限（`quote` 限制、`no_quote`）；`INDEX` 只含导航字段，不得写入敏感信息（`shared/INFORMATION_GOVERNANCE.md` §2、§3）。
