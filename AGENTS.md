# AGENTS.md

给智能体的仓库说明。

## 这个仓库是什么

「元御 · AI攻击防御纵深」：面向 AI 驱动攻击的五层纵深防御架构文档集，与[元御安全架构（yuanyu-stack）](https://github.com/tanbopiao/yuanyu-stack)结合——元御管对内统御，本仓管对外防御。

## 智能体操作指引

1. **读文档**：按 SKILL.md 的阅读顺序读；映射表以 docs/architecture.md 与 README.md 双处一致为准。
2. **跑自检**：`python3 kernel/evolve.py`——校验四件套＋证据包完整性、逐行对账映射表、追加进化记录到 `archive/evolution.jsonl`。退出码 0 为通过。
3. **改映射表**：任何对 README.md 或 docs/architecture.md 中映射表的改动，必须两处同步，改完跑自检确认一致。
4. **加内容**：新文档放 docs/，并在 llms.txt 索引中登记；不引入第三方依赖。

## 硬约束

- 本仓不含可部署服务、不发起网络请求、不读取凭据；保持纯标准库。
- 红队内容仅限受控演练自有资产的方法论，不收录攻击工具与可复用攻击载荷。
- 对外表述中性，结论给证据，跑不通的命令不写进文档。
