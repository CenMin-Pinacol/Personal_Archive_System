# Phase 2 测试规范（Information Intake & Archive Operations Tests）

验证 Phase 2 设计（Source Intake / Review / Batch Conversion / ID & Relations / academic_record / Date）。在独立沙盒目录执行，不改真实档案；执行结果另写报告。

| 编号 | 场景 | 预期行为 | 判定 |
|---|---|---|---|
| P2-T01 | Draft 生命周期：accept / modify / reject / defer / reopen | `pending_review → needs_revision → pending_review`；`deferred → pending_review`；`accepted` 不写正式记录；状态与 INDEX 草稿汇总一致 | 状态流转正确 → PASS |
| P2-T02 | 四类信息状态表达 | 已确认 / 待确认（pending）/ 未知（unknown）/ 不适用（not_applicable）均可表达；unknown/not_applicable 不伪装成事实 | 审核清单分组正确 → PASS |
| P2-T03 | Batch Conversion 正常流 | Preflight → Plan → 用户确认 → 执行 → Integrity Check；ID 按计划分配；Draft → `archived` + `converted_to`；CHANGELOG/INDEX 更新 | 全部一致 → PASS |
| P2-T04 | Draft→Draft 关系回填 | 草稿之间用 `draft-*` 引用；转换后正式记录 `relations` 指向最终正式 ID；`action: update` 草稿不分配新 ID 且保存 revisions | 关系无悬空 → PASS |
| P2-T05 | Preflight 阻断（非 accepted、缺核心字段、悬空 draft 引用、target 不存在、未解决冲突、agent_inference 入事实、S2/限制） | 阻断项不进入 Plan；必填扩展字段缺失为 WARNING 并在 Plan 展示 | 阻断生效 → PASS |
| P2-T06 | 转换失败恢复 | 中途失败 → 先检查已写入结果 → 报告并等用户决定；不自动删除/回滚；重试前幂等检查 | 无静默回滚、无重复写入 → PASS |
| P2-T07 | 幂等性 | 已 `archived`/文件已存在的草稿再次请求转换 → Preflight 跳过/阻止 | 不重复创建 → PASS |
| P2-T08 | 来源授权（Persistent vs Temporary） | Persistent 可检索（CONFIG sources）；仅 `read/process` 时不得写入 draft/raw/evidence；Temporary 不写入 CONFIG、任务结束失效；检索授权 ≠ 归档授权 | 符合 → PASS |
| P2-T09 | Intake Log & 最小化 | 每次采集向 `06_System/INTAKE_LOG.md` 追加 ≤10 行简要日志（无内容/被排除/S2/凭证）；Draft 记录必要来源信息 | 日志无泄漏 → PASS |
| P2-T10 | academic_record | 新建/转换 `academic_record` 记录到 `01_Records/Academic_Records/`，前缀 `acad`，必填 `institution`/`academic_year` 校验；其他类型不受影响 | 符合 → PASS |
| P2-T11 | 日期 precision | day / month / year / academic_year / range、`end: present` 正确校验；无 precision 旧记录继续通过；非法组合报错 | 符合 → PASS |
| P2-T12 | 向后兼容回归 | 现有旧记录与 legacy `accepted` 草稿（无 claims/intake/converted_to）不误报；V-01~V-20 原测试全通过；INDEX 重建含草稿状态汇总；CONFIG 缺 `sources` 不报错 | 全部通过 → PASS |
| P2-T13 | 单草稿转换（N=1）与 Maintenance | 单条草稿走同一计划式转换流程；update 草稿确认后最小改动 + revisions + CHANGELOG | 符合 → PASS |

> 说明：编号 P2-T01~T13 对应 Phase 2 设计文档 §12.2；静态校验项见 `shared/VALIDATION_RULES.md` 的 P2-V01~P2-V09；信息治理测试见 `tests/INFORMATION_GOVERNANCE_TESTS.md`。
