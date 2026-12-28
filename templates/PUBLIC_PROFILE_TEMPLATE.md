<!--
使用说明：Public Profile 模板（type: profile，存放于 Public_Archive/01_Records/<pub-id>.md）。
- profile 用于个人介绍、教育背景、研究兴趣、个人概览等面向自我介绍的公开内容（可由多条 Personal 记录组合）。
- 正文即 content；公开内容必须基于已确认事实，不得编造或夸大；不确定处使用占位符 [待确认：……]。
- sources 为 Personal 记录 ID 列表（可为 []）；sources 为空时 verification_note 必须说明核验依据。
- 模板选择：按 PUBLIC_TYPES.yaml 中 profile 条目的 template 字段（本文件 templates/PUBLIC_PROFILE_TEMPLATE.md）；不得硬编码或静默回退。
- 只有用户明确批准后，review_status 才能为 approved 且 approved_at 非空；修改已批准内容回到 review 时保留 publications[] 历史并将 active 条目 content_stale: true。
- 占位符 [待确认：…] 在 approved 前必须全部消除；个人隐私信息（证件号、住址、私人联系方式等）不得写入。
- 类别标签（category）示例：profile / academic / research；不固定枚举。
-->
---
id: pub-<NNN>
type: profile
category: <如 profile | academic | research；可为 null>
title: <公开标题，如 个人简介 | 教育背景与研究方向>
summary: <1~2 句公开摘要；可为 null>
dates:
  start: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  end: <YYYY-MM-DD | YYYY-MM | YYYY | present | null>
  note: ""
review_status: draft
fields:
  headline: <一句话定位/头衔；不得使用未证实或夸大头衔；可为 null>
  affiliation: <所属机构/院系/单位；可为 null>
  location: <城市/地区；仅用户同意公开时填写；可为 null>
  research_interests: []     # 研究兴趣列表
  education: []              # 教育背景摘要列表（每项建议 {institution, degree, field, period}，按事实）
  skills: []                 # 技能摘要列表（仅按用户自评/事实）
  links: []                  # 公开链接列表（每项建议 {label, url}）
sources:
  - res-<NNN>
verification_note: null
assets: []
tags: []
publications: []            # 每项：{target, status: exported|published|withdrawn, content_stale: false, url, published_at, withdrawn_at, note}
last_reviewed: null
review_note: null
approved_at: null
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 个人简介

<面向公开的自我介绍，仅基于已确认事实>

## 教育背景

<仅填写已确认的教育信息；未知处使用 [待确认：……]，不得推测>

## 研究兴趣与方向

<仅填写用户确认的兴趣/方向；不夸大>

## 技能与其他（可选）

<仅填写按事实可陈述的内容>
