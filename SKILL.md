---
name: yuanyu-defense
description: 元御·AI攻击防御纵深：面向AI驱动攻击的五层纵深防御架构（情报/边界/检测/红队/治理），含元御六层+一横切落位映射与三件优先事项落地清单。需要设计或评审AI攻击防御体系、规划暴露面台账/红队班次/异常监测时使用。
---

# 元御 · AI攻击防御纵深

## 何时使用

- 设计或评审一套针对 AI 驱动攻击（批量扫描、自动化渗透、提示注入）的防御体系。
- 规划暴露面动态台账、红队常态化班次、轻量异常监测三件事中的任何一件。
- 需要把防御能力落位到元御（YuanYu Framework）六层 + 一横切骨架时。

## 最小用法

```bash
git clone https://github.com/tanbopiao/yuanyu-defense.git
cd yuanyu-defense
python3 kernel/evolve.py   # 校验文档完整性与映射表一致性，追加进化记录
```

## 阅读顺序

1. [README.md](README.md) — 架构总览与映射表
2. [docs/architecture.md](docs/architecture.md) — 五层详解与元御结合方式
3. [docs/priority-playbook.md](docs/priority-playbook.md) — 三件优先事项落地清单
4. [docs/EVIDENCE.md](docs/EVIDENCE.md) — 证据包（声称即对账）

## 约定

- 五层×元御映射表在 README 与 docs/architecture.md 必须逐行一致，改动后跑 `python3 kernel/evolve.py` 验证。
- 红队相关内容只描述受控演练自有资产的方法，不提供攻击工具。
