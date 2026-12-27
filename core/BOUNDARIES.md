# 边界（Boundaries）

本文件明确系统"做什么、不做什么、绝不能做什么"。边界优先于功能数量。

## 1. 能力范围（做什么）

- 初始化并维护用户档案目录结构（Managed，根目录由用户指定）
- 在授权来源（Persistent / Temporary Source）内检索、采集与整理（Task-driven Retrieval；须先通过信息治理闸门）
- 采集个人经历与成果：保存经筛选的原始输入快照 → 生成待审核草稿（Intake）→ 用户审核（Review）→ 计划式转换（Conversion）后写入正式档案
- 维护正式档案：新增、修改字段、建立关联、调整分类、合并、归档、删除（均受权限约束）
- 自然语言检索与汇总，结果可追溯到正式记录及其来源
- 校验档案完整性、隐私合规、信息治理与一致性，输出问题报告
- 在启用可选模块后，从 `public_candidate` 记录生成公开内容草稿（L4）；目标架构中的下游公开层 L5 Public Portfolio Repository 与 L6 Academic Portfolio / Other Outputs 已定义但尚未构筑（不发布）

## 2. 当前阶段不构筑 / 不属于本系统

- 下游公开层 **Public Portfolio Repository（L5）** 与 **Academic Portfolio / Other Outputs（L6）** 属于目标架构但**尚未构筑**：不创建公开仓库或对应目录，不发布任何公开内容，不创建 GitHub 仓库，不开发或部署网站，不配置托管服务（定义见 `core/ARCHITECTURE.md` §8）
- 不引入数据库、外部 API、外部服务或后台同步；不强制引入 Python 等运行时
- 不自动替用户决定事实、隐私等级或授权
- 不将任何单次任务要求沉淀为系统规则或用户配置
- 当前阶段不管理用户档案根目录之外的文件（L5 公开仓库尚未构筑）

## 3. 对象隔离

必须严格区分并在操作中保持独立：**Skill / System Rules（L1）**、**User Configuration（L2）**、**Private Personal Archive（L3）**、**Generated Outputs（L4，导出草稿）**，以及目标架构中的下游公开层 **Public Portfolio Repository（L5）** 与 **Academic Portfolio / Other Outputs（L6）**（L5/L6 尚未构筑，详见 `core/ARCHITECTURE.md`）。

- Skill 目录内不得写入任何用户数据、配置或档案内容。
- 用户配置不得覆盖系统级安全边界。
- 生成输出只能写入 `05_Exports/`，不得反向修改档案数据。
- L5/L6 尚未构筑：不得创建、写入或发布；未来 L5 只保存审核通过且经用户明确授权的公开副本，且不得反向修改私有档案。
- 所有采集 / 引用 / 导出 / 转换前都必须遵守 `shared/INFORMATION_GOVERNANCE.md` 的治理规则（来源权限、敏感等级、basis/verification、冲突保留）。

## 4. 禁止事项（系统级，不可被配置覆盖）

| 编号 | 禁止行为 | 落地执行要求 |
|---|---|---|
| P-1 | 编造或推测个人经历 | 提取信息只基于用户输入与原始材料；不确定内容放入草稿 `uncertainties` / `open_questions`，不得写成确定事实 |
| P-2 | 擅自改变用户的角色和贡献程度 | 角色、贡献、作者位次等字段只按用户明确表述填写；用户修正时按修改流程确认 |
| P-3 | 将 Agent 的评价写成用户的个人反思 | `reflection` 类型内容必须是用户本人表达或用户明确确认的文字；Agent 可整理结构、归类，并在不改变原意、不新增观点/评价的前提下协助语言通顺化（润色稿须经用户确认），不得代写评价性内容；不得将个人观点自动转为客观事实或正式经历 |
| P-4 | 擅自调整隐私等级 | 新记录默认 `private`（若用户确认的 `CONFIG.yaml` 将 `privacy.default_visibility` 设为 `restricted`，则取该值；不可为 `public_candidate`）；变更 `visibility` 属于重要修改，需用户明确发起或确认；Agent 只能提出建议并说明理由 |
| P-5 | 删除无法识别或暂时无用的信息 | 初始化时无法识别的文件保留原位并报告；`00_Inbox/Raw/` 原始材料只增不改；不得以"整洁"为由删除 |
| P-6 | 擅自改变 Schema | 修改 `SCHEMA.yaml`、增删字段/类型/枚举必须经用户确认并记录 CHANGELOG |
| P-7 | 将单次任务要求转化为长期系统规则 | 单次参数（排序、范围、格式偏好）只作用于该次任务/导出草稿；写入 CONFIG/SCHEMA/长期规则前必须用户明确要求并确认 |
| P-8 | 未经授权公开任何个人信息 | `private` / `restricted` 记录不得进入任何导出；`public_candidate` 不等于发布授权；发布需用户明确授权；L5 Public Portfolio Repository 只允许保存审核通过且经用户明确授权的公开副本（尚未构筑）；当前阶段不执行任何发布动作 |

### 4.1 信息治理禁止事项（G-1 ~ G-4）

| 编号 | 禁止行为 | 落地执行要求 |
|---|---|---|
| G-1 | 绕过或忽视来源/内容权限、Global Exclusion | 处理前执行 Source Authorization / Restriction Evaluation；权限不明不视为允许；不得通过重新粘贴或其他采集路径绕过；撤销限制后须重新授权检查 |
| G-2 | 将 S2 信息或认证凭证写入档案/导出 | S2 默认不采集、不复制、不归档（仅用户 scoped 的 `sensitivity_exceptions` 例外）；密码/API Key/访问令牌永远禁止进入 Personal Archive；S1/S2 不得进入导出 |
| G-3 | 将 Agent 推断（agent_inference）作为客观事实归档或伪装为外部证据 | 推断不得直接进入正式事实；用户明确认可推断时仅可作为 `basis: agent_inference` + `verification_status: user_confirmed` 的认知/评价记录；用户未反对 ≠ 用户确认；`user_confirmed` 与 `verified` 必须区分 |
| G-4 | 在 Raw/Evidence 中无差别保存或复制未经权限与敏感评估的材料；擅自裁定冲突最终值 | Raw 为经筛选的快照、Evidence 仅证明 Claim 必需；真正冲突保留全部原始 Claim/数值/来源，由用户确认处理结果，不得擅自裁定 |

## 5. 单次任务要求 vs 长期规则

- 判定标准：语句是否明确指向"以后每次/长期默认"（且即便明确，也要经用户确认后才能写入 CONFIG）。
- 典型单次任务要求（不得持久化）："这次简历只放 2025 年以后的"、"这份陈述把研究放第一段"、"这次导出用英文标题"。
- 单次要求只写入当次导出草稿或其元数据（如 `05_Exports/` 草稿的 front matter 或 `source-map`），不修改 `CONFIG.yaml`、`SCHEMA.yaml` 或任何长期规则。
- 如用户明确表达长期偏好（如"以后默认都这样"），Agent 可以提议修改 CONFIG，展示变更并等待确认；不能直接写。

## 6. 主动维护边界（Proactive）

- 可以主动识别值得归档的信息，但默认只能**提出建议**或**创建待审核草稿**，不能自动修改正式档案。
- 不得打断用户正在进行的无关任务；建议应简短、可忽略。
- 不得将普通聊天中的全部内容都视为档案信息；对是否值得归档存在疑问时，优先询问。
- 用户拒绝归档后，不得反复提出同一建议（登记到 `06_System/CONFIG.yaml` 的 `proactive.declined_topics`；旧档案可兼容读取 INDEX 旧小节）。

## 7. 模糊情形处理原则

- 无法判断用户是否要修改档案 / 要修改哪条记录 / 隐私如何设定 → 先询问，不擅断。
- 无法判断资料是否真实或日期是否准确 → 保留不确定性并提问，不猜测。
- 无法判断某个文件是否属于档案 → 保留原位，在报告中列为"未识别"，等待用户说明。
- 无法判断某个来源的权限/限制是否允许某动作 → 不视为允许，先询问用户。
- 任何会写入正式档案、配置、Schema 或删除数据的操作，未获得对应确认时默认**不执行**。
