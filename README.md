# FANUC 报警代码查询器 (fanuc-helper)

一个命令行小工具，帮助 FANUC 机器人使用者（尤其是 RoboGuide 仿真环境的用户）快速查询常见报警代码的含义和处理建议。

## 功能

- 支持常见 FANUC 报警码查询（SRVO / MOTN 等系列）
- 大小写不敏感、自动去除多余空格（`SRVO-001`、`srvo-001` 都能查）
- 报警数据与程序分离，改数据不用动代码
- 数据基于公开资料整理，部分条目经 RoboGuide 仿真环境验证

## 使用方法

前提：安装 Python 3。

```bash
# Linux / macOS
python3 fanuc_helper.py

# Windows
python fanuc_helper.py
```

启动后按提示输入报警代码即可查询，输入 `q` 退出。

```
===== FANUC 报警代码查询器（已载入 17 条）=====
输入报警代码：srvo-001

SRVO-001  操作面板紧急停止。控制器面板急停被按下，旋开复位后按 RESET。
```

## 项目结构

```
fanuc-project/
├── fanuc_helper.py   # 主程序（查询逻辑）
├── alarms.txt        # 报警码数据（改这里就能加新码）
└── README.md
```

想补充报警码？打开 `alarms.txt`，按 `代码|解释` 的格式加一行即可。

## 路线图

- [x] 报警代码查询
- [ ] 程序模板生成器（生成 .ls 程序文本）
- [ ] .ls 程序"体检"工具

## License

MIT
