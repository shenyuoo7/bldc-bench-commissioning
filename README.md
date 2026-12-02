# VESC 无刷电机转速跟踪与故障回放系统

针对试车时给定转速与反馈不一致的问题，将串口捕获帧与同一时刻的目标转速对齐，重建电流、占空比和电转速。输出偏差最大的幅度和故障时刻，供定位异常工况。

## 回放目标转速与串口反馈

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/bldc-bench-commissioning
python vesc_replay.py demo.json
python -B -m unittest discover -s . -v
```

合成串口记录在 200 ms 处给定电转速为零，反馈仍为 300 eRPM，同帧报出故障码 3。单元测试还核对了负电流解码与损坏帧拒收。

## 实现与文档

- [查看核心源码 · vesc_replay.py](project-extensions/bldc-bench-commissioning/vesc_replay.py)
- [固件入口](main.c) · [电机控制](motor) · [通信协议](comm) · [板卡配置](hwconf)
- [接口、输入格式与示例](project-extensions/bldc-bench-commissioning/IMPLEMENTATION.md)

## 开源组件与许可

VESC Firmware 提供电机控制固件与遥测协议。 [VESC Firmware 固定版本](https://github.com/vedderb/bldc/tree/8264240b82ad1b536dfaf3269bc507ac348435bc) · [构建文档](README.upstream.md) · [许可说明](project-extensions/bldc-bench-commissioning/UPSTREAM.md)
