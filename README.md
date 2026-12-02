# VESC 无刷电机转速跟踪与故障回放系统

针对试车时给定转速与反馈不一致的问题，将串口捕获帧与同一时刻的目标转速对齐，重建电流、占空比和电转速。输出偏差最大的幅度和故障时刻，供定位异常工况。

**[查看核心源码 · `vesc_replay.py`](vesc_replay.py)**

[test_portfolio.py](test_portfolio.py) · [demo.json](demo.json)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python vesc_replay.py demo.json
python -B -m unittest discover -s . -v
```

样例包含故障记录，诊断命令返回 1 表示检出了样例中的异常。

## 验证范围

合成串口记录在 200 ms 处给定电转速为零，反馈仍为 300 eRPM，同帧报出故障码 3。单元测试还核对了负电流解码与损坏帧拒收。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 bldc。[来源与对应版本](UPSTREAM.md)
