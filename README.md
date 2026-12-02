# VESC 无刷电机转速跟踪与故障回放系统

针对试车时给定转速与反馈不一致的问题，将串口捕获帧与同一时刻的目标转速对齐，重建电流、占空比和电转速。输出偏差最大的幅度和故障时刻，供定位异常工况。

## 系统源码

系统采用 [bldc](https://github.com/vedderb/bldc/tree/8264240b82ad1b536dfaf3269bc507ac348435bc) 的源码快照，点击下列目录或文件即可查看实现。

- [固件入口](main.c)
- [电机控制](motor)
- [通信协议](comm)
- [板卡配置](hwconf)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `vesc_replay.py`](project-extensions/bldc-bench-commissioning/vesc_replay.py)**

[扩展说明、输入样例及运行步骤](project-extensions/bldc-bench-commissioning/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/bldc-bench-commissioning`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

