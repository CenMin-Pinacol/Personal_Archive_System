<!--
使用说明：Public 候选清单模板（Select 输出，存放于 Public_Archive/00_Inbox/Candidates/select-YYYYMMDD-NNN.md）。
- 候选清单不是公开内容，不占 pub ID，不可导出/发布。
- 候选仅来自 Personal 中满足：status: verified、visibility: public_candidate、sensitivity: S0（缺省 S0）、type 非 reflection、来源/内容 quote/export 允许、所用 Claim 非 pending/conflicted 的记录。
- Reflection 边界：`type: reflection` 不得直接进入 Public（调整隐私/敏感等级不构成授权）；仅可作为事实线索/写作素材，须先在 Personal 独立核实并形成非 reflection 正式记录后再走 Select → Transform → Review。
- 排除项只记录数量与原因类别，不得写入 private/restricted/S1/S2 记录的 ID、标题或内容。
- 候选状态（候选清单条目状态，与类型提案状态无关）：pending（待转换）| converted（已转为 draft）| excluded（用户/审核排除）。
-->
---
selection_id: select-<YYYYMMDD>-<NNN>
created_at: <YYYY-MM-DDTHH:MM:SS+08:00>
purpose: "<本次筛选目标，如 个人主页 / 简历 / 作品集；单次参数不写入 CONFIG/Schema>"
requested_by: user            # user | agent_recommendation
candidates:
  - personal_record: <Personal 记录 ID，如 res-001>
    suggested_type: <建议 type_id；不确定时 other>
    suggested_category: <建议 category；可为 null>
    reason: "<匹配理由>"
    source_status: "<verified | public_candidate | S0 等核对结果>"
    privacy_risks:
      - "<隐私风险提示，如 第三方姓名需确认 / 联系方式需移除；无则 []>"
    status: pending           # pending | converted | excluded（候选清单状态）
    notes: ""
excluded_summary:
  private_or_restricted: <数量>
  s1_s2_or_restricted_source: <数量>
  reflection_or_other: <数量>
  note: "仅统计数量与原因类别，不记录被排除记录的任何内容"
---

# Select 候选清单

## 目标与说明

<本次筛选目标与范围（单次任务参数：读者、排序、篇幅等仅用于本次，不写入长期配置）>

## 候选说明

<逐条补充匹配理由、建议类型/category、隐私风险与待确认问题>

## 未纳入说明

<只说明存在未纳入的非公开或受限内容及数量类别；不泄露内容>
