# 覆盖矩阵与续查

用工作目录的 [companies.md](companies.md)（招聘站）和 [scan-config.yaml](../scan-config.yaml)（城市／猎聘宽词）固定本轮范围。拷贝到 `runs/<run_id>/` 存为 `companies.md`、`scan-config.yaml`，只读快照；新轮重建矩阵，不继承旧轮结果。旧岗位复核单独记录，不能影响、替代发现覆盖。

`python3 scripts/check_coverage.py runs/<run_id>/companies.md runs/<run_id>/coverage.csv --config runs/<run_id>/scan-config.yaml --init` 生成矩阵。官网键为 `channel=official, company_id`（城市和词字段空），只含有中国区社招、只有全球站、只有候选入口三段，一段一个招聘站。猎聘键为 `channel=liepin, city, keyword`（单位字段空）。暂无招聘站、渠道和移出扫描的名称不进官网队列。官网段一条都不能漏。可用 `python3 scripts/scan_queue.py init runs/<run_id>/coverage.csv runs/<run_id>/task-queue.json --run-id <run_id>` 建立可恢复队列；`python3 scripts/scan_queue.py status runs/<run_id>/task-queue.json` 查看汇总，`claim runs/<run_id>/task-queue.json --owner <batch_id> --limit <n>` 领取任务，`update runs/<run_id>/task-queue.json --task-id <key> --status <状态> --checkpoint <位置>` 记录进度；仅主 Agent 验收后才可用 `--status DONE --owner <主 Agent> --accepted-by-main`。中断恢复前先确认原负责人已停止，再用 `recover runs/<run_id>/task-queue.json --owner <旧负责人> --to-owner <新负责人>` 将遗留 RUNNING 任务转成 RETRY；不重复领取仍在执行的项。队列只辅助调度，不代替主 Agent 验收；回写覆盖矩阵仍按下述字段和证据要求。官网未知先找；确实无官网且主 Agent 验收有证据，记「无官网」，另报数量，不写成扫过官网。存在官网但社招入口未找到，记「入口缺失」，不视为完成。官网无证据、越范围或页面只见模板，不能记无匹配。

`命中` 和 `无匹配` 均须查完本任务相关范围及分页。猎聘查至该组公开搜索末页；有已知截断、未处理详情或阻塞则是「部分」。`受限` 仅用于实际尝试已被拦截；未查为 `未查`。已访问的行填 `checked_at`（带时区）、`evidence_url`、`reason`；`reason` 关联批次原始证据及页数／条数，说明为何已查完或没查完。`batch_id` 标明责任批次；`checkpoint` 写页面、下一页、未核详情或入口待查位置。只有主 Agent 确认符合验收才填 `accepted_by_main=是`，不能由子 Agent 自行填。

每项当前负责人必须唯一；实际运行在队列记录 `owner`、`attempt_count`、`last_error`、`next_action` 和 `updated_at`；队列中的 `DONE` 仅表示主 Agent 完成验收；队列统计的 `all_tasks_marked_done` 只是状态汇总，不替代 `check_coverage.py` 的矩阵验收。存在 `BLOCKED` 或 `FAILED` 时不能称覆盖 100%。这是队列运行字段，不改变固定覆盖键。每批结束即合并证据并导出未验收队列，主 Agent 继续调度可执行项，直到没有可执行任务或达到本轮工具边界。受限／部分项须留原因、可续查位置或需人工决策的阻塞；它们不能当作完成。轮次停止时输出各通道分母、完成数、缺口数和失败原因。只有两路均 100% 验收才称完整扫描；工具不可用时明确部分交付。Python 校验只保证结构和字段完整，主 Agent 对网页内容、JD 和分页范围负最终验收责任。

校验矩阵时不传 `--init`，可加 `--pending runs/<run_id>/pending.json` 导出未验收项。恢复时使用同一轮快照和检查点，只派未验收且可继续的项；失败转派先记录交接。官网按 `scan=官网` 的招聘站、猎聘按城市×宽词分别计完成。没有招聘站的行不计入官网分母。旧岗链接复核缺口单报。`check_coverage.py` 检查覆盖矩阵结构和证据字段；`scan_queue.py` 管理任务状态；两者都不能替代主 Agent 对网页、JD 正文和覆盖范围的判断。
