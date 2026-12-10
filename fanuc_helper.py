# -*- coding: utf-8 -*-
# FANUC 报警代码查询器 v0.2
# 码表放在 alarms.txt 里，程序启动时读取

def load_alarms(path="alarms.txt"):
    """从数据文件读取报警码表，返回字典。"""
    alarms = {}
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue  # 跳过空行和注释行
                if "|" in line:
                    code, desc = line.split("|", 1)
                    alarms[code.strip().lower()] = desc.strip()
    except FileNotFoundError:
        print(f"找不到数据文件 {path}，请确认它和本程序放在同一文件夹。")
    return alarms


def main():
    alarm = load_alarms()
    print(f"===== FANUC 报警代码查询器（已载入 {len(alarm)} 条）=====")
    print("输入报警代码查询（如 srvo-001），输入 q 退出\n")

    while True:
        try:
            code = input("输入报警代码：").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\n再见！")
            break

        if code == "q":
            print("再见！")
            break
        if code == "":
            continue

        if code in alarm:
            print(f"\n{code.upper()}  {alarm[code]}\n")
        else:
            print("未收录该代码，请检查拼写（支持大小写）。\n")


if __name__ == "__main__":
    main()
