# GGA · 单轮研究

## Dot V3 Research Mode · 2026-12-20 MYT · 当前执行

- 每轮从活动分支最新 HEAD 读取本文件、RULES、STATUS、AGENTS 及 [研究准则](https://github.com/kolihhan/kolihhan/blob/main/KAGGLE_RESEARCH_LESSONS.md)。先核全仓 Actions 在途、原生 Kaggle 状态、免费额度及原单回执；只复用可信 Actions，额度缺失主动跑只读预检，不猜。记余额、重置时间、日预算和证据。免费或占用无法确认不做新写入，不妨碍独立研究。
- 取消只读 monitor 的 MYT 日限。每轮最多一次必要的原单核验流程，先用现有原始回执，遵守 API 限流与退避（含 429）；同轮不重试。403 先核服务端 ref、kernel ID、准确版本及自有目录；不再请求已证实错误的地址，权限拒绝不绕过。同一阻塞连续两轮须换解决方法，不重开旧单。历史一次性 workflow 保持冻结。
- 原单在跑、排队或未明时不启动冲突运行；同时推进不依赖它的研究、实现、数据核验和回归测试。完成后同轮读结果、判定并启动下一个符合授权、输入、配额和无重叠门槛的实验。维护至少三个 READY 候选；就绪=输入、实现、对照、单变量、指标、止损与预算可执行。缺口如实写，优先补齐，不因少于三个阻塞已有 READY。
- Hypothesis → Experiment → Evidence → Decision；提前确定对照、成功与止损；对照、消融、必要反事实用同条件证据。区分正式成绩、开发/代理结果、工程验证与附归属的复现；巡检、查分、写文档、读旧日志不计新实验。保留原有免费、隐私、赛规、提交和最终排名审批门槛，独立未变授权继续有效。
- 只在实质进展、新实验结果、重大新阻塞、需用户决定或每日汇总时通知项目 Slack。用现有 STATUS、Actions、官方回执统计计划/实跑/有效推进、启动/完成实验、有效结论、技术失败与修复、GPU 实耗/余额、最新确认分与变化及下一批候选；无证据为 UNKNOWN。既有 12/20 22:00 MYT 独立对账不改，V2/V3 分界按验证接管时间。

目标：Public .138 → ≥.250。首要核验 GGA-23 #153472843 V1，禁止重启。按排队、模型启动、预热、推理、游戏、网关定位。GGA-24 Scene Notes 先用真实迟到 Coach→Actor 输入的可配对反事实验证；23 未决不启动冲突原生运行。通用策略，任何游戏不设特例；推进视觉、动作延迟、规划更新、控制器和长期记忆。保留 Ready840 构建/回滚、四场逐场 ≤600 秒、整轮 ≤3600 秒和网关等原门槛；运行性不等于提分。

### Ready840 构建约束与 GGA-19B 历史回执规则

冻结 [已修复的构建配方](https://github.com/kolihhan/gga-kaggle/blob/3a34384508e903d66ac98fef687d94cf64f8dd38/.github/workflows/exp-gga19b-ready840-hold-continuity.yml) 的镜像、模型挂载、依赖哈希、网关与样例预算。后续只复用经校验的构建段，不重放写入段、旧 run 或旧版本。启动前做无写入的导入、构建、哈希、解析和回滚预检。环境漂移单独处理，不同时改策略。
历史 19B 已终态，不再查询。原条件：先按 owner/slug、时间和回执查 kolihhan/gga-exp19b-ready840-hold-continuity-20261218，空列表翻页查自有目录并交叉核原生状态。Actions 失败不能覆盖已发出的写请求。查询不明保持 RECONCILE。仅对 19B 用 [回执检查](scripts/dot_receipt_19b.py)，从 stdin 读一个 JSON 对象。exact_match、version_verified、environment_verified、gateway_parquet、startup_ok、total_time_ok 只在各自有证据时为 true。native 为原生状态，rows 为四条 game/turns/refused/wall_seconds，replacements 为总触发数。只用安全汇总，不保存轨迹。单场 600 秒，整轮 60 分钟，缺证不得补真值。
WAIT 不重启原单，非冲突研究继续。INSPECT_FAILURE 查失败阶段。INCOMPLETE 或 CHECK_RUNTIME 补原始证据。STOP 或 NO_EFFECT 不晋级。REVIEW_19B 只表示可人工复核四场，不能证明提分或批准提交。其他实验沿用各自预注册条件。

## Inputs
- 入口：[默认分支 README 的分支地图](https://github.com/kolihhan/gga-kaggle/blob/main/README.md) → 当前活动 ref/HEAD。
- 固定：[RULES.md](RULES.md) 与 [Kaggle Research Lessons V2](https://github.com/kolihhan/kolihhan/blob/main/KAGGLE_RESEARCH_LESSONS.md)。
- 动态：[STATUS.md](STATUS.md) 对应队列项、原版 V21 的同条件证据和官方 harness 四场回执。

## Process
1. 对账既有运行或原提交 ID，区分失去查分权限与提交失败；不重启竞争任务。
2. 无须等待的工作按一个通用假设推进：读失败轨迹，CPU 预检，随后仅按原授权使用仓库 Actions。
3. 比较时保持样例、时间预算和其他策略一致。四场分别记通过、运行时间和可取得的分数。

## Output / Check
只在 [STATUS.md](STATUS.md) 写当前状态和相应队列项。证据必须区分基础设施修复、行为变化、样例执行和正式出分；缺字段记未知，无同版四场或满足许可/格式/时限的证据不放行。
