# VESC 无刷电机转速跟踪与故障回放系统

电机测试记录里，目标转速归零的时刻、反馈转速和控制器报错可能落在同一帧。为了保留这层关系，回放程序把每个采样时刻的目标电转速与 VESC 固件的 `COMM_GET_VALUES` 串口回复放在一行，输出换算后的物理量、逐点误差、最大误差和故障时间。单位 eRPM 表示电转速。

## 读懂一次停转记录

[demo.json](project-extensions/bldc-bench-commissioning/demo.json) 包含三条合成记录。`ms` 和 `target_erpm` 来自测试记录，反馈值和故障字节从 `frame_hex` 解码。

| 时间 | 目标 / eRPM | 反馈 / eRPM | 绝对误差 / eRPM | 故障码 |
| --- | ---: | ---: | ---: | ---: |
| 0 ms | 0 | 0 | 0 | 0 |
| 100 ms | 800 | 785 | 15 | 0 |
| 200 ms | 0 | 300 | 300 | 3 |

最后一帧目标已归零，转速反馈仍为 300 eRPM。报告的 `max_tracking_error_erpm` 因此为 300，`faults` 中保留 `ms=200` 和 `fault_code=3`，便于回查同一时刻的原始帧。

## 收帧、换算与故障判定

程序先检查短帧起止字节、长度和载荷 CRC-16，再核对回复类型，最后按大端格式解码。电流字段按有符号整数读取后除以 100，输入电压除以 10，占空比除以 1000。负电流的方向得以保留。时间戳必须严格递增，损坏的帧会被定位到具体记录，避免错误字节进入最大误差统计。

## 离线复现

从仓库根目录运行，需要 Python 3.10 或更新版本。样例含故障，回放命令输出 JSON 后返回 1；格式或校验错误返回 2。随后运行的单元测试单独检查负电流、故障报告和 CRC 错误。整个过程只读取记录。

```sh
cd project-extensions/bldc-bench-commissioning
python3 vesc_replay.py demo.json
python3 -m unittest discover -v
```
