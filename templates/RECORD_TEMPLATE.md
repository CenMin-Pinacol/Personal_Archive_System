<!--
使用说明：通用记录模板（适用于 education / research / activity / publication / skill / other）。
- 复制本模板结构生成正式记录；占位符 <...> 全部替换为已确认的事实，不得留占位符。
- 正文即 content 字段；正文中不得填入未经用户确认的推测内容。
- sources 至少 1 条；evidence 无则 []；relations 无则 []。
- 日期格式：YYYY | YYYY-MM | YYYY-MM-DD；end 可为 present；未知写 null 并填 note；
  可选 precision: day | month | year | academic_year | range（见 shared/DATA_MODEL.md §4）。
- 可选字段 sensitivity（S0/S1/S2，缺省 S0）与 claims（Claim 级 basis/verification_status，见 shared/INFORMATION_GOVERNANCE.md）。
- academic_record 类型使用 templates/ACADEMIC_RECORD_TEMPLATE.md。
-->
---
id: <prefix>-<NNN>
type: <education | research | activity | publication | skill | other>
title: <简短事实性标题>
dates:
  start: <YYYY-MM-DD | YYYY-MM | YYYY | YYYY-YYYY | null>
  end: <YYYY-MM-DD | YYYY-MM | YYYY | YYYY-YYYY | present | null>
  note: ""
  # precision: <day | month | year | academic_year | range>   # 可选；无则按旧格式规则
status: verified
visibility: <private | restricted | public_candidate>
sensitivity: S0                # 可选：S0 | S1 | S2（缺省 S0）
summary: <1~2 句事实性摘要，不做推断、不夸张>
tags: []
claims: []                     # 可选：Claim 级依据与核验；结构见 shared/INFORMATION_GOVERNANCE.md
fields:
  # 按 shared/RECORD_TYPES.md 中该类型的扩展字段填写，例如：
  # role: <角色>
  # organization: <机构>
  # contribution: <贡献，仅按用户表述>
sources:
  - type: user_statement
    ref: <用户于 YYYY-MM-DD 的说明>
    captured_at: <YYYY-MM-DD>
  - type: file
    ref: 00_Inbox/Raw/<YYYYMMDD>-<slug>.md
    captured_at: <YYYY-MM-DD>
evidence: []
relations: []
extensions: {}
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 概述

<已确认的事实概述>

## 我的角色与贡献

<仅填写用户确认的角色与贡献；不要提高或弱化贡献程度>

## 具体内容

<展开的已确认事实>

## 成果与产出

<已确认的成果；没有则写"暂无已确认成果"或省略本小节>
