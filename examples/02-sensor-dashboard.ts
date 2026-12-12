// EN: Brick explorer. The screen shows every sensor value: use it to check the cables and to find the numbers
//     for your own programs (for example the light value on white and on black). The brick buttons drive the
//     motors: LEFT and RIGHT choose a motor, hold UP or DOWN to turn it, ENTER sets its angle to 0.
//     Status light: red = something closer than 15 cm, orange = touch sensor pressed, green = all clear.
// 中文：程序块探索器。屏幕显示每个传感器的数值，可以用来检查连接线，也可以找到自己程序需要的数值
//     （例如白色和黑色上的光线数值）。程序块上的按钮控制电机：左右键选择电机，按住上键或下键让它转动，
//     中间键把角度归零。状态灯：红色 = 有东西近于 15 厘米，橙色 = 触碰传感器被按下，绿色 = 一切正常。
// IT: Esploratore del mattoncino. Lo schermo mostra il valore di ogni sensore: serve a controllare i cavi e a
//     trovare i numeri per i propri programmi (per esempio il valore della luce sul bianco e sul nero). I pulsanti
//     del mattoncino comandano i motori: SINISTRA e DESTRA scelgono il motore, tenendo premuto SU o GIÙ gira,
//     il pulsante centrale azzera l'angolo. Luce di stato: rossa = qualcosa a meno di 15 cm, arancione =
//     sensore di contatto premuto, verde = tutto libero.
//
// Ports / 端口 / Porte: 1 = light 光线 luce, 2 = ultrasonic 超声波 ultrasuoni, 3 = touch 触碰 contatto,
//     4 = sound 声音 suono, A B C D = motors 电机 motori

let selected = 0
let running = 0
let direction = 0
let wanted = 0

function motor(index: number) {
    if (index == 0) {
        return motors.largeA
    } else if (index == 1) {
        return motors.largeB
    } else if (index == 2) {
        return motors.largeC
    }
    return motors.largeD
}

brick.buttonLeft.onEvent(ButtonEvent.Pressed, function () {
    selected = (selected + 3) % 4
    music.playTone(659, 60)
})
brick.buttonRight.onEvent(ButtonEvent.Pressed, function () {
    selected = (selected + 1) % 4
    music.playTone(784, 60)
})
brick.buttonEnter.onEvent(ButtonEvent.Pressed, function () {
    motor(selected).clearCounts()
    music.playTone(523, 60)
})
sensors.nxtTouch3.onEvent(ButtonEvent.Pressed, function () {
    music.playTone(880, 100)
})

motors.largeA.setBrake(true)
motors.largeB.setBrake(true)
motors.largeC.setBrake(true)
motors.largeD.setBrake(true)
forever(function () {
    wanted = 0
    if (brick.buttonUp.isPressed()) {
        wanted = 1
    } else if (brick.buttonDown.isPressed()) {
        wanted = -1
    }
    if (wanted != direction || selected != running) {
        motor(running).stop()
        if (wanted != 0) {
            motor(selected).run(50 * wanted)
        }
        direction = wanted
        running = selected
    }

    if (sensors.nxtUltrasonic2.distance() < 15) {
        brick.setStatusLight(StatusLight.Red)
    } else if (sensors.nxtTouch3.isPressed()) {
        brick.setStatusLight(StatusLight.Orange)
    } else {
        brick.setStatusLight(StatusLight.Green)
    }

    brick.showLargeValue("1 light", sensors.nxtLight1.light(NXTLightIntensityMode.Reflected), 1)
    brick.showLargeString("2 dist " + sensors.nxtUltrasonic2.distance() + "cm", 2)
    if (sensors.nxtTouch3.isPressed()) {
        brick.showLargeString("3 touch YES", 3)
    } else {
        brick.showLargeString("3 touch no", 3)
    }
    brick.showLargeValue("4 sound", sensors.nxtSound4.soundLevel(NXTSoundSensorMode.Db), 4)
    if (direction > 0) {
        brick.showLargeString("motor " + "ABCD".charAt(selected) + " >>", 5)
    } else if (direction < 0) {
        brick.showLargeString("motor " + "ABCD".charAt(selected) + " <<", 5)
    } else {
        brick.showLargeString("motor " + "ABCD".charAt(selected) + " --", 5)
    }
    brick.showLargeValue("angle", motor(selected).angle(), 6)
    pause(50)
})