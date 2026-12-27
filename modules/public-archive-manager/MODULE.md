# Portfolio Generator（可选模块）

## 定位

将私人档案中**经过授权可公开**的信息转换为公开展示材料草稿（简历、个人陈述、个人主页内容等）。本模块是**可选的**：`06_System/CONFIG.yaml` 中 `modules.portfolio_generator.enabled` 为 `true` 时才可使用；Archive Manager 不依赖本模块。

## 启用条件

- `CONFIG.yaml`：`modules.portfolio_generator.enabled: true`。
- 未启用时收到导出请求 → 说明需要先启用模块（修改配置需用户确认，按 `modules/personal-archive-manager/WORKFLOWS.md` §3.8 处理），不要擅自修改 CONFIG。

## 工作流

```text
Private Archive（只读）
      ↓ Select       仅 visibility: public_candidate、status: verified、sensitivity: S0 且来源 quote/export 允许的记录
Public Candidates
      ↓ Transform    改写表达不改变事实，逐条映射来源
Export Draft（05_Exports/<category>/，标记 draft_unreviewed）
      ↓ Review       用户审核清单
User Approval        用户审核，未审核不得公开
      ↓  仅当 Generator 已启用、Review 通过且用户明确授权后（目标架构）
Public Portfolio Repository          经筛选、转换和人工审核的公开信息副本 —— 尚未构筑
      ↓
Academic Portfolio / Other Outputs   学术作品集 / 其他输出 —— 尚未构筑
```

详细步骤见 `WORKFLOWS.md`：Select（§2）、Transform（§3）、Export（§4）、Review（§5）、下游层衔接（§6）。

**当前阶段**：L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 尚未构筑——Review 结束于审核清单与授权状态记录，不创建公开仓库/目录、不写入、不发布。目标架构规则见 `core/ARCHITECTURE.md` §8 与 `shared/PRIVACY.md` §4。

## 不可违反的边界（摘要）

| 必须 | 禁止 |
|---|---|
| 只读取 `verified`、`visibility: public_candidate` 且通过治理过滤（`sensitivity: S0`；来源/内容 `quote`/`export` 允许，遵守 `no_quote`）的记录 | 读取或导出 `private` / `restricted` 记录、`S1`/`S2` 记录或认证凭证到任何导出文件 |
| 每条陈述可追溯到记录 ID 与字段（source-map）；标注 `verification_status`，`user_confirmed` 与 `verified` 不混写 | 改写事实：数字、日期、角色、贡献、机构名、作者位次、奖项等级；把 `pending`/`conflicted`/`agent_inference` 表述为已验证事实 |
| 对 `no_quote` 或来源限制禁止引用的内容，不直接引用、不做可识别的实质性复述 | 通过改写/概括绕过 `no_quote`、来源/内容限制或 Global Exclusion |
| 导出草稿标记 `draft_unreviewed`、`approval_status: pending_user_review` | 声称草稿已获发布授权或暗示 `public_candidate` = 授权 |
| 只写入 `05_Exports/<category>/` | 修改档案记录（01_Records / 02_Reflections / 00_Inbox / CONFIG / SCHEMA） |
| 隐私与治理过滤检查逐项通过后才导出 | 执行任何发布动作（建仓库、发网站、上传外部服务）；创建或写入尚未构筑的 L5 Public Portfolio Repository / L6 层 |
| 把单次任务要求当作本次导出参数 | 把单次任务要求写入 CONFIG / SCHEMA / 长期规则 |
| 需要更多候选时请用户决定是否更改隐私等级或敏感等级 | 擅自把记录 `visibility`/`sensitivity` 改为 `public_candidate`/`S0` |

## 写入路径白名单

仅允许写入：`05_Exports/Resumes/`、`05_Exports/Statements/`、`05_Exports/Portfolios/`。

L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 尚未构筑，不属于当前可写路径。

## 读取范围

- `06_System/CONFIG.yaml`（检查模块启用与默认隐私设置；读取 `source_restrictions`）
- `06_System/INDEX.md`（定位候选，仅导航）
- `01_Records/`、`02_Reflections/` 中 `status: verified` 且 `visibility: public_candidate` 的记录（事实依据）
- `shared/PRIVACY.md`、`shared/INFORMATION_GOVERNANCE.md`、`shared/DATA_MODEL.md`

只读，不修改任何档案数据。
