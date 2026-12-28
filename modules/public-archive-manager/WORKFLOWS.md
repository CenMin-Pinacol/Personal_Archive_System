# Public Archive Manager 工作流（Workflows）

本文件定义 **Public Archive Manager（可选模块，默认禁用；原 Portfolio Generator）** 的全部工作流：Initialize、Select、Transform、Review、Export、Maintain、Validate、Withdraw，以及分类不匹配处理与类型注册表扩展机制。

所有步骤受 `core/PERMISSIONS.md`、`core/BOUNDARIES.md`、`shared/PRIVACY.md`、`shared/INFORMATION_GOVERNANCE.md`、`shared/PUBLIC_DATA_MODEL.md`、`shared/PUBLIC_GOVERNANCE.md` 与 `shared/VALIDATION_RULES.md` §2.3（PV 规则）约束；规则冲突时以更严格者为准。

**通用前置**：

- 确认 **Personal Archive 根目录**（`<Personal 根>`）与 **Public Archive 根目录**（`<Public 根>`，默认与 Personal 同级：`Public_Archive/`）。
- 读取 `<Personal 根>/06_System/CONFIG.yaml` 检查 `modules.public_archive_manager.enabled`（启用条件）。
- 读取 `<Public 根>/06_System/CONFIG.yaml`（工作区已初始化时）、`PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`。
- **Public 工作流对 Personal Archive 只读**；绝不修改、删除 Personal 任何文件、配置、索引、历史或 Git。
- 写入前核对目标路径是否在 `MODULE.md`"写入路径白名单"内；不得写入 Skill 目录或 Public 根目录之外。
- **不执行任何外部发布**：不推送 GitHub、不创建公开仓库、不部署个人网站、不上传外部服务、不擅自执行外部平台删除。

---

## §0 通用规则

1. **模块启用**：Select / Transform / Review / Export / Maintain / Withdraw 需要 `modules.public_archive_manager.enabled: true`；未启用 → 停止并说明"需用户确认启用可选模块（修改 CONFIG 需确认）"，不得擅自改 Personal CONFIG。Initialize 与只读 Validate 不要求启用。
2. **单向数据流**：`Personal（只读）→ Select → Transform → Review（用户明确批准）→ Public Archive（L5）→ Export（L6）`；禁止反向修改 Personal。
3. **隐私与治理过滤**（来源准入，全部满足）：`status: verified`；`visibility: public_candidate`；`sensitivity: S0`（缺省视为 S0）；`type` 不为 `reflection`；来源/内容 `quote` 与 `export` 均允许（无 `source_restrictions` / Global Exclusion / `no_quote` 限制）；所引用 Claim 非 `pending`/`conflicted`。
   - `private` / `restricted` / `archived` / `S1` / `S2` / `reflection` 记录及其派生描述**永远不得进入 Public**。
   - `status: verified` 不代表允许公开；`public_candidate` 不等于批准；用户曾公开类似内容不构成新内容授权。
   - 不得通过改写/概括绕过 `no_quote`、来源限制或 Global Exclusion。
4. **用户批准**：任何记录必须经用户**明确批准**（指向具体 `pub-ID`）才能置 `review_status: approved`；Agent 只能推荐、起草、检查，**永远不能自行批准**。含糊回复（"嗯""行吧"）不视为批准。
5. **审核与发布分离**：`review_status`（审核状态）与 `publications[]`（外部发布状态）相互独立；`approved` ≠ `published`。
6. **状态与写入**：每次状态/内容变更追加 `06_System/CHANGELOG.md`；`publications`/导出/撤回事件追加 `06_System/PUBLISH_LOG.md`；`PUBLIC_INDEX.md` 为纯派生索引，每次变更后可重建并告知用户；`SOURCE_MAP.yaml` 与记录 `sources` 保持一致。
7. **单次参数不持久化**：用户单次要求（目标读者、排序、篇幅、语言、时间范围、主题顺序等）只写入本次候选清单或导出文件的 `export_params` / 说明，**不写入 CONFIG / PUBLIC_SCHEMA / PUBLIC_TYPES**。
8. **不自动覆盖**：已 `approved` / 已导出的 Public 内容不得被 Agent 自动覆盖；Personal 来源更新只触发 `pending_review` 标记与复核提醒。修改 approved 内容须用户明确发起，修改后回到 `review` 并重新批准。
9. **占位符**：不确定/待确认内容使用 `[待确认：具体问题]`（或 `[待确认: ...]`）；`approved` 前必须全部消除（PV-13）。
10. **公开资产**：不自动复制 Personal 证据；仅当用户提供并确认可公开时保存到 `04_Assets/` 并在 `assets[]` 引用。
11. **类型扩展与模板**：只有 `PUBLIC_TYPES.yaml` 中 `status: active` 的类型可用于记录；Transform 必须按该类型条目的 `template` 字段选择模板（§3、`shared/PUBLIC_DATA_MODEL.md` §6.5），不得按类型名硬编码模板；新增类型走 §9 提案 → 用户明确批准 → 正式启用；未经批准不得修改类型注册表、Schema 或模板。
12. **不硬编码目录**：所有 Public 记录平铺 `01_Records/<pub-id>.md`；不得按类型/分类创建固定子目录。
13. **Reflection 边界**：Personal 中 `type: reflection` 永不作为 Public 来源（调整隐私/敏感等级不构成授权）；其内容仅可作为事实线索/写作素材，须先在 Personal Archive 独立核实并形成非 `reflection` 正式记录后，再经 Select → Transform → Review 用户明确批准（`shared/PRIVACY.md` §3）。
14. **重新审核与发布事实**：`review_status` 与 `publications[]` 始终分开；修改已批准内容进入 `review`/`draft` 时，将所有 active（`exported`/`published`）条目标 `content_stale: true` 并保留状态/URL/日期历史，不得删除或伪造；重新批准不自动清除 stale、不自动重新导出或对外更新，需用户决定并按 §5/§6.4 确认更新。详见 `shared/PUBLIC_DATA_MODEL.md` §3–§4。
15. **字段演化**：新增 optional 字段允许且不破坏已有记录；新增 required 字段、删除/重命名字段、修改字段类型或语义须用户批准并做兼容/迁移评估；未声明字段不允许；现有记录不得自动修改（§6.5.1、`shared/PUBLIC_DATA_MODEL.md` §6.6）。
16. **真实确认与模拟标记**：生产环境的授权/确认仅指真实用户针对具体 `pub-ID`/操作作出的明确确认（`confirmed: user_requested | explicit | user_confirmed`）；Agent 自身的检查通过、推荐或推演不构成用户确认。测试/沙盒中的模拟用户输入（如 `SYNTHETIC USER ...`）仅用于测试，须在测试记录/日志中显式标注（如 `simulated_input`、`confirmed: synthetic_simulated`）；`synthetic_simulated` 不是生产授权枚举值，不得作为真实授权凭证，也不得写入真实 `Personal_Archive/` 或真实 `Public_Archive/`。
17. **治理政策**：展示分类（Type/Category/Tags/Export Target 分离；推荐 `academic`/`awards`/`activities`/`projects`）、六维 Eligibility（Eligible/Conditional/Ineligible/Already Covered，硬性来源门不得降低）、生命周期映射与维护/审核边界以 `shared/PUBLIC_GOVERNANCE.md` 为统一入口；Rejected 映射 `archived`，Published 由 `publications[]` 表达，Candidate 为候选清单层概念，不新增状态/字段。Eligible 与 Review PASS 均不等于 Approval；Agent 只可检查/评估/建议，不得自行批准、修改 Personal `visibility` 或执行 Publish；定期复核建议 6–12 个月，不得未经授权自动创建定时任务。

---

## §1 Initialize（初始化 Public 工作区）

**输入**：`<Personal 根>`（必需）与 `<Public 根>`（用户指定；未指定时默认 `<Personal 根>/../Public_Archive/` 并请用户确认）。

**步骤**：

1. **确认路径**：要求用户给出或确认两个绝对路径；回复中复述最终使用的路径。
2. **检查 Skill 配置与 Personal**：
   - 确认 `<Personal 根>/06_System/CONFIG.yaml` 存在（不存在 → 说明需先初始化 Personal Archive，停止）。
   - 读取 `modules.public_archive_manager.enabled` 与 `source_restrictions`（只读，不修改）；记录启用状态用于报告（未启用不阻断空工作区初始化，但 Select 等内容流程将被阻断）。
3. **路径冲突检查**（不满足则停止并报告）：
   - `<Public 根>` ≠ `<Personal 根>`；
   - `<Public 根>` 不在 `<Personal 根>` 内部；`<Personal 根>` 不在 `<Public 根>` 内部；
   - `<Public 根>` 不在本 Skill 目录内，也不等于 Skill 目录；
   - 不得把 Public 根指向 `Personal_Archive/05_Exports/` 等已有专用目录。
4. **识别 Public 工作区状态**：
   - `<Public 根>/06_System/CONFIG.yaml` 已存在 → **已初始化**：不覆盖任何文件，报告"已初始化（未改动）"，建议运行 §7 Validate；结束。
   - 仅存在部分标准目录/文件 → 增量初始化：只创建缺失项；已存在文件一律保留（不覆盖、不删除、不移动）；未识别文件/目录保留原位并列入报告。
   - 不存在 `<Public 根>` → 创建根目录（仅此场景允许创建根目录）。
5. **创建标准目录**（仅缺失时）：

```text
00_Inbox/Candidates/  00_Inbox/Drafts/  00_Inbox/TypeProposals/
01_Records/
04_Assets/Images/  04_Assets/Documents/
05_Exports/Resumes/  05_Exports/Statements/  05_Exports/Website/  05_Exports/Portfolios/
06_System/
06_System/Templates/   （可选：工作区本地类型专用模板目录，按需创建；见 §3 模板解析）
```

6. **生成系统文件**（仅当对应文件不存在时；已存在一律不覆盖）：
   - `06_System/CONFIG.yaml` ← 基于 `templates/PUBLIC_CONFIG_TEMPLATE.yaml`，填 `workspace_name`（用户未给用根目录名）、`created_at`/`updated_at`（当前时间）、`timezone`（询问或默认 `Asia/Shanghai`）、`personal_archive.path`（`<Public 根>` 到 `<Personal 根>` 的相对 POSIX 路径，跨盘等无法相对时用绝对路径）、`personal_archive.access: read_only`。
   - `06_System/PUBLIC_SCHEMA.yaml` ← 基于 `templates/PUBLIC_SCHEMA_TEMPLATE.yaml`，填 `updated_at`。
   - `06_System/PUBLIC_TYPES.yaml` ← 基于 `templates/PUBLIC_TYPES_TEMPLATE.yaml`，填 `updated_at` 与初始类型 `approved_at`。
   - `06_System/PUBLIC_INDEX.md` ← 空索引骨架（结构见 `shared/PUBLIC_DATA_MODEL.md` §7）。
   - `06_System/SOURCE_MAP.yaml` ← `source_map_version: "0.1"`、`updated_at`、`mappings: {}`。
   - `06_System/PUBLISH_LOG.md` ← 标题 + 追加日志说明 + "（暂无记录）"。
   - `06_System/CHANGELOG.md` ← 追加初始化条目（格式见下方）。
   - `README.md`（工作区根）← 使用说明（通用模板，不含个人内容）。
7. **只初始化空工作区**：**不得**导入任何 Personal 记录、经历、奖项、科研、反思或证据；不得创建任何 `01_Records/pub-*.md`、候选清单、导出文件或看似已公开的个人资料。
8. **完整性检查**：检查目录与文件齐全、YAML 可解析、`personal_archive.access == read_only`；问题原样报告。
9. **输出报告**（不写额外文件）：

```text
== PUBLIC INITIALIZE REPORT ==
Personal 根目录：<abs path>
Public 根目录：<abs path>
状态：新建初始化 / 增量初始化 / 已初始化（未改动）
模块启用（Personal CONFIG modules.public_archive_manager.enabled）：true | false（false 时提示：Select/Transform/Export 等需用户确认启用后方可执行）
创建的目录：...
创建的文件：...
已存在且保留的项：...
未识别且保留原位的项：...
完整性检查：通过 / 问题列表
下一步建议：...
```

**CHANGELOG 初始化条目格式**：

```markdown
## <ISO 8601> — Initialize
- action: initialize
- workspace: <根目录名>
- schema: PUBLIC_SCHEMA.yaml schema_version 0.2
- types: PUBLIC_TYPES.yaml registry_version 0.1（active: profile, experience, achievement, publication, project, research, other）
- confirmed: yes
```

**禁止**：覆盖任何已存在文件；删除/移动未识别文件；在未获用户指定/确认根目录时初始化；初始化时导入 Personal 内容或创建 Public 记录/导出。

---

## §2 Select（筛选候选）

**触发**：用户要求从 Personal 中选择可公开内容（如"为个人主页挑选可以公开的内容"）、或指定某些 Personal 记录作为公开候选；Agent 也可根据用户公开目标推荐候选。

**前置**：模块已启用（否则停止并说明）；Public 工作区已初始化。

**步骤**：

1. **明确目标与范围**：目标场景（resume / statement / website / portfolio 等）、侧重点、时间范围、语言等（**单次参数**，只用于本次候选清单与说明）。
2. **读取来源（只读）**：读取 `<Personal 根>/06_System/CONFIG.yaml` 的 `source_restrictions`；读取 `<Personal 根>/06_System/INDEX.md` 定位候选；打开候选记录核对（INDEX 仅导航，以记录为准）。只读取已授权来源；权限不明的来源不处理，先询问用户。
3. **应用来源准入过滤（全部满足才保留）**：
   - `status: verified` 且 `visibility: public_candidate` 且 `sensitivity: S0`（缺省视为 S0）；
   - `type` ≠ `reflection`；
   - 来源/内容的 `quote` 与 `export` 均允许（无 Global Exclusion、`source_restrictions` 或 `no_quote` 限制）；受限来源不得以任何方式绕过；
   - 所使用信息对应的 Claim 不为 `pending` / `conflicted`（public_candidate 记录中未确认内容不得作为公开候选事实）。
   - **排除** `private`、`restricted`、`archived`、`S1`/`S2`、`reflection`、来源受限记录（即使内容高度匹配）。
3a. **六维 Eligibility 评估（硬门通过后）**：按 `shared/PUBLIC_GOVERNANCE.md` §3 评估 **Authenticity / Completeness / Relevance / Privacy / Consistency / Evidence**，并给出统一结果：**Eligible**（可进入正式 Select 候选，不代表批准）、**Conditional**（Needs Confirmation，列明待补充/待确认项，**只写入候选清单 `needs_confirmation[]`，不得进入 `candidates[]` 或直接转 Draft**；不补造事实、不降低敏感级别）、**Ineligible**（不进入 Select/Draft/Export/Publish）、**Already Covered**（已有有效 Public 覆盖，如已有映射，不重复创建）。硬门不满足直接归 Ineligible，不得以“有展示价值”绕过；Eligible/候选均不构成 Approval。
4. **支持两种输入**：
   - **用户主动指定记录 ID**：逐条执行第 3 步过滤；指定了 `private`/`restricted`/`S1`/`S2` 记录 → **拒绝该条**并说明规则与合规路径（若希望公开，需先在 Personal 按 Maintain 流程经用户确认调整隐私等级，属 Personal 修改，本模块不执行）；指定了 `reflection` → 说明 **Reflection 不直接进入 Public Archive**（调整隐私/敏感等级不构成授权），它仅可作为事实线索或写作素材，须先在 Personal Archive 独立核实并形成非 `reflection` 正式记录，再走 Select → Transform → Review；不得复制或改写 Reflection 原文；不泄露私有内容。
   - **Agent 推荐候选**：基于用户公开目标与记录相关性推荐，说明匹配理由。
5. **检查来源状况与隐私风险**：来源记录状态、可见性、证据情况（是否有可引用的公开依据）；识别潜在隐私风险：私人联系方式、证件号、住址、第三方个人信息（合作者/导师/推荐人姓名、单位等）、未公开数据/未发表成果/专利申请、受限制来源内容、其他敏感内容；风险项写入候选清单 `privacy_risks`。
6. **生成候选清单**：写入 `<Public 根>/00_Inbox/Candidates/select-YYYYMMDD-NNN.md`（基于 `templates/PUBLIC_SELECTION_TEMPLATE.md`；不占 `pub` ID；不是公开内容；不对外）。候选清单含：`selection_id`、`created_at`、`purpose`、`requested_by`、`candidates[]`（`personal_record`、`suggested_type`、`suggested_category`、`reason`、`source_status`、`privacy_risks`、`status: pending`；候选条目状态：`pending | converted | excluded`，与类型提案状态无关）、可选的 `needs_confirmation[]`（仅 Conditional，见 §2.1）、`excluded_summary`（仅数量与原因类别）。**不得写入被排除记录的任何 ID/标题/内容**。`suggested_category` 按 `shared/PUBLIC_GOVERNANCE.md` §2 展示分类政策建议（主分类 + 多维度用 tags 思路，不新增 type/目录、不把 Export Target 当 Category、不复制记录）；**Conditional 记录只进入 `needs_confirmation[]`，不写入 `candidates[]`、不占 `pub-ID`、不创建 Public Record、不直接转 Draft**；`needs_confirmation[]` 条目包含 `source_id`、`related_title`、`pending_items`、`reason`、`risk_type`、`required_action`、`status`（`pending | awaiting_user | ready_for_reassessment | resolved | closed`）、`created_at`、`last_updated`——这些状态仅为候选清单内部管理语义，**不得加入 Public Schema/Types**。
7. **输出候选摘要**给用户：

```text
== PUBLIC SELECT ==
目标：<场景 / 目标>
候选清单：00_Inbox/Candidates/select-YYYYMMDD-NNN.md
候选：
  - [res-001] <标题> — 建议类型：experience / category: research；理由：...；隐私风险：...
  - ...
未纳入（仅统计，不泄露内容）：
  - private/restricted：N 条
  - S1/S2 或来源受限：N 条
  - reflection/其他：N 条
待确认（needs_confirmation）：...
说明：候选不构成公开内容，也不构成批准；需经 Transform 生成草稿并通过 Review 用户明确批准后才可导出。
```

**边界**：不修改任何 Personal 记录或隐私等级；不创建 Public 记录（保留给 Transform）；不导出；不发布；候选清单不对外。

### 2.1 Conditional 待确认与重新评估（Needs Confirmation）

- **写入规则**：Select 评估结果统一落位——**Eligible** → 写入 `candidates[]`（`status: pending`）；**Conditional** → **只写入 `needs_confirmation[]`**（不写入 `candidates[]`、不占 `pub-ID`、不创建 Public Record、不创建 Draft）；**Ineligible** → 仅计入 `excluded_summary`（不写 ID/标题/内容）；**Already Covered** → 不重复创建（核对既有映射）。
- **条目字段**（模板 `templates/PUBLIC_SELECTION_TEMPLATE.md`）：`source_id`、`related_title`、`pending_items`、`reason`、`risk_type`、`required_action`、`status`、`created_at`、`last_updated`。状态 `pending` / `awaiting_user` / `ready_for_reassessment` / `resolved` / `closed` **仅属于候选清单内部待确认管理语义，非 Public Schema 或 PUBLIC_TYPES 枚举，禁止写入记录 Schema/Types**。仅已通过硬性来源门的 `public_candidate` 来源可进入此清单；`private`/`restricted`/S1/S2/reflection 等直接 Ineligible，不登记其 ID/标题/内容。
- **用户补充信息后的重新评估流程**：
  1. 按 `source_id`（必要时结合 `related_title`）定位对应 `needs_confirmation` 条目；
  2. 记录用户补充/确认内容，更新 `pending_items`/`required_action`/`last_updated`，按需将 `status` 置为 `awaiting_user` 或 `ready_for_reassessment`；此阶段不创建 Draft/不写 Public Record；
  3. 重新执行硬性来源门（`WORKFLOWS.md` §2 步 3）与六维 Eligibility（`shared/PUBLIC_GOVERNANCE.md` §3）；
  4. **满足全部要求** → 将待确认项 `status: resolved`、更新 `last_updated`，并在候选清单 `candidates[]` 新增对应条目（`status: pending`，保留来源与建议分类/隐私风险）；之后仅可通过正常 §3 Transform 生成 Draft；记录状态变化；
  5. **仍不满足/仍有风险** → 保持 `needs_confirmation[]`（Conditional），更新 `pending_items`/`reason`/`risk_type`/`required_action`/`status`（`pending` / `awaiting_user` / `ready_for_reassessment`）与 `last_updated`，不得进入 `candidates[]` 或 Draft；
  6. **不再符合硬性准入或判定 Ineligible** → 将待确认项关闭（`status: closed` 或移出活跃清单），按 `shared/PRIVACY.md` §3 不将 private/restricted/S1/S2/reflection 的来源 ID/标题/内容留在 Public 候选清单中；仅在 `excluded_summary` 记录数量与原因类别，不得创建 Draft/Public Record。
- **禁止**：**不得允许 Conditional 直接转为 Draft** 或跳过 Candidate→Transform 流程；Agent 不得擅自补全缺失事实、降低敏感级别、修改 Personal `visibility`、创建 `pub-ID`/Public Record 或修改 Schema/Types/Config；`needs_confirmation` 不得对外当作候选或公开内容。

---

## §3 Transform（转换为公开表达）

**触发**：用户要求将候选清单（`select-*`）或指定 Personal 记录转换为公开表达草稿；或修改已有 `draft`/`review` 记录。

**前置**：模块已启用；候选来源已通过 §2 过滤（Transform 前再次核验来源仍满足准入条件，不满足则停止并报告）。

**步骤**：

1. **确定来源与类型**：
   - 来源可为一对一、一对多（组合多条 Personal 记录）、或用户指定；可无 Personal 来源但需用户确认核验说明。
   - **类型判断（分类不匹配处理 §9）**：检查 `PUBLIC_TYPES.yaml` 中 `active` 类型能否准确表达；准确匹配 → 使用；只能勉强匹配 → 说明不准确之处并请用户选择；无法容纳 → 提出类型新增建议（写入提案文件，**不得自行修改注册表**）；偶发内容可暂用 `other` 并注明待分类。
   - **展示分类判断（与 Type 区分）**：`category` 是展示分类，不等于 `type`。若推荐展示分类 `academic`/`awards`/`activities`/`projects`（及可选 `profile`/`other`）无法准确表达内容，按 `shared/PUBLIC_GOVERNANCE.md` §2.1 向用户说明不适配原因、提出新展示分类建议、可暂用 `other` 并标注待分类，**等待用户确认**；不得擅自修改 Schema/Types/Config、分类词表或改用 §9 Type 注册表流程。
2. **分配 Public ID**：`pub-NNN`（3 位起，超过 999 自然进位）；基于当前 `01_Records/` 与 `CHANGELOG.md` 中已有最大序号 +1；分配后永不变更、永不复用；不得提前占用未创建的 ID。
3. **更新/创建候选状态**：候选清单中对应条目 `status` 改为 `converted`（或 `excluded`），可注明 `draft_id`（可选）。
4. **编写公开表达（严格规则）**：
   - **允许**：重组顺序、合并/综合多条来源、压缩概括（不改变含义）、按目标场景调整表达、翻译（事实不变）、使用明确占位符标注不确定。
   - **禁止**：
     - 补充来源记录中没有的事实、数字、日期、机构、奖项或经历；
     - 夸大个人贡献、研究成果或荣誉（如把"参与"写成"主导"，把"co_author"写成"first author"）；
     - 改变角色、作者位次、奖项等级、发表状态、日期、机构名；
     - 把 `pending`/`conflicted` Claim 或 `agent_inference` 写成确定事实；`user_confirmed` 与 `verified` 不混写；
     - 直接引用或可识别地实质复述 `no_quote`/受限来源内容（含改写绕过）；
     - 把 Personal `reflection` 的文字/观点直接作为公开内容（仅可作为线索，须先在 Personal 独立核实并形成非 reflection 正式记录，见 §0 规则 13）；
     - 写入私人敏感信息（证件号、住址、私人电话/邮箱等）；
     - 使用 `private`/`restricted`/S1/S2 记录内容。
   - **不确定内容**：使用占位符 `[待确认：具体问题]`（如 `[待确认：起止时间]`、`[待确认：导师是否同意公开姓名]`）；不得猜测。
5. **按注册表解析模板**（不得按类型名硬编码；完整规则见 `shared/PUBLIC_DATA_MODEL.md` §6.5）：
   - 读取目标类型在 `PUBLIC_TYPES.yaml` 的条目（必须 `status: active`）。`type` 未注册或非 active → **停止写入**，按 §9 分类不匹配处理（说明/提案或暂用 `other`），不得用默认模板绕过。
   - 条目 `template` 字段非空 → **严格使用该路径**：
     - `templates/PUBLIC_*_TEMPLATE.md`（相对 Skill 根，内置模板；如 `templates/PUBLIC_PROFILE_TEMPLATE.md`、`templates/PUBLIC_RECORD_TEMPLATE.md`）；
     - `06_System/Templates/<type_id>_TEMPLATE.md`（相对 Public 根，工作区本地专用模板；文件名须与 `type_id` 对应）。
     - 路径非法（绝对路径/`..`/不在允许位置/命名不符）或文件不存在 → **停止写入并报告 ERROR（PV-19）**；不得静默回退默认或其它类型模板。
   - 条目 `template` 缺失/为空 → 回退默认模板 `templates/PUBLIC_RECORD_TEMPLATE.md`，并在输出摘要与校验报告中明示（PV-19 WARNING）；显式 `template` 优先，默认模板不得覆盖显式配置。
6. **写入 Public 记录**：`<Public 根>/01_Records/<id>.md`（结构见 `shared/PUBLIC_DATA_MODEL.md` §2；使用上一步选定模板）：
   - `review_status: draft`；
   - `type` 为 active type_id；`category` 为主要展示分类的开放标签（可 null，推荐值 `academic`/`awards`/`activities`/`projects`，规则见 `shared/PUBLIC_GOVERNANCE.md` §2）；`tags` 可表达多个次级展示维度；不得将 `export_target` 当作 `category`、不得为多分类复制记录、不得新增 Type/Schema 枚举/分类目录；
   - `fields` 按类型注册表填写：仅可使用该类型 `required_fields`/`optional_fields` 已声明的字段（未声明字段不允许）；缺必填字段留 `null` 并提示，不得编造；
   - `sources` 列 Personal 记录 ID；无来源则 `sources: []`，且必须先向用户确认核验依据后填 `verification_note`（无法确认则保持占位并待确认，不得批准）；
   - `assets: []`（不自动复制 Personal 证据；仅用户提供并确认可公开的资产才保存到 `04_Assets/` 并引用）；
   - `publications: []`；`last_reviewed: null`；`approved_at: null`；`created_at`/`updated_at` 当前时间。
7. **创建/更新 SOURCE_MAP 映射**（`06_System/SOURCE_MAP.yaml`）：

```yaml
mappings:
  pub-001:
    sources:
      - record: res-001
        relationship: primary      # primary | supporting | reference | derived
        note: ""
    last_checked: <当前 ISO 8601>
    pending_review: false
    change_note: null
```

   - 一条 Public 关联多条 Personal → 多条 `sources` 项；多条 Public 共享同一来源 → 各自映射条目都指向同一 `record`；
   - 无来源记录也登记映射（`sources: []`）；更新 `updated_at`。
8. **更新索引与日志**：重建 `06_System/PUBLIC_INDEX.md`（记录总览 + 状态计数 + 待复核来源）；追加 `06_System/CHANGELOG.md`：

```markdown
## <ISO 8601> — Create draft `pub-001`
- action: create_draft
- file: 01_Records/pub-001.md
- type: experience
- sources: [res-001]
- selection: select-YYYYMMDD-NNN（如有）
- confirmed: draft（未批准）
```

9. **输出草稿摘要**：列出 pub-ID、类型/category、来源、占位符与待确认事项、隐私风险、所选模板；明确说明"**草稿尚未批准，不可导出或公开**；需经 Review 与用户明确批准"。

**修改已有 draft/review 记录**：只修改用户指示的字段 + `updated_at`（不擅自改动无关字段）；保持 `review_status`（若在 review 可退回 draft 或按指示）；追加 CHANGELOG。**不得直接修改 `approved` / `withdrawn` / `archived` 记录**（修改 approved 走 §6 Maintain 并重新 Review）。

---

## §4 Review（审核与批准）

**触发**：用户要求审核某条/某批 Public 记录；或 Transform 后提交审核。

**前置**：模块已启用；目标记录 `review_status` ∈ {`draft`, `review`}（`candidate` 需先 Transform 成 draft）。

**步骤**：

1. **进入审核**：将目标记录置 `review_status: review`（记录 `review_note` 可选），重建 INDEX/追加 CHANGELOG。
2. **执行审核检查清单**（唯一操作清单；须覆盖 `shared/PUBLIC_GOVERNANCE.md` §5 的九方面——身份/事实/来源/完整性/隐私/Schema/分类与长期价值/状态发布/日志——并逐项在回复/清单中标注结果）：

```text
== PUBLIC REVIEW CHECKLIST — pub-001 ==
记录：01_Records/pub-001.md（type: ... | category: ... | title: ...）
审核版本 SHA-256：<approval 对象哈希>
来源映射：SOURCE_MAP[pub-001] → res-001（primary）| 无来源：verification_note=...

[ ] 1. 身份与版本：pub-ID/文件路径/审核对象版本 SHA-256 已记录；无重复或已有覆盖（Already Covered 不重复导入）
[ ] 2. 事实准确性：逐条与来源 Personal 记录/claims 比对，数字/日期/角色/贡献/机构/作者位次/奖项等级无夸大或改变；团队成果与个人参与明确区分
[ ] 3. 来源可信度与准入：SOURCE_MAP 映射齐全、sources 一致；硬性来源门（verified + public_candidate + S0 + 非 reflection + quote/export 允许）全部满足；Claim 非 pending/conflicted；无来源内容有 verification_note；pending_review 已处理
[ ] 4. 内容完整性：核心事实/类型必填字段完整且非空；无 `[待确认：…]` 占位符；日期/摘要/正文足以准确理解；无编造缺失事实
[ ] 5. 隐私与最小公开：无 private/restricted/S1/S2/reflection/日记内容；无证件号/住址/私人联系方式/凭证/证书编号细节/Raw/Evidence/内部路径；第三方姓名/单位与公开资产经用户确认；仅保留必要事实
[ ] 6. Schema 与模板合法性：YAML 可解析；核心字段/枚举/type active/fields 仅声明字段且 required 完整；模板按注册表 template 解析且合法；ID 唯一、平铺 01_Records/
[ ] 7. 分类合理性与多维展示：type/category/tags/export_target 分离；主 category 按治理推荐分类（academic/awards/activities/projects 或合法开放标签）；推荐分类均不适配时已按 Governance §2.1 说明并建议新展示分类/暂用 other 标注待分类并等待用户确认（不改 Schema/Type/词表）；多维度用 tags 不复制记录，不把 export_target 当 category
[ ] 8. 长期展示价值与语言：具有明确长期展示价值（不绑定单份简历/申请）；文字清晰克制、无未证实评价性夸大、无模板残留/占位符
[ ] 9. 状态与发布一致性：review_status/approved_at 合法；publications[] 历史完整；重审时 active 条目 content_stale: true；approved 不等于 published；未擅自 Export/Publish
[ ] 10. 日志与索引完整性：CHANGELOG/PUBLISH_LOG 追加式记录完整；INDEX/SOURCE_MAP 与记录一致；如涉及批准，批准版本 SHA 与 CHANGELOG approved_version 一致
[ ] 11. 是否需要新增 Type：是 → 按 §9 提交提案（不得自行改注册表）/ 否（展示分类不新增 Type）
[ ] 12. 重新审核情形（如有）：publications[] 历史条目保留、active 条目 content_stale: true；外部已有版本仍为 published 且可能与当前待审内容不一致

Agent 审核建议（仅建议，不等于 Approval）：PASS | PASS WITH NOTES | FAIL
阻断/待确认项：...
用户决定（仅真实用户明确作出，Agent 不得代填）：待用户决定（批准 / 要求修改 / 拒绝）
```

3. **用户决定**（必须明确、指向具体 `pub-ID`；状态概念映射：Candidate 为候选清单层、Pending Review 即 `draft`/`review`、Rejected 映射 `archived`、Published 由 `publications[]` 表达，不新增状态；详见 `shared/PUBLIC_GOVERNANCE.md` §4）：
   - **批准（approve）** → 执行批准前置检查（全部满足才可写入 `approved`）：
     - `type` 在 `PUBLIC_TYPES.yaml` 中为 `active`；`fields` 满足该类型全部 `required_fields`（非空，非 `null`）且仅包含该类型已声明的字段（无未声明字段）；
     - 无 `[待确认：…]` 占位符（标题/摘要/正文/fields）；
     - `sources` 非空且全部映射完整、来源满足准入（`verified` + `public_candidate` + `S0` + 非 `reflection` + `quote/export` 允许）；或 `sources: []` 且有非空 `verification_note`；
     - `assets[]` 均有效且经用户确认可公开；
     - `SOURCE_MAP` 该记录 `pending_review: false`；
     - 无未解决冲突 / 待确认事项；六维 Eligibility（Authenticity/Completeness/Relevance/Privacy/Consistency/Evidence，见 `shared/PUBLIC_GOVERNANCE.md` §3）均通过，无未解决 Conditional 项；
     - 若存在 active（`exported`/`published`）publication 条目：确认历史状态保留、**不自动清除 `content_stale`**；在批准输出中明确提示 stale 条目仍需重新导出（§5）或由用户更新外部平台后确认（§6.4）。
     → 写入：`review_status: approved`、`approved_at: <当前 ISO 8601>`、`last_reviewed: <今天 YYYY-MM-DD>`、`review_note`（可选）、`updated_at`；**保留 `publications[]` 原条目及 `content_stale` 状态（不自动删除/不自动清除）**；更新 `SOURCE_MAP.mappings[pub-id].last_checked`（当前时间）；重建 `PUBLIC_INDEX.md`；追加 `CHANGELOG.md`（`action: approve`，记录 `approved_by: user`、`confirmed: explicit`、如有 stale 条目则记 `stale_targets`）。
     → 若前置检查不满足：**阻断批准**，列出未满足项，保持 `review` 或退回 `draft`，不得降级通过。
     - **字段缺失的重新验证**：PV-06 对必填缺失/未声明字段为 WARNING 级报告，但本条批准前置条件必须阻断批准；因 required 字段缺失被阻断的记录，须完成迁移/补齐并重新通过 PV-06 及全部前置检查后才能批准（仍需用户明确批准）；不得通过手动修改 `review_status`/`approved_at` 或其它字段绕过此限制。
   - **要求修改（revise）** → `review_status: draft`、`review_note` 记录用户要求、`updated_at`；Agent 仅改用户指定点；**保留 `publications[]` 历史与当前 `content_stale` 状态（不删除/不重置）**；修改后重新提交 Review（`review`）并重新展示清单；不得直接批准。
   - **拒绝（reject）** → `review_status: archived`、`last_reviewed: <今天>`、`review_note` 记录原因、`approved_at: null`、`updated_at`；**保留 `publications[]` 历史（不删除/不自动改为 withdrawn）**；记录保留为审计轨迹；重建 INDEX、追加 CHANGELOG（`action: reject`）；不进入导出。
4. **回复与告知**：明确当前状态（已批准 / 需修改 / 已拒绝 / 仍待在审），批准不等于发布；批准后可进入 §5 Export（由用户发起）。

**禁止**：Agent 自行批准或以"已检查通过"替代用户批准；把 `public_candidate`、`verified`、用户曾经公开过类似内容、用户未反对等视为批准；批准时跳过前置检查；批准后立即自动导出或发布。

---

## §5 Export（导出公开内容）

**触发**：用户要求基于已批准的 Public 记录生成简历/个人陈述/主页内容/作品集等输出。

**前置**：模块已启用；`<Public 根>/05_Exports/` 目录存在；目标输出场景属于 `CONFIG.exports.targets`（默认 `resume` / `statement` / `website` / `portfolio`）。

**场景与目录映射**：

| export_target | 输出目录 | 第一版输出规范（摘要） |
|---|---|---|
| `resume` | `05_Exports/Resumes/` | 结构化履历（模块：个人简介/教育/科研/项目/荣誉/技能等）；每条陈述可追溯；不写未批准内容 |
| `statement` | `05_Exports/Statements/` | 叙述性个人陈述素材（主题段落）；仅用 approved 记录事实与用户确认过的公开表述；不做无依据自我评价 |
| `website` | `05_Exports/Website/` | 个人主页/站点内容 Markdown/数据稿：分节内容与卡片条目；第一版不生成 HTML/CSS/JS，不构建/部署站点 |
| `portfolio` | `05_Exports/Portfolios/` | 作品集条目列表：标题、摘要、时间、公开资产引用（如有）、对应 pub-ID；仅引用已授权公开资产 |

**步骤**：

1. **选定范围与本次参数**：用户指定场景、目标、排序、篇幅、语言、时间范围、读者等（仅本次，写入导出文件 `export_params`，不写长期配置）。
2. **核对来源记录（只读）**：打开候选 approved Public 记录，逐条确认 `review_status == approved`；**严格排除** `candidate` / `draft` / `review` / `withdrawn` / `archived` 记录（即使曾批准或曾导出）；检查：无 `[待确认：…]` 占位符、SOURCE_MAP 无 `pending_review: true`、来源仍满足准入（若来源已被降级为 private/受限，停止并提醒先处理）。若 eligible 记录为空 → 报告并停止，不编造内容。**重新审核后出现 `content_stale: true` 的 active 条目时仍可重新导出（不会自动更新外部平台）；导出前向用户列出 stale 条目并在导出摘要中说明。**
3. **编写导出内容**：
   - 只使用 approved 记录的 `title`、`summary`、`dates`、`fields`、正文事实与 `assets` 引用；
   - 允许重组/排版/翻译/压缩概括，不改变事实；不添加新事实、不夸大；
   - 不出现任何非 approved 记录（含 private/restricted/Personal 内部信息）的 ID、标题或内容；
   - 每条陈述应能追溯到 `source_public_records` 中的 pub-ID（可在正文按模块注明 `[pub-001]` 或集中列于 `export_params.traceability` / 导出末尾"来源映射"）。
4. **写入导出文件**：`<Public 根>/05_Exports/<目录>/<YYYYMMDD>-<slug>.md`（模板 `templates/PUBLIC_EXPORT_TEMPLATE.md`），front matter：

```yaml
export_id: exp-YYYYMMDD-NNN
export_target: resume
status: exported
exported_at: <ISO 8601>
source_public_records: [pub-001, pub-003]
export_params:
  language: zh-CN
  # 其他本次参数
```

   正文首行：`> 本导出仅来自已批准的 Public 记录；对外发布由用户本人决定并执行。`
   - **重新导出（默认独立版本、不覆盖）**：每次重新导出默认生成新的独立版本文件 `<YYYYMMDD>-<slug>.md`（新文件名须与旧文件区分，如 `-revised`/`-v2`），**不覆盖旧导出文件**；新导出分配新的 `export_id`，并在 `export_params.supersedes_export` 指向被替代的旧 `export_id`（无被替代旧导出时可不填）；旧导出文件继续保留，除非用户另行明确要求归档或清理。仅在本次导出文件写入成功且校验通过后，才按第 5 步清除对应 `exported` 条目的 `content_stale`；导出失败或仅重新批准时不得清除。重新导出只是本地新版本文件，不等于外部发布或部署，不改变 `review_status`、外部发布状态/`url`/`published_at` 或外部平台事实。
5. **更新发布状态与日志**（不改审核状态、不改记录正文）：
   - 对每条涉及的 approved 记录，按 `export_target` 更新 `publications[]`（**不得删除或伪造历史条目**）：
     - 已有同 target 条目 `status: exported` → 更新该条目 `content_stale: false`（本次导出为新版本；`note`/`updated_at` 可选更新）；
     - 已有同 target 条目 `status: published` → **保留其 `status: published`、`url`、`published_at` 与 `content_stale` 不变**（本地导出不改变外部平台事实；如原 `content_stale: true` 保持 true，提示用户更新外部平台后按 §6.4 确认清除）；不得把 `published` 降级为 `exported`；
     - 同 target 条目 `status: withdrawn` 或无同 target 条目 → 追加新条目 `{target: <export_target>, status: exported, content_stale: false, url: null, published_at: null, withdrawn_at: null, note: ""}`（保留 withdrawn 历史）；
   - 更新记录 `updated_at`；
   - 追加 `06_System/PUBLISH_LOG.md`（事件 `export`：时间、pub 列表、target、output 路径、`confirmed: user_requested`；格式见 `shared/PUBLIC_DATA_MODEL.md` §7）；
   - 追加 `06_System/CHANGELOG.md`；必要时更新 `PUBLIC_INDEX.md`；
   - 若记录仍存在 `content_stale: true` 的 `published` 条目，在输出摘要中明确提示：外部平台版本仍需用户本人更新并告知后按 §6.4 确认清除 stale。
6. **输出导出摘要**：列出导出文件、使用记录、`source_public_records`、未纳入记录及原因（不泄露私有内容）；**批量导出（一次涉及多条记录）时须明确区分四类：① 本次导出的记录；② 已经导出或发布的记录；③ 不符合导出条件的记录；④ 需要用户进一步确认的记录（如 `content_stale: true` 的 active 条目、来源 `pending_review`、范围歧义等）**；明确说明：**这是本地导出文件，未对外发布；Skill 不自动推送 GitHub、不创建公开仓库、不部署网站、不上传外部服务；发布由用户本人执行**。
7. **用户要求"直接发布"** → 说明上述边界，不执行任何外部动作；可建议用户自行发布，并在用户告知已发布后按 §6 登记 `publications[].status: published`。

**禁止**：使用非 approved 记录；导出 `private`/`restricted`/S1/S2/reflection 内容；自动对外发布；把导出文件写入 Personal `05_Exports/`（旧版 legacy 位置）或 Public 根目录之外。

---

## §6 Maintain（维护）

**前置**：模块已启用；Public 工作区已初始化。所有修改先读取目标记录全文，只改目标字段 + `updated_at`，不擅自改动无关字段。生命周期概念映射与维护政策见 `shared/PUBLIC_GOVERNANCE.md` §4（Candidate 为候选清单层；Pending Review 为 `draft`/`review`；Rejected 映射 `archived`；Published 由 `publications[]` 表达；Withdrawn/Archived 沿用现行；**不新增状态**）。

### 6.1 来源变化检查（Check Sources）

1. 读取 `<Public 根>/06_System/SOURCE_MAP.yaml` 与 `<Personal 根>/06_System/CONFIG.yaml`（`source_restrictions`）。
2. 若 Personal 不可读/路径未配置 → 报告 SKIP/INFO（"无法读取 Personal Archive，来源检查跳过"），不伪造结果。
3. 读取 Personal `06_System/INDEX.md` 定位来源记录路径并打开来源记录（只读）；对每个映射条目检查：
   - **来源不存在**（被删除/合并/改名）→ `pending_review: true`，`change_note: "source missing: <record>"`；
   - **来源已更新**：来源记录 `updated_at` 晚于映射 `last_checked` → `pending_review: true`，`change_note: "source updated: <record> @ <updated_at>"`；
   - **来源不再满足准入**（`visibility` 不再 `public_candidate`、`status` 非 `verified`、`sensitivity` 变为 `S1`/`S2`、`type` 变为 `reflection`、或来源/内容权限不再允许 `quote`/`export`）→ `pending_review: true`，`change_note: "source no longer eligible: <record>"`，并标为**隐私/合规风险**（建议用户立即复核，必要时撤回对应 Public 记录）。
4. 更新 `SOURCE_MAP.yaml`（`updated_at` 及上述标记）；**不自动修改任何 Public 记录内容、不自动改变审核状态、不自动撤回**。追加 `CHANGELOG.md`（如 `action: check_sources` 概要，写明受影响 pub）。
5. 向用户报告受影响记录清单（pub-ID、标题、变化摘要、建议：确认无碍并更新检查时间 / 修改内容（走重审）/ 撤回）。**此摘要不得包含被排除或受限来源的内容**。
6. 用户复核后：
   - **确认无需变更** → `last_checked: 当前时间`、`pending_review: false`、`change_note: null`；更新 `updated_at`、CHANGELOG；可更新记录 `last_reviewed`（如用户确认复核）；
   - **需要内容更新** → 走 §6.2 修改流程（approved 记录修改后回到 `review`，重新 Review 批准）；
   - **来源不可再公开** → 走 §8 Withdraw 流程。

### 6.2 修改 Public 记录（Modify）

| 当前状态 | 允许操作 | 规则 |
|---|---|---|
| `candidate` / `draft` / `review` | 按用户指示修改目标字段 + `updated_at` | 保持草稿层；重新提交 Review；追加 CHANGELOG |
| `approved` | **不得自动修改**；用户明确发起 → 展示变更并确认 | 展示"旧值 → 新值"、影响（SOURCE_MAP、已导出文件、外部发布平台）、确认后修改目标字段 + `updated_at`；**清除 `approved_at`（置 null）、`review_status: review`、`last_reviewed: <今天>`**、`review_note` 记录修改说明；**保留 `publications[]` 全部条目与状态/日期，并将所有 `status ∈ {exported, published}` 条目的 `content_stale` 置为 `true`**（表达外部已有版本仍存在但可能与当前待审内容不一致；`withdrawn` 条目不变）；追加 CHANGELOG；提示外部平台内容需用户自行更新；需用户重新 Review 批准（§4），重新批准不自动清除 `content_stale` |
| `withdrawn` | 不直接编辑为可用；重新启用走 §8 后的 `review` 流程（需用户确认修改后置 `review`，`approved_at: null`；如有 active publications 条目同样置 `content_stale: true`） | 展示并确认；保留 `publications[]` 历史；重新 Review 批准 |
| `archived` | 终态，不可编辑；需要时新建记录 | 用户确认新建 |

修改类型（`type`）须为新类型 `active` 并满足其必填字段；修改 `category`/`tags` 等不影响审核结论的字段仍须记录变更（若记录为 `approved` 且仅非事实性元数据变更如 tags，按用户确认可保持状态不变？**默认从严**：涉及事实/公开表达的修改 → 回到 `review`；纯 `tags` 增删可视为普通修改，记录 CHANGELOG 但需用户确认）。修改 `sources` 需同步 `SOURCE_MAP`。

### 6.3 内容过时检查（Staleness）

- 人工/启发式检查并报告（不自动修改）：`dates.end: present` 但时间已过去/应结束；`last_reviewed` 距今过久（**建议定期复核周期 6–12 个月**，仅提示；不得未经授权自动创建定时任务/后台服务）；`SOURCE_MAP.pending_review: true`；导出文件引用的记录已非 `approved`（PV-20）；失效或未验证的公开链接（人工核对）；内容是否仍具有长期展示价值/隐私是否仍合适。输出待复核清单并可建议：确认无变更更新 `last_reviewed`，或走 §6.2 修改/§8 撤回/§6.6 归档；不自动改状态。

### 6.4 已发布内容复核

- 列出所有 `review_status: approved` 且 `publications` 含 `exported`/`published` 条目、或 `last_reviewed` 较久的记录；**特别列出 `content_stale: true` 的 active 条目（外部/导出内容可能早于当前已批准内容）**；请用户复核；确认无误 → 更新 `last_reviewed`（及可选 `review_note`）、`SOURCE_MAP.last_checked`、`PUBLIC_INDEX.md`、CHANGELOG。
- 用户告知外部平台**首次发布**完成 → 展示变更并确认：对应 `publications[]` 条目 `status: published`、`content_stale: false`、填 `url`（可得时）与 `published_at`；追加 `PUBLISH_LOG.md`（事件 `publish`）与 `CHANGELOG.md`。**Agent 不自行执行发布。**
- 用户告知外部平台**已按新版本更新**（针对 `content_stale: true` 的 `published` 条目）→ 展示变更并确认：该条目 `content_stale: false`、`published_at` 更新为本次日期（可在 `note` 注明），保留 `status: published` 与历史；追加 `PUBLISH_LOG.md`（事件 `publish`/`reconfirm`）与 `CHANGELOG.md`；`review_status` 不变。
- 用户要求从某平台撤回 → 见 §8。

### 6.5 类型注册表维护（Type Registry）

- 审查 `00_Inbox/TypeProposals/` 中 `pending` 与 `deferred` 提案（旧 `proposed` 兼容视为 `pending`），向用户说明建议；**仅用户明确同意后**按 §9 步骤更新 `PUBLIC_TYPES.yaml`（`approved` 或 `active`）；递增 `registry_version`（minor）、`updated_at`；追加 CHANGELOG；同步提案文件 `status`（`approved`/`rejected`/`deferred`/`pending`）与 `decision_*`。
- 停用类型（`deprecated`）需用户确认：已有记录保留，校验 WARNING 提示；不可用于新记录。
- 不得删除已被记录引用的类型条目（改为 `deprecated`）。

#### 6.5.1 字段演化（Type Field Evolution）

修改已有 `active` 类型字段（`required_fields`/`optional_fields`）属"需要确认"级：展示变更 → 用户确认 → 更新 `PUBLIC_TYPES.yaml`（递增 `registry_version` minor、`updated_at`）、追加 `CHANGELOG.md`；**不得自动修改任何现有记录**。最小规则见 `shared/PUBLIC_DATA_MODEL.md` §6.6：
1. **新增 optional 字段**：允许扩展；已有记录不受影响（缺该字段不报错、无需迁移）。
2. **新增 required 字段**：需用户明确批准 + 先逐条评估现有记录（列出缺失记录清单）并给出迁移/补齐方案（经 Maintain 逐条用户确认补齐）或暂缓；生效后缺失该字段的既有记录由 PV-06 WARNING 报告且 Review 阻断批准。
3. **删除字段**：需用户批准 + 明确迁移方案（受影响记录与保留/清空/迁移方式）；不得静默删除；未迁移旧字段由 PV-06 报为未声明字段。
4. **重命名字段**：需用户批准 + 明确迁移方案（old → new 映射、受影响记录逐条确认更新）；不得直接静默改名；迁移完成前 PV-06 报未声明/缺必填字段。
5. **修改字段类型或语义**：需兼容性评估与迁移要求；不得自动转换已有值；声明类型与实际值不符由 PV-06 报告。
6. **未声明字段**：不允许；仅已声明字段可出现于 `fields`（`other` 类型额外字段须先加入其 `optional_fields`）。

### 6.6 归档（Archive）

- 用户明确确认（展示目标 `pub-ID`、标题、状态、影响）→ `review_status: archived`、`last_reviewed: <今天>`、`approved_at: null`、`review_note` 记录原因、`updated_at`；**不删除或自动改写 `publications[]` 历史**；若存在 `exported`/`published` active 条目 → 向用户确认并仅在用户确认外部已撤下后同步标记 `status: withdrawn`、`withdrawn_at`、`content_stale: false`（外部平台需用户自行撤下）；追加 `PUBLISH_LOG.md`（事件 `archive`，字段见 `shared/PUBLIC_DATA_MODEL.md` §7）、`CHANGELOG.md`；重建 `PUBLIC_INDEX.md`；保留记录文件与历史。

### 6.7 撤回（Withdraw）

- 见 §8（从 Public Archive 撤回记录或从某平台撤回）。

---

## §7 Validate（校验）

**输入**：用户要求检查 Public 工作区（或 Initialize / Review / Maintain 后建议执行）。只读；Initialize/Validate 不要求模块启用。

**步骤**：

1. 读取 `<Public 根>/06_System/PUBLIC_SCHEMA.yaml`、`PUBLIC_TYPES.yaml`、`CONFIG.yaml`、`SOURCE_MAP.yaml`、`PUBLIC_INDEX.md`、`PUBLISH_LOG.md` 与 `shared/VALIDATION_RULES.md` §2.3。
2. 枚举：`01_Records/` 全部 Public 记录；`00_Inbox/Candidates/`、`00_Inbox/TypeProposals/`；`04_Assets/`；`05_Exports/` 下全部导出文件；`06_System/` 文件。
3. 读取 `<Personal 根>`（若 CONFIG 中 `personal_archive.path` 可解析且存在）：只读读取 Personal `06_System/INDEX.md` 与来源记录用于 PV-11；不可读 → PV-11 报告 INFO/SKIP。
4. 逐项执行 PV-01 ~ PV-21 及补充检查：

| 编号 | 校验项 | 级别 | 检查内容 |
|---|---|---|---|
| PV-01 | 必需核心字段缺失 | ERROR | 缺 `id`、`type`、`title`、`review_status`、`fields`、`sources`、`assets`、`publications`、`last_reviewed`、`created_at`、`updated_at` 任一 |
| PV-02 | front matter 解析失败 | ERROR | 缺 front matter / YAML 不可解析 / 字段类型明显错误 |
| PV-03 | Public ID 重复 | ERROR | 多条记录同 `id` |
| PV-04 | Public ID / 文件名 / 位置不合规 | ERROR | `id` 不符合 `pub-<NNN>`；文件名 ≠ `<id>.md`；记录不在 `01_Records/`；`00_Inbox/` 中出现带正式 `pub-` id 的记录 |
| PV-05 | 类型未注册或未正式启用 | ERROR / WARNING | `type` 不在注册表或 status 为 `proposed`/`approved` → ERROR；`deprecated` → WARNING |
| PV-06 | 类型字段合规（必填/未声明/类型） | WARNING | `fields` 缺 `required_fields` 字段或值为 `null`；出现未在 `required_fields`/`optional_fields` 声明的字段（未声明字段不允许）；已声明字段值类型与注册表声明 `type` 明显不符（可选字段 null 允许）→ WARNING（Review 批准前置阻断必填缺失与未声明字段） |
| PV-07 | 审核状态缺失或非法 | ERROR | `review_status` 不在 `candidate/draft/review/approved/withdrawn/archived` |
| PV-08 | 审核状态字段一致性 | ERROR | `approved` 缺 `approved_at` 或 `last_reviewed`；`withdrawn`/`archived` 缺 `last_reviewed`；非 `approved` 却有非空 `approved_at` |
| PV-09 | 发布状态非法 | ERROR / WARNING | `publications[]` 缺 `target`/`status`；`status` 不在 `exported/published/withdrawn`；`target` 不在枚举；`content_stale` 非 boolean → ERROR；`status: exported` 的 target 不在 `{resume,statement,website,portfolio}` → ERROR；`published` 缺 `published_at` → WARNING |
| PV-10 | 来源映射完整性 | ERROR / WARNING | 无映射 → ERROR；`sources` 与映射 `sources[].record` 集合不一致 → ERROR；`relationship` 非法 → ERROR；孤儿映射 → WARNING |
| PV-11 | 来源越界或不可追溯 | ERROR / WARNING | Personal 可读时：来源不存在 → WARNING；来源为 `private`/`restricted`/`archived`/`S1`/`S2`/`reflection` → ERROR；来源非 `verified` 或非 `public_candidate` → ERROR；Personal 不可读 → INFO（SKIP） |
| PV-12 | 来源变化待复核 | WARNING | 映射 `pending_review: true` |
| PV-13 | 待确认占位符残留 | ERROR / WARNING | `title`/`summary`/正文/`fields` 含 `[待确认：`/`[待确认:`：`approved`/`withdrawn`/`archived` → ERROR；`draft`/`review`/`candidate` → WARNING |
| PV-14 | 无来源且无核验说明 | WARNING | `sources: []` 且 `verification_note` 为空/null |
| PV-15 | 公开资产引用无效 | WARNING | `assets[].path` 不是 `04_Assets/` 内相对路径、文件不存在或越界 |
| PV-16 | PUBLIC_INDEX 不一致 | WARNING | INDEX 缺少/多出记录或 id/type/title/review_status 不符；状态计数不符；待复核来源列表不符 |
| PV-17 | 发布状态与审核状态一致性（含重新审核） | ERROR / WARNING | ① `candidate` 存在 `exported`/`published` → ERROR；② `draft`/`review` 存在 active 条目且任一 `content_stale` 不为 `true` → ERROR（全部 active 条目 `content_stale: true` 时视为重新审核中的历史发布，允许）；③ `approved` 存在 `content_stale: true` 的 active 条目 → WARNING（需重新导出/外部更新确认）；④ `withdrawn`/`archived` 仍有 active 条目 → WARNING；⑤ `withdrawn`/`archived` 条目的 `content_stale` 忽略 |
| PV-18 | 正文 content 为空 | ERROR | 正文为空或仅空白 |
| PV-19 | 类型注册表结构 / template 元数据非法 | ERROR / WARNING | `PUBLIC_TYPES.yaml` 解析失败/缺 `types`/`type_id` 缺失或重复/`status` 非法/缺 `display_name`/`description`/`applicable_content`/`required_fields`/`optional_fields`/`introduced_version`/字段定义缺 name 或 type → ERROR；`template` 缺失/空 → WARNING（回退默认模板 `templates/PUBLIC_RECORD_TEMPLATE.md` 并明示）；`template` 显式路径非法（非 `templates/PUBLIC_*_TEMPLATE.md` 或 `06_System/Templates/<type_id>_TEMPLATE.md`、含 `..`/绝对路径/本地文件名与 type_id 不符）或文件不存在 → ERROR（Transform 停止，不得回退） |
| PV-20 | 导出文件来源不合规 | ERROR / WARNING | `05_Exports/` 文件缺 `source_public_records` 或为空（WARNING）；引用不存在 Public 记录（ERROR）；引用记录当前非 `approved`（ERROR）；导出含 `[待确认：` 占位符（ERROR） |
| PV-21 | 隐私/凭证模式扫描 | WARNING | 启发式扫描明显敏感信息模式（证件号、私人电话、住址、密码/API Key/token 等）→ WARNING 提醒人工复核 |

   补充检查：路径含 `..`/绝对路径/盘符 → ERROR；`PUBLIC_SCHEMA.yaml`/`CONFIG.yaml` 解析失败或 `personal_archive.access` 非 `read_only` → ERROR；`PUBLIC_TYPES.yaml` 出现 `proposed` 状态正式条目 → WARNING；`00_Inbox/TypeProposals/*.md` 提案文件 `status` 缺失或不在 `{pending, deferred, approved, rejected}`（旧 `proposed` 兼容视为 `pending`）→ WARNING；模板解析基准：`templates/...` 相对 Skill 根，`06_System/Templates/...` 相对 Public 根（不得绝对路径/`..`）；Personal 不可读的跳过项如实报告。
5. 输出报告（格式）：

```text
== PUBLIC VALIDATION REPORT ==
根目录：<Public 根绝对路径>
时间：<ISO 8601>
范围：Public 记录 N 条（01_Records）；候选清单 a；类型提案 b；注册表类型 c 个（active x）；导出文件 d
摘要：ERROR x | WARNING y | INFO z | 需人工判断 w

[ERROR] PV-05 类型未注册或未正式启用 — 01_Records/pub-003.md（id: pub-003）
  说明：...
  建议：...

[WARNING] PV-12 来源变化待复核 — pub-001
  说明：...
  建议：...

需人工判断：
  - <无法自动判断的问题，如实列出，不修复>
```

6. **不自动修复**：仅报告与建议；需要修复的按 Maintain 流程经用户确认执行。**例外**：`06_System/PUBLIC_INDEX.md` 为纯派生索引，允许校验后直接重建并告知用户（同时消除 PV-16）。

---

## §8 Withdraw（撤回）

**生命周期与历史保留**：状态映射与维护规则见 `shared/PUBLIC_GOVERNANCE.md` §4（Rejected→`archived`、Published 由 `publications[]` 表达，不新增状态）；撤回不删除记录文件与历史日志，只追加变更/发布事件，保留既有审计轨迹。

**触发**：用户要求撤回某条 Public 内容、或从某个外部平台撤回某条内容。

**前置**：模块已启用。撤回属于**明确确认**级操作：必须展示目标与后果，用户回复必须明确指向该操作；含糊回复重新询问，不执行。

**状态前置（R-07 明确）**：`return_from_archive`（§8.1）仅适用于 `review_status: approved` 的记录；`candidate` 不适用；`draft`/`review` 的放弃请走 Review 拒绝（→ `archived`）；`withdrawn` 无需再次撤回（重新启用走 `review`）；`archived` 为终态。平台撤回（§8.2）要求记录当前 `review_status: approved` 且存在对应 `publications[]` 条目。

### 8.1 从 Public Archive 撤回记录

1. 读取目标记录与关联信息：`pub-ID`、标题、类型、当前 `review_status`、`publications[]`、相关导出文件、`SOURCE_MAP` 来源（只读摘要）；确认 `review_status: approved`（否则按状态前置处理并停止）。
2. 展示明确确认请求：

```text
【明确确认】从 Public Archive 撤回 Public 记录
目标：pub-001《<标题>》（01_Records/pub-001.md，当前状态：approved）
影响：
  - review_status: approved → withdrawn；approved_at 清除；last_reviewed 更新；记录文件保留（历史可追溯）
  - publications[] 历史条目保留（不删除、不自动改写状态；外部平台可能仍在展示旧版本）
  - 该记录不再可被 Export；现有导出文件（如有）需用户决定移除或重新生成
  - 外部平台发布状态（如有）：<列出 publications>；Skill 不执行外部删除，请用户自行撤下外部内容；确认撤下后按 §8.1 第 4 步登记
  - 不修改/不删除任何 Personal 来源记录（res-001）
请回复"确认撤回 pub-001"以继续。
```

3. 用户明确确认后：
   - 修改记录：`review_status: withdrawn`、`approved_at: null`、`last_reviewed: <今天>`、`review_note`（填写撤回原因/时间）、`updated_at`；
   - **不删除记录文件；不删除、不伪造、不自动改写 `publications[]` 条目**（active 条目保持原 status/url/日期；PV-17 对 withdrawn 仍有 active 条目报 WARNING，作为外部内容仍需处理的提醒）；不修改 Personal 任何文件；
   - 追加 `PUBLISH_LOG.md`（事件 `withdraw`，格式见 `shared/PUBLIC_DATA_MODEL.md` §7：pub、scope: archive、reason、`confirmed: explicit`）；追加 `CHANGELOG.md`；重建 `PUBLIC_INDEX.md`；
   - 若 `publications[]` 仍有 `published`/`exported` 条目：提醒用户外部平台/导出文件仍需处理；仅在用户确认已撤下/撤回后逐条更新为 `status: withdrawn`、`withdrawn_at: <日期>`、`content_stale: false` 并追加 PUBLISH_LOG（事件 `withdraw_platform`）；
   - 输出撤回摘要与后续提醒。
4. `withdrawn` 记录不可导出（PV-20 ERROR 若被导出）；重新启用需经用户确认后置 `review`（**若存在 active publications 条目，将其 `content_stale` 置为 `true`；保留历史**）并重新 Review 用户明确批准（`approved_at` 在批准前保持 `null`）。

### 8.2 从某个平台撤回

1. 用户指定 `pub-ID` 与 `target`（`resume` / `statement` / `website` / `portfolio` / `github` / `linkedin` / `other`）；展示该 `publications[]` 条目与影响。
2. 用户明确确认后：将该条目 `status: withdrawn`、`withdrawn_at: <今天>`、`content_stale: false`、`note` 记录说明；`updated_at`；**保留该条目全部历史字段（不删除、不改为其他 target）**；**记录 `review_status` 可保持 `approved`**（内容仍保留在 Public Archive）；追加 `PUBLISH_LOG.md`（事件 `withdraw_platform`，含 target、`confirmed: explicit`）与 `CHANGELOG.md`；重建 `PUBLIC_INDEX.md`（若状态计数无变化可只提示）。
3. 明确告知：**Agent 不执行外部网站/平台删除或 API 操作**，请用户自行撤下外部平台内容。
4. 不反向修改 Personal 来源记录。
5. **重新发布同 target（历史保留）**：用户日后确认重新发布时，经展示确认后将该条目更新为 `status: published`、`published_at: <新日期>`、`withdrawn_at: null`、`content_stale: false`（或在原 withdrawn 条目旁追加新条目，保留 withdrawn 条目）；追加 `PUBLISH_LOG.md`（`publish`）；历史事件均保留在日志。

---

## §9 分类不匹配处理与类型注册表扩展（Type Proposal）

> **适用范围**：本节仅处理记录内容类型 `type`（`PUBLIC_TYPES.yaml` 注册表）的不匹配/新增/启用；**展示分类 `category`** 的新增/不适配处理见 `shared/PUBLIC_GOVERNANCE.md` §2.1，两者不得混淆，且均不得由 Agent 擅自修改正式体系。

### 9.1 分类不匹配处理（必须按顺序）

1. 检查现有 `PUBLIC_TYPES.yaml` 中 `active` 类型能否**准确**表达该内容；
2. 可以准确匹配 → 使用现有类型；
3. 只能勉强匹配 → 向用户说明分类上的不准确之处（当前类型与内容差距），由用户决定是否仍用现有类型或调整；
4. 现有类型无法合理容纳 → 向用户提出新增类型建议；
5. 建议必须说明：**① 为什么现有类型不适合；② 新类型的定义；③ 适用范围；④ 与现有类型的区别；⑤ 是否值得长期保留为独立类型**；并写入提案文件 `00_Inbox/TypeProposals/typeproposal-YYYYMMDD-NNN.md`（模板 `templates/PUBLIC_TYPE_PROPOSAL_TEMPLATE.md`；`status: pending`，后续可按 §9.2 转 `deferred`/`approved`/`rejected`）；
6. **只有用户明确同意后**，才能修改 `PUBLIC_TYPES.yaml` 正式扩展分类体系；
7. 未经批准，**不得**自行修改 `PUBLIC_TYPES.yaml`、`PUBLIC_SCHEMA.yaml` 或模板；
8. 若只是偶发内容，可暂时使用 `other` 类型（或现有类型 + 正文/`review_note` 注明待分类），不急于新增类型。

### 9.2 提案状态与注册表变更

- 提案文件：`00_Inbox/TypeProposals/typeproposal-YYYYMMDD-NNN.md`（不占 `pub` ID，不对外）。**提案文件 `status` 使用 `pending` / `deferred` / `approved` / `rejected`**（旧称 `proposed` 兼容视为 `pending`）；状态含义与转换：
  - `pending`：待用户决定（初始状态）。`→ approved`（用户明确同意）；`→ rejected`（用户明确拒绝）；`→ deferred`（用户暂缓决定，在 `decision_note` 记暂缓原因）。
  - `deferred`：用户暂缓，保留提案待日后评估。`→ pending`（用户要求重新评估/恢复待决定）；`→ approved`（用户直接同意）；`→ rejected`（用户拒绝）。
  - `approved`：用户已明确同意（提案文件归档；按用户决定在注册表登记 `approved` 暂不启用或 `active` 正式启用）。终态；如需修改另提新提案。
  - `rejected`：用户明确拒绝（注册表不变）。终态；如需重新提出另提新提案。
  - 所有转换由用户明确决定并记录 `decision_at` / `decision_note`。
- **注册表变更（用户明确同意后）**：
  - 用户要求**批准并正式启用** → 在 `PUBLIC_TYPES.yaml` 的 `types` 末尾新增条目，`status: active`、`introduced_version: "<新 registry_version>"`、`approved_at: <当前>`、`approved_by: user`、`deprecated_at: null`；递增 `registry_version`（minor，如 0.1 → 0.2）并更新 `updated_at`；提案文件 `status: approved`、填 `decision_at`/`decision_note`；
  - 用户仅**原则同意、暂不启用** → 在注册表新增条目 `status: approved`（不可用于记录，校验 PV-05 ERROR）；后续启用时改为 `active`、填 `introduced_version`、递增 `registry_version`；
  - 用户拒绝 → 提案文件 `status: rejected`、填 `decision_note`；注册表不变；
- **模板与字段规范（新类型必须遵守，见 `shared/PUBLIC_DATA_MODEL.md` §6.5–§6.6）**：
  - 注册表条目必须提供 `template`（可复用默认 `templates/PUBLIC_RECORD_TEMPLATE.md`，或专用内置模板 `templates/PUBLIC_*_TEMPLATE.md`，或工作区本地模板 `06_System/Templates/<type_id>_TEMPLATE.md`；路径必须为允许的相对 POSIX 路径）；`template` 缺失 → PV-19 WARNING（回退默认模板），显式非法/不存在 → PV-19 ERROR（Transform 停止）。模板命名与存放规则见 §6.5 / `shared/PUBLIC_DATA_MODEL.md` §6.5；提案中须说明采用的模板。
  - 新类型字段定义按 §6.5.1 字段演化规则；新增类型可用 `required_fields`/`optional_fields` 定义自身字段，不影响已有类型记录；
  - 不得为实现类型扩展修改核心 Transform 工作流（Transform 按注册表 `template` 通用解析即可）。
- 所有注册表变更（新增、启用、停用、字段演化）属"需要确认"级：展示变更内容 → 用户确认 → 写入 → 追加 `CHANGELOG.md`（记录旧/新值、提案 ID、确认方式）；重建 `PUBLIC_INDEX.md` 如需要；
- 停用类型：改为 `deprecated`（保留条目，不删除被引用类型），新记录不得使用，已有记录保留（PV-05 WARNING）。

### 9.3 禁止

- 不得为实现扩展而引入插件系统、脚本注册表或复杂多层抽象；类型注册表就是一个 YAML 文件；
- 不得在未获用户批准时修改注册表/Schema/模板或为"未来类型"预建目录/前缀；
- 不得让 `category`（开放标签）承担类型合法性校验（`type` 才受注册表约束）。

---

## §10 辅助说明：Public Retrieve（只读查询）与 `00_Inbox/Drafts/`

### 10.1 Public Retrieve（只读查询，不新增独立写入流程）

- **输入**：对 Public 记录的查询（如按 type/category/status/来源/target 查找、查看发布状态、查看待复核来源）。
- **步骤**：
  1. 读取 `06_System/PUBLIC_INDEX.md` 作为导航（仅派生索引，冲突时以 `01_Records/` 记录为准）；
  2. 打开对应 `01_Records/pub-*.md` 与 `06_System/SOURCE_MAP.yaml` 核对；
  3. 输出每条结果：pub-ID、type/category、title、review_status、publications（含 content_stale）、sources、路径；区分"可对外使用"（仅 approved 且无 stale 提醒）与内部状态；
  4. **只读**：不创建/修改记录、候选、导出或日志；如需修改走 §6 Maintain；
  5. 对外使用/导出只能取 `review_status: approved`；`draft`/`review`/`withdrawn`/`archived` 仅在内部查询中展示并明确标注状态；`pending_review: true` 需提示用户复核；
  6. 不修改 Personal；不自动外部发布；不将 `private`/`restricted`/受限内容带入结果（Public 中不得存在该类内容；若发现按 §7 Validate/隐私规则报告）。
- **报告格式**：

```text
== PUBLIC RETRIEVE ==
查询：<条件>
匹配记录：
  - [pub-001] <title>（type: <type> | category: <category> | review_status: <...> | stale: <yes/no>）
    路径：01_Records/pub-001.md
    sources：<Personal IDs>（SOURCE_MAP pending_review: false）
    publications：<target: status / content_stale>
    （仅 approved 记录可用于 Export/对外；其余仅内部查看）
```

### 10.2 `00_Inbox/Drafts/` 用途

- 可选的非结构化输入区：用户或 Agent 可放入尚未成形的公开素材摘录/自由草稿（不占 `pub` ID、不对外、不进入 `PUBLIC_INDEX.md`、不可导出）。
- 放入前仍须遵守 `core/BOUNDARIES.md` 与 `shared/PRIVACY.md`：**不得**存放 `private`/`restricted`/`S1`/`S2` 内容、认证凭证、Personal Raw/完整 Evidence 或 Reflection 原文的直接复制；不得把 `00_Inbox/Drafts/` 当作绕过来源准入的路径。
- 经用户请求 Transform 时，仍须按 §2/§3 来源准入与用户确认将其中素材转为 `01_Records/` 记录；未转换的文件保留原位，不自动删除。
