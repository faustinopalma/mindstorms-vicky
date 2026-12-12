# 乐高 MINDSTORMS EV3 程序块 + NXT 电机和传感器 – 使用指南

![EV3 程序块、NXT 电机和四个 NXT 传感器](images/kit-overview.png)

这套组件包括一个 **EV3 程序块**（机器人的电脑）和六个来自上一代 MINDSTORMS 的 **NXT** 设备。本指南介绍每个部件的工作原理、怎样连接、怎样不写程序就能测试，以及怎样编程。

## 目录

1. [套装里有什么](#1-套装里有什么)
2. [EV3 程序块](#2-ev3-程序块)
3. [连接电机和传感器](#3-连接电机和传感器)
4. [NXT 伺服电机（×4）](#4-nxt-伺服电机4)
5. [触碰传感器](#5-触碰传感器)
6. [光线传感器](#6-光线传感器)
7. [声音传感器](#7-声音传感器)
8. [超声波传感器（测距离）](#8-超声波传感器测距离)
9. [不编程也能测试](#9-不编程也能测试)
10. [给机器人编程](#10-给机器人编程)
11. [第一批项目](#11-第一批项目)
12. [常见问题和保养](#12-常见问题和保养)

---

## 1. 套装里有什么

| 图片 | 设备 | 乐高零件号 | 作用 |
|---|---|---|---|
| ![](images/ev3-brick.png) | EV3 智能程序块 | 45500 | 机器人的电脑：运行程序、读取传感器、驱动电机 |
| ![](images/nxt-motor.png) | NXT 互动伺服电机（×4） | 9842 | 让轮子、手臂和抓手转动，并测量转了多少 |
| ![](images/nxt-touch.png) | NXT 触碰传感器 | 9843 | 一个按钮：按下或松开 |
| ![](images/nxt-light.png) | NXT 光线传感器 | 9844 | 测量亮度（表面的深浅、房间的光线） |
| ![](images/nxt-sound.png) | NXT 声音传感器 | 9845 | 测量周围声音有多响 |
| ![](images/nxt-ultrasonic.png) | NXT 超声波传感器 | 9846 | 像蝙蝠一样测量与物体的距离 |

**NXT 和 EV3 可以一起用。** 所有 NXT 电机和这四个 NXT 传感器都能接在 EV3 程序块上，用同样的连接线，程序块会自动识别它们。

---

## 2. EV3 程序块

![EV3 程序块](images/ev3-brick.png)

### 里面有什么

- 一台小电脑（300 MHz ARM9 处理器，运行 Linux），64 MB 内存，16 MB 存储空间
- 一块黑白屏幕（178 × 128 像素）和一个扬声器
- 六个按钮，按钮后面有一个状态灯
- 下边有 **4 个输入端口（1、2、3、4）**，接传感器
- 上边有 **4 个输出端口（A、B、C、D）**，接电机
- 上边有一个 **mini-USB 接口**（标着 PC），用来连接电脑
- 侧面有一个 **USB 主机接口** 和一个 **microSD 卡槽**
- 内置蓝牙；插上 USB 无线网卡后可以用 Wi-Fi

### 电源

程序块用 **6 节 AA（5 号）电池** 或 **EV3 充电电池**（45501）。也可以用 AA 镍氢充电电池，但电压低一些，电机会转得稍慢。如果几周不用，请把 AA 电池取出来。

### 按钮

| 按钮 | 位置 | 用途 |
|---|---|---|
| 中间键（深色方块） | 正中间 | 开机；确认（OK）；启动程序 |
| 上 / 下 / 左 / 右 | 中间键四周 | 在菜单里移动 |
| 返回键 | 屏幕下方左上角的灰色小按钮 | 返回；停止正在运行的程序；关机 |

- **开机：** 按中间键，启动大约需要 30 秒。
- **关机：** 在主屏幕按 **返回键**，选 **✓**，再按中间键。
- **停止程序：** 按 **返回键**。

### 状态灯

| 颜色 | 含义 |
|---|---|
| 绿色常亮 | 准备好了 |
| 绿色闪烁 | 程序正在运行 |
| 橙色常亮 | 准备好了，但需要注意（例如电量低） |
| 橙色闪烁 | 程序正在运行，需要注意 |
| 红色常亮 | 正在启动、更新或关机 |
| 红色闪烁 | 忙 |

### 主菜单的选项卡

程序块的菜单是英文的。屏幕上方有四个选项卡：

1. **Run Recent** – 最近运行过的程序
2. **File Navigation** – 程序块上所有的程序和文件
3. **Brick Apps** – 自带的小工具：*Port View*（端口查看）、*Motor Control*（电机控制）、*IR Control*、*Brick Program*、*Brick Datalog*
4. **Settings** – 音量、休眠时间、蓝牙、Wi-Fi，以及 **Brick Info**（固件版本和剩余空间）

---

## 3. 连接电机和传感器

- **电机接 A、B、C、D。** **传感器接 1、2、3、4。**
- 插头的卡扣偏在一边，只能从一个方向插进去。推到听见“咔哒”一声；拔的时候先按住卡扣。
- 旧的 NXT 连接线和新的 EV3 连接线可以互换。

下面的接法适合大多数机器人，本指南和[示例程序](../examples/)都用这种接法：

| 端口 | 设备 |
|---|---|
| B | 左轮电机 |
| C | 右轮电机 |
| A | 备用电机（手臂、抓手） |
| D | 备用电机 |
| 1 | 光线传感器 |
| 2 | 超声波传感器 |
| 3 | 触碰传感器 |
| 4 | 声音传感器 |

---

## 4. NXT 伺服电机（×4）

![NXT 电机](images/nxt-motor.png)

### 工作原理

白色外壳里有一个小电动机和一组齿轮，齿轮让橙色的转盘转得更慢、力气更大。电机里面还有一个 **转动传感器**：一个带缝隙的圆盘和一道光束，用来数转盘转了多少，精度是 **1 度**。所以程序块可以做到“正好转 360 度”或“正好转 2.5 圈”，还能让两个轮子保持同样的速度，让机器人走直线。

- 最高速度：电池充足时大约每分钟 160–170 圈
- 橙色转盘中间有一个十字轴孔，周围有四个销孔
- 电机外壳上的孔用来把电机固定在机器人的车架上

### 怎么用

- 在 EV3 上，NXT 电机的用法和 **EV3 大型电机** 一样。在所有程序里都选“大型电机”（large motor）。
- 可以按 **功率或速度**（例如 50 %）、**时间**（2 秒）、**角度**（90°）或 **圈数**（3 圈）来控制它。
- 动作结束时可以选 **刹车**（brake，立刻停住并保持位置）或 **滑行**（coast，慢慢自己停下）。
- 做小车时用两个电机（B 和 C），再用“坦克”（tank）或“转向”（steer）积木同时控制它们。

### 小提示

- 不要让电机长时间卡住不动（例如机器人全速顶着墙）。这样会浪费电，还会让电机发热。
- 如果机器人本该直走却在转圈，检查两个电机是否装成同一个方向。如果有一个是反着装的，就在程序里把它的方向反过来。

---

## 5. 触碰传感器

![触碰传感器](images/nxt-touch.png)

### 工作原理

橙色十字头是一根带弹簧的小推杆。按下去时，传感器里的开关就会接通。程序块能读到两种状态：

| 状态 | 数值 |
|---|---|
| 松开 | 0 |
| 按下 | 1 |

程序还能识别 **碰一下**：按下后很快又松开，就像点一下鼠标。

### 怎么用

- 当 **启动按钮**：程序一直等到传感器被按下。
- 当 **保险杠**：把它装在机器人前面，在十字孔里插一根梁或轴，机器人撞到墙时就会按下它。按下后，机器人后退并转弯。
- 当 **限位开关**：手臂碰到传感器时停止。

在橙色十字孔里插一根梁或轴，可以扩大能感应的范围。

---

## 6. 光线传感器

![光线传感器](images/nxt-light.png)

### 工作原理

前面有两个小镜头：

- 一个 **红色 LED**，照亮传感器前面的表面；
- 一个 **光线探测器**（光敏三极管），测量反射回来的光有多少。

白色表面反射的光多，黑色表面反射的光少。程序块把测量结果换算成 **0（暗）到 100（亮）** 的数值。

### 两种模式

| 模式 | LED | 测量什么 | 常见用途 |
|---|---|---|---|
| 反射光 | 亮 | 表面反射回来的光 | 巡黑线；在桌子边缘停下 |
| 环境光 | 灭 | 房间里的光 | 关灯时机器人有反应，或者跟着手电筒走 |

### 怎么用

- 巡线时让它 **朝下，离地面大约 0.5–1 厘米**。
- 数值会随表面和房间光线变化。使用前先 **测一下**（见第 9 节的 Port View）黑色和白色上的数值，程序里用两者中间的数作为阈值。例如：黑色 = 30，白色 = 60 → 阈值 = 45。
- 它只能看出亮度：一张红纸和一张绿纸可能得到差不多的数值。

---

## 7. 声音传感器

![声音传感器](images/nxt-sound.png)

### 工作原理

橙色海绵后面有一个 **麦克风**。传感器测量声音 **有多响**，范围是 **0（安静）到 100（很响，大约 90 分贝）**。它不会录音，也听不懂说话，只测量音量。

### 两种模式

| 模式 | 测量什么 |
|---|---|
| dB | 所有声音，包括人耳几乎听不到的 |
| dBA | 按人耳的感受加权的声音（适合人声和拍手） |

大致数值：

| 情况 | 数值 |
|---|---|
| 安静的房间 | 4–5 |
| 远处有人说话 | 5–10 |
| 在传感器旁边正常说话 | 10–30 |
| 喊叫、拍手、大声的音乐 | 30–100 |

### 怎么用

- **拍手启动：** 程序一直等到数值超过某个值（例如 60）。
- **噪音计：** 把数值显示在屏幕上。
- 电机的声音也会被听到。把传感器装得离电机远一点，或者在机器人移动时不理会它的读数。

---

## 8. 超声波传感器（测距离）

![超声波传感器](images/nxt-ultrasonic.png)

### 工作原理

两只“眼睛”其实是一个 **超声波** 喇叭和一个超声波麦克风（40 kHz，人耳听不到）。一只眼睛发出很短的声音脉冲，另一只听回声。回声回来得越慢，物体就越远。蝙蝠和汽车的倒车雷达用的也是这个原理。

- 范围：**0–255 厘米**；大约 **5 到 150 厘米** 之间最可靠
- 精度：大约 **±3 厘米**
- 前面什么都没有时，传感器返回 **255 厘米**

### 怎么用

- 让它朝前，装在和要探测的障碍物差不多高的位置。
- 对 **正对着传感器的硬而平的表面**（墙、盒子）效果最好。软的东西（靠垫、衣服）、细的东西（椅子腿）和斜着的表面，可能读数不准或读不到。
- 两个超声波传感器对着同一个地方时会互相干扰。
- 常见用法：障碍物近于 20 厘米时停下或转弯；跟着手走；测量房间大小。

---

## 9. 不编程也能测试

程序块有自带的工具，可以检查每个部件是否正常。

### Port View（端口查看）

1. 接好传感器和电机。
2. 在程序块上进入 **Brick Apps → Port View**。
3. 屏幕上有八个小方框：上面一排是端口 A–D，下面一排是端口 1–4。每个方框显示识别到的设备和当前数值。
4. 用方向键选择端口，按中间键切换模式（例如反射光和环境光）。

试一试：

- 按触碰传感器：0 → 1。
- 把光线传感器从白纸移到黑线上：数值会变。
- 在声音传感器旁边拍手：数值跳高。
- 在超声波传感器前面移动手：距离会变。
- 用手转动电机的转盘：角度数会变。

用同样的方法可以找到光线传感器的黑白数值和声音传感器的阈值。

### Motor Control（电机控制）

**Brick Apps → Motor Control** 不用程序，用方向键就能让电机转动。用它检查每个电机是否正常、转动方向是否正确。

---

## 10. 给机器人编程

乐高已经不再更新 EV3 的编程软件。推荐两个免费工具：

| | **BrickCode**（MakeCode） | **Pybricks EV3 MicroPython** |
|---|---|---|
| 方式 | 彩色积木，或 JavaScript | 用 Python 写代码 |
| 适合 | 初学者，8 岁以上 | 想学 Python 的大孩子和成年人 |
| 在哪里用 | 浏览器，[brickcode.org](https://brickcode.org) | 电脑上的 Visual Studio Code + 程序块里的 microSD 卡 |
| 模拟器 | 有，在屏幕上 | 没有 |
| NXT 电机 | ✅ | ✅ |
| NXT 触碰 | ✅ | ✅ |
| NXT 光线 | ✅ | ✅ |
| NXT 声音 | ✅ | ✅ |
| NXT 超声波 | ✅ 需要 *mindstorms-vicky* 扩展（见 10.1） | ✅ |
| 语言 | 界面和积木有多种语言，包括简体中文 | 命令是英文 |

**建议的学习顺序：** 先用 BrickCode，它支持这套组件里的所有设备。以后想学 Python 时再用 Pybricks。

### 10.1 BrickCode（在浏览器里拼积木）

BrickCode 是由社区维护的 Microsoft MakeCode for EV3。

**要求：** 程序块固件 **1.10E** 或更新。在 **Settings → Brick Info** 里可以看到版本。如果版本更旧，用乐高的固件更新工具（EV3 Device Manager 或 EV3 Lab）更新。

1. 用 Edge 或 Chrome 打开 [brickcode.org](https://brickcode.org)。如果界面不是中文，点 **齿轮图标 → Language**，选 **简体中文**。然后点 **新建项目**。
2. 添加这套组件的扩展（每个项目都要添加一次）：
   - **齿轮图标 → 扩展**；
   - 在搜索框里粘贴 `https://github.com/faustinopalma/mindstorms-vicky`，按回车；
   - 点 **nxt-ultrasonic** 卡片。

   这个扩展会加入 NXT 超声波传感器的积木，同时也会加载 NXT 触碰、光线和声音传感器的积木。它们都在 **传感器 → NXT** 里。
3. 拖动积木来编写程序。左边的模拟器会显示程序运行的效果；拖动传感器下面的滑块可以改变它的数值。
4. 点 **下载**，保存 `.uf2` 文件。
5. 用 mini-USB 线连接程序块。电脑上会出现一个名为 **EV3** 的驱动器，把 `.uf2` 文件复制进去。驱动器会消失一下，复制完成后 **程序会自动运行**。
6. 以后想再次运行：在程序块上打开 **File Navigation → BrkProg_SAVE**，选中程序，按中间键。按 **返回键** 停止。

常用积木（按中文界面里实际显示的文字；有些积木没有翻译，仍是英文）：

| 分类 | 积木 | 用途 |
|---|---|---|
| 程序块 | `pause until button enter pressed` | 等待中间键 |
| 程序块 | `show string` / `show value` | 在屏幕上显示文字（请用英文或数字：程序块屏幕只能显示拉丁字母） |
| 程序块 | `显示大号字符串` / `显示大号数值` | 用大字显示文字：6 行，每行 14 个字符，离远一点也看得清（来自本套组件的扩展） |
| Motors | `run large motor A at 50 %` | 启动一个电机 |
| Motors | `tank motors large motors B+C 50 % 50 %` | 用两个电机行驶 |
| Motors | `停止所有电机` | 全部停止 |
| 传感器 → NXT | `pause until nxt touch sensor 3 pressed` | 等待触碰传感器被按下 |
| 传感器 → NXT | `nxt light sensor 1 反射光` | 读取光线数值（0–100） |
| 传感器 → NXT | `nxt sound sensor 4 sound level dBA` | 读取音量（0–100） |
| 传感器 → NXT | `NXT 超声波 2 距离` | 读取距离，单位厘米（0–255） |
| 传感器 → NXT | `当 NXT 超声波 2 物体靠近 时` | 有东西靠近到阈值以内时执行积木 |
| 传感器 → NXT | `设置 NXT 超声波 2 物体靠近 为 20` | 修改阈值（厘米） |
| 音乐 | `play tone` / `play sound effect` | 发出声音 |

积木里常见的英文词：*pause until* = 等待直到，*pressed* = 按下，*run* = 运行，*stop* = 停止，*sound level* = 音量，*show* = 显示，*at line* = 在第几行。

**现成的示例程序。** [examples](../examples/) 文件夹里有十七个完整的程序，从检查电机、巡线到相扑机器人和雷达，注释有中文、英文和意大利文。使用方法：新建项目，添加扩展（第 2 步），点上方的 **JavaScript**，把代码换成示例的代码，再点回 **方块**。

### 10.2 Pybricks EV3 MicroPython（Python）

这是乐高教育官方为 EV3 发布、由 Pybricks 团队开发的 Python 系统。它从 microSD 卡启动，所以程序块原来的软件不会被改动：取出卡后，程序块和以前一样启动。

**需要准备：** 一张 4–32 GB 的 microSD 卡（microSDHC）、读卡器、mini-USB 线、一台 Windows 或 Mac 电脑。

**设置（只需一次）：**

1. 安装 [Visual Studio Code](https://code.visualstudio.com/Download)。
2. 在 VS Code 里打开 **扩展**，安装 **LEGO® MINDSTORMS® EV3 MicroPython**。
3. 从 [乐高教育网站](https://education.lego.com/en-us/support/mindstorms-ev3/python-for-ev3) 下载 **EV3 MicroPython microSD 卡镜像**。
4. 用 [balenaEtcher](https://etcher.balena.io/) 把镜像写入 microSD 卡（卡上原有内容会被清除）。
5. 在程序块关机时插入卡，然后开机。第一次启动需要 1–2 分钟；屏幕上会出现另一个菜单（ev3dev）。

**编写和运行程序：**

1. 在 VS Code 左边栏点 EV3 图标 → **Create a new project**，会出现一个 `main.py` 文件。
2. 用 USB 线连接程序块。在左下角的 **EV3DEV DEVICE BROWSER** 面板里点 **Click here to connect to a device**，选择程序块。
3. 写好程序后按 **F5**：VS Code 会把程序复制到程序块并运行。

完整文档：[pybricks.com/ev3-micropython](https://pybricks.com/ev3-micropython/)。

包含这套组件所有设备的模板：

```python
#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.nxtdevices import TouchSensor, LightSensor, SoundSensor, UltrasonicSensor
from pybricks.parameters import Port, Stop, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

ev3 = EV3Brick()

# NXT 电机按 EV3 大型电机使用
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)
arm_motor = Motor(Port.A)

touch = TouchSensor(Port.S3)
sound = SoundSensor(Port.S4)
light = LightSensor(Port.S1)
distance = UltrasonicSensor(Port.S2)

# 量一下轮子直径和两个轮子之间的距离（毫米），改成你自己的数值
robot = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=115)

ev3.screen.print("Ready")
ev3.speaker.beep()
```

主要命令：

| 命令 | 作用 |
|---|---|
| `robot.straight(300)` | 前进 300 毫米（负数 = 后退） |
| `robot.turn(90)` | 原地转 90 度 |
| `robot.drive(150, 0)` | 以 150 毫米/秒一直走（第二个数是转弯速度） |
| `robot.stop()` | 停下 |
| `arm_motor.run_angle(200, 90)` | 手臂以每秒 200 度的速度转 90° |
| `touch.pressed()` | 按下时为 `True` |
| `light.reflection()` | 反射光 0–100 |
| `light.ambient()` | 环境光 0–100 |
| `sound.intensity()` | 音量 0–100 |
| `distance.distance()` | 距离，单位 **毫米** |
| `ev3.screen.print(...)` | 在屏幕上显示 |
| `ev3.speaker.say("hello")` | 说一个词（英语发音） |
| `wait(1000)` | 等 1 秒 |

---

## 11. 第一批项目

所有项目都使用[第 3 节](#3-连接电机和传感器)的接法和一辆简单的两轮小车（电机接 B 和 C）。可以按乐高“Robot Educator”的搭建说明来搭，也可以搭任何有两个驱动轮、后面有一个万向轮或滑块的小车。

[examples](../examples/) 文件夹里有同样思路的 BrickCode 程序（拍手启动、巡线、避障、保险杠），可以直接粘贴使用。示例 08–17 是更多的项目：特雷门琴、反应速度游戏、拍手计、遥控车、秘密宝箱、机器宠物、雷达、相扑、画画机器人和分拣机，介绍见[示例列表](../examples/README.md)。

### 项目 1 – 按按钮出发（触碰，BrickCode）

机器人等待触碰传感器被按下，向前走 2 秒，然后播放声音。

积木：

```
当开机时
    show string "Press the button" at line 1
    pause until nxt touch sensor 3 pressed
    tank motors large motors B+C 50 % 50 %
    等待 2000 ms
    停止所有电机
    play sound effect expressions fanfare until done
```

### 项目 2 – 拍一下出发，再拍一下停下（声音，BrickCode）

```
无限循环
    如果为 (nxt sound sensor 4 sound level dB) > 60 则
        将 running 设为 (非 running)
        如果为 running 则
            tank motors large motors B+C 50 % 50 %
        否则
            stop large motors B+C
        等待 500 ms
    等待 10 ms
```

500 ms 的暂停可以避免同一次拍手被算成两次。完整程序：[05-clap-start.ts](../examples/05-clap-start.ts)。

### 项目 3 – 沿黑线走（光线，Python）

在浅色地板或白纸上贴黑色电工胶带。先用 Port View 测出黑色和白色的数值。

```python
BLACK = 30   # 黑线上测到的数值
WHITE = 60   # 地板上测到的数值
threshold = (BLACK + WHITE) / 2
GAIN = 1.5   # 转向的力度

while True:
    error = light.reflection() - threshold
    robot.drive(100, GAIN * error)
    wait(10)
```

机器人沿着黑线的边缘走：在黑色上往一边转，在白色上往另一边转。如果它离开了线，把速度（100）调低，或者改一下 `GAIN`。如果它转错方向，把 `GAIN` 改成负数。

### 项目 4 – 躲避障碍物（超声波，Python）

```python
while True:
    if distance.distance() < 200:      # 近于 20 厘米
        robot.stop()
        ev3.speaker.beep()
        robot.straight(-100)            # 后退 10 厘米
        robot.turn(90)                  # 向右转
    else:
        robot.drive(150, 0)
    wait(20)
```

### 项目 5 – 碰碰车（触碰 + 超声波，Python）

把触碰传感器装在前面当保险杠。机器人一直往前走，直到看见障碍物或撞上障碍物。

```python
while True:
    if touch.pressed() or distance.distance() < 150:
        robot.straight(-150)
        robot.turn(120)
    else:
        robot.drive(150, 0)
    wait(10)
```

### 更多点子

- **小夜灯：** 房间变暗时（`light.ambient()`），手臂电机举起一面小旗。
- **卷尺：** 在屏幕上用厘米显示超声波测到的距离。
- **桌边守卫：** 光线传感器朝下；到桌子边缘时数值突然变小，机器人停下。先在地板上试。
- **机械臂：** 电机 A 和 D 控制手臂和抓手；触碰传感器让手臂停在起始位置。

---

## 12. 常见问题和保养

| 问题 | 检查什么 |
|---|---|
| 程序块不开机 | 电池没电或装反了；换新电池试试 |
| Port View 里传感器没有显示 | 插头插到底了吗？传感器接在 1–4 端口吗？换一根线试试 |
| 电机不转 | 电机接在 A–D 端口吗？用 Motor Control 试一下；检查齿轮有没有卡住 |
| 机器人本该直走却在转弯 | 有一个电机装反了；轮子大小不一样；轮胎打滑 |
| 超声波一直显示 255 厘米 | 范围内没有东西，或者物体是软的、斜的 |
| 光线传感器的数值每天不一样 | 房间光线变了：重新测黑色和白色 |
| BrickCode 下载不了 | 固件比 1.10E 旧（用 [Update-EV3-Firmware.ps1](../tools/Update-EV3-Firmware.ps1) 或 EV3 Lab 更新）；请用 USB 线 |
| BrickCode：传感器里没有 NXT 积木 | 重新添加扩展（10.1 第 2 步）；每个项目都需要添加 |
| BrickCode：程序没有运行 | 复制完成后会自动运行；想再运行一次，用 **File Navigation → BrkProg_SAVE** |
| Pybricks：VS Code 找不到程序块 | 程序块是从 microSD 卡启动的吗？USB 线接好了吗？等启动完成 |
| 程序块死机 | 按住 **返回键**，再同时按住 **中间键 + 左键**；屏幕变黑时松开 **返回键**；出现 “Starting” 时松开 **中间键 + 左键** |

**保养：**

- 拔插头时按住卡扣，不要拉线。
- 保持光线传感器的镜头和超声波的“眼睛”干净、没有划痕。
- 保持声音传感器的海绵干燥。
- 长时间不用时取出 AA 电池，以免漏液损坏触点。

---

### 资料来源

- Pybricks EV3 MicroPython 文档，NXT 设备：<https://pybricks.com/ev3-micropython/nxtdevices.html>
- Pybricks EV3 MicroPython 安装：<https://pybricks.com/ev3-micropython/startinstall.html>
- BrickCode（pxt-ev3）v1.6.0 发布说明，NXT 传感器支持：<https://forum.makecode.com/t/brickcode-pxt-ev3-v1-6-0-released/46912>
- BrickCode 源代码：<https://github.com/THEb0nny/pxt-ev3>
- 本套组件的项目（NXT 超声波扩展和示例）：<https://github.com/faustinopalma/mindstorms-vicky>

图片：设备渲染图来自 Pybricks 文档（<https://github.com/pybricks/pybricks-api>），MIT 许可，© The Pybricks Authors。LEGO® 和 MINDSTORMS® 是乐高集团的商标。
