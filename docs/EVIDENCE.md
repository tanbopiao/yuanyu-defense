# 证据包（声称即对账）

本仓库的每一条产品声称都给出证据类型与复现方式。跑不通的命令不会出现在这里。

## 声称即对账表

| 产品声称 | 证据类型 | 如何复现 | 预期结果 |
| --- | --- | --- | --- |
| 五层×元御落位映射表在 README 与 docs/architecture.md 逐行一致 | 自检脚本 | `python3 kernel/evolve.py` | 输出 `[OK] 五层×元御映射表逐行一致`，退出码 0 |
| 四件套＋证据包完整在位 | 自检脚本 | `python3 kernel/evolve.py` | 无 `[FAIL] 缺少文件` 行，退出码 0 |
| 进化记录只增不覆盖 | 自检脚本＋文件检查 | 连跑两次 `python3 kernel/evolve.py` 后 `wc -l archive/evolution-log.jsonl` | 行数随运行次数递增，历史记录不被改写 |
| 内核纯标准库、离线可跑 | 源码审查 | `grep -E "^import|^from" kernel/evolve.py` | 仅出现 json/re/sys/datetime/pathlib 标准库 |

## 一键复现

```bash
git clone https://github.com/tanbopiao/yuanyu-defense.git && cd yuanyu-defense
python3 kernel/evolve.py && python3 kernel/evolve.py
wc -l archive/evolution-log.jsonl
```

预期：两条 evolve 命令均退出码 0；jsonl 行数为 2（全新克隆时）。

## 回链

成果册入口见官网 [huodouai.com](https://www.huodouai.com) 作品区。

## 证据待补

- 三件优先事项的落地实测数据（台账覆盖率、演练闭环率、告警处置时长）：待三件事各自落地后回填，当前不编造数值。
