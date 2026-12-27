<!--
使用说明：学业记录模板（type: academic_record，存放于 01_Records/Academic_Records/）。
- 用于学业成绩、学分绩、排名、课程明细等（替代以往放入 other 的学业成绩类记录）。
- 必填扩展字段：institution、academic_year；其余可选。
- 日期可使用 precision: academic_year（值格式 YYYY-YYYY，如 2024-2025），见 shared/DATA_MODEL.md §4。
- 多来源数值不一致时，先在草稿 conflicts 中保留全部版本，用户确认后再写入；不要覆盖历史。
-->
---
id: acad-<NNN>
type: academic_record
title: <学业记录标题，如 2024–2025 学年本科课程成绩与排名>
dates:
  start: 2024-2025
  end: null
  precision: academic_year
  note: ""
status: verified
visibility: <private | restricted | public_candidate>
sensitivity: S0
summary: <1~2 句事实性摘要>
tags: [学业成绩]
fields:
  institution: <学校/机构，如 示例大学>
  academic_year: "2024-2025"
  term: null                 # 可选：第一学期 / 第二学期
  gpa: null                  # 可选：数值 + 口径原文，如 "4.46（所有课程学年平均学分绩）"
  rank: null                 # 可选：如 "17/137"
  ranking_scope: null        # 可选：如 "化学专业" / "全体"
  credits_total: null        # 可选：如 "100"
  courses: []                # 可选：每项建议 {name, category, credits, score}
sources:
  - type: user_statement
    ref: <用户于 YYYY-MM-DD 的说明>
    captured_at: <YYYY-MM-DD>
evidence: []
relations: []                # 典型：part_of → 对应 education 记录
extensions: {}
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 概述

<学年/学期、学校、统计口径概述>

## 成绩与排名

<GPA、排名、排名范围、总学分等（注明统计口径）>

## 课程明细

<可选：课程成绩表；或注明“明细见 evidence”>

## 口径与来源说明

<不同来源口径差异（如成绩单 vs 公示表 vs 申请表）及采用依据>
