// EN: Sumo robot. Make a ring on a light floor with black tape (or use a large white sheet with a thick black
//     border). The robot searches for the opponent, pushes it when the ultrasonic sensor sees it and backs
//     away from the black edge, which the light sensor sees. Press the touch sensor: after 3 seconds the
//     match begins. Use the sensor dashboard (02) to find "EDGE": halfway between the light value on the
//     ring and on the black tape.
// 中文：相扑机器人。在浅色地面上用黑色胶带围一个圆圈（也可以用一张边缘涂黑的大白纸）。机器人寻找对手，
//     超声波传感器看到对手就去推它；光线传感器看到黑色边缘时就退回来。按触碰传感器，3 秒后比赛开始。
//     用传感器面板（02）找出 "EDGE" 的数值：场地上和黑胶带上光线数值的中间值。
// IT: Robot sumo. Crea un ring su un pavimento chiaro con nastro nero (oppure usa un grande foglio bianco con
//     un bordo nero spesso). Il robot cerca l'avversario, lo spinge quando il sensore a ultrasuoni lo vede
//     e si allontana dal bordo nero, che vede con il sensore di luce. Premi il sensore di contatto: dopo
//     3 secondi l'incontro comincia. Con il pannello sensori (02) trova "EDGE": il valore a metà tra la
//     luce sul ring e sul nastro nero.
//
// Ports / 端口 / Porte: B = left motor 左电机 motore sinistro, C = right motor 右电机 motore destro,
//                       1 = light (pointing down) 光线（朝下） luce (verso il basso),
//                       2 = ultrasonic 超声波 ultrasuoni, 3 = touch 触碰 contatto

let EDGE = 40
let SEE = 40

brick.showLargeString("SUMO", 1)
brick.showLargeString("touch = start", 2)
sensors.nxtTouch3.pauseUntil(ButtonEvent.Pressed)
for (let i = 3; i > 0; i--) {
    brick.showLargeNumber(i, 4)
    music.playTone(440, 200)
    pause(800)
}
music.playTone(880, 400)
brick.showLargeString("FIGHT!", 4)

forever(function () {
    if (sensors.nxtLight1.light(NXTLightIntensityMode.Reflected) < EDGE) {
        brick.setStatusLight(StatusLight.Orange)
        motors.largeBC.tank(-60, -60, 0.8, MoveUnit.Rotations)
        motors.largeBC.tank(60, -60, 0.7, MoveUnit.Rotations)
    } else if (sensors.nxtUltrasonic2.distance() < SEE) {
        brick.setStatusLight(StatusLight.Red)
        motors.largeBC.tank(100, 100)
    } else {
        brick.setStatusLight(StatusLight.Green)
        motors.largeBC.tank(40, -40)
    }
    pause(10)
})
