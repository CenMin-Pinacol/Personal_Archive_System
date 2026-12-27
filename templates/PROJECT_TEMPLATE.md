<!--
使用说明：项目记录模板（type: project，存放于 01_Records/Projects/）。
- 适用于科研项目、工程/开发项目、竞赛项目等。
- 正文即 content 字段；只填写已确认事实。
- 与其他记录（研究经历、论文、奖项）的关联写在 relations 中。
- 可选字段：precision（day/month/year/academic_year/range）、sensitivity（S0/S1/S2，缺省 S0）、claims（basis/verification_status，见 shared/INFORMATION_GOVERNANCE.md）。
-->
---
id: proj-<NNN>
type: project
title: <项目名称>
dates:
  start: <YYYY-MM-DD | YYYY-MM | YYYY | null>
  end: <YYYY-MM-DD | YYYY-MM | YYYY | present | null>
  note: ""
  # precision: <day | month | year | academic_year | range>
status: verified
visibility: <private | restricted | public_candidate>
sensitivity: S0                # 可选：S0 | S1 | S2（缺省 S0）
summary: <1~2 句事实性摘要>
tags: []
claims: []                     # 可选：Claim 级依据与核验
fields:
  role: <用户在项目中的角色>
  organization: <所属机构/团队，可选>
  collaborators: []          # 协作者（用户提供时）
  methods_or_tech: []        # 方法/技术栈
  contribution: <用户贡献，仅按用户表述>
  outcomes: []               # 产出
  links: []                  # 相关链接
sources:
  - type: user_statement
    ref: <用户于 YYYY-MM-DD 的说明>
    captured_at: <YYYY-MM-DD>
evidence: []
relations: []
extensions: {}
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
updated_at: <YYYY-MM-DDTHH:MM:SS+08:00>
---

## 项目背景

<项目目标与背景（已确认的事实）>

## 我的角色

<用户在项目中的角色（仅按用户表述）>

## 具体工作

<用户具体负责的内容>

## 成果与产出

<已确认的产出>

## 相关记录

<在 relations 中声明的关联记录；正文可简要说明关联，例如研究经历 part_of 本项目、论文 derived_from 本项目>
