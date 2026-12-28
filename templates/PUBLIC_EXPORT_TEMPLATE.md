<!--
使用说明：Public 导出文件通用模板（存放于 Public_Archive/05_Exports/<场景目录>/<YYYYMMDD>-<slug>.md）。
- 仅可使用 review_status: approved 的 Public 记录；draft / review / withdrawn / archived 一律排除（校验 PV-20）。
- 场景目录映射（第一版输出规范摘要）：
  * resume    → 05_Exports/Resumes/    结构化履历：按模块（个人简介/教育/科研/项目/荣誉/技能等）组织；每条陈述可追溯；不写未批准内容。
  * statement → 05_Exports/Statements/ 叙述性个人陈述内容素材：按主题段落组织；仅使用 approved 记录中的事实与用户确认的公开表述；不做无依据的自我评价。
  * website   → 05_Exports/Website/    个人主页/站点内容文件（Markdown/数据稿）：分节内容与卡片条目；第一版不生成 HTML/CSS/JS、不构建或部署站点。
  * portfolio → 05_Exports/Portfolios/ 作品集条目列表：每项含标题、摘要、时间、公开资产引用（如有）、对应 pub-ID；仅引用已授权公开资产。
- 导出文件每条陈述必须可追溯到 source_public_records 中的 pub-ID；不得添加新事实、夸大或编造；不得残留 [待确认：…] 占位符；不得包含私有/敏感信息。
- 导出不改变记录审核状态；对外发布由用户本人执行（Skill 不自动推送 GitHub / 建仓 / 部署网站 / 上传外部服务）。
- 重新审核后重新导出：仅 `content_stale` 处理按 WORKFLOWS §5——同 target 的 `exported` 条目更新 `content_stale: false`；`published` 条目保留原状态/stale（本地导出不更新外部平台，需用户更新外部后按 §6.4 确认清除）；`withdrawn` 条目保留并追加新 `exported` 条目。
- 单次导出参数（读者、排序、篇幅、语言、时间范围等）只写入本文件的 export_params，不写入 CONFIG/Schema。
-->
---
export_id: exp-<YYYYMMDD>-<NNN>
export_target: <resume | statement | website | portfolio>
status: exported
exported_at: <YYYY-MM-DDTHH:MM:SS+08:00>
source_public_records:
  - pub-<NNN>        # 仅 review_status: approved 的 Public 记录；可多条
export_params:
  language: <zh-CN 等；仅本次导出>
  # supersedes_export: exp-<YYYYMMDD>-<NNN>  # 重新导出时填被替代的旧 export_id（默认独立新文件、不覆盖旧导出，见 WORKFLOWS §5）
  # order / sections / length / audience / time_range 等按需填写
---

> 本导出仅来自已批准的 Public 记录；对外发布由用户本人决定并执行。

# <导出标题>

## <章节/模块一>

<由 source_public_records 中的已批准公开内容重组/排版；每条陈述可追溯至对应 pub-ID>

## <章节/模块二>

<同上；不得添加新事实、不得夸大、不得残留占位符>
