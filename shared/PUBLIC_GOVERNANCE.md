# Public Archive 治理政策（Public Governance）

本文件是 Public Archive Manager 的**统一治理政策入口**，汇总 D3.1 确认的长期有效治理规则：展示分类、准入评估、生命周期映射、维护复核与人工批准边界。具体操作步骤仍以 `modules/public-archive-manager/WORKFLOWS.md`、`shared/PUBLIC_DATA_MODEL.md`、`shared/PRIVACY.md`、`shared/INFORMATION_GOVERNANCE.md`、`shared/VALIDATION_RULES.md` 为准；规则冲突时以更严格者及 `core/` 边界为准。

本文件为纯规则说明，不修改现有 Schema/类型注册表/配置，不新增状态或字段，不引入脚本或外部依赖。

---

## 1. 核心原则与权限边界

1. **Personal 与 Public 严格分离**：Personal Archive 是原始事实的权威来源（只读）；Public Archive 是经筛选、编辑与人工批准的公开表达视图；不得为 Public 修改 Personal。
2. **Eligible ≠ Approved**：符合公开准入只表示可进入人工审核流程；`review_status: approved` 必须由用户针对具体 `pub-ID` 与版本明确批准，Agent 永远不能自行批准，也不能把准入评估/Review 通过/用户曾公开类似内容当作用户批准。
3. **最小公开**：只公开具有明确长期展示价值且必要的事实；省略不必要的个人信息；信息不完整、真实性无法确认或存在隐私风险的记录不得直接公开。
4. **可追溯**：每条 Public 记录通过 `SOURCE_MAP.yaml` 追溯 Personal 来源；变更、批准、导出、发布、撤回均保留追加日志（`CHANGELOG.md` / `PUBLISH_LOG.md`）。
5. **Agent 可以**：读取与检查来源、检查完整性/一致性、识别隐私风险、评估六维准入、提出分类与是否适合公开的建议、生成候选清单/草稿/审核建议、执行只读校验。
6. **Agent 不可以**：自行批准；自行修改 Personal `visibility`/敏感等级或公共记录状态；自行将候选变为 `approved`；自行执行 Publish；自行创建定时任务；绕过硬性来源准入或删除历史。
7. **人工批准与外部发布**：`approved` 仅经用户明确批准；Export 是本地输出；Publish 是由用户本人执行的外部行为，Agent 仅在用户告知后按规则登记，不自动推送/建仓/部署/上传/删除。

---

## 2. 展示分类政策（Classification）

现有数据模型中四个分类相关概念保持独立，不得混用：

| 概念 | 字段/位置 | 作用 |
|---|---|---|
| Type | 记录 `type` | 记录本身的内容类型（受控类型注册表 `PUBLIC_TYPES.yaml`，新增须提案+用户批准） |
| Category | 记录 `category` | 主要展示分类（开放标签；本政策推荐词表，不新增 Schema 枚举） |
| Tags | 记录 `tags` | 辅助检索与多维度展示（多值） |
| Export Target | `publications[].target` / `export_target` | 具体导出用途/平台（resume/statement/website/portfolio 等），`export_target` 不得当作 `category` 使用 |

**推荐主展示分类（初始词表）**：

- `academic`：学术经历、科研经历、学术训练、学术成果、教育中的学术内容（典型 `type`：`research`、`publication`、`experience` 等）
- `awards`：奖项、荣誉、奖学金、竞赛获奖、称号（典型 `type`：`achievement`）
- `activities`：学生工作、组织经历、社会实践、志愿服务、校园活动（典型 `type`：`experience`）
- `projects`：科研项目、竞赛项目、个人/团队项目、创新训练项目（典型 `type`：`project`、`experience`）
- `profile`（可选概览）与 `other`（偶发/暂未归类的兜底，须说明待分类）

规则：
1. **单记录、单 Type、单一主 Category、多 Tags**：同一条记录可具有多个展示维度，通过 `tags` 表达，不得为不同分类创建重复 Public 记录。
2. **不绑定输出物**：分类服务长期公开档案组织与检索，不按某一份简历/申请绑定；导出排序/篇幅/读者等由 `export_params` 决定。
3. **不新增 Type/枚举/目录**：展示分类通过开放 `category` + `tags` 实现；不为了 Academic/Awards/Activities/Projects 新增 `type` 或 Schema 枚举，不创建 `02_Projects/` 等分类目录（记录继续平铺 `01_Records/`）。
4. **交叉/重复处理**：按记录主要事实与展示核心定主分类；奖项与竞赛项目等并存时可用次级 tags 表达，不复制同一事实；若记录确含多个独立事实单元，才拆成多条并各自追溯。
5. **既有记录不改**：已批准记录（如示例 `pub-001` 使用 `category: academic`）不因本政策自动改分类；如需重分类，须由用户按 `WORKFLOWS.md` §6.2 发起修改并重新 Review/批准。`category` 仍为开放标签，推荐词表新增/调整经治理评审和用户确认，不改 Schema；不适配时的操作流程见 §2.1。

### 2.1 展示分类不适配与新增提案流程

仅适用于**展示分类 `category`**；与记录内容类型 `type` 的 `WORKFLOWS.md` §9 Type Proposal 是两个不同概念，不得混用。若现有推荐展示分类（`academic`/`awards`/`activities`/`projects`，及可选 `profile`/`other`）无法准确表达内容，按以下最小流程处理：

1. **识别并说明不适配**：如实说明现有展示分类为何无法准确表达该内容，不强行套用、不为适配现有分类而错误归类。
2. **提出新展示分类建议**：向用户提出一个或多个新展示分类候选，说明其名称、含义、适用范围、与现有分类的区别与边界。
3. **暂态处置并明确标注**：用户确认前可暂用 `other` 并在正文/候选说明标注"待分类"，或保持待确认（Conditional）；不得将未确认的新词当作正式推荐分类，不为分类新增 `type`、Schema 枚举、目录或复制记录。
4. **向用户征求意见并等待确认**：Agent 仅提出建议，**不得擅自修改正式分类词表、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`、`CONFIG.yaml` 或类型注册表**。
5. **用户确认后纳入推荐词表**：仅在用户明确确认后，将新展示分类作为推荐词表增量记录在治理政策文档中（不改 Schema/Types/Config）；既有记录分类不自动修改，如需重分类按 `WORKFLOWS.md` §6.2 重新审核/批准。
6. **若属 Type 问题**：若实际是现有 `type` 无法表达内容形态，走 `WORKFLOWS.md` §9 Type Proposal（提案模板/5 要素/用户批准后改注册表），不得与本展示分类流程混淆。

---

## 3. 准入政策（Eligibility）

### 3.1 硬性来源准入门（必须全部满足；不得降低/绕过）

沿用 `shared/PRIVACY.md` §3、`shared/INFORMATION_GOVERNANCE.md` §7.1、`WORKFLOWS.md` §2：

- Personal 正式记录 `status: verified`、`visibility: public_candidate`、`sensitivity: S0`（Schema 明确缺省视为 S0）、`type` 非 `reflection`；
- 来源/内容 `quote` 与 `export` 允许（无 Global Exclusion、`source_restrictions` 禁止、`no_quote`/受限来源）；
- 所引用 Claim 非 `pending`/`conflicted`；`user_confirmed` 与 `verified` 不混写；`agent_inference` 不得写成确定事实；
- Personal Inbox 未完成 Intake 的材料不属于正式记录，不纳入；
- `private`/`restricted`/`S1`/`S2`/`reflection` 永不进入 Public；若用户希望公开 `private` 记录，须先在 Personal Archive 按正常 Maintain 流程经用户确认调整来源，Public 侧不得修改。

### 3.2 六维内容评估（硬门通过后继续）

| 维度 | 合格要求 | 常见 Conditional 示例 | 不合格/否决示例 |
|---|---|---|---|
| Authenticity 真实性 | 事实逐项可由来源/Claims 支持；角色、团队/个人、等级、日期、机构、贡献准确；无夸大/臆测 | 关键角色/团队归属表述待澄清、关键 Claim 确认不足 | 无来源支持、把推断写成事实、夸大或改变角色/奖项/日期/机构、来源受限/reflection/private |
| Completeness 完整性 | 核心事实齐全，按类型必填字段与上下文足以被理解；无占位符 | 非关键细节/类型必填字段待补全、日期精度待确认（不得编造） | 核心信息缺失且无法确认、仅有碎片/标题、无法准确表达 |
| Relevance 长期展示价值 | 对长期综合公开档案有明确展示价值；不绑定单次简历/申请 | 定位/受众意义待用户确认是否纳入长期档案 | 琐碎/纯私人/无公开展示意义、重复已有记录、仅内部备忘/评价 |
| Privacy 隐私与最小公开 | 通过硬门；已移除私人姓名/联系方式/证件号/住址/账号/凭证/证书细节/Raw/Evidence/内部路径/私人评价；第三方信息经确认；资产授权明确；只保留必要事实 | 第三方姓名/公开资产/背景脱敏范围待用户确认 | 含 S1/S2/private/reflection/日记内容、未授权第三方信息、隐私风险无法在不歪曲事实下解决 |
| Consistency 一致性 | 与来源及其他记录时间/角色/机构/等级/状态一致；无未解决冲突；不重复 | 多记录间差异待用户核对、重复候选待人工取舍 | 冲突未解决、与已有 Public 矛盾、重复建记录 |
| Evidence 证据支持 | 有 Personal 来源与 `SOURCE_MAP` 可追溯；无来源须用户确认的非空 `verification_note`；证据仅核验、不自动公开原件 | 证据链/核验说明待补充、引用/导出权限待确认 | 无来源且无核验说明、来源不允许 quote/export、伪造来源/绕过受限来源 |

### 3.3 统一评估结果

- **Eligible**：硬门与六维均通过，无待确认阻断项，且无已有有效覆盖；可进入正式 Select 候选（后续仍需 Transform → Agent Review → 用户明确 Approval）。**Eligible ≠ Approved**。
- **Conditional（Needs Confirmation）**：有潜在长期展示价值且无已确认硬性阻断，但存在可补充/待用户确认项；**只写入候选清单的可选 `needs_confirmation[]`（不写入 `candidates[]`、不占 `pub-ID`、不创建 Public Record、不得直接转 Draft）**，不擅自补全、不降低敏感级别、不直接 Transform/批准；按 `WORKFLOWS.md` §2.1 在用户补充信息后重新执行硬门+六维评估，满足要求后才能转入 `candidates[]`（再经 Transform），不满足继续保留/转 Ineligible（仅计数排除）。
- **Ineligible**：硬门不满足或真实性/隐私/核心证据等否决项不通过；不进入 Select/Draft/Export/Publish；仅以数量与原因类别记录，不在 Public 文件写入被排除记录 ID/标题/内容。
- **Already Covered**：已有有效 Public 记录（如示例 `res-001 → pub-001`），不重复创建/映射；如需更新已有记录走 Maintain 修改流程。

注：`visibility: private`、`reflection`、S1/S2、受限来源等属硬门不满足，归 **Ineligible**（不可借“展示价值”绕过为 Conditional/Eligible）；仅当未来由用户在 Personal 侧完成合法变更且来源重新满足硬门后，再重新评估。

---

## 4. 生命周期与维护政策（Lifecycle）

框架概念必须映射到现有 Schema，不新增或替换状态：

| 治理概念 | 现行系统表示 |
|---|---|
| Candidate | `00_Inbox/Candidates/select-*.md` 候选条目（`pending/converted/excluded`）；不占 `pub-NNN` |
| Pending Review | `review_status: review`（`draft` 为编辑/退回修改阶段） |
| Approved | `review_status: approved` + 非空 `approved_at`、`last_reviewed`（仅用户明确批准后） |
| Rejected | 映射现有 `review_status: archived`（`review_note` 记录原因）；**不新增 `rejected` 状态**；候选层面为 `excluded` |
| Published | **不是**审核状态；通过 `publications[]` 条目（`status: published`、`url`、`published_at`、`content_stale`）与 `PUBLISH_LOG.md` 表达 |
| Withdrawn | 档案级 `review_status: withdrawn`；平台级 `publications[].status: withdrawn`（`withdrawn_at`）；保留历史，不删记录/发布历史 |
| Archived | `review_status: archived` 终态；保留记录与历史；需要时新建记录走完整流程 |

维护规则：
1. **来源变化**：Personal 来源缺失/更新（`updated_at > last_checked`）/不再满足准入 → `SOURCE_MAP.pending_review: true` + `change_note`；只标记提醒，不自动覆盖/撤回/改状态；用户复核后确认无变化、走修改重审或撤回（`WORKFLOWS.md` §6.1）。
2. **Approved 实质修改**：须用户发起并确认；清除 `approved_at`、回到 `review`、`last_reviewed` 更新；保留 `publications[]` 全部历史，并将所有 active（`exported`/`published`）条目标 `content_stale: true`；重新批准不自动清除 stale；需重新导出（仅清 exported）或用户确认外部已更新。
3. **内容过期/不再希望公开/隐私风险/引用失效**：按 `WORKFLOWS.md` §6.3/§6.6/§8 处理；用户明确确认后撤回/归档或修改重审；不自动删除或改写历史；外部平台由用户本人撤下，Agent 仅登记。
4. **定期复核建议**：建议每 **6–12 个月**对 `approved` 记录进行一次人工/Agent 辅助复核（`last_reviewed` 较久、时间结束、链接失效、来源资格、隐私与表述）；发现变化只报告并请用户决定。**不得未经授权自动创建定时任务/后台服务**。
5. **历史保留**：`CHANGELOG.md`、`PUBLISH_LOG.md` 保持追加式，不删除/改写历史；记录内 `review_note` 单值、`approved_at` 重审/撤回会清空，详细审核/发布历史须依赖日志；不新增结构化 review_history 字段（未来如需另行 Schema 评审）。
6. **Crucial**：修改 approved 记录不得自动覆盖；不自动批量迁移/变更现有记录；不新增状态或字段（独立 Rejected 状态、发布级审核状态、受控分类 registry 等仅作为未来可选改进，非当前实现）。

---

## 5. 审核治理（Review）

**唯一操作检查清单**：`modules/public-archive-manager/WORKFLOWS.md` §4 的 PUBLIC REVIEW CHECKLIST（已按本政策扩展）。本文件不复建第二套清单，避免冲突。

审核必须覆盖至少以下方面（与 WORKFLOWS §4 条目对应）：

1. 身份、版本与范围（ID/路径/审核版本哈希/类型/分类/是否重复或已有覆盖）；
2. 事实准确性与来源一致性（团队 vs 个人、角色、贡献、日期、机构、等级、无夸大/无推断当事实）；
3. 来源可信度与准入（SOURCE_MAP 完整一致、硬门合规、Claims 非 pending/conflicted、无限制命中/无来源核验说明）；
4. 内容完整性（核心事实/必填字段完整、无占位符、日期/来源/资产/发布结构合法、模板合规）；
5. 隐私风险与最小公开（无 private/restricted/S1/S2/reflection/凭证/联系方式/内部路径；第三方与资产授权）；
6. Schema 合法性（YAML 可解析、核心/类型字段/未声明字段/模板/ID 唯一/平铺目录合规）；
7. 分类合理性与长期展示价值（主 category/tags 符合分类政策、不复制记录、长期展示价值明确、语言质量）；
8. 状态与发布一致性（流转合法、approved_at 约束、publications 历史完整、content_stale、无 Export/Publish 误操作、用户确认）；
9. 日志完整性（CHANGELOG/PUBLISH_LOG 追加记录、INDEX/SOURCE_MAP 一致、批准版本记录一致）。

**权限边界**：
- Agent 只输出审核建议（`PASS` / `PASS WITH NOTES` / `FAIL`）与阻断/待确认事项；**Review PASS 不等于 Approval**。
- 用户决定栏（批准/要求修改/拒绝）仅由真实用户明确作出；Agent 不得代填、不得写 `approved_by: user`/`confirmed: explicit`、不得在未获真实明确批准时将状态置 `approved`。
- 仅真实用户明确批准具体 `pub-ID`/当前版本后，Agent 才可按 `WORKFLOWS.md` §4 写入 `approved`、`approved_at`、`last_reviewed`，并更新 `SOURCE_MAP.last_checked`、INDEX、CHANGELOG。

---

## 6. Export / Publish 治理边界

- Export 仅使用 `review_status: approved` 记录，输出本地 `03_Exports/`，不改变审核状态、不自动上传/发布；仅 `approved` 可被 Export，`draft/review/candidate/withdrawn/archived` 一律排除。
- 批量导出（一次涉及多条记录）摘要中须明确区分：**本次导出的记录 / 已经导出或发布的记录 / 不符合导出条件的记录 / 需要用户进一步确认的记录**（如 stale active 条目、来源 `pending_review`、范围歧义等）；不泄露私有/被排除内容，不因批量便利绕过用户确认。
- Publish/外部平台更新/删除由用户本人执行；Agent 仅在用户告知后按 `WORKFLOWS.md` §6.4/§8.2 登记 `publications[]` 与 `PUBLISH_LOG.md`；不得自动发布或伪造发布历史。
- 导出与发布历史不可删除/覆盖；重新导出默认独立新版本文件、不覆盖旧导出（见 `WORKFLOWS.md` §5）。

---

## 7. 政策适用与演进

- 本文件为 Public Archive Manager 的治理政策摘要；详细历史政策（D3.1 治理文档）保留在部署项目文档中，不在本 Skill 内重复存储用户数据。
- 本文件不修改 `PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`、`CONFIG.yaml`、`templates/` 或现有记录；任何 Schema/类型/模板/状态变更须按 `WORKFLOWS.md` 与权限规则另行经用户明确确认。
- 如治理政策与当前工作流细节存在歧义，以更严格、隐私优先、需用户确认的解释执行；不擅自扩大权限。
