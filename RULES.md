## 2026-12-14｜当前所有者授权：免费私有 GPU 与正式提交

本节取代仓库、历史记录和旧调度里与 GPU、逐次审批和提交门槛冲突的条款。历史结果原样保留。

- 可自行用已确认的 Kaggle 免费 GPU 周额度发起 private run，不需逐次审批；免费额度或费用无法确认就不启动。仅使用仓库自有 GitHub Actions；Kaggle token 只在受信 workflow 内使用，不读取、打印或复制 secrets。禁止付费、Codex、外发竞赛数据或手动接触隐藏数据。
- 每场每个 MYT 日最多一次常规正式提交。精确同一版本的非提交 private run 必须端到端成功，输出格式合法、用时在比赛上限内，并满足许可证和官方比赛规则。提交前在活跃分支 `STATUS.md` 写明改了什么、预期什么、什么结果就放弃；没有改动的首个 baseline 如实写「无改动」。有本地同样本对照就附上，没有不挡提交，也不冒称提分。
- 达标后可直接正式提交并追到官方结果；先核当日配额和已有回执。启动或提交状态不明时不重发。公开发帖和选择最终计入排名的 submission 仍需所有者确认。

GGA 首个正式提交使用固定的 Ozertuu V21 原版通用 baseline（公开 notebook script version `378721190`；不加单游戏规则或专用路由）。同版用官方 harness 跑通四个官方样例 4/4 且符合上述格式、时限、许可与规则，即提交。不以本地同样本对照或先做提分改动为前提。后续实验才只改一处。

[Active research branch rules](https://github.com/kolihhan/gga-kaggle/blob/research/gga-kaggle-access-20261209/RULES.md) · [Current status](https://github.com/kolihhan/gga-kaggle/blob/research/gga-kaggle-access-20261209/STATUS.md)
