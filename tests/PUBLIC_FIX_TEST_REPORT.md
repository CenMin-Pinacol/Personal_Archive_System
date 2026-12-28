# Public Archive Post-Review 修复测试报告（Post-Fix Test Report）

- 测试日期：2026-12-28
- 对应任务：Public Archive 最小修复（Post-Review Fix），依据 `PUBLIC_POST_IMPLEMENTATION_REVIEW.md` R-01 ~ R-10
- 测试夹具规范：`tests/PUBLIC_FIX_TESTS.md`（可复验的夹具构造、步骤与预期）
- 测试环境：Windows（Git Bash）+ Python 3.13.5；校验脚本仅在进程内存中执行（使用系统临时目录创建沙盒并在结束后清理），**未写入项目文件、未使用真实 Personal 数据**
- 被测对象：`Personal_Archive_System/` Public 相关规则/模板/测试 + `Public_Archive/06_System/` 同步后的 Schema/类型注册表/Config

## 0. 测试类别定义（本报告严格区分）

| 类别 | 含义 | 本次是否执行 |
|---|---|---|
| 1. 静态规范检查 | 规则文档、模板、Schema、工作区文件之间的结构/措辞/字段一致性核对（脚本断言/人工） | **已执行** |
| 2. 静态夹具断言 | 在临时 Public 沙盒副本 + 虚构 Personal/Public 夹具上按更新后的 PV 规则执行校验，断言命中/不命中 | **已执行** |
| 3. 模拟行为检查 | 由执行 Agent 模拟用户确认/拒绝/暂缓/撤回等交互并检查输出行为 | **未执行（NOT TESTED）** |
| 4. 实际工作流执行 | 真正执行 Initialize / Select / Transform / Review / Export / Maintain / Withdraw 文件写入流程 | **未执行（NOT TESTED）** |

> 本次修复只完成类别 1 与类别 2；所有静态 PASS 均**不代表**完整端到端行为验证。

---

## 1. 实际执行结果汇总

| 检查 | 结果 | 说明 |
|---|---|---|
| 干净 `Public_Archive/`（schema 0.2 + 更新后规则）静态校验 | **PASS** | `CLEAN_TOTAL 0 ERROR 0 WARNING 0 INFO` |
| 修复相关静态夹具断言（FIX-01a/b、02a/b、03a/b、04a/b、05a~d、06、07、08a/b、09、10、11 正向、12 非法状态） | **PASS** | **25 / 25 项断言 PASS，0 FAIL**（见 §2 明细） |
| 文档/模板/Schema 一致性检查 | **PASS** | **43 / 43 项 PASS**（Reflection 五要素、content_stale、模板规则、字段演化、提案状态、PV 表 21/21、YAML 解析、工作区 Schema 与模板一致、配置注释一致等） |
| YAML 解析（Public 模板 + 工作区 06_System 全部 YAML） | **PASS** | `PUBLIC_CONFIG_TEMPLATE.yaml`、`PUBLIC_SCHEMA_TEMPLATE.yaml`、`PUBLIC_TYPES_TEMPLATE.yaml`、`Public_Archive/06_System/{CONFIG,PUBLIC_SCHEMA,PUBLIC_TYPES,SOURCE_MAP}.yaml` 全部可解析为 mapping |
| 范围限制 | 遵循 | 未修改 `Personal_Archive/` 任何文件；未 import Personal 内容；未执行 Git commit/push；未发布外部内容 |

---

## 2. 对应任务书 12 项测试要求逐项结果

| # | 测试要求 | 测试类型 | 结果 | 证据 / 说明 |
|---|---|---|---|---|
| 1 | 已发布记录修改后进入重新审核，发布历史仍然保留 | 静态夹具断言（FIX-01a/b） | **PASS（静态夹具）**；行为 **NOT TESTED** | FIX-01a：`review` + `published` + `content_stale: true` → 无 PV-17/PV-08 ERROR（历史条目保留且 `status: published` 未变）；FIX-01b：`review` + `published` + `content_stale: false` → PV-17 ERROR。实际 Maintain 修改流程未执行 |
| 2 | 已发布记录重新审核通过后，外部发布状态能够被正确表达 | 静态夹具断言（FIX-02a/b）+ 规则核对 | **PASS（静态夹具）**；行为 **NOT TESTED** | FIX-02a：`approved` + `published(content_stale: true)` → PV-17 WARNING（非 ERROR；stale 保留提示）；FIX-02b：`content_stale: false` → 无 PV-17；规则要求重新批准不自动清除 stale，需重新导出或用户更新外部后确认。实际重新批准/外部更新确认流程未执行 |
| 3 | 撤回发布后，历史发布事件仍然保留 | 静态夹具断言（FIX-03a/b）+ 规则核对 | **PASS（静态夹具）**；行为 **NOT TESTED** | FIX-03a：`approved` + `withdrawn` 条目（含 `withdrawn_at`）→ 无 ERROR/PV-17；FIX-03b：`withdrawn` 记录 + active `published` 条目 → PV-17 WARNING（非 ERROR），条目未被删除/改写；规则明确记录文件与 `publications[]` 历史保留，仅用户确认外部撤下后标 withdrawn。实际 Withdraw 交互未执行 |
| 4 | 不同 Public 类型能够根据注册表中的 template 字段选择正确模板 | 静态夹具断言（FIX-04a/b）+ 规则核对 | **PASS（静态夹具）**；实际 Transform **NOT TESTED** | FIX-04a：沙盒新增 `teaching_demo` active 类型，`template: 06_System/Templates/teaching_demo_TEMPLATE.md` 且文件存在 → 记录无 PV-05/06/19；FIX-04b：初始 `profile` → `templates/PUBLIC_PROFILE_TEMPLATE.md` 等全部解析通过；文档 WORKFLOWS §3 已按 `template` 字段解析（无 profile 硬编码）。实际新建类型记录未执行 |
| 5 | 模板缺失时能够明确报错，不会静默使用错误模板 | 静态夹具断言（FIX-05a~d） | **PASS（静态夹具）**；实际 Transform 停止行为 **NOT TESTED** | FIX-05a 显式不存在模板 → PV-19 ERROR；FIX-05b 本地模板文件名与 type_id 不符 → PV-19 ERROR；FIX-05c `template` 缺失 → PV-19 WARNING（回退默认模板）；FIX-05d 未注册类型记录 → PV-05 ERROR；规则要求显式非法/不存在时停止写入，不得静默回退 |
| 6 | 新增 optional 字段不破坏已有记录 | 静态夹具断言（FIX-06）+ 规则核对 | **PASS（静态夹具）**；行为 **NOT TESTED** | 沙盒 `experience.optional_fields` 新增 `new_optional`；不含新字段的旧记录与包含新字段的记录均无 PV-06；规则：注册表变更需确认、已有记录无需迁移/不被修改。实际 Maintain 变更流程未执行 |
| 7 | 新增 required 字段需要经过批准 | 静态夹具断言（FIX-07）+ 规则核对 | **PASS（静态夹具）**；用户批准交互 **NOT TESTED** | 沙盒新增 required 字段后，原记录缺该字段 → PV-06 WARNING；规则（PUBLIC_DATA_MODEL §6.6 / WORKFLOWS §6.5.1）要求先用户明确批准 + 评估现有记录/迁移补齐方案，不得自动修改已有记录；Review 批准前置阻断。批准交互未模拟/未执行 |
| 8 | 字段删除、重命名和类型变更需要迁移方案 | 静态夹具断言（FIX-08a/b）+ 规则核对 | **PASS（静态夹具）**；迁移行为 **NOT TESTED** | FIX-08a：`role → position` 重命名后，旧记录 `role` → PV-06 WARNING（未声明 `role` + 缺 `position`）；FIX-08b：`location` 由 string 改为 list，旧字符串值 → PV-06 WARNING（type mismatch）；规则要求删除/重命名/类型或语义变更需用户批准与迁移/兼容评估，不得自动转换/静默改名。实际迁移未执行 |
| 9 | 未声明字段的处理符合新规则 | 静态夹具断言（FIX-09） | **PASS（静态夹具）** | `experience` 记录含 `undeclared_x` → PV-06 WARNING；`other` 记录含 `undeclared_y` → PV-06 WARNING；规则明确未声明字段不允许，未声明字段不得进入 `fields`（Review 前置阻断） |
| 10 | Reflection 不能直接进入 Public | 静态夹具断言（FIX-10）+ 静态规范检查 | **PASS（静态）**；Select/Transform 行为 **NOT TESTED** | FIX-10：记录 `sources: [refl-001]`（虚构 reflection 来源）→ PV-11 ERROR；PRIVACY/IG/WORKFLOWS/MODULE/SKILL/README 静态检查均包含"Reflection 不直接进入 Public、调整隐私/敏感等级不构成公开授权、仅可作事实线索/写作素材、须先在 Personal 独立核实并形成非 reflection 正式记录、再经 Select→Transform→Review"；实际对话拒绝行为未模拟/未执行 |
| 11 | Reflection 中的事实线索必须经过 Personal 正式记录确认 | 静态规范检查（FIX-11 文本）+ 正向夹具 | **PASS（静态）**；线索处理行为 **NOT TESTED** | 文档五要素全部检查通过（43/43 文档检查含相关项）；正向夹具 `sources: [res-ok]`（非 reflection 合格来源）无 PV-11；文档要求线索先在 Personal 独立核实并形成适当正式记录后再走 Public 流程；未实际模拟从 reflection 到正式记录的 Personal 流程 |
| 12 | 类型提案的状态转换符合新规则 | 静态规范检查 + 静态夹具（FIX-12 非法状态） | **PASS（静态）**；交互转换 **NOT TESTED** | 模板/`PUBLIC_DATA_MODEL` §6.4/`WORKFLOWS` §9.2/`PUBLIC_SCHEMA` `proposal_status` 一致定义 `pending/deferred/approved/rejected` 与转换条件；夹具提案 `status: invented` → 补充检查 WARNING；实际 `pending → deferred → pending → rejected/approved` 交互未模拟/未执行 |

**FAIL 项：0。** 上述"PASS（静态）"仅表示规则文本/模板/静态夹具校验通过，**不是**端到端行为通过。

---

## 3. 测试范围与未覆盖范围

### 3.1 已覆盖（实际执行）

- 修复相关静态夹具断言：上述 25 项断言（FIX-01a/b、02a/b、03a/b、04a/b、05a~d、06、07、08a/b、09、10、11 正向、12 非法状态）+ PV-09 exported target/content_stale 组合校验。
- 静态规范一致性：43 项文档/模板/Schema 检查（Reflection 五要素、content_stale、template/字段演化/提案状态、PV 表 21 条、WORKFLOWS §1–§10、Schema 0.2 与模板同步、YAML 可解析、CONFIG 注释一致等）。
- 干净 `Public_Archive/` 静态校验：0 ERROR / 0 WARNING / 0 INFO。

### 3.2 未覆盖（NOT TESTED / 未执行）

- **模拟行为检查（类别 3）**：未进行任何用户确认/拒绝/暂缓/撤回/模板选择的对话或文本模拟。
- **实际工作流执行（类别 4）**：未实际执行 Initialize/Select/Transform/Review/Export/Maintain/Withdraw；未生成新类型记录、未执行重新导出或 `content_stale` 清除；未修改真实 `Public_Archive` 内容（仅同步其 06_System 系统文件）。
- **原 Stage 4 全量 PV 夹具**：原临时校验脚本已删除，本轮未恢复其全部 81 条夹具；本轮聚焦修复相关的新规则与回归断言（25/25 PASS）。
- 真实 Personal Archive 内容（仅按虚构沙盒；真实 Personal 零修改，以哈希基线核验）。
- 外部发布/平台操作（按规则禁止自动执行，本次也未执行）。

---

## 4. 与任务书测试要求的对应结论

- 静态夹具/规范：全部 PASS（25/25 断言、43/43 文档检查、干净工作区 0 发现）。
- 模拟行为与实际工作流：全部 **NOT TESTED**（按约束仅在下一阶段沙盒/受控端到端测试中执行）。
- 因此下一步可进入受控端到端工作流测试，但必须先满足用户侧前置（模块启用与至少一条合格 `public_candidate` 来源），并在测试中实际覆盖上述行为级用例。
