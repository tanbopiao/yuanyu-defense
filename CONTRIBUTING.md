# 贡献指南

欢迎 Issue 与 Pull Request。

## 约定
- 提交信息用英文祈使句，如 `docs: add threat intel feed checklist`。
- 改动映射表（README 或 docs/architecture.md 的五层×元御落位表）后，必须保证 `python3 kernel/evolve.py` 通过——该脚本会逐行对账两处映射表。
- 不引入第三方依赖；脚本保持纯标准库、离线可跑。
- 不在仓库中提交任何凭据、令牌或内部环境信息。
