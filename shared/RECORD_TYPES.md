# 记录类型（Record Types）

第一版支持 9 种记录类型加 `other` 兜底。所有类型共用 Core Schema（见 `shared/DATA_MODEL.md`），类型专属字段统一放在 `fields:` 块内；所有类型均可选携带 `claims` / `sensitivity`（信息治理字段，见 `shared/INFORMATION_GOVERNANCE.md`）。`*` 表示该类型必填扩展字段（确认后仍未知可留 `null` 并在 `content`/草稿中注明，校验仅报 WARNING V-14）。

存放目录与 ID 前缀以 `06_System/SCHEMA.yaml` 为准，默认如下表。扩展字段的新增或枚举值变更属于修改 Schema，需用户确认。

| type | ID 前缀 | 存放目录 | 典型用途 |
|---|---|---|---|
| `education` | `edu` | `01_Records/Education/` | 学历、学位、课程项目 |
| `research` | `res` | `01_Records/Research/` | 科研经历、实验室工作 |
| `project` | `proj` | `01_Records/Projects/` | 科研项目、工程/开发项目、竞赛项目等 |
| `activity` | `act` | `01_Records/Activities/` | 社团、志愿服务、学生工作、社会实践 |
| `award` | `award` | `01_Records/Awards/` | 奖学金、竞赛获奖、荣誉 |
| `publication` | `pub` | `01_Records/Publications/` | 论文、会议摘要、预印本等 |
| `skill` | `skill` | `01_Records/Other/` | 技能与能力 |
| `reflection` | `refl` | `02_Reflections/` | 用户本人的阶段性反思 |
| `academic_record` | `acad` | `01_Records/Academic_Records/` | 学业成绩、学分绩、排名、课程明细 |
| `other` | `oth` | `01_Records/Other/` | 上述类型外的记录 |

## 1. education

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `institution` | 是 | string | 学校/机构名称 |
| `degree` | 是 | string | 学位/学历（如 本科、硕士） |
| `field_of_study` | 否 | string | 专业/领域 |
| `location` | 否 | string | 地点 |
| `gpa` | 否 | string | 仅在用户明确提供时填写 |
| `honors` | 否 | list | 相关荣誉（简述） |
| `thesis` | 否 | string | 毕业论文/设计题目 |
| `relevant_courses` | 否 | list | 相关课程（可选） |

## 2. research

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `role` | 是 | string | 用户角色（如 本科生科研助理） |
| `organization` | 否 | string | 实验室/院系/机构 |
| `research_area` | 是 | string | 研究方向 |
| `methods` | 否 | list | 方法/技术 |
| `contribution` | 是 | string | 用户贡献（仅按用户表述） |
| `outcomes` | 否 | list | 成果（论文、数据、奖项等，简述） |
| `supervisor` | 否 | string | 导师（用户提供时） |

## 3. project

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `role` | 是 | string | 用户角色 |
| `organization` | 否 | string | 所属机构/团队 |
| `collaborators` | 否 | list | 协作者（用户提供时） |
| `methods_or_tech` | 否 | list | 方法/技术栈 |
| `contribution` | 是 | string | 用户贡献（仅按用户表述） |
| `outcomes` | 否 | list | 产出 |
| `links` | 否 | list | 相关链接 |

## 4. activity

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `role` | 是 | string | 角色 |
| `organization` | 是 | string | 组织/机构 |
| `location` | 否 | string | 地点 |
| `contribution` | 否 | string | 主要工作/贡献 |

## 5. award

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `issuer` | 是 | string | 颁发机构 |
| `level` | 是 | enum | `international` / `national` / `provincial` / `university` / `other` |
| `rank_or_grade` | 否 | string | 等级/名次（如 一等奖） |
| `category` | 否 | string | 类别 |
| `scope` | 否 | string | 范围说明（可选） |

模板：`templates/AWARD_TEMPLATE.md`

## 6. publication

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `authors` | 是 | list | 作者列表（按原顺序） |
| `author_position` | 是 | enum | `first` / `co_first` / `corresponding` / `co_author` / `other`（用户本人的作者位次，严格按事实） |
| `venue` | 是 | string | 期刊/会议/平台 |
| `publication_type` | 是 | enum | `journal` / `conference` / `preprint` / `book_chapter` / `other` |
| `publication_status` | 是 | enum | `published` / `accepted` / `in_press` / `under_review` / `in_preparation` |
| `doi` | 否 | string | DOI |
| `url` | 否 | string | 链接 |

说明：`publication_status` 是出版状态，与记录生命周期 `status`（`verified`/`archived`）无关，不得混用。

## 7. skill

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `category` | 是 | enum | `language` / `technical` / `research` / `interpersonal` / `other` |
| `proficiency` | 是 | enum | `beginner` / `intermediate` / `advanced` / `expert`（仅在用户明确自评时填写，不得代评） |
| `context_of_use` | 否 | string | 使用场景/佐证背景 |

存放：`01_Records/Other/`（第一版 `skill` 类型无独立目录，见 `core/ARCHITECTURE.md`）。`dates` 可写 `{start: null, end: null, note: "首次掌握时间不详"}` 之类说明。

## 8. reflection（存放在 `02_Reflections/`）

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `theme` | 否 | string | 反思主题 |
| `related_context` | 否 | string | 相关背景（一句话；正式关联请用 `relations`） |

**特殊规则（必须在采集/维护时遵守；日常流程见 `modules/personal-archive-manager/WORKFLOWS.md` §7.4）**：
- **触发**：仅在用户明确要求记录，或明确同意 Agent 的记录建议后进入 Intake 创建 Draft；普通闲聊、临时情绪、事务性信息不自动归档。
- **原意优先**：`content` 必须是用户本人表达、或用户逐字确认过的文字；Raw 保留用户原文。Agent 可整理格式、拆分小节、归类，并在不改变原意、不新增观点/评价的前提下协助语言通顺化；润色稿须经用户 Review 确认，**不得代写评价、心得、感受或声称"用户认为……"**。
- 不得将 Agent 的总结/评价放进反思正文（违规属于禁止事项 P-3）。
- 用户明确认可 Agent 推断时，可作为 `basis: agent_inference` + `verification_status: user_confirmed` 的认知/评价记录保存，但**不得伪装成外部证据支持的客观事实**（见 `shared/INFORMATION_GOVERNANCE.md` §1）。
- **时间与变化**：`dates` 记录观点形成/表达时间（不确定时用 `precision`/`note` 或列入 `uncertainties`）；观点变化不得覆盖旧反思原文与时间——新建新日期的 reflection 并建议以 `related_to`/`supersedes` 关联原反思，或在用户明确同意下于原反思追加带日期的更新段（重要修改 + revision，保留原文）。
- **不转为事实**：Reflection 是用户观点/认知记录，不得自动转化为客观事实或正式经历，不得据此自动创建或修改 research/project/award 等事实记录；若包含可核验事实，仅作为线索按 Create/Update 流程另行确认处理。
- 与具体经历的关系通过 `relations` 表达（如 reflection `related_to` research）。

模板：`templates/REFLECTION_TEMPLATE.md`

## 9. academic_record（存放在 `01_Records/Academic_Records/`）

用于学业成绩、学分绩、排名、课程明细等（替代以往放入 `other` 的学业成绩类记录）。模板：`templates/ACADEMIC_RECORD_TEMPLATE.md`。

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `institution` | 是 | string | 学校/机构名称 |
| `academic_year` | 是 | string | 学年，格式 `YYYY-YYYY`（如 `2024-2025`） |
| `term` | 否 | string | 学期（如 第一学期） |
| `gpa` | 否 | string | 数值 + 口径原文（如 `4.46（所有课程学年平均学分绩）`） |
| `rank` | 否 | string | 排名（如 `17/137`） |
| `ranking_scope` | 否 | string | 排名范围（如 `化学专业` / `全体`） |
| `credits_total` | 否 | string | 总学分（如 `100`） |
| `courses` | 否 | list | 课程明细；每项建议 `{name, category, credits, score}`，也可由正文表格承载 |

- 日期可使用 `dates.precision: academic_year`（`YYYY-YYYY`），见 `shared/DATA_MODEL.md` §4。
- 多来源数值/口径不一致时先在草稿 `conflicts` 中保留全部版本，用户确认后再写入（`shared/INFORMATION_GOVERNANCE.md` §4）。
- 典型关系：`part_of` → 对应 `education` 记录。

## 10. other

| 字段 | 必填 | 类型 | 说明 |
|---|---|---|---|
| `category` | 否 | string | 自定义分类标签 |
| `description` | 否 | string | 补充说明 |

## 11. 类型判定指引（Intake 时参考）

- 一段输入包含多个独立事实（如"参加某项目 + 获奖 + 发表论文"）→ 拆分为多条草稿记录，并用 `relations` 建议关联（如研究记录 `part_of` 项目，论文 `derived_from` 项目，项目 `contributes_to` 奖项）。
- 无法明确归类 → 用 `other` 并说明，不硬套类型。
- 用户只给出一条经历的补充信息 → 优先按 `action: update` 更新已有记录，而非新建。
