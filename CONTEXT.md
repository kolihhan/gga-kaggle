# GGA · 单轮研究
一个单位：验证一个通用改动，或读回一个确切状态，不设针对某一游戏的例外。

## 2026-12-20 · 后续轮次优先执行

- 本仓只维护 STATUS 顶部的当前项。先核当前分支、全仓运行和上个精确回执。若已受理且自带结果读取，先读该 Actions job 的日志，禁止另开查询或重复 Save。Actions 成功不等于 Kaggle 成功。原单未明不得启动冲突运行。
- 19B、21、22 已有终态，禁止重放。后续从固定 Ready840 通用基线改一个变量，保留网关和预算，先验证构建可逆。模型退出、健康检测、预热、四场和网关分开判定。
- 终态同轮读安全汇总，按预注册标准判定并选下一项。没有 READY 时，优先补一个缺失输入、实现或回归测试，留下可复现的运行结果。免费额度由候选工作流内的只读预检核对，未知、占用、付费或不足则在写入前停止。不要把“还没执行预检”当作不能发起该预检的理由。
- 同一阻塞且证据无变化时不追加巡检段，不重复报告旧分数或旧错误，不计新实验。下轮查发生变化的前提或完成不冲突的代码工作。区分 BLOCKED、技术失败、已运行无收益、正式成绩。不得重放一次性工作流。原有专用 monitor/fixture 每日限额、免费和提交限制继续生效。

## Dot V2 · 2026-12-18 MYT · 当前执行顺序

保留既有排程、免费额度、许可、数据边界及提交审批。按用户 12/18 10:23 指令，先查活动分支 HEAD、全仓 Actions 和自有 Kaggle kernel。运行中只读；回执不明按原单核验，禁止重发。终态读结果并在同轮推进下一项。待评分单独记账，锁住当日提交位，不占空闲私有实验位。启动前记录免费余额、重置时间、日预算与在跑检查。禁止付费、外发数据和重复运行；最终计入排名的选择需本人确认。
在 STATUS 当前段记录 MYT、版本、原始回执、实际动作、结论、止损、下一项与阻塞原因。队列按可执行性区分 READY、BLOCKED、RUNNING、DONE。仅输入已核实、实现和单变量指标、止损、预计时间明确的实验计入三个 READY 目标。缺项立即补齐，不能让阻塞项拖住已就绪实验。空闲时同轮启动一个合规实验；没有就绪项标未达标并记录恢复动作。查分、下载、预检不计实验，fixture/monitor 每日最多一次。

### Ready840 与 GGA-19B 原单恢复

冻结 [已修复的构建配方](https://github.com/kolihhan/gga-kaggle/blob/3a34384508e903d66ac98fef687d94cf64f8dd38/.github/workflows/exp-gga19b-ready840-hold-continuity.yml) 的镜像、模型挂载、依赖哈希、网关与样例预算。后续只复用经校验的构建段，不重放写入段、旧 run 或旧版本。启动前做无写入的导入、构建、哈希、解析和回滚预检。环境漂移单独处理，不同时改策略。
先按 owner/slug、时间和回执查 kolihhan/gga-exp19b-ready840-hold-continuity-20261218，空列表翻页查自有目录并交叉核原生状态。Actions 失败不能覆盖已发出的写请求。查询不明保持 RECONCILE。仅对 19B 用 [回执检查](scripts/dot_receipt_19b.py)，从 stdin 读一个 JSON 对象。exact_match、version_verified、environment_verified、gateway_parquet、startup_ok、total_time_ok 只在各自有证据时为 true。native 为原生状态，rows 为四条 game/turns/refused/wall_seconds，replacements 为总触发数。只用安全汇总，不保存轨迹。单场 600 秒，整轮 60 分钟，缺证不得补真值。
WAIT 只等原单。INSPECT_FAILURE 查失败阶段。INCOMPLETE 或 CHECK_RUNTIME 补原始证据。STOP 或 NO_EFFECT 不晋级。REVIEW_19B 只表示可人工复核四场，不能证明提分或批准提交。其他实验沿用各自预注册条件。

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
