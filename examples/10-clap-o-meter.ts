// EN: Clap-o-meter. A loudness meter with a real needle: fix a long beam or axle to the hub of motor A,
//     point it to the left (zero) and start the program. The louder the sound, the further the needle
//     turns (up to 90 degrees). The screen shows a bar and the loudest sound so far; ENTER resets it.
// 中文：拍手计。一个带真指针的音量表：在电机 A 的输出轴上装一根长梁或长轴，先把它指向左边（零点），
//     再启动程序。声音越大，指针转得越多（最多 90 度）。屏幕显示音量条和目前最大的声音；
//     按中间键清零。
// IT: Applausometro. Un misuratore di rumore con una lancetta vera: fissa una trave lunga o un asse al mozzo
//     del motore A, puntala a sinistra (zero) e avvia il programma. Più forte è il suono, più gira la
//     lancetta (fino a 90 gradi). Lo schermo mostra una barra e il suono più forte finora; ENTER lo azzera.
//
// Ports / 端口 / Porte: A = needle motor 指针电机 motore lancetta, 4 = sound 声音 suono

let shown = 0
let record = 0

motors.largeA.clearCounts()
brick.buttonEnter.onEvent(ButtonEvent.Pressed, function () {
    record = 0
})

brick.showLargeString("CLAP-O-METER", 1)
brick.showLargeString("clap, shout!", 5)
brick.showLargeString("ENTER = reset", 6)
forever(function () {
    let level = sensors.nxtSound4.soundLevel(NXTSoundSensorMode.DbA)
    // The needle jumps up quickly and falls back slowly, like a real meter
    if (level > shown) {
        shown = level
    } else {
        shown = Math.max(0, shown - 1)
    }
    if (level > record) {
        record = level
    }

    let error = Math.round(shown * 0.9) - motors.largeA.angle()
    if (Math.abs(error) < 3) {
        motors.largeA.stop()
    } else {
        motors.largeA.run(Math.constrain(error, -60, 60))
    }

    brick.showLargeValue("level", level, 2)
    brick.showLargeValue("record", record, 3)
    // Bar between line 3 and line 5
    screen.fillRect(4, 66, 170, 18, 0)
    screen.drawRect(4, 66, 170, 18, 1)
    screen.fillRect(6, 68, Math.round(shown * 1.66), 14, 1)
    if (level > 80) {
        brick.setStatusLight(StatusLight.Red)
    } else if (level > 40) {
        brick.setStatusLight(StatusLight.Orange)
    } else {
        brick.setStatusLight(StatusLight.Green)
    }
    pause(20)
})
