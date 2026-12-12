# mindstorms-vicky

**English · Italiano → [english-italiano/](english-italiano/)**

送给 Vicky 的乐高 MINDSTORMS 机器人套装：一个 EV3 程序块，加上上一代 NXT 的四个电机和触碰、光线、声音、超声波四个传感器。这个仓库包含使用指南、示例程序，以及让 BrickCode 支持 NXT 超声波传感器的扩展。

![EV3 程序块、NXT 电机和四个 NXT 传感器](guide/images/kit-overview.png)

## 内容

| 内容 | 位置 |
|---|---|
| 在线指南（网站） | <https://faustinopalma.github.io/mindstorms-vicky/> |
| 可打印的 A4 小册子（PDF） | [docs/print/vicky-robot-kit-zh.pdf](docs/print/vicky-robot-kit-zh.pdf) |
| 使用指南：每个设备的原理和用法、测试、编程、项目 | [guide/EV3-NXT-指南.md](guide/EV3-NXT-指南.md) |
| 十七个 BrickCode 示例程序和项目 | [examples/](examples/) |
| BrickCode 扩展 *nxt-ultrasonic* | 本仓库根目录（[nxt-ultrasonic.ts](nxt-ultrasonic.ts)） |
| 程序块固件更新工具（Windows） | [tools/Update-EV3-Firmware.ps1](tools/Update-EV3-Firmware.ps1) |

## 快速开始

1. **接线**（指南和示例都用这种接法）：

   | 端口 | 设备 | 端口 | 设备 |
   |---|---|---|---|
   | A | 备用电机 | 1 | 光线传感器 |
   | B | 左轮电机 | 2 | 超声波传感器 |
   | C | 右轮电机 | 3 | 触碰传感器 |
   | D | 备用电机 | 4 | 声音传感器 |

2. 用 Edge 或 Chrome 打开 [brickcode.org](https://brickcode.org)，点 **新建项目**。界面语言可以在 **齿轮图标 → 语言（Language）** 里改成简体中文。
3. **齿轮图标 → 扩展**，在搜索框里粘贴下面的地址，按回车，再点 **nxt-ultrasonic** 卡片：

   ```
   https://github.com/faustinopalma/mindstorms-vicky
   ```

   之后在 **传感器 → NXT** 里就能找到 NXT 超声波、触碰、光线和声音传感器的积木。
4. 拼好积木，点 **下载**，用 USB 线连接程序块，把 `.uf2` 文件复制到名为 **EV3** 的驱动器上。复制完成后程序会自动运行。

详细步骤见[使用指南第 10 节](guide/EV3-NXT-指南.md#10-给机器人编程)。

## NXT 超声波扩展

BrickCode 自带 NXT 触碰、光线和声音传感器的积木，但没有 NXT 超声波传感器的积木。这个扩展补上了它，并且会自动加载另外三个 NXT 传感器的扩展，所以一个扩展就够了。

| 积木 | JavaScript | 作用 |
|---|---|---|
| `NXT 超声波 2 距离` | `sensors.nxtUltrasonic2.distance()` | 距离，单位厘米（0–255；255 = 没有东西） |
| `当 NXT 超声波 2 物体靠近 时` | `sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectNear, () => {})` | 有东西靠近到阈值以内时执行 |
| `当 NXT 超声波 2 检测到物体 时` | `sensors.nxtUltrasonic2.onEvent(NXTUltrasonicSensorEvent.ObjectDetected, () => {})` | 距离发生变化时执行（例如前面有东西在动） |
| `暂停直到 NXT 超声波 2 物体靠近` | `sensors.nxtUltrasonic2.pauseUntil(NXTUltrasonicSensorEvent.ObjectNear)` | 等到有东西靠近 |
| `设置 NXT 超声波 2 物体靠近 为 20` | `sensors.nxtUltrasonic2.setThreshold(NXTUltrasonicSensorEvent.ObjectNear, 20)` | 设置阈值（厘米） |

- 传感器可以接在 1–4 任意端口（`nxtUltrasonic1` … `nxtUltrasonic4`）。
- 积木有英文、简体中文和意大利文。
- 已在真实的 EV3 程序块（固件 V1.10E）上测试，读数与 EV3 自带软件一致。数值大约每 100 毫秒更新一次。
- 模拟器里可以用传感器下面的滑块改变距离。

**屏幕大字。** 扩展还在 **程序块 → 屏幕** 里加了三块积木，用两倍大的字显示（6 行，每行 14 个字符）：

| 积木 | JavaScript |
|---|---|
| `显示大号字符串 "Hello" 在第 1 行` | `brick.showLargeString("Hello", 1)` |
| `显示大号数字 0 在第 1 行` | `brick.showLargeNumber(0, 1)` |
| `显示大号数值 "light" = 0 在第 1 行` | `brick.showLargeValue("light", 0, 1)` |

## 发布新版本

BrickCode 加载扩展时使用最新的 Git 标签。修改扩展后，先把 [pxt.json](pxt.json) 里的 `version` 加一，再推送同名标签（例如 `v1.0.2`）。

## 更新网站和 PDF

网站（GitHub Pages，`docs/` 文件夹）和小册子由 [site/build.py](site/build.py) 生成，文字在 [site/content.py](site/content.py)，项目说明取自示例程序和 README 表格。修改后运行：

```powershell
.venv\Scripts\python.exe site\build.py --pdf
```

需要 Python 包 `markdown` 和 `segno`，PDF 由 Microsoft Edge 打印。

## 许可

代码：[MIT](LICENSE)。设备图片来自 Pybricks 文档（<https://github.com/pybricks/pybricks-api>），MIT 许可，© The Pybricks Authors。LEGO® 和 MINDSTORMS® 是乐高集团的商标；本项目与乐高集团没有关联。
