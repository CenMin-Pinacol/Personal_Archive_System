# 隐私（Privacy）

隐私规则是系统级安全边界的一部分，**任何用户配置都不能放宽本文件规定的底线**。

## 1. 隐私等级

| 等级 | 含义 | 检索/内部整理 | 进入导出草稿（Portfolio Generator） | 公开（进入 L5 / L6） |
|---|---|---|---|---|
| `private` | 私密信息，仅本人与用户授权的 Agent 会话可见 | 允许 | **禁止** | 禁止 |
| `restricted` | 档案内部可用（如用于整理、检索、校验），但不对外 | 允许 | **禁止** | 禁止 |
| `public_candidate` | 允许进入公开内容候选集 | 允许 | 允许作为候选 | 仍需用户审核 + 明确授权后才能进入 Public Portfolio Repository（L5，尚未构筑） |

**`public_candidate` 只代表可以进入公开内容候选集，不代表已经获得发布授权。**

## 2. 默认与变更规则

- 新记录默认 `private`；若用户确认的 `CONFIG.yaml` 将 `privacy.default_visibility` 设为 `restricted`，则取该值。`privacy.default_visibility` 仅允许 `private` 或 `restricted`，不得设为 `public_candidate`。
- 草稿中 Agent 可以给出 `visibility_suggestion` 并说明理由，但正式记录的 `visibility` 以用户确认值为准。
- **不得擅自调整隐私等级**（禁止事项 P-4）：
  - Agent 可以建议调整并说明理由；
  - 任何 `visibility` 变更（尤其是升级到 `public_candidate` 或降级）属于重要修改，必须由用户发起或明确确认，保存旧版本到 `04_Archive_History/Revisions/` 并记录 CHANGELOG。
- 用户拒绝升级隐私等级后，不得反复提出同一升级建议。

## 3. 导出过滤规则（Portfolio Generator）

1. **只读取 `visibility: public_candidate` 的 `verified` 记录**作为导出候选；`private` 与 `restricted` 记录一律排除，即使内容匹配用户需求。
2. 导出草稿（含 `source-map`、`review` 文件）中不得出现 `private` / `restricted` 记录的：ID、标题、字段、正文、摘要、relations 指向内容或任何可识别的派生描述。
3. 用户要求导出 `private` / `restricted` 记录时 → 说明规则并拒绝该部分；可提示合规路径："如果希望公开，请先确认是否将该记录的 privacy 等级调整为 `public_candidate`"（属修改正式档案，需展示变更并确认）。
4. 导出前必须执行隐私过滤检查（见第 5 节）；检查未通过不得输出导出草稿。
5. 导出草稿 front matter 必须标注 `approval_status: pending_user_review`，正文或文件头标注"未经用户审核，不得发布"。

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
- [ ] 未包含敏感个人信息（证件号、住址、私人联系方式等）——若记录中出现，提醒用户确认是否移除
- [ ] 导出草稿标记为 `draft_unreviewed` 且 `approval_status: pending_user_review`
- [ ] 未执行任何发布动作、未创建或写入尚未构筑的 Public Portfolio Repository / Academic Portfolio / Other Outputs；未修改任何档案记录（包括未擅自把记录改为 `public_candidate`）

## 6. 敏感信息提示

- 采集阶段如发现证件号、住址、私人电话、账号密码等高度敏感数据，应提醒用户这些内容不宜写入任何可能公开的字段；此类信息默认只能处于 `private`。
- 不得替用户把敏感信息"自动脱敏后放进导出"，除非用户明确确认脱敏后的具体文本。

## 7. 检索与展示中的隐私提示

- Retrieve 返回结果时默认包含 `visibility` 字段，便于用户知晓每条结果的隐私等级。
- 在摘要性回答中展示 `restricted`/`private` 内容仅限于当前用户会话（属于内部使用）；但仍需在结果中标明记录 ID 与隐私等级。
