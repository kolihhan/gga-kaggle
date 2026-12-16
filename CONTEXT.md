# GGA · 单轮研究
一个单位：验证一个通用改动，或读回一个确切状态，不设针对某一游戏的例外。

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
