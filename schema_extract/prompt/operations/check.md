# 只读自检

需要定位结构、权限或规范化问题时，单独执行 `invocation.check_command` 给出的固定命令。目录、阶段、规则、来源和 `--read-only --skip-hardware` 已由 Runner 预设；不传额外参数，不追加 `echo`、分号、管道或重定向（Template 文档中的普通自检示例在此均由该 helper 承接）。

helper 只读，不修改 `workspace`，`checks` 记录实际退出码。P1–P5 worker 按临时目录的规范化预览与来源检查判定：通过返回 0，结构、权限、来源或需人工精简的文本问题返回非零。其中 `pending_corrections=true` 表示有待落地的机械格式修正（不代表 raw 已落地或已批准）；只要满足本阶段提交要求即可 `complete`，由 Runner 接收提案后受控落地、严格重读并交独立审阅。reviewer 与 P6 始终严格检查当前 raw。

各阶段边界：P1 不要求未来 Design；P2 不要求未来代表文件（worker 自检显示 `selection=awaiting_proposal`，最终选择随 proposal 提交后由 Runner 核对精确 `plan`）；P4 检查完整 root 及目录中的已定选择与未来计划。检查器不能代替语义审阅，也不要求 worker 与 reviewer 重复运行同一检查。
