# LEGO MINDSTORMS EV3 brick with NXT motors and sensors – User guide

![The EV3 brick, an NXT motor and the four NXT sensors](../guide/images/kit-overview.png)

This guide covers the parts of the kit: one **EV3 brick** (the computer) and six **NXT** devices from the previous MINDSTORMS generation. It explains how each part works, how to connect it, how to test it without writing code, and how to program it.

## Contents

1. [What is in the set](#1-what-is-in-the-set)
2. [The EV3 brick](#2-the-ev3-brick)
3. [Connecting motors and sensors](#3-connecting-motors-and-sensors)
4. [NXT servo motors (×4)](#4-nxt-servo-motors-4)
5. [Touch sensor](#5-touch-sensor)
6. [Light sensor](#6-light-sensor)
7. [Sound sensor](#7-sound-sensor)
8. [Ultrasonic sensor (distance)](#8-ultrasonic-sensor-distance)
9. [Testing everything without programming](#9-testing-everything-without-programming)
10. [Programming the robot](#10-programming-the-robot)
11. [First projects](#11-first-projects)
12. [Troubleshooting and care](#12-troubleshooting-and-care)

---

## 1. What is in the set

| Image | Device | LEGO part no. | What it does |
|---|---|---|---|
| ![](../guide/images/ev3-brick.png) | EV3 Intelligent Brick | 45500 | The robot's computer: runs programs, reads sensors, drives motors |
| ![](../guide/images/nxt-motor.png) | NXT Interactive Servo Motor (×4) | 9842 | Turns wheels, arms and grippers; measures how far it has turned |
| ![](../guide/images/nxt-touch.png) | NXT Touch Sensor | 9843 | A button: pressed or released |
| ![](../guide/images/nxt-light.png) | NXT Light Sensor | 9844 | Measures brightness (light or dark surface, room light) |
| ![](../guide/images/nxt-sound.png) | NXT Sound Sensor | 9845 | Measures how loud the surroundings are |
| ![](../guide/images/nxt-ultrasonic.png) | NXT Ultrasonic Sensor | 9846 | Measures the distance to an object, like a bat |

**NXT and EV3 together.** All NXT motors and these four NXT sensors work on the EV3 brick, using the same cables. The EV3 brick recognises them automatically.

---

## 2. The EV3 brick

![EV3 brick](../guide/images/ev3-brick.png)

### What is inside

- A small computer (ARM9 processor at 300 MHz running Linux), 64 MB of memory and 16 MB of storage
- A black-and-white screen (178 × 128 pixels) and a loudspeaker
- Six buttons and a status light behind the buttons
- **4 input ports (1, 2, 3, 4)** on the bottom edge, for sensors
- **4 output ports (A, B, C, D)** on the top edge, for motors
- A **mini-USB port** (top edge, labelled PC) to connect to a computer
- A **USB host port** and a **microSD card slot** on the side
- Bluetooth built in; Wi-Fi with an optional USB dongle

### Power

The brick runs on **6 AA batteries** or the **EV3 rechargeable battery** (45501). Rechargeable AA (NiMH) cells also work, but give a lower voltage, so motors run a little slower. Remove AA batteries if the brick will sit unused for weeks.

### Buttons

| Button | Position | Use |
|---|---|---|
| Centre (dark square) | Middle | Switch on; confirm (OK); start a program |
| Up / Down / Left / Right | Around the centre | Move through menus |
| Back | Small grey button at the top left, under the screen | Go back; stop a running program; switch off |

- **Switch on:** press the centre button. Start-up takes about 30 seconds.
- **Switch off:** from the main screen press **Back**, select **✓** and press the centre button.
- **Stop a program:** press **Back**.

### Status light

| Colour | Meaning |
|---|---|
| Green, steady | Ready |
| Green, pulsing | A program is running |
| Orange, steady | Ready, but attention needed (for example, low battery) |
| Orange, pulsing | Program running, attention needed |
| Red, steady | Starting, updating or shutting down |
| Red, pulsing | Busy |

### Main menu tabs

The four tabs at the top of the screen are:

1. **Run Recent** – programs started recently
2. **File Navigation** – all programs and files on the brick
3. **Brick Apps** – built-in tools: *Port View*, *Motor Control*, *IR Control*, *Brick Program*, *Brick Datalog*
4. **Settings** – volume, sleep timer, Bluetooth, Wi-Fi, and **Brick Info** (firmware version and free memory)

---

## 3. Connecting motors and sensors

- **Motors go into A, B, C, D.** **Sensors go into 1, 2, 3, 4.**
- The plugs have an off-centre clip and fit only one way. Push until you hear a click; press the clip to remove.
- Old NXT cables and new EV3 cables are interchangeable.

A port layout that works for most robots, and that this guide and the [examples](../examples/) use:

| Port | Device |
|---|---|
| B | Left drive motor |
| C | Right drive motor |
| A | Extra motor (arm, gripper) |
| D | Extra motor |
| 1 | Light sensor |
| 2 | Ultrasonic sensor |
| 3 | Touch sensor |
| 4 | Sound sensor |

---

## 4. NXT servo motors (×4)

![NXT motor](../guide/images/nxt-motor.png)

### How it works

Inside the white case there is a small electric motor and a chain of gears that make the orange hub turn slower and with more force. The motor also contains a **rotation sensor**: a disc with slots and a light beam that counts how far the hub has turned, with a precision of **1 degree**. This allows the brick to say "turn exactly 360 degrees" or "turn exactly 2.5 rotations" and to keep two wheels at the same speed so the robot drives straight.

- Top speed: about 160–170 rotations per minute with fresh batteries
- The orange hub has a cross-axle hole in the middle and four pin holes around it
- The holes on the body are for attaching the motor to the robot frame

### How to use it

- On the EV3 the NXT motor behaves like the **EV3 Large Motor**. In every program, choose "large motor".
- You can control it by **power or speed** (for example 50 %), by **time** (2 seconds), by **degrees** (90°) or by **rotations** (3 rotations).
- At the end of a movement choose **brake** (stops immediately and holds position) or **coast** (rolls freely to a stop).
- For a vehicle, use two motors (B and C) and the "tank" or "steering" blocks, which control both together.

### Tips

- Avoid stalling a motor for long (for example a robot pushing against a wall at full power). It wastes battery and heats the motor.
- If the robot drives in a circle when it should go straight, check that both motors are mounted the same way. If one is mirrored, invert its direction in the program.

---

## 5. Touch sensor

![Touch sensor](../guide/images/nxt-touch.png)

### How it works

The orange cross is the end of a spring-loaded plunger. When pushed in, it closes an electrical switch inside the sensor. The brick reads two states:

| State | Value |
|---|---|
| Released | 0 |
| Pressed | 1 |

Programs can also detect a **bump**: pressed and released again quickly, like a click.

### How to use it

- As a **start button**: the program waits until the sensor is pressed.
- As a **bumper**: mount it at the front of the robot with a beam or axle in the cross-hole so that hitting a wall presses it. When pressed, the robot reverses and turns.
- As a **limit switch**: an arm stops moving when it touches the sensor.

A beam or axle in the orange cross makes the sensitive area larger.

---

## 6. Light sensor

![Light sensor](../guide/images/nxt-light.png)

### How it works

The front has two lenses:

- a **red LED** that lights up the surface in front of the sensor;
- a **light detector** (phototransistor) that measures how much light comes back.

A white surface reflects a lot of light; a black surface reflects little. The brick converts the measurement to a number from **0 (dark) to 100 (bright)**.

### Two modes

| Mode | LED | What it measures | Typical use |
|---|---|---|---|
| Reflected light | On | Light bounced back from a surface | Following a black line; stopping at the edge of a table |
| Ambient light | Off | Light in the room | Robot that reacts when the lights are switched off, or moves towards a torch |

### How to use it

- Point it **downwards, about 0.5–1 cm above the surface**, for line following.
- The numbers depend on the surface and on room light. Before using it, **measure** (see Port View, section 9) the value on black and on white. The threshold to use in programs is halfway between the two. Example: black = 30, white = 60 → threshold = 45.
- It sees only how bright something is: a red and a green sheet can give similar numbers.

---

## 7. Sound sensor

![Sound sensor](../guide/images/nxt-sound.png)

### How it works

Behind the orange foam there is a **microphone**. The sensor measures **how loud** the sound is, from **0 (silence) to 100 (very loud, about 90 decibels)**. It does not record sounds and cannot recognise words: it measures volume only.

### Two modes

| Mode | What it measures |
|---|---|
| dB | All sounds, including those people barely hear |
| dBA | Sounds weighted the way the human ear hears them (recommended for voices and claps) |

Approximate values:

| Situation | Value |
|---|---|
| Quiet room | 4–5 |
| Someone talking at a distance | 5–10 |
| Normal conversation close to the sensor | 10–30 |
| Shouting, clapping, loud music | 30–100 |

### How to use it

- **Clap to start:** the program waits until the value goes above about 40–50.
- **Noise meter:** show the value on the screen or as a bar.
- Motor noise is picked up too. Place the sensor away from the motors, or ignore the readings while the robot moves.

---

## 8. Ultrasonic sensor (distance)

![Ultrasonic sensor](../guide/images/nxt-ultrasonic.png)

### How it works

The two "eyes" are a loudspeaker and a microphone for **ultrasound** (40 kHz, too high for people to hear). One eye sends a short sound pulse; the other listens for the echo. The longer the echo takes to come back, the further away the object is. Bats and parking sensors use the same principle.

- Range: **0–255 cm**; reliable from about **5 cm to 150 cm**
- Precision: about **±3 cm**
- When nothing is in range the sensor returns **255 cm**

### How to use it

- Place it facing forwards at the height of the obstacles you want to detect.
- It works best on **hard, flat surfaces facing the sensor** (walls, boxes). Soft materials (cushions, clothes), thin objects (chair legs) and surfaces at an angle can return wrong or no readings.
- Two ultrasonic sensors pointing at the same area disturb each other.
- Typical use: stop or turn when an obstacle is closer than 20 cm; follow a hand; measure the size of a room.

---

## 9. Testing everything without programming

The brick has built-in tools to check that every part works.

### Port View

1. Connect the sensors and motors.
2. On the brick, go to **Brick Apps → Port View**.
3. The screen shows eight small boxes: the top row is ports A–D, the bottom row ports 1–4. Each shows the device detected and its current value.
4. Use the arrows to select a port. Press the centre button to change the mode (for example, reflected or ambient light).

Try this:

- Press the touch sensor: 0 → 1.
- Move the light sensor from a white sheet to a black line: the number changes.
- Clap near the sound sensor: the number jumps up.
- Move your hand in front of the ultrasonic sensor: the distance changes.
- Turn a motor hub by hand: the degree count changes.

This is also how to find the black/white values for the light sensor and the threshold for the sound sensor.

### Motor Control

**Brick Apps → Motor Control** makes motors turn with the arrow buttons, without a program. Use it to check that every motor works and turns in the expected direction.

---

## 10. Programming the robot

LEGO no longer maintains its EV3 programming apps. Two free tools are recommended:

| | **BrickCode** (MakeCode) | **Pybricks EV3 MicroPython** |
|---|---|---|
| Style | Coloured blocks, or JavaScript | Python text code |
| Suited to | Beginners, ages 8 and up | Older children and adults who want to learn Python |
| Runs on | Web browser at [brickcode.org](https://brickcode.org) | Visual Studio Code on the computer + microSD card in the brick |
| Simulator | Yes, on screen | No |
| NXT motors | ✅ | ✅ |
| NXT touch | ✅ | ✅ |
| NXT light | ✅ | ✅ |
| NXT sound | ✅ | ✅ |
| NXT ultrasonic | ✅ with the *mindstorms-vicky* extension (see 10.1) | ✅ |
| Languages | Interface and blocks in many languages, including Chinese and Italian | English commands |

**Suggested path:** start with BrickCode, which covers every device in this kit. Move to Pybricks later to learn Python.

### 10.1 BrickCode (blocks in the browser)

BrickCode is the community-maintained version of Microsoft MakeCode for EV3.

**Requirement:** brick firmware **1.10E** or newer. Check it under **Settings → Brick Info**. If it is older, update it with LEGO's EV3 firmware updater (EV3 Device Manager or the EV3 Lab app, if available).

1. Open [brickcode.org](https://brickcode.org) in Edge or Chrome and click **New Project**. To change the language, use **gear icon → Language** (for example 简体中文 or Italiano).
2. Add the extension for this kit, once per project:
   - **gear icon → Extensions**;
   - paste `https://github.com/faustinopalma/mindstorms-vicky` in the search box and press Enter;
   - click the **nxt-ultrasonic** card.

   The extension adds the NXT ultrasonic sensor blocks and also loads the NXT touch, light and sound sensor blocks. They all appear under **Sensors**, in the **NXT** group.
3. Build the program by dragging blocks. The simulator on the left shows what will happen; drag the slider under a sensor to change its value.
4. Click **Download** and save the `.uf2` file.
5. Connect the brick with the mini-USB cable. It appears on the computer as a drive called **EV3**. Copy the `.uf2` file onto it. The drive disappears for a moment and **the program starts by itself** when the copy is complete.
6. To run the program again later: on the brick open **File Navigation → BrkProg_SAVE**, select the program and press the centre button. Press **Back** to stop it.

Useful blocks:

| Category | Block | Use |
|---|---|---|
| Brick | `pause until button enter pressed` | Wait for the centre button |
| Brick | `show string` / `show value` | Write on the screen (use English text: the brick screen shows Latin letters only) |
| Brick | `show large string` / `show large value` | Write in large letters: 6 lines of 14 characters, readable from a distance (from this kit's extension) |
| Motors | `run large motor A at 50 %` | Start a motor |
| Motors | `tank motors large motors B+C 50 % 50 %` | Drive with two motors |
| Motors | `stop all motors` | Stop everything |
| Sensors | `pause until nxt touch sensor 3 pressed` | Wait for the touch sensor |
| Sensors | `nxt light sensor 1 reflected light` | Read the light value (0–100) |
| Sensors | `nxt sound sensor 4 sound level dBA` | Read the sound level (0–100) |
| Sensors | `nxt ultrasonic 2 distance` | Read the distance in cm (0–255) |
| Sensors | `on nxt ultrasonic 2 object near` | Run blocks when something comes closer than the threshold |
| Sensors | `set nxt ultrasonic 2 object near to 20` | Change the threshold (cm) |
| Music | `play tone` / `play sound effect` | Make sounds |

**Ready-made examples.** The [examples](../examples/) folder has seventeen complete programs, from a motor check and a line follower to a sumo robot and a radar, with comments in English, Chinese and Italian. To use one: create a project, add the extension (step 2), switch to **JavaScript** at the top, replace the code with the example's code, then switch back to **Blocks**.

### 10.2 Pybricks EV3 MicroPython (Python)

This is the Python system officially released by LEGO Education for EV3 and developed by the Pybricks team. It runs from a microSD card, so the brick's original software is left unchanged: remove the card and the brick starts as before.

**What you need:** a microSD card of 4–32 GB (microSDHC), a card reader, the mini-USB cable, a Windows or Mac computer.

**Setup (once):**

1. Install [Visual Studio Code](https://code.visualstudio.com/Download).
2. In VS Code open **Extensions** and install **LEGO® MINDSTORMS® EV3 MicroPython**.
3. Download the **EV3 MicroPython microSD card image** from [LEGO Education](https://education.lego.com/en-us/support/mindstorms-ev3/python-for-ev3).
4. Write the image to the microSD card with [balenaEtcher](https://etcher.balena.io/) (this erases the card).
5. Insert the card into the brick (with the brick switched off) and switch on. The first start takes 1–2 minutes; the screen shows a different menu (ev3dev).

**Writing and running a program:**

1. In VS Code click the EV3 icon on the left bar → **Create a new project**. A `main.py` file appears.
2. Connect the brick with the USB cable. In the **EV3DEV DEVICE BROWSER** panel at the bottom left, click **Click here to connect to a device** and choose the brick.
3. Write the program and press **F5**: VS Code copies it to the brick and starts it.

Full documentation: [pybricks.com/ev3-micropython](https://pybricks.com/ev3-micropython/).

Template with all the devices in this set:

```python
#!/usr/bin/env pybricks-micropython
from pybricks.hubs import EV3Brick
from pybricks.ev3devices import Motor
from pybricks.nxtdevices import TouchSensor, LightSensor, SoundSensor, UltrasonicSensor
from pybricks.parameters import Port, Stop, Color
from pybricks.robotics import DriveBase
from pybricks.tools import wait

ev3 = EV3Brick()

# NXT motors are used as EV3 Large Motors
left_motor = Motor(Port.B)
right_motor = Motor(Port.C)
arm_motor = Motor(Port.A)

touch = TouchSensor(Port.S3)
sound = SoundSensor(Port.S4)
light = LightSensor(Port.S1)
distance = UltrasonicSensor(Port.S2)

# Measure your wheels and the distance between them (in mm) and update these numbers
robot = DriveBase(left_motor, right_motor, wheel_diameter=56, axle_track=115)

ev3.screen.print("Ready")
ev3.speaker.beep()
```

Main commands:

| Command | What it does |
|---|---|
| `robot.straight(300)` | Drive forward 300 mm (negative = backward) |
| `robot.turn(90)` | Turn on the spot by 90 degrees |
| `robot.drive(150, 0)` | Keep driving at 150 mm/s (second number = turning speed) |
| `robot.stop()` | Stop |
| `arm_motor.run_angle(200, 90)` | Turn the arm 90° at 200 degrees per second |
| `touch.pressed()` | `True` if the button is pressed |
| `light.reflection()` | Reflected light 0–100 |
| `light.ambient()` | Room light 0–100 |
| `sound.intensity()` | Loudness 0–100 |
| `distance.distance()` | Distance in **millimetres** |
| `ev3.screen.print(...)` | Write on the screen |
| `ev3.speaker.say("hello")` | Speak a word |
| `wait(1000)` | Wait 1 second |

---

## 11. First projects

All projects assume the port layout in [section 3](#3-connecting-motors-and-sensors) and a simple two-wheeled vehicle (motors on B and C). The LEGO building instructions for the "Robot Educator" base, or any vehicle with two driven wheels and a caster or skid at the back, are suitable.

The [examples](../examples/) folder contains BrickCode programs for the same ideas (clap start, line follower, obstacle avoider, bumper), ready to paste. Examples 08–17 are further projects: theremin, reaction game, clap-o-meter, remote control car, secret treasure box, robot pet, radar, sumo, drawing robot and sorting machine; see the [list of examples](README.md#examples).

### Project 1 – Start with a button (touch, BrickCode)

The robot waits for the touch sensor, drives forward for 2 seconds and plays a sound.

Blocks:

```
on start
    show string "Press the button" at line 1
    pause until nxt touch sensor 3 pressed
    tank motors large motors B+C 50 % 50 %
    pause 2000 ms
    stop all motors
    play sound effect expressions fanfare until done
```

### Project 2 – Clap to go, clap to stop (sound, BrickCode)

```
forever
    if (nxt sound sensor 4 sound level dB) > 60 then
        set running to (not running)
        if running then
            tank motors large motors B+C 50 % 50 %
        else
            stop large motors B+C
        pause 500 ms
    pause 10 ms
```

The 500 ms pause prevents the same clap from being counted twice. Full program: [05-clap-start.ts](../examples/05-clap-start.ts).

### Project 3 – Follow a black line (light, Python)

Use black electrical tape on a light floor or a white sheet. Measure black and white with Port View first.

```python
BLACK = 30   # value measured on the line
WHITE = 60   # value measured on the floor
threshold = (BLACK + WHITE) / 2
GAIN = 1.5   # how strongly the robot steers

while True:
    error = light.reflection() - threshold
    robot.drive(100, GAIN * error)
    wait(10)
```

The robot follows the edge of the line, steering one way on black and the other on white. If it leaves the line, lower the speed (100) or change `GAIN`. If it turns the wrong way, change `GAIN` to a negative number.

### Project 4 – Avoid obstacles (ultrasonic, Python)

```python
while True:
    if distance.distance() < 200:      # closer than 20 cm
        robot.stop()
        ev3.speaker.beep()
        robot.straight(-100)            # back up 10 cm
        robot.turn(90)                  # turn right
    else:
        robot.drive(150, 0)
    wait(20)
```

### Project 5 – Bumper car (touch + ultrasonic, Python)

Mount the touch sensor at the front as a bumper. The robot drives until it either sees an obstacle or bumps into one.

```python
while True:
    if touch.pressed() or distance.distance() < 150:
        robot.straight(-150)
        robot.turn(120)
    else:
        robot.drive(150, 0)
    wait(10)
```

### More ideas

- **Night light:** the arm motor raises a flag when the room goes dark (`light.ambient()`).
- **Measuring tape:** show the ultrasonic distance on the screen in centimetres.
- **Table guard:** light sensor pointing down; the robot stops at the edge of the table (value drops sharply). Test it on the floor first.
- **Robot arm:** motors A and D move an arm and gripper; the touch sensor stops the arm at its starting position.

---

## 12. Troubleshooting and care

| Problem | What to check |
|---|---|
| The brick does not switch on | Batteries flat or inserted the wrong way; try fresh batteries |
| A sensor shows nothing in Port View | Plug pushed in fully? Sensor in ports 1–4? Try another cable |
| A motor does not turn | Motor in ports A–D? Try it in Motor Control; check gears are not jammed |
| The robot turns when it should go straight | One motor mounted the other way; wheels of different size; tyres slipping |
| The ultrasonic sensor always shows 255 cm | Nothing within range, or the object is soft or at an angle |
| Light sensor values change from day to day | Room light changes: measure black and white again |
| BrickCode cannot download | Firmware older than 1.10E (update it with [Update-EV3-Firmware.ps1](../tools/Update-EV3-Firmware.ps1) or EV3 Lab); use the USB cable |
| BrickCode: no NXT blocks under Sensors | Add the extension again (section 10.1, step 2); each project needs it |
| BrickCode: the program does not start | It starts by itself after the copy; to restart it use **File Navigation → BrkProg_SAVE** |
| Pybricks: VS Code cannot find the brick | Brick started from the microSD card? USB cable connected? Wait until start-up has finished |
| The brick is frozen | Hold **Back**, then also hold **Centre + Left**; when the screen goes blank release **Back**; release **Centre + Left** when "Starting" appears |

**Care:**

- Pull plugs out by pressing the clip, never by the cable.
- Keep the sensors' lenses and the ultrasonic "eyes" clean and free of scratches.
- Keep the foam of the sound sensor dry.
- Remove AA batteries for long storage; they can leak and damage the contacts.

---

### Sources

- Pybricks EV3 MicroPython documentation, NXT devices: <https://pybricks.com/ev3-micropython/nxtdevices.html>
- Pybricks EV3 MicroPython installation: <https://pybricks.com/ev3-micropython/startinstall.html>
- BrickCode (pxt-ev3) v1.6.0 release notes, NXT sensor support: <https://forum.makecode.com/t/brickcode-pxt-ev3-v1-6-0-released/46912>
- BrickCode source code: <https://github.com/THEb0nny/pxt-ev3>
- Kit project with the NXT ultrasonic extension and examples: <https://github.com/faustinopalma/mindstorms-vicky>

Images: device renders from the Pybricks documentation (<https://github.com/pybricks/pybricks-api>), MIT licence, © The Pybricks Authors. LEGO® and MINDSTORMS® are trademarks of the LEGO Group.
