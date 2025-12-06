# -*- coding: utf-8 -*-
"""
检测并输出所有非 M_REMOTE 非 M_SYSTEM_HOST 类型的 MIL 系统信息（实际板卡）：
- 使用 M_INSTALLED_SYSTEM_COUNT 获取系统数量
- 使用 M_INSTALLED_SYSTEM_TYPE / M_INSTALLED_SYSTEM_DESCRIPTOR 获取每个系统信息，这两者信息是唯一对应的
- 过滤掉类型为 M_REMOTE（0） 、 M_SYSTEM_HOST（1000） 的系统
"""

import mil as MIL


def list_non_remote_systems():
    # 1. 创建 Application
    MilApplication = MIL.MappAlloc(b"M_DEFAULT", MIL.M_DEFAULT)

    try:
        # 2. 查询已安装系统数量
        system_count = MIL.MappInquire(MilApplication, MIL.M_INSTALLED_SYSTEM_COUNT, None)
        print(f"\n已安装系统数量: {system_count}\n")

        systems = []

        for i in range(system_count):
            # 2.1 查询第 i 个系统的类型（数值）
            type_code = MIL.M_INSTALLED_SYSTEM_TYPE + i
            sys_type = MIL.MappInquire(MilApplication, type_code, None)

            # 过滤掉 M_REMOTE 类型（远程系统）
            if sys_type == MIL.M_REMOTE:
                print(f"[系统 {i}] 为 M_REMOTE 类型，跳过。")
                continue

            # 过滤掉 M_SYSTEM_HOST 类型（主机系统）
            if  sys_type == MIL.M_SYSTEM_HOST_TYPE:
                print(f"[系统 {i}] 为 M_SYSTEM_HOST 类型，跳过。")
                continue

            # 2.2 查询第 i 个系统的描述（标识符/描述字符串）
            sys_desc = None
            desc_code = MIL.M_INSTALLED_SYSTEM_DESCRIPTOR + i
            sys_desc = MIL.MappInquire(MilApplication, desc_code, None)

            print(f"[系统 {i}] (非 M_SYSTEM_HOST 非 M_REMOTE)")
            print(f"  SystemType 值 : {sys_type}")
            if sys_desc is not None:
                print(f"  SystemDesc    : {sys_desc}")
            print()

            systems.append((i, sys_type, sys_desc))

        print(f"共发现 {len(systems)} 个非 M_REMOTE、非M_SYSTEM_HOST 系统。")
        return systems

    finally:
        # 3. 释放 Application
        try:
            MIL.MappFree(MilApplication)
        except Exception:
            pass


if __name__ == "__main__":
    list_non_remote_systems()
