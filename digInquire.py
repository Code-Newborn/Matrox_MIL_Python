# -*- coding: utf-8 -*-
"""
检测 RapixoCL 板卡下安装的 Digitizer 数量及句柄
"""

import mil as MIL


def get_rapixocl_system_type():
    """兼容不同 MIL 版本的 RapixoCL 常量名称"""
    if hasattr(MIL, "M_SYSTEM_RAPIXOCL"):
        return MIL.M_SYSTEM_RAPIXOCL
    if hasattr(MIL, "M_SYSTEM_RAPIXO_CL"):
        return MIL.M_SYSTEM_RAPIXO_CL
    raise RuntimeError("未找到 RapixoCL 系统类型常量 (M_SYSTEM_RAPIXOCL 或 M_SYSTEM_RAPIXO_CL)")


def enumerate_rapixocl_digitizers_no_while():
    # 1. 创建 Application
    MilApplication = MIL.MappAlloc(b"M_DEFAULT", MIL.M_DEFAULT)

    MilSystem = None

    try:
        # 2. 获取 RapixoCL 系统类型
        rapixocl_type = get_rapixocl_system_type()
        print(f"使用系统类型常量: {rapixocl_type}")

        # 3. 分配 RapixoCL 系统
        MilSystem = MIL.MsysAlloc(
            MilApplication,
            rapixocl_type,
            MIL.M_DEFAULT,
            MIL.M_DEFAULT,
            None
        )
        print(f"RapixoCL 系统分配成功，MilSystem ID = {MilSystem}")

        # 4. 查询 digitizer 数量（关键：避免 while）
        digitizer_count = None

        digitizer_count = MIL.MsysInquire(MilSystem, MIL.M_DIGITIZER_NUM, None)

        print(f"\nRapixoCL 系统 Digitizer 数量 = {digitizer_count}\n")

        # 5. 使用 for 循环分配每个 Digitizer（无 while）
        for dig_index in range(digitizer_count):

            try:
                MilDigitizer = MIL.MdigAlloc(
                    MilSystem,
                    dig_index,
                    MIL.MIL_TEXT("M_DEFAULT"),
                    MIL.M_DEFAULT,
                    None
                )
            except Exception as e:
                print(f"  Digitizer {dig_index} 分配失败: {e}")
                continue

            print(f"  -> Digitizer {dig_index} 句柄 ID = {MilDigitizer}")

            # 释放 digitizer
            try:
                MIL.MdigFree(MilDigitizer)
            except Exception:
                pass

        print("\nDigitizer 枚举完成。")

    finally:
        # 释放系统 & Application
        if MilSystem is not None:
            try:
                MIL.MsysFree(MilSystem)
            except:
                pass

        try:
            MIL.MappFree(MilApplication)
        except:
            pass


if __name__ == "__main__":
    enumerate_rapixocl_digitizers_no_while()
