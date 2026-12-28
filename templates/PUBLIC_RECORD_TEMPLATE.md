<!--
使用说明：Public 记录通用模板（存放于 Public_Archive/01_Records/<pub-id>.md）。
- 所有 Public 记录平铺在 01_Records/；分类由 type（PUBLIC_TYPES.yaml 中 status: active 的类型）与 category（开放标签）表达，不按目录分类。
- 正文即 content 字段；正文中不得填入未经证实的事实或夸大表述；不确定内容必须使用占位符 [待确认：具体问题]。
- sources 为 Personal 记录 ID 列表（可为 []）；sources 为空时 verification_note 必须说明事实核验依据。
- 只有用户明确批准后，review_status 才能为 approved 且 approved_at 非空（由 Review 工作流写入）。
- 非 approved 状态 approved_at 必须为 null；approved/withdrawn/archived 必须填写 last_reviewed。
- 占位符 [待确认：…] 在 approved 前必须全部消除（校验 PV-13）。
- 审核状态 review_status：candidate | draft | review | approved | withdrawn | archived
- 发布状态 publications[]：{target, status: exported|published|withdrawn, url, published_at, withdrawn_at, note}；与审核状态相互独立。
- 公开资产仅放在 02_Assets/ 下并经用户确认可公开；不得自动复制 Personal 证据。
- 模板：按 PUBLIC_TYPES.yaml 该类型条目的 template 字段选择（内置 templates/PUBLIC_*_TEMPLATE.md 或工作区 04_System/Templates/<type_id>_TEMPLATE.md）；默认模板为本文件；不得按类型名硬编码或静默回退到不匹配模板（见 WORKFLOWS §3）。
- 类型专属字段（fields）仅可使用 PUBLIC_TYPES.yaml 该类型已声明的 required_fields / optional_fields；未声明字段不允许（PV-06）。
- 修改已批准内容回到 review 时：保留 publications[] 历史，将 active（exported/published）条目 content_stale 置 true；重新批准不自动清除 stale（需重新导出/外部确认更新）。
-->
---
id: pub-<NNN>
type: <PUBLIC_TYPES.yaml 中 status: active 的 type_id，如 experience | achievement | publication | project | research | other>
category: <开放内容领域标签，如 research | academic | leadership | service | teaching | media | other；可为 null>
title: <公开标题，简短事实性，不夸大>
summary: <1~2 句公开摘要；可为 null>
dates:
  start: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  end: <YYYY-MM-DD | YYYY-MM | YYYY | present | null>
  note: ""
review_status: draft
fields:
  # 按 PUBLIC_TYPES.yaml 中该类型的 required_fields / optional_fields 填写，例如：
  # role: <角色，按事实>
  # organization: <机构，按事实>
  # contribution: <贡献，按事实，不夸大>
sources:
  # Personal 记录 ID 列表（Personal 命名空间），可多条或空：
  - res-<NNN>
verification_note: null     # sources 为空时必须说明核验依据，如 "用户于 YYYY-MM-DD 确认"
assets: []                  # 每项：{type: image|document|other, path: 02_Assets/..., description: ""}
tags: []
publications: []            # 每项：{target: ..., status: exported|published|withdrawn, content_stale: false, url: null, published_at: null, withdrawn_at: null, note: ""}
last_reviewed: null         # YYYY-MM-DD；未审核为 null
review_note: null
approved_at: null           # 仅 review_status: approved 时非空（ISO 8601）
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 概述

<仅基于来源事实的公开表达；可综合多条来源，但不得添加未经证实的事实>

## 具体内容

<展开的公开表达；不确定处使用占位符 [待确认：……]，不得编造>

## 相关说明（可选）

<仅在确有必要时补充；不得夸大贡献、成果或荣誉>
