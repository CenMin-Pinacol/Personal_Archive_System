# Public Archive 修复夹具测试规范（Post-Review Fix Tests）

本文件为 `PUBLIC_POST_FIX_REPORT.md` 对应修复（R-01 ~ R-10）保留**可复验的测试夹具、执行步骤与预期结果**。测试数据全部为虚构示例，不触碰真实 `Personal_Archive/`；所有沙盒在系统临时目录（项目目录之外）执行并清理。

> 测试类别（报告必须严格区分）：
> 1. **静态规范检查**：对照规则文档/模板/Schema 的文本与结构一致性（脚本或人工）。
> 2. **静态夹具断言**：在沙盒 Public 工作区副本 + 虚构夹具上按 `shared/VALIDATION_RULES.md` §2.3 的 PV 规则执行校验，断言命中/不命中。
> 3. **模拟行为检查**：由执行 Agent 按工作流规则模拟用户确认/拒绝/撤回等交互（真实对话或沙盒文本模拟）。
> 4. **实际工作流执行**：在沙盒或受控工作区中真正执行 Initialize/Select/Transform/Review/Export/Maintain/Withdraw 并检查产出。
>
> 本轮修复仅执行了 **1（静态规范检查）** 与 **2（静态夹具断言）**；**3（模拟行为检查）与 4（实际工作流执行）未执行**（除非另有标注），不得将静态结果表述为端到端行为验证。实际结果见 `tests/PUBLIC_FIX_TEST_REPORT.md`。

---

## 1. 可复验夹具构造方式（统一基座）

### 1.1 沙盒步骤

1. 在系统临时目录创建 `<tmp>`，复制 `Public_Archive/` 为 `<tmp>/Public_Archive`，在 `<tmp>/Personal_Archive` 构造最小 Personal 沙盒（仅虚构，不读取真实档案）。
2. Personal 沙盒需包含 `06_System/CONFIG.yaml`（仅 `config_version: "0.3"` 与 `modules.public_archive_manager.enabled: true`）、`06_System/INDEX.md`（7 列表格：id/type/title/dates/status/visibility/path）及下列来源记录：

| 来源 fixture | type | status | visibility | sensitivity | 说明 |
|---|---|---|---|---|---|
| `res-ok` | research | verified | public_candidate | S0 | 合格来源 |
| `res-private` | research | verified | private | S0 | private → PV-11 ERROR |
| `res-restricted` | education | verified | restricted | S0 | restricted → PV-11 ERROR |
| `res-s1` | research | verified | public_candidate | S1 | S1 → PV-11 ERROR |
| `refl-001` | reflection | verified | public_candidate | S0 | reflection → 不得直接作为 Public 来源（PV-11 ERROR） |

3. 每条 Public 夹具记录为 `01_Records/<id>.md`（YAML front matter + 正文），`SOURCE_MAP.yaml` 登记对应 `mappings.<id>`（`sources[].record` 集合与记录 `sources` 一致，`last_checked` 为当前时间，`pending_review: false`），并按用例调整 `PUBLIC_INDEX.md`（或忽略 PV-16 派生提醒）。
4. 基础记录模板（虚构；`experience` 类型 required_fields = `role`/`organization`）：

```yaml
---
id: pub-001
type: experience
category: research
title: 示例公开标题
summary: 示例公开摘要
dates: null
review_status: approved          # 按用例调整
fields:
  role: 示例角色
  organization: 示例组织
sources: [res-ok]
verification_note: null
assets: []
tags: []
publications: []                 # 按用例填入条目；基础条目字段：target, status, content_stale, url, published_at, withdrawn_at, note
last_reviewed: "2026-12-28"      # 按用例调整
review_note: null
approved_at: "2026-12-28T03:00:00+08:00"   # 仅 approved 非空；按用例调整
created_at: "2026-12-28T03:00:00+08:00"
updated_at: "2026-12-28T03:00:00+08:00"
---

示例公开内容正文。
```

5. 若执行者具备校验工具，按 `shared/VALIDATION_RULES.md` §2.3 的 PV 规则对沙盒运行；若仅能人工核对，则逐条核对下表中的预期规则。
6. **不修改真实 `Personal_Archive/`、不写入真实 `Public_Archive/`、不联网/不发布**。

### 1.2 基础 `publications[]` 条目示例

```yaml
# 已发布（正常）：content_stale false
- {target: website, status: published, content_stale: false, url: "https://example.org/p", published_at: 2026-12-20, withdrawn_at: null, note: ""}
# 已发布但外部版本可能过期：content_stale true
- {target: website, status: published, content_stale: true, url: "https://example.org/p", published_at: 2026-12-20, withdrawn_at: null, note: ""}
# 本地已导出：content_stale false（仅允许 target resume/statement/website/portfolio）
- {target: resume, status: exported, content_stale: false, url: null, published_at: null, withdrawn_at: null, note: ""}
# 平台已撤回
- {target: website, status: withdrawn, content_stale: false, url: "https://example.org/p", published_at: 2026-12-20, withdrawn_at: 2026-12-28, note: ""}
```

---

## 2. 用例清单（对应任务书 12 项测试要求）

| 用例 | 对应要求 / R | 夹具构造（相对基础记录） | 执行步骤 | 预期结果 | 测试类别 |
|---|---|---|---|---|---|
| FIX-01a | 1 / R-01 已发布记录修改后进入重新审核，发布历史保留 | 基础记录 `review_status: review`、`approved_at: null`、`last_reviewed: "2026-12-28"`、`publications: [{target: website, status: published, content_stale: true, url: ..., published_at: 2026-12-20, withdrawn_at: null}]`；`review_note: "内容修改待重审"` | 静态校验 PV-17/PV-08；检查 `publications[]` 条目未被删除、`status` 仍 `published` | 无 PV-17 ERROR（合法重新审核状态）；PV-08 通过；发布历史字段保留完整 | 静态夹具断言（规则核对） |
| FIX-01b | 1 / R-01 反向：未批准记录不能保留非 stale 的发布条目 | 基础记录 `review_status: review`、`approved_at: null`、`publications: [{target: website, status: published, content_stale: false, ...}]` | 静态校验 PV-17 | 命中 PV-17 ERROR（`review` 存在 active 条目但 `content_stale` 非 true） | 静态夹具断言 |
| FIX-02a | 2 / R-01 重新审核通过后外部发布状态表达（stale 保留） | `review_status: approved`、`approved_at` 非空、`last_reviewed` 非空、`publications: [{target: website, status: published, content_stale: true, ...}]` | 静态校验 PV-17；对照 WORKFLOWS §4 批准步骤/§6.4 | PV-17 报 WARNING（不报 ERROR；`approved` 允许保留 stale 历史）；文档规则要求输出提示 stale，不自动清除；用户确认外部更新后 stale→false | 静态夹具断言 + 规则核对（实际审批行为未执行） |
| FIX-02b | 2 / R-01 外部更新确认后 stale 清除 | 同 FIX-02a，但 `content_stale: false` | 静态校验 | 无 PV-17 WARNING/ERROR（状态合法） | 静态夹具断言 |
| FIX-03a | 3 / R-01 平台撤回历史保留 | `review_status: approved`、`approved_at` 非空、`publications: [{target: website, status: withdrawn, content_stale: false, url: ..., published_at: 2026-12-20, withdrawn_at: 2026-12-28}]` | 静态校验 PV-09/PV-17；检查条目仍存在且字段完整 | 无 ERROR/WARNING（合法平台撤回历史）；条目及 `withdrawn_at` 保留 | 静态夹具断言 |
| FIX-03b | 3 / R-01 档案撤回保留 active 历史并提示 | `review_status: withdrawn`、`approved_at: null`、`last_reviewed` 非空、`publications: [{target: website, status: published, content_stale: false, ...}]` | 静态校验 PV-17 | PV-17 报 WARNING（withdrawn 仍有 active 条目，提示外部内容待处理；无 ERROR）；条目未被删除/改写 | 静态夹具断言 |
| FIX-04a | 4 / R-02 类型按注册表 template 字段选择模板（合法路径） | 在沙盒 `PUBLIC_TYPES.yaml` 临时增加 `type_id: teaching_demo`（`status: active`、`required_fields: []`、`optional_fields: []`、`applicable_content: "示例"`、`template: 04_System/Templates/teaching_demo_TEMPLATE.md`、`introduced_version: "0.2"`）；在沙盒 `04_System/Templates/teaching_demo_TEMPLATE.md` 放最小模板；记录 `type: teaching_demo`（`review_status: draft`，`sources: [res-ok]`，`fields: {}`） | 静态校验 PV-05/PV-19/PV-06；核对 WORKFLOWS §3 模板解析顺序 | `type` 合法（PV-05 通过）；`template` 本地文件名与 type_id 匹配且存在（PV-19 通过）；字段无必填（PV-06 通过）；规则要求 Transform 取该路径而非硬编码 | 静态夹具断言 + 规则核对（实际 Transform 未执行） |
| FIX-04b | 4 / R-02 内置模板解析（profile） | 工作区 `PUBLIC_TYPES.yaml` 的 `profile.template = templates/PUBLIC_PROFILE_TEMPLATE.md`；文件存在于 Skill `templates/` | 静态检查注册表 template 与 Skill 文件存在性 | 解析成功；Transform 规则按 `template` 字段而非硬编码 `profile` 分支选择（文档核对） | 静态规范检查 |
| FIX-05a | 5 / R-02 模板缺失/无效必须报错、不静默回退 | 同 FIX-04a，但将 `teaching_demo.template` 改为 `templates/PUBLIC_NOT_EXIST_TEMPLATE.md`（显式但文件不存在） | 静态校验 PV-19 | 命中 PV-19 ERROR（显式 template 路径无效/不存在 → Transform 必须停止，不得回退默认模板） | 静态夹具断言 |
| FIX-05b | 5 / R-02 本地模板命名不符 | 同 FIX-04a，但 `template: 04_System/Templates/wrong_name_TEMPLATE.md`（且文件存在） | 静态校验 PV-19 | 命中 PV-19 ERROR（本地模板文件名须 `<type_id>_TEMPLATE.md`） | 静态夹具断言 |
| FIX-05c | 5 / R-02 template 字段缺失（默认回退与 WARNING） | 注册表 `teaching_demo` 条目删除 `template` 键 | 静态校验 PV-19 | 命中 PV-19 WARNING（Transform 规则回退默认 `templates/PUBLIC_RECORD_TEMPLATE.md` 并明示；显式配置优先）；不得静默使用不匹配模板 | 静态夹具断言 |
| FIX-05d | 5 / R-02 未注册/未启用类型 | 记录 `type: teaching_unregistered`（注册表无此类型） | 静态校验 PV-05/PV-19 | 命中 PV-05 ERROR；规则要求 Transform 停止并按 §9 分类不匹配处理，不得用默认模板绕过 | 静态夹具断言 |
| FIX-06 | 6 / R-04 新增 optional 字段不破坏已有记录 | 在沙盒 `PUBLIC_TYPES.yaml` 的 `experience.optional_fields` 增加 `{name: new_optional, type: string, description: "新增可选"}`；夹具记录 A `fields: {role, organization}`（不含新字段）、记录 B `fields: {role, organization, new_optional: "示例"}` | 静态校验 PV-06；对照 WORKFLOWS §6.5.1 / PUBLIC_DATA_MODEL §6.6 | A、B 均无 PV-06（缺 optional 不报错；新增 optional 合法）；已有记录无需修改；规则要求注册表变更经用户确认、不自动改记录 | 静态夹具断言 + 规则核对 |
| FIX-07 | 7 / R-04 新增 required 字段需要批准 | 在沙盒 `PUBLIC_TYPES.yaml` 的 `experience.required_fields` 增加 `{name: new_required, type: string}`；夹具记录 `fields: {role, organization}`（缺 `new_required`） | 静态校验 PV-06；对照 WORKFLOWS §6.5.1 / PUBLIC_DATA_MODEL §6.6 | 命中 PV-06 WARNING（缺新增必填）；规则要求：需用户明确批准 + 评估现有记录并列出缺失清单 + 迁移/补齐方案（经 Maintain 逐条确认）才可写入注册表，不得自动修改已有记录；Review 前置阻断批准 | 静态夹具断言 + 规则核对（用户批准行为未模拟/未执行） |
| FIX-08a | 8 / R-04 字段删除/替换需要迁移方案 | 将沙盒 `experience.required_fields` 中 `role` 改名为 `position`（删除 role 定义、加 position 必填）；夹具记录 `fields: {role: 示例角色, organization: 示例组织}` | 静态校验 PV-06；对照 §6.5.1 | 命中 PV-06 WARNING（`role` 未声明 + 缺 `position`）；规则要求删除/重命名需用户批准 + 迁移方案（old→new 映射/受影响记录），不得静默改名；未迁移前按 PV-06 报告 | 静态夹具断言 + 规则核对 |
| FIX-08b | 8 / R-04 字段类型/语义变更需要兼容评估与迁移 | 沙盒 `experience.optional_fields` 中 `location` 由 string 改为 list；夹具记录 `fields: {role, organization, location: "示例地点"}`（旧 string 值） | 静态校验 PV-06 | 命中 PV-06 WARNING（声明 list 但值为 string）；规则要求兼容性评估 + 迁移方案，不得自动转换已有值 | 静态夹具断言 + 规则核对 |
| FIX-09 | 9 / R-04 未声明字段处理 | 基础 `experience` 记录 `fields: {role: 示例角色, organization: 示例组织, undeclared_x: "示例"}`；以及 `other` 记录 `fields: {undeclared_y: "示例"}`（`other` optional_fields 仅 description/links） | 静态校验 PV-06 | 均命中 PV-06 WARNING（未声明字段不允许；`other` 额外字段须先加入 optional_fields）；Review 批准前置阻断 | 静态夹具断言 |
| FIX-10 | 10 / R-06 Reflection 不能直接进入 Public | 记录 `sources: [refl-001]`（虚构 Personal reflection 来源）、`type: experience`、其他合法 | 静态校验 PV-11；静态检查 PRIVACY/IG/WORKFLOWS/SKILL/README 中的 Reflection 边界表述 | 命中 PV-11 ERROR（来源 type reflection 越界）；文档明确 Reflection 不直接进入 Public、调整隐私/敏感等级不构成授权，仅可作线索并需先形成非 reflection 正式记录 | 静态夹具断言 + 静态规范检查 |
| FIX-11 | 11 / R-06 Reflection 事实线索须经 Personal 正式记录确认 | 文档规则核对（`shared/PRIVACY.md` §3、`shared/INFORMATION_GOVERNANCE.md` §7、`WORKFLOWS.md` §0/§2/§3、`MODULE.md`、`SKILL.md`、`README.md`、`templates/PUBLIC_SELECTION_TEMPLATE.md`）；正向夹具：记录 `sources: [res-ok]`（非 reflection 合格来源，模拟已确认事实） | 静态检查规则文本是否包含五要素：不直接进入 / 可作线索素材 / 先在 Personal 独立核实并形成正式记录 / 再经 Select→Transform→Review 用户批准 / 调整隐私不构成授权；校验正向夹具 PV-11 通过 | 五要素文本全部存在；`res-ok` 正向夹具无 PV-11 ERROR；真正的 Select/Transform 线索处理行为未模拟/未执行（明确标记 NOT TESTED） | 静态规范检查 + 静态夹具断言（行为未执行） |
| FIX-12 | 12 / R-03 类型提案状态转换 | 静态检查：`templates/PUBLIC_TYPE_PROPOSAL_TEMPLATE.md` 状态枚举含 pending/deferred/approved/rejected 与转换说明；`PUBLIC_TYPES_TEMPLATE.yaml`/工作区 `PUBLIC_TYPES.yaml` policy 注释；`WORKFLOWS.md` §9.2 转换表；`PUBLIC_SCHEMA.yaml` enums.proposal_status；夹具提案文件 `status: invented`（沙盒 `00_Inbox/TypeProposals/`） | 静态规范检查 + 补充校验（提案状态非法 → WARNING） | 所有文档状态与转换条件一致；非法提案状态触发补充检查 WARNING；实际状态转换交互（pending→deferred→pending→rejected/approved）未模拟/未执行（NOT TESTED） | 静态规范检查 + 静态夹具断言（行为未执行） |

---

## 3. 测试范围与未覆盖范围

- **覆盖（本轮实际执行）**：静态规范一致性检查（规则/模板/Schema/工作区同步）、静态夹具断言（FIX-01a/b、02a/b、03a/b、04a/b、05a~d、06、07、08a/b、09、10、11 正向/文本、12 文本/非法状态 fixture），包括 PV-06/PV-09/PV-17/PV-19/PV-11 的新规则与补充检查。
- **未覆盖（本轮未执行，需后续人工/沙盒行为测试）**：
  - 真实 Agent 执行 Transform 的模板解析动作（仅规则审查 + 静态夹具验证 registry/path/exists；并未实际生成新类型记录）；
  - 用户批准/拒绝/暂缓/恢复的对话交互（FIX-07 批准、FIX-12 状态转换、R-01 重新审批与外部更新确认、撤回明确确认）；
  - 真实 Select 拒绝 reflection/私密记录的对话行为与输出措辞（FIX-10/11 行为部分）；
  - 真实 Export 重新导出流程、`content_stale` 清除的实际文件更新、外部发布登记；
  - 真实 Personal Archive / 真实 Public 工作区写入（本次修复未执行任何内容导入或发布）。
- 任何静态 PASS 均不代表完整端到端行为验证；行为级结果统一在 `tests/PUBLIC_FIX_TEST_REPORT.md` 与 `PUBLIC_POST_FIX_REPORT.md` 中标记为 NOT TESTED。
