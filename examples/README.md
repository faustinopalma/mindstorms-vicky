# 示例程序

**English · Italiano → [../english-italiano/](../english-italiano/README.md)**

七个可以直接在 [BrickCode](https://brickcode.org) 里使用的完整程序。每个文件开头都有中文、英文和意大利文的说明。

## 接线

| 端口 | 设备 | 端口 | 设备 |
|---|---|---|---|
| A | 备用电机 | 1 | 光线传感器 |
| B | 左轮电机 | 2 | 超声波传感器 |
| C | 右轮电机 | 3 | 触碰传感器 |
| D | 备用电机 | 4 | 声音传感器 |

## 怎么使用

1. 在 BrickCode 里点 **新建项目**。
2. **齿轮图标 → 扩展**，粘贴 `https://github.com/faustinopalma/mindstorms-vicky`，按回车，点 **nxt-ultrasonic** 卡片。
3. 点上方的 **JavaScript**，删掉原来的代码，粘贴示例文件的全部内容。
4. 点回 **方块**，就能看到积木。可以先在左边的模拟器里试一试。
5. 点 **下载**，把 `.uf2` 文件复制到程序块（USB 驱动器 **EV3**）。复制完成后程序会自动运行。

## 示例列表

| 文件 | 作用 | 用到的端口 |
|---|---|---|
| [01-motor-check.ts](01-motor-check.ts) | 电机检查：按中间键，A、B、C、D 依次各转一圈 | A B C D |
| [02-sensor-dashboard.ts](02-sensor-dashboard.ts) | 传感器面板：在屏幕上显示所有传感器的数值，也用来找光线和声音的阈值 | 1 2 3 4 |
| [03-bumper.ts](03-bumper.ts) | 碰撞机器人：撞到东西后发出提示音，后退并转弯 | B C 3 |
| [04-obstacle-avoider.ts](04-obstacle-avoider.ts) | 避障机器人：障碍物近于 20 厘米时停下、后退、转弯 | B C 2 |
| [05-clap-start.ts](05-clap-start.ts) | 拍手启动：拍一下出发，再拍一下停下 | B C 4 |
| [06-line-follower.ts](06-line-follower.ts) | 巡线机器人：沿着黑线的边缘走 | B C 1 |
| [07-distance-alarm.ts](07-distance-alarm.ts) | 距离警报：手靠近时灯变红并发声，手移开后灯变绿 | 2 |

建议先运行 01 和 02，确认所有电机和传感器都正常，再试其他示例。

## 调整数值

- **05**：机器人对说话声也有反应时，把 `60` 调高；听不到拍手时，把它调低。
- **06**：用 02 测出白色和黑色上的光线数值，把中间的数字填到 `target`。如果机器人离开线往外转，把 `30 + error` 和 `30 - error` 对调。
- **04**：想让机器人更早或更晚避开障碍物，就修改 `20`（厘米）。
