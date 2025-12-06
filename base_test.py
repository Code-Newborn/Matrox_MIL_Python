# -*- coding: utf-8 -*-
"""
MIL 10 + Camera Link
两个灰度相机，同时连续采集，并用 OpenCV 显示（numpy 等价于 C++ 的 cv::Mat）
"""

import mil as MIL
import numpy as np
import cv2


def main():
    # 1. Application 创建应用程序
    MilApplication = MIL.MappAlloc(b"M_DEFAULT", MIL.M_DEFAULT)

    # 2. System 创建系统（相机所在的总线）
    MilSystem = MIL.MsysAlloc(MilApplication, MIL.M_SYSTEM_DEFAULT, MIL.M_DEFAULT, MIL.M_DEFAULT, None)

    try:
        # 3. Digitizer 创建采集器（相机），第三个参数是配置文件路径 DCF，也可以用 MIL Config 程序中配置的 "M_DEFAULT"
        MilDigitizer0 = MIL.MdigAlloc(MilSystem, 0, MIL.MIL_TEXT("M_DEFAULT"), MIL.M_DEFAULT, None)
        MilDigitizer1 = MIL.MdigAlloc(MilSystem, 1, MIL.MIL_TEXT("M_DEFAULT"), MIL.M_DEFAULT, None)

        # 4. 查询图像尺寸
        SizeX = MIL.MdigInquire(MilDigitizer0, MIL.M_SIZE_X, None)
        SizeY = MIL.MdigInquire(MilDigitizer0, MIL.M_SIZE_Y, None)

        # 5. 显示（MIL 自己的窗口，可以省略）
        # MilDisplay0 = MIL.MdispAlloc(MilSystem, MIL.M_DEFAULT, "M_DEFAULT", MIL.M_WINDOWED, None)
        # MilDisplay1 = MIL.MdispAlloc(MilSystem, MIL.M_DEFAULT, "M_DEFAULT", MIL.M_WINDOWED, None)

        # 6. Buffer 分配（8bit 灰度）
        MilImage0 = MIL.MbufAlloc2d(MilSystem,
                                    SizeX,  # 图像尺寸
                                    SizeY,
                                    8 + MIL.M_UNSIGNED,
                                    MIL.M_IMAGE + MIL.M_GRAB + MIL.M_DISP,
                                    None)

        MilImage1 = MIL.MbufAlloc2d(MilSystem,
                                    SizeX,  # 图像尺寸
                                    SizeY,
                                    8 + MIL.M_UNSIGNED,
                                    MIL.M_IMAGE + MIL.M_GRAB + MIL.M_DISP,
                                    None)

        # MIL.MdispSelect(MilDisplay0, MilImage0)
        # MIL.MdispSelect(MilDisplay1, MilImage1)

        # 7. 启动连续采集 （放在 try 里，确保 finally 能释放资源）
        print("开始连续采集（按 ESC 退出）:")
        MIL.MdigGrabContinuous(MilDigitizer0, MilImage0)  # 启动连续采集
        MIL.MdigGrabContinuous(MilDigitizer1, MilImage1)  # 启动连续采集

        while True:
            # 从 MIL Buffer 取图像数据，直接返回一个 numpy.ndarray（shape: (SizeY, SizeX)）
            img0 = MIL.MbufGet(MilImage0)
            img1 = MIL.MbufGet(MilImage1)

            # 这里 img0 / img1 就等价于 C++ 里的 cv::Mat（CV_8UC1）
            cv2.imshow("Cam0", img0)  # 直接用 OpenCV 处理 / 显示
            cv2.imshow("Cam1", img1)

            key = cv2.waitKey(1) & 0xFF
            if key == 27:   # ESC 退出
                break

        # 停止采集
        MIL.MdigHalt(MilDigitizer0)
        MIL.MdigHalt(MilDigitizer1)
        print("采集已停止。")

    finally:
        # 释放资源
        try:
            MIL.MbufFree(MilImage0)  # 释放图像缓冲区
        except:
            pass
        try:
            MIL.MbufFree(MilImage1)  # 释放图像缓冲区
        except:
            pass

        # try:
        #     MIL.MdispFree(MilDisplay0) # 释放显示窗口
        # except:
        #     pass
        # try:
        #     MIL.MdispFree(MilDisplay1) # 释放显示窗口
        # except:
        #     pass

        try:
            MIL.MdigFree(MilDigitizer0)  # 释放采集器
        except:
            pass
        try:
            MIL.MdigFree(MilDigitizer1)  # 释放采集器
        except:
            pass

        try:
            MIL.MsysFree(MilSystem)  # 释放系统
        except:
            pass

        try:
            MIL.MappFree(MilApplication)  # 释放应用程序
        except:
            pass

        cv2.destroyAllWindows()  # 关闭所有 OpenCV 窗口


if __name__ == "__main__":
    main()
