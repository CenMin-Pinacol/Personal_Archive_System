<!--
使用说明：奖项记录模板（type: award，存放于 01_Records/Awards/）。
- level 枚举：international | national | provincial | university | other（拿不准时请用户确认，不得猜测）。
- rank_or_grade 按证书/用户表述原文填写。
- 证明材料副本存于 03_Evidence/Certificates/，并在 evidence 中引用。
- 可选字段：precision（day/month/year/academic_year/range）、sensitivity（S0/S1/S2，缺省 S0）、claims（basis/verification_status，见 shared/INFORMATION_GOVERNANCE.md）。
-->
---
id: award-<NNN>
type: award
title: <奖项名称>
dates:
  start: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  end: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  note: <如"2025 年秋季学期"等模糊说明>
  # precision: <day | month | year | academic_year | range>
status: verified
visibility: <private | restricted | public_candidate>
sensitivity: S0                # 可选：S0 | S1 | S2（缺省 S0）
summary: <1 句事实性摘要，如：获示例大学 2025 年度本科生科研优秀项目奖>
tags: []
claims: []                     # 可选：Claim 级依据与核验
fields:
  issuer: <颁发机构>
  level: <international | national | provincial | university | other>
  rank_or_grade: <等级/名次，如 一等奖；可选>
  category: <类别；可选>
  scope: <范围说明；可选>
sources:
  - type: user_statement
    ref: <用户于 YYYY-MM-DD 的说明>
    captured_at: <YYYY-MM-DD>
evidence:
  - type: certificate
    path: 03_Evidence/Certificates/<YYYYMMDD>-<slug>.<ext>
    description: <证书说明>
relations: []
extensions: {}
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 奖项说明

<奖项名称、颁发机构、等级、获奖时间>

## 授予依据

<用户确认的获奖依据（如基于某项目/研究成果），未确认则不写>

## 相关记录

<在 relations 中声明的关联记录，如：相关项目 contributes_to 本奖项>
