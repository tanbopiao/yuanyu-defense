# Agent 自装手册

本仓库无 PyPI 包、无 MCP 服务，走源码安装路径。

## 1. 环境确认

- Python ≥ 3.8（仅标准库，无第三方依赖）。

```bash
python3 --version
```

## 2. 安装（源码）

```bash
git clone https://github.com/tanbopiao/yuanyu-defense.git
cd yuanyu-defense
```

或作为包安装（文档集，安装后可直接引用路径）：

```bash
pip install git+https://github.com/tanbopiao/yuanyu-defense.git
```

## 3. 验证

```bash
python3 kernel/evolve.py
```

预期输出以 `[OK]` 开头、退出码 0：四件套＋证据包完整、五层×元御映射表逐行一致、进化记录追加到 `archive/evolution-log.jsonl`。

## 4. 首次调用自检

- 读 [SKILL.md](../SKILL.md) 确认适用场景。
- 读 [docs/architecture.md](architecture.md) 掌握五层与元御落位。
- 用 [docs/priority-playbook.md](priority-playbook.md) 的清单对照你的环境，逐项打勾。

## 5. 常见问题

**Q：evolve.py 报「缺少文件」？**
仓库被裁剪过。按 `kernel/evolve.py` 中 `REQUIRED_FILES` 清单补齐，或重新克隆完整仓库。

**Q：映射表对账失败？**
README.md 与 docs/architecture.md 的五层×元御落位表必须逐行一致。改了一处忘了另一处是常见原因，对照报错行同步后重跑。

**Q：能用它扫描或攻击别的系统吗？**
不能。本仓只提供防御架构方法论与自检脚本；红队内容仅限受控演练自有资产。
