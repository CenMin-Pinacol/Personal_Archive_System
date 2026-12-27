<!--
使用说明：反思记录模板（type: reflection，存放于 02_Reflections/）。
重要规则（core/BOUNDARIES.md P-3）：
- 正文必须是用户本人表达，或用户逐字确认过的文字。
- Agent 只可整理格式、拆分小节、归类；不得代写评价、心得、感受，不得写"用户认为……"之类的转述。
- 用户未提供的感受/思考内容必须留空并在草稿 uncertainties 中提问，不得补写。
- 与具体经历的关联写在 relations 中（如 related_to research）。
- 可选字段：sensitivity（S0/S1/S2，缺省 S0）、claims（basis/verification_status；用户明确认可 Agent 推断时仅可作为 basis: agent_inference + verification_status: user_confirmed 的认知/评价内容，见 shared/INFORMATION_GOVERNANCE.md）。
-->
---
id: refl-<NNN>
type: reflection
title: <反思主题>
dates:
  start: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  end: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  note: ""
  # precision: <day | month | year | academic_year | range>
status: verified
visibility: <private | restricted | public_candidate>
sensitivity: S0                # 可选：S0 | S1 | S2（缺省 S0）
summary: <基于用户原文的一句话概括，不添加评价>
tags: []
claims: []                     # 可选：Claim 级依据与核验
fields:
  theme: <反思主题；可选>
  related_context: <相关背景，一句话；可选>
sources:
  - type: user_statement
    ref: <用户于 YYYY-MM-DD 的表达>
    captured_at: <YYYY-MM-DD>
evidence: []
relations: []
extensions: {}
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 发生了什么

<用户确认的事实经过>

## 我的感受与思考

<仅填写用户本人的原话或确认过的文字；没有则不写>

## 收获与下一步

<仅填写用户本人的表达；没有则不写>
