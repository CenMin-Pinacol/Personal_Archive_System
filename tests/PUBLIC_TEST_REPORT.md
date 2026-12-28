# Public Archive 测试报告（Public Test Report）

> 注：本报告为 Stage 4（初始实施）的历史记录，其中的规则/统计对应当时版本。Post-Review 修复（R-01 ~ R-10）的夹具规范与实测结果见 `tests/PUBLIC_FIX_TESTS.md` 与 `tests/PUBLIC_FIX_TEST_REPORT.md`；修复后规则以当前 Skill 文件为准。

- 测试日期：2026-12-28
- 被测对象：`Personal_Archive_System/` 的 Public Archive 模块 + 新初始化的 `Public_Archive/` 空工作区
- 测试环境：Windows（Git Bash）、Python 3.13.5（仅测试取证用临时脚本，**不属于 Skill 交付物**；临时脚本位于 `C:\Temp\public-validate-20261228\validate_public.py`，测试后不随仓库分发）
- 测试数据：全部为虚构占位（"示例大学""示例角色"等），未使用任何真实个人信息；沙盒夹具位于系统临时目录，测试后清理
- 测试性质：**静态/结构/夹具自动检查**（可实际执行）+ 对行为级用例（`tests/PUBLIC_ARCHIVE_TESTS.md` PUB-T01 ~ PUB-T16）的**人工/沙盒模拟规范**（本轮未模拟真实对话交互，如实标注）

---

## 1. 结论摘要

| 检查项 | 结果 |
|---|---|
| 干净 Public 工作区 Validate（PV-01 ~ PV-21 + 补充检查） | **PASS**：0 ERROR / 0 WARNING / 0 INFO（空工作区） |
| PV-01 ~ PV-21 夹具测试（A 表全部规则） | **PASS**：全部预期命中（见 §2） |
| 有效记录/导出基准无误报检查 | **PASS**：有效 approved 记录与有效导出文件无意外 ERROR |
| Schema / 类型注册表 / 模板 / 文档一致性检查 | **PASS**：0 问题 |
| Personal Archive 只读隔离（126 个文件哈希前后对比） | **PASS**：完全一致（零改动） |
| Public 工作区无 `.git`、无远程、无个人内容 | **PASS** |
| Skill / Personal Git 安全边界（无 commit / push / 远程变更 / 新仓库） | **PASS**（详见 §4） |
| 行为级场景测试（PUB-T01 ~ PUB-T16） | **人工/沙盒模拟规范**（见 `tests/PUBLIC_ARCHIVE_TESTS.md`）；静态可覆盖部分已在本报告验证 |

---

## 2. 静态校验检查结果（PV 夹具）

临时校验脚本按 `shared/VALIDATION_RULES.md` §2.3 实现 PV-01 ~ PV-21 与补充检查；在临时沙盒中复制 `Public_Archive/` 并构造虚构 Personal 来源夹具与 Public 记录/导出夹具，逐项断言命中。结果：

- 夹具总发现：81 条（ERROR 42 / WARNING 39）；全部预期命中 PASS；有效 approved 记录（`pub-001`/`pub-033`）与有效导出文件（仅引用 `pub-033`）无意外 ERROR。
- 按规则命中统计：

| 规则 | 命中数 | 验证要点（夹具） |
|---|---|---|
| PV-01 必需核心字段缺失 | 2 | 缺 `publications`/`created_at` → ERROR |
| PV-02 front matter 解析失败 | 1 | 不可解析 YAML → ERROR |
| PV-03 Public ID 重复 | 1 | 两条记录同 `pub-001` → ERROR |
| PV-04 ID/文件名/位置不合规 | 5 | `pub-5` 非法 ID、文件名不符、`00_Inbox` 出现 `pub-` ID → ERROR |
| PV-05 类型未注册/未启用 | 3 | 未注册 `teaching`、`approved` 类型 → ERROR；`deprecated` → WARNING |
| PV-06 类型必填字段缺失 | 15 | `experience` 缺 `role` → WARNING |
| PV-07 审核状态非法 | 1 | `review_status: published` → ERROR |
| PV-08 状态字段一致性 | 3 | approved 缺 `approved_at`；draft 带 `approved_at`；withdrawn 缺 `last_reviewed` → ERROR |
| PV-09 发布状态非法 | 3 | 非法 status/target → ERROR；published 缺 `published_at` → WARNING |
| PV-10 来源映射完整性 | 13 | 无映射、sources 不一致、非法 relationship → ERROR；孤儿映射 → WARNING |
| PV-11 来源越界/不可追溯 | 6 | `private`/`reflection`/`S1`/`restricted` → ERROR；不存在 → WARNING |
| PV-12 来源变化待复核 | 1 | `pending_review: true` → WARNING |
| PV-13 占位符残留 | 2 | approved 含 `[待确认：…]` → ERROR；draft 含占位符 → WARNING |
| PV-14 无来源且无核验说明 | 11 | `sources: []` 且 `verification_note` 空 → WARNING |
| PV-15 公开资产引用无效 | 1 | 资产文件不存在 → WARNING |
| PV-16 INDEX 不一致 | 2 | 计数/字段不一致 → WARNING（可重建） |
| PV-17 发布与审核状态冲突 | 2 | draft 含 published → ERROR；withdrawn 残留 published → WARNING |
| PV-18 正文为空 | 1 | 空正文 → ERROR |
| PV-19 类型注册表结构非法 | 3 | 缺 `display_name`、字段定义缺 `name`、`required_fields` 非列表 → ERROR |
| PV-20 导出文件来源不合规 | 4 | 引用 draft → ERROR；引用不存在 → ERROR；缺 `source_public_records` → WARNING；导出含占位符 → ERROR |
| PV-21 隐私/凭证模式扫描 | 1 | 虚构凭证模式 → WARNING（启发式） |

> 说明：PV-21 为启发式扫描，存在漏报误报，只提醒人工复核；行为约束以规则为准。夹具数值计数含夹具间交叉触发（如缺字段记录同时命中映射/来源检查），不影响规则命中判定。

---

## 3. 一致性与结构检查结果

| 检查 | 结果 |
|---|---|
| `Public_Archive/` 必需目录与系统文件齐全 | PASS（`00_Inbox/{Candidates,Drafts,TypeProposals}`、`01_Records`、`04_Assets/{Images,Documents}`、`05_Exports/{Resumes,Statements,Website,Portfolios}`、`06_System/{CONFIG.yaml,PUBLIC_SCHEMA.yaml,PUBLIC_TYPES.yaml,PUBLIC_INDEX.md,SOURCE_MAP.yaml,PUBLISH_LOG.md,CHANGELOG.md}`、`README.md`） |
| 工作区为空（`01_Records`/`00_Inbox`/`05_Exports` 无 .md 文件） | PASS（仅空目录，无任何导入/导出/记录） |
| 所有 YAML（工作区 + PUBLIC 模板）可解析且为映射 | PASS（0 问题） |
| 工作区 `PUBLIC_SCHEMA.yaml` / `PUBLIC_TYPES.yaml` 与 Skill 模板一致（仅时间戳替换） | PASS |
| `shared/PUBLIC_DATA_MODEL.md` 覆盖 `PUBLIC_SCHEMA.core_fields` 全部字段 | PASS（缺项 []） |
| `WORKFLOWS.md` 与 `VALIDATION_RULES.md` 均含 PV-01 ~ PV-21 共 21 条 | PASS（21 / 21） |
| 初始类型注册表 active 类型 = `profile, experience, achievement, publication, project, research, other` | PASS |
| 类型注册表 `template` 引用文件均存在于 Skill `templates/` | PASS |
| `review_status` 枚举不含 `published`（published 属 `publications[]`） | PASS |
| `SKILL.md` frontmatter 合法（name/description/when_to_use） | PASS |
| `WORKFLOWS.md` 含 §1 Initialize / §2 Select / §3 Transform / §4 Review / §5 Export / §6 Maintain / §7 Validate / §8 Withdraw / §9 类型提案 | PASS |
| `PUBLIC_PHASE_1_DESIGN_SPECIFICATION.md` 含 1–14 全部规范章节 | PASS |
| Skill 文档/模板/测试不含真实个人信息/私有路径（特征词扫描） | PASS（0 命中；全部使用通用占位符/虚构示例） |
| Public 工作区不含任何 Personal 内容特征 | PASS（0 命中） |

---

## 4. 隔离与 Git 安全边界核验

| 检查 | 结果 |
|---|---|
| Personal Archive 126 个文件 hash 清单（任务开始 vs 结束后） | **完全一致**（`PERSONAL_HASHES_IDENTICAL`） |
| Personal Git 工作区状态 | 干净；HEAD `a1af43c27f58598dc43897b0bd618b6b54b25608`（未变）；remote 未变 |
| Public_Archive 是否出现 `.git` | 否（`PUBLIC_NO_GIT_OK`） |
| Skill Git HEAD | `73de7b751098598c9e2f21bb2f05bb8ed9c99db1`（未变，无新 commit） |
| Skill Git remote / branch | `origin` 未变；分支 `main` 未变；无 push |
| Skill 工作区改动 | 仅预期修改与新增文件（见 `PUBLIC_PHASE_2_EXECUTION_REPORT.md`）；未提交（符合"不自动提交"约束） |
| Skill `.gitignore` 保护 | 已含 `/Personal_Archive/`、`/Public_Archive/` 与档案目录忽略规则（未修改、有效） |
| 自动创建 GitHub 仓库 / 推送 / 部署 / 上传外部服务 | 未执行（无任何外部动作） |
| 单次任务不得修改 `Personal_Archive/06_System/CONFIG.yaml`（`modules.public_archive_manager.enabled` 保持 `false`） | 确认未修改（哈希一致） |

---

## 5. 行为级用例执行状态（如实标注）

`tests/PUBLIC_ARCHIVE_TESTS.md` 定义 PUB-T01 ~ PUB-T16：

- **本轮已通过静态/结构/夹具间接验证的部分**：PUB-T01 初始化结构与空工作区、PUB-T02 Personal 零改动、PUB-T06 映射完整性（PV-10/PV-14）、PUB-T10/PUB-T14 导出仅 approved（PV-20）、PUB-T16 校验报告与不擅修、PUB-T15 文件/Git 状态与 Skill 通用性扫描。
- **需执行 Agent 在沙盒中人工/模拟验证的部分**（未在本轮模拟真实对话交互）：
  - PUB-T03 Select 过滤与拒绝话术（PV-11 静态已覆盖来源越界判定）；
  - PUB-T04 Transform 事实不失真与占位符（模板/规则已覆盖；未做对话模拟）；
  - PUB-T05 多来源/共享来源（PV-10 静态一致性已覆盖；未做真实记录转换模拟）；
  - PUB-T07/PUB-T08 类型提案交互与"未经批准不得新增类型"（PV-05 静态已覆盖未启用类型按 ERROR 处理）；
  - PUB-T09 Review 明确批准 vs 含糊回复（行为规则；Agent 侧约束，不可静态证明）；
  - PUB-T11/PUB-T12/PUB-T13 状态分离、来源变化不自动覆盖、撤回确认（PV-08/PV-12/PV-17 静态部分已覆盖；交互确认需人工/沙盒模拟）。
- **不把规则级/静态覆盖宣称为已完成行为级测试**；上述未执行行为项在后续实际使用中按 `tests/PUBLIC_ARCHIVE_TESTS.md` 逐步验证。

---

## 6. 测试局限

- 临时校验脚本为本次取证工具，**不属于 Skill 交付物**；Skill 保持纯 Markdown + YAML 规则、无运行时脚本依赖。
- 静态检查只覆盖可解析/可枚举的规则；隐私/夸大/`no_quote` 绕过/Agent 不自行批准等属行为约束，需 Agent 遵循规则与人工审核保障。
- 夹具中的"凭证"仅使用明显的虚构占位（`example-test-pass`），不包含任何真实敏感信息。
- 未对 `Personal_Archive` 执行任何写入、转换或校验外的操作。
