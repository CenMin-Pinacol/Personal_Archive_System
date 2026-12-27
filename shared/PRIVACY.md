# 隐私（Privacy）

隐私规则是系统级安全边界的一部分，**任何用户配置都不能放宽本文件规定的底线**。

## 1. 隐私等级

| 等级 | 含义 | 检索/内部整理 | 进入导出草稿（Portfolio Generator） | 公开（进入 L5 / L6） |
|---|---|---|---|---|
| `private` | 私密信息，仅本人与用户授权的 Agent 会话可见 | 允许 | **禁止** | 禁止 |
| `restricted` | 档案内部可用（如用于整理、检索、校验），但不对外 | 允许 | **禁止** | 禁止 |
| `public_candidate` | 允许进入公开内容候选集 | 允许 | 允许作为候选 | 仍需用户审核 + 明确授权后才能进入 Public Portfolio Repository（L5，尚未构筑） |

**`public_candidate` 只代表可以进入公开内容候选集，不代表已经获得发布授权。**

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

## 3. 导出过滤规则（Portfolio Generator）

1. **只读取 `visibility: public_candidate` 的 `verified` 记录**作为导出候选；`private` 与 `restricted` 记录一律排除，即使内容匹配用户需求。
2. **治理过滤**：`sensitivity` 为 `S1`/`S2` 的记录（缺省按 S0）不得进入导出；来源/内容权限中 `quote` 或 `export` 为 `prohibited`（含 `no_quote`）的内容不得被引用或导出（含可识别的实质性复述）；见 `shared/INFORMATION_GOVERNANCE.md` §2、§3。
3. 导出草稿（含 `source-map`、`review` 文件）中不得出现 `private` / `restricted` 记录的：ID、标题、字段、正文、摘要、relations 指向内容或任何可识别的派生描述。
4. 用户要求导出 `private` / `restricted` 记录时 → 说明规则并拒绝该部分；可提示合规路径："如果希望公开，请先确认是否将该记录的 privacy 等级调整为 `public_candidate`"（属修改正式档案，需展示变更并确认）。
5. 导出前必须执行隐私过滤检查（见第 5 节）；检查未通过不得输出导出草稿。
6. 导出草稿 front matter 必须标注 `approval_status: pending_user_review`，正文或文件头标注"未经用户审核，不得发布"。

## 4. 发布规则与下游公开层

- 未经用户**明确授权**，不得发布任何公开内容（禁止事项 P-8）。
- `public_candidate` ≠ 发布授权；完成 Review 也只代表"可以请求用户审核"。
- 目标架构中的发布链路：`05_Exports/` 导出草稿 → 用户审核并明确授权 → **Public Portfolio Repository（L5，经过筛选、转换和人工审核的公开信息副本）** → **Academic Portfolio / Other Outputs（L6）**。L5/L6 **尚未构筑**，定义见 `core/ARCHITECTURE.md` §8。
- Public Portfolio Repository（L5）规则（目标架构，当前阶段不适用执行）：
  1. 只保存经过 Select → Transform → Review 且用户明确授权的公开信息副本；
  2. `private` / `restricted` 记录及其派生描述永远不得进入；
  3. 来源仅为私有档案中 `public_candidate` 记录的审核通过副本；不得从公开仓库反向修改私有档案；
  4. 公开仓库不保存未审核草稿、审核清单或 `source-map`。
- 当前阶段（L5/L6 尚未构筑）：**不提供任何发布动作**（不创建公开仓库目录、不建仓库、不发网站、不上传外部服务）。Agent 不得自行创建或写入 L5/L6，也不得代替用户操作外部服务。
- 用户说"直接帮我发布"→ 说明 Public Portfolio Repository / Academic Portfolio / Other Outputs 尚未构筑，当前阶段仅交付已审核的导出草稿（`05_Exports/` 与 review 文件），由用户本人决定后续发布。

## 5. 导出前隐私检查清单（Generator 必须逐项确认并写入 review 文件）

- [ ] 候选记录全部为 `verified` 且 `visibility == public_candidate`
- [ ] 导出草稿中的所有陈述均可追溯到候选记录的 ID 与字段（见 source-map）
- [ ] 导出文件中不包含任何 `private` / `restricted` 记录的 ID、标题、内容或派生描述
- [ ] 已执行治理过滤：候选记录 `sensitivity` 为 S0（不含 S1/S2）；来源/内容的 `quote`/`export` 权限允许（无 `no_quote` 或受限来源的直接引用/实质复述）
- [ ] 未包含敏感个人信息（证件号、住址、私人联系方式等）——若记录中出现，提醒用户确认是否移除
- [ ] 导出草稿标记为 `draft_unreviewed` 且 `approval_status: pending_user_review`
- [ ] 未执行任何发布动作、未创建或写入尚未构筑的 Public Portfolio Repository / Academic Portfolio / Other Outputs；未修改任何档案记录（包括未擅自把记录改为 `public_candidate`）

## 6. 敏感信息提示与入档边界

- 认证凭证（密码、API Key、访问令牌等）**始终禁止**进入档案（任何等级、任何授权都不例外）。采集时如发现，不保存、不复制，提醒用户；已误存则报告并按 `shared/INFORMATION_GOVERNANCE.md` §3 处理。
- 高度敏感信息（证件号、住址、私人电话等）按 `S2` 处理：默认不采集、不复制、不归档；仅用户明确的 scoped 例外（`CONFIG.sensitivity_exceptions`）可在声明的用途/操作内处理。
- 不得替用户把敏感信息"自动脱敏后放进导出"，除非用户明确确认脱敏后的具体文本。
- 普通（S0）材料也须遵守来源权限与最小化规则；详见 `shared/INFORMATION_GOVERNANCE.md`。

## 7. 检索与展示中的隐私提示

- Retrieve 返回结果时默认包含 `visibility` 字段，便于用户知晓每条结果的隐私等级；如记录/claim 带 `verification_status`，一并展示。
- 在摘要性回答中展示 `restricted`/`private` 内容仅限于当前用户会话（属于内部使用）；但仍需在结果中标明记录 ID 与隐私等级。
- 引用/复述来源内容前须遵守来源/内容权限（`quote` 限制、`no_quote`）；`INDEX` 只含导航字段，不得写入敏感信息（`shared/INFORMATION_GOVERNANCE.md` §2、§3）。
